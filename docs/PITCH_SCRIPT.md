# 3-minute demo and pitch video: script

Read this out loud, calmly. About 420 words, roughly 3 minutes at a normal pace.
Screen recording: show the terminal answering three questions while you talk.

---

**[0:00-0:25] The problem, in one sentence**

"Sir, every college has the same quiet problem. The syllabus, the scheme, the academic rules, all of it
lives in a 50-page PDF. When a parent asks a question, or a dean wants a number, somebody opens that PDF
and scrolls. That is where wrong answers come from, and it is where your staff loses hours every week."

**[0:25-1:10] What I built**

"So I built an assistant that answers those questions on the college's own laptop. No internet, no
subscription, no data leaving the campus.

Here it is running right now. I ask it: how many credits does Data Structures carry in Semester Two?
It answers four credits, and it shows page five, so you can check it in one second.

I ask it something that is not in the document: what is the annual tuition fee? It says, not found in
the document. It does not guess. For a college that matters more than being clever, because a confident
wrong number is worse than no number."

**[1:10-1:50] Why on-device matters, in plain language**

"Everything runs inside the laptop you already own. The model is small, one and a half billion
parameters, and it fits in two gigabytes of memory. There is no bill per question, and no student
record ever travels to somebody else's server.

For a university that is the whole argument. Student data, fee data, internal academic documents:
nobody wants that leaving the campus to a foreign API. Here it does not leave the room."

**[1:50-2:30] The honest part**

"Now the part most people skip. I measured it, and I measured it properly. I wrote twenty-five
questions: ten easy, ten hard, five that the document cannot answer. I graded every answer by hand.

It gets about half the hard ones right. It refuses all five trick questions, which is the good news.
It gets confused when a fact sits inside a table, and it picks the neighbouring number.

I know exactly why, and I know the fix: read the tables as tables in code, do the arithmetic in code,
and let the model only write the sentence. That is a week of work, not a new model."

**[2:30-3:00] Close**

"One sentence, sir. You already own the documents, the laptops and the questions. This turns them into
answers in two seconds, with the page number attached, and nothing leaves your campus.

I would like to build the table layer and the browser version in my first week with you. Thank you."

---

## Recording notes

- Record the terminal first, then talk over it. Three questions on screen: the credits question, the
  fee question (refusal), and one hard one.
- Show the `Source: Page N` line clearly. That is the product.
- Do not read fast. Pause after "It does not guess."
- Camera is optional for this one; the 1-2 minute interview video is where the face must show.
