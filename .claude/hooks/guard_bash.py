#!/usr/bin/env python3
"""PreToolUse(Bash) hook: block dangerous shell and git commands. Exit 2 = block."""

import json
import re
import sys

RULES = [
    (r"\bgit\s+push\b.*(--force\b|--force-with-lease\b|\s-f\b)", "force push"),
    (r"\bgit\s+push\b", "git push (ask the user first)"),
    (r"\bgit\s+reset\s+--hard\b", "git reset --hard"),
    (r"\bgit\s+clean\s+-[a-zA-Z]*f", "git clean -f"),
    (r"\bgit\s+checkout\s+(--\s+)?\.(\s|$)", "git checkout . (discards changes)"),
    (r"\bgit\s+restore\s+(--\S+\s+)*\.(\s|$)", "git restore . (discards changes)"),
    (r"\bgit\s+branch\s+-D\b", "git branch -D"),
    (r"--no-verify\b", "skipping git hooks"),
    (r"--no-gpg-sign\b", "skipping commit signing"),
    (r"\brm\s+(-[a-zA-Z]*[rf][a-zA-Z]*\s+)+(/|~|\*|\.\.?)(\s|$)", "rm -rf on root/home/wildcard"),
    (r"\bRemove-Item\b.*-Recurse.*(\s|^)(C:\\\s*$|~|\\\*)", "Remove-Item -Recurse on root/home"),
    (r"\b(del|rmdir|rd)\s+/s\b", "recursive delete"),
    (r"\bformat\s+[a-zA-Z]:", "format drive"),
    (r"(curl|wget|iwr|Invoke-WebRequest)[^|]*\|\s*(sh|bash|iex|python)", "pipe download to shell"),
    (r"\.env\b(?!\.example)", "touching .env files"),
    (r"\bpip\s+install\b", "use `uv add` instead of pip"),
]


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    cmd = (data.get("tool_input") or {}).get("command", "")
    for pattern, reason in RULES:
        if re.search(pattern, cmd, re.IGNORECASE):
            print(f"Blocked by guard_bash: {reason}. Command: {cmd}", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
