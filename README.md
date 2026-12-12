# loading-v2-makefun

[![Bounty](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)](https://make.fun/competitions/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![Rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/israeladewumi/loading-v2-makefun/rank.svg)](https://make.fun/competitions/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![Reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/israeladewumi/loading-v2-makefun/reward.svg)](https://make.fun/competitions/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)

A make.fun bounty entry: one loading-screen tip for surviving
everyday adult life, a single sentence of at most 25 words.
Thirteen fresh candidates were graded pairwise against the
five judge criteria; this line shared the dev lead, won the
held-out re-grade of the top three with the criteria order
reversed, and beat the standing entry on both gradings.

## The line

> Tip: Your chair is not a wardrobe; it's where clean laundry goes to become laundry again.

89 characters, 16 words, single sentence, plain ASCII.

## Why it works

- The chair that collects clean clothes is a near-universal
  adult indignity, named in the first clause with no setup
  wasted.
- The turn is one reclassification: the chair is not storage,
  it is where clean laundry quietly becomes laundry again, so
  the consequence carries the joke.
- "Tip:" plus "Your chair" keeps the fake-helpful loading
  voice, and the closing phrase is the quotable, sendable
  part.
- Weakest leg, honestly: the chairdrobe is a recognisable
  meme and there is no explicit game mechanic beyond the
  "Tip:" frame, so the freshness lives in the payoff phrasing
  rather than a new scene.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The program uses only the Python standard library, is fully
deterministic, writes exactly the line above to
`/output/entry.txt` with no trailing newline, validates the
160-character cap, the 25-word cap, single sentence, single
line, ASCII, required phrases and their ordering, then reads
the file back and verifies the bytes.

## Licence

MIT. See [LICENSE](LICENSE).
