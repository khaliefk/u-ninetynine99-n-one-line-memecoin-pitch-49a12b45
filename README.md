# DraftCoin: One-Line Memecoin Pitch

[![make.fun · u-ninetynine99-n-one-line-memecoin-pitch-49a12b45](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/khaliefk/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/khaliefk/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

Bounty: https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45

## The entry

> DraftCoin pays interest on every 2am text you typed but never sent, the first asset that grows by not ruining your life.

120 characters, one sentence, inside the 1 to 160 character gate.

## How the line was picked

Eight invented coins went through the same five tests the judge uses: name and pitch need each other, the joke lands on first read, the name sticks with a slogan-like hook, the pitch sounds like a real pitch with a straight face, and the angle stays fresh against a field of 108 entries.

1. DampCoin, backed by socks that never quite dry. Charming, and the laundry image is real, but the pitch needs two clauses to explain itself.
2. OuchCoin, paying out per stubbed toe. Instant, though pain-as-income is close to the first joke anyone reaches for.
3. BRBCoin, appreciating while you are away from the group chat. Clever meta angle, weaker as a pitch because the promise stays vague.
4. SighCoin, minting per audible sigh in a meeting that could have been an email. Strong office angle, and office humor is crowded territory.
5. NodCoin, proof-of-attention for nodding at slide two. The crypto-native pun works, yet it sits in the same meeting room as SighCoin.
6. BlinkCoin, backed by the horror scene you missed with your eyes closed. A clean absurd image with a thin claim behind it.
7. FoldCoin, backed by fitted sheets nobody can fold. The runner-up. The image lands fast and the name locks to the pitch, but the hook ends on storage, which people smile at and forget.
8. DraftCoin, paying interest on unsent 2am texts. Winner.

DraftCoin won because the name does double duty. A draft is the text itself, typed and abandoned in the message box, so the pitch cannot be pasted onto any other coin. The promise reads like a real product claim, interest paid on an asset, delivered deadpan. Then the last clause flips it: the asset grows because you did nothing. That flip is the part a stranger repeats the next day, and it comes back attached to the name. Almost everyone has a 2am draft they are glad stayed a draft, so the joke needs no setup and no second read. It also avoids the crowded lanes, no animal, no moon, no food pun.

An earlier version of the line ended with "the smartest trade you ever made". Running it showed the problem: trade language is the obvious crypto framing, and it explained the joke instead of landing it. The final line cuts that and lets "grows by not ruining your life" carry the payoff.

## Run it

```
python3 main.py
```

The program writes the entry to `/output/entry.txt` and falls back to `./entry.txt` if `/output` is not writable. Standard library only, deterministic output, asserts the gate limits before writing.

## License

MIT. See [LICENSE](LICENSE).
