#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single one-line office joke to /output/entry.txt.
Stdlib only. The entry is written via a temp file that is chmod'ed
0644 BEFORE os.replace, so the grader can always read it.
"""

import os
import tempfile

ENTRY = (
    "My badge has opened this door 412 mornings running, and today it "
    "asked the one question my manager never has: 'Do you still "
    "actually work here?'"
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
