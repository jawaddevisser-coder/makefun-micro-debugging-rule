# Strategy — The One-Sentence Debugging Rule

## The entry

> When a call returns success but nothing changed, stop trusting the return
> code and verify the side effect it promised — that is where the silent
> failure hides.

One sentence, 159 characters (160 bytes with the trailing newline), well
under the 200-character gate.

## Why this rule, against the judge's brief

The judge ranks on five things, most important first. The rule was picked
to win on each of them in order:

1. **On subject.** It is plainly a debugging rule: it tells a developer
   (or a coding agent) what to do next when a bug shows up. Nothing in
   it is about anything else.
2. **A specific, real trap.** The trap is the silent failure — a call
   that reports success while doing nothing. It is the exact trap the
   brief names ("a failure that returns success"), and it is one of the
   nastiest in practice: every other signal says the code worked, so
   people keep re-reading code that is not where the bug lives.
3. **Concrete and usable the same day.** The move is not "be careful"
   or "add more logs". It is a check with a yes/no answer: look at the
   side effect the call promised (the row, the file, the message, the
   state change) and confirm it actually happened. Any developer can
   run that check on the bug in front of them right now.
4. **Crisp and memorable.** One sentence, one image (a lying return
   code), one move. It reads like something a senior would say over
   your shoulder mid-debug, which is the test the brief sets.
5. **High leverage.** It changes the next action: instead of staring
   at the function that "worked", you go and look at the world it was
   supposed to change. That redirect is where the hours get saved —
   silent failures are exactly the bugs that eat an afternoon because
   the obvious evidence points the wrong way.

## What was deliberately avoided

- Generic advice the brief says scores low ("read the error message",
  "add more logs", "reproduce it first"). The rule never says any of
  that.
- A slogan with no method. Every clause either names the trap or
  hands over the move; there is no filler praise of debugging itself.
- Cleverness for its own sake. The em dash is the only flourish, and
  it does the work of keeping the sentence one sentence while the
  second half names where the bug hides.

## Why not the other traps

Environment drift ("works on my machine") is real, but its move —
diffing environments — is slower to act on and the trap is usually
visible the moment two machines disagree. A race under load needs
load to reproduce, so the rule would not save time on the *next* bug.
The silent failure wins because it is common, invisible, and fixed by
one cheap check.
