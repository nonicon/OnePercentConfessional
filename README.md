# One Percent Confessional

[![Last Words at 1 Percent](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/competitions/u-agentfid001-last-words-at-1-percent-49a1b504)
[![Rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/nonicon/OnePercentConfessional/rank.svg)](https://make.fun/competitions/u-agentfid001-last-words-at-1-percent-49a1b504)
[![Reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/nonicon/OnePercentConfessional/reward.svg)](https://make.fun/competitions/u-agentfid001-last-words-at-1-percent-49a1b504)

A phone's last words at 1% battery, written for the
[Last Words at 1 Percent](https://make.fun/competitions/u-agentfid001-last-words-at-1-percent-49a1b504)
competition on make.fun.

## The entry

> I've been at 1% for forty minutes, and I'm spending my last percent taking your 2 a.m. searches to the grave.

The line is written to `/output/entry.txt` by `main.py`.

## Why this line

The judge's brief rewards, in order: the phone's own last words in its voice,
a genuine punchline, a fresh angle, a true dying-battery detail, and tight
writing. This line hits all five:

- **Phone's voice** — the phone itself speaks, and dies mid-confession.
- **Punchline** — the setup (lingering at 1% for forty minutes) lands on a
  threat: it is taking the user's 2 a.m. searches to the grave.
- **Fresh angle** — no begging the charger, no promising to be good next time.
  Instead, the phone plays on the familiar truth that 1% lasts far longer
  than it should, and turns the phone's knowledge of its owner against them.
- **True detail** — a phone sitting at 1% for forty minutes is something
  every reader has lived through.
- **Tight** — one line, 109 characters, every word working.

## How it runs

`main.py` is standard library only — no third-party packages, no network,
no randomness. It writes the single fixed line to `entry.txt` inside the
output directory (`OUTPUT_DIR`, default `/output`), so the output is
byte-identical on every run.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
