# CHECK.md — local test results

Date: 2026-12-09 (WIB). All commands run from `cwd=/` against a
read-only copy of `main.py`.

## Rule text (from the produced `entry.txt`)

> When a call returns success but nothing changed, stop trusting the return code and verify the side effect it promised — that is where the silent failure hides.

- Characters excluding trailing newline: 159 (gate: 1–200)
- Characters including trailing newline: 160
- Bytes (UTF-8): 162
- Full stops: 1 (single sentence)
- Non-whitespace content: yes

## Runs as `nobody` (read-only copy, `$MAKEFUN_OUTPUT_DIR` set)

- Run 1: exit 0
- Run 2: exit 0
- SHA-256 of `/output/entry.txt` after both runs:
  `ad8144566f336618c20f7810db3babab8729942f81113171f5dd48ced44679a4`
- Both runs byte-identical.

## Run with no network (`unshare -n`)

- Exit 0, same SHA-256 as above.
- `main.py` imports only `os`; no socket/urllib/requests/subprocess
  usage (verified by grep).

## Run without `$MAKEFUN_OUTPUT_DIR` (fallback to `/output`)

- Exit 0, wrote `/output/entry.txt` with the same SHA-256.
- Test artefacts in `/output` and `/tmp` were removed afterwards;
  the entry directory itself contains no `entry.txt`.

## Freshness

- `.makefun/freshness.json`: 287 bytes, drand quicknet round 34660099
  (2026-12-09 02:34:21 UTC), after the competition opened
  (2026-12-09T00:15:05Z). Signature 96 hex, chain 64 hex.
