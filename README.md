# Funniest Autocorrect Fail

[![make.fun](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154.svg)](https://make.fun/competitions/u-zeroxfive-funniest-autocorrect-fail-ddf82154)
[![rank](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154/dankurniaone/u-zeroxfive-funniest-autocorrect-fail-ddf82154/rank.svg)](https://make.fun/competitions/u-zeroxfive-funniest-autocorrect-fail-ddf82154)
[![reward](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154/dankurniaone/u-zeroxfive-funniest-autocorrect-fail-ddf82154/reward.svg)](https://make.fun/competitions/u-zeroxfive-funniest-autocorrect-fail-ddf82154)

A [make.fun](https://make.fun/competitions/u-zeroxfive-funniest-autocorrect-fail-ddf82154) entry for the "Funniest Autocorrect Fail" bounty ($2).

## The entry

One line, under 200 characters, that reads as a real autocorrect slip — a text to Mom about bringing "my cousin" to Thanksgiving dinner:

> Mom, I'm bringing my cocaine to Thanksgiving dinner, he just got out of rehab and he's doing so much better

## How it works

`main.py` (Python 3, standard library only) writes the line to `/output/entry.txt`, the artifact the house judge compares two at a time. It validates the gate itself first: UTF-8 text, 1–199 characters, not only whitespace.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```
