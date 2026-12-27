# Offline campus assistant

A question-answering assistant that runs entirely on one laptop. No API key, no cloud model,
no network call while it answers. You give it a public university document, it answers questions
about that document and shows the page it took each answer from.

Built for the Reducate.ai / Planto.ai AI and Data Science Intern assignment.

- Model: **Qwen2.5-1.5B-Instruct**, Q4_K_M GGUF, 1.54 billion parameters (under the 4B limit)
- Runtime: **llama.cpp** (CPU only), served on `127.0.0.1:8099`
- Retrieval: **BM25** over page-bounded passages, plain Python, no vector database
- Document: **CBIT B.E. (Artificial Intelligence and Data Science) R-26 scheme and syllabus**,
  52 pages, public, "in line with AICTE Model Curriculum with effect from AY 2026-27"

## Run it (about 10 minutes, mostly downloads)

```bash
git clone <this repo> && cd <repo>

# 1. dependencies: python3, poppler-utils (for pdftotext), curl. Nothing else.
#    Ubuntu/Debian:  sudo apt install -y python3 poppler-utils curl
#    macOS:          brew install poppler

# 2. model + llama.cpp binaries (~1.1 GB)
bash scripts/download_model.sh

# 3. start the local model server (leave this terminal open)
bash scripts/start_server.sh

# 4. in a second terminal, build the index and ask something
python3 src/build_index.py
python3 src/ask.py --question "How many credits does Data Structures using C carry in Semester II?"
```

Expected output of step 4:

```
Data Structures using C carries 4 credits in Semester II.

Source: Page 5, Page 32
```

To reproduce the evaluation numbers:

```bash
python3 src/run_eval.py --index data/index_chunks_heading.json --out results/rerun.csv
```

## How it works

1. **Pages, not bytes.** `pdftotext -layout` gives one string per page, so page numbers are real and
   every answer can be traced to one.
2. **Passages never cross a page boundary.** Each page is cut into overlapping 110-word windows. A
   window keeps the page number it came from, and the first line of its page ("SEMESTER - IV",
   "26ADC19 DEEP LEARNING...") is stored with it as context. That single detail is what made the
   assistant work on this document: in a syllabus the numbers live in table rows and the meaning of a
   row lives in the page heading.
3. **BM25 retrieval.** Keyword scoring, no embeddings, no extra model to download. Fast, and good
   enough to be honest about where the real bottleneck is (see `results/summary.md`).
4. **Citation attached by the retriever.** The model writes the sentence; the code attaches the pages
   it was built from. A 1.5B model is unreliable at formatting, and a citation that is always right
   beats one the model remembers to type.
5. **Refusal is a first-class answer.** If the passages do not contain the fact, the assistant replies
   "Not found in the document." It never fills the gap with a guess.

## Files

```
src/rag.py            page extraction, chunking, BM25, prompt, generation, Assistant class
src/build_index.py    writes data/index_chunks_heading.json from the PDF
src/ask.py            ask one question from the terminal
src/run_eval.py       25-question harness, one CSV row per question, resumable
data/questions.json   25 test questions: 10 easy, 10 hard, 5 not in the document
data/source/          the public PDF the assistant answers from
results/              three full runs + metrics.json + summary.md (read this one)
docs/                 one-page note, pitch script, interview bullets
scripts/              model download and server start
```

## Results

Three full runs of the same 25 questions, hand-graded. Detail in `results/summary.md`.

| Run | Change | Accuracy (20 answerable) | Avg time | Peak memory |
|---|---|---|---|---|
| A | 110-word chunks, top-4 | 47.5% | 14.1 s | 1.71 GB |
| B | 60-word chunks, top-6 | 35.0% | 12.8 s | 1.75 GB |
| C | 110-word chunks + page heading per passage | **52.5%** | 16.1 s | 1.73 GB |

All 5 questions whose answer is not in the document were correctly refused in all three runs.

## What is weak, and what I would do next

- **Tables.** The model reads a row and picks the neighbouring number: asked for the Semester III SEE
  total it answered 220 (the Semester VIII total). The fix is not a bigger model, it is to parse the
  scheme tables into rows and columns in code, do the arithmetic in code, and let the model only
  phrase the result.
- **Retrieval misses.** Two answerable questions were refused because BM25 never reached the right
  page. A small embedding model over the same passages, or a page-level pass followed by a chunk-level
  pass, would fix most of this.
- **Hard multi-step questions** sit around 35-50% accuracy, which is what a 1.5B model on a CPU buys.
  Easy single-fact lookups are reliable (8 of 10 in run C).
- **No UI.** This is a CLI, because the brief asked for a working assistant and honest measurement,
  not a product shell.

## Hardware this was measured on

2 GB RAM, 1 CPU thread, no GPU. That constraint is why the model is 1.5B and why the retriever is
BM25 rather than embeddings. Peak memory stayed at 1.73 GB, and that number decided every other
choice here.
