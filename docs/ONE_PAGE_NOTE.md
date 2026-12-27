# One-page note: tools, time, and week one

**Role:** AI and Data Science Intern
**Assignment:** on-device AI assistant over a public university document, measured and pitched

## What I built

A question-answering assistant that runs fully on a laptop: Qwen2.5-1.5B-Instruct (1.54B parameters,
quantised) served by llama.cpp on the CPU, with a keyword retriever over page-bounded passages of the
CBIT B.E. AI & DS R-26 scheme and syllabus (52 pages, public). Every answer shows the page it came
from, and the assistant says "Not found in the document" instead of guessing.

Measured on 25 questions I wrote (10 easy, 10 hard, 5 not in the document), graded by hand:
**52.5% accuracy on the 20 answerable questions, 16.1 seconds average, 1.73 GB peak memory, and 5 of 5
unanswerable questions correctly refused.** Full numbers, including two earlier configurations and the
three worst failures, are in `results/summary.md`.

## Tools I used, and where

| Tool | Where it is used | Why |
|---|---|---|
| Qwen2.5-1.5B-Instruct (Q4_K_M GGUF) | the model inside the product | small enough to run in 2 GB of RAM on a CPU, Apache-2.0 licensed |
| llama.cpp b13729 | inference runtime | runs the model locally with no Python ML stack and no GPU |
| pdftotext (poppler) | page extraction | one string per page, so citations are real page numbers |
| BM25, written by hand | retrieval | no embedding model to download, and the corpus is 170 passages |
| Python 3.10 standard library only | everything else | no dependency the reviewer has to install |
| An AI coding assistant (Claude) | writing and reviewing the Python, and drafting this note | I directed the design, ran every command myself and read the code line by line. Every number in `results/` comes from a run on my machine, not from the assistant |

No paid API and no cloud model was used to answer a single question. The only network calls in the
project are the one-time model and binary downloads in `scripts/download_model.sh`.

## Time spent

About 45 minutes to this point. Roughly 18 minutes of that was the model actually answering questions
across the three evaluation runs; the rest was reading the document, writing the questions, fixing
retrieval, and grading answers by hand.

## What I would build in week one

1. **Day 1-2: fix the table problem.** Parse the scheme tables into structured rows and columns, do all
   arithmetic in code, and use the model only to phrase the answer. Biggest accuracy win available, and
   it needs no bigger model.
2. **Day 3: a real retrieval pass.** Page-level retrieval first, then passage-level inside those pages,
   with a small embedding model if the machine allows it. That fixes the two questions that were
   refused even though the document answers them.
3. **Day 4: a 40-question regression set** built from what a dean or an admission officer actually
   asks, so every change is measured against the same yardstick instead of a new set each time.
4. **Day 5: the university-facing wrapper.** Upload a document, ask in the browser, see the page image
   next to the answer. For a Vice Chancellor the citation is the product; a number without the page it
   came from is not usable in a meeting.

The honest summary: a 1.5B model on a CPU is good at finding a stated fact and bad at reading tables.
The path to a product is not a bigger model, it is doing the table work in code and keeping the model
for language.
