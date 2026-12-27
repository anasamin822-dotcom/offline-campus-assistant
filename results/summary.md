# Results

Model: Qwen2.5-1.5B-Instruct, Q4_K_M GGUF (1.54B parameters), llama.cpp b13729, CPU only,
1 thread, 2048-token context. Document: CBIT B.E. (AI & DS) R-26 scheme and syllabus, 52 pages.

25 questions: 10 easy, 10 hard, 5 whose answer is not in the document.
Every answer was read and graded by hand: 1 = correct, 0.5 = partly correct, 0 = wrong or refused
when the document does contain the answer. Accuracy is the total score over the 20 answerable questions.

| Run | Passages | Accuracy | Correct / part / wrong | Not-in-document refused | Avg answer time | Peak memory |
|---|---|---|---|---|---|---|
| A (before) | 110-word chunks, top-4, no page context | 47.5% | 8 / 3 / 9 | 5 of 5 | 14.1 s | 1.71 GB |
| B | 60-word chunks, top-6 | 35.0% | 6 / 2 / 12 | 5 of 5 | 12.8 s | 1.75 GB |
| C (after) | 110-word chunks, each carrying its page heading, top-4 | 52.5% | 10 / 1 / 9 | 5 of 5 | 16.1 s | 1.73 GB |

The change between A and C is one thing: every passage now carries the first line of the page it
came from ("SEMESTER - IV", "26ADC19 DEEP LEARNING FOR INTELLIGENT SYSTEM"). In a syllabus the
numbers sit in table rows and the label that gives them meaning sits at the top of the page, so a
question about Semester V could not match a row that never says the word "Semester". That one change
fixed two questions outright (highest-credit semester, Deep Learning lab credits) and moved the score
from 47.5% to 52.5%. B is included because it was the first thing I tried: finer chunks made it worse,
which is the opposite of the usual advice, because a 60-word window cuts a table row away from its
column header.

## The three worst failures (run C)

1. **E05, NAAC grade.** Asked for the institute's NAAC grade it answered "accredited by NBA (National
   Board for Higher Education)". It picked up a nearby accreditation line and then invented an
   expansion for NBA. Fix: retrieve the institute profile page as a whole rather than a 110-word
   window of it, and check that the body named in the answer is the body named in the question.
2. **H07, Semester III SEE total.** Asked for the total of the SEE column it answered 220. 220 is the
   Semester VIII total; the Semester III total is 460. The model was reading the wrong table row and
   doing arithmetic by eye. Fix: parse the scheme tables into rows and columns in code, sum in code,
   and let the model only phrase the result. A 1.5B model should never be the thing that adds up.
3. **H02, clock hours.** Asked for clock hours per week in Semesters V and VI it answered "525 and 500
   clock hours per week". Those are the marks totals for those semesters, relabelled as hours. Same
   fix as above: table parsing plus a unit check on the number before the answer is allowed out.

Two more, worth naming: E08 and E09 were refused even though the answer is in the document (Semester I
total 20.5, and 26ADE31 = MLOps), because BM25 never retrieved the right page. On a document this
table-heavy, retrieval is the bottleneck, not generation.

## What the numbers say about the design

- Refusal behaviour is solid: 5 of 5 unanswerable questions were refused in all three runs, and no
  answer invented a fee, a placement figure or a name. For a university-facing assistant that is the
  property that matters most, because a confident wrong number is worse than "not in the document".
- Everything else is limited by retrieval on tables and by the model's arithmetic. Both are fixable
  without a bigger model, and both are listed in the README as next steps.
