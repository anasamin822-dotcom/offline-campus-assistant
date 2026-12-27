"""Ask one question from the command line.

    python3 src/ask.py --question "How many credits is Project Part-II?"
"""

import argparse
import json

from rag import Assistant


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--question", required=True)
    ap.add_argument("--index", default="data/index_chunks_heading.json")
    ap.add_argument("--server", default="http://127.0.0.1:8099")
    ap.add_argument("--top-k", type=int, default=4)
    args = ap.parse_args()

    result = Assistant(args.index, args.server, top_k=args.top_k).ask(args.question)
    print(result["shown"])
    print("\n--- retrieved pages:", result["retrieved_pages"],
          "| %.2fs" % result["seconds"])


if __name__ == "__main__":
    main()
