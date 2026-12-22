# The Mosquito That Found You at 3 A.M.: One Line

[![make.fun · u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![rank](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/acakacak099-creator/mosquito-20261222-repo/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![reward](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/acakacak099-creator/mosquito-20261222-repo/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)

A single funny line (at most 100 characters) spoken by the mosquito that
found its target at 3 a.m., naming the time, the place in the room, and
where on the body it bit. `main.py` writes it to `/output/entry.txt`
(honouring `MAKEFUN_OUTPUT_DIR`) with mode 0644.

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/mosquito-out python3 main.py
cat /tmp/mosquito-out/entry.txt
```

Verified from cwd `/`: one line, 98 characters, mode 0644, exit 0. The line
names a specific time (3:17 a.m.), a room place (the cold windowpane), and
the bite spot (the kneecap), spoken by the mosquito itself.
