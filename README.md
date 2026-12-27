# Erdos problem #833 - minimum max-degree of non-2-colorable hypergraphs, small cases

Finite partial result only. This does not solve Erdos problem #833 and is
not prize-eligible. In substance #833 is the Erdos-Lovasz (1975) theorem
that a non-2-colorable r-uniform hypergraph has a vertex of degree at
least 2^(r-1)/(4r); a Lean formalization was announced 21 Dec 2026
(TWildberger). Prior work declared: Erdos-Lovasz 1975; property-B minima
m(3)=7 (Fano), m(4)=23 edges.

## Claim (exact finite computation)
Let D(r,n) be the minimum possible maximum degree of a non-2-colorable
r-uniform hypergraph on n vertices. Exact ILP (HiGHS via scipy, optimality
solver-trusted, declared) gives:
D(3,7)=3, D(4,8)=18, D(4,9)=12,
with witnesses in data/table.json (7, 35 and 27 edges respectively).
D(4,8)=18 also follows by hand (pointed out in the Erdős Problem a
Day review sjhjcl, 2026-12-27): a non-2-colorable 4-uniform
hypergraph on 8 vertices must contain, for each of the 35
partitions of the vertex set into two 4-sets, at least one of the
two sides as an edge, so it has at least 35 edges; hence some
vertex has degree at least ceil(4*35/8)=18, and the witness
(35 edges, maximum degree 18) attains it. D(4,9)>=12 still rests
on the solver.
Also infeasible (solver-trusted): no non-2-colorable example with
(r,n,max-degree) = (3,10,<=2), (4,11,<=3), (5,11,<=4). No claim for other
(r,n); D(r,n) for larger n was not determined.

## Method and verification
code/solve833.py: edge variables, degree constraints, and for every
2-coloring at least one monochromatic edge selected. Adversarial second
implementation: code/verify833.py checks all witnesses against all
colorings, brute-force backtracking independently confirms no
(3,7,degree<=2) example, and negative controls (Fano minus an edge and
the empty hypergraph are 2-colorable). Run: sh run.sh (nice -n 10,
about 100 s). Clean-copy run PASS (logs/).

Novelty checks (2026-12-26, before computing): OEIS description/value
searches (no matching sequence located for this finite function, so no
b-file/Links values to duplicate), Zenodo/DataCite by problem number, and
Erdos Problem a Day submissions - no record of these exact finite values
located. Negative searches are not a priority proof.

Tools: AI assistance by Muse (Meta) Spark 1.3 wrote and ran the code and
checks. I authorised this work and did not personally check the
mathematics. Not peer reviewed.

Publication consent: yes.

Signed: David Balsa <davidbp87@gmail.com>
