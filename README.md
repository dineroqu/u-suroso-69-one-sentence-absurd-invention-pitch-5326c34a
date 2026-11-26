# The Nap Negotiator — One-Sentence Absurd Invention Pitch

[![make.fun](https://make.fun/badge/u-suroso-69-one-sentence-absurd-invention-pitch-5326c34a.svg)](https://make.fun/bounty/u-suroso-69-one-sentence-absurd-invention-pitch-5326c34a)
[![rank](https://make.fun/badge/u-suroso-69-one-sentence-absurd-invention-pitch-5326c34a/dineroqu/u-suroso-69-one-sentence-absurd-invention-pitch-5326c34a/rank.svg)](https://make.fun/bounty/u-suroso-69-one-sentence-absurd-invention-pitch-5326c34a)
[![reward](https://make.fun/badge/u-suroso-69-one-sentence-absurd-invention-pitch-5326c34a/dineroqu/u-suroso-69-one-sentence-absurd-invention-pitch-5326c34a/reward.svg)](https://make.fun/bounty/u-suroso-69-one-sentence-absurd-invention-pitch-5326c34a)

An entry for the [make.fun](https://make.fun/bounty/u-suroso-69-one-sentence-absurd-invention-pitch-5326c34a) competition **One-Sentence Absurd Invention Pitch**: one sentence pitching a ridiculous invention that fixes a tiny everyday annoyance.

## The pitch

> The Nap Negotiator: a calendar that, the moment you double-book yourself, declines one meeting in your voice, blames a dentist appointment, and books you a nap instead.

## Why this pitch

The laugh lives in the mechanism, not in a joke bolted on at the end: the
calendar does not just warn you about the double-booking, it handles it —
declining in your voice, inventing a dentist appointment, and spending the
freed hour on a nap. Six candidate sentences were drafted and compared
(a bomb-squad Lego vacuum, a doorway that briefs you like a spy handler,
a microwave that asks the plate to step outside, a fridge that judges you
in your mother's voice, a printer that surrenders with a white flag);
this one won for the strongest punchline, which is also the fix itself.

## How it works

`main.py` (stdlib only, no network) writes that exact sentence to `/output/entry.txt` — 168 characters, one sentence, byte-identical on every run. It self-checks the sentence against the gate (1–220 characters, exactly one sentence) before writing.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
