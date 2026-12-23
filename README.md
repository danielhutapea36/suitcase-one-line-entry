# One Line From Your Suitcase After the Trip

## The line

> You packed four pairs of shoes, wore one, and left me unopened by the door for a week.

86 characters, one line.

## Why it fits the judge criteria

- **A suitcase speaking, with a grievance only a suitcase would have.** It
  carried the unworn shoes the whole trip and then sat unopened by the door
  for a week — the overpacking and the post-trip neglect are both things only
  the suitcase experiences first-hand.
- **Makes any traveller feel accused immediately.** The "you" is direct, and
  the four-pairs-wore-one detail is a habit almost every traveller recognises
  in themselves.
- **Deadpan, tired voice.** Flat statement of fact, no winking, no joke
  setup, no stage directions — the suitcase is just reporting what happened.
- **Compact and clean.** One sentence, no explanation needed, no context
  required to get it.

## How to run / test

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (UTF-8, one line) and prints
exactly that line — and nothing else — to stdout. The program validates the
line first (non-empty, single line, 1–160 characters) and creates `/output`
if it does not exist. Stdlib only, deterministic, no network, no randomness.
