# Submission checklist: what Anas does himself, in order

The form is at
https://docs.google.com/forms/d/e/1FAIpQLSdAr_F1twsF0rmRi3he10t8Df541QlSB4U7JFnW5VCXOWMtCw/viewform
Every field is mandatory. One form per role. Deadline: submissions close Monday 28 December.

## 1. Read the two scripts (10 minutes)

- `docs/INTERVIEW_BULLETS.md` for the 1-2 minute interview. Fill in your city before you record.
- `docs/PITCH_SCRIPT.md` for the 3-minute demo and pitch.
- Read `README.md` once, top to bottom. On a live call they will ask you to explain the work, and the
  assignment says copied work is rejected without review. You should be able to say, in your own words:
  what the model is, why it runs locally, how the page citation is produced, and why accuracy on tables
  is the weak point.

## 2. Record the 1-2 minute interview video (15 minutes)

- Camera on, face visible, no reading off the script. Phone camera is fine, 1080p, quiet room, light in
  front of you.
- Who you are, why this role, the one thing you are proud of in the assignment, when you can join.
- Name the file `Anas_Amin_Interview.mp4`.

## 3. Record the 3-minute pitch (30 minutes)

- Screen record the terminal answering three questions: the credits question (correct answer with a page
  citation), the tuition-fee question (it refuses), and one hard question.
- Talk over it using `docs/PITCH_SCRIPT.md`. Do not read fast; pause after "It does not guess."
- Name the file `Anas_Amin_Demo_Pitch.mp4`.

## 4. Create the public Google Drive folder (10 minutes)

- Folder name, exactly: **AI & Data Science Intern, Anas Amin, <your city>**
- Upload: both videos, plus a zip of the repository.
- Share: **Anyone with the link can view**. Test it in a private/incognito window before you paste it.
- Copy that folder link. It is the `Assignment link` field.

## 5. Create the public GitHub repository (20 minutes)

- Repo name suggestion: `offline-campus-assistant`, public.
- Upload everything in this package except `models/`, `vendor/` and the two index JSON files (they are
  large or regenerable). Keep `data/source/` (the PDF), `src/`, `results/`, `docs/`, `scripts/`,
  `README.md`.
- Check the README renders and the run steps read correctly on GitHub.
- Copy the repo URL. Put it inside the folder as a `LINK.txt` and mention it in the assignment details.

## 6. Fill the form

Fields, in order, and what goes in each:

| Field | What to put |
|---|---|
| Phone number with WhatsApp | your number |
| Current city | your city |
| College or university | your college |
| Course and year | B.Tech CSE, second year |
| Role applied for | **AI & Data Science Intern** (exact wording in the dropdown) |
| Part time or full time | your choice; part time is 5 h/day Mon-Fri, full time is 9-5 Mon-Sat |
| Hours per week and preferred timings | be honest about college hours |
| Earliest date you can join | a real date, not "immediately" unless it is true |
| Assignment link | the public Drive folder link |
| Assignment details | three or four lines: what you built, the model and why it runs locally, the accuracy number you measured, the weakest part and the fix. Draft below |
| Short video interview link | the interview video (put it in the Drive folder and use the folder link, or a direct link) |
| I confirm my Drive link is public and the work is my own | tick only after testing the link in a private window |
| LinkedIn profile URL | yours |
| Instagram profile URL / follower count | yours, or 0 |
| YouTube channel URL and subscriber count | yours, or NA |
| Awards and achievements | real ones only |
| Anything else you want us to know | optional but mandatory field: one line is fine |

**Draft for "Assignment details" (three or four lines, edit to sound like you):**

> I built an offline question-answering assistant over a 52-page public B.Tech AI & DS syllabus. It runs
> Qwen2.5-1.5B (1.54B parameters) on the CPU through llama.cpp, retrieves passages with BM25, and shows
> the page every answer came from; if the document does not contain the answer it says so instead of
> guessing.
>
> I wrote 25 test questions (10 easy, 10 hard, 5 not in the document) and graded every answer by hand:
> 52.5% accuracy on the 20 answerable questions, 16 seconds per answer, 1.73 GB peak memory, and all 5
> unanswerable questions correctly refused.
>
> The weak point is tables: it picks the neighbouring number from a row. The fix is to parse the tables
> in code and let the model only write the sentence, which is the first thing I would do in week one.

## 7. Before you press submit

- Open the Drive folder link in a private window. If it asks for permission, the sharing is wrong.
- Open the interview video link in a private window and check it plays.
- Check the repo is public and the README shows.
- Then submit, and tell me the confirmation you see.
