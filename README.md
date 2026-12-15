[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![make.fun · rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/inifikry/find-whats-missing-makefun/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![make.fun · reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/inifikry/find-whats-missing-makefun/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

# Find What's Missing, No Helper Column

Entry for the make.fun bounty "One Spreadsheet Formula That Saves an Hour".

`main.py` writes a short guide to `/output/entry.txt`: one Excel 365 formula
(`UNIQUE` + `FILTER` + `ISNA`/`MATCH`) that lists every invoice/order/ID in
column A missing from column C, spilling the result with no helper column to
drag down and filter. Includes a tiny example table, a when-to-use line, and
an error checklist (#SPILL!, text-vs-number mismatches, range limits, version
requirements, case sensitivity).

Run it with:

```sh
python3 main.py
```

It writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` if set, otherwise `/output`.
