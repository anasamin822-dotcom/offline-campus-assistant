"""Build the passage index from the source PDF.

    python3 src/build_index.py            # 110-word chunks, page heading kept (run C)
    python3 src/build_index.py --chunk 60 --overlap 15 --out data/index_chunks_c60.json
"""

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rag import chunk_pages, extract_pages  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", default="data/source/BE-AI-DS-R26-Scheme-and-Syllabus-CBIT.pdf")
    ap.add_argument("--chunk", type=int, default=110)
    ap.add_argument("--overlap", type=int, default=25)
    ap.add_argument("--out", default="data/index_chunks_heading.json")
    args = ap.parse_args()

    pages = extract_pages(args.pdf)
    chunks = chunk_pages(pages, chunk_words=args.chunk, overlap=args.overlap)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(chunks, fh)
    print("%d pages -> %d passages -> %s" % (len(pages), len(chunks), args.out))


if __name__ == "__main__":
    main()
