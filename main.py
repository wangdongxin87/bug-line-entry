"""Self-incriminating bug report subject line.

Draft thinking: the subject line must read like a real bug
ticket while making it obvious the reporter caused it. The
cleanest structure is complaint first, confession second:
the app did exactly what the button said, and the reporter
pressed it out of curiosity. Curiosity is the most honest
and funniest motive, because everyone has done it.
"""

import os

# Final line: the app obeyed; the reporter was just checking.
LINE = (
    "Bug: app permanently deleted all my work after I clicked "
    "'Delete all my work' to see if it would."
)

MAX_CHARS = 160


def main() -> None:
    # One subject line, readable in one breath.
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
