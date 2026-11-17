# End-semester notes, Units III + IV (ML, Speech) — writer contract (read fully)

You are one of 8 writer agents. Each owns ONE group folder. Read this whole file, then your own scope section.

## Paths (Windows; use these exactly)
- BUILD = `C:\Users\ankit\OneDrive\Desktop\SEM5\sessional\_build`
- PY = `C:\Users\ankit\OneDrive\Desktop\Coding\DSA-Tracker\venv\Scripts\python.exe` (numpy available). Use it for EVERY number.
- Your folder: `BUILD\parts\<key>-u<N>\<G>\` (G = A or B). Scratch scripts go in `...\<G>\calc\`.
- Class notes: `BUILD\classnotes\<key>-u<N>\<pdf-slug>\` = `text.txt` (extracted text, page markers `===== PAGE k =====`)
  + `pNN.png` (page images). **The Read tool cannot render PDFs on this machine. Read `text.txt`, and open the PNGs
  with the Read tool for pages that are scanned/handwritten or have figures, tables or numericals.**
- Markup that renders correctly: `BUILD\frag\<key>-u2.html` (same subject, already published). Copy its patterns.

## Also obey (read them)
- `BUILD\CONTRACT.md`: markup, topic-section order (hook, def, figure first, points, table, example, mnemonic,
  common mistake, quick recall), diagram rules, accuracy rules, forbidden list. **Ignore its `SESS` paths (use BUILD),
  its Java/JDK lines, and its exam-shape lines (the exam shape is below).**
- `BUILD\LATEX.md`: maths in `$...$` / `$$...$$`, `\lt` `\gt` `\le` `\ge` inside maths, EASY forms, nothing inside
  `<svg>`/`<pre>`/`<code>`. There must be NO `$` character except as a maths delimiter (write "USD 1 million", never a dollar sign).
- Speech only: notation table in `BUILD\CLASSNOTES.md` (signal `x[n]`, `R(i)` with parentheses, `a_k`,
  `A(z) = 1 - \sum_{k=1}^{p} a_k z^{-k}`, reflection coefficients `k_m`). Use the same in Units III/IV.

## Reader and exam
BCA Semester V student, end-semester theory paper, 3 hours, 75 marks: Q1 = 10 short parts x 1.5 marks over the
whole syllabus (2-4 line answers); then 6 questions of 15 marks, 1.5 per unit, attempt 4. So every syllabus
sub-topic must be able to fill a 15-mark answer, and the student must reproduce definitions, formulas, numericals
and diagrams by hand. Explain from zero, plain English, short Hinglish glosses `<span class="hg">(...)</span>` where
they help memory (as in the Unit II files). Points, never paragraphs (no `<p>` longer than 3 lines). A bullet that
packs 3+ bold sub-items becomes a nested `<ul>`/`<ol>`; a multi-stage process becomes a numbered list, not `a → b → c`.

## Output protocol (exact)
Write ONLY these files in your group folder:
1. `NN-<slug>.html` for each topic you own: ONE complete `<section class="topic" id="uN-<slug>">` ...
   `<a class="top" href="#top">↑ top</a></section>`. First line inside: `<h3>N.k Title</h3>` with the NN, slug and
   N.k given in your scope (do not invent other numbers). Write each topic as its own file (keeps each Write small).
2. `short.html`: 10-14 `<dt>question</dt><dd>2-4 line answer</dd>` pairs covering YOUR topics (define / differentiate
   / expand / list / one-line formula). No numbers in front, no `<dl>` wrapper.
3. `long.html`: one frame per topic you own (at least 4 frames): `<h4>question in examiner wording</h4><ol>...</ol>`,
   8-12 points in writing order: definition → body points → "Draw Fig N.k (...)" → formula / numerical with final
   answer → table → conclusion. Last `<li>`: "If asked as 7.5 + 7.5: (a) = points 1-x, (b) = points y-z." No Q numbers.
- No other `id` attributes anywhere except the topic section id. No `<style>`, `<script>`, `style=`, `<img>`, emoji
  (only ✍ in `.draw` and ↑ in the top link), no ASCII art / box-drawing characters.
- **Figure numbers:** group A uses `Fig N.1` upward (max N.39); group B uses `Fig N.40` upward (max N.79). Number in
  order, no gaps, no repeats. Every in-text "Fig N.k" must match a figure you drew. The coordinator renumbers later.
- Unit III/IV text may point back to earlier units ("see Unit II, §2.3") but must not depend on them: give the
  formula again when you use it.

## Size and depth
- Each topic: hook, definition, at least ONE figure (big topics 2-4), 6-12 key points, a comparison table where a
  "differentiate" question is likely, a fully worked numerical wherever the topic has numbers, mnemonic when there is
  a list, quick recall last. Roughly 600-1300 words per topic.
- Numericals: compute in Python first (save the script in `calc\`), then copy the values. Show substitution steps
  in `<div class="ex"><b>Example</b><div class="step">...</div>...<span class="ans">...</span></div>`. State rounding.
- Class notes: cover every in-syllabus topic, formula and numerical in your assigned class-note files. Recompute each
  numerical; if the notes are wrong, show the correct working and add `<div class="note"><b>Common mistake:</b> ...</div>`
  naming what the notes did. **Skip class-note material outside the syllabus** (rule set by the student). Never copy
  a mistake. Never invent a statistic, date, source, company fact or quote. Use only the dated facts listed in the
  fact sheet below or in the class notes (and then attribute: "the class slides quote ...").

## Self-check (run before you finish; fix every HARD line that names your group's files)
```
"PY" "BUILD\assemble_endsem.py" <key> <N> --group <G>
```
It checks tags, ids, figure numbers and ranges, dangling "Fig" references, emoji, eaten LaTeX backslashes, and
KaTeX-renders all maths (throwOnError). Exit 0 and no HARD lines = done. Never pass `--write`. Never edit anything
outside your group folder (not `frag\`, not `build.py`, not the other group's folder).
Windows/tool gotchas: quote paths with spaces; if a Write of LaTeX ever produces a control character or a TAB the
checker reports it, rewrite that line. Do not write `\u` followed by four hex digits anywhere.

## Final reply (short)
Topics written (NN + title), figure count and numbers used, every numerical with its final answer, every class-note
mistake found (quote + correction), anything you could not verify, and the last line of the self-check output.

---------------------------------------------------------------------------------------------------------------

# Scopes

## ML (BCG-321-V) notation (use exactly; class-note notation wins where it is consistent and correct)
- K-means: objective (WCSS) `J = \sum_{j=1}^{k} \sum_{x_i \in C_j} \lVert x_i - \mu_j \rVert^2`; centroid
  `\mu_j = \frac{1}{|C_j|}\sum_{x_i \in C_j} x_i`; Euclidean `d = \sqrt{\sum (x_i - y_i)^2}`.
- Kernel K-means: `\lVert \phi(x) - \mu_j^{\phi} \rVert^2 = K(x,x) - \frac{2}{|C_j|}\sum_{x_i \in C_j} K(x, x_i) + \frac{1}{|C_j|^2}\sum_{x_i \in C_j}\sum_{x_l \in C_j} K(x_i, x_l)`;
  kernels as Unit II: `K(x,z) = (x \cdot z + c)^d`, `K(x,z) = e^{-\gamma \lVert x-z \rVert^2}`.
- PCA: `z = \frac{x - \mu}{\sigma}`; `cov(X,Y) = \frac{1}{n-1}\sum (x_i-\bar{x})(y_i-\bar{y})`; `C v = \lambda v`,
  `\det(C - \lambda I) = 0`; explained variance `\frac{\lambda_i}{\sum_j \lambda_j}`; projection `y = v^T (x - \bar{x})`.
- Kernel PCA: `K_{ij} = K(x_i, x_j)`; centring `\tilde{K} = K - 1_n K - K 1_n + 1_n K 1_n` (`1_n` = n x n matrix of 1/n);
  `\tilde{K}\alpha = \lambda \alpha`; projection `y_k(x) = \sum_i \alpha_{ki} \tilde{K}(x_i, x)`.
- Matrix factorization (class notes): `R \approx U V^T` (users x items); predicted rating `\hat{r}_{ui} = p_u \cdot q_i`;
  error `e_{ui} = r_{ui} - \hat{r}_{ui}`; updates `p_u \leftarrow p_u + \eta\, e_{ui}\, q_i`, `q_i \leftarrow q_i + \eta\, e_{ui}\, p_u`
  (regularised form adds `- \eta \lambda p_u`); baseline `\hat{r}_{ui} = \bar{r}_u + \bar{r}_i - \bar{r}`; `MSE = \frac{1}{n}\sum e^2`.
- Ensembles: AdaBoost weighted error `\epsilon_t = \sum_{i:\,h_t(x_i) \ne y_i} w_i`; `\alpha_t = \frac{1}{2}\ln\frac{1-\epsilon_t}{\epsilon_t}`;
  `w_i \leftarrow w_i\, e^{-\alpha_t y_i h_t(x_i)}` then normalise; `H(x) = \text{sign}\big(\sum_t \alpha_t h_t(x)\big)`; labels ±1.
  Soft voting = average of class probabilities. Out-of-bag fraction `(1 - 1/n)^n \to e^{-1} \approx 0.368`.
- Bayesian (Mitchell notation, as the class notes): `P(h \mid D) = \frac{P(D \mid h)\,P(h)}{P(D)}`;
  `h_{MAP} = \arg\max_{h} P(D \mid h)\,P(h)`; `h_{ML} = \arg\max_{h} P(D \mid h)`;
  `v_{NB} = \arg\max_{v_j} P(v_j)\prod_i P(a_i \mid v_j)`; m-estimate `\frac{n_c + m p}{n + m}`;
  belief network `P(y_1, \dots, y_n) = \prod_i P(y_i \mid Parents(Y_i))`; EM (k Gaussians, known σ):
  E-step `E[z_{ij}] = \frac{e^{-\frac{1}{2\sigma^2}(x_i - \mu_j)^2}}{\sum_{n=1}^{k} e^{-\frac{1}{2\sigma^2}(x_i - \mu_n)^2}}`,
  M-step `\mu_j = \frac{\sum_i E[z_{ij}]\, x_i}{\sum_i E[z_{ij}]}`.
- Gradient descent family (scalable ML): batch `\beta := \beta - \alpha \frac{1}{m}\sum_{i=1}^{m} \nabla J_i`,
  SGD `\beta := \beta - \alpha \nabla J_i` (one sample), mini-batch over b samples; use β as in Unit II.

## ML verified facts you may use (anything else dated or numeric: leave it out or take it from the class notes)
Mitchell cancer example: P(cancer)=0.008, P(+|cancer)=0.98, P(+|¬cancer)=0.03 → 0.0078 vs 0.0298, h_MAP = ¬cancer,
P(cancer|+) ≈ 0.21. Mitchell Bayes-optimal example: P(h1|D)=0.4 (+), P(h2|D)=0.3 (−), P(h3|D)=0.3 (−) → classify −
(0.6 vs 0.4) although h_MAP = h1 says +. Mitchell belief network (Fig 6.3): Storm, BusTourGroup → Campfire with
P(C|S,B)=0.4, P(C|S,¬B)=0.1, P(C|¬S,B)=0.8, P(C|¬S,¬B)=0.2 (priors of S and B are not given there; if you need them,
state your assumed values). Dates: k-means (Lloyd 1957, published 1982; MacQueen named it 1967), PCA (Pearson 1901,
Hotelling 1933), kernel PCA (Schölkopf, Smola, Müller 1998), bagging (Breiman 1996), random forests (Breiman 2001),
AdaBoost (Freund and Schapire 1995-97), Netflix Prize (2006-2009, USD 1 million), MapReduce paper (Dean and Ghemawat
2004), Apache Spark (UC Berkeley AMPLab, open-sourced 2010), AlexNet (2012), GANs (Goodfellow et al. 2014), ResNet
(2015), XGBoost (Chen and Guestrin 2016), LightGBM (Microsoft 2017), CatBoost (Yandex 2017), Transformer ("Attention Is
All You Need", Vaswani et al. 2017), federated learning (McMahan et al., Google, 2017), BERT (2018), GPT-3 (2020),
diffusion models (DDPM, Ho et al. 2020), SMOTE (Chawla et al. 2002), LIME (2016), SHAP (Lundberg and Lee 2017).
Data-growth figures on the class slides (2.5 exabytes per day, 90% of data created in the last two years, splice-site
10 million samples x 11 million features, Netflix > 1200 GB) are the SLIDE's numbers: attribute them ("the class
slides quote ...") and never present them as current.

### Scope ml-u3-A  (key ml, N 3, group A) — clustering and dimensionality reduction
Class notes: `classnotes\ml-u3\ml-unit-3\` pages 12-24 (clustering; SKIP the EM / mixture-model and spectral-
clustering pages, they are outside this unit's syllabus); `classnotes\ml-u3\u3-k-means\` (scanned textbook chapter
with the k = 2 numerical, read every PNG); `classnotes\ml-u3\u3-dimensionality-reduction\` (scanned, read every PNG);
`classnotes\ml-u3\u3-pca\` (slides; PC1 variance 9.88 / PC2 3.03 example); `classnotes\ml-u3\u3-matrix-factorization-and-completion\` page 1 (kernel k-means algorithmic steps).
Topics:
- `01-unsup.html` id `u3-unsup`, `3.1 Unsupervised learning and clustering`: what unsupervised learning is (one
  table vs supervised), clustering definition, hard vs soft clustering, types of clustering methods (partitioning,
  hierarchical, density-based, distribution/model-based, grid-based) as a tree figure, distance measures recap,
  applications (customer segmentation, image segmentation / colour quantization as in the notes, document grouping,
  anomaly detection).
- `02-kmeans.html` id `u3-kmeans`, `3.2 K-means clustering`: algorithm steps (numbered), flowchart figure, WCSS
  objective, centroid update, THE class-notes numerical (data x1 = 1,2,2,3,4,5; x2 = 1,1,3,2,3,5; k = 2; initial
  centres (2,1) and (2,3)) solved to convergence with a distance table per iteration and a scatter SVG of the final
  clusters (computed coordinates), choosing k with the elbow method (compute WCSS for k = 1..4 on the same data and
  plot it), k-means++ in one point, complexity, advantages, limitations (needs k, initialisation, outliers, only
  spherical/convex clusters → motivates kernel k-means).
- `03-kernel-kmeans.html` id `u3-kernel-kmeans`, `3.3 Kernel K-means`: why (two concentric rings figure), feature map
  φ and kernel trick, the feature-space distance formula above, algorithm steps from the notes, a small computed
  example (e.g. RBF kernel distances of one point to two small clusters), K-means vs kernel K-means table,
  cost (n x n kernel matrix).
- `04-dimred.html` id `u3-dimred`, `3.4 Dimensionality reduction`: curse of dimensionality, why reduce (6-8 reasons),
  feature selection (filter / wrapper / embedded) vs feature extraction (PCA, kernel PCA, LDA, autoencoders), tree
  figure, selection vs extraction table, everything in-syllabus from the scanned dimensionality-reduction notes.
- `05-pca.html` id `u3-pca`, `3.5 Principal Component Analysis (PCA)`: idea (rotate axes, PCs uncorrelated, PC1 max
  variance; the slides' 9.88 / 3.03 example), eigenvectors/eigenvalues in plain words (as the slides), steps
  (standardise → covariance → eigen → sort → choose k by explained variance → project) as a numbered list + flow
  figure, a FULL numerical on a small 2-D dataset (use the scanned notes' PCA numerical if there is one, otherwise
  x = 2.5,0.5,2.2,1.9,3.1,2.3,2,1,1.5,1.1 and y = 2.4,0.7,2.9,2.2,3.0,2.7,1.6,1.1,1.6,0.9): means, covariance matrix,
  characteristic equation, eigenvalues, eigenvectors, explained variance, projection of one point; scree-plot SVG;
  advantages / limitations.
- `06-kpca.html` id `u3-kpca`, `3.6 Kernel PCA`: why (non-linear structure), steps (kernel matrix → centre → eigen →
  normalise → project), kernels, a tiny computed centred-kernel example (3 points), PCA vs kernel PCA table.

### Scope ml-u3-B  (key ml, N 3, group B) — matrix factorization, matrix completion, ensembles
Class notes: `classnotes\ml-u3\u3-matrix-factorization-and-matrix-completion\` (all 16 pages, 12 numericals + practice
answers on the last page: recompute every one); `classnotes\ml-u3\u3-matrix-factorization-and-completion\` pages 2-4;
`classnotes\ml-u3\ml-unit-3\` pages 1-11 (model combination, voting, bagging, boosting); `classnotes\ml-u3\u3-ensemble-mothods\`
(bagging / random forest / boosting with sklearn: explain the parameters and observations in words; no code blocks).
Unit II §2.12 already gave a short first look at ensembles: here go deeper, do not just repeat it.
Topics:
- `07-mf.html` id `u3-mf`, `3.7 Matrix factorization`: definition, `R ≈ UVᵀ`, latent factors (user-movie figure),
  types (SVD, truncated SVD, NMF, ALS as in the notes), predicted rating as a dot product, error, MSE, regularised
  objective, gradient-descent update rules, the notes' Numericals 1-7 (recomputed), applications.
- `08-mc.html` id `u3-mc`, `3.8 Matrix completion`: problem (missing entries), low-rank assumption, Netflix problem,
  methods (factorization-based, rank-1 completion by determinant / proportional rows, baseline estimate, nuclear-norm
  minimisation in one point), the notes' Numericals 8-12 and the practice-question answers (recomputed; flag any
  wrong answer), factorization vs completion table.
- `09-ensemble.html` id `u3-ensemble`, `3.9 Ensemble methods and model combination`: why combine (bias / variance,
  diversity), model-combination schemes from the notes (voting, hard voting, soft voting with the notes' [0.36, 0.64]
  example recomputed, weighted voting, stacking in one point), types tree (bagging / boosting / stacking).
- `10-bagging.html` id `u3-bagging`, `3.10 Bagging (bootstrap aggregating)`: bootstrapping (notes), steps, block
  figure, aggregation (average vs majority), why variance drops, out-of-bag samples (compute 0.368), small worked
  example (a bootstrap sample + majority vote of 5 trees), advantages / disadvantages.
- `11-boosting.html` id `u3-boosting`, `3.11 Boosting and AdaBoost`: weak learners (notes), sequential idea figure,
  AdaBoost algorithm (numbered) with the formulas above, a computed round-1 (and round-2 if short) AdaBoost example on
  6-8 points (errors, ε, α, new weights summing to 1), gradient boosting in 3-4 points (fit residuals), advantages /
  disadvantages (notes), bagging vs boosting table (notes: bagging reduces variance, boosting reduces bias).
- `12-rf.html` id `u3-rf`, `3.12 Random forests`: algorithm (bootstrap rows + random feature subset at each split;
  common default √d features for classification, d/3 for regression), steps figure, prediction, OOB error, feature
  importance, the notes' observation (with max_features = all features a random forest equals bagging),
  advantages / limitations, decision tree vs bagging vs random forest table.

### Scope ml-u4-A  (key ml, N 4, group A) — scalable ML and recent trends
Class notes: `classnotes\ml-u4\u4-scalable-machine-learning\` (19 slides; read every PNG, they carry the figures).
Recent trends has no class notes: use standard textbook knowledge and ONLY the dated facts in the fact sheet.
Topics:
- `01-scalable.html` id `u4-scalable`, `4.1 Scalable machine learning: need and challenges`: definition, why
  (data growth, attributed to the slides), challenges from the slides (many samples, many features, data does not fit
  in memory, very many labels: 1 million labels → 1 million binary problems), problem families from the slides
  (regression / stock prediction, recommender systems: Netflix problem, collaborative filtering, latent factor model,
  ranking by pair/group comparison, semi-supervised learning: label propagation needs an n x n graph), challenge table.
- `02-scale-methods.html` id `u4-scale-methods`, `4.2 How ML is scaled: algorithms and systems`: the slides' three
  levels (faster optimisation algorithms, approximation algorithms, parallel / distributed computing), batch GD vs
  SGD vs mini-batch (formulas, table, a computed 2-step SGD example on 3 points of y = β₀ + β₁x), online learning, data
  parallelism vs model parallelism (figure), parameter server, synchronous vs asynchronous updates, MapReduce for ML
  (gradient sum as map + reduce, figure), Spark MLlib, GPUs/TPUs, sampling / hashing / dimensionality reduction.
- `03-trends-learning.html` id `u4-trends-learning`, `4.3 Recent trends in learning techniques`: deep learning (CNN,
  RNN/LSTM, Transformers), transfer learning and fine-tuning, self-supervised learning, generative models (GANs,
  diffusion, large language models), deep reinforcement learning, federated learning, AutoML, explainable AI (LIME,
  SHAP), continual / online learning, edge ML; each 2-4 points with what it is, why it matters, one example.
  A timeline figure using only fact-sheet dates.
- `04-trends-classify.html` id `u4-trends-classify`, `4.4 Recent trends in classification methods`: gradient-boosted
  trees (XGBoost, LightGBM, CatBoost), deep neural classifiers (CNN for images, transformer models such as BERT for
  text), ensembles and stacking, semi-supervised and active learning, extreme multi-label classification (link to the
  slides' many-labels challenge), imbalanced data (SMOTE, class weights), few-shot / zero-shot classification,
  explainability; classic vs modern classifiers table.

### Scope ml-u4-B  (key ml, N 4, group B) — Bayesian learning and inference
Class notes: `classnotes\ml-u4\u4-bayesian-inference\` (11 pages, Mitchell chapter 6 style: naive Bayes with
PlayTennis, m-estimate, conditional independence, Bayesian belief networks, learning BBNs, EM algorithm). Read every
PNG too (formulas are images). Unit II §2.4 already covers naive Bayes basics: here treat it the Bayesian-learning way.
Topics:
- `05-bayes.html` id `u4-bayes`, `4.5 Bayesian learning and Bayes theorem`: features of Bayesian learning methods
  (Mitchell's list), prior / likelihood / evidence / posterior (figure), Bayes theorem, product / sum / total
  probability rules, the cancer example computed.
- `06-map.html` id `u4-map`, `4.6 MAP and ML hypotheses, Bayes optimal classifier`: h_MAP, h_ML (when priors are
  equal), brute-force MAP learning steps, Bayes optimal classifier with the Mitchell example, Gibbs algorithm in 2
  points, MAP vs ML vs Bayes-optimal table.
- `07-nb.html` id `u4-nb`, `4.7 Naive Bayes classifier (Bayesian view)`: v_NB, the PlayTennis example from the notes
  (14 examples, new day sunny / cool / high / strong) fully recomputed (frequency table, both products, decision,
  normalised probability), m-estimate with a computed case, why "naive" works.
- `08-bbn.html` id `u4-bbn`, `4.8 Bayesian belief networks`: conditional independence (notes), representation (DAG +
  conditional probability tables), joint-probability formula, the Storm/BusTourGroup/Campfire network figure and a
  computed joint probability, inference (exact vs approximate / sampling), learning BBNs (notes: structure known and
  all variables observed; hidden variables → gradient ascent; structure unknown), naive Bayes vs BBN table.
- `09-em.html` id `u4-em`, `4.9 The EM algorithm`: when used (hidden variables), the notes' mixture of k Gaussians
  with known σ, E-step and M-step formulas, steps flowchart, one computed iteration on small 1-D data (choose e.g.
  x = 1, 2, 3, 8, 9, 10, σ = 1, initial μ = 2 and 9, or the notes' data if they give numbers), convergence (local
  maximum), EM vs k-means table.
- `10-inference.html` id `u4-inference`, `4.10 Bayesian inference`: belief updating (posterior ∝ likelihood x prior),
  sequential updating figure, a computed coin example (prior Beta(2,2), 7 heads in 10 tosses → Beta(9,5); posterior
  mean, MAP, MLE), MLE vs MAP vs full Bayesian table, Bayesian vs frequentist table, applications (spam filtering,
  medical diagnosis, A/B testing). Keep the maths easy (state the Beta update rule, do not derive it).

## Speech (BCG-307-V) notation (use exactly; same as Units I/II)
`x[n]` signal; `\hat{x}[n] = \sum_{k=1}^{p} a_k x[n-k]`; `e[n] = x[n] - \hat{x}[n]`; `A(z) = 1 - \sum_{k=1}^{p} a_k z^{-k}`;
synthesis filter `\frac{1}{A(z)}`, `H(z) = \frac{G}{A(z)}`; reflection coefficients `k_m` (from Levinson-Durbin, Unit II §2.3);
LAR `g_m = \log_{10}\frac{1 + k_m}{1 - k_m}`, inverse `k_m = \frac{10^{g_m} - 1}{10^{g_m} + 1}` (add one line: some books use
ln or flip the fraction because of a different sign convention for `k_m`; the behaviour is the same);
LSF polynomials `P(z) = A(z) + z^{-(p+1)} A(z^{-1})`, `Q(z) = A(z) - z^{-(p+1)} A(z^{-1})`, `A(z) = \frac{P(z) + Q(z)}{2}`
(for even p, P has the trivial root z = −1 and Q has z = +1; some books swap the names P and Q);
spectral distortion `SD = \sqrt{\frac{1}{N}\sum_{k}\Big[10\log_{10} S(k) - 10\log_{10}\hat{S}(k)\Big]^2}` dB
(continuous form with `\frac{1}{2\pi}\int_{-\pi}^{\pi} \dots d\omega` may be shown too);
ZCR `Z = \frac{1}{2N}\sum_{n} |\text{sgn}(x[n]) - \text{sgn}(x[n-1])|`; short-time energy `E = \sum_n x^2[n]`;
CELP excitation `u[n] = \beta\, u[n-T] + g\, c_k[n]`; weighting filter `W(z) = \frac{A(z/\gamma_1)}{A(z/\gamma_2)}`
(classic special case `\frac{A(z)}{A(z/\gamma)}`), where `A(z/\gamma)` has coefficients `a_k \gamma^k`;
codebook search: `y_k = H c_k` (H = lower-triangular matrix of the weighted synthesis filter's impulse response h[n]),
error `E_k = \lVert x - g\, y_k \rVert^2`, optimal gain `g_k = \frac{x^T y_k}{y_k^T y_k}`, choose k maximising `\frac{(x^T y_k)^2}{y_k^T y_k}`;
ZIR/ZSR: `y[n] = y_{ZIR}[n] + y_{ZSR}[n]`, new target `x' = x - y_{ZIR}`.

## Speech verified facts (use these; do not add other numbers about codecs/standards)
- Transparent LPC quantization (Paliwal and Atal, 1993): average SD about 1 dB, fewer than 2% outlier frames with SD
  2-4 dB, no frames above 4 dB.
- GSM full-rate (GSM 06.10, RPE-LTP): 13 kbps, 20 ms frames, 260 bits/frame; 8 LARs quantized with
  6, 6, 5, 5, 4, 4, 3, 3 bits = 36 bits per frame.
- LPC-10 (US Federal Standard 1015): 2.4 kbps, 22.5 ms frames (180 samples at 8 kHz), 54 bits/frame, order 10.
- FS-1016 CELP (US Federal Standard 1016): 4.8 kbps, 30 ms frames, 4 subframes of 7.5 ms, 144 bits/frame.
- CELP introduced by Schroeder and Atal (1985). LSF root finding with Chebyshev polynomials: Kabal and Ramachandran (1986).
- Pre-emphasis `1 - \alpha z^{-1}` with α typically 0.9-0.97. Classic weighting γ typically about 0.8-0.9.
- G.726 (ITU-T, 1990): ADPCM at 40 / 32 / 24 / 16 kbps = 5 / 4 / 3 / 2 bits per sample at 8 kHz; input is G.711
  64 kbps A-law / μ-law PCM converted to uniform PCM; backward-adaptive quantizer (scale factor adapts from past codes)
  and backward-adaptive pole-zero predictor with 2 poles and 6 zeros, both driven by the reconstructed signal, so no
  side information is sent; delay one sample (0.125 ms); replaces G.721 (32 kbps) and G.723 (24 / 40 kbps); 32 kbps
  is used in DECT cordless phones.
- G.728 (ITU-T, 1992), LD-CELP: 16 kbps; vector (block) size 5 samples = 0.625 ms; 10 bits per vector = 7-bit shape
  codebook (128 vectors) + 3-bit gain (1 sign + 2 magnitude) → 10 bits / 0.625 ms = 16 kbps; 50th-order synthesis
  filter adapted BACKWARD from previously decoded speech, updated once every 4 vectors (2.5 ms); backward-adaptive
  excitation gain (10th-order predictor on the log gain); perceptual weighting filter computed from the input, never
  transmitted; adaptive postfilter at the decoder; no LPC parameters, no pitch transmitted; algorithmic delay
  0.625 ms, one-way coding delay under 2 ms.
- G.729 (ITU-T, 1996), CS-ACELP: 8 kbps; 10 ms frames (80 samples) with two 5 ms subframes (40 samples); 5 ms
  look-ahead → 15 ms algorithmic delay; 10th-order LPC as LSPs quantized with 18 bits (switched MA-predictive
  two-stage VQ: L0 1 + L1 7 + L2 5 + L3 5). Bits per 10 ms frame = 80: LSP 18; pitch delay P1 8 (subframe 1),
  parity P0 1, P2 5 (subframe 2, relative); fixed codebook C1 13 + S1 4 and C2 13 + S2 4; gains GA1 3 + GB1 4 and
  GA2 3 + GB2 4. Pitch: subframe 1 fractional lags 19⅓ to 84⅔ with 1/3 resolution and integer lags 85-143.
  Algebraic codebook per subframe: 4 pulses of amplitude ±1, tracks i0: 0,5,...,35; i1: 1,6,...,36; i2: 2,7,...,37;
  i3: 3,8,...,38 and 4,9,...,39 → 3 + 3 + 3 + 4 = 13 position bits + 4 sign bits = 17 bits per subframe. Weighting
  filter `A(z/\gamma_1)/A(z/\gamma_2)` with γ1, γ2 adapted per frame. Annex A = reduced complexity, Annex B = VAD /
  DTX / comfort noise. Used widely in VoIP.

### Scope speech-u3-A  (key speech, N 3, group A) — quantization of LPC parameters and LSF
Class notes: `classnotes\speech-u3\3-unit\` pages 1-15 (text.txt; PNGs where present) and
`classnotes\speech-u3\quantization-unit-2-and-3\` (8 handwritten PNGs: scalar quantization basics; use what belongs
to LPC-parameter quantization, the rest is Unit II).
Topics:
- `01-lpcquant.html` id `u3-lpcquant`, `3.1 Quantization of LPC parameters: why and what`: parameters per frame,
  why direct `a_k` quantize badly (unbounded, stability not guaranteed, sensitive), representations tree (RC, LAR,
  arcsine RC, LSF), scalar vs vector quantization of LPC (notes), computed bit-rate example (bits per frame / frame
  length), representation comparison table.
- `02-sd.html` id `u3-sd`, `3.2 Spectral distortion measures`: purpose (notes), SD formula, a computed example on
  4-6 spectrum values (Python), transparency criterion (fact sheet), other measures from the notes (Itakura-Saito,
  log-likelihood ratio, cepstral distance, spectral envelope distance, weighted Euclidean LSF distance) with formula
  or one-line idea each, measures table, figure (original vs quantized envelope, SVG from computed points).
- `03-rclar.html` id `u3-rclar`, `3.3 Quantization based on reflection coefficients and log area ratio`: RCs from
  Levinson-Durbin, |k_m| < 1 ⇔ stable, acoustic-tube (area ratio) picture, sensitivity grows as |k| → 1 (computed
  `dg/dk = \frac{2}{\ln 10\,(1-k^2)}` at k = 0, 0.5, 0.9, 0.99), LAR definition + inverse, computed k → LAR table,
  arcsine RC in one point, advantages / limitations of each (notes), RC vs LAR table (notes), GSM 36-bit LAR example.
- `04-bitalloc.html` id `u3-bitalloc`, `3.4 Bit allocation`: definition, purpose and factors (notes), methods (fixed
  table, sensitivity-based, greedy marginal-return, optimal formula
  `b_i = \bar{b} + \frac{1}{2}\log_2 \frac{\sigma_i^2}{\left(\prod_{j=1}^{M} \sigma_j^2\right)^{1/M}}` with a computed
  4-parameter example, round to integers keeping the total), static vs dynamic allocation, GSM LAR table and LPC-10
  54 bits / 22.5 ms = 2.4 kbps computed.
- `05-lsf.html` id `u3-lsf`, `3.5 Line spectral frequencies (LSF)`: why introduced (notes), P(z) and Q(z), properties
  (roots on the unit circle, interlaced, ascending 0 < ω1 < ... < ωp < π, ordered ⇔ stable, close pairs mark formants,
  smooth interpolation, local sensitivity), unit-circle SVG with interlaced roots, LSF vs RC/LAR table (notes).
- `06-lpc2lsf.html` id `u3-lpc2lsf`, `3.6 LPC to LSF conversion`: steps (form P and Q, remove trivial roots, find the
  roots by polynomial root-finding or Chebyshev / grid search with sign changes + bisection, convert to Hz =
  `\frac{\omega f_s}{2\pi}`, sort), flowchart, a computed order-2 example from the Unit II result a1 = 0.75, a2 = −0.25
  (A(z) = 1 − 0.75z⁻¹ + 0.25z⁻²): P, Q, reduced polynomials, ω values in radians and Hz at 8 kHz, interlacing check;
  LSF → LPC back-conversion (multiply the second-order factors).
- `07-lsfquant.html` id `u3-lsfquant`, `3.7 Quantization based on LSF`: why LSFs are preferred (notes), methods
  (scalar non-uniform, differential Δω, predictive / interframe, vector, split VQ, multistage VQ) as in the notes, G.729
  18-bit LSP quantizer, stability safeguard (re-sort + minimum spacing), subframe interpolation, weighted distance,
  applications (notes: GSM, AMR, G.729), methods comparison table.

### Scope speech-u3-B  (key speech, N 3, group B) — the LPC coder
Class notes: `classnotes\speech-u3\3-unit\` pages 16-32 (text.txt; PNGs where present).
Topics:
- `08-lpcmodel.html` id `u3-lpcmodel`, `3.8 LPC model of speech production`: source-filter recap, model equation
  `x[n] = \sum_{k=1}^{p} a_k x[n-k] + G\,u[n]`, H(z) = G/A(z), excitation switch (impulse train with pitch period T vs
  white noise), parameters per frame (p coefficients, gain, V/UV, pitch), block-diagram figure, assumptions (notes),
  gain from the residual energy `G = \sqrt{E_p}` with the Unit II order-2 example (E₂ = 3.0 → G computed), applications.
- `09-codec.html` id `u3-codec`, `3.9 Structures of LPC encoders and decoders`: encoder blocks as a numbered list +
  block figure (pre-emphasis, framing + window, autocorrelation, Levinson-Durbin, coefficient conversion and
  quantization, pitch + voicing, gain, bit packing), decoder blocks + figure (unpack, excitation generator, gain,
  1/A(z), de-emphasis, interpolation), LPC-10 numbers from the fact sheet with the bits-per-second computation,
  encoder vs decoder table, advantages / limitations of LPC-based systems (notes).
- `10-voicing.html` id `u3-voicing`, `3.10 Voicing detection`: definition, why needed, features (notes: zero-crossing
  rate, short-time energy, autocorrelation / normalised autocorrelation at the pitch lag, first reflection coefficient
  R(1)/R(0), prediction gain, low- vs high-band energy) with formulas, decision flowchart (SVG, branches), a computed
  example on a voiced-like and a noise-like frame (energy, ZCR, R(1)/R(0)), errors and their sound (voiced→unvoiced
  = hoarse, unvoiced→voiced = buzzy), applications (notes), features table.
- `11-limits.html` id `u3-limits`, `3.11 Limitations of the LPC model`: every limitation in the notes (all-pole: no
  zeros for nasals; binary excitation: no mixed voicing; quantization sensitivity; pitch / voicing errors; noise;
  stationarity assumption; fixed order; speaker / language variation; buzzy synthetic quality), limitation → effect →
  remedy table (remedies: CELP, mixed-excitation coders such as MELP, pole-zero models, higher order, LSF quantization,
  noise suppression), a figure.

### Scope speech-u4-A  (key speech, N 4, group A) — CELP model, analysis-by-synthesis, codebook search
No class notes: use standard textbook knowledge (W.C. Chu, "Speech Coding Algorithms"; A.M. Kondoz, "Digital
Speech", both on the syllabus) and ONLY the fact-sheet numbers.
Topics:
- `01-celpmodel.html` id `u4-celpmodel`, `4.1 CELP speech production model`: LPC vocoder vs CELP (why: no V/UV switch,
  excitation chosen from codebooks), model figure (adaptive codebook + fixed codebook, gains β and g, sum, 1/A(z)),
  excitation equation, frame vs subframe, LPC vocoder vs CELP table, FS-1016 as an example.
- `02-abs.html` id `u4-abs`, `4.2 Analysis-by-synthesis (AbS)`: open-loop vs closed-loop figure and table, the
  principle (encoder contains the decoder, tries candidates, picks the minimum weighted error), perceptual weighting
  (noise hidden under formants), W(z) formulas, computed `A(z/\gamma)` coefficients for a1 = 0.75, a2 = −0.25,
  γ = 0.8, weighted error formula, why AbS beats open loop.
- `03-encoder.html` id `u4-encoder`, `4.3 Generic CELP encoder`: frame-level steps (LPC analysis, LSF quantization,
  interpolation) and subframe-level steps (target, adaptive codebook search, fixed codebook search, gain quantization,
  memory update) as numbered lists, block figure, FS-1016 bit-rate computation (144 bits / 30 ms).
- `04-decoder.html` id `u4-decoder`, `4.4 Generic CELP decoder`: steps, figure, adaptive postfilter (short-term
  `\frac{A(z/\gamma_n)}{A(z/\gamma_d)}`, long-term pitch postfilter, tilt compensation) in plain words, encoder vs
  decoder table.
- `05-search.html` id `u4-search`, `4.5 Excitation codebook search`: problem set-up, `y_k = H c_k`, error, optimal gain
  derivation in 3 lines, search criterion, a computed toy example (h = [1, 0.5, 0.25], three codevectors of length 3,
  a target x; table of x·y, y·y, criterion, gain; pick the best), complexity and ways to cut it (overlapping, sparse,
  ternary, algebraic codebooks).
- `06-statesave.html` id `u4-statesave`, `4.6 State-save method`: what the filter state (memory) is, the method as a
  numbered list + flowchart (save state → for each candidate: restore, filter, error → pick → filter the winner to
  advance the state), cost.
- `07-zizs.html` id `u4-zizs`, `4.7 Zero-input zero-state method`: superposition (ZIR from memory only + ZSR from input
  only), compute ZIR once, subtract from the target, each candidate needs only the ZSR (H c_k), a computed proof on
  small numbers (e.g. 1/(1 − 0.5z⁻¹) with y[−1] = 2 and input c = [1, 0, −1]: full output = ZIR + ZSR), figure,
  state-save vs zero-input zero-state table.

### Scope speech-u4-B  (key speech, N 4, group B) — adaptive codebook, LD-CELP, ACELP, ITU-T standards
No class notes: textbook knowledge (Chu, Kondoz) and ONLY the fact-sheet numbers.
Topics:
- `08-adaptive.html` id `u4-adaptive`, `4.8 CELP based on adaptive codebook`: pitch redundancy, adaptive codebook =
  past-excitation buffer, codevector for lag T is u[n − T], lag shorter than the subframe → periodic repetition,
  fractional lags by interpolation (G.729 1/3 resolution), buffer figure (SVG), adaptive vs fixed codebook table.
- `09-acbsearch.html` id `u4-acbsearch`, `4.9 Adaptive codebook search`: open-loop pitch estimate then closed-loop
  search around it, criterion `\frac{(x^T y_T)^2}{y_T^T y_T}`, gain β, then the fixed-codebook search on the updated
  target `x_2 = x - \beta y_T`, a computed toy example (short past-excitation buffer, two or three candidate lags),
  relative (differential) lag coding in the second subframe (G.729 P2 5 bits), flowchart.
- `10-ldcelp.html` id `u4-ldcelp`, `4.10 Low-Delay CELP (LD-CELP)`: what makes coding delay (frame buffering,
  look-ahead, processing, transmission), why low delay matters (echo, tandeming, interactivity), forward vs backward
  adaptation (figure + table), how LD-CELP gets 0.625 ms (small vectors, backward LPC / gain / weighting), block figure.
- `11-acelp.html` id `u4-acelp`, `4.11 Algebraic CELP (ACELP)`: sparse ±1 pulse codebook, interleaved single-pulse
  permutation tracks (G.729 track table), bit count 17 per subframe computed, no stored codebook, fast focused search,
  stochastic vs algebraic codebook table, where ACELP is used (G.729, also GSM-EFR / AMR family: say only "ACELP-based").
- `12-g726.html` id `u4-g726`, `4.12 ITU-T G.726 (ADPCM)`: fact-sheet content, encoder and decoder block figures,
  bits-per-sample ↔ rate table computed, why backward adaptation needs no side information.
- `13-g728.html` id `u4-g728`, `4.13 ITU-T G.728 (LD-CELP at 16 kbps)`: fact-sheet content as a parameter table,
  encoder/decoder block figure showing the backward-adaptation blocks, 16 kbps computation; link to §4.10.
- `14-g729.html` id `u4-g729`, `4.14 ITU-T G.729 (CS-ACELP at 8 kbps)`: fact-sheet content, frame / subframe timing
  figure, the 80-bit allocation table (must sum to 80; check in Python), delay computation, Annexes A and B, then a
  comparison table G.711 (64 kbps PCM, the reference) vs G.726 vs G.728 vs G.729 (rate, technique, frame / vector size,
  delay, adaptation, typical use).
