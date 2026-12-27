"""On-device retrieval-augmented question answering over a public university document.

Everything runs locally: a small open-source language model (Qwen2.5-1.5B-Instruct,
Q4_K_M GGUF, 1.54B parameters) served by llama.cpp, and a pure-Python BM25 retriever.
No API keys, no network calls at query time.

Modules:
    extract_pages(pdf)      -> list of page texts (pdftotext, page break = form feed)
    chunk_pages(pages, ...) -> passages that never cross a page boundary, so every
                               passage keeps an exact page number for citation
    BM25                    -> keyword retrieval over the passages
    answer(...)             -> retrieve, prompt, generate, return answer + pages cited
"""

import json
import math
import re
import subprocess
import time
import urllib.request

# --------------------------------------------------------------------------- #
# Text handling
# --------------------------------------------------------------------------- #

STOPWORDS = set(
    """a an the of in on for to and or is are was were be been by with as at from that this it its
    which such shall will would can may might must not no nor any all each per under over into
    their there these those has have had do does did done than then so if while about also i you
    he she they we what when where who whom how why""".split()
)

RUNNING_HEADERS = re.compile(
    r"""^(
        B\.E\.?\s*\(ARTIFICIAL\ Intelligence.* |
        ARTIFICIAL\ INTELLIGENCE\ AND\ DATA\ SCIENCE |
        CHAITANYA\ BHARATHI\ INSTITUTE\ OF\ TECHNOLOGY.* |
        \(AUTONOMOUS\) |
        \(In\ line\ with\ AICTE\ Model\ Curriculum.* |
        With\ effect\ from\ 2026-27 |
        DEPAT?R?T?MENT\ OF\ ARTIFICIAL\ INTELLIGENCE.* |
        Chaitanya\ Bharathi\ Institute\ of\ Technology\ \(A\) |
        L:\ Lecture.* |
        T:\ Tutorial.*
    )$""",
    re.VERBOSE,
)


def tokenize(text):
    """Lowercase alphanumeric tokens, stopwords and single characters removed."""
    return [w for w in re.findall(r"[a-z0-9]+", text.lower())
            if w not in STOPWORDS and len(w) > 1]


def extract_pages(pdf_path):
    """One string per PDF page. pdftotext separates pages with a form feed."""
    raw = subprocess.run(
        ["pdftotext", "-layout", pdf_path, "-"],
        capture_output=True, text=True, check=True,
    ).stdout
    return raw.split("\f")


def clean_page(text):
    """Drop the running header/footer furniture so it does not pollute retrieval."""
    kept = []
    for line in text.splitlines():
        s = line.strip()
        if not s or RUNNING_HEADERS.match(s):
            continue
        kept.append(s)
    return " ".join(kept)


def page_heading(text):
    """The first meaningful line of a page, used as context for every chunk on it.

    Tables are the hard case in a syllabus: the numbers sit in a row, and the label
    that gives them meaning (the semester, the course title) is at the top of the page.
    Carrying that label with each chunk is what lets a question about Semester V find
    a row that never repeats the word 'Semester'.
    """
    for line in text.splitlines():
        s = line.strip()
        if not s or RUNNING_HEADERS.match(s) or len(s) < 4:
            continue
        return " ".join(s.split()[:14])
    return ""


def chunk_pages(pages, chunk_words=110, overlap=25, min_tail=25):
    """Split each page into overlapping word windows that never cross pages."""
    chunks = []
    for page_no, text in enumerate(pages, start=1):
        words = clean_page(text).split()
        if not words:
            continue
        heading = page_heading(text)
        step = max(1, chunk_words - overlap)
        i = 0
        while i < len(words):
            seg = words[i:i + chunk_words]
            if len(seg) < min_tail and chunks and chunks[-1]["page"] == page_no:
                chunks[-1]["text"] += " " + " ".join(seg)
                break
            chunks.append({
                "id": "p%02dc%02d" % (page_no, len(chunks)),
                "page": page_no,
                "heading": heading,
                "text": " ".join(seg),
            })
            if i + chunk_words >= len(words):
                break
            i += step
    return chunks


# --------------------------------------------------------------------------- #
# Retrieval
# --------------------------------------------------------------------------- #

class BM25:
    """Okapi BM25. Small corpus, so an inverted index in plain dicts is plenty."""

    def __init__(self, chunks, k1=1.5, b=0.75):
        self.chunks = chunks
        self.k1, self.b = k1, b
        self.docs = [tokenize(c.get("heading", "") + " " + c["text"]) for c in chunks]
        self.n_docs = len(self.docs)
        self.avg_len = sum(len(d) for d in self.docs) / max(1, self.n_docs)
        df = {}
        for doc in self.docs:
            for term in set(doc):
                df[term] = df.get(term, 0) + 1
        self.idf = {t: math.log(1 + (self.n_docs - n + 0.5) / (n + 0.5)) for t, n in df.items()}
        self.postings = {}
        for idx, doc in enumerate(self.docs):
            counts = {}
            for term in doc:
                counts[term] = counts.get(term, 0) + 1
            for term, tf in counts.items():
                self.postings.setdefault(term, []).append((idx, tf))

    def search(self, query, k=4):
        scores = {}
        for term in tokenize(query):
            if term not in self.postings:
                continue
            idf = self.idf[term]
            for idx, tf in self.postings[term]:
                dl = len(self.docs[idx])
                denom = tf + self.k1 * (1 - self.b + self.b * dl / self.avg_len)
                scores[idx] = scores.get(idx, 0.0) + idf * tf * (self.k1 + 1) / denom
        ranked = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))[:k]
        return [{"chunk": self.chunks[i], "score": round(s, 3)} for i, s in ranked]


# --------------------------------------------------------------------------- #
# Generation
# --------------------------------------------------------------------------- #

SYSTEM_PROMPT = (
    "You are a document assistant. Answer the question using only the passages given below.\n"
    "Rules:\n"
    "1. Answer in one or two short sentences.\n"
    "2. Copy numbers, course codes and titles exactly as they appear.\n"
    "3. Do not add any fact that is not in the passages.\n"
    "4. If the passages do not contain the answer, reply exactly: Not found in the document."
)


def build_messages(question, hits):
    passages = "\n\n".join(
        "[Page %d | %s] %s" % (h["chunk"]["page"], h["chunk"].get("heading", ""), h["chunk"]["text"])
        for h in hits)
    user = "PASSAGES:\n%s\n\nQUESTION: %s" % (passages, question)
    return [{"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user}]


def generate(server, messages, max_tokens=110, temperature=0.0, timeout=240):
    """POST to llama.cpp's OpenAI-compatible endpoint. Returns (text, seconds, usage)."""
    payload = json.dumps({
        "messages": messages,
        "temperature": temperature,
        "top_p": 0.9,
        "max_tokens": max_tokens,
        "stream": False,
    }).encode()
    req = urllib.request.Request(
        server.rstrip("/") + "/v1/chat/completions",
        data=payload, headers={"Content-Type": "application/json"},
    )
    started = time.perf_counter()
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        body = json.load(resp)
    elapsed = time.perf_counter() - started
    text = body["choices"][0]["message"]["content"].strip()
    return text, elapsed, body.get("usage", {})


CITED_PAGE = re.compile(r"[Pp]age\s*(\d+)")


def cited_pages(text):
    return sorted({int(p) for p in CITED_PAGE.findall(text)})


class Assistant:
    """Retrieve, generate, and attach the evidence pages the answer was built from.

    Citations are attached by the retriever, not asked of the model: a 1.5B model is
    unreliable at formatting, and a citation that is guaranteed correct is worth more
    than one the model remembers to type. Any page the model cites itself is merged in.
    """

    def __init__(self, index_path, server, top_k=4):
        with open(index_path, encoding="utf-8") as fh:
            self.chunks = json.load(fh)
        self.retriever = BM25(self.chunks)
        self.server = server
        self.top_k = top_k

    def ask(self, question, max_tokens=90):
        hits = self.retriever.search(question, k=self.top_k)
        text, elapsed, usage = generate(self.server, build_messages(question, hits), max_tokens=max_tokens)
        retrieved = sorted({h["chunk"]["page"] for h in hits})
        refused = text.strip().lower().startswith("not found")
        sources = [] if refused else sorted(set(retrieved[:2]) | set(cited_pages(text)))
        shown = text if refused or not sources else "%s\n\nSource: %s" % (
            text, ", ".join("Page %d" % p for p in sources))
        return {
            "question": question,
            "answer": text,
            "shown": shown,
            "retrieved_pages": retrieved,
            "cited_pages": cited_pages(text),
            "sources": sources,
            "refused": refused,
            "seconds": round(elapsed, 2),
            "prompt_tokens": usage.get("prompt_tokens"),
            "completion_tokens": usage.get("completion_tokens"),
        }
