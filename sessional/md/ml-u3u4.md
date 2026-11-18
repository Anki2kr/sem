## Unit III Unsupervised Learning

Clustering with K-means and kernel K-means, dimensionality reduction with PCA and kernel PCA, matrix factorization and completion for recommender systems, and ensemble methods: voting, bagging, boosting and random forests.

### 3.1 Unsupervised learning and clustering

Teacher ne answer key nahi di, sirf data ka dher diya hai. Algorithm khud dekhta hai ki kaun se points ek jaise hain aur unhe groups mein rakhta hai. (bina answer key ke groups banana)

> **Definition: Clustering** (cluster analysis) is an unsupervised learning task that groups unlabelled data points so that points in the same group (a **cluster**) are more similar to each other than to points in other groups. Each cluster is given a **cluster-ID**.

| Point | Supervised learning | Unsupervised learning |
|---|---|---|
| Data | Input x and known output y (labelled) | Only input x (unlabelled) |
| Goal | Learn the mapping from x to y, predict y for new x | Find hidden structure or groups in x |
| Teacher | Yes, the labels supervise learning | No, the algorithm finds the pattern itself |
| Examples (class notes) | Linear regression, logistic regression | K-means clustering, PCA |

- **Unsupervised learning** cannot directly solve regression or classification, because there is no correct output to compare with.
- Its two main problem types in the notes are **clustering** and **association** (association is outside this unit).
- Clustering is the same kind of grouping a shop does: t-shirts in one section, trousers in another, without anyone labelling the racks in advance. (mall ka example)
- Clustering is useful for **data exploration** (understand the structure) and as a **preprocessing step** before a supervised learner, because unlabelled data is cheap and labels are costly.

#### Hard and soft clustering

- **Hard clustering**: each point belongs to exactly one cluster.
- **Soft clustering**: the output is a probability of the point belonging to each cluster (for example 0.7 to cluster A and 0.3 to cluster B). (fuzzy clustering bhi isi mein aata hai)

**Fig 3.1 Â· Types of clustering methods (hard vs soft, then the method families)**

Diagram labels: Clustering methods | Hard clustering | (one cluster per point) | Partitioning | K-means, PAM, CLARA | Hierarchical | Density-based | Distribution / model-based | Grid-based | Soft clustering | (probability per cluster) | Fuzzy clustering

Draw it: root box at the top, two children (Hard, Soft), five leaves under Hard and one under Soft.

#### Distance measures (used to decide "similar")

- **Euclidean** (straight line): $d = \sqrt{\sum_i (x_i - y_i)^2}$
- **Manhattan** (city block): $d = \sum_i |x_i - y_i|$
- **Minkowski**: $d = \left(\sum_i |x_i - y_i|^p\right)^{1/p}$; $p = 1$ gives Manhattan, $p = 2$ gives Euclidean.
- **Hamming** (for categorical data): count of positions where the two values differ.

> **Example** Â· $P = (1, 2, 3)$, $Q = (4, 2, 7)$; differences $(-3, 0, -4)$

> Euclidean: $\sqrt{9 + 0 + 16} = \sqrt{25}$

> Manhattan: $3 + 0 + 4$

> Minkowski with $p = 3$: $(27 + 0 + 64)^{1/3} = 91^{1/3}$

> Hamming: the values differ in 2 positions (1st and 3rd)

> Euclidean $= 5$, Manhattan $= 7$, Minkowski ($p=3$) $\approx 4.498$, Hamming $= 2$

#### Two approaches to a cluster

- **Compactness**: points lie close to the cluster centre. K-means uses this idea.
- **Connectivity**: points are linked through neighbours, even if the two ends of a chain are far apart.

**Fig 3.2 Â· What clustering does with unlabelled data**

Diagram labels: Unlabelled data | points only | cluster | Groups | each with a cluster-ID | use | Segments, labels, or input for a supervised model

Draw it: three boxes left to right, arrows labelled "cluster" and "use".

#### Applications (from the class notes)

- **Customer or market segmentation**: group customers by demographics and purchases, then design a strategy per group (customer relationship management).
- **Image segmentation** and **colour quantization**: a 24-bit image has $2^{24} = 16,777,216$ possible colours (the notes say "16 million"). A screen that shows only 256 colours ($2^{8}$) needs a palette of 256 cluster centres that looks close to the original.
- **Document grouping** by topic, **social network analysis**, and **anomaly detection** (points that fall in no large group).
- Recommendation: the notes mention Amazon and Netflix suggestions based on past behaviour.

> **Mnemonic** PHDMG for the family names: **P**artitioning, **H**ierarchical, **D**ensity, **M**odel-based, **G**rid.

> **Common mistake:** cluster-IDs are not class labels. Cluster 1 and cluster 2 are arbitrary names; nothing says cluster 1 means "good customers" until an expert checks the group.

> **Quick recall** Clustering = grouping unlabelled data by similarity; hard = one cluster per point, soft = probability per cluster; compactness (K-means) vs connectivity (linked neighbours).

### 3.2 K-means clustering

Har point ko uske sabse nazdeek wale centre ko de do, phir centre ko apne group ke average par le jao, aur repeat karo jab tak koi point group nahi badalta. (pehle baant, phir centre khiskao)

> **Definition: K-means** partitions $n$ points into $k$ clusters (k fixed in advance) by minimising the **within-cluster sum of squares** (WCSS): $J = \sum_{j=1}^{k} \sum_{x_i \in C_j} \lVert x_i - \mu_j \rVert^2$ where each cluster centre (centroid) is the mean of its members: $\mu_j = \frac{1}{|C_j|}\sum_{x_i \in C_j} x_i$

**Fig 3.3 Â· K-means flowchart (assign, average, repeat)**

Diagram labels: Start | Data points and the value of k | Pick k initial centres | Assign each point to its nearest centre (Euclidean) | Recompute each centre as the mean of its cluster | No: clusters are final | Stop

Draw it: oval, parallelogram, four process boxes, a diamond with two exits (yes back up to "assign", no down to stop), oval.

#### Algorithm (numbered, as in the notes)

1. Select k (the number of clusters).
2. Choose k starting centres at random (they can be k of the data points).
3. Assign each point to the closest centre using Euclidean distance $d = \sqrt{\sum (x_i - v_j)^2}$. The points near one centre form one cluster.
4. Recompute each centre as the mean of the points assigned to it.
5. Recompute the distances of all points to the new centres and reassign.
6. If no point changed cluster, stop; otherwise go to step 4 (the notes number this loop as steps 4-6).
- Every step lowers WCSS or leaves it the same, so the loop always stops; but it stops at a **local** optimum, not always the global best.
- **Other starting choices**: random data points; or the overall mean plus small random vectors; or split the first principal component into k equal ranges and use the group means.
- **k-means++**: choose the first centre at random; choose each next centre with probability proportional to its squared distance from the nearest centre already chosen, so the starts are spread out.

#### Worked example: the class-notes numerical (k = 2)

Data (two features): x1 = 1, 2, 2, 3, 4, 5 and x2 = 1, 1, 3, 2, 3, 5. Initial centres $v_1 = (2, 1)$ and $v_2 = (2, 3)$. Distances are rounded to 3 decimals.

> **Pass 1** Â· distances from the initial centres

| Point | d to $v_1 = (2,1)$ | d to $v_2 = (2,3)$ | Assigned |
|---|---|---|---|
| x1 (1,1) | 1.000 | 2.236 | $v_1$ |
| x2 (2,1) | 0.000 | 2.000 | $v_1$ |
| x3 (2,3) | 2.000 | 0.000 | $v_2$ |
| x4 (3,2) | 1.414 | 1.414 | $v_1$ (tie, put in $v_1$) |
| x5 (4,3) | 2.828 | 2.000 | $v_2$ |
| x6 (5,5) | 5.000 | 3.606 | $v_2$ |

> Cluster 1 = {x1, x2, x4}: $v_1 = \left(\frac{1+2+3}{3}, \frac{1+1+2}{3}\right) = (2.00, 1.33)$

> Cluster 2 = {x3, x5, x6}: $v_2 = \left(\frac{2+4+5}{3}, \frac{3+3+5}{3}\right) = (3.67, 3.67)$

> **Pass 2** Â· centres $(2.00, 1.33)$ and $(3.67, 3.67)$

| Point | d to $v_1$ | d to $v_2$ | Assigned |
|---|---|---|---|
| x1 (1,1) | 1.054 | 3.771 | $v_1$ |
| x2 (2,1) | 0.333 | 3.145 | $v_1$ |
| x3 (2,3) | 1.667 | 1.795 | $v_1$ (moved from $v_2$) |
| x4 (3,2) | 1.202 | 1.795 | $v_1$ |
| x5 (4,3) | 2.603 | 0.745 | $v_2$ |
| x6 (5,5) | 4.738 | 1.886 | $v_2$ |

> Cluster 1 = {x1, x2, x3, x4}: $v_1 = \left(\frac{1+2+2+3}{4}, \frac{1+1+3+2}{4}\right) = (2.00, 1.75)$

> Cluster 2 = {x5, x6}: $v_2 = \left(\frac{4+5}{2}, \frac{3+5}{2}\right) = (4.50, 4.00)$

> **Pass 3** Â· centres $(2.00, 1.75)$ and $(4.50, 4.00)$

| Point | d to $v_1$ | d to $v_2$ | Assigned |
|---|---|---|---|
| x1 (1,1) | 1.250 | 4.610 | $v_1$ |
| x2 (2,1) | 0.750 | 3.905 | $v_1$ |
| x3 (2,3) | 1.250 | 2.693 | $v_1$ |
| x4 (3,2) | 1.031 | 2.500 | $v_1$ |
| x5 (4,3) | 2.358 | 1.118 | $v_2$ |
| x6 (5,5) | 4.423 | 1.118 | $v_2$ |

> No point changed cluster, so the algorithm stops. Final: C1 = {(1,1), (2,1), (2,3), (3,2)} with centre (2.00, 1.75); C2 = {(4,3), (5,5)} with centre (4.50, 4.00).

**Fig 3.4 Â· Final clusters of the class-notes data (k = 2), with computed centres**

Diagram labels: x1 | x2 | 1 | 2 | 3 | 4 | 5 | v1 (2, 1.75) | v2 (4.5, 4) | dot = cluster 1, square = cluster 2 | ring = centroid

Draw it: axes 0 to 6 on both, four dots for cluster 1 at (1,1), (2,1), (2,3), (3,2), squares for (4,3) and (5,5), a ring at (2, 1.75) and (4.5, 4).

> **Common mistake (errors in the class notes' worked example):**

- Step 6 prints $v_1 = \frac{1}{4}(x_1+x_2+x_3+x_4) = (2.00, 1.33)$. The correct centre is $(2.00, 1.75)$: the y-sum of x1 to x4 is 7, so the mean is $7/4 = 1.75$ (4/3 is the 3-point mean from pass 1).
- Step 6 also prints $v_2 = \frac{1}{2}(x_5+x_6) = (3.67, 3.67)$. With only x5 = (4,3) and x6 = (5,5) the centre is $(4.50, 4.00)$.
- Step 8 prints $v_2 = (4.00, 4.50)$. The correct centre is $(4.50, 4.00)$: x-mean $4.5$, y-mean $4.0$.
- The final conclusion prints $v_2 = (2.00, 4.75)$. Correct: $(4.50, 4.00)$.
- The distance-table headings in the pass-2 table say distances from $(2,1)$ and $(2,3)$, but the values were computed from the updated centres $(2.00, 1.33)$ and $(3.67, 3.67)$. The pass-3 headings have the same problem: they show $(2,1)$ and $(2,3)$ while the numbers use $(2.00, 1.75)$ and $(4.50, 4.00)$.
- "Figure??" and "c1 = 2" (should be c2 = 2) are typos.
- These errors change the printed centres only. Cluster membership is the same with the correct centres, so the final partition stands.

#### Measuring the result: WCSS

- Cluster 1: $1.5625 + 0.5625 + 1.5625 + 1.0625 = 4.75$
- Cluster 2: $1.25 + 1.25 = 2.50$
- **Total WCSS** $= 7.25$ for k = 2.

#### Choosing k: the elbow method

Run k-means for several values of k, record WCSS, and plot it. WCSS always falls as k rises (with k equal to the number of points it becomes 0), so look for the point where the curve bends sharply, the "elbow". For this small data set, the best WCSS over all runs (started from every choice of k points) is:

| k | Best WCSS | Drop from previous k |
|---|---|---|
| 1 | 22.33 | - |
| 2 | 7.25 | 15.08 |
| 3 | 3.17 | 4.08 |
| 4 | 1.50 | 1.67 |

**Fig 3.5 Â· Elbow plot: WCSS against k for the class-notes data**

Diagram labels: WCSS | k | 22.33 | 1 | 7.25 | 2 | 3.17 | 3 | 1.50 | 4 | elbow: bend after k = 2

Draw it: axes, four points at k = 1 to 4, join them with lines, mark the sharp bend at k = 2.

- The sharpest bend is at **k = 2**, where the drop falls from 15.08 to 4.08.
- Other ways to choose k (class notes): the application may fix it (colour quantization needs 256); a PCA 2-D plot may show the groups; set a maximum allowed distance (incremental approach); check the groups by hand with an expert; or look for the elbow in the reconstruction error or log-likelihood.

#### Class important question 9 (notes p.23): 1-D data, m1 = 2, m2 = 4

Data {2, 4, 10, 12, 3, 20, 30, 11, 25}, Euclidean distance (for 1-D, $|x - m|$).

> **Tie rule used:** if a point is equally far from two centres, keep it in the first (lower-numbered) cluster. This matters only for x = 3 in iteration 1.

> **Iteration 1**, centres m1 = 2, m2 = 4

| Point x | \|x - m1\| | \|x - m2\| | Cluster |
|---|---|---|---|
| 2 | 0 | 2 | 1 |
| 4 | 2 | 0 | 2 |
| 10 | 8 | 6 | 2 |
| 12 | 10 | 8 | 2 |
| 3 | 1 | 1 | 1 (tie rule) |
| 20 | 18 | 16 | 2 |
| 30 | 28 | 26 | 2 |
| 11 | 9 | 7 | 2 |
| 25 | 23 | 21 | 2 |

> Cluster 1 = {2, 3}, mean 2.5. Cluster 2 = {4, 10, 11, 12, 20, 25, 30}, mean 112/7 = 16. New means 2.5 and 16.

> **Iteration 2**, centres 2.5 and 16

| Point x | \|x - m1\| | \|x - m2\| | Cluster |
|---|---|---|---|
| 2 | 0.5 | 14 | 1 |
| 4 | 1.5 | 12 | 1 |
| 10 | 7.5 | 6 | 2 |
| 12 | 9.5 | 4 | 2 |
| 3 | 0.5 | 13 | 1 |
| 20 | 17.5 | 4 | 2 |
| 30 | 27.5 | 14 | 2 |
| 11 | 8.5 | 5 | 2 |
| 25 | 22.5 | 9 | 2 |

> Cluster 1 = {2, 3, 4}, mean 3. Cluster 2 = {10, 11, 12, 20, 25, 30}, mean 108/6 = 18. New means 3 and 18.

> **Iteration 3**, centres 3 and 18

| Point x | \|x - m1\| | \|x - m2\| | Cluster |
|---|---|---|---|
| 2 | 1 | 16 | 1 |
| 4 | 1 | 14 | 1 |
| 10 | 7 | 8 | 1 |
| 12 | 9 | 6 | 2 |
| 3 | 0 | 15 | 1 |
| 20 | 17 | 2 | 2 |
| 30 | 27 | 12 | 2 |
| 11 | 8 | 7 | 2 |
| 25 | 22 | 7 | 2 |

> Cluster 1 = {2, 3, 4, 10}, mean 19/4 = 4.75. Cluster 2 = {11, 12, 20, 25, 30}, mean 98/5 = 19.6. New means 4.75 and 19.6.

> **Iteration 4**, centres 4.75 and 19.6

| Point x | \|x - m1\| | \|x - m2\| | Cluster |
|---|---|---|---|
| 2 | 2.75 | 17.6 | 1 |
| 4 | 0.75 | 15.6 | 1 |
| 10 | 5.25 | 9.6 | 1 |
| 12 | 7.25 | 7.6 | 1 |
| 3 | 1.75 | 16.6 | 1 |
| 20 | 15.25 | 0.4 | 2 |
| 30 | 25.25 | 10.4 | 2 |
| 11 | 6.25 | 8.6 | 1 |
| 25 | 20.25 | 5.4 | 2 |

> Cluster 1 = {2, 3, 4, 10, 11, 12}, mean 42/6 = 7. Cluster 2 = {20, 25, 30}, mean 75/3 = 25. New means 7 and 25.

> **Iteration 5**, centres 7 and 25: every point gives the same cluster as in iteration 4 (for example x = 11: |11 - 7| = 4 against |11 - 25| = 14, cluster 1). No point changes, so stop.

> Final: cluster 1 = {2, 3, 4, 10, 11, 12} with mean 7; cluster 2 = {20, 25, 30} with mean 25. WCSS = (25+16+9+9+16+25) + (25+0+25) = 100 + 50 = 150.

#### Complexity, advantages, limitations

- **Cost**: about $n \times k \times d$ distance computations per iteration (n points, k clusters, d features); the number of iterations is usually small.
- **Advantages**: simple, fast, easy to understand and to implement.
- **Needs k** in advance; the final clusters depend on the starting centres (local optimum).
- **Outliers** pull the mean; a robust variant is k-medoids (PAM, named in the notes), which uses real data points as centres.
- **Shape**: it works well only for round (spherical) clusters of similar size. It cannot find rings or curved groups, which motivates kernel k-means (topic 3.3).
- **Data type**: needs numeric features; categorical data needs another method.

> **Application** Â· colour quantization or compression: keep the k centres (the code-book) and store only one index per pixel or block, so the image needs much less storage. This lossy method is called vector quantization in the notes.

> **Mnemonic** AAR: **A**ssign each point to the nearest centre, **A**verage to get new centres, **R**epeat until nobody moves.

> **Quick recall** K-means minimises WCSS by alternating assign and average; choose k with the elbow; it fails on non-round clusters and depends on the starting centres.

### 3.3 Kernel K-means

Do ring ek ke andar ek, k-means ko dikhao: woh ek seedhi line se cut karega aur dono rings mix ho jaayengi. Kernel k-means data ko ek nayi jagah mein le jaata hai jahan rings alag ho jaate hain. (seedhi line se rings nahi kaat sakte)

> **Definition: Kernel K-means** is K-means carried out in a **feature space** $\phi(x)$ that is reached through a **kernel function** $K(x,z) = \phi(x) \cdot \phi(z)$. The feature map $\phi$ is never computed directly; only kernel values are used.

**Fig 3.6 Â· Two concentric rings: a straight-line split (plain K-means) mixes them**

Diagram labels: inner ring (dots) and outer ring (squares)

Draw it: two concentric circles, 8 dots on the inner circle and 8 squares on the outer one; a straight line through the centre to show the wrong split.

#### Why plain K-means fails here

- K-means assigns each point to the nearest mean, so each boundary between clusters is a straight line (it cuts the plane into convex cells).
- K-means works well only for **spherical** clusters of similar size. Rings, moons and spirals break it.
- The fix is to change the geometry: map the points into a space where the groups become round and separable, but do it without computing that map.

#### The kernel trick

- A **kernel** $K(x,z)$ returns the dot product of two points after the feature map: $K(x,z) = \phi(x) \cdot \phi(z)$.
- Kernels from Unit II: polynomial $K(x,z) = (x \cdot z + c)^d$, and Gaussian (RBF) $K(x,z) = e^{-\gamma \lVert x - z \rVert^2}$.
- Because only kernel values are needed, the feature space can even be infinite-dimensional (the RBF case).

**Fig 3.7 Â· Kernel K-means idea: move the points to a space where the groups separate, then cluster there**

Diagram labels: Input space | rings, not separable by a line | feature map Ï† (implicit) | Feature space | groups become separable | k-means in feature space | Clusters

Draw it: five boxes left to right, the middle one highlighted, the arrow label "feature map" in brackets.

#### The distance in feature space (class notes)

For point $x$ and cluster $C_j$, the squared distance to the cluster mean in feature space needs kernel values only:

> $\lVert \phi(x) - \mu_j^{\phi} \rVert^2 = K(x,x) - \frac{2}{|C_j|}\sum_{x_i \in C_j} K(x, x_i) + \frac{1}{|C_j|^2}\sum_{x_i \in C_j}\sum_{x_l \in C_j} K(x_i, x_l)$

- The first term depends only on $x$, so it does not change the choice of cluster; the other two terms come from the kernel matrix.
- In words: similarity of $x$ to the members, minus the average similarity inside the cluster, plus a constant.

#### Algorithm

1. Randomly initialise the $c$ clusters (the notes say "initialise c cluster centres"; in feature space the centres are implicit, so the start is a random partition).
2. Compute the distance of every point to every cluster with the formula above.
3. Assign each point to the nearest cluster.
4. Repeat steps 2 and 3 until no point changes cluster.

#### Worked example: distance of one point to two small clusters

One-dimensional points, RBF kernel with $\gamma = 0.5$, so $K(a,b) = e^{-0.5(a-b)^2}$ (values rounded to 4 decimals). Cluster A = {0, 1}, cluster B = {4, 5}, query point $x = 2$.

> **Example**

> Kernel values: $K(x,x) = 1$; $K(2,0) = 0.1353$, $K(2,1) = 0.6065$, $K(2,4) = 0.1353$, $K(2,5) = 0.0111$; inside cluster $K(0,1) = K(4,5) = 0.6065$.

| Cluster | $K(x,x)$ | $\frac{2}{\|C\|}\sum K(x,x_i)$ | $\frac{1}{\|C\|^2}\sum\sum K(x_i,x_l)$ | Squared feature distance |
|---|---|---|---|---|
| A = {0, 1} | 1 | $1 \times 0.7419 = 0.7419$ | $(1 + 1 + 2 \times 0.6065)/4 = 0.8033$ | $1 - 0.7419 + 0.8033 = 1.0614$ |
| B = {4, 5} | 1 | $1 \times 0.1464 = 0.1464$ | $0.8033$ (same as A) | $1 - 0.1464 + 0.8033 = 1.6569$ on rounded terms (exact value 1.6568) |

> $1.0614 < 1.6568$, so the query point goes to cluster A. Plain Euclidean distance would agree here, so the example shows the arithmetic, not a case where the kernel changes the answer.

#### Kernel K-means vs K-means

| Point | K-means | Kernel K-means |
|---|---|---|
| Space | Original input space | Feature space, reached through a kernel |
| Cluster shape | Round / convex (straight boundaries) | Depends on the kernel: can separate rings |
| Centre | Explicit mean vector | Implicit: never computed, only distances |
| Input | Feature vectors | An n x n kernel (similarity) matrix |
| Cost | About $n \times k \times d$ per pass | About $n^2$ per pass (kernel matrix), plus memory for it |
| Starts | Random centres | Random partition |

- **Choice of kernel** decides the shape found; an RBF width $\gamma$ that is too large makes every point look far from every other, so clusters break up. Tune it on the data.
- The kernel matrix needs $n^2$ memory, so kernel k-means is slow for very large $n$ (the scalability theme of Unit IV).

> **Common mistake:** kernel K-means does not compute the cluster centres in feature space. It only needs the distances, and those come from kernel values alone.

> **Quick recall** Kernel K-means = K-means in feature space via a kernel; distance to a cluster = K(x,x) minus twice the average similarity to members plus the average similarity inside the cluster.

### 3.4 Dimensionality reduction

Ek table mein 100 columns hain, par model ko shayad 10 hi kaafi hain. Ya toh 10 achhe columns chuno, ya 100 ko mila kar 10 naye columns bana do. (kam columns, utna hi kaam)

> **Definition: Dimensionality reduction** is the process of reducing the number of variables under consideration by obtaining a smaller set of principal variables. It is done either by **feature selection** (keep k of the n original features) or by **feature extraction** (build k new features from the n original ones).

#### The curse of dimensionality

- As the number of dimensions grows, data becomes sparse and the distances between random points become almost equal. The class notes show this with 200 random points: the ratio of the standard deviation to the mean of the pairwise distances falls as the dimension rises.
- Distance-based methods (K-means, KNN) then cannot tell near points from far points well. This is the **curse of dimensionality**.

> **Example** Â· fraction of the cube $[-1,1]^d$ that lies inside the unit ball. $V_d = \dfrac{\pi^{d/2}}{\Gamma(d/2+1)}$ and the fraction is $V_d / 2^d$.

> $d = 2$: $\pi / 4 = 0.7854$ (78.54 %)

> $d = 3$: $4.1888 / 8 = 0.5236$ (52.36 %)

> $d = 4$: $4.9348 / 16 = 0.3084$ (30.84 %)

> $d = 10$: $2.5502 / 1024 = 0.00249$ (0.25 %)

> In 10 dimensions almost all of the cube's volume lies in its corners, far from the centre. Points in high dimensions are mostly "far" from each other.

#### Why reduce the dimension (class notes)

- **Complexity**: the time and space needed by most learners depend on the number of inputs d, and so does the inference time at test time.
- **Cost**: an input that is not needed is still expensive to measure and store.
- **Robustness**: simpler models have less variance and vary less with noise, outliers or the particular sample, so they work better on small data sets.
- **Fewer examples and less overfitting**: fewer features improve generalisation and need fewer training examples.
- **Speed**: shorter training times and less memory.
- **Understanding**: when data is explained by fewer features, the process behind it is easier to see.
- **Visualisation**: data that fits in 2 or 3 dimensions can be plotted to spot structure and outliers.

#### Measures of error (class notes)

- Regression: $\mathrm{MSE} = \frac{1}{n}\sum_{i=1}^{n}(y_i - \hat{y}_i)^2$ (RMSE is its square root).
- Classification: $\text{misclassification rate} = \dfrac{\text{no. of misclassified examples}}{\text{total no. of examples}}$.

**Fig 3.8 Â· Two ways to reduce dimensions; the notes name forward, backward, PCA and LDA**

Diagram labels: Dimensionality reduction | Feature selection | keep k of n original features | Forward selection | Backward selection | Filter / wrapper / embedded | Feature extraction | k new features from n | PCA (unsupervised, linear) | LDA (supervised, linear) | Kernel PCA, autoencoders (non-linear)

Draw it: root box, two children (selection, extraction), three leaves under selection, three under extraction.

#### Feature selection: subset selection

- Premise: the data has features that are **redundant** or **irrelevant**, and they can be removed without losing much information.
- Four reasons to do it (notes): simpler models that are easier to interpret, shorter training times, avoiding the curse of dimensionality, and better generalisation by reducing overfitting.
- **Forward selection** (greedy): start with no features and add the feature that lowers the validation error most, one at a time.
1. Start with $F_0 = \varnothing$ and $E(F_0) = \infty$.

For $i = 0, 1, \ldots$, repeat until $E(F_{i+1}) \ge E(F_i)$:

  1. for every unused input $x_j$, train with inputs $F_i \cup \{x_j\}$ and measure the error $E$ on a validation set;
  2. choose $m = \arg\min_j E(F_i \cup \{x_j\})$;
  3. set $F_{i+1} = F_i \cup \{x_m\}$.
3. Output $F_i$ as the best subset.

**Fig 3.9 Â· Forward selection flowchart (notes' procedure)**

Diagram labels: Start | F = empty set, E = infinity | Add the feature with the least error to F | Does the error still fall? | Output F (yes: go back to the try box) | Stop

Draw it: oval, process box, process box, highlighted box, diamond with a loop back, parallelogram output, oval.

- The procedure may stop earlier if the drop in error is smaller than a threshold set by the application.
- **Cost** (notes): going from n features to k needs $n + (n-1) + \cdots + (n-k)$ trainings, which is $O(n^2)$. For n = 4 and k = 2 this is $4 + 3 + 2 = 9$ trainings.
- **Backward selection**: start with all n features and at each step remove the feature whose removal causes the least error, $m = \arg\min_j E(F_i - \{x_j\})$, stopping when the error stops falling.

**Fig 3.10 Â· Backward selection flowchart (notes' procedure)**

Diagram labels: Start | F = all n features | Remove the feature whose removal causes the least error | Does the error still fall? | Output F (yes: go back to the try box) | Stop

Draw it: the same shape as Fig 3.9 but the first box says "all n features" and the middle box says "remove".

- **Filter, wrapper, embedded**: a filter scores each feature without training the model; a wrapper trains the model on candidate subsets (forward and backward are wrappers); an embedded method selects features while the model is trained (for example L1-regularised regression).

#### Feature extraction

- New features are combinations of the original ones, so information is kept in fewer axes but the axes lose their original meaning.
- **PCA**: linear, unsupervised; new axes of maximum variance (topic 3.5).
- **LDA** (Linear Discriminant Analysis): linear, supervised; uses the labels to separate the classes. The notes say PCA and LDA are "unsupervised and supervised respectively".
- **Kernel PCA** (topic 3.6) and **autoencoders** (neural networks): non-linear extraction.

| Point | Feature selection | Feature extraction |
|---|---|---|
| Output | A subset of the original features | New features, each a combination of the originals |
| Meaning of a feature | Kept exactly, easy to explain | A new axis mixing several inputs, harder to explain |
| What is lost | Whole dropped features | Directions with small variance (PCA) or the non-kept part |
| Uses labels? | Wrappers do (through the error); filters may not | PCA no; LDA yes |
| Examples | Forward, backward | PCA, LDA, kernel PCA |

> **Mnemonic** SSCO for why reduce in feature selection: **S**impler models, **S**horter training, **C**urse of dimensionality avoided, **O**verfitting reduced.

> **Common mistake:** PCA is *unsupervised*; it never looks at the labels y. Forward selection is greedy: it can miss the best subset because a feature that looks weak alone may be strong with another one. The notes' cost formula has a typo: "n + (n - l)" should read n + (n - 1).

> **Quick recall** Dimensionality reduction = fewer variables: select (keep original features, forward or backward) or extract (new combinations, PCA or LDA); the curse of dimensionality is why it helps.

### 3.5 Principal Component Analysis (PCA)

Data 10 dimensions mein ho sakta hai, par uska zyada tar "phailaav" 2 ya 3 seedhi directions mein hota hai. PCA woh directions dhoondhta hai, aur axes ko unpar ghuma deta hai. (axes ghumao, phailaav pakdo)

> **Definition: Principal Component Analysis** is an orthogonal (rotation-like) transformation that converts possibly correlated variables into a set of linearly uncorrelated variables called **principal components** (PCs). **PC1** has the largest possible variance; each next PC has the largest variance possible among directions perpendicular to the earlier ones.

#### Idea in plain words

- Rotate the axes of the p-variable space to new axes (PCs) that are ordered by variance: PC1 captures the most information, PC2 the next most, and so on.
- PCs are **orthogonal**, so their correlation is zero. Keeping only the first p PCs gives a p-dimensional view of the data.
- Class slides (quoted): PC1 variance 9.88, PC2 variance 3.03, zero correlation between them. The slide's original variances were V1 = 6.67 and V2 = 6.24; their sum, 12.91, equals 9.88 + 3.03, so rotating the axes keeps the total variance.

**Fig 3.11 Â· The four points of the numerical below, with the mean and the two PC directions through it**

Diagram labels: X1 | X2 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | PC1 | PC2 | (4,11) | (8,4) | (13,5) | (7,14) | mean

Draw it: axes 0 to 14 (X1) and 0 to 16 (X2); four dots; the mean in the middle; a solid line through the mean going down-right (PC1) and a dashed line going up-right (PC2), perpendicular to it.

#### Eigenvalues and eigenvectors in plain words

- An **eigenvector** is a special direction: when the matrix acts on it, it keeps its direction and is only stretched or squished. Class slides: "coefficients of the PC" (a PC is a line, and a line needs coefficients).
- The **eigenvalue** is the stretch factor. For a covariance matrix it is the **variance along that eigenvector**, so the largest eigenvalue belongs to PC1.
- The slides say eigenvalues are "% variation explained"; strictly, $\lambda_i$ is an amount of variance, and the percentage is $\lambda_i / \sum_j \lambda_j$.

#### Steps (numbered; slides and notes combined)

1. **Standardise** if the variables have different units or spreads (slides: changing one variable from km to cm multiplies its variance and it can dominate PC1). Here all values are in one unit, so this step is skipped.
2. Compute the means and the covariance matrix S (divisor $N - 1$).
3. Solve $\det(S - \lambda I) = 0$ for the eigenvalues $\lambda$.
4. For each $\lambda$, solve $(S - \lambda I)u = 0$ for $u$, then normalise: $e = u / \lVert u \rVert$.
5. Sort the eigenvalues from largest to smallest; the unit eigenvector of the largest is PC1.
6. Choose p by the explained variance $\lambda_i / \sum_j \lambda_j$ (the slides mention keeping, for example, 70 % of the total variance; no fixed rule exists).
7. Build F with the p eigenvectors as rows and compute $X_{new} = F\,(X - \bar{X})$: each column is one example in p dimensions.

**Fig 3.12 Â· PCA steps as a flowchart**

Diagram labels: Start | Data matrix X (N examples, n features) | Standardise if units differ; compute means | Covariance matrix S (divisor N minus 1) | Eigenvalues from det(S minus lambda I) = 0 | Eigenvectors, normalised; sort by eigenvalue | Enough variance kept? (no: keep one more PC) | Project: X_new = F times (X minus mean) | Stop

Draw it: oval, parallelogram, four process boxes, a diamond (no exit goes back up to the eigenvector box), highlighted projection box, oval.

#### Full numerical (class notes): four points, reduce 2-D to 1-D

| Example | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| X1 | 4 | 8 | 13 | 7 |
| X2 | 11 | 4 | 5 | 14 |

> **Example** Â· values rounded to 4 decimals

> **Step 2, means:** $\bar{X}_1 = \frac{4+8+13+7}{4} = 8$, $\bar{X}_2 = \frac{11+4+5+14}{4} = 8.5$.

> **Deviations:** $X_1 - 8 = (-4, 0, 5, -1)$ and $X_2 - 8.5 = (2.5, -4.5, -3.5, 5.5)$.

> **Step 2, covariance** (divisor $N-1 = 3$): $\mathrm{Cov}(X_1,X_1) = \frac{16+0+25+1}{3} = 14$; $\mathrm{Cov}(X_1,X_2) = \frac{-10+0-17.5-5.5}{3} = -11$; $\mathrm{Cov}(X_2,X_2) = \frac{6.25+20.25+12.25+30.25}{3} = 23$. $S = \begin{bmatrix} 14 & -11 \\ -11 & 23 \end{bmatrix}$

> **Step 3, eigenvalues:** $\det(S - \lambda I) = (14-\lambda)(23-\lambda) - 121 = \lambda^2 - 37\lambda + 201 = 0$, so $\lambda = \frac{37 \pm \sqrt{565}}{2}$, giving $\lambda_1 = 30.3849$ and $\lambda_2 = 6.6151$.

> **Step 4, eigenvector of $\lambda_1$:** the first row gives $(14-\lambda_1)u_1 - 11u_2 = 0$, so $u = (11,\ 14-\lambda_1) = (11,\ -16.3849)$. Length $\lVert u \rVert = \sqrt{121 + 268.46} = 19.7348$. $e_1 = \begin{bmatrix} 0.5574 \\ -0.8303 \end{bmatrix}, \qquad e_2 = \begin{bmatrix} 0.8303 \\ 0.5574 \end{bmatrix}$ (e2 is perpendicular to e1; its sign is a free choice.)

> **Step 6, explained variance:** PC1 $= \dfrac{30.3849}{37} = 82.12\,\%$; PC2 $= \dfrac{6.6151}{37} = 17.88\,\%$. PC1 alone is above the 70 % example in the slides, so keep p = 1.

> **Step 7, PC1 scores** $e_1^T(x - \bar{x})$ for each example: first example $0.5574(4-8) - 0.8303(11-8.5) = -4.3054$ with the rounded $e_1$; using the unrounded eigenvector gives $-4.3052$, which is the value in the table:

|  | Ex 1 (4,11) | Ex 2 (8,4) | Ex 3 (13,5) | Ex 4 (7,14) |
|---|---|---|---|---|
| PC1 score | -4.3052 | 3.7361 | 5.6928 | -5.1238 |

> **Check:** the sum of squares of the four PC1 scores is 91.15, and $91.15 / 3 = 30.38 \approx \lambda_1 = 30.3849$ (divisor $N - 1 = 3$).

> **One-point reconstruction** from PC1 only: $\bar{x} + (-4.3052)\,e_1 = (5.60, 12.07)$, against the original $(4, 11)$. The loss is the PC2 part that was dropped.

> Reduced data: the four points become the single numbers -4.3052, 3.7361, 5.6928, -5.1238 on the PC1 axis.

**Fig 3.13 Â· Scree plot of the numerical: bar height is the eigenvalue, the label gives the share of total variance**

Diagram labels: 30.38 | 82.1 % | PC1 | 6.62 | 17.9 % | PC2 | eigenvalue (variance) per PC

Draw it: a baseline, two bars (the first one about 4.6 times taller than the second), a label above each with its eigenvalue and percentage.

#### Advantages and limitations

| Advantages | Limitations |
|---|---|
| Removes correlation between features (multicollinearity) | Linear only: curved structure is missed (topic 3.6) |
| Reduces storage and training cost; can suppress noise in low-variance directions | Components are mixtures of the originals, hard to interpret |
| Gives a 2-D or 3-D picture of high-dimensional data | Scale-dependent: standardise first |
| Simple eigen-computation, no labels needed | Unsupervised: highest variance is not always the most useful direction for a classifier; no fixed rule for how many PCs (slides) |

> **Mnemonic** SCESP for the steps: **S**tandardise, **C**ovariance, **E**igen (values, then vectors), **S**ort, **P**roject.

> **Common mistake:** the notes' graphical illustration measures spread by *range*, and the notes themselves warn that real PCA uses *variance* (the first PC is the direction of maximum variance). Also: the notes' covariance uses divisor $N-1$; the footnote's alternative divisor N gives the same eigenvectors with eigenvalues scaled by $(N-1)/N$.

> **Quick recall** PCA rotates the axes to directions of maximum variance; eigenvalues are variances, eigenvectors are the PCs; keep the PCs with the largest share of variance and project.

### 3.6 Kernel PCA

Agar data ek curve ya ring ki shakal mein hai, toh koi bhi seedhi axis use achhi tarah summarise nahi karegi. Kernel PCA PCA ko feature space mein chalata hai, jahan wahi curve seedha ho sakta hai. (curve ko seedha karke PCA)

> **Definition: Kernel PCA** is PCA carried out in a feature space $\phi(x)$, reached through a kernel $K(x,z) = \phi(x) \cdot \phi(z)$, so that it can extract **non-linear** principal components. It uses only the $n \times n$ kernel matrix (SchÃ¶lkopf, Smola and MÃ¼ller, 1998).

#### Why PCA is not enough

- PCA finds straight axes. If the data lies on a curve or ring, the variance is spread along a bent path, and no straight axis captures it well.
- Kernel PCA uses the kernel trick (topic 3.3): the feature map $\phi$ is never computed, only kernel values.

#### Kernels (from Unit II)

- Linear: $K(x,z) = x \cdot z$ (gives back ordinary PCA).
- Polynomial: $K(x,z) = (x \cdot z + c)^d$.
- Gaussian (RBF): $K(x,z) = e^{-\gamma \lVert x - z \rVert^2}$; $\gamma$ controls the width.

**Fig 3.14 Â· The three kernels of Unit II and what each gives Kernel PCA**

Diagram labels: Kernel choice | Linear | gives ordinary PCA | Polynomial | (xÂ·z + c)^d | RBF / Gaussian | e^(âˆ’Î³â€–xâˆ’zâ€–Â²)

Draw it: one root box, three leaves; write the formula under each leaf name.

#### Steps

1. **Kernel matrix**: compute $K_{ij} = K(x_i, x_j)$ for all pairs (an $n \times n$ matrix).
2. **Centre** the kernel matrix (centres the features in feature space): $\tilde{K} = K - 1_n K - K 1_n + 1_n K 1_n$ where $1_n$ is the $n \times n$ matrix with every entry $1/n$.
3. **Eigen**: solve $\tilde{K} \alpha = \lambda \alpha$; sort the eigenvalues from largest to smallest.
4. **Normalise**: scale each eigenvector so that $\lambda_k (\alpha_k \cdot \alpha_k) = 1$, i.e. $\alpha_k \leftarrow \alpha_k / \sqrt{\lambda_k}$ (unit length of the feature-space axis).
5. **Project**: the k-th component of a point $x$ is $y_k(x) = \sum_{i=1}^{n} \alpha_{ki}\, \tilde{K}(x_i, x)$ where $\tilde{K}(x_i, x)$ is the centred kernel between a training point and the new point.

**Fig 3.15 Â· Kernel PCA steps as a flowchart**

Diagram labels: Start | Data points and a kernel K | Kernel matrix K (n by n) | Centre it: K-tilde | Eigen-decompose K-tilde; sort eigenvalues | Project: y_k(x) = sum of alpha times centred kernel | Stop

Draw it: oval, parallelogram, five process boxes (the highlighted one last), oval.

#### Worked example: three points, RBF kernel

Points $x = 0, 1, 2$ (one feature), RBF kernel with $\gamma = 0.5$, so $K(a,b) = e^{-0.5(a-b)^2}$. Values rounded to 4 decimals.

> **Example**

> **Step 1, kernel matrix:** $K = \begin{bmatrix} 1 & 0.6065 & 0.1353 \\ 0.6065 & 1 & 0.6065 \\ 0.1353 & 0.6065 & 1 \end{bmatrix}$

> **Step 2, centred matrix** (every row and column sums to 0): $\tilde{K} = \begin{bmatrix} 0.4717 & -0.0788 & -0.3929 \\ -0.0788 & 0.1576 & -0.0788 \\ -0.3929 & -0.0788 & 0.4717 \end{bmatrix}$

> **Step 3, eigenvalues:** $\lambda_1 = 0.8647$, $\lambda_2 = 0.2364$, $\lambda_3 = 0$. The third is 0 because centring removes one direction, so at most $n - 1 = 2$ components are non-zero. Check: the sum of eigenvalues $1.1011$ equals the trace of $\tilde{K}$.

> **Step 3-4, first component:** unit eigenvector $u_1 = (0.7071, 0, -0.7071)$; $\alpha_1 = u_1 / \sqrt{0.8647} = (0.7604, 0, -0.7604)$.

> **Step 5, training scores** $\tilde{K}\alpha_1 = \sqrt{\lambda_1}\, u_1 = (0.6575,\ 0,\ -0.6575)$: the first kernel component puts $x = 0$ and $x = 2$ at opposite ends and $x = 1$ at zero.

> **Second component:** $u_2 = (-0.4082, 0.8165, -0.4082)$; $\alpha_2 = (-0.8396, 1.6793, -0.8396)$; training scores $(-0.1985, 0.3970, -0.1985)$.

> Share of the two non-zero eigenvalues: first component $78.53\,\%$, second $21.47\,\%$.

#### PCA vs kernel PCA

| Point | PCA | Kernel PCA |
|---|---|---|
| Works on | $d \times d$ covariance matrix | $n \times n$ centred kernel matrix |
| Shape found | Straight axes only | Curved structure, depending on the kernel |
| Components | Explicit weight vectors $e$ on the features | Implicit: weights $\alpha$ on the training points |
| Cost | Eigen-decomposition of $d \times d$; cheap when d is small | Eigen-decomposition of $n \times n$; expensive when n is large |
| New point | One dot product with $e$ | Kernel values against all n training points |
| Interpretation | Each PC is a weighted sum of original features | Hard to read off which feature matters |

- **Kernel and $\gamma$ must be chosen**: a very large RBF width $\gamma$ makes $K$ close to the identity (every point looks unlike every other), so the components become noise.
- **Reconstruction** (going back from components to the original space) is hard in general (the pre-image problem).

> **Mnemonic** KCENP for the steps: **K**ernel matrix, **C**entre, **E**igen, **N**ormalise, **P**roject.

> **Common mistake:** skipping the centring step. Eigen-decomposing the raw K gives different components, because the features in feature space have not been given zero mean. Also, the eigenvectors $\alpha$ must be divided by $\sqrt{\lambda}$ before projecting, not used as they come from the eigen-solver.

> **Quick recall** Kernel PCA = centre the kernel matrix, eigen-decompose, normalise by the square root of the eigenvalue, project; it finds curved structure that linear PCA cannot.

### 3.7 Matrix factorization

A big rating table is mostly empty. Matrix factorization squeezes it into two small tables of hidden "taste" numbers, and the empty cells are filled by multiplying them back. (bhari table ko do chhoti tables mein todna)

> **Definition: Matrix factorization** writes a matrix $R$ of size $m \times n$ as the product of two smaller matrices, $R \approx UV^T$, where $U$ is $m \times k$, $V$ is $n \times k$, and $k$ (the number of **latent factors**) is much smaller than $m$ and $n$.

**Fig 3.16 Â· Latent factors on a 3-user, 3-movie example: two hidden factors (action, comedy) give U and Váµ€; their product RÌ‚ holds a predicted rating for every user-movie cell**

Diagram labels: U: users x factors | action | comedy | A | 2.00 | 0.50 | B | C | 1.50 | Ã— | Váµ€: factors x movies | M1 | M2 | M3 | = | RÌ‚: predicted | 4.25 | 3.75 | 4.50 | A x M1 = 2.00 x 2.00 + 0.50 x 0.50 = 4.25

Draw it: three grids in a row, U (3 rows, 2 columns), Váµ€ (2 rows, 3 columns), RÌ‚ (3 by 3), with Ã— and = between them; label the factor rows and the movie columns.

- **Row of U** = how strongly one user relates to each of the k hidden features; **row of V** = how strongly one item has each feature.
- **Prediction** for user u and item i is the dot product: $\hat{r}_{ui} = p_u \cdot q_i = \sum_{f=1}^{k} p_{uf}\, q_{if}$ (here $p_u$ is row u of U and $q_i$ is row i of V).
- **Why it helps**: $R$ has $m \cdot n$ cells, but the factors need only $m k + n k$ numbers. For 5 users and 10 items with $k = 2$: 50 cells against 30 numbers. For 1000 users and 1000 items with $k = 20$: 1,000,000 cells against 40,000 numbers.
- **Exact or approximate**: if $R = UV^T$ exactly, the factorization is exact; in recommenders it is only approximate, and the goal is good predictions on the unseen cells, not a perfect copy of the observed ones.
- **Uses**: dimensionality reduction, latent feature extraction, recommendations, data compression, noise reduction, filling missing values.

#### Types of matrix factorization

**Fig 3.17 Â· Types of matrix factorization: SVD, NMF, and gradient descent on observed ratings**

Diagram labels: Matrix factorization | SVD | (exact, U Î£ Váµ€) | needs a full matrix | NMF | (R â‰ˆ WH) | all entries â‰¥ 0 | Gradient descent | (learn P, Q from observed ratings) | used for ratings

Draw it: root box, three children (SVD, NMF, Gradient descent), one short note under each.

- **SVD** (Singular Value Decomposition): $R = U \Sigma V^T$, where $\Sigma$ is diagonal and holds the **singular values**; used for compression, noise reduction and low-rank approximation. It needs a matrix with no blanks.
- **NMF** (Non-negative Matrix Factorization): $R \approx WH$ with every entry of W and H $\ge 0$; useful when negative factor values have no meaning (documents, images).
- **Truncated SVD** (keep only the k largest singular values) and **ALS** (alternate least squares) are further standard methods.

#### Learning the factors: error, MSE, gradient descent

**Fig 3.18 Â· Gradient-descent training loop for matrix factorization (repeat over all observed pairs until the error stops falling)**

Diagram labels: Start | Observed ratings, k, learning rate Î· | Start P and Q with small random values | Move p_u and q_i a small step against the error | Error small enough, or epochs done? | Output P and Q; predict any missing cell | Stop

Draw it: oval, parallelogram, four process boxes, diamond "error small?" with a loop arrow back up, parallelogram, oval.

- **Error** for one pair: $e_{ui} = r_{ui} - \hat{r}_{ui}$; **squared error** $e_{ui}^2$ (squared, so positive and negative errors do not cancel).
- **MSE** over n observed pairs: $MSE = \frac{1}{n}\sum e^2$. Smaller is better, measured on the same data.
- **Train on observed cells only**: the loss adds $e_{ui}^2$ only for pairs that have a rating; the blanks are left alone and predicted later.
- **Regularised loss**: $\sum_{\text{observed}} (r_{ui} - p_u \cdot q_i)^2 + \lambda(\lVert P \rVert^2 + \lVert Q \rVert^2)$; the $\lambda$ term penalises large factor values and reduces overfitting.
- **Gradient**: $\partial e^2 / \partial p_{uf} = -2 e\, q_{if}$ and $\partial e^2 / \partial q_{if} = -2 e\, p_{uf}$.

> **Update rule (form of Numerical 7)**

> $p_u \leftarrow p_u + \eta\, e_{ui}\, q_i$ and $q_i \leftarrow q_i + \eta\, e_{ui}\, p_u$ (regularised: add $-\eta \lambda p_u$ and $-\eta \lambda q_i$)

> Both updates use the old values of p and q (simultaneous update).

> Each factor moves in the direction of the other factor, scaled by the error.

> **Mnemonic "Error Ã— doosra factor"**: p moves by error times q, q moves by error times p. Each one is pushed by the other.

> **Common mistake:** the notes' derivation line $p' = p + \alpha\,\partial e^2/\partial p$ has the wrong sign. Gradient descent subtracts the gradient, so $p' = p - \alpha\,\partial e^2/\partial p$. With $\partial e^2/\partial p = -2eq$ this gives $p + 2\alpha e q$, which is the correct final update. Numerical 7 uses $\eta e q$ (the factor 2 absorbed into the step size). Both are the same idea with a different step size: with $\eta = 0.1$ and the factor 2, the same one-step update gives 5.72 instead of 3.68. Use the form the question states.

#### Worked numericals (Numericals 1 to 7, recomputed in Python)

> **Numerical 1** Â· factorize $R = \begin{bmatrix} 4 & 8 \\ 6 & 12 \end{bmatrix}$

> Column 2 = 2 Ã— column 1, so the rank is 1. Choose $U = \begin{bmatrix} 4 \\ 6 \end{bmatrix}$, $V = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$, so $V^T = [1 \;\; 2]$.

> $UV^T = \begin{bmatrix} 4 \cdot 1 & 4 \cdot 2 \\ 6 \cdot 1 & 6 \cdot 2 \end{bmatrix} = \begin{bmatrix} 4 & 8 \\ 6 & 12 \end{bmatrix}$ (checked: equal to R)

> Exact factorization with k = 1.

> **Numerical 2** Â· $U = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$, $V = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$; find $\hat{R} = UV^T$

> $V^T = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$ (V is symmetric here)

> $\hat{R}_{11} = 1 \cdot 2 + 2 \cdot 1 = 4$, $\hat{R}_{12} = 1 \cdot 1 + 2 \cdot 1 = 3$, $\hat{R}_{21} = 2 \cdot 2 + 1 \cdot 1 = 5$, $\hat{R}_{22} = 2 \cdot 1 + 1 \cdot 1 = 3$

> $\hat{R} = \begin{bmatrix} 4 & 3 \\ 5 & 3 \end{bmatrix}$

> **Numericals 3 and 4** Â· user $u_A = [2, 1]$; items $v_X = [1, 3]$ and $v_Y = [2, 1]$

> $\hat{r}_{AX} = (2 \cdot 1) + (1 \cdot 3) = 5$

> $\hat{r}_{AY} = (2 \cdot 2) + (1 \cdot 1) = 5$

> Both predicted ratings are 5.

> **Numericals 5 and 6** Â· actual 4, predicted 3.5; then three movies: actual 4, 5, 2; predicted 3, 4, 3

> $e = 4 - 3.5 = 0.5$, squared error $= 0.5^2 = 0.25$

> Squared errors: $(4-3)^2 = 1$, $(5-4)^2 = 1$, $(2-3)^2 = 1$; $MSE = \frac{1 + 1 + 1}{3} = 1$

> Error 0.5, squared error 0.25; MSE = 1.

> **Numerical 7** Â· one gradient step: $r = 5$, $p = 2$, $q = 1$, $\eta = 0.1$, no regularization

> Prediction $\hat{r} = p q = 2$; error $e = 5 - 2 = 3$

> $p' = p + \eta e q = 2 + 0.1 \cdot 3 \cdot 1 = 2.3$

> $q' = q + \eta e p = 1 + 0.1 \cdot 3 \cdot 2 = 1.6$ (uses the OLD p = 2)

> $\hat{r}' = p' q' = 2.3 \times 1.6 = 3.68$ (moved from 2 towards 5)

> New prediction 3.68.

> **Common mistake:** in $q'$ use the old $p = 2$, not the new $p' = 2.3$. Using the new value gives $q' = 1.69$ and a prediction of 3.887, which is a different (wrong for this rule) answer.

| Idea | Symbol in notes | Meaning |
|---|---|---|
| Latent factors | $k$ | Hidden features, k â‰ª m, n |
| User factor | $p_u$ or row of U | How much user u likes each feature |
| Item factor | $q_i$ or row of V | How much item i has each feature |
| Error | $e_{ui} = r_{ui} - \hat{r}_{ui}$ | Actual minus predicted |
| Step size | $\eta$ | Notes quote a small value, 0.0002 |

**Applications:** recommenders (movies, products), compression of large tables, noise reduction, filling missing values, latent-feature discovery. Matrix completion (next topic) uses the same factors to fill blanks.

> **Quick recall** R â‰ˆ UVáµ€ with k latent factors. Predict rÌ‚ = p Â· q. Error e = r âˆ’ rÌ‚. Train on observed cells only: p += Î· e q, q += Î· e p. MSE = (1/n) Î£ eÂ².

### 3.8 Matrix completion

A rating table where most cells are blank. Matrix completion uses the cells that are filled, plus one assumption about the table's shape, to guess the blanks. (khaali jagah ko samajh kar bharna)

> **Definition: Matrix completion** estimates the missing entries of a partially observed matrix using the observed entries and an assumption about its structure, most often that the full matrix has **low rank**.

**Fig 3.19 Â· Matrix completion pipeline: observed cells and a low-rank assumption give the factors, and the factors fill the blanks**

Diagram labels: Partial matrix | blanks =? | assume low rank | Fit factors | on observed cells | dot product | Completed matrix

Draw it: five boxes left to right, arrows labelled "assume low rank" and "dot product".

- **The problem**: $R = \begin{bmatrix} 5 & 3 &? \\ 4 &? & 2 \\? & 4 & 5 \end{bmatrix}$. Without any restriction the blanks could take any values, so the problem is **underdetermined**.
- **Why it matters**: real datasets have gaps; users rate only a few items; sensors fail; images have missing pixels; gaps reduce model accuracy.
- **Low-rank assumption**: the full matrix can be written with few latent factors, $R \approx UV^T$. Rank 1 means every row is a multiple of one row. Example from the notes: $R = \begin{bmatrix} 2 & 4 \\ 3 & 6 \end{bmatrix}$ has rank 1 because column 2 is twice column 1.
- **Netflix problem**: the rating matrix is expected to be low-rank, because user preferences can often be described by a few factors, such as genre and time of release.
- **Hard in general**: the general completion problem is NP-hard, but tractable algorithms recover the exact matrix with high probability under suitable conditions.

**Fig 3.20 Â· Methods of matrix completion: algebraic and baseline methods, factorization, and nuclear-norm minimisation**

Diagram labels: Matrix completion methods | Algebraic (rank 1) | determinant = 0 | proportional rows | Baseline averages | user, item, overall | Factorization | learn P, Q; predict p Â· q | Nuclear norm | convex, Î»â€–Xâ€–*

Draw it: root box, four children, two leaves under the first child, one leaf under each of the others.

#### Method 1: rank-1 completion (algebra)

- **2 Ã— 2 test**: for $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, rank 1 needs $\det(A) = ad - bc = 0$. If one entry is missing, solve this equation for it.
- **Proportional rows**: if one row is a multiple of another, copy the multiple to the blank.
- **Limit**: the rule works only when the other entries fix the missing value uniquely.

#### Method 2: baseline estimates (averages)

- **Simple average**: predicted = sum of observed values Ã· number of observed values (Numerical 12).
- **User-item baseline**: $\hat{r}_{ui} = \bar{r}_u + \bar{r}_i - \bar{r}$, using the user's average, the item's average and the overall average. It is a baseline, not a factorization.

#### Method 3 and 4 (one point each)

- **Factorization**: learn P and Q from observed ratings (topic 3.7), then fill each blank with $p_u \cdot q_i$.
- **Nuclear-norm minimisation**: the penalty $R(X) = \lambda \lVert X \rVert_*$, where the nuclear norm is the sum of singular values, is a convex stand-in for rank.

#### Worked numericals (Numericals 8 to 13, recomputed in Python)

> **Numerical 8** Â· $R = \begin{bmatrix} 2 & 4 \\ 3 & x \end{bmatrix}$ has rank 1; find $x$

> Rank 1 means $\det(R) = 0$: $(2 \cdot x) - (4 \cdot 3) = 0$

> $2x - 12 = 0$, so $x = 6$

> $x = 6$; completed matrix $\begin{bmatrix} 2 & 4 \\ 3 & 6 \end{bmatrix}$ (rank checked = 1)

> **Numerical 9** Â· $R = \begin{bmatrix} 2 & 4 & 6 \\ 4 & x & 12 \\ 6 & 12 & 18 \end{bmatrix}$, rank 1

> Row 2 = 2 Ã— row 1, so $[4, x, 12] = 2 \times [2, 4, 6] = [4, 8, 12]$

> $x = 8$ (rank checked = 1)

> **Numerical 10** Â· $R = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & x \\ 3 & 6 & 9 \end{bmatrix}$, rank 1

> Use the 2 Ã— 2 minor from rows 1, 2 and columns 1, 3: $\begin{vmatrix} 1 & 3 \\ 2 & x \end{vmatrix} = 1 \cdot x - 3 \cdot 2 = 0$

> $x - 6 = 0$, so $x = 6$

> $x = 6$ (completed matrix has rows 2, 4, 6 and 3, 6, 9)

> **Numerical 11** Â· $R = \begin{bmatrix} 2 & 4 & 6 \\ 4 & 8 &? \\ 6 & 12 & 18 \end{bmatrix}$, rank 1

> Row 2 = 2 Ã— row 1, so the blank is $2 \times 6 = 12$

> Missing value 12 (rank checked = 1)

> **Numerical 12** Â· a user rated 4, 5, 3, 4; estimate the fifth rating from the average

> $(4 + 5 + 3 + 4) \div 4 = 16 \div 4 = 4$

> Predicted rating 4 (baseline only; ignores other users and items)

> **Numerical 13** Â· user A average 4, movie X average 3, overall average 3.5

> $\hat{r}_{AX} = \bar{r}_A + \bar{r}_X - \bar{r} = 4 + 3 - 3.5 = 3.5$

> Predicted rating 3.5

#### Practice-question answers: recomputed

| Question | Notes' key | Recomputed | Check |
|---|---|---|---|
| Q1 factorize $\begin{bmatrix} 3 & 6 \\ 5 & 10 \end{bmatrix}$ | $U = [3, 5]^T$, $V = [1, 2]^T$ | same | $UV^T$ equals R |
| Q2 $u = [3, 2]$, $v = [2, 1]$ | 8 | 8 | $6 + 2$ |
| Q3 actual 4, predicted 3, squared error | 1 | 1 | $(4-3)^2$ |
| Q4 $\begin{bmatrix} 3 & 6 \\ 4 & x \end{bmatrix}$ rank 1 | **8/3** | **8** | $3x - 24 = 0$ gives $x = 8$; with 8/3 the determinant is $-16$ |
| Q5 rows proportional, $x$ in row 2 | 10 | 10 | row 2 = 2 Ã— row 1 |
| Q6 actual 3, 4, 5; predicted 4, 4, 3 | 5/3 â‰ˆ 1.667 | 5/3 â‰ˆ 1.667 | $(1 + 0 + 4)/3$ |
| Q7 $u = [1, 2]$, $v = [3, 2]$ | 7 | 7 | $3 + 4$ |

> **Common mistake:** the notes' answer key gives $x = 8/3$ for Q4. The determinant condition is $3x - 6 \cdot 4 = 3x - 24 = 0$, so $x = 8$. Check: $\begin{bmatrix} 3 & 6 \\ 4 & 8 \end{bmatrix}$ has determinant 0; with $8/3$ it does not.

#### Factorization versus completion

| Basis | Matrix factorization | Matrix completion |
|---|---|---|
| Meaning | Split a matrix into smaller factor matrices | Estimate the missing entries |
| Main objective | Discover latent structure | Recover unknown values |
| Input | Complete or partial matrix | Usually a partial matrix |
| Key assumption | Data has latent factors | Underlying matrix has low rank |
| Applications | Feature extraction, recommendations, compression | Missing ratings, image recovery, incomplete data |

The two are linked: factorization is often the tool that solves completion. Factors are learned from observed entries (topic 3.7), then used to predict the missing ones.

> **Mnemonic "Rank 1 = ek row, baaki uske gunaa"**: if rank is 1, every row is a multiple of one row, so every 2 Ã— 2 minor has determinant 0.

> **Quick recall** Completion = fill blanks using observed cells and a low-rank assumption. Rank 1 test: det = ad âˆ’ bc = 0 or proportional rows. Baseline: $r_u + r_i - r$. Factorization: predict $p \cdot q$.

### 3.9 Ensemble methods and model combination

No single learner is always the most accurate. Take several imperfect learners, combine what they say, and the group is usually more accurate than any one member. (panch imperfect logon ki samajhdaari ek se behtar)

> **Definition:** An **ensemble** combines several **base learners** (weak learners) so that the combined model is more accurate and stable than any single member. A weak learner has high bias or high variance.

**Fig 3.21 Â· Model-combination schemes: parallel multi-expert methods (global fusion or local selection) and serial multistage methods**

Diagram labels: Model combination | Multi-expert | (parallel) | Global: voting, stacking | Local: mixture of experts | Multistage | (serial) | Cascading

Draw it: root box, two children (Multi-expert, Multistage); Multi-expert has two sub-branches (Global, Local); Multistage has one (Cascading).

#### Why combining helps: bias and variance

- **High bias** (underfitting): the model does not learn the data well, so it is wrong in the same way every time.
- **High variance** (overfitting): the model learns the training data too closely, so its answer changes a lot with a new sample.
- **Ensemble targets**: bagging reduces **variance**, boosting reduces **bias**, stacking improves the accuracy of strong learners.
- **Diversity**: combining helps only when members are better than random and their errors are not identical. If all members make the same mistake, the vote keeps it.
- **Two ways to run**: parallel ensembles (bagging, voting) train learners independently; sequential ensembles (boosting) train each one after the previous.

#### How the outputs are combined

- **Linear combination**: the ensemble output is a weighted sum of the learners' outputs. With equal weights it is a simple average (also called ensembles and linear opinion pools).
- **Combination rules**: **sum** is the most intuitive and widely used; **median** is robust to outliers; **minimum** is pessimistic; **maximum** is optimistic; **product** gives every learner veto power, so one output of 0 makes the whole output 0.
- **Stacking**: the base learners' outputs become the inputs of a second-level **meta-learner** that learns how to combine them.
- **Heterogeneous** ensemble = different algorithms (e.g. KNN, random forest, regression); **homogeneous** = the same algorithm on different data or settings.

| Point | Hard voting | Soft voting |
|---|---|---|
| Each model gives | A class label | A probability for each class |
| Combined by | Mode (majority) of the labels | Average of the probabilities |
| Final answer | Class with most votes | Class with highest average probability |
| Weights | Weighted majority if weights given | Weighted average of probabilities |

**Fig 3.22 Â· Soft voting with equal weights (1/3 each), using the three probability outputs of the example; the highest average gives class 1**

Diagram labels: Test record x | clf1 | clf2 | clf3 | [0.2, 0.8] | [0.1, 0.9] | [0.8, 0.2] | Average: [0.367, 0.633] | Argmax: class 1

Draw it: input box on top, three classifier boxes with arrows, a probability box under each, arrows meeting in an "average" box, then an "argmax" box.

> **Example: equal-weight soft vote** (three classifiers, recomputed in Python)

> clf1 = [0.2, 0.8], clf2 = [0.1, 0.9], clf3 = [0.8, 0.2]

> Class 0: $\frac{0.2 + 0.1 + 0.8}{3} = \frac{1.1}{3} = 0.367$; Class 1: $\frac{0.8 + 0.9 + 0.2}{3} = \frac{1.9}{3} = 0.633$ (sum = 1)

> Ensemble probabilities $[0.367, 0.633]$ â†’ class 1 (above the 0.5 threshold)

> **Common mistake:** the notes use weight 0.33 and get 0.363 and 0.627, whose sum is 0.99, not 1. The exact weight is 1/3, which gives 0.367 and 0.633. The notes' figure rounds the class-0 average to 36.6%; the exact value is 36.7%.

> **Example: weighted soft vote, notes' [0.6, 0.4]** (checked in Python)

> Notes' working: class 0 = $0.6 \cdot 0.2 + 0.4 \cdot 0.6 = 0.36$; class 1 = $0.6 \cdot 0.8 + 0.4 \cdot 0.4 = 0.64$

> The second term uses $[0.6, 0.4]$, which is not any of the three stated classifiers. Weighting the stated pairs by 0.6 and 0.4 gives $[0.16, 0.84]$ (clf1, clf2), $[0.44, 0.56]$ (clf1, clf3), $[0.38, 0.62]$ (clf2, clf3), and the reversed orders; none gives $[0.36, 0.64]$.

> Method is right: weights multiply probabilities, then sum. The notes' numbers need a second classifier that the text never states.

> **Common mistake:** the notes say "two binary classifiers clf1, clf2 and clf3", then use only two. Write the example with the classifier list stated, or say which one holds [0.6, 0.4].

> **Example: five classifiers** (rows sum to 100%, recomputed)

> Class 1: $(90 + 10 + 1 + 25 + 5)/5 = 26.2\%$; class 2: $(8 + 80 + 85 + 65 + 90)/5 = 65.6\%$; class 3: $(2 + 10 + 14 + 10 + 5)/5 = 8.2\%$

> Average $[26.2\%, 65.6\%, 8.2\%]$ â†’ final prediction class 2

> **Example: hard voting** (votes from three classifiers on one record)

> Votes [1, 1, 0], equal weights: mode = 1, so the answer is class 1

> With weights 0.2, 0.2, 0.6 on the same votes give class 1 a score of 0.4 and class 0 a score of 0.6, so the answer flips to class 0

> Weighted majority: $\hat{y} = \arg\max_i \sum_j w_j\,[C_j(x) = i]$, the weights decide when they are unequal.

#### Types of ensemble, one line each

- **Voting**: combine finished models with no training step of its own.
- **Bagging** (decrease variance): models on bootstrap samples, averaged or voted (topic 3.10).
- **Boosting** (decrease bias): models in sequence, each focusing on earlier mistakes (topic 3.11).
- **Stacking** (improve predictions): a meta-learner combines different base models.

> **Mnemonic "Hard = Headcount, Soft = Score average"**: hard voting counts labels, soft voting averages probabilities. Bagging cuts variance, boosting cuts bias.

> **Common mistake:** an ensemble is not automatically better. Members must be better than random and make different errors. Three copies of the same weak model give the same answer three times.

> **Quick recall** Ensemble = many weak learners combined. Voting: hard = majority label, soft = average of probabilities, weighted by w. Bagging cuts variance, boosting cuts bias, stacking uses a meta-learner. Unit II Â§2.12 gives the first look.

### 3.10 Bagging (bootstrap aggregating)

One training set gives one tree, and that tree changes a lot if the data changes a little. Bagging trains many trees on resampled copies of the data and averages them, so the wild swings cancel out. (bahut saare pedon ki ausat raay)

> **Definition: Bagging** (bootstrap aggregating) trains the same base learner on several **bootstrap samples**, each drawn from the training data **with replacement**, then combines the models by **majority vote** (classification) or **averaging** (regression).

**Fig 3.23 Â· Bagging: B bootstrap samples (drawn with replacement) each train one tree, in parallel; the trees' outputs are aggregated**

Diagram labels: Training data (n rows) | Sample 1 | Sample 2 | Sample B | each sample: n rows drawn WITH replacement | Tree 1 | Tree 2 | Tree B | Vote (classification) or average (regression)

Draw it: one training box on top, three sample boxes (the last one labelled B), a tree box under each, all arrows meeting in a wide "vote or average" box at the bottom.

**Fig 3.24 Â· Bagging algorithm flowchart: draw, grow, store, repeat B times, then aggregate**

Diagram labels: Start | Training data (n rows), number of trees B | Draw n rows with replacement (one bootstrap sample) | Grow one tree on that sample | Store the tree; keep the rows left out (out-of-bag) | All B trees built? (if no, repeat the draw) | Aggregate: majority vote or average | Output combined prediction | Stop

Draw it: oval, parallelogram, three process boxes, diamond "all B built?" with a loop arrow back to the draw box, a highlighted process box, parallelogram, oval.

#### Bootstrap sampling

- **Bootstrap**: randomly create samples out of the data **with replacement**; each sample has n rows, but some rows repeat and some are missing.
- **Distinct rows**: the chance a given row is never drawn in n draws is $(1 - \frac{1}{n})^n$. As $n$ grows this goes to $e^{-1} \approx 0.368$, so on average about 63.2% of the $n$ original rows appear in a bootstrap sample, for large $n$ (Unit II Â§2.12).
- **Out-of-bag (OOB) rows**: the rows a tree never saw. They act as a free test set for that tree.

| n (rows) | $(1 - 1/n)^n$ = share left out | Distinct share |
|---|---|---|
| 5 | 0.3277 | 0.6723 |
| 10 | 0.3487 | 0.6513 |
| 100 | 0.3660 | 0.6340 |
| 1000 | 0.3677 | 0.6323 |
| limit | $e^{-1} = 0.3679$ | $1 - e^{-1} = 0.6321$ |

#### Steps of bagging

1. For b = 1 to B: draw n rows **with replacement** from the n training rows.
2. Grow a decision tree on that sample. Plain bagging uses all features at each split.
3. Store the tree and keep its out-of-bag rows.
4. Aggregate the B trees: majority vote for classes (mode), average for numbers.

> **Common mistake:** the notes' step list says "select a random sample... **without** replacement". Bootstrap sampling is **with** replacement; without it every sample is just a shuffle of the same rows.

> **Common mistake:** the notes say "a subset of m features is chosen randomly" and "repeated n times". The random feature subset belongs to Random Forest (topic 3.12), not to plain bagging. And the repeat count is B, the number of trees, not n, the number of rows.

#### Why variance falls, and the aggregation step

- **Idea**: each tree is unstable (high variance). Averaging many unstable predictions gives a steadier one. If B predictions with variance $\sigma^2$ were independent, their average has variance $\sigma^2 / B$. Real trees are correlated, so the drop is smaller.
- **Bias**: averaging does not remove a bias that every tree shares. That is why boosting, not bagging, is used to reduce bias.
- **Classification**: the class with the most votes (mode). **Regression**: the mean of the predictions.
- **Base learner**: any model works; if none is named, the default is a decision tree.

> **Worked example: bootstrap sample of 10 rows** (seeded draw, computed in Python)

> Indices drawn with replacement: 8, 0, 1, 2, 1, 8, 8, 5, 0, 0

> Distinct rows used: {0, 1, 2, 5, 8} = 5 rows; rows left out (OOB): 3, 4, 6, 7, 9

> Expected rows left out for n = 10: $(0.9)^{10} \times 10 = 3.49$; this draw left out 5, which is normal variation

> A bootstrap sample of 10 rows here has 5 distinct rows and 5 OOB rows.

> **Worked example: majority vote of 5 trees** (votes for one test record)

> Tree predictions: [1, 0, 1, 1, 0]

> Count of 1 = 3, count of 0 = 2; the mode is 1

> Bagged prediction: class 1 (3 votes out of 5)

#### Advantages and disadvantages

| Advantages | Disadvantages |
|---|---|
| Minimises overfitting of the data | Harder to read than one tree (many trees) |
| Improves accuracy over one tree | B times the training cost and memory |
| Deals with high-dimensional data | Does not reduce bias much |
| Works for classification and regression | Correlated trees limit the gain |

> **Mnemonic "B-B-A"**: **B**ootstrap (with replacement), **B**uild B trees, **A**ggregate by vote or average.

> **Quick recall** Bagging = bootstrap (with replacement) + one model per sample + vote/average. Cuts variance. Each sample leaves out about 36.8% of rows (OOB). Notes' steps: fix "without" to "with" replacement and "n times" to B times.

### 3.11 Boosting and AdaBoost

The first model makes mistakes. The next model is told to focus on those exact mistakes, and so on. The final answer is a vote where the better models count more. (galti par dhyaan, baar baar)

> **Definition: Boosting** builds a **strong learner** from many **weak learners** trained **in sequence**; each new learner gives more weight to the examples the previous ones got wrong. A weak learner classifies slightly better than random guessing.

**Fig 3.25 Â· Boosting: weak learners in sequence, each one re-weighting the examples the previous ones misclassified**

Diagram labels: Model 1 | equal weights | raise weight of errors | Model 2 | focuses on errors | Model 3 | weighted vote | Strong learner

Draw it: four boxes left to right with arrows labelled "raise weight of errors" and "weighted vote".

- **Weak learner**: usually a decision stump (a tree with one split).
- **Bias, not variance**: boosting mainly reduces bias (underfitting) by adding learners that fix what the earlier ones missed.
- **Sequence matters**: unlike bagging, each model depends on the previous ones, so boosting cannot run all models in parallel.
- **AdaBoost**: the first really successful boosting algorithm, built for binary classification; labels are $\pm 1$.

**Fig 3.26 Â· AdaBoost flowchart: weighted stump, error, vote weight, weight update, repeat T rounds, then the signed weighted vote**

Diagram labels: Start | Data | (x_i, y_i) |, | y_i \in \{-1, +1\} |, rounds T | Set every weight | w_i = 1/n | Fit a weak learner (stump) to the weighted data | Error | \epsilon_t | = sum of weights of wrong points | Vote weight | \alpha_t = \tfrac{1}{2}\ln\frac{1-\epsilon_t}{\epsilon_t} | Update weights, then divide by their sum | t = T? (if no, go to next round) | Final | H(x) = \text{sign}(\sum_t \alpha_t h_t(x)) | Stop

Draw it: oval, parallelogram, four process boxes, diamond "t = T?" with a loop back, a highlighted box, oval.

#### The AdaBoost formulas

> **AdaBoost, round t**

> $\epsilon_t = \sum_{i:\, h_t(x_i) \ne y_i} w_i \qquad \alpha_t = \tfrac{1}{2}\ln\frac{1-\epsilon_t}{\epsilon_t}$

> $w_i \leftarrow w_i\, e^{-\alpha_t y_i h_t(x_i)} \quad \text{then divide every } w_i \text{ by } \sum_j w_j$

> Final: $H(x) = \text{sign}\big(\sum_t \alpha_t h_t(x)\big)$

- **Small error, large vote**: a learner with $\epsilon_t$ small gets a large $\alpha_t$. With $\epsilon_t = 0.25$, $\alpha_t = \frac{1}{2}\ln 3 = 0.5493$.
- **Correct point**: $y_i h_t(x_i) = +1$, so its weight is multiplied by $e^{-\alpha_t}$ (smaller). **Wrong point**: multiplied by $e^{+\alpha_t}$ (bigger).
- **Normaliser**: $Z = 2\sqrt{\epsilon_t(1-\epsilon_t)}$ equals the sum of the unnormalised weights, so the new weights sum to 1.

#### Worked example: round 1 on eight points

> **Example** Â· $x = 1, \dots, 8$; $y = +1, +1, -1, -1, -1, +1, +1, -1$; stump $h_1$: predict $+1$ if $x \lt 2.5$, else $-1$ (computed in Python; this stump is the unique best)

> Start: $w_i = 1/8 = 0.125$ for all 8 points, so $\sum w = 1$.

> Wrong points: $x = 6$ and $x = 7$ (labelled +1, predicted âˆ’1). $\epsilon_1 = 0.125 + 0.125 = 0.25$.

> $\alpha_1 = \tfrac{1}{2}\ln\frac{0.75}{0.25} = \tfrac{1}{2}\ln 3 = 0.5493$; $e^{-\alpha_1} = 0.5774$; $e^{\alpha_1} = 1.7321$.

> Unnormalised: correct $0.125 \times 0.5774 = 0.0722$; wrong $0.125 \times 1.7321 = 0.2165$. Sum $Z = 6(0.0722) + 2(0.2165) = 0.866 = 2\sqrt{0.25 \times 0.75}$.

> Normalised weights: correct points $0.0722 / 0.866 = 1/12 = 0.0833$; wrong points $0.2165 / 0.866 = 1/4 = 0.25$. Check: $6 \times \tfrac{1}{12} + 2 \times \tfrac{1}{4} = 1$.

| $x$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $y$ | +1 | +1 | âˆ’1 | âˆ’1 | âˆ’1 | +1 | +1 | âˆ’1 |
| $h_1$ | +1 | +1 | âˆ’1 | âˆ’1 | âˆ’1 | âˆ’1 | âˆ’1 | âˆ’1 |
| Right? | yes | yes | yes | yes | yes | **no** | **no** | yes |
| $w_2$ | 1/12 | 1/12 | 1/12 | 1/12 | 1/12 | 1/4 | 1/4 | 1/12 |

Round 2 is not worked here: after round 1 the two misclassified points carry half the total weight, In round 2, two stumps tie for the best error on this toy set (round 1 has a unique best stump), so round 2 would need a tie-break rule that is not stated.

#### Gradient boosting (one line each)

- **Start** with a constant prediction $F_0$, the mean of y for squared-error loss.
- **Residuals**: $r_i = y_i - F_{m-1}(x_i)$. Fit a new small tree $h_m$ to the residuals, not to y.
- **Update**: $F_m = F_{m-1} + \nu\, h_m$ with learning rate $\nu$ (the notes' code uses $\nu = 1.0$). Example: $y = [2, 4, 6, 10]$, $F_0 = 5.5$, residuals $[-3.5, -1.5, 0.5, 4.5]$ (they sum to 0, as they should).

#### Bagging versus boosting (with the bias and variance split)

| Point | Bagging | Boosting |
|---|---|---|
| Training | Parallel, independent | Sequential, dependent |
| Data for each model | Bootstrap samples | Same data, re-weighted |
| Model weights | Equal | Based on accuracy (Î±) |
| Mainly reduces | Variance (overfitting) | Bias (underfitting) |
| Base learner | Deep trees | Stumps (weak) |
| Noise and outliers | Robust | Sensitive |
| Example | Random forest | AdaBoost, gradient boosting |

#### Advantages and disadvantages

- **Advantages**: resilient, versatile across problems, and "provably effective".
- **Disadvantages**: sensitive to outliers, because each model is forced to fix the errors of the one before, including errors on bad points.

> **Common mistake:** the notes say boosting "curbs over-fitting easily". Boosting can overfit noisy data, as the notes themselves say in the risk point of Unit II Â§2.12. Write both.

> **Common mistake:** the notes say boosting is "almost impossible to scale up". This is overstated: boosting is sequential, so it is harder to parallelise across models, but libraries such as XGBoost and LightGBM are built for large data (check their documentation for current limits).

> **Common mistake:** the notes call weak learners "prone to overfitting" (page 9) but also say they have high bias (page 1). A stump is too simple, so it underfits (high bias). Write "high bias" for weak learners.

> **Mnemonic "E-A-U-N"**: **E**rror of the weak learner (Îµ), **A**lpha (the vote weight), **U**pdate the weights, **N**ormalise them. Repeat T rounds.

> **Quick recall** Boosting = sequential weak learners that re-weight mistakes; cuts bias. AdaBoost: Îµ = sum of wrong weights; Î± = Â½ ln((1âˆ’Îµ)/Îµ); wrong weights Ã—e^{Î±}, right Ã—e^{âˆ’Î±}; normalise; vote sign(Î£ Î± h). Gradient boosting fits residuals.

### 3.12 Random forests

Bagging with one extra rule: at every split, a tree may look at only a few random features. No single strong feature can dominate every tree, so the trees disagree more and their vote is more reliable. (har split par sirf kuch features dekho)

> **Definition:** A **random forest** is bagging of decision trees with one extra rule: each tree is grown on a bootstrap sample, and at each split only a **random subset of m features** out of the p available is considered for the best split.

**Fig 3.27 Â· Random forest feature sampling: each split gets a fresh random subset of m = 2 features out of p = 4**

Diagram labels: split 1 | x1 | x2 | x3 | x4 | split 2

Draw it: two rows of four small boxes (x1 to x4); in row 1 shade x1 and x3, in row 2 shade x2 and x4; write "split 1" and "split 2" on the left.

**Fig 3.28 Â· Random forest algorithm: bootstrap rows, random features at every split, B trees, then vote or average**

Diagram labels: Start | Training data (n rows), B trees, m features per split | Draw a bootstrap sample (n rows, with replacement) | Store the tree; keep its out-of-bag rows | B trees built? | Aggregate: majority vote or average | Output prediction | Stop

Draw it: oval, parallelogram, three process boxes, diamond "B trees built?" with a loop back, a highlighted box, parallelogram, oval.

- **Two randomnesses**: random **rows** (bootstrap, as in bagging) and random **features** (m of p at every split).
- **Typical m** (a common rule of thumb): $\sqrt{p}$ for classification and $p/3$ for regression. Library defaults differ, so check the documentation of the version you use.
- **Special case**: if m = p, every split sees all features, and the random forest becomes bagging.
- **Why the features help**: one strong predictor would otherwise dominate every tree and make them similar. A fresh feature sample per split makes the trees less alike, so the vote gains more.
- **Prediction**: classification by majority vote of the trees; regression by the average of the trees' numbers.
- **OOB error**: predict each row only with the trees that did not see it (about 36.8% of trees), then score. This gives a test-like error without a separate test set.
- **Feature importance**: measure how much splits on a feature reduce impurity across the forest, or how much accuracy falls when that feature is shuffled.
- **Advantages**: large accuracy gains from many trees; handles high-dimensional data efficiently. **Limitation**: some loss of interpretability.

#### Worked arithmetic: features per split

> **Example** Â· how many features each split may try (computed in Python)

> Classification with p = 13: $\sqrt{13} = 3.606$, so m = 3 (round down)

> Regression with p = 13: $13 / 3 = 4.333$, so m = 4 (round down)

> Iris (p = 4), classification: $\sqrt{4} = 2$, so each split tries 2 of the 4 features

> Iris bagging exercise used max_features = 3 of 4 (75%), not 2.

#### Decision tree versus bagging versus random forest

| Point | One decision tree | Bagging | Random forest |
|---|---|---|---|
| Rows per tree | All rows | Bootstrap sample | Bootstrap sample |
| Features per split | All p | All p | Random m of p |
| Trees' similarity | One tree | Trees can look alike | Less alike, so the vote gains more |
| Combined by | Not needed | Vote or average | Vote or average |
| Variance | High | Lower | Usually the lowest of the three |
| Interpretability | Easy to read | Hard | Hardest |

#### The iris exercise: what can and cannot be concluded

- Bagging: 100 trees, max_features = 3, random_state = 0. The notes report a test score of 0.9555555555555556. The test set has 0.3 Ã— 150 = 45 flowers, and $43/45 = 0.9556$, so the bagged model got 2 of 45 wrong.
- Random forest: 100 trees, max_depth = 2. The notes show **no** output for this cell, and its train-test split has no fixed random_state, so its score changes from run to run.
- The notes conclude the two results are "the same". That is not shown: the trees differ in depth (2 versus unlimited) and in features per split (2 versus 3), and the notes report only the bagging score.

> **Common mistake:** the notes say "the final accuracy values of the model are given by the means of accuracies of each individual decision tree". Wrong: a forest does not average the trees' accuracies. It takes a majority vote (classification) or averages the trees' predicted numbers (regression).

> **Common mistake:** the notes say random forests are "generally not applied for regression problems". Wrong as a general claim: regression forests are common (the notes' own code imports RandomForestRegressor). Random forests can be less good than boosting in some cases, but that is not a reason to avoid them for regression.

> **Mnemonic "B-F-V"**: **B**ootstrap rows, **F**eature subset at every split, **V**ote (or average) the trees.

> **Quick recall** Random forest = bagging + m random features per split (âˆšp for classification, p/3 for regression, check your library). Prediction: vote or average, never the mean of tree accuracies. m = p gives bagging. OOB rows give a free error estimate.

### 3.13 Short answers (1.5 marks)

- **1. What is clustering, and how does it differ from classification?**: Clustering groups unlabelled data points so that points in one group are similar to each other. Classification needs labelled data and predicts a known class; clustering has no labels, so its groups get only arbitrary cluster-IDs.

- **2. Hard vs soft clustering?**: Hard clustering puts each point in exactly one cluster. Soft clustering (for example fuzzy clustering) gives each point a probability of belonging to each cluster.

- **3. Name the main families of clustering methods.**: Partitioning (K-means, PAM, CLARA), hierarchical, density-based, distribution / model-based, and fuzzy (soft). Grid-based is a further family.

- **4. What does K-means minimise?**: The within-cluster sum of squares, the sum over clusters of squared distances from each point to its centroid. Each centroid is the mean of its members.

- **5. How does the elbow method choose k?**: Run K-means for several k, plot WCSS against k, and pick the k where the curve bends sharply. WCSS always falls as k rises, so the bend, not the minimum, is the signal.

- **6. Why does K-means fail on concentric rings?**: It cuts the plane with straight boundaries (nearest-mean cells), so it mixes the rings. It suits only round, similar-size clusters.

- **7. What is the kernel trick in kernel K-means?**: Distances are computed in a feature space through a kernel K(x,z) = phi(x). phi(z). Only kernel values are needed, so the feature map phi is never computed.

- **8. What is the curse of dimensionality?**: As the number of dimensions grows, data becomes sparse and pairwise distances become almost equal, so distance-based methods lose their power. In 10 dimensions only about 0.25 % of a cube's volume lies inside its inscribed ball.

- **9. Feature selection vs feature extraction?**: Selection keeps a subset of the original features unchanged. Extraction builds new features as combinations of all original features (PCA, LDA, kernel PCA).

- **10. Forward vs backward selection?**: Forward starts with no features and adds, one at a time, the feature that lowers the validation error most. Backward starts with all features and removes, one at a time, the feature whose removal raises the error least.

- **11. What are principal components?**: New orthogonal axes, ordered by variance: PC1 has the largest possible variance, PC2 the largest among directions perpendicular to PC1, and so on. The PCs are uncorrelated.

- **12. What do eigenvalues and eigenvectors mean in PCA?**: The eigenvectors of the covariance matrix are the PC directions. Each eigenvalue is the variance along its eigenvector; its share of the total, lambda_i / sum of lambdas, is the explained variance.

- **13. How does kernel PCA differ from PCA?**: PCA finds straight axes from the d x d covariance matrix. Kernel PCA works on the n x n centred kernel matrix, so it can extract curved, non-linear structure, depending on the kernel chosen.

- **14. Can PCA be used for feature selection or classification?**: Not as a selector: PCA is feature extraction, since each principal component mixes all the original features. It is unsupervised and ignores the labels, so it is not a classifier. It can still be a preprocessing step before a classifier.

- **15. Define matrix factorization.**: Writing a matrix R (m x n) as a product $R \approx UV^T$, with U (m x k) and V (n x k). k is the number of latent factors and is much smaller than m and n.

- **16. How is a rating predicted from latent factors?**: Dot product of the user vector and the item vector: $\hat{r}_{ui} = p_u \cdot q_i = \sum_{f} p_{uf} q_{if}$. For $[2, 1] \cdot [1, 3] = 2 + 3 = 5$.

- **17. Write the gradient-descent update rules for matrix factorization, in the form used by Numerical 7.**: $p_u \leftarrow p_u + \eta\, e_{ui} q_i$ and $q_i \leftarrow q_i + \eta\, e_{ui} p_u$, with $e_{ui} = r_{ui} - \hat{r}_{ui}$. Both use the old values. The regularised form adds $-\eta \lambda p_u$.

- **18. Differentiate SVD and NMF.**: SVD writes $R = U\Sigma V^T$ with singular values and vectors and needs a complete matrix. NMF writes $R \approx WH$ with every entry of W and H non-negative.

- **19. What is matrix completion?**: Estimating the missing entries of a partially observed matrix from the observed entries and an assumption about its structure, usually that the full matrix has low rank.

- **20. State the rank-1 test for a 2 x 2 matrix.**: $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$ has rank 1 when $ad - bc = 0$. Solve this for a missing entry; for $\begin{bmatrix} 2 & 4 \\ 3 & x \end{bmatrix}$ this gives $x = 6$.

- **21. Define ensemble learning.**: Combining several base (weak) learners so the combined model is more accurate and stable than any one. A weak learner has high bias or high variance.

- **22. Differentiate hard voting and soft voting.**: Hard voting takes the majority (mode) of the predicted labels. Soft voting averages the predicted class probabilities and picks the largest average.

- **23. Define bootstrap sampling.**: Drawing n rows from n training rows with replacement, so some rows repeat and some are left out. The left-out rows are called out-of-bag.

- **24. What share of rows does a bootstrap sample leave out?**: $(1 - 1/n)^n$, which tends to $e^{-1} \approx 0.368$. So on average about 63.2% of the $n$ original rows appear in a bootstrap sample, for large $n$.

- **25. Differentiate bagging and boosting.**: Bagging trains models in parallel on bootstrap samples and cuts variance. Boosting trains models in sequence, re-weighting earlier mistakes, and cuts bias.

- **26. Give the AdaBoost vote weight and the weight update.**: $\alpha_t = \frac{1}{2}\ln\frac{1-\epsilon_t}{\epsilon_t}$; then $w_i \leftarrow w_i e^{-\alpha_t y_i h_t(x_i)}$ and divide by the sum of the weights.

- **27. How does a random forest choose features?**: At each split it considers only a random subset of m of the p features, drawn afresh for every split. A common default is $\sqrt{p}$ for classification and $p/3$ for regression (check your library).

- **28. How does a random forest make its prediction?**: Majority vote of the trees for classes, average of the trees' numbers for regression. Not the mean of the trees' accuracies.

### 3.14 Long-answer frames (15 marks)

#### Q1. Explain unsupervised learning and clustering. Describe the types of clustering methods with a diagram.

1. Define unsupervised learning: models trained on unlabelled data; the algorithm finds hidden structure by itself.
2. Table: supervised vs unsupervised (data, goal, teacher, examples: linear and logistic regression vs K-means and PCA).
3. Define clustering: grouping unlabelled points so that points in a group are more similar than points in other groups; cluster-IDs.
4. Hard clustering (one cluster per point) vs soft clustering (probability per cluster, fuzzy).
5. Draw Fig 3.1 (tree: hard clustering with partitioning, hierarchical, density-based, model-based and grid-based; soft clustering with fuzzy).
6. Partitioning: K-means, PAM, CLARA; each needs the number of clusters in advance.
7. Distance measures: Euclidean, Manhattan, Minkowski, Hamming, with the formulas.
8. Compactness (K-means) vs connectivity (points linked through neighbours).
9. Applications: customer segmentation, image segmentation and colour quantization (24-bit to 256 colours), document grouping, anomaly detection.
10. Draw Fig 3.2 (unlabelled data, cluster, groups, use) and conclude: clustering is exploration or preprocessing.
11. If asked as 7.5 + 7.5: (a) = points 1-5 (definition, table, types with Fig 3.1); (b) = points 6-10 (distance measures, approaches, applications, Fig 3.2).

#### Q2. Explain the K-means algorithm with a worked example and the elbow method.

1. Define K-means: partition n points into k clusters by minimising WCSS, with centroids as means.
2. Write the WCSS formula and the centroid formula.
3. Algorithm steps: choose k, pick initial centres, assign to nearest (Euclidean), recompute means, repeat until no change.
4. Draw Fig 3.3 (flowchart: start, data and k, pick centres, assign, average, decision, stop).
5. Worked example: data x1 = 1, 2, 2, 3, 4, 5 and x2 = 1, 1, 3, 2, 3, 5; initial centres (2,1) and (2,3).
6. Pass 1 distance table; tie for x4 put in the first cluster; new centres (2.00, 1.33) and (3.67, 3.67).
7. Pass 2 and pass 3 tables; the pass-3 assignments equal pass 2, so the algorithm stops.
8. Final clusters with centres (2.00, 1.75) and (4.50, 4.00); total WCSS 7.25. Draw Fig 3.4 (scatter of the clusters).
9. Elbow method: WCSS for k = 1 to 4 is 22.33, 7.25, 3.17, 1.50; draw Fig 3.5; the bend is at k = 2.
10. Advantages, limitations (needs k, local optimum, outliers, round clusters only) and the mnemonic AAR.
11. If asked as 7.5 + 7.5: (a) = points 1-4 with Fig 3.3; (b) = points 5-11 with the worked example, Fig 3.4, Fig 3.5 and limitations.

#### Q3. Describe kernel K-means and show why it is needed. Use the rings example.

1. State the limitation of K-means: straight-line cells, only round clusters.
2. Draw Fig 3.6 (two concentric rings with the wrong straight-line split).
3. Define the kernel trick: K(x,z) = phi(x). phi(z); the feature map is never computed.
4. Give the kernels: polynomial (x. z + c)^d and RBF e^(-gamma ||x - z||^2).
5. Draw Fig 3.7 (input space, feature map, feature space, k-means in feature space, clusters).
6. Write the feature-space distance formula with its three terms and explain each term in words.
7. Algorithm: random initial partition, distances by the formula, assign to nearest, repeat until no change.
8. Worked example: one point 2 against clusters {0, 1} and {4, 5} with RBF gamma = 0.5 gives squared distances 1.0614 and 1.6568; the point goes to the first cluster.
9. Table: K-means vs kernel K-means (space, shape, centre, input, cost, starts).
10. Limitations: kernel choice, gamma, n squared memory.
11. If asked as 7.5 + 7.5: (a) = points 1-5 (limitation, rings, trick, kernels, Fig 3.6, Fig 3.7); (b) = points 6-10 (formula, algorithm, example, table).

#### Q4. What is the curse of dimensionality? Explain dimensionality reduction by feature selection and feature extraction.

1. Define the curse of dimensionality; the notes' 200-point example: ratio of standard deviation to mean of distances falls with dimension.
2. Worked example: inside-the-ball fractions 78.54 %, 52.36 %, 30.84 % and 0.25 % for d = 2, 3, 4, 10.
3. Define dimensionality reduction (fewer variables, principal variables).
4. List the reasons to reduce: complexity, cost, robustness, fewer examples, less overfitting, speed, understanding, visualisation.
5. Draw Fig 3.8 (tree of selection and extraction methods).
6. Feature selection premise: redundant or irrelevant features.
7. Forward selection: steps, stopping rule, Fig 3.9, cost n + (n-1) +... + (n-k), O(n squared).
8. Backward selection: steps and Fig 3.10.
9. Feature extraction: PCA (unsupervised), LDA (supervised), kernel PCA; table selection vs extraction.
10. Error measures: MSE and misclassification rate (formulas).
11. If asked as 7.5 + 7.5: (a) = points 1-4 (curse with the cube example, reasons); (b) = points 5-11 (selection, extraction, Fig 3.8 to 3.10, table).

#### Q5. Explain the principle of PCA with diagrams, and compute the first principal component of a 2-D data set.

1. Define PCA: orthogonal transformation to uncorrelated principal components ordered by variance.
2. Explain the idea: rotate axes; PC1 has maximum variance; PCs are perpendicular; the notes' warning that real PCA uses variance, not range.
3. Draw Fig 3.11 (four points, mean, PC1 and PC2 directions).
4. Define eigenvector (direction kept under the matrix) and eigenvalue (variance along it).
5. Steps: standardise, covariance (divisor N - 1), det(S - lambda I) = 0, eigenvectors normalised, sort, choose p, project. Draw Fig 3.12.
6. Numerical: means 8 and 8.5; deviations; covariance matrix [[14, -11], [-11, 23]].
7. Characteristic equation lambda squared minus 37 lambda plus 201; eigenvalues 30.3849 and 6.6151.
8. Eigenvector for lambda1: (11, -16.3849), normalised to (0.5574, -0.8303); e2 = (0.8303, 0.5574).
9. Explained variance 82.12 % and 17.88 %; keep PC1; draw Fig 3.13 (scree plot).
10. PC1 scores -4.3052, 3.7361, 5.6928, -5.1238; check that their variance equals lambda1.
11. If asked as 7.5 + 7.5: (a) = points 1-4 (idea, eigen meaning, steps, Fig 3.11 and 3.12); (b) = points 5-11 (numerical, scores, scree, advantages and limitations).

#### Q6. Explain kernel PCA and compare it with PCA. Work out the three-point example.

1. State why linear PCA fails on curved structure.
2. Define kernel PCA: PCA in feature space through a kernel; SchÃ¶lkopf, Smola and MÃ¼ller (1998).
3. List kernels from Unit II: linear, polynomial, RBF; draw Fig 3.14 (kernel tree).
4. Steps: kernel matrix, centring with 1_n, eigen-decomposition of K-tilde, normalisation by 1 over root lambda, projection. Draw Fig 3.15.
5. Example with x = 0, 1, 2 and gamma = 0.5: kernel matrix and centred matrix values.
6. Eigenvalues 0.8647, 0.2364, 0; the zero eigenvalue explained by centring.
7. First component alpha = (0.7604, 0, -0.7604); training scores (0.6575, 0, -0.6575).
8. Table: PCA vs kernel PCA (matrix size, shape found, components, cost, new point, interpretation).
9. Limitations: choice of kernel and gamma; eigen-decomposition of n by n; pre-image problem.
10. Common mistake: skipping the centring step, and not dividing alpha by root lambda.
11. If asked as 7.5 + 7.5: (a) = points 1-5 (why, definition, kernels, steps, Fig 3.14, 3.15); (b) = points 6-11 (computed example, table, limitations).

#### Q7. Explain matrix factorization for a recommender system. How are ratings predicted?

1. Define: $R \approx UV^T$, with k latent factors; one line on why k is much smaller than m and n.
2. Draw Fig 3.16 (R is m x n, approximated by U (m x k) times Váµ€ (k x n)).
3. Meaning of the factors: a row of U is a user's strength on each hidden feature; a row of V is an item's.
4. Prediction: $\hat{r}_{ui} = p_u \cdot q_i = \sum_f p_{uf} q_{if}$; example $[2, 1] \cdot [1, 3] = 5$.
5. Why it saves space: $m \cdot n$ cells against $(m + n)k$ numbers; 5 x 10 with k = 2 gives 50 against 30.
6. Training on observed cells only: error $e = r - \hat{r}$, squared error, and the regularised loss with $\lambda$.
7. Draw Fig 3.18 (gradient-descent training loop over the observed pairs).
8. Update rules: $p \leftarrow p + \eta e q$ and $q \leftarrow q + \eta e p$, both with old values; one-step example $r = 5$, $p = 2$, $q = 1$, $\eta = 0.1$ gives 2 â†’ 3.68.
9. Types: SVD, NMF and the gradient-descent method (truncated SVD and ALS are further methods).
10. Applications: recommendations, compression, noise reduction, missing values. If asked as 7.5 + 7.5: (a) = points 1-5 (idea, prediction, storage), (b) = points 6-10 (training, update, example, applications).

#### Q8. What is matrix completion? Explain the rank-1 method with an example.

1. Define: estimating missing entries from observed entries plus a structural assumption, usually low rank.
2. Draw Fig 3.19 (partial matrix, assume low rank, fit factors, dot product, completed matrix).
3. The problem: blanks can take any value, so it is underdetermined without an assumption; use the notes' 3 x 3 example with?.
4. Why needed: real data has gaps (users rate few items, sensors fail, pixels are corrupted).
5. Low-rank meaning: rank 1 means every row is a multiple of one row; $\begin{bmatrix} 2 & 4 \\ 3 & 6 \end{bmatrix}$ has rank 1.
6. 2 x 2 test: rank 1 needs $\det = ad - bc = 0$; $\begin{bmatrix} 2 & 4 \\ 3 & x \end{bmatrix}$ gives $x = 6$.
7. Proportional rows: row 2 = 2 x row 1 gives x = 8 in Numerical 9; a 2 x 2 minor gives x = 6 in Numerical 10.
8. Draw Fig 3.20 (methods tree: algebraic, baseline, factorization, nuclear norm).
9. Baselines: average of observed values (4); user + item âˆ’ overall gives 4 + 3 âˆ’ 3.5 = 3.5.
10. Matrix factorization versus completion table; the notes' answer to Q4 is wrong (8/3 should be 8). If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-10 (plus the table if time allows).

#### Q9. Explain ensemble learning and the voting schemes with a worked example.

1. Define ensemble learning and a weak learner (high bias or high variance).
2. Bias and variance: underfitting (high bias) and overfitting (high variance); ensembles reduce either one.
3. Draw Fig 3.21 (model-combination tree: multi-expert global and local, multistage cascading).
4. Combining rules: sum (most used), median (robust), minimum (pessimistic), maximum (optimistic), product (veto).
5. Hard voting: mode of labels; votes [1, 1, 0] give class 1.
6. Draw Fig 3.22 (soft-voting diagram); equal weights give $[0.367, 0.633]$, so class 1; the notes' 0.363 and 0.627 sum to 0.99.
7. Weighted vote: $\hat{y} = \arg\max_i \sum_j w_j [C_j(x) = i]$; the weights 0.2, 0.2, 0.6 flip the answer to class 0.
8. Notes' [0.36, 0.64] needs a second classifier the notes never state; say so in the exam if asked to reproduce it.
9. Stacking: base outputs go to a meta-learner; bagging, boosting and stacking, one line each.
10. Condition: members must be better than random and make different errors. If asked as 7.5 + 7.5: (a) = points 1-4 (idea, bias, combining rules), (b) = points 5-10 (hard and soft voting, example, stacking).

#### Q10. Explain bagging. Why does it reduce variance, and what are out-of-bag samples?

1. Define bagging (bootstrap aggregating): same learner on bootstrap samples, then vote or average.
2. Why: a single tree is unstable (high variance); averaging unstable predictions steadies them.
3. Bootstrap: n rows drawn with replacement; some repeat, some are missing.
4. Share left out: $(1 - 1/n)^n \to e^{-1} \approx 0.368$; for n = 10 the share left out is 0.349, so 65.1% of the rows appear (computed); as n grows this tends to 63.2%.
5. Draw Fig 3.23 (training data, B samples, B trees in parallel, vote or average).
6. Steps: for b = 1 to B draw with replacement, grow a tree, store it; then aggregate (mode for classes, mean for numbers).
7. Draw Fig 3.24 (bagging flowchart with the diamond "all B trees built?").
8. Example: 5 trees vote [1, 0, 1, 1, 0] gives counts 3 and 2, so class 1.
9. Variance argument: averaging $B$ independent predictions with variance $\sigma^2$ gives $\sigma^2 / B$; bias is not reduced by averaging.
10. Advantages and limits; correct the notes' "without replacement" and "repeat n times". If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-10 (plus the correction).

#### Q11. Explain boosting and AdaBoost. Compute one round for eight points.

1. Define boosting: sequence of weak learners, each one focusing on the earlier mistakes; reduces bias.
2. Draw Fig 3.25 (model 1, raise weight of errors, model 2, weighted vote, strong learner).
3. AdaBoost start: equal weights $w_i = 1/n$; weak learner is a stump.
4. Error: $\epsilon_t$ = sum of weights of wrong points; vote weight $\alpha_t = \tfrac{1}{2}\ln\frac{1-\epsilon_t}{\epsilon_t}$.
5. Draw Fig 3.26 (AdaBoost flowchart with the round loop and the final sign of the weighted vote).
6. Round 1 on $x = 1..8$: stump "+1 if $x \lt 2.5$ " is wrong on $x = 6, 7$; $\epsilon = 0.25$, $\alpha = 0.5493$.
7. Weight update: correct points times $e^{-\alpha}$ = 0.5774; wrong points times $e^{\alpha}$ = 1.7321; $Z = 0.866$.
8. Normalised weights: correct 1/12, wrong 1/4; the two wrong points hold half the weight.
9. Gradient boosting: fit residuals; $y = [2, 4, 6, 10]$ gives residuals $[-3.5, -1.5, 0.5, 4.5]$.
10. Advantages, the outlier weakness, and the notes' overstatements on overfitting and scaling. If asked as 7.5 + 7.5: (a) = points 1-6 (idea, formulas, round 1), (b) = points 7-10 (update, gradient boosting, advantages).

#### Q12. Explain random forests. How do they differ from bagging and a single tree?

1. Define: bagging of trees plus a random subset of m of p features at every split.
2. Draw Fig 3.28 (bootstrap rows, grow with m random features per node, store, B trees built?, vote or average).
3. Two randomnesses: rows (bootstrap) and features (per split).
4. Draw Fig 3.27 (two rows of four feature boxes; split 1 and split 2 use different pairs).
5. Choosing m: $\sqrt{p}$ for classification (p = 13 gives 3); $p/3$ for regression (p = 13 gives 4); check your library.
6. m = p means every split sees all features, and the forest equals bagging.
7. Prediction: vote for classes, average for numbers; never the mean of tree accuracies (the common error).
8. OOB error: each row is scored only by trees that did not see it; feature importance (impurity reduction or permutation).
9. Table: single tree, bagging and forest compared on rows, features per split, variance and interpretability.
10. Advantages, the interpretability cost, and the notes' wrong claim that forests are not used for regression. If asked as 7.5 + 7.5: (a) = points 1-6 (idea, figures, choosing m), (b) = points 7-10 (prediction, OOB, comparison, limits).

## Unit IV Techniques and Applications

Why machine learning must scale and how (faster algorithms, parallel and distributed training), Bayesian learning and inference (Bayes theorem, MAP, naive Bayes, belief networks, EM), and recent trends in learning and classification methods.

### 4.1 Scalable machine learning: need and challenges

A model that trains quickly on 10,000 rows may take far longer on 10 million rows, or may not even load into memory. (data bada, laptop chhota)

> **Definition: Scalable machine learning** is learning whose time, memory and communication cost grows at an acceptable rate as the data gets bigger (more samples, more features, more labels), using faster or approximate algorithms and/or many machines working in parallel.

#### Why scalability is needed

- **Data growth**: the class slides quote about 2.5 exabytes (= $2.5 \times 10^{18}$ bytes) added each day, and that almost 90% of the world's data was created in the past two years. These are the slide's own figures, not current numbers.
- The slides also quote Wal-Mart at more than 2.5 petabytes per hour, Twitter at 7 TB per day and Facebook at 10 TB per day. Quote them only as "the class slides quote...".
- Big data alone is not the problem: the algorithm has to finish in time and fit in memory. (time bhi, memory bhi)

**Fig 4.1 Â· The challenges listed on the class slides, grouped by size and by number of labels**

Diagram labels: Scalability challenges | Big data | (size) | Many samples | Many features | Does not fit in memory | Many labels | (categories) | Images: over 10,000 labels | Article tags: millions

Draw it: root box, two children (Big data, Many labels), three leaves under Big data and two under Many labels.

#### Challenges from the slides

- **Large number of samples**: a single pass over the data may already take too long.
- **Large number of features**: the slides' splice-site example has 10 million samples and 11 million features, and needs more than 1 TB of memory (the slide writes "> 1T memory").
- **Data does not fit in memory**: the full matrix cannot be loaded at once.
- **Large number of labels**: image classification with more than 10,000 labels; recommending tags for articles with millions of labels.
- **Graph methods**: some semi-supervised methods build an n Ã— n graph, which is huge when n is in millions.

#### Current ways out (from the slides)

**Fig 4.2 Â· The three remedies the class slides list for data that does not fit in memory**

Diagram labels: Swap between memory and disk | out-of-core: read the data in pieces | Online algorithms | learn from one sample (or a few) at a time | Parallel algorithms on distributed systems | many machines share the work

Draw it: three stacked rows, top to bottom in the order above; shade the bottom one.

#### Problem families the slides use

- **Regression**: line fitting, polynomial curve fitting, and stock price prediction. For stocks, the slides have more than 20,000 stocks and want a function $f$ with $x_{t+1} \approx f(x_t, x_{t-1}, \dots, x_{t-L})$, where $x_t$ holds the prices of all stocks on day $t$.
- **Recommender systems**: the **Netflix problem** is a users Ã— movies rating matrix in which most cells are empty; the task is to fill the empty cells. (khaali khaane bharne hain)
- **Collaborative filtering**: predict what you like from what similar users liked ("customers who bought this item also bought...").
- **Latent factor model**: each user and each movie gets a few hidden numbers (factors such as romance vs action, comedy vs horror). A predicted rating is the dot product $\hat{r}_{ui} = p_u \cdot q_i$.
- **Ranking**: order players from a subset of comparisons. By pair comparison (chess: A beats B, B beats C) or by group comparison (team games such as Halo or LoL, where the team is the item).
- **Semi-supervised learning**: use labelled and unlabelled data together. Label propagation spreads labels over a graph of all samples, which needs an $n \times n$ graph.

#### Stock prediction input (from the slides)

**Fig 4.3 Â· Stock prediction as a learning problem: past prices in, next-day prices out**

Diagram labels: Days | t-L | to | t | observed prices | input | Function | f | learned | output | Day | t+1 | predicted prices

Draw it: three boxes left to right, arrows labelled "input" and "output"; label the first box with the day range.

#### Challenge table

| Challenge | What it means | Slide example | Usual remedy |
|---|---|---|---|
| Many samples | Too many rows for one pass or one machine | 10 million samples | Online learning, SGD (4.2) |
| Many features | Very wide data matrix | 11 million features | Feature selection, dimensionality reduction (Unit III Â§3.4) |
| Data > memory | Whole data cannot be loaded | > 1 TB | Out-of-core, distributed storage |
| Many labels | One binary model per label | 1 million labels | Label-tree or ranking methods (4.4) |
| Huge rating matrix | Scoring every user is slow | Billions of users and items | Factor models, parallel scoring |
| n Ã— n graph | Memory grows with nÂ² | n above 1 million | Sampling, approximation |

#### Worked numericals (the slide arithmetic, recomputed)

> **Example A** Â· 1 million labels, traditional one-vs-rest (Python, rounded to 1 decimal)

> Training: $10^6$ binary problems Ã— 1 minute = $10^6$ minutes. $\dfrac{10^6}{60 \times 24} = 694.4$ days.

> Model size: $10^6$ models Ã— 1 MB = $10^6$ MB = 1 TB (decimal units, 1 TB = $10^6$ MB).

> Prediction for one test point: $10^6$ binary predictions Ã— $10^{-3}$ s = $1000$ s = 16.7 minutes.

> 694 days to train (694.4 rounded; the slide says 694), 1 TB of models, 1000 s per test point

> **Example B** Â· recommender: $m = 10^9$ items and $k = 500$ factors (the slide says $k > 500$), $10^9$ users (the slide says billions), 100 s per user

> One user's row of predictions: $m \times k = 10^9 \times 500 = 5 \times 10^{11}$ operations. The slide's "more than 100 seconds" implies about $5 \times 10^{9}$ operations per second (the slide does not state this rate).

> All users: $10^9 \times 100$ s = $10^{11}$ s. $\dfrac{10^{11}}{365.25 \times 24 \times 3600} = 3168.8$ years, which the slide rounds to about 3170 years.

> Memory: the slide's more than $10^{11}$ ratings and more than 1200 GB give about 12 bytes per rating. Check: $10^{11} \times 12$ bytes = $1.2 \times 10^{12}$ bytes = 1200 GB.

> One user: about 100 s. All users: about 3170 years, so scoring must be parallel

> **Mnemonic S-F-M-L**: **S**amples too many, **F**eatures too many, data does not fit in **M**emory, too many **L**abels.

> **Common mistake:** the slide heading "Multi-label (or multi-class) classification" treats the two as one. They differ. **Multi-class**: exactly one label from many (cat, dog or laptop). **Multi-label**: any set of labels for one item (cat AND laptop AND apple). The slide's tag-recommendation example is clearly multi-label (several tags per article). The slide does not say whether the 10,000-label image example is multi-class or multi-label.

> **Common mistake:** the slide says a stock model has "pL input variables". Its own formula takes $x_t$ and the L earlier days, which is L + 1 days, so the count is $p(L+1)$. The slide's $pL$ is right only if $x_t$ is left out.

> **Quick recall** Scalable ML = data too big for one machine's time or memory. Four challenges: samples, features, memory, labels. Three remedies: swap or online learning, parallel or distributed computing.

### 4.2 How ML is scaled: algorithms and systems

Huge data cannot be read in one go, so read it in small pieces and share the work among many machines. (chhote-chhote tukdon mein padho)

> **Definition: Scaling an ML method** means changing either the **algorithm** (faster optimisation, approximation) or the **system** (multi-core machines, clusters), so that training time and memory stay practical when the data is large.

**Fig 4.4 Â· The three approaches listed on the class slides**

Diagram labels: Level 1: faster optimisation algorithms | Level 2: approximation algorithms | Level 3: parallel and distributed computing

Draw it: three stacked rows, top to bottom in the order above; shade the bottom one.

#### Gradient-descent variants

For a line $\hat{y} = \beta_0 + \beta_1 x$, take the per-sample cost $J_i = \frac{1}{2}(\hat{y}_i - y_i)^2$. Its gradient is $\nabla J_i = (\hat{y}_i - y_i)\,(1,\ x_i)$, so $\frac{\partial J_i}{\partial \beta_0} = \hat{y}_i - y_i$ and $\frac{\partial J_i}{\partial \beta_1} = (\hat{y}_i - y_i)\,x_i$.

- **Batch gradient descent** uses all $m$ samples for each update: $\beta:= \beta - \alpha \frac{1}{m}\sum_{i=1}^{m} \nabla J_i$ Exact gradient, but one update needs a full pass over the data.
- **Stochastic gradient descent (SGD)** uses one sample per update: $\beta:= \beta - \alpha \nabla J_i$ Each update is cheap, so it suits data that arrives one row at a time. (ek row, ek update)
- **Mini-batch** uses $b$ samples per update (a set $B$): $\beta:= \beta - \alpha \frac{1}{b}\sum_{i \in B} \nabla J_i$ A middle path, and the usual choice on GPUs.

**Fig 4.5 Â· Three gradient-descent variants: how many samples one update uses**

Diagram labels: Batch | All | m | samples per update. Exact but slow per update. | Mini-batch | b | samples per update. Balanced. | SGD | One sample per update. Fast, noisy.

Draw it: three cards left to right, the middle one shaded.

**Fig 4.6 Â· SGD loop, one sample per update**

Diagram labels: Start | Initial | \beta_0 |, | \beta_1 |, learning rate | \alpha | Pick one sample | (x_i, y_i) | Compute | \hat{y}_i |, error and | \nabla J_i | Update | \beta:= \beta - \alpha \nabla J_i | Repeat for the next sample until converged | Stop

Draw it: oval, parallelogram, four process boxes top to bottom with the update box shaded, oval.

#### Worked example: 2 SGD steps, then one batch step, on the same 3 points

Data: $(x, y) = (1, 2), (2, 3), (3, 5)$. Learning rate $\alpha = 0.1$. Start at $\beta_0 = 0$, $\beta_1 = 0$. Values computed in Python, rounded to 3 decimals.

> **Example A** Â· two SGD steps (one sample each)

> Step 1, sample $(1, 2)$: $\hat{y} = 0 + 0 \times 1 = 0$; error $\hat{y} - y = -2$; $\nabla J = (-2)(1, 1) = (-2, -2)$. Update: $\beta_0 = 0 - 0.1(-2) = 0.2$, $\beta_1 = 0 - 0.1(-2) = 0.2$.

> Step 2, sample $(2, 3)$: $\hat{y} = 0.2 + 0.2 \times 2 = 0.6$; error $= 0.6 - 3 = -2.4$; $\nabla J = (-2.4)(1, 2) = (-2.4, -4.8)$. Update: $\beta_0 = 0.2 - 0.1(-2.4) = 0.44$, $\beta_1 = 0.2 - 0.1(-4.8) = 0.68$.

> After 2 SGD steps: $\beta_0 = 0.44$, $\beta_1 = 0.68$

> **Example B** Â· one batch update from $(0, 0)$ using all 3 samples

> Errors at $(0,0)$: $-2, -3, -5$. Sum of errors $= -10$. Sum of error Ã— $x$ $= (-2)(1) + (-3)(2) + (-5)(3) = -23$.

> Mean gradient $= \frac{1}{3}(-10, -23) = (-3.333, -7.667)$. Update: $\beta_0 = 0 - 0.1(-3.333) = 0.333$, $\beta_1 = 0 - 0.1(-7.667) = 0.767$.

> One batch update: $(\beta_0, \beta_1) = (0.333, 0.767)$

> **Example C** Â· the same batch gradient split over 2 mappers (MapReduce, see below)

> Mapper 1 (samples 1 and 2): partial sums $(-5, -8)$. Mapper 2 (sample 3): partial sums $(-5, -15)$.

> Reducer adds them: $(-10, -23)$. Divide by $m = 3$: $(-3.333, -7.667)$.

> Same gradient as Example B, so the same update. The split changes where the work runs, not the answer.

| Variant | Samples per update | Updates per pass ($m = 3$) | Noise in the gradient | Result after one update from $(0,0)$ |
|---|---|---|---|---|
| Batch | 3 | 1 | None (exact) | $(0.333,\ 0.767)$ |
| Mini-batch ($b = 2$, samples 1 and 2) | 2 | 1.5 | Medium | $(0.25,\ 0.4)$ |
| SGD (sample 1) | 1 | 3 | High | $(0.2,\ 0.2)$ |

#### Systems: data and model parallelism

- **Online learning**: the model is updated as each sample arrives and the data need not be stored. Useful for streams such as clicks or transactions.
- **Data parallelism**: split the **rows** across workers. Each worker holds a full copy of the model and computes gradients on its shard. Used when the data is big but the model fits in one machine.
- **Model parallelism**: split the **model** across machines (for example, layers 1-2 on one, layers 3-4 on another). Used when the model itself is too big for one machine's memory.
- **Parameter server**: a central store of the current $\beta$. Workers pull $\beta$, compute gradients on their shard and push them back; the server applies the update.
- **Synchronous** updates: the server waits for every worker before each update. Consistent, but the slowest worker sets the pace. **Asynchronous** updates: each worker pushes as soon as it is ready. No waiting, but a gradient may be based on an old $\beta$ (stale).

**Fig 4.7 Â· Data parallelism (top) and model parallelism (bottom); A and B are two machines**

Diagram labels: Data parallelism: split the rows | Shard 1 | Shard 2 | Shard 3 | Worker 1 | Worker 2 | Worker 3 | Sum gradients, update | each worker holds a full copy of the model | Model parallelism: split the model | Data batch | Layers 1-2 (A) | Layers 3-4 (B)

Draw it: top block: three shards, three workers, one sum box; bottom block: data box, then two model parts side by side.

#### MapReduce, Spark and hardware

- **MapReduce for ML**: a batch gradient is a sum over samples, so it splits naturally. **Map** computes partial gradient sums on each shard; **reduce** adds them up; divide by $m$ to get the mean. Worked in Example C above. The MapReduce model comes from the Dean and Ghemawat paper (2004).
- **Hadoop** (named on the slides) is an open-source implementation of the MapReduce idea. **Apache Spark** (UC Berkeley AMPLab, open-sourced 2010) keeps data in memory between steps, which suits iterative training. **Spark MLlib** is its library of distributed ML algorithms.
- **GPUs and TPUs**: chips with thousands of simple cores that do the same operation on many numbers at once, which fits matrix products in gradient computation.

**Fig 4.8 Â· MapReduce gradient step on the 3-point example (numbers from Example C)**

Diagram labels: Shards of data (samples 1-2 and sample 3) | Map: each shard gives partial sums, | (-5, -8) | and | (-5, -15) | Reduce: add partial sums, | (-10, -23) | Divide by | m = 3 |: mean gradient | (-3.333, -7.667) | Update | \beta | (same as batch GD)

Draw it: a vertical flow of five boxes, the first one a parallelogram; split the Map box into two small boxes side by side if you have room.

#### Approximation algorithms

- **Sampling**: train on a random subset of rows when the full data is too costly. Accept a small loss in accuracy for a big saving in time.
- **Hashing** (the hashing trick): map very many features into a fixed number of buckets, so the model size stays fixed.
- **Dimensionality reduction**: fewer features before learning (PCA, Unit III Â§3.5).

> **Mnemonic F-A-P**: **F**aster optimisation, **A**pproximation, **P**arallel or distributed.

> **Common mistake:** SGD is not a worse method on purpose. Each step uses one sample's estimate of the full gradient, so a single step is noisy, but the estimate is right on average. The mistake is to judge SGD by one step; judge it over many passes.

> **Common mistake:** parallel does not always mean faster. Machines must exchange gradients or parameters, and that communication costs time. For data that fits in one machine, a multi-core single machine can be the faster choice.

> **Quick recall** Batch = all samples per update; SGD = one; mini-batch = $b$. Data parallel splits rows, model parallel splits the model. MapReduce = partial sums (map) + add (reduce).

### 4.3 Recent trends in learning techniques

One large model can be trained once and then reused for many tasks, and some models can even create new data. (pehle se seekha hua model, phir naya kaam)

> **Definition: Recent trends in learning** are techniques that are central to ML: deep networks, reuse of pre-trained models, learning from unlabelled data, generative models, explaining predictions, learning on devices and learning from streams.

The landmarks here run to 2020; newer models keep building on the same ideas.

**Fig 4.9 Â· Timeline of landmark models and methods (2012-2020)**

Diagram labels: 2012 | AlexNet: deep convolutional network for images | 2014 | GANs: generator and discriminator (Goodfellow et al.) | 2015 | ResNet: very deep networks with skip connections | 2016 | LIME: explains one prediction; XGBoost: boosted trees | 2017 | Transformer; federated learning (Google); SHAP | 2018 | BERT: pre-trained transformer for text | 2020 | GPT-3: large language model; DDPM: diffusion models

Draw it: a vertical line, seven dots at equal gaps, year on the left of each dot, one short label on the right.

**Deep learning**: neural networks with many layers learn their own features from raw data.

  - **CNN** (convolutional network): for grid data such as images; small filters scan the picture. Example: tagging faces in photos.
  - **RNN and LSTM**: for sequences such as text, speech and time series. An LSTM keeps information over longer gaps. Example: next-word suggestion.
  - **Transformer**: attention lets each position look at all other positions, and training runs in parallel. Basis of BERT and the GPT models. Example: machine translation.
- **Transfer learning and fine-tuning**: reuse a model trained on a large dataset, keep its early layers and retrain the last layers on your small dataset. Why: far less labelled data and compute are needed. Example: a pre-trained image model adapted to classify 500 of your own photos.
- **Self-supervised learning**: the labels are made from the data itself. Hide a word and predict it; predict the next word. BERT (2018) is trained with masked-word prediction. Why: unlabelled data is plentiful and cheap.

**Generative models**: they learn to produce new data. Three families:

  - **GANs** (2014): a generator makes fake samples and a discriminator judges them; they train against each other.
  - **Diffusion models** (DDPM, Ho et al., 2020): learn to remove noise step by step; a new sample starts from pure noise.
  - **Large language models** (GPT-3, 2020): predict the next token of text; trained on very large text collections.
- **Deep reinforcement learning**: an agent learns actions that give the most reward through trial and error; a deep network represents the policy or value. Example: a game-playing agent or a robot arm. Why it matters: it learns from reward without labelled examples, and it suits problems where the right action is known only after a sequence of steps.
- **Federated learning** (McMahan et al., Google, 2017): the model is trained on devices and raw data never leaves the device. Only model updates are sent and averaged on a server. Why: privacy and bandwidth. Example: next-word suggestion on a phone keyboard.
- **AutoML**: automates model choice, feature engineering and hyperparameter search. Example: a tool tries many models with cross-validation and returns the best. Why: saves expert time; it still needs compute.
- **Explainable AI**: explains why a model predicted what it did. **LIME** (2016) fits a simple model near one prediction. **SHAP** (Lundberg and Lee, 2017) gives each feature a contribution using Shapley values from game theory. Example: a loan rejection, showing that income and past defaults pushed the score down.
- **Continual / online learning**: learn from a stream of data without forgetting old knowledge (forgetting is the risk). Example: a spam filter that keeps learning new spam styles.
- **Edge ML**: the model runs on the device (phone, camera, sensor) instead of a distant server. Less delay, less data sent, and it can work offline. Example: wake-word detection on a smart speaker.

**Fig 4.10 Â· Transfer learning and fine-tuning as a pipeline**

Diagram labels: Pre-trained model | trained on large data | keep early layers | Retrain last layers | fine-tuning | small data | New task | your own classes

Draw it: three boxes left to right, labelled arrows "keep early layers" and "small data"; shade the last box.

#### Why it matters: a classic check

- Deep networks need a lot of data. On small tables of rows and columns, tree ensembles from Unit III are often competitive. (har naya tool har kaam ka nahi)
- A trend is a tool. Compare it on your data with a simple baseline before you choose it.

> **Mnemonic G-D-L**: the three generative models: **G**ANs, **D**iffusion models, **L**arge language models.

> **Common mistake:** "self-supervised" does not mean "unsupervised with no training signal". The training target comes from the data (a hidden word, the next word), so the model is still trained with a loss function.

> **Quick recall** Deep learning (CNN, RNN/LSTM, Transformer); transfer learning reuses a model; self-supervised learning makes labels from data; GANs, diffusion and LLMs generate; federated learning keeps data on devices; LIME and SHAP explain.

### 4.4 Recent trends in classification methods

One classifier does not fit all data: a table, a photo and a text message each need a different tool. (sahi tool, sahi data)

> **Definition: Modern classification methods** are stronger or newer ways to predict a class label: gradient-boosted trees for tables, deep networks for images and text, and methods built for few labels, very many labels and imbalanced classes.

**Fig 4.11 Â· Rough guide: the type of data points to the family of classifier**

Diagram labels: Choose a classifier | Tabular data | (rows and columns) | Gradient-boosted trees | XGBoost, LightGBM, CatBoost | Images | CNN | Text | Transformer | e.g. BERT, fine-tuned | Very few labels | Few-shot, semi-supervised, active learning

Draw it: root box, four children, one leaf under each child.

- **Gradient-boosted trees**: many small decision trees added one after another, each fixing the errors of the last (boosting, Unit III Â§3.11). **XGBoost** (2016) adds regularisation; **LightGBM** (Microsoft, 2017) grows trees leaf-wise for speed; **CatBoost** (Yandex, 2017) handles categorical columns directly. Strong on tabular data.
- **Deep neural classifiers**: a **CNN** for images (the slides mention image classification with more than 10,000 labels); a **transformer** such as **BERT** (2018) for text, fine-tuned on a labelled set.
- **Ensembles and stacking**: stacking trains a meta-model that learns how to combine the predictions of several base classifiers (Unit III Â§3.9 covers voting; bagging is Â§3.10).
- **Semi-supervised learning**: uses a few labels plus many unlabelled points. Label propagation spreads labels over a similarity graph (its cost is the n Ã— n graph of 4.1); self-training adds the model's confident predictions as new labels.
- **Active learning**: the model asks a human to label the points it is least sure about, so a small labelling budget goes further.
- **Extreme multi-label classification**: one item can have many labels out of millions (article tags, from 4.1). Training one binary model per label is too slow, so methods share parameters across labels or search a label tree, and rank the top-k labels.
- **Few-shot classification**: learn a class from only a handful of labelled examples. **Zero-shot classification**: classify a class that was never in the training set, using a text description or a shared embedding space.
- **Explainability**: LIME and SHAP (from 4.3) explain why a classifier chose a label; this matters in credit and medical decisions.

#### Imbalanced data

When one class is rare (fraud, disease), accuracy hides the failure. Three remedies:

- **SMOTE** (Chawla et al., 2002): create synthetic minority samples by interpolating between a minority point $a$ and one of its minority neighbours $b$: $x_{new} = a + t\,(b - a), \qquad 0 \le t \le 1$
- **Class weights**: make a mistake on a rare class cost more in the loss. A common "balanced" weight is $w_c = \dfrac{N}{K\,n_c}$ ($N$ samples, $K$ classes, $n_c$ samples in class $c$).
- **Better metrics**: use precision, recall and F1 for the rare class instead of accuracy.

**Fig 4.12 Â· SMOTE: the synthetic point lies on the line between two minority points**

Diagram labels: feature 1 | feature 2 | A (2, 2) | B (6, 4) | synthetic (4, 3), t = 0.5 | filled = minority, hollow = majority, square = synthetic

Draw it: two axes, two filled dots (A and B), a dashed line between them, a square at the midpoint, four hollow dots around them.

> **Example** Â· 1000 transactions, 1 fraud (Python, exact values)

> A model that always says "not fraud": accuracy $= \dfrac{999}{1000} = 99.9\%$. Its fraud recall $= \dfrac{0}{1} = 0$.

> Balanced weights: $w_{normal} = \dfrac{1000}{2 \times 999} = 0.5005$, $w_{fraud} = \dfrac{1000}{2 \times 1} = 500$. A missed fraud now costs about 1000 times a missed normal case.

> SMOTE with $a = (2, 2)$, $b = (6, 4)$: $t = 0.5$ gives $(4, 3)$; $t = 0.25$ gives $(3, 2.5)$.

> 99.9% accuracy with zero fraud caught, so judge by recall. Balanced weight of fraud = 500.

#### Classic versus modern classifiers

| Aspect | Classic (KNN, decision tree, naive Bayes, logistic regression, SVM) | Modern (gradient-boosted trees, deep networks, transformers) |
|---|---|---|
| Features | Often hand-made | Deep networks learn them from raw data |
| Data needed | Works on small data | Deep networks need a lot; boosting works on medium tables |
| Interpretability | Easy to inspect (tree, linear weights) | Harder; needs LIME or SHAP |
| Compute | Low | High for deep networks (GPUs) |
| Typical role | Simple baseline, fast to try | Top accuracy on tables, images and text |

> **Mnemonic S-W-M** for imbalance: **S**MOTE or resampling, class **W**eights, judge by **M**etrics (precision, recall, F1), not accuracy.

> **Common mistake:** a high accuracy on rare-event data is not a good model. The 99.9% accuracy above came from a model that never predicts fraud.

> **Quick recall** Tables: gradient boosting (XGBoost, LightGBM, CatBoost). Images: CNN. Text: transformer (BERT). Few labels: semi-supervised, active, few-shot. Imbalance: SMOTE, class weights, F1.

### 4.5 Bayesian learning and Bayes theorem

Every new piece of evidence changes what we believe; Bayesian learning is simply a rule for how much to change it. (pehle ka andaaza + naya saboot = naya andaaza)

> **Definition: Bayesian learning** treats each hypothesis $h$ as having a **probability**. Training data $D$ updates that probability using **Bayes' theorem**: $P(h \mid D) = \frac{P(D \mid h)\,P(h)}{P(D)}$

**Fig 4.13 Â· Bayesian learning as a belief-update loop: prior + data gives posterior**

Diagram labels: Start | Prior belief P(h) and training data D | Likelihood P(D | h) for each hypothesis h | Multiply: P(D | h) Ã— P(h) | Divide by evidence P(D) | Posterior P(h | D) | Stop (posterior is the new belief)

Draw it: oval, parallelogram, three process boxes, a highlighted box, oval.

- **Prior** $P(h)$: belief in $h$ before seeing the data.
- **Likelihood** $P(D \mid h)$: probability of seeing this data if $h$ were true.
- **Evidence** $P(D)$: probability of the data over all hypotheses; it is the same for every $h$, so it only normalises the result.
- **Posterior** $P(h \mid D)$: the updated belief after the data.

#### Why Bayesian learning is useful (Mitchell's list of features)

- **Incremental**: each training example can raise or lower the probability of a hypothesis; no example is thrown away.
- **Prior knowledge** can be combined with the observed data (the prior is where expert knowledge goes).
- **Probabilistic output**: it gives a probability for each prediction, not only a yes/no.
- **Combines hypotheses**: a new instance can be classified by weighing the predictions of several hypotheses by their probability.
- **Standard of comparison**: even when it is too costly to compute, it defines the best possible decision.

> **Mnemonic I-P-P-C-S**: **I**ncremental, **P**rior knowledge, **P**robabilistic output, **C**ombines hypotheses, **S**tandard of comparison.

#### Three probability rules you must use

- **Product rule**: $P(A, B) = P(A \mid B)\,P(B)$.
- **Sum rule**: $P(A) = P(A, B) + P(A, \lnot B)$.
- **Total probability**: if $B_1, \dots, B_n$ cover every case, $P(A) = \sum_i P(A \mid B_i)\,P(B_i)$; this gives the evidence $P(D)$ in the theorem.

**Fig 4.14 Â· Probability tree: multiply along a branch (product rule), add the branches that give "Test +" (sum rule)**

Diagram labels: All patients | Cancer | P = 0.008 | Test + | 0.98 â†’ 0.00784 | Test âˆ’ | 0.02 â†’ 0.00016 | No cancer | P = 0.992 | 0.03 â†’ 0.02976 | 0.97 â†’ 0.96224

Draw it: root, two branches, two sub-branches each; write the product at each leaf.

> **Example** (computed in Python, 4 decimals) Â· A test for a disease. $P(\text{cancer}) = 0.008$, $P(+ \mid \text{cancer}) = 0.98$, $P(+ \mid \lnot\text{cancer}) = 0.03$. A patient tests positive. Find $P(\text{cancer} \mid +)$.

> Prior and complement: $P(\lnot\text{cancer}) = 1 - 0.008 = 0.992$

> Product rule: $P(+ \mid \text{cancer})\,P(\text{cancer}) = 0.98 \times 0.008 = 0.00784$ and $P(+ \mid \lnot\text{cancer})\,P(\lnot\text{cancer}) = 0.03 \times 0.992 = 0.02976$

> Evidence (sum rule): $P(+) = 0.00784 + 0.02976 = 0.0376$

> Bayes: $P(\text{cancer} \mid +) = \dfrac{0.00784}{0.0376} = 0.2085$; and $P(\lnot\text{cancer} \mid +) = 0.7915$

> $P(\text{cancer} \mid +) \approx 0.21$. A positive test raises the chance from 0.8% to about 21%, not to 98%.

> **Common mistake:** the test's accuracy $P(+ \mid \text{cancer}) = 0.98$ is **not** the answer. The answer is the posterior $P(\text{cancer} \mid +)$; the 0.98 is the likelihood, and the small prior (0.008) pulls the posterior down.

| Term | Symbol | Cancer example |
|---|---|---|
| Prior | $P(\text{cancer})$ | 0.008 |
| Likelihood | $P(+ \mid \text{cancer})$ | 0.98 |
| Evidence | $P(+)$ | 0.0376 |
| Posterior | $P(\text{cancer} \mid +)$ | 0.2085 |

> **Quick recall** Posterior = likelihood Ã— prior Ã· evidence; evidence = sum over all cases (total probability); a positive test on a rare disease still leaves the posterior low.

### 4.6 MAP and ML hypotheses, Bayes optimal classifier

Two ways to pick "the best hypothesis": pick the most probable one (MAP), or pick the one that makes the data most likely (ML). (sabse zyada sambhavit kaun, ya data ko sabse zyada kaun samjha sakta hai)

> **Definition:** The **MAP hypothesis** is the hypothesis with the highest posterior: $h_{MAP} = \arg\max_{h \in H} P(h \mid D) = \arg\max_{h \in H} P(D \mid h)\,P(h)$ The **ML hypothesis** ignores the prior: $h_{ML} = \arg\max_{h \in H} P(D \mid h)$

**Fig 4.15 Â· Brute-force MAP learning: score every hypothesis, output the best**

Diagram labels: Start | Hypothesis space H and training data D | For each h in H: compute P(D | h) Ã— P(h) | Divide every score by P(D) (or simply compare them) | Output the h with the largest value: h_MAP | Stop

Draw it: oval, parallelogram, three process boxes, highlighted output box, oval.

#### Brute-force MAP learning (steps)

1. For each hypothesis $h$ in $H$, calculate the posterior $P(h \mid D) = \dfrac{P(D \mid h)\,P(h)}{P(D)}$.
2. Output the $h_{MAP}$ with the largest posterior.

It is called "brute force" because every hypothesis in $H$ is scored. It is correct but slow when $H$ is large.

> **Example** (computed in Python, 4 decimals) Â· Hypotheses $h_1$ = cancer, $h_2$ = no cancer; the test result $D$ = positive. From the previous topic: $P(+ \mid \text{cancer}) = 0.98$, $P(\text{cancer}) = 0.008$, $P(+ \mid \lnot\text{cancer}) = 0.03$.

> Score of $h_1$: $P(+ \mid h_1)\,P(h_1) = 0.98 \times 0.008 = 0.00784$

> Score of $h_2$: $P(+ \mid h_2)\,P(h_2) = 0.03 \times 0.992 = 0.02976$

> Normalise (divide by $P(+) = 0.0376$): $P(h_1 \mid +) = 0.2085$, $P(h_2 \mid +) = 0.7915$

> $h_{MAP} = \lnot\text{cancer}$ (score 0.02976 beats 0.00784)

#### When is MAP the same as ML?

- If every hypothesis has the same prior, $P(h_i) = P(h_j)$, the prior is a constant and $h_{MAP} = h_{ML}$.
- Same example with **equal priors** (0.5 each): scores become $0.98 \times 0.5 = 0.49$ and $0.03 \times 0.5 = 0.015$. The ML answer is "cancer" (0.98 is the larger likelihood).
- So a strong prior (like the 0.008 for cancer) can flip the answer; ML does not see it.

> **Mnemonic ML = Max Likelihood (no prior)**; **MAP = Max A Posteriori (prior + likelihood)**. MAP adds one thing: the prior.

#### Bayes optimal classifier

MAP picks one hypothesis and uses its answer. The **Bayes optimal classifier** asks every hypothesis for its vote, weighted by its posterior: $v_{OB} = \arg\max_{v_j \in V} \sum_{h_i \in H} P(v_j \mid h_i)\,P(h_i \mid D)$

**Fig 4.16 Â· Bayes optimal vote: the single best hypothesis (h1) says +, but the weighted majority says âˆ’**

Diagram labels: h1 | posterior 0.4 | says | + | adds 0.4 to + | h2 | posterior 0.3 | âˆ’ | adds 0.3 to âˆ’ | h3 | Sum for +: 0.4 | vs | Sum for âˆ’: 0.6 â†’ answer âˆ’

Draw it: three cards with posteriors and votes, then one chain comparing the two sums.

> **Example** (Mitchell's textbook example) Â· Three hypotheses with posteriors $P(h_1 \mid D) = 0.4$, $P(h_2 \mid D) = 0.3$, $P(h_3 \mid D) = 0.3$. $h_1$ predicts $+$; $h_2$ and $h_3$ predict $-$. Classify the new instance.

> $h_{MAP} = h_1$ (highest posterior 0.4), so MAP says $+$

> Vote for $+$: $P(+ \mid h_1)\,P(h_1 \mid D) = 1 \times 0.4 = 0.4$; vote for $-$: $P(- \mid h_2)\,P(h_2 \mid D) + P(- \mid h_3)\,P(h_3 \mid D) = 0.3 + 0.3 = 0.6$

> Compare: $0.6 \gt 0.4$

> Bayes optimal answer = $-$ (about 60% weight), although $h_{MAP}$ says $+$

> **Common mistake:** "the best hypothesis gives the best answer". Not always: $h_{MAP}$ is the best single hypothesis, but the Bayes optimal classifier can disagree with it. Check the weighted vote, not just the top hypothesis.

#### Gibbs algorithm (cheap approximation)

- Pick one hypothesis at random, with probability equal to its posterior, and use its prediction.
- No need to score every vote, so it is cheap; its expected error is bounded at twice that of the Bayes optimal classifier (Mitchell, Machine Learning, ch. 6).

| Method | Uses prior? | Output | Cost |
|---|---|---|---|
| ML | No | One hypothesis, max $P(D \mid h)$ | Score each $h$ (likelihood only) |
| MAP | Yes | One hypothesis, max $P(D \mid h)P(h)$ | Score each $h$ |
| Bayes optimal | Yes | Weighted vote of all $h$; best overall answer | Highest (every $h$ votes) |
| Gibbs | Yes | Prediction of one random $h$ (posterior-weighted) | Low, approximate |

> **Quick recall** $h_{MAP}$ = likelihood Ã— prior, max; $h_{ML}$ = likelihood only; equal priors make them equal; Bayes optimal = posterior-weighted vote, which can differ from $h_{MAP}$.

### 4.7 Naive Bayes classifier (Bayesian view)

Naive Bayes asks, for each class, "how common is this class, and how typical is each feature of the new item for it?", then multiplies. (class kitni common hai + har feature kitna milta hai = multiply karo)

> **Definition:** The **Naive Bayes classifier** assigns the most probable class $v_{NB}$ for attribute values $a_1, \dots, a_n$, assuming the attributes are **conditionally independent given the class**: $v_{NB} = \arg\max_{v_j \in V} P(v_j) \prod_i P(a_i \mid v_j)$

#### Where the formula comes from (three lines)

1. Bayes: $v_{MAP} = \arg\max_{v_j} P(v_j \mid a_1, \dots, a_n) = \arg\max_{v_j} P(a_1, \dots, a_n \mid v_j)\,P(v_j)$ (the evidence is the same for every class, so it is dropped).
2. Naive assumption: $P(a_1, \dots, a_n \mid v_j) = \prod_i P(a_i \mid v_j)$.
3. Substitute: $v_{NB} = \arg\max_{v_j} P(v_j)\prod_i P(a_i \mid v_j)$.

**Fig 4.17 Â· Naive Bayes procedure for the PlayTennis table: count, multiply, decide**

Diagram labels: Start | Training table (14 days) and new day x | Count rows: P(v_j) = class count / 14 | Multiply prior Ã— all conditional probabilities, per class | Stop

Draw it: oval, parallelogram, three process boxes, highlighted decision box, oval.

> **Mnemonic C-P-M-D**: **C**ount the rows, **P**rior first, **M**ultiply the likelihoods, **D**ecide by the larger product.

#### The PlayTennis example (Mitchell, 14 days)

Table: Outlook, Temperature, Humidity, Wind and PlayTennis for days D1 to D14 (9 Yes, 5 No). New day: **Outlook = Sunny, Temperature = Cool, Humidity = High, Wind = Strong**. Predict PlayTennis.

| Attribute value | Count in Yes (of 9) | Count in No (of 5) | P(value \| Yes) | P(value \| No) |
|---|---|---|---|---|
| Outlook = Sunny | 2 | 3 | $2/9$ | $3/5$ |
| Temperature = Cool | 3 | 1 | $3/9$ | $1/5$ |
| Humidity = High | 3 | 4 | $3/9$ | $4/5$ |
| Wind = Strong | 3 | 3 | $3/9$ | $3/5$ |
| Prior | $P(\text{Yes}) = 9/14$, $P(\text{No}) = 5/14$ |  |  |  |

> **Worked example** (computed in Python; the class notes give the same products, 4 decimals) Â· PlayTennis for Sunny, Cool, High, Strong

> Yes: $P(\text{Yes}) \prod_i P(a_i \mid \text{Yes}) = \dfrac{9}{14} \times \dfrac{2}{9} \times \dfrac{3}{9} \times \dfrac{3}{9} \times \dfrac{3}{9} = 0.0053$

> No: $P(\text{No}) \prod_i P(a_i \mid \text{No}) = \dfrac{5}{14} \times \dfrac{3}{5} \times \dfrac{1}{5} \times \dfrac{4}{5} \times \dfrac{3}{5} = 0.0206$

> Decision: $0.0206 \gt 0.0053$, so $v_{NB} = \text{No}$

> Normalised (divide by the sum $0.0206 + 0.0053 = 0.0259$): $P(\text{No} \mid x) = 0.0206 / 0.0259 = 0.795$; $P(\text{Yes} \mid x) = 0.205$

> PlayTennis = **No**, with probability about 0.795

**Fig 4.18 Â· The two unnormalised scores as bars: No wins by about four to one**

Diagram labels: Yes | 0.0053 â†’ 0.205 | No | 0.0206 â†’ 0.795 | bar = unnormalised product (No bar = 300 px)

Draw it: two horizontal bars, the No bar about four times longer; label each with its score.

> **Common mistake:** counting $P(\text{Sunny} \mid \text{Yes})$ over all 14 rows. It is counted inside the Yes rows only: 2 of 9, not 2 of 14. Divide by the count of that class.

#### Zero counts and the m-estimate

If a value never occurs in a class, its count is 0. One zero makes the whole product 0, so that class can never win. The **m-estimate** fixes this: $P(a_i \mid v_j) = \frac{n_c + m\,p}{n + m}$ where $n$ = rows in the class, $n_c$ = rows with that value, $p$ = prior estimate $1/k$ ($k$ = number of values of that attribute), and $m$ = equivalent sample size (here $m = 2$).

> **Worked example** (computed in Python, 4 decimals) Â· New day: Outlook = Overcast, Temperature = Cool, Humidity = High, Wind = Strong. $k$ = 3 for Outlook and Temperature, 2 for Humidity and Wind; $m = 2$.

> Plain counts, class No: $P(\text{Overcast} \mid \text{No}) = 0/5 = 0$, so the whole No product is $0$.

> m-estimate, No: $P(\text{Overcast} \mid \text{No}) = \dfrac{0 + 2 \times (1/3)}{5 + 2} = 0.0952$; Cool $= (1 + 2/3)/7 = 0.2381$; High $= (4 + 1)/7 = 0.7143$; Strong $= (3 + 1)/7 = 0.5714$

> Product No $= \dfrac{5}{14} \times 0.0952 \times 0.2381 \times 0.7143 \times 0.5714 = 0.0033$

> Product Yes (same smoothing): $\dfrac{9}{14} \times 0.4242 \times 0.3333 \times 0.3636 \times 0.3636 = 0.0120$

> Normalised: Yes $= 0.7843$, No $= 0.2157$ â†’ PlayTennis = **Yes**

> **Common mistake:** the plain rule says "No" is impossible for this day (score 0), which is a false certainty caused by one missing count. Smoothing gives every value a small non-zero chance. Apply the same smoothing to **both** classes, or the comparison is unfair.

#### Why "naive" still works

- The independence assumption is usually false, but the classifier only needs the **largest** class score to be right, not the exact probabilities.
- Each feature's probability is estimated from its own counts, so training is one pass over the table.
- Naive Bayes only needs the right RANKING of the class scores, not exact probabilities, so the winning class is often still correct even when the independence assumption is false.

> **Quick recall** $v_{NB} = \arg\max P(v_j)\prod P(a_i \mid v_j)$; count within each class; a zero count kills the product, so use the m-estimate $(n_c + mp)/(n + m)$ with $p = 1/k$, $m$ = equivalent sample size.

### 4.8 Bayesian belief networks

A belief network draws only the "who directly affects whom" arrows, and then the whole joint probability follows from a few small tables. (kaun kisse seedha depend karta hai, bas woh arrows; baaki sab multiply se)

> **Definition:** A **Bayesian belief network (BBN)** is a directed acyclic graph (DAG) in which each node is a variable, each arc says "conditionally independent of non-descendants given the parents", and each node has a **conditional probability table (CPT)** $P(\text{node} \mid \text{Parents})$.

#### Conditional independence (the idea behind the arcs)

- $X$ is conditionally independent of $Y$ given $Z$ when $P(X \mid Y, Z) = P(X \mid Z)$ for all values; written short as $P(X \mid Y, Z) = P(X \mid Z)$.
- Once the parents are known, the non-descendants add nothing: in the network below, once Storm and BusTourGroup are known, Lightning and Thunder give no extra information about Campfire.
- Naive Bayes is the special case where every attribute's only parent is the class.

**Fig 4.19 Â· Bayesian network (Mitchell's storm example): Campfire's parents are Storm and BusTourGroup**

Diagram labels: Storm | BusTourGroup | Lightning | Campfire | Thunder | ForestFire

Draw it: six ovals (two on top, two in the middle, two at the bottom), arrows from parents to children.

#### Campfire's CPT (from the class-note table)

| Storm (S) | BusTourGroup (B) | P(Campfire = True) | P(Campfire = False) |
|---|---|---|---|
| True | True | 0.4 | 0.6 |
| True | False | 0.1 | 0.9 |
| False | True | 0.8 | 0.2 |
| False | False | 0.2 | 0.8 |

> **Common mistake:** reading a CPT row-wise. The two entries for each parent combination (0.4 and 0.6) add to 1 because they are the two outcomes of Campfire under **one** parent setting, not one row of the table.

#### Joint probability: the chain rule for networks

- The joint probability of any full assignment is the product of each node's CPT entry given its parents: $P(y_1, \dots, y_n) = \prod_{i=1}^{n} P(y_i \mid Parents(Y_i))$
- With 6 Boolean variables there are $2^6 = 64$ joint values; the network needs far fewer numbers, one small table per node.

> **Worked example** (computed in Python, 4 decimals) Â· Priors are **not** given in the class notes, so assume $P(S = T) = 0.2$ and $P(B = T) = 0.5$ for this example only. Find $P(S, B, C)$ and $P(C = T)$.

> $P(S = T, B = T, C = T) = P(S = T)\,P(B = T)\,P(C = T \mid S = T, B = T) = 0.2 \times 0.5 \times 0.4 = 0.0400$

> Sum over the four $(S, B)$ cases with $C = T$: $0.04 + 0.01 + 0.32 + 0.08$, where the terms are $(T,T)$: $0.2 \times 0.5 \times 0.4$; $(T,F)$: $0.2 \times 0.5 \times 0.1$; $(F,T)$: $0.8 \times 0.5 \times 0.8$; $(F,F)$: $0.8 \times 0.5 \times 0.2$

> $P(C = T) = 0.4500$ (given the assumed priors)

> **Common mistake:** treating the 0.2 and 0.5 as facts from the notes. They are assumed for this one example only; the notes give only the CPT of Campfire.

#### Inference: asking the network a question

**Fig 4.20 Â· Exact inference by summing out hidden variables**

Diagram labels: Start | Query variable (e.g. Campfire) and any observed evidence | List the hidden variables (not in the query, not observed) | Normalise over the query values | Stop

Draw it: oval, parallelogram, three process boxes, highlighted box, oval.

- **Exact inference**: sum out the hidden variables (as in the example). The class notes state that inference in an arbitrary network is NP-hard, so it becomes slow for large networks.
- **Approximate inference**: estimate the probability by repeated random sampling from the network (Monte Carlo); the answer is approximate but scales better.
- If every other variable is known exactly, inference is straightforward: read off one CPT.

#### Learning a belief network (class-note cases)

| Structure | Variables observed? | What to learn | Method (notes) |
|---|---|---|---|
| Given | All observed | CPT entries | Estimate each CPT entry from counts (straightforward) |
| Given | Some hidden | CPT entries | Gradient ascent on $\ln P(D \mid h)$ with respect to the CPT entries $w_{ijk}$ |
| Unknown | Any | Arcs and CPTs | Structure must be inferred from the training data (the notes name this case; no method given) |

> **Mnemonic C-G-I**: structure given and all **C**ounted (observed) â†’ count; some hidden â†’ **G**radient ascent; structure unknown â†’ **I**nfer it first.

> **Gradient ascent step** (class notes, form only) Â· $w_{ijk} \leftarrow w_{ijk} + \eta \sum_{d \in D} \dfrac{P_h(y_{ij}, u_{ik} \mid d)}{w_{ijk}}$, then renormalise so each CPT still sums to 1. $\eta$ is a small learning rate. The process converges to a **locally** maximum-likelihood hypothesis.

| Point | Naive Bayes | Bayesian belief network |
|---|---|---|
| Independence assumed | All attributes independent given the class | Only the stated arcs; partial independence |
| Structure | Fixed: class â†’ every attribute | Any DAG |
| Learning | Counts only | Counts (observed case) or gradient ascent (hidden case) |
| Inference | One product | Sum over hidden variables (can be NP-hard) |

> **Quick recall** BBN = DAG + one CPT per node; joint = product of $P(y_i \mid Parents)$; CPT columns sum to 1 per parent setting; hidden variables need gradient ascent.

### 4.9 The EM algorithm

When some values are hidden, guess them, fit the model, re-guess, and repeat until the estimates stop moving. (pehle andaaza lagao, phir fit karo, phir andaaza sudhaaro, jab tak sthir na ho)

> **Definition:** The **EM (Expectation-Maximisation) algorithm** finds a maximum-likelihood hypothesis when the data has **hidden variables**. It alternates an **E-step** (compute the expected value of each hidden variable under the current hypothesis) and an **M-step** (re-estimate the hypothesis as if those expected values were observed).

#### When is EM needed?

- Some variables are never observed directly, but the general form of their distribution is known.
- Typical case (class notes): data drawn from a **mixture of k Normal distributions**; we see the points x, not which Normal produced each point.
- The hidden variable is $z_{ij} = 1$ if instance $x_i$ came from the $j$ -th Normal, else 0. We only observe $x_i$.

> **Setup** (class-note special case) Â· $k$ Normal distributions with the same known variance $\sigma^2$, chosen with equal probability; hypothesis $h = (\mu_1, \dots, \mu_k)$ holds the means. Without hidden variables, the ML mean is simply the sample mean; with hidden variables, use EM.

**Fig 4.21 Â· EM loop: E-step, M-step, repeat until the means stop changing**

Diagram labels: Start | Initial means h = (Î¼1, Î¼2) and known Ïƒ | E-step: compute E[z_ij] for every point and every Normal | M-step: Î¼_j = Î£ E[z_ij] x_i / Î£ E[z_ij] | Converged? (means stop changing) | Stop: output h = (Î¼1, Î¼2)

Draw it: oval, parallelogram, two process boxes, decision box, oval; draw an arrow from "No" back up to the E-step.

#### The two formulas

1. **E-step**: $E[z_{ij}] = \frac{e^{-\frac{(x_i - \mu_j)^2}{2\sigma^2}}}{\sum_{n=1}^{k} e^{-\frac{(x_i - \mu_n)^2}{2\sigma^2}}}$ This is the probability that $x_i$ came from the $j$ -th Normal under the current means.
2. **M-step**: $\mu_j = \frac{\sum_{i=1}^{m} E[z_{ij}]\,x_i}{\sum_{i=1}^{m} E[z_{ij}]}$ A weighted mean: each point pulls the mean in proportion to its membership probability.

> **Common mistake:** in the exponent use $2\sigma^2$, not $2\sigma$. With Ïƒ = 2, the exponent denominator is $2 \times 2^2 = 8$, not $2 \times 2 = 4$.

#### Computed example: two Normals, Ïƒ = 2

Data $x$ = 1, 2, 3, 8, 9, 10; known $\sigma = 2$; start $\mu_1 = 4$, $\mu_2 = 6$ (values chosen by us, not from the notes). Computed in Python, 4 decimals.

> **Iteration 1, E-step** (worked for $x = 1$) Â· $(1-4)^2 = 9$, $e^{-9/8} = 0.3247$; $(1-6)^2 = 25$, $e^{-25/8} = 0.0439$

> $E[z_{11}] = \dfrac{0.3247}{0.3247 + 0.0439} = 0.8808$, so $E[z_{12}] = 1 - 0.8808 = 0.1192$

> The same calculation for all six points gives the table below (each row sums to 1).

| $x_i$ | $E[z_{i1}]$ | $E[z_{i2}]$ |
|---|---|---|
| 1 | 0.8808 | 0.1192 |
| 2 | 0.8176 | 0.1824 |
| 3 | 0.7311 | 0.2689 |
| 8 | 0.1824 | 0.8176 |
| 9 | 0.1192 | 0.8808 |
| 10 | 0.0759 | 0.9241 |
| Sum | 2.8069 | 3.1931 |

> M-step, $\mu_1$: $\sum E[z_{i1}]\,x_i \approx 8.00$, so $\mu_1 = 8.00 / 2.8069 = 2.8501$

> M-step, $\mu_2$: $\sum E[z_{i2}]\,x_i \approx 25.00$, so $\mu_2 = 25.00 / 3.1931 = 7.8294$

> After iteration 1: $\mu_1 \approx 2.8501$, $\mu_2 \approx 7.8294$ (moved towards the two groups {1, 2, 3} and {8, 9, 10})

> **Iteration 2** (brief) Â· With $\mu = (2.8501, 7.8294)$ the E-step gives $E[z_{i1}]$ = 0.9955, 0.9846, 0.9485 for x = 1, 2, 3 and 0.0352, 0.0104, 0.0030 for x = 8, 9, 10. The M-step gives $\mu_1 \approx 2.0876$, $\mu_2 \approx 8.8608$

> **Iterations 3 to 5** (computed in Python, 4 decimals) Â· iteration 3: $\mu_1 = 2.0298$, $\mu_2 = 8.9667$; iteration 4: $\mu_1 = 2.0280$, $\mu_2 = 8.9717$; iteration 5: $\mu_1 = 2.0280$, $\mu_2 = 8.9720$. The means settle at about 2.03 and 8.97 (close to, but not exactly, the group centres 2 and 9, because every point keeps a small share in the other cluster).

**Fig 4.22 Â· Data on a line with the means after iteration 2: each mean sits in the middle of its group**

Diagram labels: 0 | 12 | Iteration 2: Î¼1 = 2.0876, Î¼2 = 8.8608 | dots = data; dashed = iteration-2 means (x = 0 at 40 px)

Draw it: a number line from 0 to 12, six dots at 1, 2, 3, 8, 9, 10, two dashed marks near 2 and 9.

#### Convergence and limits

- Standard EM result: each iteration does not decrease the likelihood $P(D \mid h)$; the loop stops when the means stop changing (a fixed point).
- It converges to a **local** maximum, so the start values matter (here 4 and 6 gave the groups near 2 and 9).
- Use several random starts, or a good initial guess, to avoid a poor local answer.

| Point | k-means | EM (k Gaussians) |
|---|---|---|
| Assignment | Hard: each point belongs to one cluster (0 or 1) | Soft: each point has a probability for each Normal ($E[z_{ij}]$) |
| Model | Distance to centroid only | Normal distributions with variance $\sigma^2$ |
| Update | Mean of assigned points | Mean of all points, weighted by $E[z_{ij}]$ |
| Result | Local optimum | Local maximum of likelihood |

> **Mnemonic E-M**: **E**xpect the hidden values, then **M**aximise (re-estimate) with them; repeat.

> **Quick recall** E-step: membership probability with $2\sigma^2$ in the exponent; M-step: weighted mean $\sum E x / \sum E$; repeat until the means stop changing; local maximum only.

### 4.10 Bayesian inference

Bayesian inference never says "the answer is exactly this"; it keeps a whole range of possible values and sharpens it as data arrives. (har naye data ke saath vishwaas ki range tang hoti jaati hai)

> **Definition: Bayesian inference** updates a probability distribution over an unknown parameter $\theta$ using data $D$: $P(\theta \mid D) \propto P(D \mid \theta)\,P(\theta)$ The posterior is proportional to likelihood Ã— prior; the constant of proportionality is the evidence $P(D)$, which makes the posterior sum to 1.

**Fig 4.23 Â· Sequential updating: each posterior becomes the prior for the next batch of data**

Diagram labels: Prior | Beta(2, 2) | data 1 | (7 H, 3 T) | Posterior | Beta(9, 5) | more data | New posterior | becomes the next prior

Draw it: three boxes in a row with labelled arrows; write the Beta parameters inside the boxes.

#### Coin example (Beta prior, computed)

The coin's probability of heads is $\theta$. Prior belief: $\theta \sim \text{Beta}(2, 2)$ (symmetric, centred at 0.5). Data: 7 heads and 3 tails in 10 tosses.

> **Rule** (state it, do not derive it) Â· Beta prior $\text{Beta}(\alpha, \beta)$ with $h$ heads and $t$ tails gives the posterior $\text{Beta}(\alpha + h,\ \beta + t)$.

> Prior: $\text{Beta}(2, 2)$; prior mean $= 2/(2+2) = 0.5$

> Posterior: $\text{Beta}(2 + 7,\ 2 + 3) = \text{Beta}(9, 5)$

> Posterior mean (full Bayesian estimate): $\dfrac{9}{9 + 5} = \dfrac{9}{14} = 0.6429$

> MAP (mode of the posterior): $\dfrac{\alpha - 1}{\alpha + \beta - 2} = \dfrac{8}{12} = 0.6667$

> MLE (likelihood only, no prior): $\dfrac{7}{10} = 0.7000$

> Bayesian posterior mean $\approx 0.643$; MAP $\approx 0.667$; MLE $= 0.700$. The prior pulls the estimates towards 0.5.

**Fig 4.24 Â· Prior Beta(2, 2) and posterior Beta(9, 5) densities, plotted from computed points (peak of the posterior near Î¸ = 0.67)**

Diagram labels: Î¸ = 0.5 (prior mean) | 0 | 1 | dashed = prior Beta(2, 2) | solid = posterior Beta(9, 5)

Draw it: axis from 0 to 1, a symmetric hump at 0.5 (dashed), a taller hump shifted right with its peak near 0.67 (solid).

> **Common mistake:** treating the MAP (0.667) as the posterior mean (0.643). They are different summaries of the same Beta(9, 5) posterior; the mode is at $(\alpha-1)/(\alpha+\beta-2)$, the mean at $\alpha/(\alpha+\beta)$.

| Estimator | Uses prior? | What it returns | Coin value |
|---|---|---|---|
| MLE | No | Value that maximises $P(D \mid \theta)$ | 0.700 |
| MAP | Yes | Mode of the posterior | 0.667 |
| Full Bayesian | Yes | Whole posterior; predictions use its mean | 0.643 (mean); next toss P(heads) = 9/14 |

| Point | Frequentist | Bayesian |
|---|---|---|
| Unknown parameter $\theta$ | A fixed (unknown) number | A random variable with a distribution |
| Probability means | Long-run frequency of an event | Degree of belief, updated by data |
| Prior knowledge | Not used in the basic method | Used explicitly as $P(\theta)$ |
| Output | Point estimate, confidence interval | Posterior distribution (and any summary of it) |

#### Where Bayesian inference is used

- **Spam filtering**: the probability that a message is spam is updated as words are seen (naive Bayes is the simple version).
- **Medical diagnosis**: a test result updates the probability of a disease; the prior is the disease rate in the group.
- **A/B testing**: a belief about which version converts better is updated as visitors arrive.

> **Mnemonic MLE** = **L**ikelihood only; **MAP** = **M**ode of the posterior; **Bayes** = keep the whole posterior and use its **M**ean.

> **Quick recall** Posterior âˆ likelihood Ã— prior; Beta(Î±, Î²) + h heads, t tails â†’ Beta(Î± + h, Î² + t); MLE 0.70, MAP 0.667, posterior mean 0.643 in the coin example.

### 4.11 Short answers (1.5 marks)

- **1. What is scalable machine learning?**: ML whose time, memory and communication cost grows at an acceptable rate as the data grows (more samples, features or labels). It uses faster or approximate algorithms and/or many machines in parallel.

- **2. Why does one-vs-rest fail for 1 million labels?**: It needs 1 million binary models: about 694 days to train at 1 minute each, about 1 TB of models at 1 MB each, and about 1000 s per test point at $10^{-3}$ s each.

- **3. What is the difference between multi-class and multi-label classification?**: Multi-class: exactly one label out of many (cat, dog or laptop). Multi-label: a set of labels for one item (cat and laptop and apple). The slide's heading merges them; they are different.

- **4. What is a latent factor model?**: Each user and each item gets a few hidden factors (for example romance vs action). The predicted rating is the dot product of the user vector and the item vector, $\hat{r}_{ui} = p_u \cdot q_i$.

- **5. Differentiate ranking by pair comparison and by group comparison.**: Pair comparison: each result says one item beats another (chess). Group comparison: each result compares teams of items (team games such as LoL). Both ask for a ranking of all players from a subset of results.

- **6. Batch gradient descent versus stochastic gradient descent?**: Batch uses all $m$ samples per update: exact but slow per update. SGD uses one sample per update: fast and noisy, and it suits streams of data. Mini-batch uses $b$ samples, a middle path.

- **7. Differentiate data parallelism and model parallelism.**: Data parallelism splits the rows; each worker has a full copy of the model and the gradients are summed. Model parallelism splits the model across machines; used when the model is too big for one machine.

- **8. What is MapReduce for ML?**: A batch gradient is a sum over samples. Map computes partial gradient sums on each data shard; reduce adds them; dividing by $m$ gives the same mean gradient as a single machine.

- **9. What is transfer learning?**: Reuse a model trained on a large dataset: keep its early layers and retrain the last layers on a small dataset for a new task. It needs much less labelled data and compute.

- **10. What does self-supervised learning mean?**: The training labels are made from the data itself, for example hiding a word and predicting it (BERT's masked-word task, 2018). It uses unlabelled data.

- **11. What is federated learning?**: Training happens on devices and raw data never leaves them. Only model updates are sent to a server and averaged (McMahan et al., Google, 2017).

- **12. What do LIME and SHAP do?**: Both explain a model's prediction. LIME (2016) fits a simple model near one prediction. SHAP (Lundberg and Lee, 2017) gives each feature a contribution using Shapley values.

- **13. Why is accuracy misleading on imbalanced data?**: With 1 fraud in 1000 transactions, a model that always says "not fraud" has 99.9% accuracy and catches 0 frauds. Use precision, recall and F1 for the rare class.

- **14. What is SMOTE?**: It creates synthetic minority samples on the line between a minority point $a$ and a minority neighbour $b$: $x_{new} = a + t(b - a)$ with $0 \le t \le 1$ (Chawla et al., 2002).

- **15. What is Bayesian learning?**: Learning in which every hypothesis has a probability, and training data updates that probability with Bayes' theorem. Each example can raise or lower the belief in a hypothesis; prior knowledge is used directly.

- **16. Write Bayes' theorem for a hypothesis h and data D, and name the four parts.**: $P(h \mid D) = \dfrac{P(D \mid h)\,P(h)}{P(D)}$. Posterior $P(h \mid D)$ = likelihood $P(D \mid h)$ Ã— prior $P(h)$ Ã· evidence $P(D)$.

- **17. What is the difference between h_MAP and h_ML?**: $h_{MAP} = \arg\max P(D \mid h)P(h)$ uses the prior; $h_{ML} = \arg\max P(D \mid h)$ ignores it. They are equal when all hypotheses have the same prior.

- **18. What is the Bayes optimal classifier?**: It takes a vote over all hypotheses, each weighted by its posterior, and returns the class with the largest total weight. It can differ from the answer of the single best hypothesis h_MAP.

- **19. Give the naive Bayes classifier formula and its assumption.**: $v_{NB} = \arg\max P(v_j)\prod_i P(a_i \mid v_j)$. It assumes the attribute values are conditionally independent given the class.

- **20. Why is the m-estimate used in naive Bayes?**: A zero count makes the whole product zero. The m-estimate $(n_c + mp)/(n + m)$ gives a small non-zero probability, with $p = 1/k$ and $m$ the equivalent sample size.

- **21. Define conditional independence.**: X is conditionally independent of Y given Z when $P(X \mid Y, Z) = P(X \mid Z)$: once Z is known, Y adds no information about X.

- **22. What does a Bayesian belief network consist of?**: A directed acyclic graph whose nodes are variables and whose arcs show direct dependence, plus one conditional probability table (CPT) per node giving $P(\text{node} \mid \text{parents})$.

- **23. Write the joint probability formula for a belief network.**: $P(y_1, \dots, y_n) = \prod_{i=1}^{n} P(y_i \mid Parents(Y_i))$: the product of each node's CPT entry given its parents.

- **24. How is a belief network learned when some variables are hidden?**: By gradient ascent on $\ln P(D \mid h)$ with respect to the CPT entries $w_{ijk}$, renormalising after each step; it reaches a locally maximum likelihood answer.

- **25. When is the EM algorithm used?**: When the data has hidden variables whose general distribution is known, for example data from a mixture of k Normal distributions where we do not see which Normal produced each point.

- **26. What are the E-step and the M-step in EM?**: E-step: compute the expected value $E[z_{ij}]$ of each hidden variable under the current means. M-step: re-estimate each mean as the weighted average $\sum E[z_{ij}]\,x_i / \sum E[z_{ij}]$.

- **27. State the Beta update rule for a coin.**: A Beta($\alpha$, $\beta$) prior with h heads and t tails gives the posterior Beta($\alpha + h$, $\beta + t$). For a Beta(2, 2) prior and 7 heads in 10 tosses, the posterior is Beta(9, 5).

- **28. Compare MLE, MAP and the full Bayesian estimate for the coin.**: MLE = 7/10 = 0.700 (likelihood only); MAP = mode of Beta(9, 5) = 8/12 = 0.667; full Bayesian = posterior mean 9/14 = 0.643, which is also the predicted probability of heads for the next toss.

### 4.12 Long-answer frames (15 marks)

#### Q1. Why must machine learning be scalable? Explain the challenges with the 1-million-label example, and the remedies.

1. Define scalable ML: cost (time, memory, communication) grows at an acceptable rate as the data grows.
2. Data growth, as the class slides quote it: about 2.5 exabytes ($2.5 \times 10^{18}$ bytes) added each day. Attribute it: "the class slides quote...", dated.
3. Challenges: many samples; many features (splice-site: 10 million samples, 11 million features, more than 1 TB of memory); data does not fit in memory; many labels; n Ã— n graphs.
4. Draw Fig 4.1 (challenge tree: big data and many labels).
5. One-vs-rest on 1 million labels: $10^6$ minutes of training = 694.4 days; $10^6$ models Ã— 1 MB = 1 TB; $10^6 \times 10^{-3}$ s = 1000 s per test point.
6. Remedies from the slides: swap between memory and disk, online algorithms, parallel and distributed algorithms.
7. Draw Fig 4.2 (three remedies, stacked).
8. Problem families: stock prediction $x_{t+1} \approx f(x_t, \dots, x_{t-L})$ (Fig 4.3); recommenders (Netflix problem); ranking; semi-supervised learning.
9. Recommender check: one user needs $10^9 \times 500 = 5 \times 10^{11}$ operations (about 100 s at the slide's implied rate); all users take about $10^{11}$ s = 3168.8 years, so scoring must be parallel.
10. Conclusion: scalability needs faster algorithms and many machines together.
11. If asked as 7.5 + 7.5: (a) = points 1-4, (b) = points 5-9.

#### Q2. Explain batch, stochastic and mini-batch gradient descent with their update rules. Show the update on the points (1, 2), (2, 3), (3, 5).

1. Define gradient descent: $\beta:= \beta - \alpha \nabla$, a step against the gradient with learning rate $\alpha$.
2. For $\hat{y} = \beta_0 + \beta_1 x$ with $J_i = \frac{1}{2}(\hat{y}_i - y_i)^2$: $\nabla J_i = (\hat{y}_i - y_i)(1, x_i)$.
3. Batch: $\beta:= \beta - \alpha \frac{1}{m}\sum_{i=1}^{m} \nabla J_i$. Exact, but one full pass per update.
4. SGD: $\beta:= \beta - \alpha \nabla J_i$ for one sample. Cheap and noisy; suits streams of data.
5. Mini-batch: average over $b$ samples; the usual choice on GPUs.
6. Draw Fig 4.5 (three cards: batch, mini-batch, SGD) and Fig 4.6 (SGD loop).
7. Two SGD steps from (0, 0) with $\alpha = 0.1$: step 1 gives $(0.2, 0.2)$; step 2 gives $(0.44, 0.68)$.
8. One batch update from (0, 0): mean gradient $(-3.333, -7.667)$, so $(\beta_0, \beta_1) = (0.333, 0.767)$. Mini-batch with $b = 2$: $(0.25, 0.4)$.
9. Draw the comparison table: samples per update (batch 3, mini-batch 2, SGD 1), updates per pass (1, 1.5, 3), noise (none, medium, high).
10. Conclusion: batch is exact but slow per update; SGD is cheap per update; the choice depends on data size.
11. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-10.

#### Q3. How is a batch gradient computed on many machines? Explain data parallelism, model parallelism and MapReduce.

1. Define distributed training: the work is split across several machines.
2. Data parallelism: split the rows; each worker holds a full copy of the model; gradients are summed.
3. Draw Fig 4.7 (top panel: shards, workers, sum box).
4. Model parallelism: split the model across machines; used when the model is too big for one machine's memory.
5. Draw Fig 4.7 (bottom panel: data batch, layers 1-2 on A, layers 3-4 on B).
6. MapReduce for ML: map computes partial sums on each shard; reduce adds them; divide by $m$.
7. Numbers (samples (1, 2), (2, 3), (3, 5) at $\beta = (0, 0)$): mapper 1 gives $(-5, -8)$, mapper 2 gives $(-5, -15)$; reduce gives $(-10, -23)$; divided by 3 it is $(-3.333, -7.667)$, the same as one machine.
8. Draw Fig 4.8 (MapReduce flow, five boxes).
9. Parameter server holds $\beta$; synchronous updates wait for all workers; asynchronous updates may use stale parameters.
10. Name Hadoop, Apache Spark (open-sourced 2010) and MLlib, GPUs and TPUs. Common mistake: parallel is not always faster, because machines must exchange gradients.
11. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-10.

#### Q4. Describe recent trends in learning techniques. Give one example for each.

1. Name each trend with its landmark model and year (CNN and AlexNet 2012, Transformer 2017, BERT 2018, GPT-3 2020).
2. Deep learning: CNN for images; RNN and LSTM for sequences; transformer, with attention, behind BERT and GPT models.
3. Draw Fig 4.9 (vertical timeline of the landmark years).
4. Transfer learning and fine-tuning: keep the early layers of a pre-trained model and retrain the last layers on a small dataset.
5. Draw Fig 4.10 (pre-trained model, retrain last layers, new task).
6. Self-supervised learning: labels made from the data, for example masked-word prediction (BERT, 2018).
7. Generative models: GANs (2014), diffusion models (DDPM, Ho et al., 2020), large language models (GPT-3, 2020). Mnemonic G-D-L.
8. Federated learning (McMahan et al., Google, 2017): only model updates leave the device.
9. Explainable AI: LIME (2016) explains one prediction; SHAP (Lundberg and Lee, 2017) gives feature contributions. Also name AutoML, continual learning, edge ML and deep reinforcement learning in one line each.
10. Conclusion: a trend is a tool; compare it with a simple baseline on your data.
11. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-10.

#### Q5. Explain modern classification methods. How do you handle an imbalanced dataset?

1. Define modern classification methods: stronger or newer ways to predict a class label.
2. Gradient-boosted trees: XGBoost (2016), LightGBM (Microsoft, 2017), CatBoost (Yandex, 2017). Strong on tables.
3. Deep classifiers: a CNN for images (slides: more than 10,000 labels); BERT (2018), fine-tuned, for text.
4. Draw Fig 4.11 (tree: data type points to classifier family).
5. Semi-supervised learning (label propagation, self-training) and active learning (the model asks for the labels it is least sure about).
6. Extreme multi-label: one-vs-rest is too slow for 1 million labels (see 4.1), so share parameters or search a label tree.
7. Imbalance: 1 fraud in 1000. A model that always says "not fraud" has $999/1000 = 99.9\%$ accuracy and 0 recall.
8. Balanced weights: $w_{normal} = 0.5005$ and $w_{fraud} = 500$.
9. SMOTE: $x_{new} = a + t(b - a)$. With $a = (2, 2)$, $b = (6, 4)$, $t = 0.5$ gives $(4, 3)$. Draw Fig 4.12 (SMOTE: dashed line, square at the midpoint).
10. Draw the classic versus modern table; conclusion: judge the rare class by precision, recall and F1.
11. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-10.

#### Q6. Explain Bayes' theorem in Bayesian learning and solve a rare-disease test problem.

1. Definition: Bayesian learning gives each hypothesis a probability and updates it with data.
2. Write $P(h \mid D) = \dfrac{P(D \mid h)\,P(h)}{P(D)}$ and name prior, likelihood, evidence and posterior.
3. Explain evidence by total probability: $P(D) = \sum_h P(D \mid h)\,P(h)$.
4. Draw Fig 4.14 (probability tree: Cancer 0.008, Test + 0.98, Test + 0.03 for no cancer).
5. Given $P(\text{cancer}) = 0.008$, $P(+ \mid \text{cancer}) = 0.98$, $P(+ \mid \lnot\text{cancer}) = 0.03$.
6. Product rule: $0.98 \times 0.008 = 0.00784$; $0.03 \times 0.992 = 0.02976$.
7. Sum rule: $P(+) = 0.00784 + 0.02976 = 0.0376$.
8. Bayes: $P(\text{cancer} \mid +) = 0.00784 / 0.0376 = 0.2085 \approx 0.21$.
9. Conclusion: a positive test raises the chance from 0.8% to about 21%, not to 98%.
10. Common mistake to avoid: confusing the likelihood 0.98 with the posterior.
11. If asked as 7.5 + 7.5: (a) = points 1-4 (theorem and terms), (b) = points 5-9 (the numerical and conclusion).

#### Q7. What is the difference between h_MAP, h_ML and the Bayes optimal classifier? Illustrate with posteriors 0.4, 0.3 and 0.3.

1. MAP: the hypothesis with the highest posterior, $h_{MAP} = \arg\max P(D \mid h)P(h)$.
2. ML: the hypothesis with the highest likelihood, $h_{ML} = \arg\max P(D \mid h)$; the prior is ignored.
3. When all priors are equal, $h_{MAP} = h_{ML}$ (the prior is a constant).
4. Brute-force MAP: score every hypothesis, normalise, output the largest.
5. Draw Fig 4.15 (flow: score each h, output the highest).
6. Bayes optimal classifier: $v_{OB} = \arg\max_{v_j} \sum_{h_i} P(v_j \mid h_i)\,P(h_i \mid D)$, a weighted vote of all hypotheses.
7. Example: $h_1$ (0.4) predicts +; $h_2$ (0.3) and $h_3$ (0.3) predict âˆ’.
8. Vote for +: $0.4$; vote for âˆ’: $0.3 + 0.3 = 0.6$, so the answer is âˆ’.
9. Draw Fig 4.16 (three cards with posteriors and votes, then the two sums).
10. Conclusion: the single best hypothesis says +, but the Bayes optimal answer is âˆ’; the weighted vote is what minimises expected error.
11. If asked as 7.5 + 7.5: (a) = points 1-4 (MAP, ML, equal priors, brute force), (b) = points 5-10 (Bayes optimal and the example).

#### Q8. Explain naive Bayes and classify the day Sunny, Cool, High, Strong using the 14-day PlayTennis table.

1. Definition: naive Bayes picks $v_{NB} = \arg\max_{v_j} P(v_j)\prod_i P(a_i \mid v_j)$.
2. Derivation: Bayes' theorem gives $P(a_1,\dots,a_n \mid v_j)P(v_j)$; the conditional independence assumption turns the joint into a product.
3. Draw Fig 4.17 (count, prior, multiply, decide).
4. Priors from the table: $P(\text{Yes}) = 9/14$, $P(\text{No}) = 5/14$.
5. Conditional probabilities counted inside each class: Sunny 2/9 and 3/5; Cool 3/9 and 1/5; High 3/9 and 4/5; Strong 3/9 and 3/5.
6. Yes product: $\frac{9}{14} \times \frac{2}{9} \times \frac{3}{9} \times \frac{3}{9} \times \frac{3}{9} = 0.0053$.
7. No product: $\frac{5}{14} \times \frac{3}{5} \times \frac{1}{5} \times \frac{4}{5} \times \frac{3}{5} = 0.0206$.
8. Decision: No; normalised $P(\text{No} \mid x) = 0.0206 / 0.0259 = 0.795$.
9. Zero counts: explain the m-estimate $(n_c + mp)/(n+m)$ and its effect on a zero count.
10. Draw Fig 4.18 (two bars: No about four times the Yes bar).
11. If asked as 7.5 + 7.5: (a) = points 1-2 and 3-4 (formula and table), (b) = points 5-10 (numericals and the m-estimate).

#### Q9. Explain Bayesian belief networks: representation, joint probability and learning.

1. Definition: a DAG of variables plus one conditional probability table per node.
2. Conditional independence: a node is independent of its non-descendants given its parents.
3. Draw Fig 4.19 (six nodes: Storm, BusTourGroup, Lightning, Campfire, Thunder, ForestFire).
4. Show the CPT of Campfire: $P(C \mid S, B) = 0.4, 0.1, 0.8, 0.2$ for (T,T), (T,F), (F,T), (F,F).
5. Joint probability: $P(y_1,\dots,y_n) = \prod_i P(y_i \mid Parents(Y_i))$.
6. Assumed priors $P(S) = 0.2$, $P(B) = 0.5$: $P(S,B,C) = 0.2 \times 0.5 \times 0.4 = 0.04$; $P(C) = 0.45$.
7. Inference: exact by summing out hidden variables (NP-hard in general); approximate by sampling.
8. Draw Fig 4.20 (flow: query, hidden variables, sum, normalise).
9. Learning: structure and all variables known, count; hidden variables, gradient ascent on $\ln P(D \mid h)$; structure unknown, infer it.
10. Conclusion: a BBN is more flexible than naive Bayes because it keeps only the dependencies that exist.
11. If asked as 7.5 + 7.5: (a) = points 1-4 (structure and CPT), (b) = points 5-10 (joint, inference, learning).

#### Q10. Explain the EM algorithm with a two-Normal example (Ïƒ = 2, start means 4 and 6, data 1, 2, 3, 8, 9, 10).

1. Definition: EM finds a maximum-likelihood hypothesis when some variables are hidden.
2. Setup: mixture of k Normals with equal known variance; $z_{ij}$ hidden.
3. Draw Fig 4.21 (E-step, M-step, converged? decision).
4. E-step: $E[z_{ij}] = e^{-(x_i-\mu_j)^2/2\sigma^2} / \sum_n e^{-(x_i-\mu_n)^2/2\sigma^2}$; here $2\sigma^2 = 8$.
5. Point $x = 1$: $e^{-9/8} = 0.3247$, $e^{-25/8} = 0.0439$, so $E[z_{11}] = 0.8808$.
6. Sums of the E-values: $\sum E[z_{i1}] = 2.8069$, $\sum E[z_{i2}] = 3.1931$.
7. M-step: $\mu_1 = 8.00 / 2.8069 = 2.8501$; $\mu_2 = 25.00 / 3.1931 = 7.8294$.
8. Iteration 2 gives $\mu_1 = 2.0876$, $\mu_2 = 8.8608$; draw Fig 4.22 (number line with the means).
9. Convergence: a local maximum, so start values matter.
10. Table: k-means (hard assignment) versus EM (soft probabilities).
11. If asked as 7.5 + 7.5: (a) = points 1-4 (definition, setup, flow), (b) = points 5-11 (numericals, figure, convergence).

#### Q11. Explain Bayesian inference for a coin with a Beta prior: the posterior, MAP and MLE.

1. Definition: $P(\theta \mid D) \propto P(D \mid \theta)\,P(\theta)$; a distribution over the unknown $\theta$ is updated.
2. Draw Fig 4.23 (sequential updating chain: prior, posterior, new prior).
3. Beta rule: Beta($\alpha$, $\beta$) with h heads and t tails gives Beta($\alpha + h$, $\beta + t$).
4. Prior Beta(2, 2): prior mean 0.5; data 7 heads, 3 tails; posterior Beta(9, 5).
5. Posterior mean $9/14 = 0.643$; MAP (mode) $8/12 = 0.667$; MLE $7/10 = 0.700$.
6. Draw Fig 4.24 (prior and posterior curves; posterior peak near 0.67).
7. Table: MLE uses only likelihood; MAP uses the mode; full Bayesian keeps the posterior and predicts with its mean (9/14 for the next toss).
8. Bayesian versus frequentist: a random parameter with a distribution versus a fixed unknown number.
9. Applications: spam filtering, medical diagnosis, A/B testing.
10. Conclusion: the prior pulls the estimate towards 0.5; more data lessens this pull.
11. If asked as 7.5 + 7.5: (a) = points 1-5 (rule and numericals), (b) = points 6-10 (figure, comparison, applications).

â†‘ top
