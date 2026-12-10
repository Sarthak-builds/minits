#!/usr/bin/env python3
"""PostToolUse(Edit|Write) hook: format + lint the edited Python file with ruff.

Exit 2 with ruff output on stderr if lint errors remain, so the agent fixes them.
Silently skips non-Python files or when uv/ruff is unavailable.
"""

import json
import shutil
import subprocess
import sys


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    path = (data.get("tool_input") or {}).get("file_path", "")
    if not path.endswith(".py") or ".claude" in path.replace("\\", "/").split("/"):
        return 0
    uv = shutil.which("uv")
    if not uv:
        return 0
    base = [uv, "run", "--quiet", "ruff"]
    subprocess.run([*base, "format", path], capture_output=True, text=True)
    res = subprocess.run([*base, "check", "--fix", path], capture_output=True, text=True)
    if res.returncode != 0:
        print(res.stdout + res.stderr, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
