frag\ml-u3.html (key ml, N 3): 14 sections read (u3-unsup, u3-kmeans, u3-kernel-kmeans, u3-dimred, u3-pca, u3-kpca, u3-mf, u3-mc, u3-ensemble, u3-bagging, u3-boosting, u3-rf, u3-short, u3-long). Every section, every table, every figure caption and every SVG coordinate set checked. Nothing sampled.

Counts: HIGH 0 | MED 4 | LOW 9

Scratch scripts (only writes outside the report): tmp\review\ml-u3\verify_kmeans_pca.py, verify_kernel_pca.py, verify_rest.py, verify_lloyd_starts.py, verify_adaboost_r2.py

## Findings

Format: section id | level | quote | what is wrong | correct version

### MED

1. u3-mc | MED | "the class page (a copied encyclopedia article) says the general completion problem is NP-hard" | No such text in any ml-u3 notes text layer (grep for NP, hard, encyclop over the two MF/MC folders and ml-unit-3: 0 hits). Content is textbook-correct, but the source is invented. | "Standard textbook result, not in the class notes: general matrix completion is NP-hard; tractable methods recover the exact matrix with high probability under suitable conditions."

2. u3-mc | MED | "the class page gives the penalty $R(X) = \lambda \lVert X \rVert_*$" | Nuclear norm appears nowhere in the notes text. Formula is correct, attribution is not. | "Standard textbook (not in the class notes): nuclear-norm penalty, a convex stand-in for rank."

3. u3-mc | MED | "Netflix problem: ... genre and time of release (class page quotes this idea)" | Notes mention Netflix and MovieLens only as the rating-matrix example (MF notes p.38, pdf page 1-2 of the MF folder). No genre or release-time argument anywhere in the notes. | "Notes: Netflix/MovieLens rating matrix as the example. Low-rank reasoning is textbook (not in the notes)."

4. u3-pca | MED | Fig 3.13 draw note: "the first one 5 times taller than the second" | SVG bars are 151.9 and 33.1, ratio 4.6 (= 30.38 / 6.62). The "5 times" is wrong for the bars as drawn. | "about 4.6 times taller (bar heights proportional to eigenvalues)".

### LOW

5. u3-kmeans | LOW | Common-mistake box (step 6, 8, 10 and conclusion errors) | Omits one printed error: step 6 prints v2 = (3.67, 3.67) for (x5+x6)/2 (notes pdf p.182). Correct is (4.50, 4.00). | Add it to the list.

6. u3-kmeans | LOW | "Starting centres (textbook)" | All three initialisation methods are in the class notes (k-means notes pdf p.185, "Some methods for initialisation"). | Label "class notes", not "textbook".

7. u3-mf | LOW | Common-mistake box (page 40): "gives p ← p + 2αeq (factor 2 kept)" | Final formula is correct. But the notes' derivation line p' = p + α ∂e²/∂p has the wrong sign (∂e²/∂p = −2eq, so gradient descent subtracts). The box does not flag the slip, and a student copying the derivation line gets the wrong sign. | Add: "the derivation line should read p − α ∂e²/∂p; the printed update p + 2αeq is the correct result."

8. u3-mf | LOW | Fig 3.16 used for "latent factors (user-movie figure)" (ENDSEM scope) | Figure is a generic R ≈ UVᵀ block picture, no user or movie rows and no latent-factor values. | Label rows as users and columns as items, or add a small example.

9. u3-unsup and u3-kernel-kmeans | LOW | "Spectral clustering uses this idea"; "the notes make the same point for spectral clustering"; quick recall "connectivity (spectral)" | Spectral-clustering pages are out of scope for this unit (ENDSEM scope says skip them). | Drop the mentions, or keep one line.

10. u3-boosting | LOW | "on this toy set two stumps tie for the best error" | True for round 2 (I checked: x<5.5 sign − and x<7.5 sign +, both error 0.25). Read in place, it sounds like it contradicts the round-1 claim "this stump is the unique best" (checked: unique, error 0.25 at x<2.5). | Write "in round 2, two stumps tie".

11. u3-long Q10 (and u3-bagging) | LOW | "for n = 10 it is 0.349, so about 63% of rows are distinct" | At n = 10 the distinct share is 65.1% (1 − 0.349). 63.2% is the n → ∞ limit. | "about 65% for n = 10, tending to 63.2%".

12. u3-short #24 | LOW | "So about 63.2% of the distinct rows appear in each sample" | Wrong base. 63.2% of the original n rows are distinct, i.e. about 0.632 n distinct rows. | "About 63.2% of the n original rows appear (distinct) in each bootstrap sample."

13. u3-ensemble, u3-mf (3.7 numerical box), u3-rf | LOW | First-person author remarks in student text: "my own illustration" (3.9), "my arithmetic, same formula" (3.7), "I could not run scikit-learn ... I have not verified" (3.12) | Style. Reads as a person's notes and blurs provenance. | Impersonal wording ("illustrative example", "arithmetic check"). The sklearn statement itself is accurate: sklearn is not installed in the DSA-Tracker venv.

## Coordinator notes (not counted as file findings)

- ENDSEM.md scope for ml-u3-B says "types (SVD, truncated SVD, NMF, ALS as in the notes)". Truncated SVD and ALS are not in any ml-u3 notes text. The file's disclaimer that they are not in the notes is correct. Fix the ENDSEM scope line, not the file.

## Checked and correct (so the coordinator knows what was redone)

Numericals were recomputed in Python (scripts in tmp\review\ml-u3\). Everything in the file matches unless listed above.

- 3.1 distances P=(1,2,3), Q=(4,2,7): Euclid 5, Manhattan 7, Minkowski p=3 = 4.498, Hamming 2. 2^24 = 16,777,216. Fig 3.1 caption "grid-based not in the notes" is correct (notes list: partitioning, density, distribution/model, hierarchical, fuzzy).
- 3.2 K-means passes 1-3: every distance, assignment and centre (2.00,1.33)/(3.67,3.67), then (2.00,1.75)/(4.50,4.00), converged. WCSS cluster 1 = 4.75, cluster 2 = 2.50, total 7.25.
- 3.2 Elbow: best WCSS by exhaustive search over all set partitions: k=1 22.33, k=2 7.25, k=3 3.1667, k=4 1.50. Lloyd from every k-point start reaches the same optima. Drops 15.08, 4.08, 1.67 correct.
- 3.2 Class important Q9 (1-D, centres 2 and 4, pdf p.23): all 5 iterations, centres 2.5/16, 3/18, 4.75/19.6, 7/25; final WCSS 150. Matches notes.
- 3.3 Kernel k-means, RBF gamma 0.5, x=2 vs A={0,1}, B={4,5}: K values, terms, distances 1.0614 and 1.6569 (exact 1.6568). Nearest cluster A, and plain Euclidean agrees. Formula matches notes pdf p.38.
- 3.4 Curse fractions: 78.54, 52.36, 30.84, 0.25 % (matches V_d/2^d and Monte-Carlo). Forward selection n=4, k=2: 9 trainings. Notes' "(n-l)" typo confirmed (pdf p.37).
- 3.5 PCA on notes' 4-point data (pdf pp.43-45, Table 4.2): means 8, 8.5; cov 14, −11, 23; eigenvalues 30.3849, 6.6151; e1 (0.5574, −0.8303); e2 (0.8303, 0.5574); 82.12 % and 17.88 %; scores −4.3052, 3.7361, 5.6928, −5.1238 (match notes Table 4.3); sum of squares 91.15 = 3·λ1; reconstruction (5.60, 12.07). Slide values V1 = 6.67, V2 = 6.24 (slide 5) and PC1 9.88 / PC2 3.03 (slide 7) confirmed.
- 3.6 Kernel PCA, x = 0,1,2, gamma 0.5: K, centred K̃ (0.4717, −0.0788, −0.3929, 0.1576), eigenvalues 0.8647, 0.2364, 0, α1 = (0.7604, 0, −0.7604), training scores 0.6575 / −0.1985 / 0.3970, shares 78.53 % and 21.47 %. Matches.
- 3.7 MF: Numericals 1-7 all correct (Num 7: 2.3, 1.6, 3.68). Common-mistake value with new p (q' = 1.69, pred 3.887) and with factor 2 (5.72) both correct. Cells vs factors 50/30 and 1,000,000/40,000 correct.
- 3.8 MC: Numericals 8-13 correct (x = 6, 8, 6, 12, 4, 3.5). Practice answers Q1-Q7 match the notes' key except Q4 (notes 8/3 wrong; correct 8, det check −16 for 8/3). Q5 = 10 (notes key 10) correct. Q6 = 5/3 correct.
- 3.9 Soft voting: equal weights 0.367/0.633; w = 0.33 gives 0.363/0.627 (sum 0.99); notes' figure (pdf p.5) shows "Average of 0 = 36.6%" (exact 36.7%). Notes' [0.6,0.4] result [0.36,0.64] is not reproducible from clf1-clf3: all six ordered pairs checked, none gives it. Five-classifier slide example: 26.2 / 65.6 / 8.2, rows sum to 100. Hard vote [1,1,0] → 1; weights 0.2/0.2/0.6 flip it.
- 3.10 Bagging: (1−1/n)^n for n = 5, 10, 100, 1000 and limit 0.3277, 0.3487, 0.3660, 0.3677, 0.3679. Bootstrap example: distinct {0,1,2,5,8}, OOB {3,4,6,7,9}, expected left out 3.49. Majority vote [1,0,1,1,0] → 1 correct. Notes' "without replacement" and "repeated n times" confirmed (pdf p.8).
- 3.11 AdaBoost round 1: unique best stump (x < 2.5, +1), ε = 0.25, α = 0.5493, e^{∓α} = 0.5774 / 1.7321, Z = 0.866 = 2√(ε(1−ε)), new weights 1/12 (correct) and 1/4 (wrong), sum 1. Round-2 tie is real (see item 10). Gradient boosting residuals −3.5, −1.5, 0.5, 4.5 (sum 0). Notes' code learning_rate = 1.0 confirmed.
- 3.12 RF features: √13 = 3.61 → 3, 13/3 = 4.33 → 4, √4 = 2. Iris bagging 43/45 = 0.9556 matches notes' printed 0.9555555555555556. sklearn is not installed in the venv, so the iris score was not re-run (the file already says so).

## Common-mistake boxes: each claim checked against the class notes

- 3.2 box: all four printed-centre errors confirmed (pdf pp.182-184); step-6 v2 omission is item 5.
- 3.4 box: notes cost formula "(n - l)" typo confirmed; "PCA unsupervised" correct.
- 3.5 boxes: notes' range illustration with "warning" (pdf p.39) confirmed; footnote divisor N (pdf p.40) confirmed; (N-1)/N eigenvalue scaling is correct.
- 3.7 boxes: page-40 factor 2 and notes' Numerical 7 without it confirmed; sign slip is item 7.
- 3.8 box Q4 (8/3 vs 8) confirmed.
- 3.9 boxes: 36.6 % figure, 0.33 weights, "two binary classifiers clf1, clf2 and clf3" all confirmed (pdf p.5).
- 3.10 boxes: "without replacement" and "n times" (ml-unit-3 pdf p.8) confirmed; random feature subset belongs to RF.
- 3.11 boxes: "curbs over-fitting easily", "almost impossible to scale up", "prone to overfitting (p.9)" and "high bias (p.1)" confirmed.
- 3.12 boxes: "means of accuracies" and "generally not applied for regression" confirmed (ensemble notes pdf p.4-5).

## Sources viewed

- Class-note text layers for every ml-u3 folder.
- PNGs read: u3-k-means pp.1-7 (all); u3-dimensionality-reduction pp.1-13 (all); u3-pca pp.5, 7, 8; u3-matrix-factorization-and-completion pp.1, 3; ml-unit-3 pp.5, 6, 8.
- Other ml-u3 PNGs were not viewed; their text layers were read instead.
