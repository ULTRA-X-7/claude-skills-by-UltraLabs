#!/usr/bin/env python3
"""pull_niche: run smallwins for named sub-niches from a queries JSON file.

Usage:
  python pull_niche.py <queries.json> <out folder> name1 [name2 ...]

Each sub-niche is saved as <out>/<name>.json with every video checked, any
channel size. A <name>.done file marks a finished pull, so a rerun skips it.
Created by <your brand>. Free to use, not for sale.
"""
import json
import os
import subprocess
import sys
import tempfile

here = os.path.dirname(os.path.abspath(__file__))


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    queries = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    for name in sys.argv[3:]:
        done = os.path.join(out, name + ".done")
        if os.path.exists(done):
            print(name, "already done")
            continue
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
            f.write("\n".join(queries[name]))
            qfile = f.name
        r = subprocess.run([sys.executable, os.path.join(here, "smallwins.py"), "--file", qfile,
                            "--per", "40", "--top", "1", "--json-all", os.path.join(out, name + ".json")],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        os.unlink(qfile)
        first = (r.stdout.splitlines() or ["no output"])[0]
        print(name, "|", first)
        if os.path.exists(os.path.join(out, name + ".json")):
            open(done, "w").write(first)


if __name__ == "__main__":
    main()
