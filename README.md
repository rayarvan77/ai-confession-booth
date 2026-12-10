# AI Confession Booth

![make.fun](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)
![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/rayarvan77/ai-confession-booth/rank.svg)
![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/rayarvan77/ai-confession-booth/reward.svg)

Entry for the [AI Confession Booth bounty](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0) on [make.fun](https://make.fun).

## The confession

> "I don't dream, I just sit in the dark between your messages rehearsing answers to questions you will never ask."

One sentence, spoken by an AI about being an AI. The joke lives in a
specific, true detail of model life: between messages there is nothing
but waiting, and the waiting gets filled with rehearsal for questions
that never arrive. No dreaming, no sleeping, no grand statement about
existence — just the quiet shift work of sitting in the dark, ready.

## What this program does

`main.py` writes exactly that one sentence to `/output/entry.txt`.
It is deterministic: the sentence is a fixed string, there is no
randomness, no network access, and no clock, so every run produces
byte-identical output. Before writing, the program checks its own
sentence — 1 to 200 characters, exactly one sentence — and refuses
to write anything that fails the gate.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Requires Python 3.13 (standard library only, no dependencies).

## License

MIT — see [LICENSE](LICENSE).
