# Cat's Out-of-Office — make.fun entry

[![make.fun bounty](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/lerrboyy/cat-out-of-office-20261218/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/lerrboyy/cat-out-of-office-20261218/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

Entry for the make.fun bounty [Cat's Out-of-Office](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5):
the out-of-office email auto-reply a cat sets up while its owner is away on vacation.

Biscuit has been left in charge of the house and the inbox, and is running both
exactly as a cat with managerial authority would.

## Run

```sh
python3 main.py
```

Writes the one-line auto-reply (155 characters, UTF-8) to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR` (default `/output`), validating the 1–200 character
single-line gate, writing atomically, and verifying content and `0644`
permissions on read-back. Python standard library only.

## License

MIT — see [LICENSE](LICENSE).
