import os
import sys


def walk(root: str, prefix: str = "") -> None:
    entries = sorted(
        os.listdir(root),
        key=lambda s: (not os.path.isdir(os.path.join(root, s)), s.lower()),
    )

    for i, name in enumerate(entries):
        path = os.path.join(root, name)
        is_last = i == len(entries) - 1

        connector = "└── " if is_last else "├── "
        print(prefix + connector + name)

        if os.path.isdir(path) and not os.path.islink(path):
            extension = "    " if is_last else "│   "
            walk(path, prefix + extension)


def main() -> None:
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    print(root)
    walk(root)
