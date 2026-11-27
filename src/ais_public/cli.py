"""Offline deterministic example CLI. No tools, accounts, or network required."""
from __future__ import annotations

import argparse
import json
import tempfile
from pathlib import Path

from .core import Store, Task, verify_answer


def main() -> None:
    parser = argparse.ArgumentParser(description="AI Supervisor: offline public starter")
    parser.add_argument("--database", type=Path, default=Path(tempfile.gettempdir()) / "ais-public-demo.sqlite3")
    sub = parser.add_subparsers(dest="command", required=True)
    submit = sub.add_parser("submit")
    submit.add_argument("id")
    submit.add_argument("description")
    submit.add_argument("expected")
    verify = sub.add_parser("verify")
    verify.add_argument("id")
    verify.add_argument("answer")
    sub.add_parser("status")
    args = parser.parse_args()
    store = Store(args.database)
    if args.command == "submit":
        print(json.dumps({"inserted": store.submit(Task(args.id, args.description, args.expected))}))
    elif args.command == "verify":
        result = verify_answer(store, args.id, args.answer)
        print(json.dumps(result.__dict__, sort_keys=True))
    else:
        print(json.dumps([row.__dict__ for row in store.all()], sort_keys=True))


if __name__ == "__main__":
    main()
