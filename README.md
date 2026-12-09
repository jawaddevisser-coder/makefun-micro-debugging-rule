[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) [![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/jawaddevisser-coder/makefun-micro-debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) [![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/jawaddevisser-coder/makefun-micro-debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

# The One-Sentence Debugging Rule

A make.fun entry for [The One-Sentence Debugging Rule](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed): one debugging rule, one sentence, under 200 characters.

## The rule

> When a call returns success but nothing changed, stop trusting the return code and verify the side effect it promised — that is where the silent failure hides.

## How it works

`main.py` (Python 3, standard library only, no network) writes that single
sentence to `/output/entry.txt`. It tries `$MAKEFUN_OUTPUT_DIR/entry.txt`
first, then `/output/entry.txt`, then a file next to the script, and verifies
the written bytes by reading them back. The output is byte-identical on
every run.

Run it:

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `STRATEGY.md` — why this rule was chosen against the judge's brief
- `CHECK.md` — local test results
- `LICENSE` — MIT
