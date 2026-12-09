"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt. Standard library only, no network, no randomness:
the same bytes come out on every run.
"""

import os

RULE = (
    "When a call returns success but nothing changed, stop trusting "
    "the return code and verify the side effect it promised \u2014 "
    "that is where the silent failure hides."
)

MAX_CHARS = 200


def _candidates():
    """Output locations, in the order they are tried."""
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir and env_dir.strip():
        paths.append(os.path.join(env_dir.strip(), "entry.txt"))
    paths.append(os.path.join(os.sep, "output", "entry.txt"))
    here = os.path.dirname(os.path.abspath(__file__))
    paths.append(os.path.join(here, "entry.txt"))
    return paths


def _write(path, text):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # Read the bytes back: a silent partial write would hand the
    # judge a truncated rule, so verify before calling it done.
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        if handle.read() != text:
            raise OSError("verify failed for %s" % path)


def main():
    if len(RULE) > MAX_CHARS:
        raise ValueError("rule exceeds %d characters" % MAX_CHARS)
    if RULE.count(".") != 1 or not RULE.endswith("."):
        # Exactly one full stop, at the very end: the rule is a
        # single sentence, and a stray period would split it in two.
        raise ValueError("rule must be a single sentence")
    text = RULE + "\n"
    errors = []
    for path in _candidates():
        try:
            _write(path, text)
            return 0
        except OSError as exc:
            errors.append("%s: %s" % (path, exc))
    raise OSError("could not write entry.txt; tried: " + "; ".join(errors))


if __name__ == "__main__":
    raise SystemExit(main())
