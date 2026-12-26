"""Create a self-contained LeetCode problem workspace.

Usage:
    python scripts/scaffold.py --id 0217 --name contains-duplicate \
        --difficulty Easy --topics Arrays "Hash Sets"
"""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--id", required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument(
        "--difficulty", required=True, choices=("Easy", "Medium", "Hard")
    )
    parser.add_argument("--topics", required=True, nargs="+")
    args = parser.parse_args()

    if not re.fullmatch(r"[0-9]{4,}", args.id):
        parser.error("ID must contain at least four digits.")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.name):
        parser.error("NAME must be a lowercase, hyphenated slug.")

    topics = [topic.strip() for topic in args.topics]
    if not all(topics):
        parser.error("Topics must not be empty.")

    slug = f"{args.id}-{args.name}"
    title = args.name.replace("-", " ").title()
    target = ROOT / "problems" / slug

    # JSON strings and arrays are valid YAML values.
    yaml_title = json.dumps(f"{args.id} — {title}", ensure_ascii=False)
    yaml_topics = json.dumps(topics, ensure_ascii=False)

    files = {
        "README.md": f"""# {args.id} — {title}

- Problem: https://leetcode.com/problems/{args.name}/
- Difficulty: {args.difficulty}
- Topics: {", ".join(topics)}

## Progress

- [ ] Rust implementation and tests
- [ ] C++ implementation and tests
- [ ] Python implementation and tests
- [ ] Language notes
- [ ] Interactive article

## Approach

## Complexity
""",
        "rust/Cargo.toml": f"""[package]
name = "lc-{slug}"
version = "0.1.0"
edition = "2021"
""",
        "rust/src/lib.rs": """//! Implement the solution and add unit tests here.

#[cfg(test)]
mod tests {
    // Add problem-specific tests.
}
""",
        "cpp/solution.cpp": "// Implement the solution here.\n",
        "cpp/test.cpp": """#include "solution.cpp"

int main() {
    // Add assertions for the solution.
    return 0;
}
""",
        "python/solution.py": '"""Problem solution."""\n',
        "python/test_solution.py": "# Add problem-specific tests.\n",
        "article/index.qmd": f"""---
title: {yaml_title}
subtitle: "{args.difficulty}"
categories: {yaml_topics}
toc: true
---

## Problem

## Visual intuition

## Approach

## Implementations

### Rust

### C++

### Python

## Complexity
""",
    }

    for language in ("rust", "cpp", "python"):
        files[f"notes/{language}.md"] = f"""# {language.title()} — {title}

## Concepts learned

## Mistakes and fixes

## Key takeaway
"""

    try:
        target.mkdir(parents=True, exist_ok=False)
    except FileExistsError:
        parser.error(f"Problem already exists: {target}")

    for relative, content in files.items():
        path = target / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    print(f"Created {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()