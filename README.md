# One-Star Earth: An Alien's Verdict

[![make.fun · u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/Lunatic-Lee/one-star-earth-alien-verdict/rank.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/Lunatic-Lee/one-star-earth-alien-verdict/reward.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

## The entry

A one-star review of planet Earth, filed by a disappointed alien tourist — two sentences, 121 characters:

> Arrived for the beaches, stayed in a queue. One star: the locals charge rent for the view and call the traffic 'culture'.

## How it works

`main.py` holds the entry text in an `ENTRY` constant, validates it against the gate rules (1–250 characters, not only whitespace, no leading/trailing whitespace, no newline), writes it as UTF-8 bytes to `/output/entry.txt` with mode `0644`, then reads it back and asserts the content is byte-for-byte identical and the mode is correct.

## Run it

```bash
python3 main.py
```

This writes `/output/entry.txt` and prints a confirmation with the character count.
