"""Run the 25-question evaluation set and write one row per question.

Rows are appended as they are produced, so a long run can be split across
several invocations without losing work:

    python3 src/run_eval.py --out results/config_a.csv --start 0 --end 6
"""

import argparse
import csv
import json
import os
import re
import time


def read_rss_mb(pid):
    if not pid:
        return ""
    try:
        with open("/proc/%d/status" % pid, encoding="utf-8") as fh:
            for line in fh:
                if line.startswith("VmRSS:"):
                    return round(int(line.split()[1]) / 1024.0, 1)
    except OSError:
        return ""
    return ""


FIELDS = ["id", "type", "question", "gold", "answer", "sources", "retrieved_pages",
          "refused", "seconds", "prompt_tokens", "completion_tokens", "rss_mb",
          "auto_verdict", "human_grade", "notes"]


def normalise(text):
    return re.sub(r"\s+", " ", text.lower()).strip()


def auto_verdict(q, result):
    """Cheap first pass: does the answer contain the gold value / refuse correctly?

    This is only a helper. Every answer is read and graded by hand afterwards;
    that human grade is what the accuracy numbers are computed from.
    """
    answer = normalise(result["answer"])
    if q["type"] == "unanswerable":
        return "pass" if result["refused"] else "fail"
    if result["refused"]:
        return "fail"
    golds = q["gold"] if isinstance(q["gold"], list) else [q["gold"]]
    hit = all(normalise(g) in answer for g in golds)
    return "pass" if hit else "check"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", default="data/index_chunks_heading.json")
    ap.add_argument("--questions", default="data/questions.json")
    ap.add_argument("--out", required=True)
    ap.add_argument("--server", default="http://127.0.0.1:8099")
    ap.add_argument("--top-k", type=int, default=4)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--end", type=int, default=10 ** 6)
    ap.add_argument("--server-pid", type=int, default=0)
    ap.add_argument("--max-tokens", type=int, default=90)
    args = ap.parse_args()

    from rag import Assistant  # imported here so --help works without a model

    with open(args.questions, encoding="utf-8") as fh:
        questions = json.load(fh)
    assistant = Assistant(args.index, args.server, top_k=args.top_k)

    new_file = not os.path.exists(args.out)
    with open(args.out, "a", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        if new_file:
            writer.writeheader()
        for q in questions[args.start:args.end]:
            started = time.time()
            result = assistant.ask(q["question"], max_tokens=args.max_tokens)
            row = {
                "id": q["id"], "type": q["type"], "question": q["question"],
                "gold": " | ".join(q["gold"]) if isinstance(q["gold"], list) else q["gold"],
                "answer": result["answer"], "sources": result["sources"],
                "retrieved_pages": result["retrieved_pages"], "refused": result["refused"],
                "seconds": result["seconds"], "prompt_tokens": result["prompt_tokens"],
                "completion_tokens": result["completion_tokens"],
                "rss_mb": read_rss_mb(args.server_pid),
                "auto_verdict": auto_verdict(q, result),
                "human_grade": "", "notes": "",
            }
            writer.writerow(row)
            fh.flush()
            print("[%s/%s] %s  %.1fs  %s" % (q["id"], q["type"], result["answer"][:90].replace("\n", " "),
                                             time.time() - started, row["auto_verdict"]), flush=True)


if __name__ == "__main__":
    main()
