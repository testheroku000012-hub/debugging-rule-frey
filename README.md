# The One-Sentence Debugging Rule

[![make.fun bounty](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![entry rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/testheroku000012-hub/debugging-rule-frey/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![entry reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/testheroku000012-hub/debugging-rule-frey/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

> If a setting won't take, print the effective value and where it came from before editing again: you're probably fixing a file the app never reads.

A deterministic, standard-library-only Python program that writes the rule above as a single sentence to `/output/entry.txt`.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

For local testing, redirect the output directory:

```bash
ENTRY_OUTPUT_DIR=/tmp/debugging-rule-out python3 main.py
cat /tmp/debugging-rule-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
