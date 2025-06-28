#!/usr/bin/env python3
import argparse
from pathlib import Path
from .storage import Storage


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="snip", description="Snippets Box CLI")
    sub = p.add_subparsers(dest="cmd")

    add_p = sub.add_parser("add", help="Add a new snippet")
    add_p.add_argument("--title", required=True)
    add_p.add_argument("--lang", default="text")
    add_p.add_argument("--tags", default="")
    add_p.add_argument("--file", required=True)
    add_p.add_argument("--notes", default="")

    sub.add_parser("list", help="List snippets")

    show_p = sub.add_parser("show", help="Show a snippet by id")
    show_p.add_argument("id", type=str)

    search_p = sub.add_parser("search", help="Search snippets")
    search_p.add_argument("query", type=str)

    return p


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    home = Path.home() / ".snippets-box"
    store = Storage(home / "snippets.jsonl")

    if args.cmd == "add":
        content = Path(args.file).read_text(encoding="utf-8")
        item = store.add(
            title=args.title,
            lang=args.lang,
            tags=[t for t in args.tags.split(",") if t],
            notes=args.notes,
            content=content,
        )
        print(item["id"])  # print id for convenience
        return 0
    elif args.cmd == "list":
        for it in store.iter():
            print(f"{it['id']}\t{it['title']}\t{','.join(it['tags'])}")
        return 0
    elif args.cmd == "show":
        it = store.get(args.id) or next((x for x in store.iter() if x['id'].startswith(args.id)), None)
        if not it:
            print("not found")
            return 1
        print(it["content"])
        return 0
    elif args.cmd == "search":
        for it in store.search(args.query):
            print(f"{it['id']}\t{it['title']}")
        return 0
    else:
        parser.print_help()
        return 0


if __name__ == "__main__":
    raise SystemExit(main())

