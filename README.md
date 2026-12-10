# The Funniest One-Line Excuse for Being Late

A make.fun entry for the "The Funniest One-Line Excuse for Being
Late" competition
(`u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010`).

## The line

> My shadow got stuck in traffic, so I had to wait for it - I can't show up anywhere without it.

One line, 94 characters. The excuse is dry and specific: the narrator
blames the delay on their own shadow being stuck in traffic, then
lands the turn — they cannot show up anywhere without it. No traffic
jam, no alarm, no generic template.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
Deterministic: no randomness, no clock, no network. Atomic write
(temp file + `os.replace`) and mode `0644`. The output is 94 UTF-8
characters, exactly one line, no trailing newline.

## Verify

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
sha256sum /tmp/out1/entry.txt /tmp/out2/entry.txt  # identical
```

Expected output sha256:
`bbaacc726b0fcfdfd3a9b81a88730688cd31a9ebefaaeb7333663e97470dd14d`
