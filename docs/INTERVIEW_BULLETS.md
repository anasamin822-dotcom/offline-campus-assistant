# 1-2 minute video interview: what to say

Camera on, face visible, no reading off a script. Read these bullets twice, then close the file and
talk. About 90 seconds. Keep it slow.

## Who you are (20 seconds)

- "Hi, I am Anas Amin, from [your city]. I am in the second year of my B.Tech in Computer Science and Engineering."
- "Most of what I know I learned by building: React and Next.js front ends, small full-stack apps, and
  lately getting models to run on ordinary machines."

## Why this role (20 seconds)

- "I applied for the AI and Data Science role because I want to work on the part of AI that actually
  ships: making a small model run on a normal laptop and be right about facts."
- "Reducate sells AI into schools and colleges. That is the world I grew up in, so the problem is not
  abstract to me."

## The one thing you are most proud of in the assignment (40 seconds)

- "The assistant runs completely offline. One and a half billion parameter model, two gigabytes of RAM,
  no API."
- "The part I am proud of is the citation. Every answer comes with the page it came from, and when the
  document does not have the answer it says so instead of guessing."
- "I also measured it honestly: twenty-five questions, ten easy, ten hard, five impossible, every answer
  graded by hand. It gets about half the hard ones, and it refuses all five impossible ones. The
  weakness is tables, and I say so in the write-up along with the fix I would ship first."

## If they ask a question (be ready, do not read)

- **"Why not a bigger model?"** "Because the buyer is a college with ordinary laptops. A model that
  needs a GPU is a demo, not a product. A small model with good retrieval beats a big model that cannot
  run on the customer's machine."
- **"Why BM25 and not embeddings?"** "No second model to download, and it is fast. The weakness is that
  it misses paraphrases. That is the next thing I would change: page-level retrieval first, then a small
  embedding model if the machine allows."
- **"How do you know the answers are right?"** "I wrote the questions, checked every gold answer against
  the page it appears on, and graded all twenty-five answers by hand. The CSVs are in the repo."
- **"What would you do in week one?"** "Parse the scheme tables into structured rows so the model never
  does arithmetic, then a browser version where the answer sits next to the page image."
