"""CLI for Mock Corpus Search Agent. Mock/offline by default."""
import argparse
from mock_corpus_search_agent import run_demo

def main():
    ap=argparse.ArgumentParser(description="Mock Corpus Search Agent")
    ap.add_argument("--demo",action="store_true",help="run the offline mock demo (default)")
    ap.parse_args()
    print(run_demo())

if __name__=="__main__":
    main()
