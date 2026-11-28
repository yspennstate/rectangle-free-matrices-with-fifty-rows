# Rectangle-free matrices with fifty rows

Yitzchak Shmalo, Einstein Institute of Mathematics, The Hebrew University of Jerusalem.

A 0-1 matrix is rectangle-free if no two rows have ones in two common columns, and z(m, n) is the largest number of
ones in a rectangle-free m x n matrix. The paper determines z(50, n) for n = 50, 51, 52, 53 and 57:

    z(50, 50) = 365,  z(50, 51) = 370,  z(50, 52) = 375,  z(50, 53) = 381,  z(50, 57) = 400.

At n = 57 the extremal matrix is the incidence matrix of the projective plane of order seven with seven points
removed, which answers a question of Damásdi, Héger and Szőnyi for planes of order seven. In the square every extremal
matrix has fifteen rows and fifteen columns with eight ones and carries two Steiner triple systems on fifteen symbols;
one such matrix comes from the Hoffman-Singleton graph.

- `paper/main.tex`, `paper/main.pdf`: the paper (amsart, compiled with pdflatex).
- `SHA256SUMS`: checksums of the paper and the programs.

The programs check the finite parts of the proofs. Each runs in plain Python 3 with no other packages and stops with an
assertion error if a stated count fails.

- `code/check_fifty.py`: the degree sequences at 50 x 50 with 365 and 366 ones, and the pairs that pass the counting
  tests (one pair at 365, none at 366). Output: `outputs/fifty_checks.txt`.
- `code/check_strip.py`: the same tests at n = 51, 52, 53 (it also runs them at n = 54 and 55 as a consistency check;
  the paper takes those values from Damásdi, Héger and Szőnyi), the four row patterns left at 50 x 57 with 401 ones,
  and the plane deletions that give the lower bounds. It imports from `check_fifty.py`.
  Output: `outputs/strip_checks.txt`.
- `code/check_witness.py`: the 50 x 50 matrix with 365 ones built from the Hoffman-Singleton graph in Hafner's
  coordinates over F5, with its row and column pairs, the fifteen high vertices and the Steiner triple systems.
  Output: `outputs/witness_checks.txt`.

To run: `cd code && python check_fifty.py && python check_strip.py && python check_witness.py`.
