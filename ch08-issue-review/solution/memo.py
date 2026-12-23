#!/usr/bin/env python3
"""memo-cli: 터미널에서 쓰는 간단한 메모 도구."""
import json
import os
import sys

DATA = os.environ.get("MEMO_FILE", os.path.expanduser("~/.memo.json"))


def load():
    if not os.path.exists(DATA):
        return []
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)


def save(memos):
    with open(DATA, "w", encoding="utf-8") as f:
        json.dump(memos, f, ensure_ascii=False, indent=2)


def add(memos, text):
    memos.append({"id": len(memos) + 1, "text": text, "done": False})
    return memos[-1]


def done(memos, memo_id):
    for m in memos:
        if m["id"] == memo_id:
            m["done"] = True
            return m
    return None


def search(memos, word):
    return [m for m in memos if word in m["text"]]


def parse_id(text):
    try:
        return int(text)
    except ValueError:
        return None


def main(argv):
    if len(argv) < 2 or argv[1] not in ("add", "list", "done", "search"):
        print("usage: memo.py add <text> | list | done <id> | search <word>")
        return 1
    memos = load()
    if argv[1] == "add":
        m = add(memos, " ".join(argv[2:]))
        save(memos)
        print(f"added {m['id']}")
    elif argv[1] == "list":
        for m in memos:
            print(f"{m['id']:>3} [{'x' if m['done'] else ' '}] {m['text']}")
    elif argv[1] == "search":
        for m in search(memos, " ".join(argv[2:])):
            print(f"{m['id']:>3} [{'x' if m['done'] else ' '}] {m['text']}")
    else:
        memo_id = parse_id(argv[2] if len(argv) > 2 else "")
        if memo_id is None:
            print("error: id must be a number", file=sys.stderr)
            return 1
        if done(memos, memo_id) is None:
            print("no such memo")
            return 1
        save(memos)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
