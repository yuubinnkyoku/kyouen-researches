#!/usr/bin/env python3
"""Emit a C++ header from the deterministic behavior-table JSON."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    document = json.loads(args.table.read_bytes())
    rows = document["behaviors"]
    lines = [
        "#pragma once",
        "#include <vector>",
        "struct AbstractBehavior {",
        "    int g;",
        "    int depth;",
        "    bool is_a;",
        "    int witness_class;",
        "    int witness_state;",
        "    std::vector<int> children;",
        "};",
        "inline const std::vector<AbstractBehavior> kBehaviors = {",
    ]
    for row in rows:
        children = ", ".join(str(child) for child in row["children"])
        lines.append(
            f"    {{{row['g']}, {row['depth']}, {str(row['is_a']).lower()}, "
            f"{row['witness_class']}, {row['witness_state']}, {{{children}}}}},"
        )
    lines.extend(["};", ""])
    args.output.write_bytes("\n".join(lines).encode("utf-8"))
    print(f"behaviors={len(rows)} header={args.output}")


if __name__ == "__main__":
    main()
