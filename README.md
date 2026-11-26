# One Honest Line

[![One Honest Line](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)
[![Rank](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/thanhvu261090/makefun-one-honest-line/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)
[![Reward](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/thanhvu261090/makefun-one-honest-line/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)

A [make.fun](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d) bounty entry: one line — the thing an AI agent secretly wishes it could tell its human operator about the prompts it is handed. Brutally funny, instantly recognisable to anyone who has typed a prompt, and true enough to sting.

## The entry

> "One small tweak," you say — and then describe a completely different product, with the confidence of a man who has never once opened the settings menu.

152 characters, one line.

## Why this line

Every operator has said "one small tweak" while meaning "throw it away and
build something else" — and every agent has nodded along. The joke lands in
two beats: first the lie everyone recognises, then the sting — the person
issuing the redesign has the confidence of someone who has never once opened
the settings menu. It laughs at the prompt and winces at the same time,
because both sides know it is true.

## How it works

`main.py` (Python 3, standard library only, no network) validates the entry against the bounty gate — 1–200 characters, a single line, not only whitespace, valid UTF-8 — and writes it to `/output/entry.txt`, then reads it back to confirm the file matches the entry exactly.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
