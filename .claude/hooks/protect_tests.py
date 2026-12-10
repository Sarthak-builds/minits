#!/usr/bin/env python3
"""PreToolUse(Edit|Write|Bash) hook: protect tests. Exit 2 = block.

Blocks: deleting test files, adding skip/xfail/only markers to tests,
removing whole test functions via Edit.
"""

import json
import re
import sys

TEST_PATH = re.compile(r"(^|[\\/])(tests?[\\/]|test_[^\\/]*\.py$|[^\\/]*_test\.py$|[^\\/]*\.(test|spec)\.[jt]sx?$)")
WEAKEN = re.compile(
    r"(@pytest\.mark\.(skip|skipif|xfail)\b|pytest\.(skip|xfail)\(|\bunittest\.skip|\.only\(|\b(it|test|describe)\.skip\(|\bxit\(|\bxdescribe\()"
)
TEST_DEF = re.compile(r"^\s*(async\s+)?def\s+test_\w+", re.MULTILINE)


def block(msg: str) -> int:
    print(f"Blocked by protect_tests: {msg}", file=sys.stderr)
    return 2


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    tool = data.get("tool_name", "")
    ti = data.get("tool_input") or {}

    if tool == "Bash":
        cmd = ti.get("command", "")
        if re.search(r"\b(rm|del|Remove-Item|git\s+rm)\b[^\n]*(tests?[\\/]|test_\w+\.py|_test\.py|\.(test|spec)\.)", cmd):
            return block("deleting test files")
        return 0

    path = ti.get("file_path", "")
    if not TEST_PATH.search(path):
        return 0

    if tool == "Write":
        if WEAKEN.search(ti.get("content", "")):
            return block("skip/xfail/only marker in test file")
    elif tool == "Edit":
        old, new = ti.get("old_string", ""), ti.get("new_string", "")
        if WEAKEN.search(new) and not WEAKEN.search(old):
            return block("adding skip/xfail/only marker")
        if len(TEST_DEF.findall(old)) > len(TEST_DEF.findall(new)):
            return block("removing a test function")
    return 0


if __name__ == "__main__":
    sys.exit(main())
