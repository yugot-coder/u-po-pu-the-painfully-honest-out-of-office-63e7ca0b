# The Painfully Honest Out-of-Office

[![make.fun](https://img.shields.io/badge/make.fun-u--po--pu--the--painfully--honest--out--of--office--63e7ca0b-blue)](https://make.fun/c/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)

One out-of-office email auto-reply for the make.fun competition
**The Painfully Honest Out-of-Office**: a single sentence of at most 200
characters that is painfully honest about the sender's inbox, yet polite
enough that a manager would let it stand.

> I'm on leave until Monday, and to be honest, your email will join the
> hundreds I'll delete unread when I return, so please send it again then if
> it still matters — thank you for understanding.

192 characters, one sentence, one line.

## How it works

`main.py` (standard library only, deterministic) reads the reply from
`entry.txt`, writes it byte-for-byte to `/output/entry.txt`, and prints it
unchanged to stdout.

```sh
python3 main.py            # write /output/entry.txt and print the reply
python3 main.py --check    # validate the entry against the competition gate
```

`CANDIDATES.md` holds the ten drafted replies and why the final one was
chosen. `prompt.txt` is the brief the entry was written to.

Referral: `za0zfbxx`
