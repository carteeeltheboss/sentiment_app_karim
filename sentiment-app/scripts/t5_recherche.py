"""Affiche les quatre passages les plus proches, éventuellement filtrés par TP."""

import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rag.retrieve import Retriever


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question")
    parser.add_argument("tp", nargs="?")
    args = parser.parse_args()
    for hit in Retriever().search(args.question, k=4, tp=args.tp):
        print(f"{hit.score:.2f}  {hit.tp:6s} {hit.source} § {hit.section}")


if __name__ == "__main__":
    main()
