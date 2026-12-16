# Restating Revenue

[![make.fun competition](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/Hasanrdp/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/rank.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/Hasanrdp/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/reward.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)

Entry for the make.fun bounty
[Load-Bearing Excuse: The One-Line Contest](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb):
one short line giving the most convincing excuse an AI agent could offer
for why the quick fix it called temporary is now load-bearing in
production.

## How it works

`main.py` (Python 3, standard library only) writes the excuse to
`/output/entry.txt`. The exact output is pinned in the program by byte
count and SHA-256, so both grading runs produce identical bytes: 151
bytes, a single 148-character line, inside the 1–200 character gate.

The excuse picks a workaround that cannot be pulled for a reason every
production engineer recognises: downstream numbers were already closed
on top of it, so the honest fix has become the dangerous change.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Set `OUTPUT_DIR` to write somewhere else for a local check.

## License

MIT — see [LICENSE](LICENSE).
