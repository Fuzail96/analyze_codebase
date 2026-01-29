import os
import json
from pathlib import Path
from repo_loader import prepare_codebase
from loader import load_codebase
from extractor import analyze_chunk
from splitter import split_documents

def main(source: str, output_path: str):
    codebase_path = prepare_codebase(source)
    files = load_codebase(codebase_path)
    docs = list(files.values())

    chunks = split_documents(docs)

    results = []
    for chunk in chunks:
        res = analyze_chunk(chunk)
        if res:
            results.append(res)

    Path(os.path.dirname(output_path)).mkdir(parents=True, exist_ok=True)

    # Write final JSON
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    main(args.source, args.output)

