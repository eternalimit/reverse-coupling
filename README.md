# Recursive Decimal Reverse-Coupling

Richard Stein | v0.1.0-preprint | November 2026

Reproducible structural experiment extending a decimal palindrome from 34 to 34,816 digits in 11 tested stages. This is not a demonstration of general integer factorisation or a SHA-256 attack.

## Reproduce

Requires Python 3.9+; no external dependencies.

```sh
python reverse_coupling.py
python -m unittest discover -s tests -v
sha256sum -c SHA256SUMS
```

See [preprint](paper/reverse_coupling_preprint.pdf), [original receipt](evidence/reverse_coupling_receipt.txt), and [mathematics](MATHEMATICS.md). The receipt hashes ASCII digits without a trailing newline. CI is configured but remote execution has not been verified.

## Status

Local reproduction is tested; independent third-party review and originality review remain pending. No claim of polynomial-time general factorisation is made.

Copyright © 2026 Richard Stein. All rights reserved. No open-source license has been selected.
