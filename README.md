# Rectangle-free matrices with fifty rows

[Paper (PDF)](paper/main.pdf)

Zenodo: [doi:10.5281/zenodo.24645932](https://doi.org/10.5281/zenodo.24645932) (all versions).

Yitzchak Shmalo, Einstein Institute of Mathematics, The Hebrew University of Jerusalem.

We determine the largest number of ones in a 50 x n matrix of zeros and ones with no rectangle, that is, with no two
rows sharing ones in two columns, for n = 50, ..., 53 and n = 57. At n = 57 the answer is 400, attained by the
projective plane of order seven with seven points removed. This proves at q = 7 the inequality that Damásdi, Héger and
Szőnyi ask about, for large q, for planes of order q with q points removed. For the square the answer is 365; every
extremal matrix has fifteen rows and fifteen columns with eight ones, carries two Steiner triple systems on fifteen
symbols, and one comes from the Hoffman-Singleton graph. At every order q >= 3 we show that a matrix with more ones
than the bound would need at least two rows with more than q + 1 ones and at least two with fewer.

The values are z(50, 50) = 365, z(50, 51) = 370, z(50, 52) = 375, z(50, 53) = 381 and z(50, 57) = 400.

- `paper/main.tex`, `paper/main.pdf`: the paper (amsart, compiled with pdflatex).
- `SHA256SUMS`: checksums of the paper and the programs.

The programs check the finite parts of the proofs. Each runs in plain Python 3 with no other packages and stops with an
assertion error if a stated count fails.

- `code/check_fifty.py`: the degree sequences at 50 x 50 with 365 and 366 ones, and the pairs that pass the counting
  tests (one pair at 365, none at 366). Output: `outputs/fifty_checks.txt`.
- `code/check_strip.py`: the same tests at n = 51, 52, 53, the four row patterns left at 50 x 57 with 401 ones, and
  the plane deletions that give the lower bounds. It imports from `check_fifty.py`. Output: `outputs/strip_checks.txt`.
  The output lines for n = 54 and 55 come from a partial run, restricted to matrices whose columns all have at least six
  (at 54) or seven (at 55) ones; the paper does not use them and takes the values at n = 54, 55, 56 from Damásdi,
  Héger and Szőnyi.
- `code/check_witness.py`: the 50 x 50 matrix with 365 ones built from the Hoffman-Singleton graph in Hafner's
  coordinates over F5, with its row and column pairs, the fifteen high vertices and the Steiner triple systems.
  Output: `outputs/witness_checks.txt`.

To run: `cd code && python check_fifty.py && python check_strip.py && python check_witness.py`.
