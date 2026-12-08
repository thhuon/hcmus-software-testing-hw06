#!/usr/bin/env python3
"""Change or stage one pool's part of the shared Postman collection, without touching the other pools.

The collection postman/HW06_EShop_API.postman_collection.json is one JSON file shared by the pools
(CLAUDE.md › Parallel sessions). Each pool owns one top-level folder and the collection variables with its
prefix (a…, b…, c…). Two sessions may work on it at the same time, so:

  put   – write a pool's folder and variables into the working file, under an exclusive lock (flock), after
          re-reading the file: only that folder and those variables change.
  stage – put into the git index a version of the file that is HEAD's version with only that pool's folder and
          variables taken from the working file. The working file is not touched, so the other pool's
          unfinished changes stay out of the commit. Then `git commit` commits exactly that pool's change.
  show  – print the pool's folder names and variable keys of the working file (a quick check).

Usage:
  python3 scripts/collection_pool.py put   <pool b|c> <fragment.json>
  python3 scripts/collection_pool.py stage <pool b|c>
  python3 scripts/collection_pool.py show  <pool b|c>

fragment.json = {"folder": <the pool's top-level folder item>, "variable": [<the pool's variables>]}.
The folder's name must be the pool's folder name; every variable key must start with the pool's prefix.
"""
import fcntl
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REL = "postman/HW06_EShop_API.postman_collection.json"
PATH = os.path.join(ROOT, REL)
LOCK = "/tmp/hw06-collection.lock"
POOLS = {"a": "Pool A – FR-03 Forgot password and reset",
         "b": "Pool B – FR-08 Checkout",
         "c": "Pool C – FR-15 Product management"}


def dump(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def merge(base, folder, variables, pool):
    name = POOLS[pool]
    items = [i for i in base.get("item", []) if i.get("name") != name]
    # keep the pools in A, B, C order
    items.append(folder)
    order = list(POOLS.values())
    items.sort(key=lambda i: order.index(i["name"]) if i.get("name") in order else len(order))
    base["item"] = items
    others = [v for v in base.get("variable", []) if not v.get("key", "").startswith(pool)]
    # keep the variables grouped by pool, in A, B, C order, so stage and put give the same file
    merged = others + variables
    rank = {p: n for n, p in enumerate(POOLS)}
    merged.sort(key=lambda v: rank.get(v.get("key", "")[:1], len(rank)))
    base["variable"] = merged
    return base


def own_part(data, pool):
    folder = next((i for i in data.get("item", []) if i.get("name") == POOLS[pool]), None)
    variables = [v for v in data.get("variable", []) if v.get("key", "").startswith(pool)]
    return folder, variables


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("put", "stage", "show") or sys.argv[2] not in ("b", "c"):
        sys.exit(__doc__)
    cmd, pool = sys.argv[1], sys.argv[2]
    with open(LOCK, "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        data = json.load(open(PATH, encoding="utf-8"))
        if cmd == "show":
            folder, variables = own_part(data, pool)
            print("folder:", folder["name"] if folder else None,
                  "| sub-folders:", [i["name"] for i in folder.get("item", [])] if folder else [])
            print("variables:", [v["key"] for v in variables])
            return
        if cmd == "put":
            frag = json.load(open(sys.argv[3], encoding="utf-8"))
            folder, variables = frag["folder"], frag.get("variable", [])
            if folder.get("name") != POOLS[pool]:
                sys.exit(f"error: the folder must be named {POOLS[pool]!r}")
            bad = [v.get("key") for v in variables if not v.get("key", "").startswith(pool)]
            if bad:
                sys.exit(f"error: variable keys without the prefix {pool!r}: {bad}")
            tmp = PATH + ".tmp"
            open(tmp, "w", encoding="utf-8").write(dump(merge(data, folder, variables, pool)))
            os.replace(tmp, PATH)
            print(f"put: {POOLS[pool]} and {len(variables)} variables written to {REL}")
            return
        # stage: HEAD's file + this pool's part of the working file
        head = json.loads(subprocess.run(["git", "-C", ROOT, "show", f"HEAD:{REL}"], check=True,
                                         capture_output=True, text=True).stdout)
        folder, variables = own_part(data, pool)
        if folder is None:
            sys.exit(f"error: no folder {POOLS[pool]!r} in the working file")
        blob = dump(merge(head, folder, variables, pool))
        sha = subprocess.run(["git", "-C", ROOT, "hash-object", "-w", "--stdin"], input=blob, check=True,
                             capture_output=True, text=True).stdout.strip()
        subprocess.run(["git", "-C", ROOT, "update-index", "--cacheinfo", f"100644,{sha},{REL}"], check=True)
        print(f"stage: {REL} staged with HEAD + {POOLS[pool]} ({len(variables)} variables); working file unchanged")


if __name__ == "__main__":
    main()
