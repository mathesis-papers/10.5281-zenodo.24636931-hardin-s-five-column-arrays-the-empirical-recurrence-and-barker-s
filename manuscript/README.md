# Hardin's five-column arrays

Build `note.tex` with `tectonic note.tex` (Tectonic 0.17.0), or run
`pdflatex note.tex` twice. The bibliography is included in `note.tex`.

Run `python3 verify.py` with Python 3. Add the [OEIS A203980 b-file](https://oeis.org/A203980/b203980.txt)
as an argument (`python3 verify.py b203980.txt`) to compare against Hardin's
tabulation for indices 1 through 210. The checker evaluates the Gram
determinants and recurrence norms in Theorem 2 using exact integers. It computes
the supporting counts by independent half-row and full-row transfers. The
resulting recurrences hold for all indices in the stated ranges.

Lean's `HardinA203980Strip.result` and `HardinA203981Strip.result` prove the
recurrences at widths five and six; the width-five `counting_bridge` connects
the labeled transfer with the canonical count. The note's Proof coverage
section links the declarations and states which conclusions use written proofs
or finite integer certificates.

Haobo Ma and Wenlin Zhang, CC BY 4.0.
