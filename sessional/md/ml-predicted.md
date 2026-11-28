BCG-321-V · BCA SEMESTER V

# Machine Learning-1

Predicted questions · end-semester · 75 marks = 10 × 1.5 + 4 × 15 · Full notes: ml-full-notes.html

## Predicted questions End-semester · 15-mark answers

Paper: Q1 = 10 × 1.5 marks over the whole syllabus, then any 4 of 6 questions × 15 marks. Each answer below is written to the 15-mark length and says what to keep when a smaller part is asked.

### Why these questions

The predicted questions for Machine Learning (BCG-321-V) are derived directly from an analysis of four university examination papers: two gold-standard BCA (General) / B.Sc (MAC) papers from the current scheme (December 2025), paired with two medium-standard B.Tech papers sharing identical syllabus topics.

#### Evidence ledger

| Examination paper | Subject code | Paper slot | Tier | Syllabus relevance |
|---|---|---|---|---|
| Dec 2025 BCA (General) V Sem | BCG-321-V / BCA-DS-23-305 | 311504 | GOLD | Exact current syllabus and scheme (75 marks, 3 hours). |
| Dec 2025 B.Sc (MAC) V Sem | BCG-321-V / BCA-DS-23-305 | 326504 | GOLD | Identical subject syllabus and parallel university examination slot. |
| Dec 2024 B.Tech CE | PCC-CS-D-501 | — | MEDIUM | Identical core topics (PCA, SVM, decision trees, naive Bayes). |
| Dec 2021 B.Tech IT | PEC-ITD-702 | — | MEDIUM | University degree paper covering regression, Bayesian inference, and clustering. |

#### Topic frequency in analyzed papers

| Topic | Syllabus unit | Appearances (of 4) | Tier | Core recurring exam focus |
|---|---|---|---|---|
| Support Vector Machines (SVM) & Kernels | Unit II | 4 | Very likely | Hyperplane, margin derivation $2/\lVert w \rVert$, soft margin, slack variables $\xi_i$, kernel trick. |
| Decision Trees (ID3, Entropy & IG) | Unit II | 4 | Very likely | Tree construction steps, entropy, information gain numerical, continuous attributes, pruning. |
| Naive Bayes & Bayes' Theorem | Unit II | 4 | Very likely | Probabilistic classification, conditional independence, email spam / medical numericals, Laplace smoothing. |
| Principal Component Analysis (PCA) | Unit III | 4 | Very likely | Asked in both Dec 2025 gold papers (15 marks each), and in the Dec 2024 B.Tech paper as “an unsupervised method for dimensionality reduction”; covariance matrix, eigenvalues, 2D to 1D numerical. |
| Bayesian Learning & Inference | Unit IV | 3 | Very likely | MAP vs ML hypotheses, Bayes optimal classifier, Bayesian belief networks (DAG and CPT). |
| Linear vs Logistic Regression & Cost Function | Unit II | 4 | Very likely | Least-squares derivation, MSE cost function, gradient descent, sigmoid activation, log-loss. |
| Matrix Factorization, Completion & SVD | Unit III | 4 | Likely | Singular Value Decomposition (SVD), low-rank approximation, recommender systems. |
| Model Evaluation & Overfitting | Unit I / II | 4 | Likely | Confusion matrix (accuracy, precision, recall, F1), bias-variance trade-off, training vs test error. |
| Scalability in Machine Learning | Unit IV | 2 | Likely | Challenges of large datasets, SGD vs mini-batch, data parallelism, model parallelism, MapReduce. |
| Recent Trends in Machine Learning | Unit IV | 4 | Very likely | Deep learning (CNN, RNN, Transformer), reinforcement learning, federated learning, transfer learning. |
| Data Representation & Preprocessing | Unit I | 2 | Likely | Numerical vectors, categorical encodings, graph adjacency, feature scaling, normalisation. |
| K-Means & Kernel K-Means | Unit III | 2 | Likely | Iterative assignment and re-centering algorithm, WCSS objective, non-linear cluster separation. |
| K-Nearest Neighbours (KNN) | Unit II | 2 | Likely | Instance-based classification, Euclidean distance, odd k, voting, tie-breaking. |
| Ensemble Methods | Unit III | 1 | Likely | Voting, bagging, boosting (AdaBoost), random forest vs decision trees. |

#### Out-of-syllabus topics observed in past papers

- **Self-organizing feature maps (SOFM)**: asked in older engineering papers, not in the BCA syllabus.
- **Time-series models (AR, ARMA, ARIMA)**: asked in B.Tech papers, outside the current curriculum.
- **Neural network backpropagation & activation calculus**: general deep learning concepts are tested in Unit IV, but manual multi-layer backpropagation derivations are out of scope.
- **RPL algorithm**: both Dec 2025 papers ask about an "RPL algorithm". This name is not in the syllabus or the class notes. Ask your teacher what it refers to before the exam.

The evidence is exceptionally strong: two gold papers from the current BCA scheme (December 2025) plus two matching degree papers confirm that PCA, SVM, decision trees, naive Bayes, Bayesian inference, and scalability form the core repeating spine of the end-semester examination.

### Predicted paper

End-semester theory paper structure: Part A (Question 1) contains 10 compulsory short-answer questions (1.5 marks each = 15 marks) spanning the entire syllabus; Part B (Questions 2–7) contains 6 full-length questions (15 marks each), from which the student must attempt any 4 (60 marks). Total = 75 marks, 3 hours.

> **Why this shape:** the official scheme asks for "one and half questions from each Unit" in Part B. The two papers with your own code did not follow it closely: Dec 2025 311504 gave Unit II 30 of 90 Part B marks and Unit IV 30, while 326504 gave Unit II 50 and Unit I nothing. Both made PCA a full 15-mark question. This paper follows 311504: Unit II heaviest (SVM, kernels, decision trees, naive Bayes), a full PCA question for Unit III, and Unit IV split across scalability, recent trends and Bayesian learning. Unit I mostly comes through Question 1.

#### Part A — Compulsory short questions (10 × 1.5 = 15 marks)

1. State the bias-variance trade-off and explain how model complexity affects both error components.
2. Differentiate linear regression and logistic regression in terms of hypothesis function and output range.
3. What is the central idea behind Singular Value Decomposition (SVD) in matrix factorization?
4. Define overfitting with a concrete everyday machine learning example.
5. Write the mathematical expressions for precision, recall, and accuracy given a binary confusion matrix.
6. How does kernel K-means differ fundamentally from conventional K-means clustering?
7. Differentiate Artificial Intelligence, Machine Learning, and Deep Learning in terms of scope and feature representation.
8. Define reinforcement learning and identify its three fundamental elements: agent, environment, and reward.
9. Distinguish entropy and information gain as used in decision tree induction.
10. Differentiate training error and generalization error.

#### Part B — Long-answer choices (Attempt any 4 of 6 × 15 = 60 marks)

- **Q2.** (a) Explain soft-margin Support Vector Machines, the role of slack variables, and how outliers and overlapping classes are handled (10 marks) (b) Discuss how data is represented in machine learning: numerical vectors, categorical encodings, and graph representations (5 marks) → Q2, Q11
- **Q3.** (a) Explain the kernel trick and its significance in transforming non-linear problems into linearly separable spaces, listing common kernel functions (10 marks) (b) Outline the decision tree learning algorithm using entropy and information gain (5 marks) → Q3, Q4
- **Q4.** Principal Component Analysis (PCA): derive the covariance matrix, compute eigenvalues and eigenvectors, and reduce the data $X_1 = [4, 8, 13, 7]$ and $X_2 = [11, 4, 5, 14]$ from 2 to 1 dimension with full steps; explain the curse of dimensionality (15 marks) → Q1
- **Q5.** (a) Discuss the challenges of applying traditional algorithms to large datasets and explain how scalability is achieved via SGD, mini-batch, data parallelism, and model parallelism (10 marks) (b) State Bayes' theorem and explain how the Naive Bayes classifier performs classification (5 marks) → Q7, Q5
- **Q6.** (a) Discuss recent trends in machine learning: deep learning, reinforcement learning, federated learning, and transfer learning (10 marks) (b) Explain Bayesian learning, the MAP hypothesis, and the ML hypothesis (5 marks) → Q8, Q6
- **Q7.** Write short notes on any three: (a) Matrix factorization and matrix completion in recommender systems (5 marks) (b) Model evaluation metrics and the confusion matrix (5 marks) (c) Federated learning and privacy-preserving ML (5 marks) → Q13, Q12, Q8

### Cue sheet — every answer in one screen

Revise from this first: each line is the skeleton of that answer — the recall points, the figure to draw, and the mnemonic. Expand it into sentences in the exam.

- **Q1. Principal Component Analysis (PCA) & Dimensionality Reduction**: PCA rotates coordinate axes onto eigenvectors of the covariance matrix; eigenvalues equal variance explained along each axis; projecting mean-centred data onto the top eigenvector reduces 2D data to 1D while preserving 82.12% of variance. · **Draw:** Fig 3.11 · Fig 3.12 · **Mnemonic S-C-E-S-P**: **S**tandardise, **C**ovariance matrix, **E**igenvalues & eigenvectors, **S**ort by variance share, **P**roject data.

- **Q2. Support Vector Machines (SVM), Maximum-Margin Hyperplane & Soft Margin**: SVM finds the hyperplane minimising $\frac{1}{2}\lVert w \rVert^2$ to maximise margin $2/\lVert w \rVert$; support vectors satisfy $y_i(w^Tx_i+b)=1$; soft margin adds slack variables $\xi_i$ penalised by $C$ to tolerate outliers. · **Draw:** Fig 2.19 · Fig 2.20 · **Mnemonic H-M-S**: **H**yperplane in the centre, **M**argin width $2/\lVert w \rVert$, **S**upport vectors on the bounding lines.

- **Q3. Non-Linearity, The Kernel Trick & Kernel K-Means**: The kernel trick computes inner products in high-dimensional feature space as $K(x,z)=\phi(x)\cdot\phi(z)$ without explicit mapping; enables SVM and Kernel K-means to form non-linear boundaries. · **Draw:** Fig 2.21 · Fig 3.6 · **Mnemonic L-P-R-S**: **L**inear, **P**olynomial, **R**BF, **S**igmoid ("Learn Pattern Recognition Safely").

- **Q4. Decision Tree Induction (ID3), Entropy, Information Gain & Key Issues**: ID3 recursively splits attributes maximizing Information Gain $IG(S,A)=H(S)-\sum\frac{|S_v|}{|S|}H(S_v)$; Gini impurity $1-\sum p_i^2$ is used by CART; continuous features are thresholded; pruning cures overfitting. · **Draw:** Fig 2.5 · Fig 2.6 · **Mnemonic E-G-S-R**: **E**ntropy computation, **G**ain evaluation, **S**plit on maximum gain, **R**ecurse until leaf nodes pure.

- **Q5. Bayes' Theorem, Naive Bayes Classification & Email Spam Numerical**: Bayes' theorem updates priors with feature likelihoods; Naive Bayes assumes class-conditional independence: $\hat{C}=\arg\max P(C)\prod P(x_i|C)$; email with word "offer" yields $0.48/0.52\approx 92.31\%$ spam posterior. · **Draw:** Fig 2.9 · Fig 2.10 · **Mnemonic P-L-P**: **P**rior $\times$ **L**ikelihood $\to$ **P**osterior ("Past Learning Predicts").

- **Q6. Bayesian Learning, Inference, MAP/ML Hypotheses & Belief Networks**: $h_{MAP}=\arg\max P(D|h)P(h)$ includes priors while $h_{ML}$ ignores them; Bayes optimal votes across all hypotheses; BBN factorises joint probability as $\prod P(X_i|\text{Parents}(X_i))$ using DAG conditional independencies. · **Draw:** Fig 4.15 · Fig 4.19 · **Mnemonic M-A-P vs M-L**: **MAP** = **M**aximum **A P**osteriori (incorporates Prior); **ML** = **M**aximum **L**ikelihood (Lacks prior).

- **Q7. Scalable Machine Learning: Challenges, SGD & Distributed Systems**: Scalable ML addresses big $N, D, K$ using mini-batch/SGD for efficient gradient steps, data parallelism (splitting rows), model parallelism (splitting layers), and parameter servers or MapReduce for distributed aggregation. · **Draw:** Fig 4.1 · Fig 4.7 · **Mnemonic S-F-M-L** for challenges: **S**amples, **F**eatures, **M**emory exhaustion, **L**abel spaces. **F-A-P** for scaling: **F**aster algorithms, **A**pproximations, **P**arallel distributed systems.

- **Q8. Recent Trends in Machine Learning & AI vs ML vs Deep Learning**: $\text{AI} \supset \text{ML} \supset \text{DL}$; deep learning learns hierarchical representations from raw data; transfer learning fine-tunes pre-trained models; reinforcement learning optimizes policies via rewards; federated learning aggregates edge updates privately. · **Draw:** Fig 1.2 · Fig 4.10 · **Mnemonic D-T-R-F**: **D**eep learning, **T**ransfer learning, **R**einforcement learning, **F**ederated learning ("Data Transforms Real Futures").

- **Q9. Derive the expression for minimizing the cost function in linear regression using ordinary least squares and gradient descent. Differentiate linear and logistic regression, and explain the role of regularization.**: Least squares minimizes $J = \frac{1}{2m}\sum (h - y)^2$; partial derivatives give closed-form $\beta_1 = S_{xy}/S_{xx}$ and $\beta_0 = \bar{y} - \beta_1\bar{x}$; logistic regression uses log-loss to maintain convexity; L1 induces sparsity, L2 shrinks weights. · **Draw:** Fig 2.23 · Fig 2.24 · **Mnemonic H-C-G**: **H**ypothesis predicts, **C**ost scores error, **G**radient descends toward minimum ("Honest Computation Guides").

- **Q10. Explain the K-Nearest Neighbours (KNN) algorithm. Classify a query point with a worked numerical, and discuss the choice of k, the necessity of feature scaling, and tie-breaking strategies.**: KNN stores training instances; finds $k$ nearest by Euclidean metric; small $k$ overfits, large $k$ underfits; odd $k$ avoids ties; feature scaling is compulsory. · **Draw:** Fig 2.3 · Fig 2.4 · **Mnemonic D-S-K-V**: **D**istances computed, **S**ort ascending, select **K** neighbours, **V**ote majority ("Data Scientists Know Values").

- **Q11. Explain how data is represented in machine learning systems, covering numerical, categorical, and graph-based representations. Describe data preprocessing and feature engineering techniques.**: Feature vectors organize tabular data in $\mathbb{R}^d$; one-hot encoding prevents false ranking; graphs store relational links via adjacency matrices $O(V^2)$ or lists $O(V+E)$; feature scaling balances distance calculations. · **Draw:** Fig 1.16 · Fig 1.18 · **Mnemonic N-C-O**: **N**umeric, **C**ategorical, **O**rdinal data; **D-U-W**: **D**irected, **U**ndirected, **W**eighted graphs.

- **Q12. Explain model evaluation metrics for classification and regression. Differentiate training vs testing data, training vs generalization error, and explain the bias-variance trade-off with overfitting.**: Expected error = $\text{Bias}^2 + \text{Variance} + \text{Noise}$; precision penalizes false alarms, recall penalizes missed targets; F1 is harmonic mean; $R^2 = 1 - SSE/SST$ measures regression variance explained. · **Draw:** Fig 1.3 · Fig 1.4 · **Mnemonic P-R-A-F**: **P**recision, **R**ecall, **A**ccuracy, **F**1-score; **B-V-T**: **B**ias-**V**ariance **T**rade-off.

- **Q13. Explain matrix factorization and matrix completion in machine learning. Discuss Singular Value Decomposition (SVD), the role of regularization in the matrix-factorization objective, and applications in recommender systems.**: Matrix factorization splits ratings into $P Q^T$; SGD trains on observed ratings using error $e = r - p \cdot q$; regularization $\lambda$ prevents weight explosion; rank-1 completion requires zero determinant ($ad - bc = 0$). · **Draw:** Fig 3.16 · Fig 3.18 · **Mnemonic U-V-L-R**: **U**sers, **V**ariables/items, **L**atent factors, **R**egularization ("Users Value Latent Recommendations").

- **Q14. Explain the K-means clustering algorithm. Solve the 1-D numerical for dataset {2, 4, 10, 12, 3, 20, 30, 11, 25} with initial centroids m1 = 2, m2 = 4 until convergence. Explain kernel K-means and show why it is needed.**: K-means alternates nearest assignment with centroid averaging to minimize WCSS; fails on non-convex shapes; kernel K-means maps data into Hilbert space via $K(x, z)$ to separate non-linear manifolds. · **Draw:** Fig 3.3 · Fig 3.6 · **Mnemonic A-A-R**: **A**ssign to nearest centroid, **A**verage cluster members, **R**epeat until convergence.

- **Q15. Explain ensemble methods in machine learning. Differentiate bagging and boosting, describe the Random Forest algorithm, and explain when to prefer a Random Forest over a single decision tree.**: Bagging trains parallel trees on bootstrap samples to cut variance; Random Forest evaluates only $m \approx \sqrt{p}$ features per split to decorrelate trees; boosting trains sequential models to cut bias; single trees win on interpretability. · **Draw:** Fig 3.23 · Fig 3.27 · **Mnemonic B-F-V**: **B**ootstrap rows, **F**eature subsets at splits, **V**ote majority ("Better Forests Vote").

- **Q16. Explain the primary types of machine learning: supervised, unsupervised, and reinforcement learning. Describe the steps in designing a learning system, key perspectives and issues, and real-world applications including medicine.**: ML improves at $T$ via $E$ measured by $P$; Mitchell designs systems via Experience $\to$ Target $V$ $\to$ Linear representation $\to$ LMS algorithm; loop connects Performance System, Critic, Generalizer, Experiment Generator. · **Draw:** Fig 1.1 · Fig 1.7 · **Mnemonic E-T-R-A**: **E**xperience, **T**arget function, **R**epresentation, **A**lgorithm; **P-C-G-E**: **P**erformance, **C**ritic, **G**eneralizer, **E**xperiment generator.

### Q1. Principal Component Analysis (PCA) & Dimensionality Reduction

Unit III · 15 marks · Very likely · A full 15-mark question in both papers with your own code: this exact table in Dec 2025 BCA paper 311504 Q4, and the covariance matrix and eigenvectors in Dec 2025 B.Sc paper 326504 Q3. Also in both B.Tech papers (Dec 2024 Q3, unnamed; Dec 2021 Q3(a)). 4 of 4 papers.

> **Definition: Principal Component Analysis (PCA)** is an orthogonal linear transformation that converts possibly correlated variables into a set of linearly uncorrelated variables called **principal components** (PCs). The first principal component (**PC1**) accounts for the largest possible variance in the data; each succeeding component accounts for the highest variance possible under the condition that it is orthogonal (perpendicular) to all preceding components.

**Fig 3.11 · The four points of the numerical below, with the mean and the two PC directions through it**

Diagram labels: X1 | X2 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | PC1 | PC2 | (4,11) | (8,4) | (13,5) | (7,14) | mean

Draw it: axes 0 to 14 (X1) and 0 to 16 (X2); four dots; the mean in the middle; a solid line through the mean going down-right (PC1) and a dashed line going up-right (PC2), perpendicular to it.

**Fig 3.12 · PCA steps as a flowchart**

Diagram labels: Start | Data matrix X (N examples, n features) | Standardise if units differ; compute means | Covariance matrix S (divisor N minus 1) | Eigenvalues from det(S minus lambda I) = 0 | Eigenvectors, normalised; sort by eigenvalue | Enough variance kept? (no: keep one more PC) | Project: X_new = F times (X minus mean) | Stop

Draw it: oval, parallelogram, four process boxes, a diamond (no exit goes back up to the eigenvector box), highlighted projection box, oval.

- **Dimensionality reduction** transforms high-dimensional data into a lower-dimensional representation while preserving as much relevant information and structure as possible.
- **Curse of dimensionality**: as the feature dimension $d$ grows, space volume increases exponentially, data points become sparse, and pairwise Euclidean distances converge to nearly identical values ($(\text{std}/\text{mean}) \to 0$). Distance-based learners (KNN, K-means) become ineffective.
- **Feature extraction vs selection**: feature selection keeps a subset of the original variables; PCA is an unsupervised feature extraction method that synthesises completely new composite features from linear combinations of all original inputs.
- **Variance as information**: directions with greater data spread contain higher discriminatory signal; axes with negligible variance often represent redundant noise and can be safely eliminated.
- **Sample covariance matrix ($S$)**: quantifies linear relationships between feature pairs across $N$ observations, calculated with divisor $N-1$: $S_{jk} = \frac{1}{N-1}\sum_{i=1}^N (x_{ij} - \bar{x}_j)(x_{ik} - \bar{x}_k)$.
- **Eigenvalues ($\lambda$)**: solving the characteristic equation $\det(S - \lambda I) = 0$ yields eigenvalues equal to the exact variance explained along each corresponding principal component axis.
- **Eigenvectors ($e$)**: unit vectors solving $(S - \lambda I)u = 0$ define the orientation of each principal component axis in the original feature space.
- **Total variance conservation**: the sum of the eigenvalues equals the sum of the original sample variances ($\sum \lambda_i = \text{tr}(S)$); PCA merely redistributes total variance onto uncorrelated axes.
- **Orthogonality and decorrelation**: because $S$ is real and symmetric, all eigenvectors corresponding to distinct eigenvalues are mutually orthogonal ($e_j \cdot e_k = 0$), guaranteeing zero covariance between different principal components.
- **Scree and variance criteria**: components are ranked in descending order of $\lambda_i$; the proportion of variance explained by component $i$ is $\lambda_i / \sum \lambda_j$. The analyst retains $p$ components whose cumulative variance exceeds a target threshold (such as 70% to 90%).
- **Data projection**: given projection matrix $F$ whose rows are the top $p$ normalised eigenvectors, new coordinates are obtained by multiplying mean-centred vectors: $X_{\text{new}} = F\,(X - \bar{X})$.

| Basis | Feature selection (e.g. Forward / Backward) | Feature extraction (PCA) |
|---|---|---|
| Output features | A subset of the original $n$ features | $p$ new composite linear combinations ($p \ll n$) |
| Interpretability | High; physical meaning of features is preserved | Low; principal axes mix multiple original inputs |
| Information retention | Discards omitted attributes entirely | Retains contributions from all features along top variance axes |
| Label dependency | Can be supervised (wrapper models) or filter-based | Strictly unsupervised; ignores class labels $y$ |
| Multicollinearity | Removes redundant attributes by selection | Completely eliminates correlation between retained components |

> **Worked numerical** · Reduce 2D data to 1D using PCA (values rounded to 4 decimals)

> Given 4 observations ($N = 4$): $X_1 = [4, 8, 13, 7]$, $X_2 = [11, 4, 5, 14]$.

> **Step 1 — Means:** $\bar{X}_1 = \frac{4+8+13+7}{4} = 8.0$, $\bar{X}_2 = \frac{11+4+5+14}{4} = 8.5$.

> **Step 2 — Mean-centred deviations:** $X_1 - \bar{X}_1 = [-4, 0, 5, -1]$ $X_2 - \bar{X}_2 = [2.5, -4.5, -3.5, 5.5]$

> **Step 3 — Sample covariance matrix ($N - 1 = 3$):** $\mathrm{Cov}(X_1, X_1) = \frac{(-4)^2 + 0^2 + 5^2 + (-1)^2}{3} = \frac{16 + 0 + 25 + 1}{3} = \frac{42}{3} = 14.0$ $\mathrm{Cov}(X_1, X_2) = \frac{(-4)(2.5) + (0)(-4.5) + (5)(-3.5) + (-1)(5.5)}{3} = \frac{-10 - 17.5 - 5.5}{3} = \frac{-33}{3} = -11.0$ $\mathrm{Cov}(X_2, X_2) = \frac{(2.5)^2 + (-4.5)^2 + (-3.5)^2 + (5.5)^2}{3} = \frac{6.25 + 20.25 + 12.25 + 30.25}{3} = \frac{69}{3} = 23.0$ $S = \begin{bmatrix} 14 & -11 \\ -11 & 23 \end{bmatrix}$

> **Step 4 — Eigenvalues:** solve $\det(S - \lambda I) = 0$: $(14 - \lambda)(23 - \lambda) - (-11)^2 = \lambda^2 - 37\lambda + 322 - 121 = \lambda^2 - 37\lambda + 201 = 0$ $\lambda = \frac{37 \pm \sqrt{37^2 - 4(1)(201)}}{2} = \frac{37 \pm \sqrt{1369 - 804}}{2} = \frac{37 \pm \sqrt{565}}{2} = \frac{37 \pm 23.7697}{2}$ $\lambda_1 = 30.3849, \qquad \lambda_2 = 6.6151$ Total variance $= 14 + 23 = 37.0 = 30.3849 + 6.6151$.

> **Step 5 — Eigenvector for $\lambda_1 = 30.3849$:** $(S - \lambda_1 I)u = 0 \implies (14 - 30.3849)u_1 - 11u_2 = 0 \implies -16.3849u_1 - 11u_2 = 0$ Choosing $u_1 = 11$, we get $u_2 = -16.3849$. Vector $u = [11, -16.3849]^T$. Norm $\lVert u \rVert = \sqrt{11^2 + (-16.3849)^2} = \sqrt{121 + 268.4650} = \sqrt{389.4650} = 19.7349$. Normalised unit eigenvector $e_1 = \left[\frac{11}{19.7349}, \frac{-16.3849}{19.7349}\right]^T = \begin{bmatrix} 0.5574 \\ -0.8303 \end{bmatrix}$.

> **Step 6 — Variance explained:** $\text{PC1 share} = \frac{30.3849}{37.0} = 82.12\%$; $\text{PC2 share} = \frac{6.6151}{37.0} = 17.88\%$. PC1 alone accounts for $82.12\%$ of total variance, which exceeds standard 70% threshold; hence keep $p = 1$ dimension.

> **Step 7 — 1D projection scores:** $y_i = e_1^T(x_i - \bar{x}) = 0.5574(X_{i1} - 8) - 0.8303(X_{i2} - 8.5)$ Example 1 $(4, 11)$: $0.5574(-4) - 0.8303(2.5) = -2.2296 - 2.0758 = -4.3054$ (unrounded $e_1$ yields $-4.3052$) Example 2 $(8, 4)$: $0.5574(0) - 0.8303(-4.5) = +3.7364$ (unrounded yields $+3.7361$) Example 3 $(13, 5)$: $0.5574(5) - 0.8303(-3.5) = 2.7870 + 2.9061 = +5.6931$ (unrounded yields $+5.6928$) Example 4 $(7, 14)$: $0.5574(-1) - 0.8303(5.5) = -0.5574 - 4.5667 = -5.1241$ (unrounded yields $-5.1238$)

> Reduced 1D coordinates: Ex 1 = -4.3052, Ex 2 = 3.7361, Ex 3 = 5.6928, Ex 4 = -5.1238. Total variance preserved = 82.12%.

> **Mnemonic S-C-E-S-P**: **S**tandardise, **C**ovariance matrix, **E**igenvalues & eigenvectors, **S**ort by variance share, **P**roject data.

> **If asked for fewer marks:** 8/7 marks = write definition, Fig 3.12, covariance and eigenvalue derivations, and 1D scores; 5 marks = write definition, Fig 3.11, curse of dimensionality explanation, and the SCESP mnemonic.

> **Quick recall** PCA rotates coordinate axes onto eigenvectors of the covariance matrix; eigenvalues equal variance explained along each axis; projecting mean-centred data onto the top eigenvector reduces 2D data to 1D while preserving 82.12% of variance.

### Q2. Support Vector Machines (SVM), Maximum-Margin Hyperplane & Soft Margin

Unit II · 15 marks · Very likely · In all 4 papers: soft margin for 10 marks (Dec 2025 BCA paper 311504 Q2(a)), SVM and the MMH formula for 15 (Dec 2025 B.Sc paper 326504 Q4), the soft-margin formulation for 15 (Dec 2024 B.Tech Q6), and support vectors in Part A (Dec 2021).

> **Definition:** A **Support Vector Machine (SVM)** is a supervised learning classifier that finds the optimal separating **hyperplane** $w^T x + b = 0$ between two linearly or non-linearly separable classes that maximizes the geometric distance (**margin**) to the closest training observations; these boundary-defining training instances are termed **support vectors**.

**Fig 2.19 · SVM: hyperplane (solid), margin boundaries w·x + b = ±1 (dashed), support vectors ringed**

Diagram labels: −1 | 0 | +1 | margin = 2/‖w‖ | class −1 | class +1 | line labels = value of w·x + b

Draw it: three parallel slanted lines (middle solid), hollow dots on one side, filled dots on the other, ring the dots touching the dashed lines, double arrow for margin.

**Fig 2.20 · SVM training and prediction flowchart**

Diagram labels: Start | Labelled data, yi in {−1, +1} | Choose kernel and C | Solve: maximise margin 2/‖w‖ | subject to yi(w·xi + b) >= 1 | Keep support vectors, get w, b | Predict sign(w·x + b) | Stop

Draw it: oval, parallelogram, 4 boxes, parallelogram, oval.

- **Decision boundary**: in an $n$ -dimensional space, the decision boundary is an $(n-1)$ -dimensional affine hyperplane defined by the equation $w^T x + b = 0$, where $w$ is the normal weight vector perpendicular to the plane and $b$ is the bias offset.
- **Canonical hyperplanes**: by scaling $w$ and $b$, the bounding margin planes passing through the closest data points of each class are defined as $w^T x + b = +1$ (for class $+1$) and $w^T x + b = -1$ (for class $-1$).
- **Margin definition**: the perpendicular geometric width separating the two bounding planes is given by $\frac{2}{\lVert w \rVert}$. Maximising this width produces the **maximum-margin hyperplane (MMH)**.
- **Support vectors**: the subset of training points satisfying $y_i(w^T x_i + b) = 1$. Only these points touch the margin and dictate the optimal position of the hyperplane; moving or removing any non-support vector leaves the boundary unchanged.
- **Convex quadratic optimisation**: maximising $\frac{2}{\lVert w \rVert}$ is mathematically equivalent to minimising the convex quadratic objective function $\frac{1}{2}\lVert w \rVert^2$ subject to the linear separation constraints $y_i(w^T x_i + b) \ge 1$ for all $i = 1, \dots, m$.
- **Hard margin limitations**: hard-margin SVM strictly prohibits any misclassifications or margin violations. It fails completely on non-linearly separable data and is vulnerable to severe distortion by even a single outlier.
- **Slack variables ($\xi_i$)**: to accommodate overlapping classes and noisy points, soft-margin SVM introduces non-negative slack variables $\xi_i \ge 0$, relaxing the constraint to $y_i(w^T x_i + b) \ge 1 - \xi_i$.

**Classification of slack points**:

  1. $\xi_i = 0$: point lies correctly on or outside the margin.
  2. $0 \lt \xi_i \le 1$: point lies inside the margin on the correct side of the hyperplane.
  3. $\xi_i \gt 1$: point lies on the wrong side of the decision boundary (misclassified).
- **Regularisation parameter $C$ **: the soft-margin objective function balances margin width against classification error: $\min_{w, b, \xi} \frac{1}{2}\lVert w \rVert^2 + C \sum_{i=1}^m \xi_i$.
- **Role of parameter $C$ **: a large $C$ heavily penalises slack, forcing a narrow margin with minimal training errors (risk of overfitting); a small $C$ tolerates greater slack, producing a wider margin that ignores isolated outliers and generalises better.
- **Inference / prediction**: an unseen query vector $x$ is classified via the simple signum function: $\hat{y} = \text{sign}(w^T x + b)$.

| Feature | Hard-margin SVM | Soft-margin SVM |
|---|---|---|
| Constraint | $y_i(w^T x_i + b) \ge 1$ (strict) | $y_i(w^T x_i + b) \ge 1 - \xi_i$ with $\xi_i \ge 0$ (relaxed) |
| Objective function | $\min \frac{1}{2}\lVert w \rVert^2$ | $\min \frac{1}{2}\lVert w \rVert^2 + C \sum \xi_i$ |
| Data separability | Requires strictly linearly separable data | Handles noisy, non-separable, and overlapping distributions |
| Outlier sensitivity | Extremely fragile; one outlier can collapse the margin | Robust; outliers contribute to slack sum governed by $C$ |
| Tuning parameters | None | Regularisation parameter $C$ |

> **Derivation** — Maximum-margin width $2/\lVert w \rVert$

> Let $x_+$ be a support vector on the positive boundary plane: $w^T x_+ + b = +1$.

> Let $x_-$ be a support vector on the negative boundary plane: $w^T x_- + b = -1$.

> The vector connecting these two boundary points is $(x_+ - x_-)$. The geometric margin $M$ is the orthogonal projection of this connecting vector onto the unit normal vector $\hat{w} = \frac{w}{\lVert w \rVert}$: $M = (x_+ - x_-) \cdot \frac{w}{\lVert w \rVert} = \frac{w^T x_+ - w^T x_-}{\lVert w \rVert}$

> Substitute the boundary equations $w^T x_+ = 1 - b$ and $w^T x_- = -1 - b$: $M = \frac{(1 - b) - (-1 - b)}{\lVert w \rVert} = \frac{1 - b + 1 + b}{\lVert w \rVert} = \frac{2}{\lVert w \rVert}$

> $\text{Geometric margin } M = \frac{2}{\lVert w \rVert}$

> **Worked numerical** · Boundary evaluation with $w = [3, 4]^T$ and $b = -5$

> **Norm:** $\lVert w \rVert = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5$.

> **Margin width:** $M = \frac{2}{\lVert w \rVert} = \frac{2}{5} = 0.4$ (half-margin to each boundary plane is $\frac{1}{5} = 0.2$).

> **Point $P_1(2, 0)$:** $w^T P_1 + b = 3(2) + 4(0) - 5 = 6 - 5 = +1 \implies$ lies exactly on positive margin boundary; support vector of class $+1$.

> **Point $P_2(0, 1)$:** $w^T P_2 + b = 3(0) + 4(1) - 5 = 4 - 5 = -1 \implies$ lies exactly on negative margin boundary; support vector of class $-1$.

> **Point $P_3(2, 1)$:** $w^T P_3 + b = 3(2) + 4(1) - 5 = 6 + 4 - 5 = +5 \implies$ correctly classified as class $+1$, located safely outside the margin.

> Margin width $= 0.4$; $P_1(2,0)$ and $P_2(0,1)$ are support vectors.

> **Mnemonic H-M-S**: **H**yperplane in the centre, **M**argin width $2/\lVert w \rVert$, **S**upport vectors on the bounding lines.

> **If asked for fewer marks:** 8/7 marks = write definition, Fig 2.19, margin derivation $2/\lVert w \rVert$, and soft-margin slack formulation; 5 marks = write definition, Fig 2.19, hard vs soft margin table, and HMS mnemonic.

> **Quick recall** SVM finds the hyperplane minimising $\frac{1}{2}\lVert w \rVert^2$ to maximise margin $2/\lVert w \rVert$; support vectors satisfy $y_i(w^Tx_i+b)=1$; soft margin adds slack variables $\xi_i$ penalised by $C$ to tolerate outliers.

### Q3. Non-Linearity, The Kernel Trick & Kernel K-Means

Unit II · 15 marks · Very likely · The kernel trick was 10 marks in Dec 2025 BCA paper 311504 (Q3(a)); kernel functions are part of Dec 2025 B.Sc paper 326504 Q4 and Dec 2024 B.Tech Q6; kernel K-means is Dec 2025 B.Sc paper 326504 Part A (f).

> **Definition:** The **kernel trick** is a mathematical technique that maps non-linearly separable input data from an input space $\mathbb{R}^d$ into a higher-dimensional feature space $\mathcal{H}$ via an implicit mapping function $\phi(x)$, such that non-linear patterns become linearly separable. A **kernel function** $K(x, z) = \phi(x) \cdot \phi(z)$ computes the inner product directly in feature space without ever explicitly evaluating or storing the coordinates of $\phi(x)$.

**Fig 2.21 · Mapping 1D data x → (x, x²): inseparable on a line, separable by the line x² = 2.5 in 2D**

Diagram labels: 1D: no single cut works | −3 | −2 | −1 | 0 | 1 | 2 | 3 | φ(x) = (x, x²) | 2D: a line separates | x² = 2.5 | filled: |x| ≥ 2 · hollow: |x| ≤ 1

Draw it: left, a number line with filled dots at both ends and hollow dots in the middle; arrow φ; right, a U-shaped set of dots with a horizontal dashed line between the groups.

**Fig 3.6 · Two concentric rings: a straight-line split (plain K-means) mixes them**

Diagram labels: inner ring (dots) and outer ring (squares)

Draw it: two concentric circles, 8 dots on the inner circle and 8 squares on the outer one; a straight line through the centre to show the wrong split.

- **Linear separability breakdown**: real-world data patterns (such as the XOR problem, concentric rings, or spirals) cannot be separated by any linear hyperplane in original input space $\mathbb{R}^d$.
- **Cover's theorem on separability**: mapping a complex non-linear pattern into a sufficiently high-dimensional space makes it linearly separable with high probability.
- **Computational curse of explicit mapping**: transforming inputs explicitly into high-dimensional space involves explosive memory and time complexity; for an RBF kernel, the corresponding feature space is infinite-dimensional.
- **The kernel trick insight**: algorithms formulated in dual representation (such as SVM, kernel PCA, kernel ridge regression) access data points exclusively through pairwise dot products $x_i \cdot x_j$. Replacing this dot product with a kernel function $K(x_i, x_j)$ evaluates inner products in feature space implicitly at original input cost.
- **Mercer's theorem**: any continuous, symmetric function $K(x, z)$ that satisfies Mercer's positive semi-definiteness condition ($\int \int K(x, z)g(x)g(z)\,dx\,dz \ge 0$) corresponds to a valid dot product in some reproducing kernel Hilbert space (RKHS).
- **Linear kernel**: $K(x, z) = x \cdot z$; equivalent to standard linear algorithm, optimal when features are already high-dimensional (e.g. text classification with TF-IDF).
- **Polynomial kernel**: $K(x, z) = (x \cdot z + c)^d$; models polynomial feature combinations and cross-product interactions up to degree $d$.
- **Radial Basis Function (RBF) / Gaussian kernel**: $K(x, z) = \exp(-\gamma \lVert x - z \rVert^2)$, where $\gamma = \frac{1}{2\sigma^2}$. Maps inputs into an infinite-dimensional space; acts as a powerful non-linear default. Tuning $\gamma$ controls smoothness: large $\gamma$ overfits (narrow bells around each point), small $\gamma$ underfits.
- **Sigmoid / Hyperbolic tangent kernel**: $K(x, z) = \tanh(\kappa\, x \cdot z + c)$; simulates the response of a two-layer multi-layer perceptron neural network.
- **Kernel K-Means**: conventional K-means computes linear Voronoi partitions in input space, which fails on concentric rings or curved clusters. Kernel K-means maps points into feature space $\phi(x)$, computing squared distances using kernel evaluations only: $\lVert \phi(x) - \mu_j^\phi \rVert^2 = K(x, x) - \frac{2}{|C_j|}\sum_{x_i \in C_j} K(x, x_i) + \frac{1}{|C_j|^2}\sum_{x_i \in C_j}\sum_{x_l \in C_j} K(x_i, x_l)$
- **Implicit centroids in Kernel K-Means**: the cluster centroid in feature space $\mu_j^\phi = \frac{1}{|C_j|}\sum_{x_i \in C_j}\phi(x_i)$ is never explicitly computed; cluster assignments rely entirely on the $N \times N$ kernel matrix.

| Kernel function | Mathematical formula | Key parameters | Primary application domain |
|---|---|---|---|
| Linear | $K(x, z) = x \cdot z$ | None | Linearly separable tasks, high-dimensional text data, genomics. |
| Polynomial | $K(x, z) = (x \cdot z + c)^d$ | Degree $d$, constant $c \ge 0$ | Image processing, digit recognition, feature cross-interactions. |
| Gaussian (RBF) | $K(x, z) = \exp(-\gamma \lVert x - z \rVert^2)$ | Spread $\gamma = 1/(2\sigma^2) \gt 0$ | Universal general-purpose non-linear classification and clustering. |
| Sigmoid | $K(x, z) = \tanh(\kappa\, x \cdot z + c)$ | Scaling $\kappa$, bias $c$ | Neural network emulation, neuromorphic and speech processing. |

> **Worked verification** — Polynomial kernel vs explicit feature map

> Let 2D input vectors be $x = (1, 2)$ and $z = (3, 4)$ with polynomial kernel $d = 2$, $c = 0$: $K(x, z) = (x \cdot z)^2$.

> **Method 1 — Kernel function:** $x \cdot z = (1)(3) + (2)(4) = 3 + 8 = 11$ $K(x, z) = 11^2 = 121$.

> **Method 2 — Explicit feature transformation $\phi(v) = (v_1^2, \sqrt{2}v_1 v_2, v_2^2)^T$:** $\phi(x) = (1^2, \sqrt{2}(1)(2), 2^2) = (1, 2\sqrt{2}, 4) \approx (1, 2.8284, 4)$ $\phi(z) = (3^2, \sqrt{2}(3)(4), 4^2) = (9, 12\sqrt{2}, 16) \approx (9, 16.9706, 16)$

> **Dot product in $\mathbb{R}^3$:** $\phi(x) \cdot \phi(z) = (1)(9) + (2\sqrt{2})(12\sqrt{2}) + (4)(16) = 9 + (24 \times 2) + 64 = 9 + 48 + 64 = 121$.

> $K(x, z) = \phi(x) \cdot \phi(z) = 121$

> **Mnemonic L-P-R-S**: **L**inear, **P**olynomial, **R**BF, **S**igmoid ("Learn Pattern Recognition Safely").

> **If asked for fewer marks:** 8/7 marks = write definition, Fig 2.21, standard kernels table, and the polynomial kernel verification; 5 marks = write definition, Fig 3.6, LPRS mnemonic, and the kernel K-means distance formula.

> **Quick recall** The kernel trick computes inner products in high-dimensional feature space as $K(x,z)=\phi(x)\cdot\phi(z)$ without explicit mapping; enables SVM and Kernel K-means to form non-linear boundaries.

### Q4. Decision Tree Induction (ID3), Entropy, Information Gain & Key Issues

Unit II · 15 marks · Very likely · In all 4 papers: entropy and information gain in Dec 2025 BCA paper 311504 Q3(b), the algorithm and its issues in Dec 2025 B.Sc paper 326504 Q5(b), with the GINI index in Dec 2024 B.Tech Q4(a), and Dec 2021 Q2(b).

> **Definition:** A **decision tree** is a hierarchical, non-parametric supervised model where each **internal node** represents a test on a feature attribute, each **branch** represents the outcome of that test, and each **leaf node** holds a class label (in classification) or numerical target (in regression). Unseen instances are classified by tracing a root-to-leaf decision path.

**Fig 2.5 · Decision tree built by ID3 from Table 2.3 (rectangles = attribute tests, rounded = leaves)**

Diagram labels: Outlook | Sunny | Rainy | Yes (Play) | Wind | Strong | Weak | No | leaf | (pure: 5 Yes) | root node

Draw it: root box "Outlook", two branches; Sunny → leaf Yes; Rainy → box "Wind" → Strong: No, Weak: Yes.

**Fig 2.6 · ID3 decision-tree construction flowchart (recursive)**

Diagram labels: Start | Training set S, attribute list | Compute entropy H(S) | Compute IG(S, A) for each attribute | Choose attribute with highest gain as node | Split S into subsets, one per value | Subset pure or no attribute left? | Yes: make leaf (majority class). No: repeat for subset | Stop

Draw it: oval, parallelogram, 4 boxes, diamond "pure?", box "leaf / repeat", oval.

- **Entropy ($H(S)$)**: measures statistical impurity and uncertainty of dataset $S$: $H(S) = -\sum_{i=1}^c p_i \log_2 p_i$ where $p_i$ is the probability/fraction of class $i$. $H(S) = 0$ for a perfectly pure set; $H(S) = 1$ for an evenly split two-class dataset.
- **Information Gain ($IG(S, A)$)**: the expected reduction in entropy achieved by partitioning dataset $S$ along attribute $A$: $IG(S, A) = H(S) - \sum_{v \in \text{Values}(A)} \frac{|S_v|}{|S|} H(S_v)$
- **ID3 algorithm loop**: calculates Information Gain for every unused attribute; selects the attribute with the maximum $IG$ as the decision split; partitions data recursively until stopping criteria are satisfied.
- **Gini impurity ($Gini(S)$)**: alternative splitting criterion utilized by the CART algorithm: $Gini(S) = 1 - \sum_{i=1}^c p_i^2$ Gini ranges from $0$ (pure) to $0.5$ (equal 50/50 binary split); CART picks the split with the lowest weighted Gini index.
- **Overfitting in decision trees**: fully expanded trees partition data until every leaf is pure, fitting sample noise and outliers. This leads to high variance and poor generalization on unseen test data.
- **Pre-pruning (early stopping)**: stops tree expansion before complete purity when a maximum depth limit, minimum sample threshold per leaf, or minimum information gain cutoff is reached.
- **Post-pruning**: grows the decision tree to full depth, then replaces subtrees with majority-class leaf nodes if pruning does not worsen validation set accuracy (e.g. reduced-error pruning, cost-complexity pruning).
- **Continuous attributes handling**: continuous attributes (e.g. temperature, age) cannot produce finite discrete branches directly. Algorithms (C4.5, CART) sort the unique numerical values, evaluate candidate midpoint thresholds $t = (v_i + v_{i+1})/2$, and select the threshold $t^*$ that maximizes information gain into binary splits ($x \le t^*$ vs $x \gt t^*$).
- **Missing attribute values**: when training instances lack values for attribute $A$, algorithms either impute the most frequent value of $A$ in dataset $S$ (or within that instance's class), or distribute the instance across branches with fractional probability weights.
- **Multi-valued attribute bias & Gain Ratio**: raw Information Gain is heavily biased toward attributes with many distinct values (such as unique transaction IDs). C4.5 remedies this by normalizing gain using Split Information: $\text{GainRatio}(S, A) = \frac{IG(S, A)}{\text{SplitInfo}(S, A)}, \qquad \text{SplitInfo}(S, A) = -\sum_{v} \frac{|S_v|}{|S|} \log_2 \frac{|S_v|}{|S|}$

| Characteristic | ID3 (Quinlan) | C4.5 (Quinlan) | CART (Breiman) |
|---|---|---|---|
| Splitting metric | Information Gain (Entropy) | Gain Ratio (Normalised IG) | Gini Impurity Index |
| Tree structure | Multi-way branching per attribute value | Multi-way for discrete; binary for continuous | Strictly binary trees |
| Feature types | Categorical attributes only | Categorical and continuous numericals | Categorical and continuous numericals |
| Pruning method | No built-in pruning (overfits easily) | Post-pruning (pessimistic pruning) | Cost-complexity pruning |
| Task applicability | Classification only | Classification only | Classification and Regression |

> **Worked numerical** — ID3 induction on Play Cricket dataset (10 examples)

> Dataset: 10 days. 6 Yes, 4 No. Attributes: Outlook (Rainy: 5, Sunny: 5), Wind (Strong: 6, Weak: 4), Humidity (High: 4, Normal: 6).

> **Step 1 — Parent Entropy $H(S)$:** $P(\text{Yes}) = 6/10 = 0.6, \quad P(\text{No}) = 4/10 = 0.4$ $H(S) = -0.6 \log_2(0.6) - 0.4 \log_2(0.4) = -0.6(-0.7370) - 0.4(-1.3219) = 0.4422 + 0.5288 = 0.9710$

> **Step 2 — Attribute Outlook:** Sunny (5 days: 5 Yes, 0 No) → pure: $H(S_{\text{Sunny}}) = 0.0$ Rainy (5 days: 1 Yes, 4 No): $H(S_{\text{Rainy}}) = -\frac{1}{5}\log_2(0.2) - \frac{4}{5}\log_2(0.8) = -0.2(-2.3219) - 0.8(-0.3219) = 0.4644 + 0.2575 = 0.7219$ Weighted Entropy $= \frac{5}{10}(0.0) + \frac{5}{10}(0.7219) = 0.3610$ $IG(S, \text{Outlook}) = 0.9710 - 0.3610 = 0.6100$

> **Step 3 — Attribute Wind:** Strong (6 days: 2 Yes, 4 No): $H(S_{\text{Strong}}) = -\frac{2}{6}\log_2(1/3) - \frac{4}{6}\log_2(2/3) = 0.9183$ Weak (4 days: 4 Yes, 0 No): $H(S_{\text{Weak}}) = 0.0$ Weighted Entropy $= \frac{6}{10}(0.9183) + \frac{4}{10}(0.0) = 0.5510$ $IG(S, \text{Wind}) = 0.9710 - 0.5510 = 0.4200$

> **Step 4 — Attribute Humidity:** High (4 days: 3 Yes, 1 No): $H(S_{\text{High}}) = -\frac{3}{4}\log_2(0.75) - \frac{1}{4}\log_2(0.25) = 0.8113$ Normal (6 days: 3 Yes, 3 No): $H(S_{\text{Normal}}) = 1.0000$ Weighted Entropy $= \frac{4}{10}(0.8113) + \frac{6}{10}(1.0000) = 0.3245 + 0.6000 = 0.9245$ $IG(S, \text{Humidity}) = 0.9710 - 0.9245 = 0.0465$

> **Step 5 — Root decision:** Highest Information Gain is Outlook ($0.6100$). Hence **Outlook** is selected as the Root node. The Sunny branch is completely pure ($5$ Yes, $0$ No) → leaf node **Yes**. The Rainy branch ($1$ Yes, $4$ No, $H = 0.7219$) is tested on remaining attributes: $IG(\text{Wind}) = 0.7219$, $IG(\text{Humidity}) = 0.3219$ → split on **Wind**. Wind = Strong yields 4 No (pure leaf **No**); Wind = Weak yields 1 Yes (pure leaf **Yes**).

> Resulting tree: Root = Outlook. If Sunny → Play = Yes. If Rainy → check Wind: Strong → No, Weak → Yes. All leaves pure.

> **Mnemonic E-G-S-R**: **E**ntropy computation, **G**ain evaluation, **S**plit on maximum gain, **R**ecurse until leaf nodes pure.

> **If asked for fewer marks:** 8/7 marks = write definition, Fig 2.5, ID3 algorithm steps, and the Play Cricket numerical; 5 marks = write definition, Fig 2.6, issues summary (overfitting, continuous features), and ID3 vs CART table.

> **Quick recall** ID3 recursively splits attributes maximizing Information Gain $IG(S,A)=H(S)-\sum\frac{|S_v|}{|S|}H(S_v)$; Gini impurity $1-\sum p_i^2$ is used by CART; continuous features are thresholded; pruning cures overfitting.

### Q5. Bayes' Theorem, Naive Bayes Classification & Email Spam Numerical

Unit II · 15 marks · Very likely · This spam numerical is Dec 2025 B.Sc paper 326504 Q5(a), and naive Bayes is a short note in Q7(c) of the same paper. Also Dec 2025 BCA paper 311504 Q5(b), Dec 2021 Q2(a) (a naive Bayes numerical) and Dec 2024 Part A (b). 4 of 4 papers.

> **Definition:** The **Naive Bayes classifier** is a supervised probabilistic classification algorithm grounded in **Bayes' theorem** that operates under the fundamental assumption of **class-conditional independence**, meaning that the presence or value of any given feature attribute is completely independent of all other attributes given the target class label.

**Fig 2.9 · Bayes' theorem as a pipeline: prior × likelihood, normalised by evidence**

Diagram labels: Prior | P(C) | × | Likelihood | P(X | C) | ÷ P(X) | Posterior | P(C | X)

Draw it: three boxes, arrows labelled "×" and "÷ P(X)".

**Fig 2.10 · Naive Bayes classification flowchart**

Diagram labels: Start | Training table + new sample X | Prior P(C) = class count / total | Likelihood P(xi | C) for each feature | Score = P(C) × Π P(xi | C) | Pick class with the largest score | Stop

Draw it: oval, parallelogram, 3 process boxes, highlighted box, oval.

- **Bayes' theorem formulation**: provides the mathematical foundation for updating belief based on observed evidence: $P(C \mid X) = \frac{P(X \mid C)\,P(C)}{P(X)}$
- **Prior probability ($P(C)$)**: baseline marginal probability of class $C$ observed in historical training data before inspecting sample features.
- **Likelihood ($P(X \mid C)$)**: the conditional probability of observing feature vector $X = (x_1, \dots, x_n)$ given that the true class is $C$.
- **Evidence ($P(X)$)**: total marginal probability of the feature vector across all classes: $P(X) = \sum_k P(X \mid C_k)P(C_k)$, serving as a normalising constant.
- **Posterior probability ($P(C \mid X)$)**: the updated conditional probability that the instance belongs to class $C$ after observing feature evidence $X$.
- **Conditional independence assumption**: assumes that conditioned on class $C$, attributes are statistically independent: $P(x_1, x_2, \dots, x_n \mid C) = \prod_{i=1}^n P(x_i \mid C)$ Although rarely strictly true in practice, this assumption drastically reduces parameter estimation from exponential $O(2^n)$ to linear $O(n)$ parameters.
- **Classification decision rule (MAP rule)**: because the evidence denominator $P(X)$ is identical for all candidate classes, classification selects the class maximising the numerator product: $\hat{C} = \arg\max_{C \in \mathcal{C}} P(C) \prod_{i=1}^n P(x_i \mid C)$
- **Log-space probability calculation**: multiplying numerous small probabilities ($p \ll 1$) triggers numerical underflow on digital computers. Implementations sum logarithms of probabilities: $\log P(C \mid X) \propto \log P(C) + \sum_{i=1}^n \log P(x_i \mid C)$
- **Zero-frequency problem**: if an attribute value $x_i$ never appears alongside class $C$ in the training set, sample frequency $P(x_i \mid C) = 0$. This single zero annihilates the entire multiplicative product, making it impossible for class $C$ to be predicted regardless of all other evidence.
- **Laplace (Add-1) smoothing**: resolves the zero-frequency problem by adding a pseudo-count of $1$ to every numerator and the number of attribute categories $k$ to the denominator: $P(x_i \mid C) = \frac{\text{count}(x_i, C) + 1}{\text{count}(C) + k}$

**Types of Naive Bayes models**:

  1. **Gaussian Naive Bayes**: continuous features assumed to follow a normal distribution $P(x \mid C) = \frac{1}{\sqrt{2\pi\sigma_C^2}}\exp\left(-\frac{(x-\mu_C)^2}{2\sigma_C^2}\right)$.
  2. **Multinomial Naive Bayes**: discrete integer count data, standard for text classification and document word counts.
  3. **Bernoulli Naive Bayes**: binary indicator features (word presence/absence: $0$ or $1$).

| Dimension | Naive Bayes | K-Nearest Neighbours (KNN) |
|---|---|---|
| Paradigm | Probabilistic generative learner | Instance-based, lazy distance learner |
| Training phase | Extremely fast; single-pass parameter counting | No training; stores all training observations |
| Testing / Inference | $O(n)$ score evaluation per test query | $O(N \cdot d)$ distance calculations to every sample |
| Feature scaling | Not required; features modeled independently | Crucial; unscaled features dominate Euclidean distance |
| Data volume suitability | Scales efficiently to millions of training rows | Degrades severely on large datasets and high dimensions |

> **Fully solved numerical** — Email spam classification using Bayes' theorem

> **Problem statement:** in an email dataset, 60% of emails are spam. The word "offer" appears in 80% of spam emails and in 10% of non-spam emails. A new email arrives containing the word "offer". Compute $P(\text{spam} \mid \text{offer})$ and classify the email.

> **Identified probabilities:** Prior probability of spam: $P(\text{spam}) = 0.60$ Prior probability of non-spam: $P(\text{not spam}) = 1 - 0.60 = 0.40$ Likelihood of "offer" given spam: $P(\text{offer} \mid \text{spam}) = 0.80$ Likelihood of "offer" given non-spam: $P(\text{offer} \mid \text{not spam}) = 0.10$

> **Joint probabilities (numerator products):** $P(\text{spam} \cap \text{offer}) = P(\text{offer} \mid \text{spam}) \times P(\text{spam}) = 0.80 \times 0.60 = 0.48$ $P(\text{not spam} \cap \text{offer}) = P(\text{offer} \mid \text{not spam}) \times P(\text{not spam}) = 0.10 \times 0.40 = 0.04$

> **Total marginal evidence $P(\text{offer})$ (law of total probability):** $P(\text{offer}) = P(\text{spam} \cap \text{offer}) + P(\text{not spam} \cap \text{offer}) = 0.48 + 0.04 = 0.52$

> **Posterior probability $P(\text{spam} \mid \text{offer})$ via Bayes' theorem:** $P(\text{spam} \mid \text{offer}) = \frac{P(\text{offer} \mid \text{spam}) \cdot P(\text{spam})}{P(\text{offer})} = \frac{0.48}{0.52} = \frac{12}{13} \approx 0.9231 \quad (92.31\%)$

> **Posterior probability $P(\text{not spam} \mid \text{offer})$:** $P(\text{not spam} \mid \text{offer}) = \frac{P(\text{offer} \mid \text{not spam}) \cdot P(\text{not spam})}{P(\text{offer})} = \frac{0.04}{0.52} = \frac{1}{13} \approx 0.0769 \quad (7.69\%)$

> P(spam | offer) = 0.48 / 0.52 ≈ 0.9231 (92.31%), so the email is classified as spam.

> **Mnemonic P-L-P**: **P**rior $\times$ **L**ikelihood $\to$ **P**osterior ("Past Learning Predicts").

> **If asked for fewer marks:** 8/7 marks = write definition, Fig 2.9, Bayes theorem formula, fully solved spam numerical, and Laplace smoothing; 5 marks = write definition, Fig 2.10, email spam numerical, and the PLP mnemonic.

> **Quick recall** Bayes' theorem updates priors with feature likelihoods; Naive Bayes assumes class-conditional independence: $\hat{C}=\arg\max P(C)\prod P(x_i|C)$; email with word "offer" yields $0.48/0.52\approx 92.31\%$ spam posterior.

### Q6. Bayesian Learning, Inference, MAP/ML Hypotheses & Belief Networks

Unit IV · 15 marks · Very likely · In 3 of 4 papers, both gold papers among them: Dec 2025 BCA paper 311504 Q6(b), Dec 2025 B.Sc paper 326504 Q6(b), Dec 2021 Q6(b). Unit IV has only three syllabus topics, so each is likely.

> **Definition: Bayesian learning** is a rigorous statistical machine learning framework that calculates explicit conditional probabilities for candidate hypotheses given prior beliefs and observed empirical training data. **Bayesian inference** utilizes Bayes' theorem to systematically deduce posterior distributions, update beliefs in the presence of uncertainty, and make optimal expected-loss decisions.

**Fig 4.15 · Brute-force MAP learning: score every hypothesis, output the best**

Diagram labels: Start | Hypothesis space H and training data D | For each h in H: compute P(D | h) × P(h) | Divide every score by P(D) (or simply compare them) | Output the h with the largest value: h_MAP | Stop

Draw it: oval, parallelogram, three process boxes, highlighted output box, oval.

**Fig 4.19 · Bayesian network (Mitchell's storm example): Campfire's parents are Storm and BusTourGroup**

Diagram labels: Storm | BusTourGroup | Lightning | Campfire | Thunder | ForestFire

Draw it: six ovals (two on top, two in the middle, two at the bottom), arrows from parents to children.

- **Probabilistic inference role**: provides calibrated confidence intervals rather than rigid heuristic thresholds, allowing principled reasoning in robotics, medical diagnosis, and risk evaluation.
- **Seamless prior incorporation**: allows domain expertise and historical frequencies to be embedded naturally via prior distribution $P(h)$, which prevents extreme overfitting on sparse training sets.
- **Maximum A Posteriori (MAP) hypothesis**: searches the hypothesis space $H$ to locate the specific hypothesis $h_{MAP}$ that maximizes the posterior probability given training data $D$: $h_{MAP} = \arg\max_{h \in H} P(h \mid D) = \arg\max_{h \in H} \frac{P(D \mid h)\,P(h)}{P(D)} = \arg\max_{h \in H} P(D \mid h)\,P(h)$
- **Maximum Likelihood (ML) hypothesis**: assumes that all hypotheses in $H$ are equally likely a priori (uniform prior $P(h_i) = P(h_j)$). Under this assumption, $P(h)$ acts as an irrelevant constant: $h_{ML} = \arg\max_{h \in H} P(D \mid h)$
- **Equivalence condition**: $h_{MAP} \equiv h_{ML}$ if and only if the prior distribution over hypotheses is completely uniform ($P(h) = \text{constant}$). When strong informative priors exist (e.g. rare medical disease), MAP and ML can select opposite hypotheses.
- **Bayes Optimal Classifier**: instead of choosing the single most likely hypothesis $h_{MAP}$ to generate predictions, the Bayes Optimal Classifier takes a weighted ensemble vote across all hypotheses in $H$, weighted strictly by their posterior probabilities: $v_{BO} = \arg\max_{v_j \in V} \sum_{h_i \in H} P(v_j \mid h_i)\,P(h_i \mid D)$ No other classification method using the same hypothesis space and prior knowledge can outperform the Bayes Optimal Classifier on average.
- **Gibbs algorithm**: evaluating every hypothesis in $H$ for the Bayes Optimal Classifier is computationally intractable for continuous or large hypothesis spaces. The Gibbs algorithm provides an efficient approximation: it randomly samples a single hypothesis $h$ according to its posterior distribution $P(h \mid D)$ and predicts using $h$. Its expected error is bounded at less than twice that of the Bayes Optimal Classifier.
- **Bayesian Belief Networks (BBN)**: a directed acyclic graph (DAG) representation of joint probability distributions over a set of random variables. Nodes represent random variables, while directed arcs represent direct causal or probabilistic dependencies.
- **Conditional independence semantics**: in a BBN, each variable $X$ is conditionally independent of its non-descendants given its immediate parent nodes: $P(X \mid \text{NonDescendants}(X), \text{Parents}(X)) = P(X \mid \text{Parents}(X))$
- **Chain rule factorisation for BBN**: the complete joint probability distribution over all $n$ network variables factorises cleanly into the product of local conditional probabilities: $P(y_1, y_2, \dots, y_n) = \prod_{i=1}^n P(y_i \mid \text{Parents}(Y_i))$ This sparse factorisation shrinks parameter requirements from exponential ($2^n$) to small local tables.
- **Conditional Probability Tables (CPT)**: each node maintains a local table specifying the conditional distribution of that node given every possible assignment of its parents.
- **Inference in BBN**: computing exact query posteriors $P(Y \mid E)$ by summing over hidden unobserved variables is NP-hard for arbitrary topologies. Practical large networks rely on approximate inference algorithms (such as Markov Chain Monte Carlo, Gibbs sampling, and belief propagation).

| Method | Prior utilization | Prediction output mechanism | Computational complexity |
|---|---|---|---|
| Maximum Likelihood (ML) | Ignored (assumes uniform prior) | Single winning hypothesis maximising $P(D \mid h)$ | Moderate; evaluates likelihood $P(D \mid h)$ |
| Maximum A Posteriori (MAP) | Explicitly incorporated ($P(h)$) | Single winning hypothesis maximising $P(D \mid h)P(h)$ | Moderate; scores hypotheses with prior weighting |
| Bayes Optimal Classifier | Explicitly incorporated ($P(h)$) | Posterior-weighted vote over all $h \in H$ | Very high; requires summing over entire hypothesis space |
| Gibbs Algorithm | Explicitly incorporated ($P(h)$) | Randomly samples one hypothesis proportional to posterior | Low; linear sampling approximation |

| Storm (S) | BusTourGroup (B) | $P(\text{Campfire} = \text{True} \mid S, B)$ | $P(\text{Campfire} = \text{False} \mid S, B)$ |
|---|---|---|---|
| True | True | 0.40 | 0.60 |
| True | False | 0.10 | 0.90 |
| False | True | 0.80 | 0.20 |
| False | False | 0.20 | 0.80 |

> **Worked verification** — Bayes Optimal Classifier vs MAP hypothesis

> Let hypothesis space contain 3 hypotheses with posteriors: $P(h_1 \mid D) = 0.40$, $P(h_2 \mid D) = 0.30$, $P(h_3 \mid D) = 0.30$.

> For a query instance $x$, hypothesis predictions are: $h_1(x) = +$, $h_2(x) = -$, $h_3(x) = -$.

> **MAP decision:** $h_{MAP} = \arg\max P(h_i \mid D) = h_1$ (since $0.40 \gt 0.30$). Thus MAP predicts ** $+$ **.

> **Bayes Optimal decision:** calculate posterior-weighted ensemble sums: $\text{Vote}(+) = P(h_1 \mid D) = 0.40$ $\text{Vote}(-) = P(h_2 \mid D) + P(h_3 \mid D) = 0.30 + 0.30 = 0.60$

> Comparison: $\text{Vote}(-) = 0.60 \gt \text{Vote}(+) = 0.40$.

> Bayes Optimal prediction = **−** (60% confidence), directly contradicting the single MAP winner $h_1$ (+).

> **Mnemonic M-A-P vs M-L**: **MAP** = **M**aximum **A P**osteriori (incorporates Prior); **ML** = **M**aximum **L**ikelihood (Lacks prior).

> **If asked for fewer marks:** 8/7 marks = write definition, MAP vs ML derivation and comparison table, Fig 4.15, and BBN definition with joint probability product; 5 marks = write definition, MAP vs ML contrast, Fig 4.19 (BBN DAG), and the Campfire CPT table.

> **Quick recall** $h_{MAP}=\arg\max P(D|h)P(h)$ includes priors while $h_{ML}$ ignores them; Bayes optimal votes across all hypotheses; BBN factorises joint probability as $\prod P(X_i|\text{Parents}(X_i))$ using DAG conditional independencies.

### Q7. Scalable Machine Learning: Challenges, SGD & Distributed Systems

Unit IV · 15 marks · Likely · 10 marks in Dec 2025 BCA paper 311504 (Q5(a)); batch vs stochastic gradient descent in Dec 2024 Part A (j). One of only three Unit IV topics.

> **Definition: Scalable machine learning** encompasses the mathematical algorithms and distributed systems architectures that allow machine learning workflows to maintain acceptable training latency, numerical stability, and memory utilisation as dataset size grows by orders of magnitude across sample volume ($N$), feature dimensionality ($D$), and class label cardinality ($K$).

**Fig 4.1 · The challenges listed on the class slides, grouped by size and by number of labels**

Diagram labels: Scalability challenges | Big data | (size) | Many samples | Many features | Does not fit in memory | Many labels | (categories) | Images: over 10,000 labels | Article tags: millions

Draw it: root box, two children (Big data, Many labels), three leaves under Big data and two under Many labels.

**Fig 4.7 · Data parallelism (top) and model parallelism (bottom); A and B are two machines**

Diagram labels: Data parallelism: split the rows | Shard 1 | Shard 2 | Shard 3 | Worker 1 | Worker 2 | Worker 3 | Sum gradients, update | each worker holds a full copy of the model | Model parallelism: split the model | Data batch | Layers 1-2 (A) | Layers 3-4 (B)

Draw it: top block: three shards, three workers, one sum box; bottom block: data box, then two model parts side by side.

- **Sample volume explosion ($N$ in millions)**: traditional batch algorithms require full passes over data to compute a single parameter update. When $N$ reaches millions, a single epoch becomes bottlenecked by disk I/O and processor latency.
- **Massive feature dimensionality ($D$ in millions)**: computing and storing covariance matrices ($D \times D$) or distance/kernel matrices ($N \times N$) causes out-of-memory crashes ($O(D^2)$ or $O(N^2)$ space complexity).
- **RAM capacity saturation**: large datasets cannot fit into single-node main memory (out-of-core barrier), forcing slow virtual memory disk swapping.
- **Cardinality of label space ($K$ in millions)**: multi-class tasks with extreme label counts (e.g. recommending article tags across $10^6$ categories) collapse one-vs-rest binary ensembles ($10^6$ binary models $\times$ 1 MB $= 1$ TB model size, requiring hundreds of training days).
- **Batch Gradient Descent (BGD)**: computes the exact gradient over all $m$ training samples before executing one parameter update: $\beta:= \beta - \alpha \frac{1}{m}\sum_{i=1}^m \nabla J_i$ Stable and exact convergence, but unacceptably slow per step on large datasets.
- **Stochastic Gradient Descent (SGD)**: computes gradient and updates parameters immediately using a single sample: $\beta:= \beta - \alpha \nabla J_i$ Extremely fast, memory efficient, and well-suited to online streaming data; individual gradient steps are noisy but unbiased in expectation.
- **Mini-batch Gradient Descent**: updates parameters across a small subset (mini-batch) of $b$ samples ($b \in [32, 512]$): $\beta:= \beta - \alpha \frac{1}{b}\sum_{i \in B} \nabla J_i$ Combines the gradient stability of batch methods with the matrix vectorisation efficiency of modern GPUs and TPUs.
- **Data parallelism**: partitions the dataset rows (shards) across multiple worker nodes. Each worker node maintains an identical copy of the full model, evaluates local gradients on its partition, and communicates gradient updates to synchronise weights.
- **Model parallelism**: splits the layers or parameter matrices of an excessively large model across distinct physical machines (e.g. layers 1–4 on Machine A, layers 5–8 on Machine B) when the model architecture itself exceeds the memory capacity of a single GPU.
- **Parameter Server architecture**: dedicated server nodes store global model weights; distributed worker machines pull latest parameters, compute gradients on local data shards, and push gradient updates back to the servers.
- **Synchronous vs Asynchronous distributed updates**: synchronous systems wait for all worker machines to finish gradients before updating (robust but limited by slowest straggler node); asynchronous systems update parameters immediately upon receiving any worker gradient (no waiting, but susceptible to stale gradient updates).
- **MapReduce and Spark for ML**: batch gradient computation decomposes naturally into MapReduce: the **Map** phase computes partial gradient sums on local shards; the **Reduce** phase aggregates partial sums to compute global gradient updates. Apache Spark improves on Hadoop by retaining intermediate datasets in-memory (RDDs), eliminating costly disk writes across iterative optimization loops.

| Dimension | Batch Gradient Descent | Stochastic Gradient Descent (SGD) | Mini-batch Gradient Descent |
|---|---|---|---|
| Samples per update | All $m$ samples in dataset | $1$ single sample | $b$ samples (e.g. $32$ to $512$) |
| Update frequency | $1$ update per epoch | $m$ updates per epoch | $m/b$ updates per epoch |
| Gradient path | Smooth, monotonic decrease in cost | Noisy, oscillatory trajectory | Relatively smooth with mild noise |
| Memory requirement | High; processes full dataset matrix | Minimal; loads one instance at a time | Moderate; optimized for GPU RAM capacity |
| Computational efficiency | Poor for large $N$ (redundant passes) | Fast initial progress; avoids local minima | Highest hardware throughput via vectorisation |

> **Worked numerical** — Batch GD vs SGD vs MapReduce on 3 data points

> Data points: $(1, 2), (2, 3), (3, 5)$. Initial parameters: $\beta_0 = 0, \beta_1 = 0$, learning rate $\alpha = 0.1$. Model hypothesis: $\hat{y} = \beta_0 + \beta_1 x$. Per-sample gradient: $\nabla J_i = (\hat{y}_i - y_i)[1, x_i]^T$.

> **Scenario 1 — Two SGD updates (online one-by-one):** *Update 1 on sample $(1, 2)$:* $\hat{y}_1 = 0 + 0(1) = 0 \implies \text{error} = 0 - 2 = -2$ $\nabla J_1 = (-2)[1, 1] = [-2, -2]$ $\beta_0 = 0 - 0.1(-2) = 0.20, \quad \beta_1 = 0 - 0.1(-2) = 0.20$ *Update 2 on sample $(2, 3)$ with updated parameters $(0.20, 0.20)$:* $\hat{y}_2 = 0.20 + 0.20(2) = 0.60 \implies \text{error} = 0.60 - 3 = -2.40$ $\nabla J_2 = (-2.40)[1, 2] = [-2.40, -4.80]$ $\beta_0 = 0.20 - 0.1(-2.40) = 0.20 + 0.24 = 0.44$ $\beta_1 = 0.20 - 0.1(-4.80) = 0.20 + 0.48 = 0.68$ **Result after 2 SGD steps:** $\beta_0 = 0.44, \beta_1 = 0.68$.

> **Scenario 2 — Single Batch update using all 3 points from $(0, 0)$:** Errors at $(0, 0)$: $e_1 = -2, e_2 = -3, e_3 = -5 \implies \sum e_i = -10$ Errors $\times x_i$: $(-2)(1) + (-3)(2) + (-5)(3) = -2 - 6 - 15 = -23$ Mean gradient $= \frac{1}{3}[-10, -23] = [-3.3333, -7.6667]$ $\beta_0 = 0 - 0.1(-3.3333) = 0.3333, \quad \beta_1 = 0 - 0.1(-7.6667) = 0.7667$ **Result after 1 Batch step:** $\beta_0 = 0.3333, \beta_1 = 0.7667$.

> **Scenario 3 — MapReduce distributed execution (2 Mappers, 1 Reducer):** Mapper 1 processes samples $(1, 2)$ and $(2, 3)$: partial sums $\sum e_i = -5, \sum e_i x_i = -8$ Mapper 2 processes sample $(3, 5)$: partial sums $\sum e_i = -5, \sum e_i x_i = -15$ Reducer aggregates partial sums: $\sum e_i = -5 + (-5) = -10$; $\sum e_i x_i = -8 + (-15) = -23$ Mean gradient divided by $m = 3$: $[-3.3333, -7.6667] \implies$ produces identical parameters $(0.3333, 0.7667)$.

> MapReduce parallelization achieves identical parameter convergence to batch gradient descent while distributing data partitions across independent nodes.

> **Mnemonic S-F-M-L** for challenges: **S**amples, **F**eatures, **M**emory exhaustion, **L**abel spaces. **F-A-P** for scaling: **F**aster algorithms, **A**pproximations, **P**arallel distributed systems.

> **If asked for fewer marks:** 8/7 marks = write definition, Fig 4.7, Batch vs SGD vs Mini-batch table, and Data vs Model parallelism; 5 marks = write definition, Fig 4.1, SFML mnemonic, and the 3-point MapReduce gradient step summary.

> **Quick recall** Scalable ML addresses big $N, D, K$ using mini-batch/SGD for efficient gradient steps, data parallelism (splitting rows), model parallelism (splitting layers), and parameter servers or MapReduce for distributed aggregation.

### Q8. Recent Trends in Machine Learning & AI vs ML vs Deep Learning

Unit IV · 15 marks · Very likely · In all 4 papers: 10 marks in Dec 2025 BCA paper 311504 (Q6(a)) plus federated learning in Q7(b); AI vs ML vs deep learning and reinforcement learning in Dec 2025 B.Sc paper 326504 Part A (g, i); neural networks and backpropagation in Dec 2024 Q5(b); CNN and LSTM in Dec 2021 Q5.

> **Definition: Recent trends in machine learning** encompass modern structural paradigms that expand learning capability beyond isolated tabular classification: deep multi-layered representation learning, cross-domain knowledge reuse (transfer learning), autonomous sequential reward optimization (reinforcement learning), and privacy-preserving edge collaboration (federated learning).

**Fig 1.2 · DL is a subset of ML, and ML is a subset of AI**

Diagram labels: Artificial Intelligence | machines acting smart | Machine Learning | learns from data | Deep Learning | many-layer neural nets

Draw it: three nested ovals, outer AI, middle ML, inner DL, one label each.

**Fig 4.10 · Transfer learning and fine-tuning as a pipeline**

Diagram labels: Pre-trained model | trained on large data | keep early layers | Retrain last layers | fine-tuning | small data | New task | your own classes

Draw it: three boxes left to right, labelled arrows "keep early layers" and "small data"; shade the last box.

- **Artificial Intelligence (AI)**: the broadest discipline in computer science aimed at developing hardware and software systems capable of simulating human cognitive functions, reasoning, problem solving, and autonomous decision making (encompassing symbolic reasoning, expert systems, and heuristics).
- **Machine Learning (ML)**: a distinct subfield of AI focused on constructing statistical algorithms that automatically learn latent patterns, decision boundaries, and rules directly from empirical data without being explicitly programmed.
- **Deep Learning (DL)**: a specialised branch of ML based on multi-layered artificial neural network architectures that automatically extract hierarchical representations directly from raw inputs (such as pixels, audio waveforms, or text characters).
- **Hierarchical feature representation**: traditional ML depends on manual feature engineering; Deep Learning models learn successive levels of abstraction automatically (e.g. in image processing: edges in layer 1, textures in layer 2, object parts in layer 3, full objects in output layers).
- **Convolutional Neural Networks (CNN)**: designed for grid-structured perceptual data (images, video). Features local receptive fields, shared convolutional weights, and spatial pooling, enabling translation-invariant feature extraction.
- **Recurrent Neural Networks (RNN & LSTM)**: designed for sequential and temporal data (speech, time-series, text). LSTMs introduce input, forget, and output gating mechanisms that preserve gradient flow across long temporal dependencies.
- **Transformers & Self-Attention**: replaces recurrence with multi-head self-attention mechanisms, allowing models to calculate contextual dependencies across all positions in a sequence in parallel. Forms the architectural foundation for modern large language models (BERT, GPT).
- **Transfer Learning & Fine-tuning**: reuses knowledge gained from training a large base model on a massive generic dataset (e.g. ImageNet with $1.2 \times 10^6$ images). The early feature-extraction layers are frozen, while the terminal classification layers are fine-tuned on a small target dataset, drastically cutting labeled data and compute requirements.
- **Reinforcement Learning (RL)**: an autonomous computational agent interacts dynamically with an environment modeled as a Markov Decision Process (MDP). The agent observes state $s$, executes action $a$, receives scalar reward $r$, and updates its decision policy $\pi(a \mid s)$ through trial-and-error to maximize cumulative discounted return $\sum \gamma^t r_t$.
- **Federated Learning (FL)**: a decentralized, privacy-preserving machine learning paradigm introduced by Google (McMahan et al., 2017). Local edge devices (such as smartphones, hospital databases, or IoT sensors) train models locally on private data. Raw user data never leaves the device; only local parameter weight updates or gradients are encrypted and transmitted to a central server for global aggregation (e.g. via Federated Averaging, FedAvg).
- **Self-Supervised Learning**: eliminates the dependency on manual human annotations by autonomously formulating supervisory labels from the raw input data itself (e.g. predicting masked words in text, predicting future frames in video).
- **Explainable AI (XAI)**: provides transparent interpretability for high-capacity black-box deep models in sensitive domains (finance, healthcare). Prominent frameworks include **LIME** (local linear approximations around individual predictions) and **SHAP** (Shapley value allocations from cooperative game theory).

| Dimension | Artificial Intelligence (AI) | Machine Learning (ML) | Deep Learning (DL) |
|---|---|---|---|
| Definition | Broad field of building machines that simulate human intelligence | Algorithms that learn patterns and rules directly from empirical data | Subfield of ML utilizing artificial neural networks with multiple layers |
| Scope & Hierarchy | Superset encompassing ML, DL, and symbolic expert systems | Subset of AI; superset of Deep Learning | Specialised subset of Machine Learning ($\text{AI} \supset \text{ML} \supset \text{DL}$) |
| Feature engineering | Manual logic, knowledge bases, or engineered heuristics | Manual human feature extraction (domain expert dependent) | Automatic hierarchical end-to-end feature learning from raw data |
| Data & Hardware needs | Varies; rule-based systems run on standard hardware | Operates effectively on small-to-medium datasets on CPUs | Requires massive labeled datasets and parallel GPU/TPU acceleration |
| Representational form | If-then rules, logic trees, search graphs | Linear hyperplanes, decision trees, support vectors | Deep neural networks with millions/billions of weighted connections |
| Example applications | Deep Blue chess engine, expert medical diagnosis systems | Spam filtering, house price prediction, customer churn | Face recognition, autonomous driving, real-time speech translation |

| Modern trend | Fundamental principle | Primary technical benefit | Real-world application |
|---|---|---|---|
| Deep Learning | Multi-layered neural representation learning | Eliminates manual feature engineering; models complex non-linear patterns | Computer vision, autonomous navigation, NLP. |
| Transfer Learning | Reuses pre-trained models on downstream target tasks | Requires orders of magnitude less labeled data and training compute | Medical imaging diagnosis with few available scans. |
| Reinforcement Learning | Policy optimization via environmental rewards and trial-and-error | Solves complex sequential decision tasks without human demonstrations | Game playing (AlphaGo), robotics arm manipulation, traffic control. |
| Federated Learning | Decentralized edge training with central parameter aggregation | Guarantees user data privacy, confidentiality, and bandwidth reduction | Next-word prediction on mobile keyboards (Google Gboard). |

> **Concrete case studies** — Real-world implementations of modern ML paradigms

> **Case 1 — Transfer Learning in Medical Diagnostics:** A hospital has only 500 labeled chest X-ray scans for a rare pulmonary condition. Training a 50-layer deep convolutional network from scratch causes severe overfitting. *Solution:* The hospital takes a ResNet-50 network pre-trained on ImageNet ($1.2 \times 10^6$ general images), freezes the first 48 convolutional layers that extract general edges and textures, and replaces the final 1000-class output layer with a 2-class softmax head. Training only the head on the 500 scans achieves over 94% diagnostic accuracy with minimal compute.

> **Case 2 — Federated Learning on Mobile Devices (Google Gboard):** Millions of users type sensitive personal messages daily on smartphone keyboards. Centralising raw keystrokes violates privacy regulations (GDPR). *Solution:* The mobile phone downloads the global next-word language model. As the user types, the model trains locally on the phone's private text cache while plugged in and connected to Wi-Fi. Only encrypted weight updates (deltas) are uploaded to the central server, where FedAvg averages updates from thousands of phones to update the global model. Raw private text never leaves the user's device.

> Modern trends combine deep representation learning with transferability and privacy-preserving distributed aggregation.

> **Mnemonic D-T-R-F**: **D**eep learning, **T**ransfer learning, **R**einforcement learning, **F**ederated learning ("Data Transforms Real Futures").

> **If asked for fewer marks:** 8/7 marks = write definition, Fig 1.2, AI vs ML vs DL comparison table, and explain Transfer Learning and Federated Learning; 5 marks = write definition, Fig 1.2, AI vs ML vs DL table, and DTRF mnemonic.

> **Quick recall** $\text{AI} \supset \text{ML} \supset \text{DL}$; deep learning learns hierarchical representations from raw data; transfer learning fine-tunes pre-trained models; reinforcement learning optimizes policies via rewards; federated learning aggregates edge updates privately.

### Q9. Derive the expression for minimizing the cost function in linear regression using ordinary least squares and gradient descent. Differentiate linear and logistic regression, and explain the role of regularization.

Unit II · 15 marks · Likely · Asked for 7.5 marks in Dec 2025 B.Sc paper 326504 (Q2(a)) and, word for word, in Dec 2024 B.Tech (Q2(b)). Linear vs logistic regression is Part A in Dec 2025 BCA paper 311504 (b) and Dec 2021 (b).

> **Definition:** In linear regression, the **hypothesis function** $h(x) = \beta_0 + \beta_1 x$ models a continuous output, and the **cost function** $J(\beta_0, \beta_1) = \frac{1}{2m}\sum_{i=1}^{m} (h(x_i) - y_i)^2$ measures the mean squared error across $m$ training samples. Learning consists of finding parameter values $\beta_0, \beta_1$ that minimize $J(\beta_0, \beta_1)$ either analytically via ordinary least squares (normal equations) or iteratively via gradient descent.

**Fig 2.23 · How hypothesis, cost function and gradient descent fit together**

Diagram labels: Training data (x, y) | Hypothesis h(x) = β₀ + β₁x | Cost J(β₀, β₁) = (1/2m) Σ (h(x) − y)² | Gradient: ∂J/∂β₀, ∂J/∂β₁ | Update β:= β − α · gradient | J stops decreasing? | Final β₀, β₁ = trained model

Draw it: 7 boxes top to bottom; oval, 4 rectangles, a diamond "converged?", oval. Write the J formula inside the highlighted box.

**Fig 2.24 · J(β₁) is a bowl; gradient descent walks downhill to the minimum (β₀ fixed at 2.2, data of the worked example)**

Diagram labels: β₁ | J(β₁) | start: J = 3.76 | minimum β₁ = 0.6, J = 0.24 | each dashed arrow = one gradient-descent step

Draw it: axes, a U-shaped curve, 3-4 dots sliding down one side to the bottom, label the bottom "minimum".

- **Hypothesis representation**: linear regression models the dependent variable as $h(x) = \beta_0 + \beta_1 x$, where $\beta_0$ is the intercept and $\beta_1$ is the slope.
- **Mean squared error cost**: squaring each residual $(h(x_i) - y_i)$ prevents positive and negative errors from canceling and penalizes large deviations heavily. The factor $\frac{1}{2m}$ simplifies derivatives because the exponent 2 cancels with $\frac{1}{2}$.
- **Convexity of cost**: $J(\beta_0, \beta_1)$ forms a strictly convex quadratic parabolic bowl with a single unique global minimum, ensuring optimization algorithms cannot get trapped in local suboptimal minima.
- **Analytical least squares (OLS)**: setting partial derivatives $\frac{\partial J}{\partial \beta_0} = 0$ and $\frac{\partial J}{\partial \beta_1} = 0$ yields closed-form formulas: $\beta_1 = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}$ and $\beta_0 = \bar{y} - \beta_1 \bar{x}$.
- **Normal equation**: for multiple regression with $n$ features, vector parameters $\beta = (X^T X)^{-1} X^T Y$ compute the exact solution in a single algebraic operation without iterations or tuning a learning rate.
- **Computational cost of normal equation**: inverting the $d \times d$ matrix $X^T X$ requires $O(d^3)$ operations, making it prohibitively slow when the number of features $d \gt 10^4$.
- **Gradient descent optimization**: iteratively updates parameters opposite to the gradient vector: $\beta_j:= \beta_j - \alpha \frac{\partial J}{\partial \beta_j}$, scaling step size by the learning rate $\alpha$.
- **Learning rate selection**: an excessively small learning rate $\alpha$ causes slow convergence; an excessively large $\alpha$ overshoots the minimum and diverges.
- **Logistic regression classification**: maps linear scores through the non-linear sigmoid activation function $p = \sigma(z) = \frac{1}{1 + e^{-z}}$, producing calibrated probabilities in the range $[0, 1]$.
- **Log-loss (cross-entropy)**: squaring sigmoid errors produces a non-convex surface with local minima; logistic regression instead minimizes log-loss $J(\beta) = -\frac{1}{m}\sum [y_i \ln h(x_i) + (1 - y_i) \ln(1 - h(x_i))]$, which is convex and matches maximum likelihood estimation.
- **Role of regularization**: complex models with large parameter weights overfit training noise; regularization adds a penalty term on weight magnitude to the loss objective: $J_{reg}(\beta) = J(\beta) + \lambda \cdot \Omega(\beta)$.
- **Ridge regression (L2 regularization)**: adds penalty $\Omega(\beta) = \sum_{j=1}^{d} \beta_j^2$; shrinks weights continuously toward zero, mitigates multicollinearity, but retains all features.
- **Lasso regression (L1 regularization)**: adds penalty $\Omega(\beta) = \sum_{j=1}^{d} |\beta_j|$; drives uninformative feature coefficients exactly to zero at sharp coordinate axes, performing automatic feature selection.

| Dimension | Linear regression | Logistic regression |
|---|---|---|
| Primary task | Regression (continuous numeric estimation) | Classification (categorical class prediction) |
| Hypothesis function | $\hat{y} = \beta_0 + \beta_1 x$ | $p = \sigma(\beta_0 + \beta_1 x) = \frac{1}{1 + e^{-(\beta_0 + \beta_1 x)}}$ |
| Output range | $(-\infty, +\infty)$ (any real number) | $[0, 1]$ (valid probability), thresholded at $0.5$ |
| Geometric curve | Straight line (2D) or flat hyperplane (nD) | S-shaped logistic sigmoid curve |
| Cost function | Mean squared error (MSE): $\frac{1}{2m}\sum (h - y)^2$ | Log-loss (cross-entropy): $-\frac{1}{m}\sum [y\ln h + (1-y)\ln(1-h)]$ |
| Optimization method | Closed-form OLS normal equation or gradient descent | Iterative gradient descent (no closed-form solution) |
| Decision boundary | Continuous prediction line | Linear hyperplane where $z = \beta^T x = 0$ ($p = 0.5$) |

| Regularization type | Penalty term $\Omega(\beta)$ | Geometric contour | Effect on coefficients | Primary practical use |
|---|---|---|---|---|
| L2 Regularization (Ridge) | $\lambda \sum_{j=1}^{d} \beta_j^2$ | Circular / spherical ($L_2$ ball) | Shrinks coefficients smoothly toward zero; none reach zero | Combats high multicollinearity and prevents weight explosion |
| L1 Regularization (Lasso) | $\lambda \sum_{j=1}^{d} \|\beta_j\|$ | Diamond / rhomboid ($L_1$ ball) | Forces redundant coefficients to become exactly zero | Sparse models and automatic feature selection |

> **Mathematical derivation and worked gradient descent step**

> **Step 1 — Formulate the cost objective:** For $m$ training samples $(x_1, y_1), \dots, (x_m, y_m)$ and hypothesis $h(x) = \beta_0 + \beta_1 x$: $J(\beta_0, \beta_1) = \frac{1}{2m} \sum_{i=1}^{m} (\beta_0 + \beta_1 x_i - y_i)^2$

> **Step 2 — Compute partial derivative w.r.t. intercept $\beta_0$:** Applying the chain rule (the outer power derivative $2$ cancels the factor $\frac{1}{2}$): $\frac{\partial J}{\partial \beta_0} = \frac{1}{m} \sum_{i=1}^{m} (\beta_0 + \beta_1 x_i - y_i) \cdot \frac{\partial}{\partial \beta_0}(\beta_0 + \beta_1 x_i - y_i) = \frac{1}{m} \sum_{i=1}^{m} (\beta_0 + \beta_1 x_i - y_i)$

> **Step 3 — Compute partial derivative w.r.t. slope $\beta_1$:** Applying the chain rule (inner derivative w.r.t. $\beta_1$ is $x_i$): $\frac{\partial J}{\partial \beta_1} = \frac{1}{m} \sum_{i=1}^{m} (\beta_0 + \beta_1 x_i - y_i) \cdot \frac{\partial}{\partial \beta_1}(\beta_0 + \beta_1 x_i - y_i) = \frac{1}{m} \sum_{i=1}^{m} (\beta_0 + \beta_1 x_i - y_i)\, x_i$

> **Step 4 — Analytical solution via stationary conditions ($\frac{\partial J}{\partial \beta_0} = 0$):** $\sum_{i=1}^{m} (\beta_0 + \beta_1 x_i - y_i) = 0 \implies m \beta_0 + \beta_1 \sum_{i=1}^{m} x_i = \sum_{i=1}^{m} y_i$ Dividing through by sample size $m$: $\beta_0 + \beta_1 \bar{x} = \bar{y} \implies \beta_0 = \bar{y} - \beta_1 \bar{x}$

> **Step 5 — Analytical solution via stationary conditions ($\frac{\partial J}{\partial \beta_1} = 0$):** $\sum_{i=1}^{m} (\beta_0 + \beta_1 x_i - y_i) x_i = 0 \implies \beta_0 \sum_{i=1}^{m} x_i + \beta_1 \sum_{i=1}^{m} x_i^2 = \sum_{i=1}^{m} x_i y_i$ Substituting $\beta_0 = \bar{y} - \beta_1 \bar{x}$ into this equation: $(\bar{y} - \beta_1 \bar{x}) \sum_{i=1}^{m} x_i + \beta_1 \sum_{i=1}^{m} x_i^2 = \sum_{i=1}^{m} x_i y_i \implies \beta_1 \left[\sum x_i^2 - \bar{x}\sum x_i\right] = \sum x_i y_i - \bar{y}\sum x_i$ Recognising $\sum x_i = m\bar{x}$ and $\sum y_i = m\bar{y}$: $\beta_1 = \frac{\sum_{i=1}^{m} (x_i - \bar{x})(y_i - \bar{y})}{\sum_{i=1}^{m} (x_i - \bar{x})^2}$

> **Step 6 — Gradient descent update rules:** Iteratively update parameters simultaneously until convergence: $\beta_0:= \beta_0 - \alpha \cdot \frac{1}{m}\sum_{i=1}^{m} (h(x_i) - y_i)$ $\beta_1:= \beta_1 - \alpha \cdot \frac{1}{m}\sum_{i=1}^{m} (h(x_i) - y_i)\, x_i$

> **Step 7 — Numerical verification:** Given 5 points: $x = [1, 2, 3, 4, 5]$ and $y = [2, 4, 5, 4, 5]$ with $m = 5$. At initial parameters $\beta_0 = 0, \beta_1 = 0$: predictions are all $0$. Squared errors: $2^2 + 4^2 + 5^2 + 4^2 + 5^2 = 4 + 16 + 25 + 16 + 25 = 86 \implies J(0, 0) = \frac{86}{2 \times 5} = 8.60$. Residual errors $(h - y) = [-2, -4, -5, -4, -5]$; sum of errors $= -20 \implies \frac{\partial J}{\partial \beta_0} = \frac{-20}{5} = -4.0$. Sum of $(h - y) \cdot x = -2(1) - 4(2) - 5(3) - 4(4) - 5(5) = -2 - 8 - 15 - 16 - 25 = -66 \implies \frac{\partial J}{\partial \beta_1} = \frac{-66}{5} = -13.2$. Execute one gradient descent step with learning rate $\alpha = 0.05$: $\beta_0:= 0 - 0.05 \times (-4.0) = 0.20$ $\beta_1:= 0 - 0.05 \times (-13.2) = 0.66$ Recalculating cost at $(0.20, 0.66)$ yields $J(0.20, 0.66) = 1.90$ (reduced from $8.60$). Continued iteration converges to the global least-squares minimum $J = 0.24$ at $\beta_0 = 2.20, \beta_1 = 0.60$.

> Minimizing $J$ produces optimal parameters $\beta_1 = \frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sum (x_i-\bar{x})^2}$ and $\beta_0 = \bar{y} - \beta_1 \bar{x}$; gradient descent steps steadily down the convex error bowl.

> **Mnemonic H-C-G**: **H**ypothesis predicts, **C**ost scores error, **G**radient descends toward minimum ("Honest Computation Guides").

> **If asked for fewer marks:** 8/7 marks = write definition, Fig 2.23, complete algebraic derivation of $\beta_0$ and $\beta_1$, and gradient descent update rules; 5 marks = write definition, normal equation formula $\beta = (X^TX)^{-1}X^TY$, Fig 2.24, and the linear vs logistic regression comparison table.

> **Quick recall** Least squares minimizes $J = \frac{1}{2m}\sum (h - y)^2$; partial derivatives give closed-form $\beta_1 = S_{xy}/S_{xx}$ and $\beta_0 = \bar{y} - \beta_1\bar{x}$; logistic regression uses log-loss to maintain convexity; L1 induces sparsity, L2 shrinks weights.

### Q10. Explain the K-Nearest Neighbours (KNN) algorithm. Classify a query point with a worked numerical, and discuss the choice of k, the necessity of feature scaling, and tie-breaking strategies.

Unit II · 15 marks · Likely · A KNN numerical for 7.5 marks in Dec 2025 B.Sc paper 326504 (Q2(b)); the KNN algorithm and two KNN fill-in or true-false parts in Dec 2025 BCA paper 311504 Part A (e, g, h).

> **Definition: K-Nearest Neighbours (KNN)** is a non-parametric, instance-based supervised learning algorithm that performs classification or regression by locating the $k$ training points geometrically closest to a given query point $Q$, assigning the query point to the majority class among those $k$ neighbours (or their average value in regression).

**Fig 2.3 · KNN: query Q and the circle holding its 3 nearest neighbours (D, B, C)**

Diagram labels: x | y | A | B | C | D | E | F | Q (3,3) | Red | Blue | Query | dashed circle holds the k = 3 nearest

Draw it: x-y axes, filled dots (Red), hollow dots (Blue), a square for Q, dashed circle around Q through the 3rd nearest point.

**Fig 2.4 · KNN algorithm flowchart**

Diagram labels: Start | Training data + query point + k | Compute distance to every training point | Sort distances in ascending order | Take the k nearest points | Majority vote of their classes | Output predicted class | Stop

Draw it: oval, parallelogram, 4 process boxes top to bottom, parallelogram, oval.

- **Instance-based lazy learning**: KNN requires no explicit model training phase; training instances are stored directly in memory, deferring all computational effort to prediction time.
- **Euclidean distance**: the standard geometric metric in $\mathbb{R}^d$: $d(p, q) = \sqrt{\sum_{i=1}^{d} (p_i - q_i)^2}$, measuring straight-line separation.
- **Manhattan distance**: grid-based city-block separation: $d(p, q) = \sum_{i=1}^{d} |p_i - q_i|$, suited for high-dimensional or discrete attributes.
- **Minkowski distance metric**: generalized distance metric $d(p, q) = \left(\sum |p_i - q_i|^p\right)^{1/p}$; setting $p = 1$ yields Manhattan, while $p = 2$ yields Euclidean distance.
- **Impact of small k (k = 1)**: produces highly intricate, irregular decision boundaries; captures local data noise and isolated outlier points, leading to high variance and severe overfitting.
- **Impact of large k**: encompasses points from opposing classes across broad regions; overly smooths boundaries, obscuring subtle class distinctions and leading to high bias and underfitting.
- **Preference for odd k**: in binary classification tasks, selecting an odd value ($k = 3, 5, 7$) guarantees a definitive majority vote and prevents fifty-fifty voting deadlocks.
- **Selection of optimal k**: evaluated empirically across validation folds; a common practical heuristic initializes search near $k \approx \sqrt{n}$, tuning for peak classification accuracy.
- **Compulsory feature scaling**: distance calculations are isotropic; attributes with broad numeric ranges (e.g. annual salary in thousands) completely swamp small-scale attributes (e.g. age in years). Min-max normalization $x' = \frac{x - x_{min}}{x_{max} - x_{min}}$ or standardization $z = \frac{x - \mu}{\sigma}$ is essential.
- **Tie-breaking strategies**: when candidate classes receive identical vote counts, ties are resolved by: (1) reducing $k$ by 1, (2) weighting votes inversely by distance ($w_i = 1/d_i$), (3) defaulting to the single closest 1-NN neighbour, or (4) assigning the global prior majority class.
- **Weighted KNN**: weights each neighbour's vote by $w_i = \frac{1}{d_i^2}$ or $w_i = \frac{1}{d_i}$; gives nearby neighbours greater influence than distant neighbours.
- **Curse of dimensionality**: as feature dimensionality $d$ expands, volume grows exponentially, data points become uniformly equidistant, and Euclidean distance loses discriminative power.

| Feature dimension | Advantages of KNN | Disadvantages of KNN |
|---|---|---|
| Model training | Zero training time ($O(1)$ complexity); merely memorizes dataset | Slow inference: requires computing distances to all $n$ points ($O(n \cdot d)$) |
| Decision boundaries | Naturally forms highly flexible, complex non-linear boundaries | High memory footprint: must store entire dataset in RAM |
| Multi-class handling | Handles multi-class targets directly without one-vs-rest wrappers | Extremely sensitive to irrelevant features and unscaled magnitudes |
| Adaptability | Seamlessly absorbs new streaming data without retraining | Degrades severely in high-dimensional spaces (curse of dimensionality) |

> **Worked classification numerical and feature scaling demonstration**

> **Problem 1 — Classify Query Point $Q(3, 3)$ with $k = 3$:** Training points with known labels: $A(0, 3)$ [Red], $B(2, 2)$ [Red], $C(3, 1)$ [Red], $D(4, 3)$ [Blue], $E(5, 5)$ [Blue], $F(4, 6)$ [Blue]. Compute Euclidean distances $d = \sqrt{(x - 3)^2 + (y - 3)^2}$ from query point $Q(3, 3)$:

- $d(Q, D) = \sqrt{(4 - 3)^2 + (3 - 3)^2} = \sqrt{1 + 0} = \mathbf{1.000}$ [Class: Blue] — Rank 1
- $d(Q, B) = \sqrt{(2 - 3)^2 + (2 - 3)^2} = \sqrt{1 + 1} = \sqrt{2} \approx \mathbf{1.414}$ [Class: Red] — Rank 2
- $d(Q, C) = \sqrt{(3 - 3)^2 + (1 - 3)^2} = \sqrt{0 + 4} = \sqrt{4} = \mathbf{2.000}$ [Class: Red] — Rank 3
- $d(Q, E) = \sqrt{(5 - 3)^2 + (5 - 3)^2} = \sqrt{4 + 4} = \sqrt{8} \approx \mathbf{2.828}$ [Class: Blue] — Rank 4
- $d(Q, A) = \sqrt{(0 - 3)^2 + (3 - 3)^2} = \sqrt{9 + 0} = \sqrt{9} = \mathbf{3.000}$ [Class: Red] — Rank 5
- $d(Q, F) = \sqrt{(4 - 3)^2 + (6 - 3)^2} = \sqrt{1 + 9} = \sqrt{10} \approx \mathbf{3.162}$ [Class: Blue] — Rank 6

> **Voting evaluation:** For $k = 1$: closest neighbour is $D(4, 3)$ $\implies$ Prediction = **Blue**. For $k = 3$: three closest neighbours are $D$ (Blue), $B$ (Red), and $C$ (Red). Majority vote count: $\text{Votes}(\text{Red}) = 2$, $\text{Votes}(\text{Blue}) = 1$. Therefore, for $k = 3$, $Q(3, 3)$ is classified as **Red**.

> **Problem 2 — Crucial impact of Min-Max Feature Scaling:** Customer dataset with features $\text{Age} \in [20, 35]$ and $\text{Salary} \in [30000, 60000]$: $A(20, 30000)$ [No], $B(25, 40000)$ [No], $C(30, 50000)$ [Yes], $D(35, 60000)$ [Yes]; Query $Q(28, 45000)$. Normalizing to range $[0, 1]$ via $x' = \frac{x - x_{min}}{x_{max} - x_{min}}$: $Q'_{age} = \frac{28 - 20}{35 - 20} = \frac{8}{15} \approx 0.533$; $Q'_{sal} = \frac{45000 - 30000}{60000 - 30000} = \frac{15000}{30000} = 0.500$. Scaled coordinates: $A(0, 0), B(0.333, 0.333), C(0.667, 0.667), D(1, 1)$. Distances from scaled query $Q'(0.533, 0.500)$: $d(Q', A) = 0.7311$, $d(Q', B) = 0.2603$, $d(Q', C) = \mathbf{0.2134}$, $d(Q', D) = 0.6839$. Nearest neighbour is $C$ $\implies$ Prediction = **Yes**. (Without scaling, unscaled salary differences in thousands would have completely masked age differences).

> KNN assigns $Q(3, 3)$ to class Red under $k = 3$; min-max scaling ensures balanced Euclidean geometric distances.

> **Mnemonic D-S-K-V**: **D**istances computed, **S**ort ascending, select **K** neighbours, **V**ote majority ("Data Scientists Know Values").

> **If asked for fewer marks:** 8/7 marks = write definition, Fig 2.4, worked numerical on $Q(3,3)$ with $k=3$, and choice of k; 5 marks = write definition, distance metric formulas, Fig 2.3, and tie-breaking strategies.

> **Quick recall** KNN stores training instances; finds $k$ nearest by Euclidean metric; small $k$ overfits, large $k$ underfits; odd $k$ avoids ties; feature scaling is compulsory.

### Q11. Explain how data is represented in machine learning systems, covering numerical, categorical, and graph-based representations. Describe data preprocessing and feature engineering techniques.

Unit I · 15 marks · Likely · 5 marks in Dec 2025 BCA paper 311504 (Q2(b): numerical, categorical and graph-based representations), with preprocessing and feature engineering in its Part A (d, i); numerical vs graph-based data in Dec 2025 B.Sc paper 326504 Part A (a).

> **Definition:** In machine learning systems, **data representation** encodes real-world entities into structured mathematical objects: each instance is mapped to a numeric **feature vector** $x \in \mathbb{R}^d$ forming an $n \times d$ **feature matrix** $X$, or to a topological **graph** $G = (V, E)$ capturing relational dependencies. **Data preprocessing** and **feature engineering** clean, normalize, and transform raw inputs into informative representations that maximize learner generalization.

**Fig 1.16 · From a raw object to a numeric feature vector**

Diagram labels: Raw object | house, email, image | Extract features | Encode + scale | Feature vector x | ML model

Draw it: five boxes in a row joined by arrows.

**Fig 1.18 · Undirected weighted graph with edges A-B (4), A-C (2), B-C (5), C-D (3)**

Diagram labels: A | B | C | D | 4 | 2 | 5 | 3

Draw it: four circles A, B top and C, D bottom; four lines with weights written on them.

- **Unit of observation**: the fundamental entity whose characteristics are measured (such as an individual patient, a bank transaction, an automobile, or an email).
- **Feature vector**: a 1D mathematical array $x = (x_1, x_2, \dots, x_d)^T \in \mathbb{R}^d$ holding $d$ numeric attribute measurements describing a single instance.
- **Feature matrix**: a 2D structured table $X \in \mathbb{R}^{n \times d}$ where rows represent independent samples ($n$) and columns represent features ($d$).
- **Perceptual data representation**: 2D grayscale images are stored as $H \times W$ intensity matrices in range $[0, 255]$ and flattened row-wise into a $1 \times (HW)$ vector; color images use 3 channels $(H \times W \times 3)$; text documents are mapped into term-frequency count vectors via Bag-of-Words or TF-IDF.
- **Categorical (nominal) attributes**: qualitative labels with no intrinsic natural order (such as city name, product brand, or car color).
- **Ordinal attributes**: categorical variables with an unambiguous rank ordering (such as education level: High School $\lt$ Bachelor's $\lt$ Master's $\lt$ Ph.D., or customer rating).
- **Label encoding**: assigns a distinct integer ($0, 1, 2, \dots$) to each category; ideal for ordinal data, but introduces false spurious distance metrics when applied to unordered nominal data.
- **One-hot encoding**: creates $k$ binary columns ($0$ or $1$) for $k$ categories where exactly one column is active ($1$); prevents false ranking but expands dimensionality for high-cardinality attributes.
- **Graph-based representation**: formalizes relational systems as $G = (V, E)$, where vertices $V$ represent autonomous entities and edges $E$ denote relationships (directed/undirected, weighted/unweighted).
- **Graph storage structures**: an **adjacency matrix** ($V \times V$ matrix, $O(V^2)$ memory, $O(1)$ edge query, symmetric for undirected graphs) suits dense networks; an **adjacency list** ($O(V + E)$ memory) suits sparse networks like social graphs.
- **Data preprocessing pipeline**: cleans raw dirty data through missing value imputation (mean, median, mode, or KNN imputation), outlier removal via IQR fences, deduplication, and noise filtering.
- **Feature scaling techniques**: **Min-max normalization** rescales features into $[0, 1]$ via $x' = \frac{x - x_{min}}{x_{max} - x_{min}}$; **Z-score standardization** transforms values to zero mean and unit variance via $z = \frac{x - \mu}{\sigma}$.
- **Feature engineering**: the craft of deriving novel informative variables (e.g. ratios, interaction terms, polynomial terms, date-time extractions) to expose linear relationships to simpler models.

| Dimension | Numerical representation | Graph representation |
|---|---|---|
| Primitive unit | Isolated feature vector per observation | Nodes (entities) and interconnected edges (relations) |
| Relational capture | Treats samples as independent and identically distributed (i.i.d.) | Explicitly encodes structural, relational, and topological dependencies |
| Matrix structure | $n \times d$ feature matrix (tabular format) | $V \times V$ adjacency matrix or adjacency list |
| Typical domains | Tabular customer records, sensor logs, housing data | Social networks, molecular chemistry, knowledge bases, citation graphs |

| Encoding scheme | Transformation mechanism | Suitable data type | Primary advantage | Primary drawback |
|---|---|---|---|---|
| Label Encoding | Maps $k$ categories to integers $0, 1, \dots, k-1$ | Ordinal features (e.g. Low=0, Med=1, High=2) | Zero dimensional expansion; preserves ranking | Imposes artificial linear ordering on nominal categories |
| One-Hot Encoding | Converts category into $k$ binary columns (vector of 0s and single 1) | Nominal features (e.g. Colors: Red, Green, Blue) | Prevents false mathematical ranking between classes | Suffers from curse of dimensionality if cardinality is high |

> **Concrete data transformation and graph encoding examples**

> **1. Categorical Encoding:** Given colors: $[\text{Red}, \text{Green}, \text{Blue}, \text{Green}]$. Alphabetically sorted categories: $\text{Blue} = 0, \text{Green} = 1, \text{Red} = 2$. Label encoded vector: $[2, 1, 0, 1]$. One-hot encoded representation (columns: Blue, Green, Red): $\text{Red} = [0, 0, 1]$; $\text{Green} = [0, 1, 0]$; $\text{Blue} = [1, 0, 0]$; $\text{Green} = [0, 1, 0]$.

> **2. Feature Scaling on Exam Marks $[40, 55, 70, 85, 100]$:** Min-Max Normalization: $x_{min} = 40, x_{max} = 100$, range $= 60$. $40 \to \frac{40-40}{60} = \mathbf{0.00}$; $55 \to \frac{15}{60} = \mathbf{0.25}$; $70 \to \frac{30}{60} = \mathbf{0.50}$; $85 \to \frac{45}{60} = \mathbf{0.75}$; $100 \to \frac{60}{60} = \mathbf{1.00}$. Z-score Standardization: mean $\mu = \frac{350}{5} = 70$; variance $\sigma^2 = \frac{900+225+0+225+900}{5} = \frac{2250}{5} = 450 \implies \sigma \approx 21.21$. $z(40) = \frac{40-70}{21.21} = \mathbf{-1.41}$; $z(55) = \frac{-15}{21.21} = \mathbf{-0.71}$; $z(70) = \mathbf{0.00}$; $z(85) = \mathbf{+0.71}$; $z(100) = \mathbf{+1.41}$.

> **3. Graph Adjacency Matrix Representation (Fig 1.18):** Weighted undirected graph with nodes $A, B, C, D$ and weights $A\text{-}B=4, A\text{-}C=2, B\text{-}C=5, C\text{-}D=3$: $A = \begin{bmatrix} 0 & 4 & 2 & 0 \\ 4 & 0 & 5 & 0 \\ 2 & 5 & 0 & 3 \\ 0 & 0 & 3 & 0 \end{bmatrix}$ Matrix is symmetric because edges are bidirectional. Degrees (sum of non-zero entries): $\text{deg}(A)=2, \text{deg}(B)=2, \text{deg}(C)=3, \text{deg}(D)=1$.

> Feature matrices represent independent rows; adjacency representations capture relational graphs.

> **Mnemonic N-C-O**: **N**umeric, **C**ategorical, **O**rdinal data; **D-U-W**: **D**irected, **U**ndirected, **W**eighted graphs.

> **If asked for fewer marks:** 8/7 marks = write definition, Fig 1.16, one-hot vs label encoding table, and graph adjacency matrix vs list; 5 marks = write definition, Fig 1.18, min-max vs z-score scaling formulas, and numerical vs graph comparison table.

> **Quick recall** Feature vectors organize tabular data in $\mathbb{R}^d$; one-hot encoding prevents false ranking; graphs store relational links via adjacency matrices $O(V^2)$ or lists $O(V+E)$; feature scaling balances distance calculations.

### Q12. Explain model evaluation metrics for classification and regression. Differentiate training vs testing data, training vs generalization error, and explain the bias-variance trade-off with overfitting.

Unit I / II · 15 marks · Likely · In all 4 papers, mostly in Part A: error metrics for 5 marks in Dec 2025 BCA paper 311504 (Q7(a)) plus bias-variance and overfitting in its Part A; training vs testing data and error, and the confusion matrix, in Dec 2025 B.Sc paper 326504 Part A (b, c, d); model evaluation for 7.5 marks in Dec 2024 B.Tech (Q5(a)).

> **Definition: Model evaluation** assesses an algorithm's predictive performance and generalization capability on unseen data using rigorous mathematical metrics derived from a **confusion matrix** for classification (accuracy, precision, recall, F1-score) or residual errors for regression (MSE, RMSE, MAE, $R^2$). The **bias-variance trade-off** governs model capacity, balancing underfitting (high bias) against overfitting (high variance).

**Fig 1.3 · Splitting a dataset into training and test sets**

Diagram labels: Dataset: 1000 labelled examples | Training set | 800 rows (80%) - model learns | Test set | 200 rows (20%) - model checked | Generalization = accuracy on unseen test data

Draw it: one wide box (dataset), below it two side-by-side boxes (train 80%, test 20%), one box at bottom (generalization).

**Fig 1.4 · Training and test error vs model complexity (underfitting on the left, overfitting on the right)**

Diagram labels: Best fit | Underfitting | Overfitting | Training error | Test error | Error | simple | complex | Model complexity

Draw it: X axis complexity, Y axis error. Training error keeps falling; test error falls then rises (U shape). Mark the lowest test error as best fit.

- **Training set**: the subset of data (typically 70–80%) utilized directly by the optimization algorithm to adjust model parameters (weights and biases).
- **Test set**: completely quarantined held-out data (typically 20–30%) used exclusively after training to evaluate true generalization performance on unseen distributions.
- **Training error vs generalization error**: training error measures empirical loss on memorized training data; generalization error measures expected risk across new, previously unobserved instances. A large divergence between training and test error confirms overfitting.
- **Confusion matrix structure**: organizes binary classification outcomes into four distinct counts: True Positives (TP), True Negatives (TN), False Positives (FP, Type I error), and False Negatives (FN, Type II error).
- **Classification accuracy**: $\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}$; measures overall correctness but fails dangerously on imbalanced datasets (e.g. predicting 99.9% non-fraud by always saying No).
- **Precision**: $\text{Precision} = \frac{TP}{TP + FP}$; measures the proportion of positive identifications that were genuinely correct; critical when False Positives carry severe penalties (e.g. spam detection, video recommendations).
- **Recall (Sensitivity)**: $\text{Recall} = \frac{TP}{TP + FN}$; measures the proportion of actual positives successfully identified; critical when False Negatives are catastrophic (e.g. malignant tumor diagnosis, fraud detection).
- **F1-score**: $\text{F1} = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$; the harmonic mean of precision and recall, balancing both metrics on imbalanced classes.
- **Regression evaluation metrics**: Mean Absolute Error ($MAE = \frac{1}{n}\sum |y_i - \hat{y}_i|$), Mean Squared Error ($MSE = \frac{1}{n}\sum (y_i - \hat{y}_i)^2$), Root Mean Squared Error ($RMSE = \sqrt{MSE}$), and Coefficient of Determination ($R^2 = 1 - \frac{SSE}{SST}$).
- **Underfitting**: occurs when an overly simplistic hypothesis fails to capture underlying patterns; characterized by high training error and high test error, caused by **high bias**.
- **Overfitting**: occurs when high model capacity memorizes training noise; characterized by near-zero training error but high test error, caused by **high variance**.
- **Bias-variance decomposition**: for squared loss, expected test error decomposes mathematically into three additive components: $\text{Expected Error} = \text{Bias}^2 + \text{Variance} + \sigma^2$ where $\sigma^2$ is irreducible environmental noise.
- **Bias-variance trade-off**: increasing model capacity (e.g. adding polynomial degree or tree depth) monotonically decreases bias but increases variance; optimal generalization occurs at the intermediate complexity level that minimizes total test error.

| Evaluation basis | Underfitting | Optimal model (Sweet spot) | Overfitting |
|---|---|---|---|
| Model capacity | Too simple (e.g. linear model on quadratic data) | Balanced complexity matching data distribution | Too complex (e.g. high-degree polynomial, deep unpruned tree) |
| Training error | High | Moderately low | Extremely low (often near zero) |
| Test error | High | Minimum possible | High (large generalization gap) |
| Primary error source | High bias (oversimplified assumptions) | Balanced bias and variance | High variance (extreme sensitivity to sample noise) |
| Remedies | Add polynomial features, increase model capacity | Regularization, cross-validation tuning | Pruning, regularization (L1/L2), gather more training data, dropout |

| Metric name | Mathematical formula | Optimal value | Primary real-world application |
|---|---|---|---|
| Accuracy | $\frac{TP + TN}{TP + TN + FP + FN}$ | $1.0$ ($100\%$) | Balanced benchmark classification problems |
| Precision | $\frac{TP}{TP + FP}$ | $1.0$ ($100\%$) | Spam filters, search engines, fraud prevention where false alarm costs money |
| Recall | $\frac{TP}{TP + FN}$ | $1.0$ ($100\%$) | Cancer screening, COVID-19 tests, where missing a true positive is fatal |
| F1-Score | $2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}$ | $1.0$ | Imbalanced datasets (e.g. anomaly detection, rare disease classification) |
| $R^2$ Score | $1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$ | $1.0$ | Regression models (percentage of variance explained by model) |

> **Worked classification confusion matrix and regression metrics evaluation**

> **1. Confusion Matrix Evaluation for Medical Diagnostic Model ($n = 200$ patients):** Observed counts: $\text{True Positives (TP)} = 85$, $\text{False Negatives (FN)} = 15$, $\text{False Positives (FP)} = 10$, $\text{True Negatives (TN)} = 90$.

- $\text{Accuracy} = \frac{TP + TN}{\text{Total}} = \frac{85 + 90}{200} = \frac{175}{200} = \mathbf{0.8750} \implies \mathbf{87.5\%}$
- $\text{Precision} = \frac{TP}{TP + FP} = \frac{85}{85 + 10} = \frac{85}{95} \approx \mathbf{0.8947} \implies \mathbf{89.47\%}$
- $\text{Recall} = \frac{TP}{TP + FN} = \frac{85}{85 + 15} = \frac{85}{100} = \mathbf{0.8500} \implies \mathbf{85.00\%}$
- $\text{F1-Score} = 2 \times \frac{0.8947 \times 0.8500}{0.8947 + 0.8500} = 2 \times \frac{0.7605}{1.7447} \approx \mathbf{0.8718} \implies \mathbf{87.18\%}$

> **2. Regression Evaluation:** Given actual values $y = [10, 20, 30, 40]$ and predictions $\hat{y} = [12, 18, 29, 42]$. Residual errors: $e = y - \hat{y} = [-2, 2, 1, -2]$. Absolute errors: $|e| = [2, 2, 1, 2] \implies MAE = \frac{2 + 2 + 1 + 2}{4} = \frac{7}{4} = \mathbf{1.75}$. Squared errors: $e^2 = [4, 4, 1, 4] \implies SSE = \sum e^2 = 13 \implies MSE = \frac{13}{4} = \mathbf{3.25}$. Root Mean Squared Error: $RMSE = \sqrt{3.25} \approx \mathbf{1.803}$. Mean actual $\bar{y} = \frac{10+20+30+40}{4} = 25$. Total sum of squares: $SST = (10-25)^2 + (20-25)^2 + (30-25)^2 + (40-25)^2 = 225 + 25 + 25 + 225 = 500$. Coefficient of determination: $R^2 = 1 - \frac{SSE}{SST} = 1 - \frac{13}{500} = 1 - 0.026 = \mathbf{0.974}$ ($97.4\%$ of total variance explained).

> Classification metrics: Accuracy = 87.5%, F1 = 87.2%; Regression: $MAE = 1.75, MSE = 3.25, R^2 = 0.974$.

> **Mnemonic P-R-A-F**: **P**recision, **R**ecall, **A**ccuracy, **F**1-score; **B-V-T**: **B**ias-**V**ariance **T**rade-off.

> **If asked for fewer marks:** 8/7 marks = write definition, Fig 1.4, confusion matrix metrics (formulas + worked numerical), and bias-variance trade-off; 5 marks = write definition, Fig 1.3, underfitting vs overfitting table, and formulas for accuracy, precision, recall, and F1.

> **Quick recall** Expected error = $\text{Bias}^2 + \text{Variance} + \text{Noise}$; precision penalizes false alarms, recall penalizes missed targets; F1 is harmonic mean; $R^2 = 1 - SSE/SST$ measures regression variance explained.

### Q13. Explain matrix factorization and matrix completion in machine learning. Discuss Singular Value Decomposition (SVD), the role of regularization in the matrix-factorization objective, and applications in recommender systems.

Unit III · 15 marks · Likely · In all 4 papers: a short note in Dec 2025 B.Sc paper 326504 (Q7(a)); SVD and the regularization term in Dec 2025 BCA paper 311504 Part A (c, f); recommender systems for 7.5 marks in Dec 2024 B.Tech (Q7(b)); Dec 2021 Q3(b).

> **Definition: Matrix factorization** decomposes a large, partially observed user-item rating matrix $R \in \mathbb{R}^{m \times n}$ into the product of two lower-rank latent factor matrices: $R \approx U V^T$, where $U \in \mathbb{R}^{m \times k}$ captures user preferences and $V \in \mathbb{R}^{n \times k}$ captures item characteristics across $k \ll \min(m, n)$ latent dimensions. **Matrix completion** leverages this low-rank structural assumption to impute the unobserved cells, enabling collaborative recommendation.

**Fig 3.16 · Latent factors on a 3-user, 3-movie example: two hidden factors (action, comedy) give U and Vᵀ; their product R̂ holds a predicted rating for every user-movie cell**

Diagram labels: U: users x factors | action | comedy | A | 2.00 | 0.50 | B | C | 1.50 | × | Vᵀ: factors x movies | M1 | M2 | M3 | = | R̂: predicted | 4.25 | 3.75 | 4.50 | A x M1 = 2.00 x 2.00 + 0.50 x 0.50 = 4.25

Draw it: three grids in a row, U (3 rows, 2 columns), Vᵀ (2 rows, 3 columns), R̂ (3 by 3), with × and = between them; label the factor rows and the movie columns.

**Fig 3.18 · Gradient-descent training loop for matrix factorization (repeat over all observed pairs until the error stops falling)**

Diagram labels: Start | Observed ratings, k, learning rate η | Start P and Q with small random values | Move p_u and q_i a small step against the error | Error small enough, or epochs done? | Output P and Q; predict any missing cell | Stop

Draw it: oval, parallelogram, four process boxes, diamond "error small?" with a loop arrow back up, parallelogram, oval.

- **Latent factor representation**: each row vector $p_u \in \mathbb{R}^k$ of $U$ measures user $u$ 's affinity for $k$ latent genre features; each row vector $q_i \in \mathbb{R}^k$ of $V$ measures item $i$ 's manifestation of those features.
- **Rating prediction rule**: the predicted preference $\hat{r}_{ui}$ is given by the inner product: $\hat{r}_{ui} = p_u \cdot q_i = \sum_{f=1}^{k} p_{uf} q_{if}$
- **Dimensionality reduction advantage**: storing the full matrix requires $m \times n$ memory cells; storing latent factors requires only $(m + n)k$ numbers. For $1000$ users and $1000$ items with $k = 20$, memory collapses from $1,000,000$ cells to $40,000$ numbers (a 96% reduction).
- **Singular Value Decomposition (SVD)**: factors complete matrices into $R = U \Sigma V^T$, where $U$ and $V$ are orthonormal singular vector matrices and $\Sigma$ is a diagonal matrix containing singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$.
- **Low-rank approximation (Eckart-Young-Mirsky Theorem)**: keeping the top $k$ singular values yields the optimal rank- $k$ matrix $\hat{R}_k = \sum_{i=1}^{k} \sigma_i u_i v_i^T$ that minimizes Frobenius reconstruction error.
- **SVD limitation in recommenders**: traditional SVD requires a completely observed matrix. Real recommender matrices are over 99% empty; imputing zeros distorts actual user preferences.
- **Matrix factorization objective function**: learns latent matrices $P$ and $Q$ exclusively over the set of observed rating pairs $\mathcal{K} = \{(u, i): r_{ui} \ne \text{null}\}$: $\min_{P, Q} \sum_{(u, i) \in \mathcal{K}} (r_{ui} - p_u \cdot q_i)^2 + \lambda \sum_{u} \lVert p_u \rVert_2^2 + \lambda \sum_{i} \lVert q_i \rVert_2^2$
- **Role of regularization parameter $\lambda$ **: prevents overfitting to sparse user feedback. Without $\lambda$, latent vectors for users with few ratings explode in magnitude; regularization forces weights to remain small, penalizing model complexity.
- **Stochastic gradient descent updates**: for each observed rating $r_{ui}$, compute prediction error $e_{ui} = r_{ui} - p_u \cdot q_i$, updating parameters simultaneously: $p_u \leftarrow p_u + \eta\, (e_{ui} q_i - \lambda p_u)$ $q_i \leftarrow q_i + \eta\, (e_{ui} p_u - \lambda q_i)$
- **Matrix completion problem**: fills missing entries under the assumption that $R$ exhibits low rank ($k \ll \min(m, n)$), formalizing recommendations as a low-rank completion optimization.
- **Rank-1 completion property**: in a rank-1 matrix, every row is a scalar multiple of another row; all $2 \times 2$ submatrices have determinant zero: $ad - bc = 0$.
- **Non-negative Matrix Factorization (NMF)**: decomposes $R \approx W H$ with the constraint that all entries $W_{ij} \ge 0$ and $H_{jk} \ge 0$; useful for text topic modeling and image parts analysis where negative factors lack physical meaning.

| Dimension | Matrix factorization | Matrix completion |
|---|---|---|
| Primary objective | Discover hidden latent factor representations $P$ and $Q$ | Predict and reconstruct missing numerical entries (?) |
| Input requirement | Either complete or partially observed matrix | Incomplete, highly sparse matrix |
| Structural assumption | Inner product of latent dimensions explains observed data | Underlying generative matrix exhibits low rank |
| Core applications | Dimensionality reduction, topic extraction, embedding generation | Collaborative filtering, sensor grid imputation, image inpainting |

| Methodology | Decomposition formulation | Data completeness constraint | Primary practical domain |
|---|---|---|---|
| Full SVD | $R = U \Sigma V^T$ | Requires 100% complete matrix without null entries | Data compression, noise filtering, spectral analysis |
| Regularized MF (SGD) | $R \approx P Q^T$ (minimizing regularized error) | Optimizes strictly on observed cells; ignores missing | Large-scale recommender engines (Netflix, Amazon) |
| NMF | $R \approx W H$, subject to $W \ge 0, H \ge 0$ | All observed values must be non-negative | Computer vision part extraction, document topic modeling |

> **Worked matrix factorization and matrix completion numericals**

> **1. Exact Rank-1 Matrix Factorization:** Given rank-1 matrix $R = \begin{bmatrix} 4 & 8 \\ 6 & 12 \end{bmatrix}$. Notice column 2 is exactly twice column 1. Choose $U = \begin{bmatrix} 4 \\ 6 \end{bmatrix}$ and $V = \begin{bmatrix} 1 \\ 2 \end{bmatrix} \implies V^T = [1 \;\; 2]$. Verification: $U V^T = \begin{bmatrix} 4(1) & 4(2) \\ 6(1) & 6(2) \end{bmatrix} = \begin{bmatrix} 4 & 8 \\ 6 & 12 \end{bmatrix} = R$ (exact decomposition with $k = 1$).

> **2. Gradient Descent Step for Recommender (Numerical 7):** Observed rating $r = 5$, initial factors $p = 2.0$, $q = 1.0$, learning rate $\eta = 0.1$, no regularization ($\lambda = 0$). Predicted rating: $\hat{r} = p \cdot q = 2.0 \times 1.0 = 2.0$. Residual error: $e = r - \hat{r} = 5.0 - 2.0 = 3.0$. Update user factor: $p' = p + \eta e q = 2.0 + 0.1(3.0)(1.0) = 2.0 + 0.30 = \mathbf{2.30}$. Update item factor (using old $p = 2.0$): $q' = q + \eta e p = 1.0 + 0.1(3.0)(2.0) = 1.0 + 0.60 = \mathbf{1.60}$. New updated prediction: $\hat{r}' = p' q' = 2.30 \times 1.60 = \mathbf{3.68}$ (moved substantially from 2.0 toward actual rating 5.0).

> **3. Rank-1 Matrix Completion (Algebraic Determinant Method):** Given incomplete matrix $R = \begin{bmatrix} 2 & 4 \\ 3 & x \end{bmatrix}$ known to have rank 1. For rank 1, the determinant of any $2 \times 2$ minor must vanish: $\det(R) = ad - bc = 0$. $(2 \cdot x) - (4 \cdot 3) = 0 \implies 2x - 12 = 0 \implies 2x = 12 \implies \mathbf{x = 6}$. Completed matrix: $\begin{bmatrix} 2 & 4 \\ 3 & 6 \end{bmatrix}$ (row 2 is $1.5 \times$ row 1; rank verified = 1).

> Latent factors $P$ and $Q$ approximate rating matrices; regularization suppresses overfitting on sparse cells.

> **Mnemonic U-V-L-R**: **U**sers, **V**ariables/items, **L**atent factors, **R**egularization ("Users Value Latent Recommendations").

> **If asked for fewer marks:** 8/7 marks = write definition, Fig 3.16, regularized objective function, gradient descent update rules, and worked numericals; 5 marks = write definition, SVD vs regularized MF table, Fig 3.18, and rank-1 determinant calculation.

> **Quick recall** Matrix factorization splits ratings into $P Q^T$; SGD trains on observed ratings using error $e = r - p \cdot q$; regularization $\lambda$ prevents weight explosion; rank-1 completion requires zero determinant ($ad - bc = 0$).

### Q14. Explain the K-means clustering algorithm. Solve the 1-D numerical for dataset {2, 4, 10, 12, 3, 20, 30, 11, 25} with initial centroids m1 = 2, m2 = 4 until convergence. Explain kernel K-means and show why it is needed.

Unit III · 15 marks · Likely · This exact numerical is Dec 2024 B.Tech Q2(a), 7.5 marks. Kernel K-means is Dec 2025 B.Sc paper 326504 Part A (f).

> **Definition: K-means clustering** is an unsupervised partitioning algorithm that divides $n$ unlabeled observations into $k$ non-overlapping clusters by minimizing the **within-cluster sum of squares (WCSS)**, alternating between assigning instances to their nearest Euclidean centroid and recalculating centroids as cluster means. **Kernel K-means** extends this algorithm to discover arbitrary non-linear cluster boundaries by mapping instances into high-dimensional feature space via kernel functions.

**Fig 3.3 · K-means flowchart (assign, average, repeat)**

Diagram labels: Start | Data points and the value of k | Pick k initial centres | Assign each point to its nearest centre (Euclidean) | Recompute each centre as the mean of its cluster | No: clusters are final | Stop

Draw it: oval, parallelogram, four process boxes, a diamond with two exits (yes back up to "assign", no down to stop), oval.

**Fig 3.6 · Two concentric rings: a straight-line split (plain K-means) mixes them**

Diagram labels: inner ring (dots) and outer ring (squares)

Draw it: two concentric circles, 8 dots on the inner circle and 8 squares on the outer one; a straight line through the centre to show the wrong split.

- **Within-cluster sum of squares (WCSS)**: the objective function minimized by K-means: $J = \sum_{j=1}^{k} \sum_{x_i \in C_j} \lVert x_i - \mu_j \rVert^2$ where $\mu_j = \frac{1}{|C_j|}\sum_{x_i \in C_j} x_i$ is the arithmetic centroid mean of cluster $C_j$.
- **Assign-and-average loop**: every iteration strictly decreases or maintains WCSS, guaranteeing mathematical convergence to a local minimum in a finite number of steps.
- **Initialization sensitivity**: random centroid placement risks suboptimal local convergence; K-means++ addresses this by selecting subsequent centroids with probability proportional to squared distance from existing centers.
- **The Elbow method**: evaluates WCSS across successive values of $k$; the optimal cluster count is identified at the distinct "elbow" bend where the rate of WCSS reduction levels off sharply.
- **Geometric limitation**: standard K-means assigns points to the nearest linear centroid, partitioning space into convex Voronoi polyhedra. Consequently, it fails completely on non-convex geometries, interleaved spirals, or concentric rings.
- **Kernel K-means formulation**: maps points into an implicit higher-dimensional feature space $\phi(x)$ via a non-linear Mercer kernel $K(x, z) = \phi(x) \cdot \phi(z)$, where non-convex manifolds become linearly separable.
- **Distance in feature space**: evaluated without ever computing coordinates $\phi(x)$ explicitly: $\lVert \phi(x) - \mu_j^\phi \rVert^2 = K(x, x) - \frac{2}{|C_j|}\sum_{x_i \in C_j} K(x, x_i) + \frac{1}{|C_j|^2}\sum_{x_i \in C_j}\sum_{x_l \in C_j} K(x_i, x_l)$
- **Implicit centroids in kernel space**: cluster centers $\mu_j^\phi$ cannot be represented explicitly in input space; cluster assignments are maintained purely via pairwise kernel matrix evaluations.
- **Computational cost comparison**: standard K-means runs in $O(n \cdot k \cdot d)$ per iteration; kernel K-means requires $O(n^2)$ operations per iteration due to the full $n \times n$ Gram matrix, limiting scalability on massive datasets.

| Dimension | Standard K-means clustering | Kernel K-means clustering |
|---|---|---|
| Feature space | Original input space $\mathbb{R}^d$ | High- or infinite-dimensional Hilbert feature space $\mathcal{H}$ |
| Separation geometry | Linear, convex hyperplanes (Voronoi polyhedra) | Arbitrary non-linear, curved boundaries in input space |
| Cluster shape capacity | Strictly spherical / globular clusters of similar density | Complex manifolds, interleaved rings, concentric circles |
| Centroid representation | Explicit $d$ -dimensional coordinate vector $\mu_j = \frac{1}{\|C_j\|}\sum x_i$ | Implicit mathematical point in $\mathcal{H}$; never explicitly constructed |
| Computational complexity | $O(n \cdot k \cdot d)$ per iteration (fast, highly scalable) | $O(n^2)$ per iteration (scales quadratically with sample size) |

> **Full 5-iteration numerical solution for 1-D dataset with m1 = 2, m2 = 4**

> Given dataset: $\{2, 4, 10, 12, 3, 20, 30, 11, 25\}$, initial centroids $m_1 = 2$, $m_2 = 4$. Distance formula: 1-D absolute difference $|x - m|$. Tie-break rule: if equidistant, assign to lower-indexed cluster $C_1$.

> **Iteration 1 (Centroids $m_1 = 2, m_2 = 4$):**

| Point $x$ | $\|x - m_1\| = \|x - 2\|$ | $\|x - m_2\| = \|x - 4\|$ | Assigned cluster |
|---|---|---|---|
| 2 | $\|2 - 2\| = 0$ | $\|2 - 4\| = 2$ | $C_1$ |
| 4 | $\|4 - 2\| = 2$ | $\|4 - 4\| = 0$ | $C_2$ |
| 10 | $\|10 - 2\| = 8$ | $\|10 - 4\| = 6$ | $C_2$ |
| 12 | $\|12 - 2\| = 10$ | $\|12 - 4\| = 8$ | $C_2$ |
| 3 | $\|3 - 2\| = 1$ | $\|3 - 4\| = 1$ | $C_1$ (tie-break rule) |
| 20 | $\|20 - 2\| = 18$ | $\|20 - 4\| = 16$ | $C_2$ |
| 30 | $\|30 - 2\| = 28$ | $\|30 - 4\| = 26$ | $C_2$ |
| 11 | $\|11 - 2\| = 9$ | $\|11 - 4\| = 7$ | $C_2$ |
| 25 | $\|25 - 2\| = 23$ | $\|25 - 4\| = 21$ | $C_2$ |

> Cluster 1 = $\{2, 3\} \implies m_1 = \frac{2 + 3}{2} = \mathbf{2.50}$. Cluster 2 = $\{4, 10, 11, 12, 20, 25, 30\} \implies m_2 = \frac{4 + 10 + 11 + 12 + 20 + 25 + 30}{7} = \frac{112}{7} = \mathbf{16.00}$.

> **Iteration 2 (Centroids $m_1 = 2.50, m_2 = 16.00$):**

| Point $x$ | $\|x - 2.5\|$ | $\|x - 16.0\|$ | Assigned cluster |
|---|---|---|---|
| 2 | $0.5$ | $14.0$ | $C_1$ |
| 4 | $1.5$ | $12.0$ | $C_1$ (reassigned from $C_2$) |
| 10 | $7.5$ | $6.0$ | $C_2$ |
| 12 | $9.5$ | $4.0$ | $C_2$ |
| 3 | $0.5$ | $13.0$ | $C_1$ |
| 20 | $17.5$ | $4.0$ | $C_2$ |
| 30 | $27.5$ | $14.0$ | $C_2$ |
| 11 | $8.5$ | $5.0$ | $C_2$ |
| 25 | $22.5$ | $9.0$ | $C_2$ |

> Cluster 1 = $\{2, 3, 4\} \implies m_1 = \frac{2 + 3 + 4}{3} = \frac{9}{3} = \mathbf{3.00}$. Cluster 2 = $\{10, 11, 12, 20, 25, 30\} \implies m_2 = \frac{10 + 11 + 12 + 20 + 25 + 30}{6} = \frac{108}{6} = \mathbf{18.00}$.

> **Iteration 3 (Centroids $m_1 = 3.00, m_2 = 18.00$):**

| Point $x$ | $\|x - 3.0\|$ | $\|x - 18.0\|$ | Assigned cluster |
|---|---|---|---|
| 2 | $1.0$ | $16.0$ | $C_1$ |
| 4 | $1.0$ | $14.0$ | $C_1$ |
| 10 | $7.0$ | $8.0$ | $C_1$ (reassigned from $C_2$) |
| 12 | $9.0$ | $6.0$ | $C_2$ |
| 3 | $0.0$ | $15.0$ | $C_1$ |
| 20 | $17.0$ | $2.0$ | $C_2$ |
| 30 | $27.0$ | $12.0$ | $C_2$ |
| 11 | $8.0$ | $7.0$ | $C_2$ |
| 25 | $22.0$ | $7.0$ | $C_2$ |

> Cluster 1 = $\{2, 3, 4, 10\} \implies m_1 = \frac{2 + 3 + 4 + 10}{4} = \frac{19}{4} = \mathbf{4.75}$. Cluster 2 = $\{11, 12, 20, 25, 30\} \implies m_2 = \frac{11 + 12 + 20 + 25 + 30}{5} = \frac{98}{5} = \mathbf{19.60}$.

> **Iteration 4 (Centroids $m_1 = 4.75, m_2 = 19.60$):**

| Point $x$ | $\|x - 4.75\|$ | $\|x - 19.60\|$ | Assigned cluster |
|---|---|---|---|
| 2 | $2.75$ | $17.60$ | $C_1$ |
| 4 | $0.75$ | $15.60$ | $C_1$ |
| 10 | $5.25$ | $9.60$ | $C_1$ |
| 12 | $7.25$ | $7.60$ | $C_1$ (reassigned from $C_2$) |
| 3 | $1.75$ | $16.60$ | $C_1$ |
| 20 | $15.25$ | $0.40$ | $C_2$ |
| 30 | $25.25$ | $10.40$ | $C_2$ |
| 11 | $6.25$ | $8.60$ | $C_1$ (reassigned from $C_2$) |
| 25 | $20.25$ | $5.40$ | $C_2$ |

> Cluster 1 = $\{2, 3, 4, 10, 11, 12\} \implies m_1 = \frac{2 + 3 + 4 + 10 + 11 + 12}{6} = \frac{42}{6} = \mathbf{7.00}$. Cluster 2 = $\{20, 25, 30\} \implies m_2 = \frac{20 + 25 + 30}{3} = \frac{75}{3} = \mathbf{25.00}$.

> **Iteration 5 (Centroids $m_1 = 7.00, m_2 = 25.00$):** Distances to $m_1 = 7.0$ vs $m_2 = 25.0$: Point 2: $|2-7|=5 \lt 23 \implies C_1$; Point 4: $|4-7|=3 \lt 21 \implies C_1$; Point 10: $|10-7|=3 \lt 15 \implies C_1$; Point 12: $|12-7|=5 \lt 13 \implies C_1$; Point 3: $|3-7|=4 \lt 22 \implies C_1$; Point 20: $|20-7|=13 \gt 5 \implies C_2$; Point 30: $|30-7|=23 \gt 5 \implies C_2$; Point 11: $|11-7|=4 \lt 14 \implies C_1$; Point 25: $|25-7|=18 \gt 0 \implies C_2$. All assignments are identical to Iteration 4; no point changes membership. Algorithm terminates.

> **Final WCSS calculation:** For $C_1$ (mean $7.0$): $(2-7)^2 + (3-7)^2 + (4-7)^2 + (10-7)^2 + (11-7)^2 + (12-7)^2 = 25 + 16 + 9 + 9 + 16 + 25 = 100$. For $C_2$ (mean $25.0$): $(20-25)^2 + (25-25)^2 + (30-25)^2 = 25 + 0 + 25 = 50$. Total $\text{WCSS} = 100 + 50 = \mathbf{150.00}$.

> Final convergence at Iteration 5: $C_1 = \{2, 3, 4, 10, 11, 12\}$ with centroid $7.00$; $C_2 = \{20, 25, 30\}$ with centroid $25.00$; total WCSS = 150.

> **Mnemonic A-A-R**: **A**ssign to nearest centroid, **A**verage cluster members, **R**epeat until convergence.

> **If asked for fewer marks:** 8/7 marks = write definition, Fig 3.3, and full 5-iteration numerical solution with final WCSS; 5 marks = write definition, Fig 3.6, K-means vs Kernel K-means table, and feature-space distance formula.

> **Quick recall** K-means alternates nearest assignment with centroid averaging to minimize WCSS; fails on non-convex shapes; kernel K-means maps data into Hilbert space via $K(x, z)$ to separate non-linear manifolds.

### Q15. Explain ensemble methods in machine learning. Differentiate bagging and boosting, describe the Random Forest algorithm, and explain when to prefer a Random Forest over a single decision tree.

Unit III · 15 marks · Likely · Asked once, in full: bagging vs boosting and random forest for 5 marks in Dec 2021 B.Tech (Q4). It is named in the Unit III syllabus, and Unit III needs about 1.5 Part B questions.

> **Definition: Ensemble learning** combines predictions from multiple base models (weak learners) through voting, averaging, or stacking to build a composite model with superior accuracy, lower variance, and greater stability than any individual constituent model. **Bagging** trains independent models in parallel on bootstrap samples to reduce variance, while **boosting** trains models sequentially to reduce bias. **Random Forest** enhances bagging by introducing random feature subspace sampling at every split.

**Fig 3.23 · Bagging: B bootstrap samples (drawn with replacement) each train one tree, in parallel; the trees' outputs are aggregated**

Diagram labels: Training data (n rows) | Sample 1 | Sample 2 | Sample B | each sample: n rows drawn WITH replacement | Tree 1 | Tree 2 | Tree B | Vote (classification) or average (regression)

Draw it: one training box on top, three sample boxes (the last one labelled B), a tree box under each, all arrows meeting in a wide "vote or average" box at the bottom.

**Fig 3.27 · Random forest feature sampling: each split gets a fresh random subset of m = 2 features out of p = 4**

Diagram labels: split 1 | x1 | x2 | x3 | x4 | split 2

Draw it: two rows of four small boxes (x1 to x4); in row 1 shade x1 and x3, in row 2 shade x2 and x4; write "split 1" and "split 2" on the left.

- **Ensemble diversity rationale**: when individual base models have errors that are uncorrelated, independent random errors cancel out during aggregation, yielding substantially lower variance and higher generalization accuracy.
- **Bootstrap sampling**: creates $B$ training sets by drawing $n$ samples from the original dataset of size $n$ **with replacement**; on average, $(1 - 1/n)^n \to e^{-1} \approx 36.8\%$ of records are omitted from each bootstrap set, forming the **out-of-bag (OOB)** data.
- **OOB validation**: evaluating each sample only using the ensemble of trees that omitted it provides an unbiased estimate of generalization error without requiring a separate held-out validation set.
- **Bagging (Bootstrap Aggregation)**: fits deep, unpruned, high-variance decision trees independently and in parallel across $B$ bootstrap samples, combining predictions via majority voting (classification) or uniform averaging (regression).
- **Boosting**: fits weak learners (shallow stumps) sequentially; each successive model prioritizes instances misclassified by earlier models by updating sample weights (AdaBoost) or fitting residual pseudo-gradients (Gradient Boosting, XGBoost).
- **Random Forest architecture**: extends bagging by injecting a second layer of randomness: at each internal node split, the tree evaluates only a randomly sampled subset of $m$ candidate features out of the total $p$ available features.
- **Feature subset sizing**: standard convention sets $m = \lfloor\sqrt{p}\rfloor$ for classification problems and $m = \lfloor p/3 \rfloor$ for regression tasks.
- **Tree decorrelation mechanism**: in standard bagging, if a single dominant predictive feature exists, nearly every tree splits on it at the root, making trees highly correlated; random feature sampling forces trees to explore alternative features, decorrelating the ensemble and maximizing variance reduction.
- **Prediction aggregation**: classification takes the plurality mode across tree votes; regression takes the numeric average. It never takes the mean of individual tree accuracies.

**When to prefer Random Forest over Decision Tree**:

  - *Variance mitigation:* single decision trees suffer from extreme variance and overfit noise; Random Forests smooth variance dramatically.
  - *High-dimensional tabular data:* handles hundreds of continuous and categorical features robustly without severe dimensionality collapse.
  - *Feature importance extraction:* automatically calculates Mean Decrease in Impurity (Gini importance) across all forest splits.
  - *Generalization performance:* consistently delivers top-tier competitive accuracy on tabular benchmarks without manual hyperparameter tuning.

**When to prefer a single Decision Tree over Random Forest**:

  - *Interpretability and auditability:* a single tree can be fully plotted, visualized, and audited as intuitive if-then logical rules (mandatory in medical triage and credit approval regulation).
  - *Resource-constrained deployment:* single trees execute predictions in microseconds with negligible RAM, suitable for microcontrollers and edge hardware.

| Dimension | Bagging (e.g. Bagged Trees) | Boosting (e.g. AdaBoost, XGBoost) |
|---|---|---|
| Training architecture | Parallel, completely independent training of base models | Sequential, iterative; each model depends on predecessor errors |
| Data sampling mechanism | Bootstrap samples drawn randomly with replacement | Same training dataset, re-weighted based on misclassification |
| Base model weighting | Equal voting weight for all constituent models | Weighted voting proportional to individual model accuracy ($\alpha_t$) |
| Primary error targeted | Reduces variance (combats overfitting in complex models) | Reduces bias (converts underfitting weak learners into strong model) |
| Base learner complexity | Deep, complex, high-variance models (fully grown trees) | Shallow, simple, high-bias models (decision stumps) |
| Outlier vulnerability | Robust against noisy outliers (outliers diluted across samples) | Sensitive to outliers (repeatedly magnifies weights of noisy errors) |

| Evaluation criteria | Single Decision Tree | Bagged Decision Trees | Random Forest |
|---|---|---|---|
| Sample subset per tree | All $n$ training records | Bootstrap sample of size $n$ (with replacement) | Bootstrap sample of size $n$ (with replacement) |
| Features considered per split | All $p$ available features evaluated | All $p$ available features evaluated | Randomly selected subset of $m \approx \sqrt{p}$ features |
| Tree correlation | Single tree (N/A) | Moderately correlated (dominant features repeat) | Uncorrelated (feature sampling forces diversity) |
| Variance level | Very high (highly unstable to small data shifts) | Reduced variance | Lowest variance among tree architectures |
| Interpretability | Excellent (human-readable tree diagram and rules) | Poor (opaque ensemble of $B$ differing trees) | Poor (black-box ensemble of decorrelated trees) |

> **Worked ensemble probability voting and feature subsampling arithmetic**

> **1. Mathematical Proof of Variance Reduction via Ensembling:** Assume an ensemble of $M = 3$ independent binary classifiers, each having individual accuracy $p = 0.70$ ($70\%$). The ensemble majority vote is correct if at least $2$ out of $3$ classifiers predict correctly:

- $P(\text{all 3 correct}) = p^3 = (0.7)^3 = 0.343$
- $P(\text{exactly 2 correct}) = \binom{3}{2} p^2 (1 - p) = 3 \times (0.7)^2 \times 0.3 = 3 \times 0.49 \times 0.3 = 0.441$
- $P(\text{majority correct}) = 0.343 + 0.441 = \mathbf{0.784} \implies \mathbf{78.4\%}$

> For $M = 5$ independent classifiers, the probability that at least 3 are correct expands to $\mathbf{83.7\%}$. The collective vote dramatically outperforms any individual constituent learner.

> **2. Random Forest Feature Subsampling Calculation:** Given an industrial tabular dataset containing $p = 13$ independent features:

- For classification: $m = \lfloor \sqrt{13} \rfloor = \lfloor 3.606 \rfloor = \mathbf{3}$ features evaluated at each split.
- For regression: $m = \lfloor 13 / 3 \rfloor = \lfloor 4.333 \rfloor = \mathbf{4}$ features evaluated at each split.

> Random Forests decorrelate tree splits via random feature subspaces; majority voting elevates ensemble accuracy from 70% to 78.4%.

> **Mnemonic B-F-V**: **B**ootstrap rows, **F**eature subsets at splits, **V**ote majority ("Better Forests Vote").

> **If asked for fewer marks:** 8/7 marks = write definition, Fig 3.23, Bagging vs Boosting table, and Random Forest feature subsampling; 5 marks = write definition, Fig 3.27, Decision Tree vs Random Forest table, and OOB error explanation.

> **Quick recall** Bagging trains parallel trees on bootstrap samples to cut variance; Random Forest evaluates only $m \approx \sqrt{p}$ features per split to decorrelate trees; boosting trains sequential models to cut bias; single trees win on interpretability.

### Q16. Explain the primary types of machine learning: supervised, unsupervised, and reinforcement learning. Describe the steps in designing a learning system, key perspectives and issues, and real-world applications including medicine.

Unit I · 15 marks · Likely (mostly as Part A) · Both gold papers ask these in Part A: AI vs ML vs deep learning, reinforcement learning and medical applications (Dec 2025 B.Sc paper 326504 A(g, h, i)), and learning from data (Dec 2025 BCA paper 311504 A(a)).

> **Definition: Machine Learning** is the study of algorithms that improve their performance at task $T$, measured by $P$, through empirical experience $E$ (Tom Mitchell, 1997). The field encompasses three fundamental paradigms: **supervised learning** (learning from labeled pairs $(x, y)$), **unsupervised learning** (discovering latent patterns in unlabeled $x$), and **reinforcement learning** (optimizing sequential action policies through environmental scalar rewards). Designing a learning system requires four sequential design choices and four operational architectural modules.

**Fig 1.1 · Traditional programming vs machine learning**

Diagram labels: Data | Program (rules) | Computer | Output | Traditional | Output (labels) | Program (model) | Machine learning

Draw it: two rows. Top: Data + Program into Computer, out comes Output. Bottom: Data + Output into Computer, out comes Program (model).

**Fig 1.7 · Final design of the checkers learning system (four modules in a loop)**

Diagram labels: Experiment Generator | Performance System | Generalizer | Critic | New problem | Solution trace | Training examples | Hypothesis V̂ | learning loop

Draw it: four boxes in a diamond (top Experiment Generator, left Performance System, bottom Critic, right Generalizer); arrows clockwise with the four labels.

- **Supervised learning**: provided with ground-truth input-output training pairs $(x_i, y_i)$; learns mapping $f: X \to Y$ to predict continuous targets (regression) or discrete categories (classification).
- **Unsupervised learning**: supplied only with unlabeled inputs $x$; discovers latent geometric structure, probability distributions, or groupings (clustering via K-means, dimensionality reduction via PCA, association rules via Apriori).
- **Reinforcement learning (RL)**: an active computational agent observes environmental state $s$, executes action $a$, receives scalar feedback reward $r$, and optimizes policy $\pi(a \mid s)$ to maximize cumulative discounted return $\sum_{t} \gamma^t r_t$.
- **Semi-supervised learning**: leverages a small corpus of labeled data alongside a large volume of inexpensive unlabeled instances, propagating supervisory signals across sample graphs.
- **Mitchell's Step 1 — Choosing the training experience**: determines feedback type (direct moves vs indirect win/loss requiring credit assignment), sequence control (passive teacher vs autonomous self-play), and distributional representation.
- **Mitchell's Step 2 — Choosing the target function**: selects the mathematical mapping to learn; for checkers, mapping legal moves directly ($\text{ChooseMove}: B \to M$) is intractable under indirect feedback, so an evaluation function $V: B \to \mathbb{R}$ is learned.
- **Mitchell's Step 3 — Choosing a function representation**: formalizes $\hat{V}(b)$ as a linear combination of board features: $\hat{V}(b) = w_0 + w_1 x_1 + \dots + w_6 x_6$ (where features count black/red pieces, kings, and threatened pieces).
- **Mitchell's Step 4 — Choosing the learning algorithm**: updates parameter weights using Least Mean Squares (LMS): $w_i \leftarrow w_i + \eta (V_{train}(b) - \hat{V}(b)) x_i$, where $V_{train}(b) \leftarrow \hat{V}(\text{Successor}(b))$.

**Four operational architectural modules**:

  - *Performance System:* executes the task (plays game) using current evaluation hypothesis $\hat{V}$.
  - *Critic:* analyzes game history traces and formulates training pairs $(b, V_{train}(b))$.
  - *Generalizer:* takes training pairs and updates parameter weights via LMS to produce refined $\hat{V}$.
  - *Experiment Generator:* generates novel board problems to explore hypothesis spaces efficiently.
- **Perspectives in machine learning**: learning is viewed as **search** through hypothesis space $H$ for candidate $h^*$ best fitting training data; **statistical inference** estimating conditional distributions; or **mathematical optimization** minimizing continuous empirical loss functions.
- **Fundamental issues in machine learning**: algorithm convergence bounds, sample complexity (how much data is sufficient), integration of prior domain knowledge, representation alteration, data quality/noise, demographic bias/fairness, and black-box interpretability.

**Applications in medicine and healthcare**:

  - *Diagnostic medical imaging:* convolutional networks detecting pulmonary nodules in CT scans, diabetic retinopathy in retinal photographs, and skin lesions in dermatological images.
  - *Clinical outcome prediction:* logistic regression and gradient boosting models calculating ICU sepsis risk, heart failure mortality, and hospital readmission probabilities.
  - *Pathology and genomics:* molecular graph networks predicting drug-target binding affinity and identifying cancer gene expression profiles.

| Dimension | Supervised learning | Unsupervised learning | Reinforcement learning |
|---|---|---|---|
| Training input | Labeled input-output pairs $(x, y)$ | Unlabeled inputs $x$ only | Sequential state observations $s$ and actions $a$ |
| Supervisory signal | Explicit ground-truth teacher / label | None (discovers intrinsic distribution) | Scalar reward / penalty signal from environment |
| Feedback timing | Immediate, per individual sample | None | Often delayed across temporal sequence |
| Primary objectives | Classification, regression | Clustering, dimensionality reduction | Policy optimization, dynamic autonomous control |
| Benchmark algorithms | Linear/logistic regression, SVM, KNN, Random Forest | K-means, PCA, Apriori, Gaussian Mixtures | Q-learning, SARSA, Deep Q-Networks (DQN) |
| Representative domain | Disease diagnosis, spam filtering | Customer market segmentation | Robotic locomotion, game engines (AlphaGo) |

| System module | Input source | Output generated | Operational responsibility |
|---|---|---|---|
| Performance System | New problem instance (initial board state) | Solution trace (history of moves executed) | Executes real-time task decisions using current $\hat{V}$ |
| Critic | Solution trace / game history | Training examples $(b, V_{train}(b))$ | Assigns credit and estimates target values for intermediate states |
| Generalizer | Training examples $(b, V_{train}(b))$ | Updated hypothesis $\hat{V}$ (refined weights) | Performs function approximation using LMS gradient updates |
| Experiment Generator | Current parameter hypothesis $\hat{V}$ | New problem instance / game setup | Selects exploratory practice tasks to maximize learning rate |

> **LMS parameter update calculation and clinical diagnostic formulation**

> **1. LMS Function Approximation Update (Mitchell Checkers System):** Given current evaluation function $\hat{V}(b) = w_0 + w_1 x_1 + w_2 x_2$ with learning rate $\eta = 0.1$. Current weights: $w_0 = 0.50, w_1 = 0.20, w_2 = -0.10$. Board state features: $x_1 = 3$ (black pieces), $x_2 = 2$ (red pieces), intercept $x_0 = 1$. Model prediction: $\hat{V}(b) = 0.50(1) + 0.20(3) + (-0.10)(2) = 0.50 + 0.60 - 0.20 = \mathbf{0.90}$. Critic assesses successor state and assigns target value $V_{train}(b) = \mathbf{1.50}$. Prediction error: $e = V_{train}(b) - \hat{V}(b) = 1.50 - 0.90 = \mathbf{0.60}$. Update weights simultaneously using LMS rule $w_i \leftarrow w_i + \eta \cdot e \cdot x_i$:

- $w_0 \leftarrow 0.50 + 0.1 \times 0.60 \times 1 = 0.50 + 0.060 = \mathbf{0.56}$
- $w_1 \leftarrow 0.20 + 0.1 \times 0.60 \times 3 = 0.20 + 0.180 = \mathbf{0.38}$
- $w_2 \leftarrow -0.10 + 0.1 \times 0.60 \times 2 = -0.10 + 0.120 = \mathbf{0.02}$

> Updated hypothesis $\hat{V}(b) = 0.56 + 0.38 x_1 + 0.02 x_2$ adjusts evaluation toward $1.50$.

> **2. Formalizing Medical ML Problem in Mitchell's Framework:** Task $T$: classify patient chest X-ray scans as containing pneumonia or normal lung tissue. Performance $P$: clinical sensitivity (recall) and area under the ROC curve (AUC-ROC) evaluated on multi-hospital validation cohorts. Experience $E$: database of $100,000$ historical radiologist-annotated digital X-ray scans with verified clinical outcomes.

> Designing a learning system formalizes $T, P, E$ into four modules; LMS updates adapt parameters toward target evaluations.

> **Mnemonic E-T-R-A**: **E**xperience, **T**arget function, **R**epresentation, **A**lgorithm; **P-C-G-E**: **P**erformance, **C**ritic, **G**eneralizer, **E**xperiment generator.

> **If asked for fewer marks:** 8/7 marks = write definition, Fig 1.1, Supervised vs Unsupervised vs RL table, and the four steps in designing a learning system; 5 marks = write definition, Fig 1.7, Mitchell's four modules table, and applications in medicine.

> **Quick recall** ML improves at $T$ via $E$ measured by $P$; Mitchell designs systems via Experience $\to$ Target $V$ $\to$ Linear representation $\to$ LMS algorithm; loop connects Performance System, Critic, Generalizer, Experiment Generator.

### 1.5-mark questions

- **State the bias-variance trade-off and explain how model complexity affects both error components.**: The bias-variance trade-off states that total expected generalization error decomposes into $\text{Bias}^2 + \text{Variance} + \sigma^2$ (irreducible noise). Highly complex models have low bias but high variance (overfitting), whereas overly simplistic models have low variance but high bias (underfitting); the optimal model balances both at minimal test error.

- **Differentiate linear regression and logistic regression in terms of hypothesis function and output range.**: Linear regression uses hypothesis $\hat{y} = \beta_0 + \beta_1 x$ and outputs unbounded continuous values in $(-\infty, +\infty)$ to solve regression problems. Logistic regression squashes linear scores through a sigmoid function $p = \sigma(z) = \frac{1}{1 + e^{-z}}$, producing bounded probabilities in $[0, 1]$ to solve classification tasks.

- **What is the central idea behind Singular Value Decomposition (SVD) in matrix factorization?**: Singular Value Decomposition factors any real $m \times n$ matrix into $R = U \Sigma V^T$, where $U$ and $V$ are orthogonal singular vector matrices and $\Sigma$ contains non-negative singular values ordered by magnitude. Truncating to the top $k$ singular values yields the optimal rank- $k$ low-rank approximation minimizing reconstruction error.

- **Define overfitting with a concrete everyday machine learning example.**: Overfitting occurs when a high-capacity model memorizes training samples including idiosyncratic noise, achieving near-zero training error but failing on unseen test data. For example, a house price model that memorizes homeowner names rather than square footage and rooms achieves perfect training accuracy but makes catastrophic errors on new listings.

- **Write the mathematical expressions for precision, recall, and accuracy given a binary confusion matrix.**: Given True Positives ($TP$), True Negatives ($TN$), False Positives ($FP$), and False Negatives ($FN$): $\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}$; $\text{Precision} = \frac{TP}{TP + FP}$ (fraction of predicted positives that are true); and $\text{Recall} = \frac{TP}{TP + FN}$ (fraction of actual positives correctly detected).

- **How does kernel K-means differ fundamentally from conventional K-means clustering?**: Conventional K-means computes linear Euclidean distances to explicit cluster centroids in input space, restricting boundaries to convex Voronoi cells. Kernel K-means evaluates distances implicitly in a high-dimensional feature space reached via Mercer kernels $K(x, z) = \phi(x) \cdot \phi(z)$, discovering non-linear manifolds like concentric rings without computing explicit centroid coordinates.

- **Differentiate Artificial Intelligence, Machine Learning, and Deep Learning in terms of scope and feature representation.**: Artificial Intelligence is the broad discipline of building intelligent machines (encompassing symbolic reasoning and expert systems). Machine Learning is a subset of AI that automatically learns rules from data using hand-engineered features. Deep Learning is a specialized subset of ML using multi-layered artificial neural networks that learn hierarchical representations directly from raw perceptual data.

- **Define reinforcement learning and identify its three fundamental elements: agent, environment, and reward.**: Reinforcement learning is a computational learning paradigm where an active learner optimizes sequential decisions by trial-and-error. Its three core elements are: the **agent** (decision-making entity), the **environment** (external system the agent perceives as state $s$ and impacts through action $a$), and the **reward** (scalar feedback signal indicating immediate action desirability).

- **Define entropy and information gain as used in decision tree learning.**: Entropy measures impurity in sample set $S$: $H(S) = -\sum p_i \log_2 p_i$, reaching $0$ for pure sets and $1$ for equal binary splits. Information gain $IG(S, A) = H(S) - \sum \frac{|S_v|}{|S|} H(S_v)$ measures the expected reduction in entropy achieved by partitioning on attribute $A$; ID3 selects the attribute maximizing gain.

- **Differentiate training error and generalization error.**: Training error (empirical risk) is the proportion of mistakes or mean loss calculated on the dataset used to optimize model parameters. Generalization error (true risk) is the expected error over unseen instances drawn from the same underlying probability distribution; a wide gap between them indicates overfitting.

- **What is the K-Nearest Neighbours (KNN) algorithm, and why is an odd value of k preferred?**: KNN is a non-parametric instance-based lazy supervised algorithm that classifies an unobserved query point by polling the majority label among its $k$ closest neighbours under Euclidean distance. An odd value of $k$ ($3, 5, 7$) is strictly preferred in binary classification to eliminate tie votes and guarantee an unambiguous majority winner.

- **Why does a large value of k cause underfitting in KNN, while a small value causes overfitting?**: A small value ($k=1$) forces the decision boundary to wrap tightly around individual sample points and isolated noise, causing high variance and overfitting. An excessively large $k$ includes points from distant, competing classes, flattening the boundary and washing out local patterns, leading to high bias and underfitting.

- **What is the role of regularization in the matrix-factorization objective function?**: In sparse user-item rating matrices, latent factors for users or items with very few ratings can grow unboundedly to overfit observed feedback. Adding regularization penalty $\lambda (\lVert P \rVert_F^2 + \lVert Q \rVert_F^2)$ penalizes large parameter magnitudes, prevents numerical instability, and enforces generalizable latent representations.

- **What is the decision boundary of a linear Support Vector Machine (SVM) and what does it maximize?**: The decision boundary of a linear SVM is the separating hyperplane $w^T x + b = 0$. The SVM algorithm explicitly maximizes the geometric margin separation between supporting planes $w^T x + b = \pm 1$, given mathematically as $\frac{2}{\lVert w \rVert}$, by solving the quadratic optimization problem of minimizing $\frac{1}{2}\lVert w \rVert^2$.

- **What is the role of the sigmoid activation function in logistic regression?**: The sigmoid function $\sigma(z) = \frac{1}{1 + e^{-z}}$ squashes any unbounded real-valued linear score $z \in (-\infty, +\infty)$ into a calibrated probability $p \in [0, 1]$. It exhibits S-shaped symmetry with $\sigma(0) = 0.5$, providing an intuitive threshold boundary for binary classification.

- **How does data preprocessing differ from feature engineering?**: Data preprocessing focuses on cleaning raw dirty data to make it usable (handling missing values through imputation, filtering noise, capping outliers, and normalizing scales). Feature engineering is the creative domain-driven process of deriving new, informative attributes (e.g. polynomial terms, interaction ratios, word encodings) that make patterns accessible to learning algorithms.

- **Differentiate numerical representation and graph-based representation in machine learning.**: Numerical representation encodes instances as independent, identically distributed feature vectors in an $n \times d$ matrix. Graph-based representation models data as a topological network $G = (V, E)$ via adjacency matrices or lists, explicitly capturing structural and relational dependencies between linked entities.

- **What is the kernel trick in machine learning, and why is it computationally advantageous?**: The kernel trick computes the inner product between instances in a transformed high-dimensional feature space directly via a kernel function $K(x, z) = \phi(x) \cdot \phi(z)$. It avoids the severe computational expense and storage of explicitly mapping vectors into higher (or infinite) dimensions.

- **How is machine learning applied in the field of medicine?**: Machine learning is applied in medicine to automate diagnostic image classification (detecting tumors in MRIs or pneumonia in X-rays using CNNs), predict clinical risks (forecasting ICU patient sepsis or hospital readmissions using gradient boosting), and accelerate genomic drug discovery by predicting molecular binding affinities.

- **Define a well-posed learning problem according to Tom Mitchell.**: A computer program is said to learn from experience $E$ with respect to some class of tasks $T$ and performance measure $P$, if its performance at tasks in $T$, as measured by $P$, improves with experience $E$. A problem is well-posed when $T$, $P$, and $E$ are unambiguously specified.

- **What is the difference between supervised learning and unsupervised learning?**: Supervised learning trains on labeled input-output pairs $(x, y)$ to learn an explicit predictive mapping $f: X \to Y$ evaluated against ground truth. Unsupervised learning operates strictly on unlabeled data $x$, discovering inherent natural structures, groupings (clustering), or reduced coordinate spaces (PCA) without external supervisory feedback.

- **What is Laplace smoothing, and why is it necessary in Naive Bayes classification?**: In Naive Bayes, if a specific feature value never appears alongside a class in training data, its conditional probability estimate is zero ($0$). Because Naive Bayes multiplies feature probabilities together, a single zero wipes out the entire product; Laplace smoothing adds $1$ to every numerator and $k$ to denominators to prevent probability annihilation.

- **What are support vectors in Support Vector Machines?**: Support vectors are the critical training data points that lie directly on the margin boundary hyperplanes $w^T x + b = \pm 1$. They alone determine the orientation and position of the optimal separating hyperplane; all non-supporting training points can be removed from the dataset without altering the learned decision boundary.

- **Define the Within-Cluster Sum of Squares (WCSS) in K-means clustering.**: Within-Cluster Sum of Squares measures cluster cohesion by summing squared Euclidean distances from each data point to its assigned cluster centroid: $J = \sum_{j=1}^k \sum_{x_i \in C_j} \lVert x_i - \mu_j \rVert^2$. K-means iteratively updates assignments and centroids to minimize this non-negative objective.

- **What is the difference between bagging and boosting ensemble methods?**: Bagging (Bootstrap Aggregating) trains high-capacity models (deep trees) in parallel on bootstrap samples drawn with replacement and aggregates them via uniform voting to reduce variance. Boosting trains weak learners (stumps) sequentially, each model re-weighting or fitting residual errors of earlier models, primarily reducing bias.

- **How does Random Forest prevent individual decision trees from becoming highly correlated?**: Standard bagging trees remain correlated if dominant predictive features are repeatedly chosen for top splits across all bootstrap samples. Random Forest forces diversity by considering only a small random subset of $m \approx \sqrt{p}$ candidate features at every node split, decorrelating individual tree structures and shrinking ensemble variance.

- **What is the difference between Maximum A Posteriori (MAP) and Maximum Likelihood (ML) hypotheses?**: The MAP hypothesis maximizes posterior probability incorporating prior belief: $h_{MAP} = \arg\max P(D \mid h) P(h)$. The ML hypothesis ignores prior probability completely, selecting the hypothesis maximizing data likelihood alone: $h_{ML} = \arg\max P(D \mid h)$. They are identical when all hypotheses have equal uniform priors.

- **State the purpose of the Expectation-Maximization (EM) algorithm.**: The EM algorithm finds maximum likelihood parameter estimates in probabilistic models containing unobserved latent variables (such as Gaussian Mixture Models). It alternates an **E-step** (calculating expected values of hidden membership variables under current parameters) and an **M-step** (re-estimating parameters to maximize expected log-likelihood).

↑ top
