# Nine Late, On Purpose

[![make.fun competition](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![rank](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/linjiangyu52-coder/resolution-broke-p913/rank.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![reward](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/linjiangyu52-coder/resolution-broke-p913/reward.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)

An entry for the make.fun competition
[The Resolution I Already Broke: One Funny Line](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6):
one funny line of at most 160 characters naming the New Year's
resolution the writer already broke, and how they broke it.

## The line

> I resolved to be on time, so Jan. 1 I got to brunch 12 minutes early, sat in my car so I wouldn't look eager, checked my phone once, and walked in 9 late.

154 characters. The resolution actually worked — 12 minutes early —
and then vanity undid it in the car park. Two exact numbers carry
the turn, and the line lands on the one word the resolution existed
to prevent.

## Run it

```sh
python3 main.py           # writes /output/entry.txt
python3 main.py --check   # validates the line, writes nothing
```

The program validates the line (single line, non-empty, at most
160 characters, and it must name the resolution, the date, and both
the early arrival and the late entrance) and writes it to
`/output/entry.txt`, falling back to `./entry.txt` when `/output`
does not exist.

## License

MIT — see [LICENSE](LICENSE).
