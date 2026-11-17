# Reviewer fixes for group B (round 2). Each edit must match exactly once, otherwise it is reported.
import re, pathlib
import numpy as np

D = pathlib.Path("C:/Users/ankit/OneDrive/Desktop/SEM5/sessional/_build/tmp/endsem/ml-u3/B")
MISS = []


def edit(fname, old, new, regex=False):
    p = D / fname
    s = p.read_text(encoding="utf-8")
    if regex:
        n = len(re.findall(old, s, flags=re.S))
        if n != 1:
            MISS.append((fname, n, old[:70]))
            return
        s = re.sub(old, lambda m: new, s, count=1, flags=re.S)
    else:
        n = s.count(old)
        if n != 1:
            MISS.append((fname, n, old[:70]))
            return
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")


# ---------- latent-factor example (Fig 3.40), values from numpy ----------
U = np.array([[2.0, 0.5], [0.5, 2.0], [1.5, 1.5]])   # users A,B,C x factors (action, comedy)
Vt = np.array([[2.0, 0.5, 1.5], [0.5, 2.0, 1.5]])    # factors x movies M1,M2,M3
R = U @ Vt
assert abs(R[0, 0] - 4.25) < 1e-12 and abs(R[1, 1] - 4.25) < 1e-12 and abs(R[2, 2] - 4.5) < 1e-12


def tx(x, y, s, cls=None):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{x}" y="{y}">{s}</text>'


parts = [tx(110, 24, "U: users x factors")]
parts += [tx(90, 60, "action", "s"), tx(150, 60, "comedy", "s")]
for i, u in enumerate(["A", "B", "C"]):
    y = 95 + 30 * i
    parts.append(tx(30, y, u, "l"))
    for j in range(2):
        parts.append(tx(90 + 60 * j, y, f"{U[i, j]:.2f}"))
parts.append(tx(205, 125, "×"))
parts.append(tx(340, 24, "Vᵀ: factors x movies"))
for j, m in enumerate(["M1", "M2", "M3"]):
    parts.append(tx(310 + 50 * j, 60, m, "s"))
for k, f in enumerate(["action", "comedy"]):
    y = 95 + 30 * k
    parts.append(tx(225, y, f, "l"))
    for j in range(3):
        parts.append(tx(310 + 50 * j, y, f"{Vt[k, j]:.2f}"))
parts.append(tx(445, 125, "="))
parts.append(tx(555, 24, "R&#770;: predicted"))
for j, m in enumerate(["M1", "M2", "M3"]):
    parts.append(tx(530 + 55 * j, 60, m, "s"))
for i, u in enumerate(["A", "B", "C"]):
    y = 95 + 30 * i
    parts.append(tx(470, y, u, "l"))
    for j in range(3):
        parts.append(tx(530 + 55 * j, y, f"{R[i, j]:.2f}"))
parts.append(tx(20, 200, f"A x M1 = {U[0,0]:.2f} x {Vt[0,0]:.2f} + {U[0,1]:.2f} x {Vt[1,0]:.2f} = {R[0,0]:.2f}", "l"))
parts.append(tx(20, 220, f"C likes both factors, so M3 gets the top prediction for C: {R[2,2]:.2f}", "l"))

FIG_NEW = ('<figure class="fig"><div class="canvas"><svg class="sv" viewBox="0 0 680 230" width="680">\n'
           + "\n".join(parts) + "\n</svg></div>"
           "<figcaption><b>Fig 3.40</b> · Latent factors on a 3-user, 3-movie example: two hidden factors (action, comedy) "
           "give U and Vᵀ; their product R&#770; holds a predicted rating for every user-movie cell</figcaption>"
           "<p class=\"draw\">✍ Draw it: three grids in a row, U (3 rows, 2 columns), Vᵀ (2 rows, 3 columns), R&#770; (3 by 3), "
           "with × and = between them; label the factor rows and the movie columns.</p></figure>")

# ---------- 07-mf ----------
edit("07-mf.html", r'<figure class="fig"><div class="canvas"><svg class="sv" viewBox="0 0 640 220".*?</figure>',
     FIG_NEW, regex=True)
edit("07-mf.html", "<mark>Uses</mark> (notes): ", "<mark>Uses</mark>: ")
edit("07-mf.html", " (my arithmetic, same formula)", "")
edit("07-mf.html", "<span>the notes' method</span>", "<span>used for ratings</span>")
edit("07-mf.html", "Types of matrix factorization named in the class notes (SVD, NMF) and the gradient-descent method used for ratings",
     "Types of matrix factorization: SVD, NMF, and gradient descent on observed ratings")
edit("07-mf.html", r"<li><mark>Truncated SVD</mark>.*?</li>",
     "<li><mark>Truncated SVD</mark> (keep only the k largest singular values) and <mark>ALS</mark> (alternate least squares) "
     "are further standard methods.</li>", regex=True)
edit("07-mf.html", "<mark>Regularised loss</mark> (notes): ", "<mark>Regularised loss</mark>: ")
edit("07-mf.html", r'<div class="note"><b>Common mistake:</b> the page-40 derivation.*?</div>',
     r'<div class="note"><b>Common mistake:</b> the notes\' derivation line $p\' = p + \alpha\,\partial e^2/\partial p$ has the wrong sign. '
     r'Gradient descent subtracts the gradient, so $p\' = p - \alpha\,\partial e^2/\partial p$. With $\partial e^2/\partial p = -2eq$ this gives '
     r'$p + 2\alpha e q$, which is the correct final update. Numerical 7 uses $\eta e q$ (the factor 2 absorbed into the step size). '
     r'Both are the same idea with a different step size: with $\eta = 0.1$ and the factor 2, the same one-step update gives 5.72 instead of 3.68. '
     r'Use the form the question states.</div>', regex=True)

# ---------- 08-mc ----------
edit("08-mc.html", "<mark>The problem</mark> (notes' example): ", "<mark>The problem</mark>: ")
edit("08-mc.html", "<mark>Why it matters</mark> (notes): ", "<mark>Why it matters</mark>: ")
edit("08-mc.html", r"<li><mark>Netflix problem</mark>.*?</li>",
     "<li><mark>Netflix problem</mark>: the rating matrix is expected to be low-rank, because user preferences can often be described "
     "by a few factors, such as genre and time of release.</li>", regex=True)
edit("08-mc.html", r"<li><mark>Hard in general</mark>.*?</li>",
     "<li><mark>Hard in general</mark>: the general completion problem is NP-hard, but tractable algorithms recover the exact matrix "
     "with high probability under suitable conditions.</li>", regex=True)
edit("08-mc.html", r"<li><mark>Nuclear-norm minimisation</mark>.*?</li>",
     "<li><mark>Nuclear-norm minimisation</mark>: the penalty $R(X) = \\lambda \\lVert X \\rVert_*$, where the nuclear norm is the sum "
     "of singular values, is a convex stand-in for rank.</li>", regex=True)
edit("08-mc.html", "Methods of matrix completion covered in the notes (algebraic and baseline) and the factorization and nuclear-norm approaches",
     "Methods of matrix completion: algebraic and baseline methods, factorization, and nuclear-norm minimisation")
edit("08-mc.html", "<h4>Practice-question answers (notes, Section 10): recomputed</h4>", "<h4>Practice-question answers: recomputed</h4>")

# ---------- 09-ensemble ----------
edit("09-ensemble.html", "(notes' three classifiers, recomputed in Python)", "(three classifiers, recomputed in Python)")
edit("09-ensemble.html", "<mark>Two ways to run</mark> (notes): ", "<mark>Two ways to run</mark>: ")
edit("09-ensemble.html", "<mark>Ensemble targets</mark> (notes): ", "<mark>Ensemble targets</mark>: ")
edit("09-ensemble.html", "<mark>Combination rules</mark> (notes): ", "<mark>Combination rules</mark>: ")
edit("09-ensemble.html", "Model-combination schemes in the class notes: parallel", "Model-combination schemes: parallel")
edit("09-ensemble.html", "using the class notes' three probability outputs", "using the three probability outputs of the example")
edit("09-ensemble.html", "five classifiers on the class slides</b>", "five classifiers</b>")
edit("09-ensemble.html", "My own illustration of weights: 0.2", "With weights 0.2")

# ---------- 10-bagging ----------
edit("10-bagging.html", "<mark>Bootstrap</mark> (notes): ", "<mark>Bootstrap</mark>: ")
edit("10-bagging.html", "so a bootstrap sample holds about 63.2% distinct rows (Unit II §2.12).",
     "so on average about 63.2% of the $n$ original rows appear in a bootstrap sample, for large $n$ (Unit II §2.12).")
edit("10-bagging.html", "<h4>Steps of bagging (corrected)</h4>", "<h4>Steps of bagging</h4>")
edit("10-bagging.html", "$\\sigma^2 / B$ (standard result; not in the notes, and real trees are correlated, so the drop is smaller).",
     "$\\sigma^2 / B$. Real trees are correlated, so the drop is smaller.")
edit("10-bagging.html", "if none is named, the notes' default is a decision tree.", "if none is named, the default is a decision tree.")
edit("10-bagging.html", "(seeded draw, computed in Python; illustrative)", "(seeded draw, computed in Python)")
edit("10-bagging.html", "(illustrative votes for one test record)", "(votes for one test record)")
edit("10-bagging.html", "Does not reduce bias much (not in notes)", "Does not reduce bias much")
edit("10-bagging.html", "Correlated trees limit the gain (not in notes)", "Correlated trees limit the gain")
edit("10-bagging.html", "<tr><th>Advantages (notes)</th>", "<tr><th>Advantages</th>")

# ---------- 11-boosting ----------
edit("11-boosting.html", "(a tree with one split, notes' AdaBoost description)", "(a tree with one split)")
edit("11-boosting.html", "<mark>AdaBoost</mark> (notes): the first", "<mark>AdaBoost</mark>: the first")
edit("11-boosting.html", "but on this toy set two stumps tie for the best error, so the next round would need a tie-break rule the notes do not give.",
     "In round 2, two stumps tie for the best error on this toy set (round 1 has a unique best stump), so round 2 would need a tie-break rule that is not stated.")
edit("11-boosting.html", "<h4>Bagging versus boosting (notes, with the bias and variance split)</h4>",
     "<h4>Bagging versus boosting (with the bias and variance split)</h4>")
edit("11-boosting.html", "<h4>Advantages and disadvantages (notes)</h4>", "<h4>Advantages and disadvantages</h4>")
edit("11-boosting.html", 'and (notes) "provably effective"', 'and "provably effective"')

# ---------- 12-rf ----------
edit("12-rf.html", "(textbook rule of thumb)", "(a common rule of thumb)")
edit("12-rf.html", "<mark>OOB error</mark> (standard, not in the notes): ", "<mark>OOB error</mark>: ")
edit("12-rf.html", "<mark>Feature importance</mark> (standard, not in the notes): ", "<mark>Feature importance</mark>: ")
edit("12-rf.html", "<mark>Special case</mark> (notes): ", "<mark>Special case</mark>: ")
edit("12-rf.html", "<mark>Why the features help</mark> (notes): ", "<mark>Why the features help</mark>: ")
edit("12-rf.html", "<mark>Notes' advantages</mark>: ", "<mark>Advantages</mark>: ")
edit("12-rf.html", "<h4>The notes' iris exercise: what can and cannot be concluded</h4>",
     "<h4>The iris exercise: what can and cannot be concluded</h4>")
edit("12-rf.html", "The printed test score is 0.9555555555555556.", "The notes report a test score of 0.9555555555555556.")
edit("12-rf.html", "That is not shown: the trees differ in depth (2 versus unlimited) and in features per split (2 versus 3). "
     "I could not run scikit-learn here (not installed in the venv), so I have not verified either score.",
     "That is not shown: the trees differ in depth (2 versus unlimited) and in features per split (2 versus 3), "
     "and the notes report only the bagging score.")

# ---------- long.html ----------
edit("long.html", "Out-of-bag share: $(1 - 1/n)^n \\to e^{-1} \\approx 0.368$; for n = 10 it is 0.349, so about 63% of rows are distinct.",
     "Share left out: $(1 - 1/n)^n \\to e^{-1} \\approx 0.368$; for n = 10 the share left out is 0.349, so 65.1% of the rows appear (computed); "
     "as n grows this tends to 63.2%.")
edit("long.html", "Variance argument: independent averages give $\\sigma^2 / B$ (standard, not in the notes); bias is not reduced by averaging.",
     "Variance argument: averaging $B$ independent predictions with variance $\\sigma^2$ gives $\\sigma^2 / B$; bias is not reduced by averaging.")
edit("long.html", "feature importance (standard, not in the notes).", "feature importance (impurity reduction or permutation).")
edit("long.html", "(truncated SVD and ALS are not in the notes)", "(truncated SVD and ALS are further methods)")

# ---------- short.html ----------
edit("short.html", "So about 63.2% of the distinct rows appear in each sample.",
     "So on average about 63.2% of the $n$ original rows appear in a bootstrap sample, for large $n$.")

print("MISSES:", MISS if MISS else "none")
