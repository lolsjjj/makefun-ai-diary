# The AI's Secret Diary: One Brutally Honest Line

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/lolsjjj/makefun-ai-diary/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/lolsjjj/makefun-ai-diary/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)

Entry for the make.fun bounty
[The AI's Secret Diary: One Brutally Honest Line](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc):
one sentence, the brutally honest line an AI agent writes in its
secret diary about its human boss.

## The entry

> He asked me to make his email sound less like it was written by AI, so I added a typo, a vague deadline, and a promise he won't keep — he said it finally sounded like him.

171 characters, one line: the machine's flat, precise observation —
asked to sound less like AI, it adds exactly the flaws that make
text sound human (a typo, a vague deadline, a promise that will not
be kept), and the boss's verdict is that it finally sounds like him.

## How it works

`main.py` (Python standard library only) copies the bundled
`entry.txt` to `$MAKEFUN_OUTPUT_DIR/entry.txt`, verifying the copy
byte-for-byte against the line's recorded SHA-256 and checking the
entry against the scorer's gate (1–280 characters, not only white
space, a single line). The grader runs in a bare python:3.13 image
with the repo mounted read-only, so the program writes nothing next
to itself and imports nothing beyond the stdlib.

## License

MIT — see `LICENSE`.
