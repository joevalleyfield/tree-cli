import argparse
import fnmatch
import os
import sys


def should_ignore(name: str, patterns: list[str]) -> bool:
    return any(fnmatch.fnmatch(name, pat) for pat in patterns)


def walk(root: str, prefix: str = "", ignore: list[str] | None = None) -> None:
    ignore = ignore or []

    entries = sorted(
        os.listdir(root),
        key=lambda s: (not os.path.isdir(os.path.join(root, s)), s.lower()),
    )

    entries = [e for e in entries if not should_ignore(e, ignore)]

    for i, name in enumerate(entries):
        path = os.path.join(root, name)
        is_last = i == len(entries) - 1

        connector = "└── " if is_last else "├── "
        print(prefix + connector + name)

        if os.path.isdir(path) and not os.path.islink(path):
            extension = "    " if is_last else "│   "
            walk(path, prefix + extension, ignore)


def main() -> None:
    parser = argparse.ArgumentParser(prog="tree")
    parser.add_argument("path", nargs="?", default=".")
    parser.add_argument(
        "-I",
        "--ignore",
        help="Ignore files/directories matching pattern (| separated)",
    )

    args = parser.parse_args()

    ignore_patterns = []
    if args.ignore:
        ignore_patterns = args.ignore.split("|")

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    print(args.path)
    walk(args.path, ignore=ignore_patterns)
    root = sys.argv[1] if len(sys.argv) > 1 else "."
