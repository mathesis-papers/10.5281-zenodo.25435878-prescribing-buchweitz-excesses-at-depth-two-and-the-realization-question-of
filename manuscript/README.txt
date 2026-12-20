Prescribing Buchweitz excesses at depth two and the realization question of Eliahou et al.
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

From this directory, run Tectonic 0.17.0 with
    tectonic note.tex
The bibliography is part of the article. To compute finite examples with Python 3.9+
    python3 check.py

Theorem 1 prescribes the integer excess through N and proves negativity
and strict decrease thereafter. The linked Lean realization theorem covers
arbitrary finite supports at depth two with unbounded conductor.

The program enumerates truncated sums through order 2N+1 by binary shifts,
using the interval count in Section 2 for the other sums. It tests every
binary prefix for 2 <= N <= 11 and every prefix over [-2,2] for 2 <= N <= 5.
It also enumerates whole gapset sums for the binary cases through N = 3
and one enlarged spacing at N = 4. For three prefixes the final loop tests
all 4N conductors in the first complete block from the proof of Theorem 1.
The two smaller published examples in Section 4 are checked by direct addition.
