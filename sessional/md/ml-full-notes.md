BCG-321-V · BCA SEMESTER V

# Machine Learning-1

Full syllabus notes · Units I–IV · every syllabus topic, with diagrams you can draw in the exam

Unit I · Introduction of Machine LearningUnit II · Supervised Learning (Regression / Classification)Unit III · Unsupervised LearningUnit IV · Techniques and Applications

## Unit I Introduction of Machine Learning (ML)

What ML is, how a learning system is designed, its perspectives and issues, the types of learning, how data is represented as numbers and graphs, and where ML is used.

### Important topics

1. Different types of ML (supervised, unsupervised, reinforcement)
2. Applications of ML
3. Various issues in ML
4. Data representations: numerical, graph
5. Linear regression with example and basic numerical
6. Hypothesis function; cost function definition and derivation
7. Logistic regression
8. Ensemble learning
9. Classification and regression
10. Outliers
11. KNN: find the class (numerical)

### 1.1 Machine Learning: basic concepts

Instead of writing rules by hand, we show the computer examples and it finds the rules itself. (rules hum nahi likhte, data se machine khud seekhti hai)

> **Definition (Tom Mitchell, 1997):** "A computer program is said to **learn** from experience **E** with respect to some class of tasks **T** and performance measure **P**, if its performance at tasks in T, as measured by P, improves with experience E."

> **Informal definition (commonly attributed to Arthur Samuel, 1959, who coined the term "machine learning" while working on a checkers-playing program at IBM):** Machine learning is the field of study that gives computers the ability to learn without being explicitly programmed.

> **A further definition (class notes, cited there as ref. [2]):** Machine learning is programming computers to **optimize a performance criterion** using example data or past experience: a model is fixed up to some parameters, and learning is running a program that optimizes those parameters using the training data. The model may be **predictive** (to make future predictions), **descriptive** (to gain knowledge from data), or both.

> **A further definition (class notes, cited there as ref. [4], preface):** Machine learning is the field of study concerned with the question of how to construct computer programs that automatically improve with experience.

**Fig 1.1 · Traditional programming vs machine learning**

Diagram labels: Data | Program (rules) | Computer | Output | Traditional | Output (labels) | Program (model) | Machine learning

Draw it: two rows. Top: Data + Program into Computer, out comes Output. Bottom: Data + Output into Computer, out comes Program (model).

- **Learning** = improving at a task (T), measured by P, through experience E. (practice se better hona)
- **Task T**: what the system must do, e.g. classify an email as spam or not.
- **Performance P**: a number that tells how well it does, e.g. accuracy (% correct).
- **Experience E**: the data or practice it learns from, e.g. emails already labelled spam / not spam.
- **Well-posed learning problem**: a problem where T, P and E are all clearly identified (Mitchell).
- ML is used when rules are **too hard to write by hand** (face recognition), when rules **change** (spam tricks change), or when data is **huge**.
- What "**model**" means (class notes' remark): loosely, a mathematical expression or equation, a mathematical structure such as a graph or tree, a division of a dataset into disjoint subsets, or a set of logical "if... then... else..." rules - not an exhaustive list.
- A computer program that learns from experience is called a **machine learning program**, or simply a **learner**.

| Problem | Task T | Performance P | Experience E |
|---|---|---|---|
| Checkers (Mitchell) | Playing checkers | % of games won against opponents | Practice games played against itself |
| Handwriting recognition (Mitchell) | Recognising handwritten words in images | % of words correctly classified | Database of handwritten words with their classifications |
| Robot driving (Mitchell) | Driving on public four-lane highways using vision sensors | Average distance travelled before an error | Images and steering commands recorded while watching a human driver |
| Spam filter | Flag emails as spam / not spam | % of emails correctly classified | Emails already labelled by users |

| Basis | Traditional programming | Machine learning |
|---|---|---|
| Input | Data + hand-written rules | Data + known outputs (examples) |
| Output | Answers | A model (learned rules) |
| Who makes rules | Programmer | Algorithm, from data |
| Changing situation | Programmer must rewrite rules | Retrain on new data |
| Best for | Clear, fixed logic (billing, payroll) | Fuzzy patterns (faces, speech, spam) |

#### AI vs ML vs DL

**Fig 1.2 · DL is a subset of ML, and ML is a subset of AI**

Diagram labels: Artificial Intelligence | machines acting smart | Machine Learning | learns from data | Deep Learning | many-layer neural nets

Draw it: three nested ovals, outer AI, middle ML, inner DL, one label each.

| Basis | AI | ML | DL |
|---|---|---|---|
| Meaning | Making machines behave intelligently | Machines learning patterns from data | ML using neural networks with many layers |
| Scope | Widest (includes rule-based expert systems) | Subset of AI | Subset of ML |
| Features | May use no learning at all | Often hand-designed features | Learns features itself from raw data |
| Data / compute | Varies | Moderate | Large data, GPUs |
| Example | Chess engine with fixed rules | Spam filter | Face unlock, speech recognition |

> **Example**

> Spam filter tested on 100 emails, 92 classified correctly.

> $P = \text{accuracy} = \dfrac{92}{100} \times 100 = 92\%$

> If after training on more labelled emails (more E) accuracy rises, the program is learning.

> T = classify email, P = 92% accuracy, E = labelled emails

> **Mnemonic T-P-E** = "Task, Performance, Experience" - "Tea Pe Enjoy": the task gets better as experience grows.

> **Common mistake:** Writing Samuel's sentence as an exact quote from his 1959 paper. It is a later paraphrase commonly attributed to him; Mitchell's T/P/E is the formal textbook definition.

> **Common mistake:** The student's own class notes (uni1.pdf) label the T/P/E example above as a "**chess** learning problem" (same T/P/E wording: T = playing, P = % games won, E = practice games against itself). The standard textbook example - Mitchell's, and Samuel's original 1959 program at IBM - is **checkers**, not chess; write "checkers" in the exam.

> **Quick recall** ML = learn from E to improve at T measured by P. Traditional: data + rules → output; ML: data + output → rules. $\text{AI} \supset \text{ML} \supset \text{DL}$.

### 1.2 Basic terminology

Before any algorithm, learn the vocabulary: rows, columns, answers, and how well the model does on new data. (ML ki basic bhasha)

> **Definition:** A **dataset** is a collection of examples (instances); each example is described by **features** (input attributes) and, in supervised learning, a **label** (target output). A **model** is the function learned from the training set that maps features to outputs.

**Fig 1.3 · Splitting a dataset into training and test sets**

Diagram labels: Dataset: 1000 labelled examples | Training set | 800 rows (80%) - model learns | Test set | 200 rows (20%) - model checked | Generalization = accuracy on unseen test data

Draw it: one wide box (dataset), below it two side-by-side boxes (train 80%, test 20%), one box at bottom (generalization).

- **Instance / example / sample**: one row of the dataset (one house, one email).
- **Feature (attribute)**: one input column, e.g. area, rooms. (input column)
- **Label (target)**: the answer column we want to predict, e.g. price, spam / not spam.
- **Training set**: data the model learns from. **Test set**: data kept aside to check the model on unseen cases. A **validation set** is sometimes also kept for tuning.
- **Model**: the learned mapping $f(x) \to y$. **Hypothesis** $h$: one candidate function the learner considers; the **hypothesis space $H$ ** is the set of all candidates.
- **Target function**: the true (unknown) function we want to learn; the model is an approximation of it.
- **Generalization**: ability to perform well on new, unseen data, not just training data. (naye data pe bhi sahi)
- **Overfitting**: model memorises training data including noise; training error low, test error high.
- **Underfitting**: model too simple to capture the pattern; both training and test error high.
- **Bias**: error from wrong / too-simple assumptions (causes underfitting). **Variance**: error from being too sensitive to the particular training set (causes overfitting).
- **Bias-variance trade-off**: making the model more complex lowers bias but raises variance; the best model balances both. For squared error, $\text{expected error} = \text{bias}^2 + \text{variance} + \text{irreducible noise}$.

| Area (sq ft) | Rooms | Age (years) | Price (lakh) = label |
|---|---|---|---|
| 1200 | 3 | 5 | 60 |
| 850 | 2 | 12 | 38 |
| 1500 | 4 | 2 | 82 |

Each row = one instance, the first three columns = features, the last column = label (illustrative values).

**Fig 1.4 · Training and test error vs model complexity (underfitting on the left, overfitting on the right)**

Diagram labels: Best fit | Underfitting | Overfitting | Training error | Test error | Error | simple | complex | Model complexity

Draw it: X axis complexity, Y axis error. Training error keeps falling; test error falls then rises (U shape). Mark the lowest test error as best fit.

| Basis | Underfitting | Overfitting |
|---|---|---|
| Model | Too simple | Too complex |
| Training error | High | Very low |
| Test error | High | High |
| Cause | High bias | High variance |
| Fix | More features, more complex model | More data, simpler model, regularization, early stopping |
| Student analogy | Did not study enough | Rote-learned past papers, fails new questions |

> **Example**

> $\text{Dataset} = 1000$ rows, split $80: 20$

> $\text{Training} = 1000 \times 0.8 = 800$ rows; $\text{Test} = 1000 \times 0.2 = 200$ rows

> Train accuracy 99%, test accuracy 70% → big gap → overfitting.

> 800 train / 200 test; large train-test gap signals overfitting

> **Common mistake:** Checking a model on the same data it was trained on. That measures memory, not generalization.

> **Quick recall** Row = instance, column = feature, answer = label. Underfit = high bias; overfit = high variance; aim for good generalization.

### 1.3 ML workflow (life cycle)

Building an ML system is a step-by-step pipeline, from defining the problem to watching the model after launch. (problem se deploy tak ka safar)

> **Definition:** The **machine learning life cycle** is the ordered set of steps used to build and maintain an ML model: define the problem, collect and prepare data, choose and train a model, evaluate it, and deploy and monitor it.

**Fig 1.5 · ML workflow; if the evaluation fails, go back to data or model steps**

Diagram labels: Define problem | Collect data | Prepare / clean data | Feature engineering | Choose model | Train model | Good on test data? | Deploy and monitor

Draw it: oval, five boxes down, a diamond "good on test?", oval "deploy". Add a side arrow from diamond back to "prepare data" labelled No.

- **Define problem**: fix T, P, E; decide classification, regression, clustering, etc.
- **Collect data**: databases, sensors, logs, web, surveys.
- **Prepare data**: remove duplicates, handle missing values and outliers. (safai)
- **Feature engineering**: pick useful features, encode categories, scale numbers (see 1.10).
- **Choose and train model**: fit the algorithm on the training set.
- **Evaluate**: test set metrics - accuracy, precision, recall (classification); MSE, RMSE (regression).
- **Tune**: adjust hyperparameters using a validation set, then re-evaluate.
- **Deploy and monitor**: put into an app; watch for performance drop when real data changes, retrain when needed.

> **Example**

> Food-delivery time prediction: problem = predict minutes (regression).

> Data = past orders: distance, restaurant prep time, hour, weather. Label = actual delivery minutes.

> Train → test error checked → deploy in app → monitor during festivals and rain, retrain.

> Problem → Data → Prepare → Features → Model → Train → Evaluate → Deploy

> **Mnemonic** "**P**lease **C**ook **P**aneer **F**or **M**y **T**iffin **E**very **D**ay" = Problem, Collect, Prepare, Features, Model, Train, Evaluate, Deploy.

> **Quick recall** 8 steps, and it is a loop: poor evaluation sends you back to data or model.

### 1.4 Designing a learning system (Mitchell)

Mitchell designs a checkers-playing learner by making four choices one after another. (chaar faisle = ek learning system)

> **Definition:** Designing a learning system means making four design choices: (1) the **training experience**, (2) the exact **target function** to learn, (3) a **representation** for that function, and (4) a **learning algorithm** (function approximation algorithm) to learn it from training examples.

**Fig 1.6 · The four design choices in order**

Diagram labels: Task T and measure P | 1. Training experience | 2. Target function | 3. Representation | 4. Learning algorithm | Final design

Draw it: oval, four numbered boxes straight down, oval.

#### Step 1: Choose the training experience

- **Direct vs indirect feedback**: direct = board states each labelled with the correct move; indirect = only the final win / loss of whole games, so credit must be assigned to earlier moves (**credit assignment problem**).
- **Control over sequence**: teacher picks examples, or learner asks the teacher, or learner explores on its own (plays against itself).
- **Representative distribution**: training examples should look like the cases the final system will be tested on. Learning only from self-play may miss positions a human champion would play.

#### Step 2: Choose the target function

- Direct choice: ** $\text{ChooseMove}: B \to M$ ** (board state to best legal move) - hard to learn with indirect experience.
- Mitchell's choice: ** $V: B \to \mathbb{R}$ **, an evaluation function giving a higher score to better board states. Pick the move leading to the highest $V$.
- Ideal $V$: $+100$ for a won board, $-100$ for a lost board, $0$ for a draw; for other boards $V(b) = V(b')$ of the best final board reachable. This is not efficiently computable, so we learn an approximation ** $\hat{V}$ **.

#### Step 3: Choose a representation

- Linear function of six board features: $\hat{V}(b) = w_0 + w_1 x_1 + w_2 x_2 + w_3 x_3 + w_4 x_4 + w_5 x_5 + w_6 x_6$
- $x_1$ = black pieces, $x_2$ = red pieces, $x_3$ = black kings, $x_4$ = red kings, $x_5$ = black pieces threatened by red, $x_6$ = red pieces threatened by black.
- Learning now means finding good **weights $w_0$ to $w_6$ **. A richer representation can express more, but needs more data. (zyada powerful = zyada data chahiye)

#### Step 4: Choose a learning algorithm

- **Estimate training values**: $V_{train}(b) \leftarrow \hat{V}(\text{Successor}(b))$ where $\text{Successor}(b)$ is the next board after the program's move and the opponent's reply.
- **Adjust weights with LMS** (least mean squares) to reduce squared error: $E = \sum \big(V_{train}(b) - \hat{V}(b)\big)^2$
- For each training example: $w_i \leftarrow w_i + \eta\,\big(V_{train}(b) - \hat{V}(b)\big)\,x_i$ where $\eta$ is a small learning rate (e.g. 0.1).

#### Final design: four modules

**Fig 1.7 · Final design of the checkers learning system (four modules in a loop)**

Diagram labels: Experiment Generator | Performance System | Generalizer | Critic | New problem | Solution trace | Training examples | Hypothesis V̂ | learning loop

Draw it: four boxes in a diamond (top Experiment Generator, left Performance System, bottom Critic, right Generalizer); arrows clockwise with the four labels.

| Module | Input | Output | Job |
|---|---|---|---|
| Performance System | New problem (initial board) | Solution trace (game history) | Plays the game using current $\hat{V}$ |
| Critic | Game history | Training examples $(b, V_{train}(b))$ | Judges moves, produces training values |
| Generalizer | Training examples | Hypothesis $\hat{V}$ (new weights) | Learns / generalizes, e.g. by LMS |
| Experiment Generator | Current hypothesis | New practice problem | Picks the next game to learn most |

> **Example (one LMS weight update, values rounded to 2 decimals)**

> Board $b$: $x_1 = 3$, $x_2 = 2$, other features $0$. Weights $w_0 = 0.5$, $w_1 = 0.2$, $w_2 = -0.1$. $\eta = 0.1$

> $\hat{V}(b) = 0.5 + 0.2 \times 3 + (-0.1) \times 2 = 0.5 + 0.6 - 0.2 = 0.9$

> $V_{train}(b) = 1.5 \rightarrow \text{error} = 1.5 - 0.9 = 0.6$

> $w_0 \leftarrow 0.5 + 0.1 \times 0.6 \times 1 = 0.56$

> $w_1 \leftarrow 0.2 + 0.1 \times 0.6 \times 3 = 0.38$

> $w_2 \leftarrow -0.1 + 0.1 \times 0.6 \times 2 = 0.02$

> New weights: $w_0 = 0.56$, $w_1 = 0.38$, $w_2 = 0.02$ ($\hat{V}$ moves toward $V_{train}$)

> **Mnemonic** Four choices "**E-T-R-A**" = Experience, Target, Representation, Algorithm ("Every Team Runs Algorithms"). Four modules "**P-C-G-E**" = Performance, Critic, Generalizer, Experiment generator ("Please Check Good Examples").

> **Common mistake:** Treating $V_{train}$ as the true value. It is only an estimate taken from the successor board, which is why the Critic is needed and learning improves gradually.

> **Quick recall** Experience → target $V: B \to \mathbb{R}$ → linear $\hat{V}$ with $w_0 \ldots w_6$ → LMS update. Loop: Experiment Generator → Performance System → Critic → Generalizer.

### 1.5 Perspectives in Machine Learning

Different ways of looking at the same thing: learning is searching, estimating probabilities, or minimising error. (ek hi cheez ko alag nazariye se dekhna)

> **Definition (Mitchell):** One useful perspective on machine learning is that it involves **searching a very large space of possible hypotheses** to determine one that best fits the observed data and any prior knowledge held by the learner.

**Fig 1.8 · Learning as search: the learner moves through hypotheses until it finds h* that best fits the training data**

Diagram labels: Hypothesis space H | h1 | h2 | h3 | h* best fits data

Draw it: big oval labelled H, three dots h1, h2, h3 joined by dashed arrows ending at a bold dot h*.

- **Learning as search**: in checkers, $H$ = all functions $\hat{V}$ that weights $w_0 \ldots w_6$ can express; LMS searches $H$ by tuning weights. (sahi hypothesis dhoondhna)
- Different algorithms = different **ways of searching** different hypothesis spaces: numeric weights (linear models, neural nets), decision trees, rules.
- Viewing learning as search lets us analyse **size of $H$ **, number of examples needed, and confidence in the result.
- **Statistical / probabilistic perspective** (Murphy): data comes from an unknown probability distribution; learning = estimating it and predicting with uncertainty, e.g. $P(\text{spam} \mid \text{words})$.
- **Optimization perspective**: choose a loss function (e.g. squared error) and find parameters that minimise it (gradient descent, LMS).
- **Function approximation**: learn an approximation $\hat{f}$ of an unknown target function $f$ from input-output examples.
- **Multi-disciplinary roots** (Mitchell ch. 1): artificial intelligence, Bayesian methods, computational complexity theory, control theory, information theory, philosophy, psychology and neurobiology, statistics.

**Fig 1.9 · Main perspectives on machine learning**

Diagram labels: Search | find best | h | in | H | Statistical | estimate probabilities | Optimization | minimise loss | Function approx. | \hat{f} | close to | f | Biological | brain-inspired neural nets | Info. theory | entropy, compression

Draw it: 2 rows × 3 boxes, one keyword in each.

| Discipline | What it gives to ML |
|---|---|
| Statistics | Estimating from samples, confidence, hypothesis testing |
| Bayesian methods | Probability as degree of belief; naive Bayes classifier |
| Computational complexity | Bounds on computation and number of examples needed |
| Information theory | Entropy, information gain (used in decision trees) |
| Psychology and neurobiology | Neural network models, practice curves |
| Control theory | Learning to control processes (links to reinforcement learning) |

> **Common mistake:** Thinking the search is random guessing. The search is guided: each new hypothesis is chosen to reduce error on the training data.

> **Quick recall** Mitchell: learning = search in hypothesis space $H$ for $h$ that best fits data + prior knowledge. Also: statistical, optimization, function approximation views.

### 1.6 Issues in Machine Learning

The open questions and real-world headaches that decide whether an ML system works. (ML ki mushkilein)

> **Definition: Issues in machine learning** are the fundamental questions (which algorithm, how much data, what prior knowledge, which experience, what function, what representation) and practical problems (data quality, overfitting, bias, interpretability, computation) that affect how well a learner generalizes.

**Fig 1.10 · Mitchell's six issues in machine learning**

Diagram labels: 1. Algorithms | which one, when it converges | 2. Training data | how much is enough | 3. Prior knowledge | how it guides learning | 4. Next experience | which example to pick | 5. Function approx. | what function to learn | 6. Representation | change it automatically

Draw it: 2 rows × 3 numbered boxes, one short phrase each.

#### Mitchell's issues (textbook list)

- **Algorithms**: What algorithms exist for learning general target functions from specific training examples? In what settings do they converge to the desired function given enough data? Which work best for which problems and representations?
- **Amount of training data**: How much training data is sufficient? What bounds relate confidence in the learned hypothesis to the amount of experience and the character of the hypothesis space?
- **Prior knowledge**: When and how can the learner's prior knowledge guide generalization? Can it help even when only approximately correct?
- **Choosing training experience**: What is the best strategy for choosing the next training experience, and how does this choice change the complexity of the learning problem?
- **Reducing to function approximation**: What is the best way to reduce the learning task to one or more function approximation problems? Which specific functions should be learned? Can this itself be automated?
- **Altering representation**: How can the learner automatically change its representation to improve its ability to represent and learn the target function?

#### Practical issues

- **Data quality**: missing values, noise, wrong labels, outliers. (garbage in, garbage out)
- **Insufficient or unrepresentative data**: model fails on cases it never saw.
- **Overfitting / underfitting**: poor generalization (see Fig 1.4).
- **Bias and fairness**: if training data is skewed (e.g. mostly one group), predictions can be unfair to others.
- **Interpretability**: complex models (deep nets) are hard to explain - a problem in loans and medicine.
- **Computation cost**: large data and models need time, memory, GPUs.
- **Privacy and security**: personal data must be protected; models can be fooled by crafted inputs.
- **Concept drift**: real-world data changes over time, so accuracy drops unless retrained.

| Issue | Effect | Common remedy |
|---|---|---|
| Too little data | High variance, overfitting | Collect more data, data augmentation, simpler model |
| Noisy / missing data | Wrong patterns learned | Cleaning, imputation |
| Irrelevant features | Slower, less accurate | Feature selection |
| Biased data | Unfair decisions | Balanced sampling, fairness checks |
| Black-box model | Users cannot trust it | Simpler models, explanation tools |

> **Mnemonic** Mitchell's six: "**A**ll **D**ata **P**eople **C**an **F**ind **R**ight" = Algorithms, Data amount, Prior knowledge, Choosing experience, Function approximation, Representation.

> **Quick recall** 6 Mitchell issues (ADPCFR) + practical: data quality, overfitting, bias, interpretability, computation, privacy, drift.

### 1.7 Types of Machine Learning: supervised learning

Types are decided by what feedback the learner gets: correct answers, no answers, or rewards. (teacher hai, teacher nahi, ya inaam-saza)

> **Definition: Supervised learning** learns a mapping from inputs $X$ to outputs $Y$ using a **labelled** training set of pairs $(x, y)$, so that it can predict $y$ for new $x$. If $y$ is a category it is **classification**; if $y$ is a continuous number it is **regression**.

**Fig 1.11 · Types of machine learning**

Diagram labels: Machine Learning | Supervised | Classification | Regression | Unsupervised | Clustering | Dim. reduction | Association | Semi-supervised | Reinforcement

Draw it: root box, four children; two under supervised, three under unsupervised.

**Fig 1.12 · Supervised learning pipeline**

Diagram labels: Labelled data | (x, y) pairs | Learning algorithm | Model f(x) | new x | Predicted y

Draw it: four boxes left to right with arrows; label the last arrow "new x".

- Needs a **teacher / supervisor**: every training example has the correct answer. (answer key ke saath padhai)
- **Classification**: output is a discrete class. Binary (spam / not spam) or multi-class (digit 0-9).
- **Regression**: output is a real number (house price, temperature, delivery time).
- Algorithms: **KNN, decision tree, naive Bayes, logistic regression, SVM** (classification); **linear regression** (regression). Covered in Unit II.
- Evaluation: accuracy, precision, recall (classification); MSE, RMSE, MAE (regression).
- Limitation: labelling data is **costly and slow**.

**Fig 1.13 · Classification separates classes with a boundary; regression fits a line through numeric values**

Diagram labels: Class A | Class B | Classification: output = class | fitted line | Regression: output = number

Draw it: two boxes. Left: filled and hollow dots split by a dashed line. Right: rising dots with a straight line through them.

| Basis | Classification | Regression |
|---|---|---|
| Output | Discrete label / category | Continuous number |
| Question | "Which class?" | "How much / how many?" |
| Example | Spam or not; tumour benign or malignant | House price; tomorrow's temperature |
| Algorithms | KNN, decision tree, naive Bayes, logistic regression, SVM | Linear regression, regression trees |
| Metrics | Accuracy, precision, recall, F1 | MSE, RMSE, MAE |

#### The idea of a discriminant (classification)

A **discriminant** is a rule or function used to assign a label to a new observation.

| Score1 | Score2 | Result |
|---|---|---|
| 29 | 43 | Pass |
| 22 | 29 | Fail |
| 10 | 47 | Fail |
| 31 | 55 | Pass |
| 17 | 18 | Fail |
| 33 | 54 | Pass |
| 32 | 40 | Pass |
| 20 | 41 | Pass |

> **Example: two discriminants disagree on a new point (Score1 = 25, Score2 = 36)**

> Rule A: IF $\text{Score1}+\text{Score2} \ge 60$ THEN Pass ELSE Fail - checked against all 8 rows above, Rule A gets every one right.

> Rule B: IF $\text{Score1} \ge 20$ AND $\text{Score2} \ge 40$ THEN Pass ELSE Fail - checked against all 8 rows, Rule B also gets every one right.

> New point: $25+36 = 61 \ge 60 \rightarrow$ Rule A says **Pass**.

> New point: $25 \ge 20$ (true) but $36 \ge 40$ (false) $\rightarrow$ Rule B says **Fail**.

> Two discriminants that both fit ALL the training data can still disagree on a new point - the notes pose exactly this question without resolving it. That is the point: the "correct" discriminant is not obvious from training data alone, so a principled algorithm (KNN, decision tree, naive Bayes, logistic regression, SVM - table above) is needed instead of a hand-guessed rule.

More classification examples from the class notes: **optical character recognition** (as many classes as characters to recognise); **face recognition** (harder than OCR - a face is 3-D, and pose/lighting change the image); **medical diagnosis** (inputs = age, gender, history, symptoms; classes = illnesses; some inputs may be missing); and labelling an astronomical object as star / galaxy / nebula from noisy images. A discriminant can also be a plain threshold rule on different features, e.g. loan risk with $x_1$ = annual income, $x_2$ = annual savings: IF $x_1 \gt \theta_1$ AND $x_2 \gt \theta_2$ THEN low-risk ELSE high-risk.

#### The general idea of regression

A regression problem assumes a model $y = f(x,\theta)$ and optimizes the parameters $\theta$ so the predictions are as close as possible to the true training values. Example (class notes): predicting a used car's **Price** from its **Age**, **Distance** travelled and **Weight**: $\text{Price} = a_0 + a_1 \cdot \text{Age} + a_2 \cdot \text{Distance} + a_3 \cdot \text{Weight}$ where $\theta = (a_0,a_1,a_2,a_3)$ are parameters learned from past sales data (how to fit them is developed in Unit II).

#### Another supervised example: healthy or sick?

| Gender | Age | Label |
|---|---|---|
| M | 48 | Sick |
| M | 67 | Sick |
| F | 53 | Healthy |
| M | 49 | Healthy |
| F | 34 | Sick |
| M | 21 | Healthy |

Based on this labelled data, when a new patient enters the clinic, the learner predicts healthy or sick - a supervised, binary-classification problem. Section 1.8 revisits this same (gender, age) data with the label column hidden.

> **Common mistake:** Logistic regression is a **classification** algorithm despite its name; it outputs a class probability.

> **Quick recall** Supervised = labelled $(x, y)$. Category output → classification; number output → regression.

### 1.8 Unsupervised learning

No answers are given; the algorithm finds groups and hidden structure on its own. (bina teacher ke pattern dhoondhna)

> **Definition: Unsupervised learning** finds patterns, groups or structure in **unlabelled** data (only $x$, no $y$). Main tasks are **clustering**, **dimensionality reduction** and **association rule mining**.

**Fig 1.14 · Tasks of unsupervised learning with an example algorithm for each**

Diagram labels: Unsupervised learning | Clustering | K-means | Hierarchical | Dim. reduction | PCA | Association | Apriori

Draw it: root, three task boxes, one or two algorithm boxes under each.

- **Clustering**: put similar items in the same group. E.g. customer segmentation by spending habits. (milte-julte ek group mein)
- **Dimensionality reduction**: reduce many features to fewer while keeping most information (PCA); helps visualisation and speed.
- **Association rules**: find items that occur together - market basket analysis, e.g. rule $\{\text{bread}\} \rightarrow \{\text{butter}\}$.
- **Anomaly detection** is often done unsupervised: flag points unlike the rest (unusual transactions).
- Advantage: **no labelling cost**. Limitation: results are **harder to evaluate** because there is no answer key.

| Basis | Supervised | Unsupervised |
|---|---|---|
| Data | Labelled $(x, y)$ | Unlabelled ($x$ only) |
| Goal | Predict output | Discover structure |
| Tasks | Classification, regression | Clustering, dim. reduction, association |
| Evaluation | Compare with true labels | Indirect (cluster quality measures) |
| Example | Spam detection | Grouping shoppers |

> **Example**

> Shop data: customers described by (monthly visits, amount spent), no labels.

> Clustering gives groups like "frequent, high spend", "rare, low spend".

> Shop sends different offers to each group.

> Unlabelled data → clusters → business decision

> **Example: the same clinic data as 1.7, with the label hidden**

> (Gender, Age) only - M/48, M/67, F/53, M/49, F/34, M/21 - the "Healthy/Sick" column is removed.

> Without labels there is no accuracy to compute; the question changes from "predict the label" to "can we infer anything about these patients?" - e.g. do they group by age?

> Same raw data, two different problems: 1.7 = supervised (label known), here = unsupervised (label hidden)

> **Mnemonic** Unsupervised tasks "**C-D-A**" = Clustering, Dimensionality reduction, Association ("CDA - Clusters Don't Ask for answers").

> **Quick recall** Unsupervised = no labels; finds groups (K-means), fewer features (PCA), co-occurring items (Apriori).

### 1.9 Reinforcement learning, semi-supervised learning and comparison

Learn by trial and error: try an action, get a reward or penalty, repeat to maximise total reward. (inaam aur saza se seekhna)

> **Definition: Reinforcement learning** is learning in which an **agent** interacts with an **environment**, takes **actions** in **states**, receives **rewards**, and learns a **policy** (state → action) that maximises cumulative reward over time.

**Fig 1.15 · Reinforcement learning loop: agent acts, environment returns new state and reward**

Diagram labels: Agent | Environment | Action a(t) | state s(t+1) | reward r(t+1)

Draw it: Agent box on top, Environment box below. Arrow on right Agent → Environment (action); two arrows on left Environment → Agent (state, reward).

- **Agent**: the learner / decision maker (robot, game player).
- **Environment**: everything the agent interacts with (game board, road).
- **State $s$ **: current situation. **Action $a$ **: what the agent does.
- **Reward $r$ **: number fed back; positive = good, negative = penalty. Often **delayed** (win known only at the end).
- **Policy $\pi$ **: the rule mapping states to actions; goal is the policy with maximum total reward.
- **Exploration vs exploitation**: try new actions to learn, or use the best known action to earn reward. (naya try karein ya jo pata hai wahi karein)
- Algorithms: **Q-learning**, SARSA, deep Q-networks. Examples: game playing (DeepMind's AlphaGo used RL along with supervised learning and tree search), robot walking, Mitchell's checkers player learning from self-play.

#### Semi-supervised learning (brief)

- **Semi-supervised learning** uses a **small labelled** set plus a **large unlabelled** set; useful when labelling is expensive.
- Example: a few hundred labelled medical scans with thousands unlabelled; the model labels confident unlabelled cases and retrains (self-training).

| Basis | Supervised | Unsupervised | Reinforcement |
|---|---|---|---|
| Data / feedback | Labelled examples $(x, y)$ | Unlabelled data $(x)$ | Rewards from environment |
| Goal | Predict correct output | Find hidden structure | Maximise cumulative reward |
| Supervisor | Yes (answer key) | No | No; only reward signal |
| Feedback timing | Immediate, per example | None | Often delayed |
| Tasks | Classification, regression | Clustering, dim. reduction, association | Sequential decision making, control |
| Algorithms | KNN, decision tree, SVM, linear regression | K-means, PCA, Apriori | Q-learning, SARSA |
| Example | Spam filter | Customer segmentation | Game-playing agent, robot |

> **Example**

> Robot in a maze. State = current cell; actions = up/down/left/right.

> Reward: $+10$ reaching exit, $-1$ per step, $-5$ hitting a wall.

> Over many episodes it learns a policy giving the shortest safe path (highest total reward).

> Agent + environment + state + action + reward → policy

> **Mnemonic** RL loop "**A-E-S-A-R**" = Agent, Environment, State, Action, Reward - "**A**ll **E**xams **S**tart **A**fter **R**evision".

> **Common mistake:** Calling reward a "label". A label says the correct answer; a reward only says how good the chosen action was.

> **Quick recall** Supervised = teacher, unsupervised = no teacher, reinforcement = reward critic. Semi-supervised = few labels + many unlabelled.

### 1.10 Data representation: numerical representation

Algorithms only understand numbers, so every email, image or colour must first become a list of numbers. (sab kuch number mein badlo)

> **Definition: Numerical representation** expresses each example as a **feature vector** $x = (x_1, x_2, \ldots, x_d) \in \mathbb{R}^d$ of $d$ numeric features. A dataset of $n$ examples is stored as an ** $n \times d$ feature matrix** $X$, with labels in an $n \times 1$ vector $y$.

**Fig 1.16 · From a raw object to a numeric feature vector**

Diagram labels: Raw object | house, email, image | Extract features | Encode + scale | Feature vector x | ML model

Draw it: five boxes in a row joined by arrows.

- **Feature vector**: one row. House → $x = (1200, 3, 5)$ for (area, rooms, age).
- **Feature matrix**: rows = examples ($n$), columns = features ($d$). The 3-house table in 1.2 gives $X$ of size ** $3 \times 3$ **. (rows = examples, columns = features)
- **Numerical features**: continuous (area, price) or discrete counts (rooms).
- **Categorical features**: text values (colour, city) must be **encoded**.
- **Label encoding**: each category → an integer. Good for ordered categories ($\text{low} \lt \text{medium} \lt \text{high}$); for unordered ones it wrongly implies an order.
- **One-hot encoding**: one 0/1 column per category, exactly one 1 per row. No false order, but more columns.
- **Feature scaling**: bring features to similar ranges so a large-range feature (salary) does not dominate a small one (age). Needed for distance-based methods like KNN.
- **Min-max normalization**: $x' = \frac{x - x_{min}}{x_{max} - x_{min}}$ result in $[0, 1]$.
- **Z-score standardization**: $z = \frac{x - \mu}{\sigma}$ result has mean 0 and standard deviation 1.
- **Images**: a grayscale image is a matrix of pixel intensities 0-255; a $28 \times 28$ image flattens to 784 features. Colour images have 3 channels (R, G, B): $H \times W \times 3$.
- **Text (bag-of-words)**: build a vocabulary; each document = vector of word counts. Word order is ignored.

> **Example 1: label vs one-hot encoding**

> Colours: Red, Green, Blue, Green. Sorted categories: Blue, Green, Red.

> Label encoding: $\text{Blue} = 0,\ \text{Green} = 1,\ \text{Red} = 2 \rightarrow \text{column} = [2, 1, 0, 1]$

> One-hot (columns Blue, Green, Red): $\text{Red} = [0, 0, 1]$; $\text{Green} = [0, 1, 0]$; $\text{Blue} = [1, 0, 0]$; $\text{Green} = [0, 1, 0]$

> Label: $[2, 1, 0, 1]$; one-hot: $4 \times 3$ matrix of 0/1

| Colour | Label encoded | Blue | Green | Red |
|---|---|---|---|---|
| Red | 2 | 0 | 0 | 1 |
| Green | 1 | 0 | 1 | 0 |
| Blue | 0 | 1 | 0 | 0 |
| Green | 1 | 0 | 1 | 0 |

> **Example 2: min-max scaling (marks = 40, 55, 70, 85, 100)**

> $x_{min} = 40,\ x_{max} = 100,\ x_{max} - x_{min} = 60$

> $40 \rightarrow \dfrac{40-40}{60} = 0$; $55 \rightarrow \dfrac{15}{60} = 0.25$; $70 \rightarrow \dfrac{30}{60} = 0.5$; $85 \rightarrow \dfrac{45}{60} = 0.75$; $100 \rightarrow \dfrac{60}{60} = 1$

> $[0, 0.25, 0.5, 0.75, 1]$

> **Example 3: z-score (same marks; population $\sigma$; rounded to 2 decimals)**

> $\mu = \dfrac{40+55+70+85+100}{5} = \dfrac{350}{5} = 70$

> Squared deviations: $900, 225, 0, 225, 900 \rightarrow \text{sum} = 2250$

> $\sigma = \sqrt{\dfrac{2250}{5}} = \sqrt{450} = 21.21$

> $z(40) = \dfrac{40-70}{21.21} = -1.41$; $z(55) = \dfrac{-15}{21.21} = -0.71$; $z(70) = 0$; $z(85) = 0.71$; $z(100) = 1.41$

> $[-1.41, -0.71, 0, 0.71, 1.41]$

Some books use the sample standard deviation (divide by $n - 1$) for z-scores; then $\sigma = \sqrt{2250/4}$ and the values change slightly.

**Fig 1.17 · An image is a pixel matrix; flattening row by row gives a 9-feature vector**

Diagram labels: 3×3 grayscale image | 0 | 128 | 255 | 64 | 200 | 32 | 100 | flatten | x = [0, 128, 255, 64, 200, 32, 255, 0, 100] | x/255 = [0, 0.5, 1, 0.25, 0.78, 0.13, 1, 0, 0.39]

Draw it: 3×3 grid of numbers, arrow "flatten", then the 9 numbers in one bracket.

> **Example 4: bag-of-words**

> $D_1$ = "ML is fun", $D_2$ = "ML is useful and ML is easy" (lower-cased)

> Vocabulary (sorted) = [and, easy, fun, is, ml, useful]

> $D_1 \rightarrow [0, 0, 1, 1, 1, 0]$

> $D_2 \rightarrow [1, 1, 0, 2, 2, 1]$

> Each document becomes a 6-number count vector

| Basis | Min-max normalization | Z-score standardization |
|---|---|---|
| Formula | $\dfrac{x - x_{min}}{x_{max} - x_{min}}$ | $\dfrac{x - \mu}{\sigma}$ |
| Range | $[0, 1]$ | Not fixed; mean 0, std 1 |
| Outliers | Sensitive (one extreme value squeezes the rest) | Less affected |
| Used for | Pixel values, neural network inputs | Features roughly bell-shaped, linear models, SVM |

> **Common mistake:** Label-encoding unordered categories like city names for a distance-based model. $\text{Mumbai} = 2$ and $\text{Delhi} = 1$ falsely makes Mumbai "bigger"; use one-hot instead.

> **Quick recall** Example → feature vector in $\mathbb{R}^d$; dataset → $n \times d$ matrix. Categories: label or one-hot. Scale: min-max $[0,1]$ or z-score (mean 0, std 1). Image = pixel matrix; text = word counts.

### 1.11 Data representation: graph representation

When the relationships between items matter (who is friends with whom), store the data as a graph of nodes and edges. (rishton wala data = graph)

> **Definition:** A **graph** $G = (V, E)$ consists of a set of **vertices (nodes)** $V$ representing entities and a set of **edges** $E$ representing relationships between pairs of nodes. Edges may be **directed** or **undirected**, and **weighted** or unweighted. It is stored as an **adjacency matrix** or an **adjacency list**.

**Fig 1.18 · Undirected weighted graph with edges A-B (4), A-C (2), B-C (5), C-D (3)**

Diagram labels: A | B | C | D | 4 | 2 | 5 | 3

Draw it: four circles A, B top and C, D bottom; four lines with weights written on them.

- **Node**: an entity (person, product, web page, atom). **Edge**: a relation (friend, bought, link, bond).
- **Undirected**: relation both ways (Facebook-style friendship). **Directed**: one way (following someone on Instagram, a web link). (ek taraf ya dono taraf)
- **Weighted**: edge carries a number (distance, rating, strength).
- **Degree**: number of edges at a node; directed graphs have in-degree and out-degree.
- **Adjacency matrix**: $V \times V$ table, $A[i][j] = \begin{cases} \text{weight (or 1)} & \text{if edge } i\text{-}j \text{ exists} \\ 0 & \text{otherwise} \end{cases}$ Symmetric for undirected graphs. Space $O(V^2)$; edge check $O(1)$.
- **Adjacency list**: for each node, a list of its neighbours. Space $O(V + E)$; best for sparse graphs.
- Node features can be kept as vectors too, so graph ML combines **numerical + graph representation**. **Graph Neural Networks (GNNs)** learn directly on graphs.

> **Example: adjacency matrix of Fig 1.18**

> $A\text{-}B = 4 \rightarrow A[A][B] = A[B][A] = 4$; $A\text{-}C = 2$; $B\text{-}C = 5$; $C\text{-}D = 3$; all other entries $0$.

> Degrees: $A = 2,\ B = 2,\ C = 3,\ D = 1$ (count non-zero entries in each row)

> Symmetric $4 \times 4$ matrix below

|  | A | B | C | D |
|---|---|---|---|---|
| A | 0 | 4 | 2 | 0 |
| B | 4 | 0 | 5 | 0 |
| C | 2 | 5 | 0 | 3 |
| D | 0 | 0 | 3 | 0 |

> **Example: adjacency list of Fig 1.18 (neighbour, weight)**

> $A \rightarrow (B, 4),\ (C, 2)$

> $B \rightarrow (A, 4),\ (C, 5)$

> $C \rightarrow (A, 2),\ (B, 5),\ (D, 3)$

> $D \rightarrow (C, 3)$

> $\text{Total entries} = 2 \times 4 \text{ edges} = 8$

**Fig 1.19 · Directed unweighted graph (A→B, B→C, C→A, C→D) with its adjacency list**

Diagram labels: A | B | C | D | Adjacency list | A → B | B → C | C → A, D | D → (none)

Draw it: same four circles with arrowheads on edges; write the list on the right.

| From \ To | A | B | C | D | Out-degree |
|---|---|---|---|---|---|
| A | 0 | 1 | 0 | 0 | 1 |
| B | 0 | 0 | 1 | 0 | 1 |
| C | 1 | 0 | 0 | 1 | 2 |
| D | 0 | 0 | 0 | 0 | 0 |
| In-degree | 1 | 1 | 1 | 1 |  |

| Basis | Adjacency matrix | Adjacency list |
|---|---|---|
| Structure | $V \times V$ 2-D array | Array of neighbour lists |
| Space | $O(V^2)$ | $O(V + E)$ |
| Check edge $(u, v)$ | $O(1)$ | $O(\text{degree of } u)$ |
| Best for | Dense graphs, matrix maths | Sparse graphs (social networks) |
| Undirected graph | Symmetric matrix | Each edge stored twice |

#### Where graphs are used in ML

- **Social networks**: users = nodes, friendships = edges; friend suggestion is **link prediction**.
- **Recommendation systems**: user-item bipartite graph (user bought / rated item); recommend items linked to similar users.
- **Knowledge graphs**: entities and facts as triples, e.g. (Delhi, capital of, India); used by search engines to answer questions (Google introduced its Knowledge Graph in 2012).
- **Chemistry / biology**: molecules with atoms as nodes and bonds as edges; predict molecule properties.
- **Road networks**: junctions and roads; travel-time estimation and route planning.
- **Fraud detection**: accounts and transactions forming suspicious rings.

| Basis | Numerical representation | Graph representation |
|---|---|---|
| Unit | Feature vector per example | Nodes and edges |
| Captures | Properties of each item | Relationships between items |
| Storage | $n \times d$ matrix | Adjacency matrix / list |
| Assumption | Examples treated as independent | Examples linked to each other |
| Example | House price table | Friendship network |

> **Mnemonic** Graph types "**D-U-W**" = Directed, Undirected, Weighted. Storage "**M-L**" = Matrix (dense), List (sparse) - "Matrix for Many edges, List for Less".

> **Common mistake:** Writing a non-symmetric matrix for an undirected graph. Every undirected edge $u\text{-}v$ must appear at both $[u][v]$ and $[v][u]$.

> **Quick recall** $G = (V, E)$. Matrix $O(V^2)$, list $O(V + E)$. Used in social networks, recommendation, knowledge graphs, molecules, maps.

### 1.12 Applications of Machine Learning

ML is already inside the apps you use daily: spam filters, video suggestions, maps, voice assistants. (roz ke apps mein ML)

> **Definition: Applications of machine learning** are real-world tasks where a model learned from data performs prediction, classification, grouping or decision making, such as spam filtering, recommendation, fraud detection, medical diagnosis, speech recognition and autonomous driving.

**Fig 1.20 · Major application areas of machine learning**

Diagram labels: Internet | spam filter, search, recommendations | Finance | fraud detection, credit scoring | Healthcare | scan analysis, risk prediction | Language | speech, translation, chatbots | Vision | face unlock, number plates | Transport | ETA, driver assistance

Draw it: 2 rows × 3 boxes, domain on top, two examples below.

| Domain | Application | ML task | Type |
|---|---|---|---|
| Email | Spam filtering (e.g. Gmail's spam folder) | Classification | Supervised |
| E-commerce / OTT | Product and video recommendations (Amazon, Netflix, YouTube) | Recommendation, clustering of users | Supervised + unsupervised |
| Banking / payments | Flagging unusual card or UPI transactions | Classification, anomaly detection | Supervised + unsupervised |
| Healthcare | Detecting disease signs in X-rays or retina images | Image classification | Supervised |
| Food delivery | Predicting delivery time | Regression | Supervised |
| Real estate | House price prediction | Regression | Supervised |
| Retail | Customer segmentation, market basket analysis | Clustering, association | Unsupervised |
| Speech / language | Voice assistants, Google Translate | Speech recognition, translation | Supervised (deep learning) |
| Vision | Face unlock on phones, number-plate reading | Classification, detection | Supervised |
| Games | AlphaGo defeating Lee Sedol (2016) | Decision making | Reinforcement (+ supervised) |
| Robotics / cars | Driver assistance, robot control | Perception + control | Supervised + reinforcement |
| Agriculture | Crop disease detection from leaf photos | Image classification | Supervised |
| Manufacturing | Process optimization, control and troubleshooting | Regression, anomaly detection | Supervised + unsupervised |
| Telecommunications | Analysing call patterns for network optimization and service quality | Clustering, prediction | Unsupervised + supervised |

- **Prediction**: numbers about the future (sales, delivery time, weather).
- **Recognition**: images, speech, handwriting (a classic example in Mitchell).
- **Personalisation**: feeds, ads, playlists. (har user ke liye alag)
- **Anomaly / fraud detection**: rare, unusual events.
- **Decision and control**: games, robots, traffic signals.
- **Large-scale science**: physics, astronomy and biology now produce more data than people can analyse manually; the World Wide Web is too large to be searched by hand.
- **Data mining**: applying ML methods to large databases is called data mining - a large volume of data is processed to construct a simple model with valuable use, e.g. high predictive accuracy (Mitchell also lists discovering useful patterns in large databases as a key use).

> **Mnemonic** "**S-R-F-H-S-V**" = Spam, Recommendation, Fraud, Healthcare, Speech, Vision - "**S**ome **R**ich **F**riends **H**ave **S**mart **V**ehicles".

> **Quick recall** For each application write: domain, task (classification / regression / clustering / control), type (supervised / unsupervised / RL).

### 1.13 Machine learning basic concepts: components of the learning process

Every learner - human or machine - goes through the same four stages: store facts, form a concept from them, apply the concept to new cases, and check how well it worked. (store - samajhna - lagana - jaanchna)

> **Definition:** The learning process, whether by a human or a machine, has four components: **data storage**, **abstraction**, **generalization** and **evaluation**.

**Fig 1.21 · The four components of the learning process**

Diagram labels: Data storage | facts, past experience | extract | Abstraction | fit a model, form concepts | apply widely | Generalization | rules for new, similar cases | check | Evaluation | feedback -> improve

Draw it: four boxes in a row joined by arrows, label each arrow (extract / apply widely / check).

- **Data storage**: facilities to store and retrieve large amounts of data. A human stores data in the **brain** and retrieves it using electrochemical signals; a computer uses hard disks, flash memory and RAM.
- **Abstraction**: extracting knowledge from the stored data by creating general concepts about the data as a whole. **Training** = the process of fitting a model to a dataset; once trained, the data is summarised into an abstract form (the model).
- **Generalization**: turning that abstracted knowledge into a form usable for future action, on tasks that are **similar but not identical** to ones already seen. The goal is to find the properties of the data most relevant to future tasks.
- **Evaluation**: giving feedback to the user on how useful the learned knowledge is; this feedback is used to improve the whole learning process (loop back to earlier stages).

| Component | Question it answers |
|---|---|
| Data storage | Where does the raw data live, and how is it retrieved? |
| Abstraction | What model / concept fits the stored data? |
| Generalization | Does the concept work on new, similar cases? |
| Evaluation | How good is the result, and what should be improved? |

> **Example: learning to ride a bicycle (human learner)**

> Data storage: memory of every past attempt and fall.

> Abstraction: the brain forms a "balance rule" - lean into the turn, pedal steady.

> Generalization: the same balance rule lets you ride a friend's unfamiliar bicycle.

> Evaluation: fewer falls over time -> feedback that the rule works.

> Same four stages as a machine learner: store -> abstract -> generalize -> evaluate

> **Mnemonic** "**D**on't **A**void **G**etting **E**valuated" = Data storage, Abstraction, Generalization, Evaluation.

> **Common mistake:** Confusing these four *components of the learning process* with Mitchell's four *design choices* in 1.4 (training experience, target function, representation, algorithm). Both are "four steps" but they answer different exam questions - this one is about the general nature of learning; 1.4 is about designing one specific learner (checkers).

> **Quick recall** Data storage (brain / HDD) -> Abstraction (train a model) -> Generalization (apply to new cases) -> Evaluation (feedback, improve).

### 1.14 Data representation: understanding raw data (units, examples, features, forms)

Before data becomes a feature vector (1.10), decide what one "row" of data means, what its "columns" are, and whether each column is a plain number, an unordered category, or an ordered category. (row = example, column = feature)

> **Definition:** A **unit of observation** is the smallest entity with measured properties of interest (a person, an object, a time point, a geographic region, a measurement). An **example** (also called an **instance**, **case** or **record**) is one recorded unit; a **feature** (also called an **attribute** or **variable**) is one recorded property. Examples and features are usually collected in a **matrix format**: rows = examples, columns = features.

**Fig 1.22 · Examples and features collected in a matrix (automobile data; 9 examples 6 features)**

Diagram labels: year | model | price | mileage | color | transmission | 2011 | SEL | 21992 | 7413 | Yellow | AUTO | 20995 | 10926 | Gray | 2012 | SE | 17500 | 8367 | White | MANUAL | … | \times

Draw it: a table, 6 labelled columns (features) as a bracket on top, rows down the side labelled "examples".

- **Unit of observation** examples: a person / object / thing, a time point, a geographic region, a measurement. Units are sometimes combined, e.g. **person-years**.
- Domains from the class notes: **cancer detection** (unit = patient; features = gender, age, blood pressure, biopsy finding); **pet selection** (unit = person; features = age, home region, family income); **spam e-mail** (unit = e-mail message; features = the words used in it).
- Automobile data (Fig 1.22): $n = 9$ examples, $d = 6$ features (year, model, price, mileage, color, transmission) $\rightarrow$ a $9 \times 6$ matrix, same idea as the $3 \times 3$ house matrix in 1.2.
- **Numeric data**: a feature measured in numbers (price, mileage, age).
- **Categorical (nominal) data**: a feature with a limited, fixed set of qualitative values that have **no natural order** (color, model, transmission).
- **Ordinal data**: a nominal feature whose categories fall in an **ordered list**, e.g. clothing size (small, medium, large) or customer satisfaction (not at all happy → very happy).

**Fig 1.23 · The three forms of data**

Diagram labels: Numeric | measured in numbers: price, mileage, age | Categorical (nominal) | fixed values, no order: color, model, transmission | Ordinal | fixed values, ordered: shirt size, satisfaction rating

Draw it: 3 boxes in a row, one form name and one example each.

| Basis | Numeric | Categorical (nominal) | Ordinal |
|---|---|---|---|
| Values | Measured numbers | Fixed set, unordered | Fixed set, ordered |
| Example | price, mileage, age | color, model, transmission | shirt size (small/medium/large) |
| Best encoding for ML | used directly, or scaled (1.10) | one-hot encoding | rank-preserving numeric code |

> **Example: classifying the features in Fig 1.22 by form**

> year, price, mileage: **numeric** (measured in numbers).

> model, color, transmission: **categorical** (a fixed list of values with no order between them).

> 6 features: 3 numeric, 3 categorical (none ordinal in this particular table)

> **Mnemonic** "**N**o **C**ats **O**utside" = Numeric, Categorical, Ordinal.

> **Common mistake:** One-hot encoding an ordinal feature (e.g. small/medium/large) throws away its order. A rank-preserving numeric code (small=1, medium=2, large=3, as in label encoding) usually works better for ordinal data than for unordered categorical data - see 1.10.

> **Quick recall** Unit of observation → example (row) → feature (column); $n$ examples $\times$ $d$ features = matrix. Numeric vs categorical (unordered) vs ordinal (ordered).

### 1.15 Short answers (1 mark)

- **Define machine learning (Mitchell).**: A program learns from experience E with respect to tasks T and performance measure P if its performance at T, measured by P, improves with E.

- **What is a well-posed learning problem? Give T, P, E for checkers.**: A learning problem with clearly identified task, performance measure and experience. Checkers: T = playing checkers, P = % games won, E = games played against itself.

- **Differentiate traditional programming and ML.**: Traditional: data + hand-written rules → output. ML: data + example outputs → learned rules (model), which then predict outputs for new data.

- **How are AI, ML and DL related?**: $\text{DL} \subset \text{ML} \subset \text{AI}$. AI = intelligent behaviour by machines; ML = AI that learns from data; DL = ML using multi-layer neural networks.

- **What is overfitting?**: The model fits training data including noise, giving very low training error but high test error, i.e. poor generalization. Caused by high variance.

- **Define generalization.**: The ability of a learned model to perform well on new, unseen data drawn from the same distribution as the training data.

- **What is a hypothesis space?**: The set $H$ of all candidate functions a learner can choose from; learning is a search through $H$ for the hypothesis that best fits the data.

- **List the four choices in designing a learning system.**: (1) Training experience, (2) target function, (3) representation of target function, (4) function approximation (learning) algorithm.

- **Name the four modules of Mitchell's final design.**: Performance System, Critic, Generalizer, Experiment Generator.

- **Write the LMS weight update rule.**: $w_i \leftarrow w_i + \eta\,\big(V_{train}(b) - \hat{V}(b)\big)\,x_i$ where $\eta$ is a small learning rate and $x_i$ is the $i$ -th board feature.

- **List any four issues in machine learning.**: Choice of algorithm, amount of training data, use of prior knowledge, choice of representation (also: data quality, overfitting, bias, interpretability).

- **Differentiate classification and regression.**: Both are supervised. Classification predicts a discrete class (spam / not spam); regression predicts a continuous value (house price).

- **What is unsupervised learning? Give two tasks.**: Learning patterns from unlabelled data. Tasks: clustering (K-means) and dimensionality reduction (PCA); also association rules.

- **Define agent, state, action and reward in RL.**: Agent = learner that acts; state = current situation; action = choice made by the agent; reward = numeric feedback from the environment for that action.

- **What is semi-supervised learning?**: Learning from a small labelled set together with a large unlabelled set, used when labelling data is expensive.

- **What is a feature vector and a feature matrix?**: Feature vector = the $d$ numeric features of one example, $x \in \mathbb{R}^d$. Feature matrix = $n$ examples stacked as rows, size $n \times d$.

- **Differentiate label encoding and one-hot encoding.**: Label encoding gives each category one integer (Blue 0, Green 1, Red 2). One-hot gives one 0/1 column per category ($\text{Red} = [0, 0, 1]$), avoiding false order.

- **Differentiate adjacency matrix and adjacency list.**: Matrix: $V \times V$ array, $O(V^2)$ space, $O(1)$ edge check, good for dense graphs. List: neighbours per node, $O(V + E)$ space, good for sparse graphs.

- **Name the four components of the learning process.**: Data storage, abstraction (fit a model), generalization (apply to new cases), evaluation (feedback to improve).

- **Differentiate data storage/abstraction from Mitchell's design choices.**: Data storage-abstraction-generalization-evaluation describes learning in general (human or machine). Mitchell's training experience-target function-representation-algorithm describes designing one specific learner (e.g. the checkers player).

- **Define unit of observation, example and feature.**: Unit of observation = the smallest entity with measured properties (person, time point, region). Example (instance/case/record) = one recorded unit. Feature (attribute/variable) = one recorded property.

- **List the three forms of data with an example each.**: Numeric (price, mileage) - measured in numbers; categorical/nominal (color, model) - fixed unordered values; ordinal (shirt size small/medium/large) - fixed, ordered values.

- **What is a discriminant in a classification problem?**: A rule or function used to assign a label to a new observation, e.g. IF $\text{Score1}+\text{Score2} \ge 60$ THEN Pass ELSE Fail.

### 1.16 Long-answer frames (8 marks)

#### Q1. What is machine learning? Explain a well-posed learning problem with examples, and compare ML with traditional programming and with AI and DL.

1. Informal definition (commonly attributed to Samuel) and Mitchell's formal T/P/E definition.
2. Explain T, P, E; well-posed learning problem.
3. Table of T/P/E for checkers, handwriting recognition, robot driving, spam filter.
4. Draw Fig 1.1 (traditional vs ML) and write the comparison table.
5. Draw Fig 1.2 ($\text{AI} \supset \text{ML} \supset \text{DL}$) with the AI/ML/DL table.
6. When to use ML: rules hard to write, changing rules, large data.
7. Worked example: spam accuracy $92/100 = 92\%$.
8. Conclusion: ML turns data into improving performance.

#### Q2. Explain the steps in designing a learning system with the checkers example. Draw the final design.

1. Introduction: learning problem T = checkers, P = % games won, E = self-play.
2. Draw Fig 1.6 (four design choices).
3. Choosing training experience: direct vs indirect feedback, credit assignment, control of sequence, representative distribution.
4. Choosing target function: $\text{ChooseMove}: B \to M$ vs $V: B \to \mathbb{R}$; ideal values $+100$ / $-100$ / $0$.
5. Choosing representation: $\hat{V}(b) = w_0 + w_1 x_1 + \cdots + w_6 x_6$ with the six features.
6. Choosing algorithm: $V_{train}(b) \leftarrow \hat{V}(\text{Successor}(b))$; LMS rule; worked weight update example.
7. Draw Fig 1.7 (Performance System, Critic, Generalizer, Experiment Generator) and the module table.
8. Conclusion: other choices of representation and algorithm give other learners.

#### Q3. Discuss perspectives and issues in machine learning.

1. Perspective: learning as search in hypothesis space (Mitchell definition); draw Fig 1.8.
2. Checkers example: $H$ = all weight settings; LMS searches $H$.
3. Other perspectives: statistical/probabilistic, optimization, function approximation; draw Fig 1.9; contributing disciplines table.
4. Mitchell's six issues with one line each; draw Fig 1.10.
5. Practical issues: data quality, insufficient data, overfitting, bias and fairness, interpretability, computation, privacy, concept drift.
6. Issue-effect-remedy table.
7. Conclusion.

#### Q4. Explain the types of machine learning with suitable diagrams and examples. Compare them.

1. Introduction: types depend on the feedback available; draw Fig 1.11.
2. Supervised: definition, Fig 1.12, classification vs regression with Fig 1.13, algorithms, examples. Discriminant idea with the Score1/Score2 pass-fail example (two rules disagreeing on a new point); general regression model $y=f(x,\theta)$ with the car-price example; healthy/sick patient example.
3. Unsupervised: definition, clustering / dimensionality reduction / association (Fig 1.14), customer segmentation example; same patient data with the label hidden.
4. Reinforcement: agent, environment, state, action, reward, policy; draw Fig 1.15; exploration vs exploitation; maze example.
5. Semi-supervised in brief.
6. Comparison table of supervised, unsupervised, reinforcement.
7. Conclusion: choice depends on data and goal.

#### Q5. Explain numerical data representation in ML: feature vectors, encoding of categorical data and feature scaling, with examples.

1. Why numbers are needed; definition of feature vector and $n \times d$ feature matrix; draw Fig 1.16.
2. House example: $x = (1200, 3, 5)$; $X$ is $3 \times 3$.
3. Label encoding and one-hot encoding with the colour example and table.
4. Min-max scaling: marks example → $[0, 0.25, 0.5, 0.75, 1]$.
5. Z-score: $\mu = 70$, $\sigma = 21.21$ → $[-1.41, -0.71, 0, 0.71, 1.41]$; min-max vs z-score table.
6. Images as pixel matrices: draw Fig 1.17; $28 \times 28$ → 784 features.
7. Text as bag-of-words with the two-document example.
8. Conclusion: good representation often matters as much as the algorithm.

#### Q6. What is graph representation of data? Explain adjacency matrix and adjacency list with an example and list uses of graphs in ML.

1. Definition $G = (V, E)$; node, edge, degree; directed, undirected, weighted.
2. Draw Fig 1.18; write its $4 \times 4$ adjacency matrix and adjacency list.
3. Draw Fig 1.19 (directed); its matrix with in/out-degree.
4. Matrix vs list comparison table (space, edge check, best use).
5. Uses: social networks (link prediction), recommendation (user-item graph), knowledge graphs, molecules, road networks, fraud rings; mention GNNs.
6. Numerical vs graph representation table.
7. Conclusion.

#### Q7. Describe various applications of machine learning.

1. Introduction: ML used wherever patterns in data help decisions.
2. Draw Fig 1.20 (application areas).
3. Explain 6-8 applications, each with domain, task and learning type (use the applications table).
4. Link at least one example to each type: spam (supervised), segmentation (unsupervised), AlphaGo (reinforcement).
5. Mention ML workflow used to build them (Fig 1.5) and the issues they face (bias, privacy).
6. Conclusion.

#### Q8. Describe the basic components of the machine learning process, and explain how data is understood in terms of units of observation, examples, features and forms of data.

1. Introduction: learning (human or machine) has four components.
2. Draw Fig 1.21; explain data storage, abstraction, generalization, evaluation with the component table.
3. Bicycle-riding example; contrast with Mitchell's four design choices (1.4).
4. Definitions: unit of observation, example (instance/case/record), feature (attribute/variable).
5. Draw Fig 1.22 (examples $\times$ features matrix); cancer detection / pet selection / spam e-mail domains.
6. Forms of data: numeric, categorical (nominal), ordinal; draw Fig 1.23 and the comparison table.
7. Conclusion: good data understanding comes before numerical representation (1.10).

## Unit II Machine Learning - Supervised Learning (Regression / Classification)

Learning from labelled examples: KNN, decision trees, Naive Bayes, linear and logistic regression, SVM and kernel methods.

### 2.1 Supervised learning: regression vs classification

A teacher gives questions WITH answers; the student learns the pattern and then answers new questions. (answer key ke saath padhai)

> **Definition: Supervised learning** is learning a function f that maps an input x to an output y from a training set of labelled pairs (x, y), so that f can predict y for new, unseen x.

**Fig 2.1 · Supervised learning pipeline**

Diagram labels: Labelled data | (x, y) pairs | train | Model f(x) | new x | Prediction ŷ

Draw it: three boxes left to right, arrows labelled "train" and "new x".

**Fig 2.2 · Two types of supervised learning and the algorithms of this unit**

Diagram labels: Supervised learning | Regression | (number output) | Linear regression | Classification | (class output) | KNN | Decision tree | Naive Bayes | Logistic reg. | SVM

Draw it: root box, two children (Regression, Classification), algorithm names as leaves.

- **Features** (x) = input attributes; **label / target** (y) = the known answer.
- **Regression**: y is continuous, e.g. predicting a flat's price or tomorrow's temperature.
- **Classification**: y is a category, e.g. spam / not spam, pass / fail. (dabba chunna)
- **Training set** is used to fit the model; **test set** checks it on unseen data.
- **Overfitting** = model memorises training data and fails on new data; **underfitting** = model too simple to capture the pattern.
- Note: KNN and decision trees can also do regression (average of neighbours / leaf mean); SVM has a regression form (SVR).

| Point | Regression | Classification |
|---|---|---|
| Output | Continuous number | Discrete class label |
| Example | House price, marks | Spam / not spam |
| Typical error measure | MSE, $R^2$ | Accuracy, log-loss |
| Algorithm in unit | Linear regression | KNN, DT, NB, logistic, SVM |

> **Quick recall** Supervised = labelled data. Number output = regression, class output = classification.

### 2.2 Nearest-Neighbours (K-Nearest Neighbours, KNN)

"Tell me who your neighbours are, I'll tell you who you are." A new student in a hostel is guessed to like cricket if most of the nearest roommates do. (jaisa padosi, waisa tum)

> **Definition: K-Nearest Neighbours** is a non-parametric, instance-based supervised algorithm that classifies a new point by the **majority class of its k closest training points** (for regression: the average of their values), closeness measured by a distance such as Euclidean distance.

**Fig 2.3 · KNN: query Q and the circle holding its 3 nearest neighbours (D, B, C)**

Diagram labels: x | y | A | B | C | D | E | F | Q (3,3) | Red | Blue | Query | dashed circle holds the k = 3 nearest

Draw it: x-y axes, filled dots (Red), hollow dots (Blue), a square for Q, dashed circle around Q through the 3rd nearest point.

**Fig 2.4 · KNN algorithm flowchart**

Diagram labels: Start | Training data + query point + k | Compute distance to every training point | Sort distances in ascending order | Take the k nearest points | Majority vote of their classes | Output predicted class | Stop

Draw it: oval, parallelogram, 4 process boxes top to bottom, parallelogram, oval.

#### Distance formulas (points p = (x1, y1), q = (x2, y2))

- **Euclidean distance** (straight-line distance): $d = \sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2}$ In $n$ dimensions: $d = \sqrt{\sum (p_i - q_i)^2}$.
- **Manhattan distance** $d = |x_1 - x_2| + |y_1 - y_2|$ (city-block distance, like walking along Chandigarh's grid of sectors). (gali-gali chal ke)
- **Minkowski** $d = \left(\sum |p_i - q_i|^p\right)^{1/p}$; $p = 1$ gives Manhattan, $p = 2$ gives Euclidean.

#### Key points

- **Choosing k**: small $k$ ($k = 1$) is noisy and overfits; large $k$ smooths too much and underfits. Pick $k$ by trying values on validation data; a common rule of thumb starts near $\sqrt{n}$.
- **Odd k** for two classes avoids a tie in voting ($k = 3, 5, 7$).
- **Feature scaling** is compulsory: a feature measured in lakhs (salary) swamps one measured in years (age). Use min-max normalisation or standardisation first.
- **Lazy learner**: no training phase, it just stores data; all work happens at prediction time, so prediction is slow for big data. (exam ke din hi padhta hai)
- **Weighted KNN**: closer neighbours get larger vote weight (e.g. $1/\text{distance}$).

> **Worked example** (values computed in Python, 3 decimals)

> Training: A(0,3) Red, B(2,2) Red, C(3,1) Red, D(4,3) Blue, E(5,5) Blue, F(4,6) Blue. Query $Q = (3,3)$, $k = 3$.

| Point | Class | Euclidean $= \sqrt{(x-3)^2 + (y-3)^2}$ | Distance | Manhattan | Rank |
|---|---|---|---|---|---|
| D(4,3) | Blue | $\sqrt{1 + 0} = \sqrt{1}$ | 1.000 | 1 | 1 |
| B(2,2) | Red | $\sqrt{1 + 1} = \sqrt{2}$ | 1.414 | 2 | 2 |
| C(3,1) | Red | $\sqrt{0 + 4} = \sqrt{4}$ | 2.000 | 2 | 3 |
| E(5,5) | Blue | $\sqrt{4 + 4} = \sqrt{8}$ | 2.828 | 4 | 4 |
| A(0,3) | Red | $\sqrt{9 + 0} = \sqrt{9}$ | 3.000 | 3 | 5 |
| F(4,6) | Blue | $\sqrt{1 + 9} = \sqrt{10}$ | 3.162 | 4 | 6 |

> $k = 3$ nearest: D (Blue), B (Red), C (Red) → votes Red = 2, Blue = 1.

> Compare $k = 1$: only D → Blue. So the answer depends on k.

> $k = 3$ → Q is classified Red

| Advantages | Disadvantages |
|---|---|
| Very simple, no training time | Slow prediction (distance to every point) |
| Works for classification and regression | Needs feature scaling |
| Naturally handles many classes | Sensitive to noise and irrelevant features |
| Non-linear boundaries for free | Poor in high dimensions (curse of dimensionality); memory heavy |

- **Applications**: recommendation ("users similar to you liked"), handwritten digit recognition, simple medical diagnosis from similar patients, filling missing values (KNN imputation).

#### Effect of the value of k

The same query can flip class as $k$ changes, which is exactly why $k$ is tuned, not fixed at 1.

> **Worked example** (computed in Python, 3 decimals) · A(1,1) Red, B(2,2) Red, C(3,2) Blue, D(4,3) Blue, E(5,4) Blue; query $Q = (3,3)$

> Sorted distances from $Q$: C 1.000 Blue, D 1.000 Blue, B 1.414 Red, E 2.236 Blue, A 2.828 Red

> $k=1$: nearest is C/D → Blue. $k=3$: C, D, B → Blue 2, Red 1 → Blue. $k=5$: Blue = C,D,E = 3, Red = A,B = 2 → Blue

> All three of $k=1,3,5$ agree here (Blue) — on a different dataset a larger $k$ CAN change the answer, so it must be checked, never assumed.

#### Minkowski distance — worked example

> **Worked example** (computed in Python, 3 decimals) · $P = (2,3)$, $Q = (5,7)$, $p = 3$

> $d = \left(|2-5|^3 + |3-7|^3\right)^{1/3} = (3^3+4^3)^{1/3} = (27+64)^{1/3} = 91^{1/3}$

> $d \approx 4.498$

#### Feature scaling before KNN

KNN is purely distance-based, so a feature on a bigger numeric scale (salary in ₹) silently dominates one on a small scale (age in years). **Min-Max normalisation** fixes this: $x' = \frac{x - x_{min}}{x_{max} - x_{min}}$

> **Worked example** (computed in Python, 4 decimals) · A(20, 30000) No, B(25, 40000) No, C(30, 50000) Yes, D(35, 60000) Yes; query $Q = (28, 45000)$, $k=1$

> Age: min 20, max 35 → $Q'_{age} = \dfrac{28-20}{35-20} = 0.533$. Salary: min 30000, max 60000 → $Q'_{sal} = \dfrac{45000-30000}{60000-30000} = 0.500$

> Scaled table: A(0, 0), B(0.333, 0.333), C(0.667, 0.667), D(1, 1). Distances from $Q' = (0.533, 0.500)$: A 0.7311, B 0.2603, C 0.2134, D 0.6839

> Nearest = C → Q is classified **Yes** (without scaling, the salary column alone would have decided the answer)

#### Weighted KNN

Weighted KNN gives each neighbour a vote of $w_i = \frac{1}{d_i}$ instead of one vote each, so one very close neighbour can outweigh two farther ones.

> **Worked example** (computed in Python, 3 decimals) · nearest 3 of some query: A dist 0.5 Red, B dist 1.5 Blue, C dist 2 Blue

> Ordinary majority vote: Blue = 2, Red = 1 → Blue

> Weights $w = 1/d$: $w_A = 1/0.5 = 2$, $w_B = 1/1.5 = 0.667$, $w_C = 1/2 = 0.5$

> Weighted vote: Red $= 2$; Blue $= 0.667 + 0.5 = 1.167$

> Weighted KNN → **Red** — the OPPOSITE of the majority vote, because A is so close it outweighs B and C together

#### KNN for regression

For a numeric target, KNN averages the neighbours' values instead of voting: plain average $\hat{y} = \dfrac{1}{k}\sum y_i$, or weighted $\hat{y} = \dfrac{\sum w_i y_i}{\sum w_i}$ with $w_i = 1/d_i$.

> **Worked example** (computed in Python, 2 decimals) · house size vs price (₹ lakh): A(1000,50) B(1200,60) C(1500,75) D(1800,90) E(2000,100); predict the price at size 1600, $k=3$

> Distances (1D, $|x_1-x_2|$): C 100, D 200, B 400 are the 3 nearest → prices 75, 90, 60

> Plain average: $\hat{y} = \dfrac{75+90+60}{3} = 75$

> Weighted ($w = 1/d$): $w_C = 0.01$, $w_D = 0.005$, $w_B = 0.0025$; $\hat{y} = \dfrac{0.01(75)+0.005(90)+0.0025(60)}{0.01+0.005+0.0025} = \dfrac{1.35}{0.0175}$

> Plain average $= 75$; weighted average $\approx 77.14$

#### Categorical features and tie-breaking

- When features are categories, not numbers, use a **matching (Hamming) distance**: $d =$ number of mismatched attributes.
- **Tie** (equal votes, e.g. $k=4$ giving 2-2): break it by (a) the single closest neighbour's class, (b) switching to an odd $k$, (c) weighted KNN, or (d) a fixed rule decided in advance.

> **Worked example** · A(Young,High) No, B(Young,Medium) No, C(Middle,High) Yes, D(Old,High) Yes; query (Middle, High)

> Mismatches: A = 1 (Age differs), B = 2 (both differ), C = 0 (both match), D = 1 (Age differs)

> Nearest = C (distance 0) → Purchased = **Yes**

#### Choosing k, and judging the classifier

Try several $k$ on validation data and keep the one with the highest accuracy $\left(\text{Accuracy} = \dfrac{\text{Correct}}{\text{Total}} \times 100\right)$.

| $k$ | 1 | 3 | 5 | 7 | 9 |
|---|---|---|---|---|---|
| Accuracy | 85% | 90% | **95%** | 90% | 80% |

Highest accuracy is at $k = 5$, so $k = 5$ is chosen — never at $k=1$ by default, and never by a formula alone.

> **Mnemonic D-S-K-V**: **D**istance to all, **S**ort, pick **K**, **V**ote.

> **Common mistake:** KNN has no "training" of weights. "k" is the number of neighbours, not the number of classes or clusters (that is k-means, an unsupervised method).

> **Quick recall** KNN = lazy learner; find k nearest by Euclidean distance, majority vote; odd k, scale features.

### 2.3 Decision Trees (ID3, entropy, information gain, Gini)

A decision tree is a game of "20 questions": ask the most useful question first, then keep asking until the answer is clear. (sawaal pe sawaal, jawab tak)

> **Definition:** A **decision tree** is a tree-shaped supervised model in which each **internal node** tests an attribute, each **branch** is an outcome of the test, and each **leaf node** holds a class label (or a value, for regression). Prediction follows one path from root to leaf.

**Fig 2.5 · Decision tree built by ID3 from Table 2.3 (rectangles = attribute tests, rounded = leaves)**

Diagram labels: Outlook | Sunny | Rainy | Yes (Play) | Wind | Strong | Weak | No | leaf | (pure: 5 Yes) | root node

Draw it: root box "Outlook", two branches; Sunny → leaf Yes; Rainy → box "Wind" → Strong: No, Weak: Yes.

**Fig 2.6 · ID3 decision-tree construction flowchart (recursive)**

Diagram labels: Start | Training set S, attribute list | Compute entropy H(S) | Compute IG(S, A) for each attribute | Choose attribute with highest gain as node | Split S into subsets, one per value | Subset pure or no attribute left? | Yes: make leaf (majority class). No: repeat for subset | Stop

Draw it: oval, parallelogram, 4 boxes, diamond "pure?", box "leaf / repeat", oval.

#### Formulas

- **Entropy** (impurity, disorder): $H(S) = -\sum p_i \log_2 p_i$ where $p_i$ = fraction of class $i$. $H = 0$ for a pure set; $H = 1$ for a 50-50 two-class set. (kitna ghalmel hai)
- **Information gain**: $IG(S,A) = H(S) - \sum_v \frac{|S_v|}{|S|} H(S_v)$ ID3 picks the attribute with **maximum gain**.
- **Gini index** (used by **CART**): $Gini(S) = 1 - \sum p_i^2$ 0 = pure, 0.5 = worst for two classes. CART picks the split with the **lowest weighted Gini** and builds binary trees.
- **ID3** (Quinlan) uses information gain; **C4.5** improves it with gain ratio and handles numeric attributes; **CART** uses Gini.

> **Worked example** (ID3, computed in Python, 4 decimals) · **Table 2.3** Play cricket?

| # | Outlook | Wind | Humidity | Play |
|---|---|---|---|---|
| 1 | Rainy | Strong | High | No |
| 2 | Rainy | Strong | Normal | No |
| 3 | Rainy | Strong | Normal | No |
| 4 | Rainy | Strong | Normal | No |
| 5 | Rainy | Weak | High | Yes |
| 6 | Sunny | Strong | Normal | Yes |
| 7 | Sunny | Strong | Normal | Yes |
| 8 | Sunny | Weak | High | Yes |
| 9 | Sunny | Weak | High | Yes |
| 10 | Sunny | Weak | Normal | Yes |

> Step 1 · Parent: 6 Yes, 4 No. $H(S) = -0.6 \log_2 0.6 - 0.4 \log_2 0.4 = 0.6(0.7370) + 0.4(1.3219) = 0.9710$

> Step 2 · Outlook: Sunny 5Y/0N → $H = 0$; Rainy 1Y/4N → $H = -0.2 \log_2 0.2 - 0.8 \log_2 0.8 = 0.7219$

> weighted $= \dfrac{5}{10}(0) + \dfrac{5}{10}(0.7219) = 0.3610$ → $IG = 0.9710 - 0.3610 = 0.6100$

> Step 3 · Wind: Strong 2Y/4N → $H = 0.9183$; Weak 4Y/0N → $H = 0$

> weighted $= \dfrac{6}{10}(0.9183) + \dfrac{4}{10}(0) = 0.5510$ → $IG = 0.4200$

> Step 4 · Humidity: High 3Y/1N → $H = 0.8113$; Normal 3Y/3N → $H = 1.0000$

> weighted $= \dfrac{4}{10}(0.8113) + \dfrac{6}{10}(1) = 0.9245$ → $IG = 0.0464$

> Step 5 · Highest gain = Outlook (0.6100) → ROOT. Sunny branch is pure → leaf Yes.

> Step 6 · Rainy subset (1Y/4N, $H = 0.7219$): $IG(\text{Wind}) = 0.7219$, $IG(\text{Humidity}) = 0.3219$ → split on Wind. Strong → No (4/4), Weak → Yes (1/1): all leaves pure.

> Gini check: $Gini(\text{parent}) = 1 - (0.6^2 + 0.4^2) = 0.4800$; weighted Gini: Outlook 0.1600, Wind 0.2667, Humidity 0.4500 → lowest is Outlook, same root.

> Root = Outlook; tree of Fig 2.5. New day (Rainy, Weak) → Play = Yes

#### Overfitting and pruning

- **Overfitting**: a fully grown tree keeps splitting until every leaf is pure, learning noise; it scores well on training data but poorly on test data.
- **Pre-pruning** (early stopping): stop growing when depth limit, minimum samples per node, or minimum gain is reached.
- **Post-pruning**: grow the full tree, then remove sub-trees that do not improve accuracy on validation data (e.g. reduced-error pruning, cost-complexity pruning in CART). (faltu shaakhein kaat do)

| Advantages | Disadvantages |
|---|---|
| Easy to understand, can be drawn and explained as if-else rules | Overfits easily without pruning |
| No feature scaling needed | Unstable: small data change can change the whole tree |
| Handles categorical and numeric data | Greedy splits, not guaranteed globally best |
| Fast prediction | Biased towards attributes with many values (ID3) |

| Point | ID3 | CART |
|---|---|---|
| Split measure | Information gain (entropy) | Gini index |
| Tree shape | Multi-way splits | Binary splits |
| Task | Classification | Classification and regression |

- **Applications**: loan approval rules at banks, medical diagnosis checklists, customer churn prediction, base learner of Random Forest.

#### Entropy for more than two classes

The same $-\sum p_i \log_2 p_i$ formula works for any number of classes, not only Yes/No.

> **Worked example** (computed in Python, 4 decimals) · a node has Class A = 3, Class B = 2, Class C = 1

> $P(A)=0.5$, $P(B)=0.3333$, $P(C)=0.1667$

> $H(S) = -0.5\log_2 0.5 - 0.3333\log_2 0.3333 - 0.1667\log_2 0.1667 = 0.5000+0.5283+0.4308$

> $H(S) \approx 1.4591$ (more classes can push entropy above 1 — the maximum for 3 equally-likely classes is $\log_2 3 \approx 1.585$)

#### Gain ratio and split information (used by C4.5)

- Information gain alone favours an attribute that splits into many small groups (like an ID number: gain $\approx 1$ but useless for prediction). **C4.5** corrects this with the **gain ratio**: $GainRatio(S,A) = \frac{IG(S,A)}{SplitInfo(A)}, \qquad SplitInfo(A) = -\sum_v \frac{|S_v|}{|S|}\log_2 \frac{|S_v|}{|S|}$
- $SplitInfo$ has the same " $-\sum p \log_2 p$ " shape as entropy, but over the SIZES of the groups, not the class labels. C4.5 picks the attribute with the highest gain ratio.

**Fig 2.7 · One-line revision of what each algorithm optimises when choosing a split**

Diagram labels: ID3 | Entropy → Information Gain → pick MAXIMUM | C4.5 | Entropy → Gain Ratio → pick MAXIMUM | CART | Gini → Weighted Gini → pick MINIMUM

Draw it: three boxes side by side, one line of text in each.

> **Worked example** (computed in Python, 4 decimals) · parent entropy $0.80$; Attribute A splits 5/5, weighted entropy 0.40; Attribute B splits 8/2, weighted entropy 0.50

> $IG(A) = 0.80-0.40 = 0.40$; $SplitInfo(A) = -0.5\log_2 0.5 - 0.5\log_2 0.5 = 1.0000$ → $GainRatio(A) = 0.4000$

> $IG(B) = 0.80-0.50 = 0.30$; $SplitInfo(B) = -0.8\log_2 0.8 - 0.2\log_2 0.2 = 0.7219$ → $GainRatio(B) = 0.4156$

> $GainRatio(B) \gt GainRatio(A)$ → C4.5 selects **B**, even though A had the higher raw information gain

> **Common mistake:** C4.5 does NOT pick the attribute with the highest information gain — it picks the highest GAIN RATIO, precisely to remove IG's bias toward attributes with many distinct values.

#### Gini reduction

- **Gini reduction** $= Gini(\text{parent}) - \text{weighted } Gini$; CART picks the split with the highest reduction (the same choice as minimum weighted Gini).

> **Worked example** (computed in Python, 4 decimals) · parent 6 Yes, 4 No; a split gives weighted Gini $= 0.16$

> $Gini(\text{parent}) = 1-(0.6)^2-(0.4)^2 = 0.4800$

> Gini reduction $= 0.48-0.16 = 0.32$

#### Splitting a continuous attribute

C4.5/CART handle a numeric attribute (like Temperature) by testing a **threshold** and treating it as a two-way split, " $\le$ threshold" vs " $\gt$ threshold" — the threshold is chosen the same way as any other split, by maximum gain.

**Fig 2.8 · A numeric attribute split at a threshold — the same value 27.5 can be a perfect split for one attribute and useless for another**

Diagram labels: 20, No | 25, No | 30, Yes | 35, Yes | threshold 27.5

Draw it: a number line, 4 dots labelled with their value and class, one dashed vertical line at the threshold.

> **Worked example** (computed in Python) · Temperature: 20 No, 25 No, 30 Yes, 35 Yes; try threshold $27.5$

> Parent 2Y/2N: $H=1$. $\le 27.5$: 20,25 both No → $H=0$. $\gt 27.5$: 30,35 both Yes → $H=0$

> Weighted $H = \frac24(0)+\frac24(0) = 0$ → $IG = 1-0 = 1$ (a perfect threshold)

> Now Age: 20 No, 25 Yes, 30 Yes, 35 No, SAME threshold 27.5: left (20,25) is 1Y/1N ($H=1$), right (30,35) is 1Y/1N ($H=1$) → weighted $H=1$ → $IG=0$

> Same threshold, same shape of data, opposite result — the gain depends on how the classes fall on each side, never on the threshold value alone

#### Predicting with a built tree

Once a tree like Fig 2.5 is built, a new case is classified by walking root → leaf, reading off its attribute values.

> **Worked example** · using the tree of Fig 2.5 (root Outlook; Sunny → leaf Yes; Rainy → Wind → Strong: No, Weak: Yes)

> Outlook = Rain, Wind = Weak: Rain branch → Wind branch → Weak leaf

> Prediction = **Yes**

> **Worked example** · same tree

> Outlook = Rain, Wind = Strong: Rain branch → Wind branch → Strong leaf

> Prediction = **No**

> **Mnemonic E-G-S-R**: **E**ntropy, **G**ain for each attribute, **S**plit on best, **R**epeat till pure.

> **Common mistake:** ID3 picks the HIGHEST information gain but the LOWEST Gini / entropy after split. Also use log base 2, not log base 10.

> **Quick recall** $H = -\sum p_i \log_2 p_i$; $IG = H(\text{parent}) - \text{weighted } H(\text{children})$; $Gini = 1 - \sum p_i^2$; prune to stop overfitting.

### 2.4 Naive Bayes classifier

A doctor guesses the disease by combining "how common is it" with "how typical are these symptoms for it". (pehle ka andaaza + naya saboot)

> **Definition: Naive Bayes** is a probabilistic classifier based on **Bayes' theorem** that assumes all features are **conditionally independent given the class**; it predicts the class with the highest posterior probability $P(C \mid X)$.

**Fig 2.9 · Bayes' theorem as a pipeline: prior × likelihood, normalised by evidence**

Diagram labels: Prior | P(C) | × | Likelihood | P(X | C) | ÷ P(X) | Posterior | P(C | X)

Draw it: three boxes, arrows labelled "×" and "÷ P(X)".

**Fig 2.10 · Naive Bayes classification flowchart**

Diagram labels: Start | Training table + new sample X | Prior P(C) = class count / total | Likelihood P(xi | C) for each feature | Score = P(C) × Π P(xi | C) | Pick class with the largest score | Stop

Draw it: oval, parallelogram, 3 process boxes, highlighted box, oval.

- **Bayes' theorem**: $P(C \mid X) = \frac{P(X \mid C)\,P(C)}{P(X)}$
- **Prior** $P(C)$: belief about the class before seeing features.
- **Likelihood** $P(X \mid C)$: how probable the features are if the class is C.
- **Posterior** $P(C \mid X)$: updated probability after seeing features. **Evidence** $P(X)$ is the same for every class, so it can be ignored when comparing.
- **Conditional independence** ("naive" assumption): $P(x_1, x_2, \dots, x_n \mid C) = P(x_1 \mid C) \cdot P(x_2 \mid C) \cdots P(x_n \mid C)$ Rarely true in real life, yet the classifier works well. (sab features apne-apne, bhole-bhaale)
- **Laplace smoothing**: if any count is 0, the whole product becomes 0. Use $P(x_i \mid C) = \dfrac{\text{count} + 1}{n_C + k}$, where $k$ = number of values of that feature.

> **Worked example** (computed in Python, 4 decimals) · **Table 2.4**

| # | Weather | Temp | Play |
|---|---|---|---|
| 1 | Sunny | Hot | No |
| 2 | Sunny | Mild | Yes |
| 3 | Rainy | Mild | Yes |
| 4 | Rainy | Hot | No |
| 5 | Sunny | Mild | Yes |
| 6 | Rainy | Mild | No |
| 7 | Sunny | Hot | Yes |
| 8 | Rainy | Mild | Yes |

> Classify $X = (\text{Weather} = \text{Sunny},\ \text{Temp} = \text{Mild})$.

> Priors: $P(\text{Yes}) = 5/8$, $P(\text{No}) = 3/8$

> Likelihoods: $P(\text{Sunny} \mid \text{Yes}) = 3/5$, $P(\text{Mild} \mid \text{Yes}) = 4/5$; $P(\text{Sunny} \mid \text{No}) = 1/3$, $P(\text{Mild} \mid \text{No}) = 1/3$

> $\text{Score}(\text{Yes}) = \dfrac{5}{8} \times \dfrac{3}{5} \times \dfrac{4}{5} = 0.3000$

> $\text{Score}(\text{No}) = \dfrac{3}{8} \times \dfrac{1}{3} \times \dfrac{1}{3} = 0.0417$

> Normalised: $P(\text{Yes} \mid X) = \dfrac{0.3000}{0.3000 + 0.0417} = 0.8780$

> With Laplace smoothing ($k = 2$ values each): Yes $= \dfrac{5}{8} \times \dfrac{4}{7} \times \dfrac{5}{7} = 0.2551$; No $= \dfrac{3}{8} \times \dfrac{2}{5} \times \dfrac{2}{5} = 0.0600$ → still Yes.

> Play = Yes (posterior $\approx 0.878$)

**Fig 2.11 · Types of Naive Bayes**

Diagram labels: Naive Bayes types | Gaussian | (continuous) | Multinomial | (counts) | Bernoulli | (0/1 features)

Draw it: one root, three leaf boxes with data type in brackets.

- **Gaussian NB**: continuous features, assumes each follows a normal distribution per class (e.g. height, marks).
- **Multinomial NB**: count features such as word frequencies in a document (text classification).
- **Bernoulli NB**: binary features, word present / absent.

| Advantages | Disadvantages |
|---|---|
| Very fast to train and predict | Independence assumption rarely holds |
| Works with small training data | Zero-frequency problem (needs smoothing) |
| Handles many features and classes (text) | Probability values are poorly calibrated |
| Not badly affected by irrelevant features | Cannot learn feature interactions |

- **Applications**: spam filtering, sentiment analysis of reviews, news article categorisation, simple medical diagnosis.

#### The classification rule (argmax)

Putting prior and likelihood together, Naive Bayes always picks the class with the highest score: $\hat{C} = \arg\max_C \; P(C)\prod_i P(x_i \mid C)$

#### A pure Bayes' theorem numerical (medical test)

Not every Bayes question needs the "naive" independence step — this classic one is plain Bayes' theorem.

> **Worked example** (computed in Python, 2 decimals) · $P(\text{Disease}) = 0.10$, $P(\text{Positive} \mid \text{Disease}) = 0.90$, $P(\text{Positive}) = 0.18$. Find $P(\text{Disease} \mid \text{Positive})$

> $P(\text{Disease} \mid \text{Positive}) = \frac{P(\text{Positive} \mid \text{Disease})\,P(\text{Disease})}{P(\text{Positive})} = \frac{0.90 \times 0.10}{0.18} = \frac{0.09}{0.18}$

> $P(\text{Disease} \mid \text{Positive}) = 0.50$ (50%)

> **Common mistake:** $P(\text{Positive} \mid \text{Disease})$ and $P(\text{Disease} \mid \text{Positive})$ are NOT the same number — swapping likelihood and posterior is one of the most common Bayes' theorem errors.

#### Gaussian Naive Bayes (continuous features)

Counting rows does not work for a continuous feature like age or marks, because an exact value may never repeat in the training data. Gaussian NB instead assumes the feature is normally distributed within each class: $P(x \mid C) = \frac{1}{\sqrt{2\pi\sigma_C^2}}\, e^{-\frac{(x-\mu_C)^2}{2\sigma_C^2}}$

**Fig 2.12 · Two Gaussian class densities (σ = 10 each), plotted from computed points; the query x = 55 sits mostly under Class A's curve**

Diagram labels: x | Class A, μ=50 | Class B, μ=70 | x=55

Draw it: axes, two overlapping bell curves peaking at 50 and 70, a dashed vertical line at x = 55.

> **Worked example** (computed in Python, 5 decimals) · Class A: $P(A)=0.6$, $\mu=50$, $\sigma=10$; Class B: $P(B)=0.4$, $\mu=70$, $\sigma=10$; classify $x=55$

> $P(55 \mid A) = \dfrac{1}{10\sqrt{2\pi}} e^{-\frac{(55-50)^2}{2(10)^2}} \approx 0.03520$

> $P(55 \mid B) = \dfrac{1}{10\sqrt{2\pi}} e^{-\frac{(55-70)^2}{2(10)^2}} \approx 0.01295$

> $Score(A) = 0.6 \times 0.03520 = 0.02112$; $Score(B) = 0.4 \times 0.01295 = 0.00518$

> Posterior: $P(A\mid x) = \dfrac{0.02112}{0.02112+0.00518} \approx 0.80$

> $Score(A) \gt Score(B)$ → Prediction = **A** (about 80% posterior)

#### Why implementations use log probabilities

Multiplying many probabilities (0.5 × 0.1 × 0.01 × …) quickly gives a number so small a computer rounds it to 0 (underflow). Taking logs turns the product into a sum, which never underflows: $\log Score(C) = \log P(C) + \sum_i \log P(x_i \mid C)$

> **Worked example** (computed in Python, 4 decimals) · $P(C)=0.2$, $P(X_1\mid C)=0.5$, $P(X_2\mid C)=0.1$

> Direct: $Score = 0.2 \times 0.5 \times 0.1 = 0.0100$

> Log form (natural log): $\ln 0.2 + \ln 0.5 + \ln 0.1 = -1.6094-0.6931-2.3026 = -4.6052$

> $e^{-4.6052} = 0.0100$ — the same score, computed by addition instead of multiplication

| Point | Naive Bayes | KNN |
|---|---|---|
| Type | Probabilistic | Distance-based |
| Training | Fast (just counts / means) | None — lazy learner |
| Prediction | Multiply probabilities | Compute distances, vote |
| Feature scaling | Not central to it | Essential |
| Zero/undefined case | Zero-frequency → Laplace smoothing | Not applicable |

> **Mnemonic P-L-P**: **P**rior × **L**ikelihood → **P**osterior.

> **Common mistake:** $P(\text{Sunny} \mid \text{Yes})$ is counted inside the Yes rows only (3 of 5), not over all 8 rows.

> **Quick recall** $P(C \mid X) \propto P(C)\prod P(x_i \mid C)$; naive = features independent given class; Laplace fixes zeros.

### 2.5 Linear models: Linear Regression

Fit the straightest ruler line through scattered dots so that the dots are, on average, as close to the line as possible. (beech se seedhi line)

> **Definition: Linear regression** is a supervised regression method that models a continuous output as a linear function of the input, $\hat{y} = \beta_0 + \beta_1 x$, with $\beta_0$ (intercept) and $\beta_1$ (slope) found by the **least squares** method, i.e. minimising the sum of squared errors. *(Class notes write this as $y = mx + c$, where $m = \beta_1$ is the slope and $c = \beta_0$ is the intercept.)*

**Fig 2.13 · Least-squares line through the 5 points of the worked example, with residuals**

Diagram labels: 1 | 2 | 3 | 4 | 5 | 6 | ŷ(6) = 5.8 | ŷ = 2.2 + 0.6x | dashed = residual (y − ŷ)

Draw it: axes, 5 dots, one straight line through their middle, short vertical dashes from each dot to the line.

**Fig 2.14 · Simple linear regression (least squares) flowchart**

Diagram labels: Start | Data points (x, y) | Find means x̄ and ȳ | β₁ = Σ(x−x̄)(y−ȳ) / Σ(x−x̄)² | β₀ = ȳ − β₁x̄ | Predict ŷ = β₀ + β₁x | Evaluate SSE, MSE, R² | Stop

Draw it: oval, parallelogram, 5 boxes with the formulas, oval.

- **Model**: $y = \beta_0 + \beta_1 x + \varepsilon$ $\beta_0$ = intercept (value when $x = 0$), $\beta_1$ = slope (change in $y$ per unit $x$), $\varepsilon$ = error.
- **Residual** $e_i = y_i - \hat{y}_i$. **Least squares** chooses $\beta_0, \beta_1$ to minimise $SSE = \sum e_i^2 = \sum (y_i - \hat{y}_i)^2$
- **MSE** $= SSE/n$. ** $R^2$ **: $R^2 = 1 - \frac{SS_{res}}{SS_{tot}} = 1 - \frac{SSE}{SST}$ where $SST = \sum (y_i - \bar{y})^2$; $R^2$ = fraction of variance explained (1 = perfect fit).
- **MAE** (Mean Absolute Error) $MAE = \frac{1}{n}\sum |y_i - \hat{y}_i|$ averages the absolute error — no squaring, so a few huge errors don't dominate as much as in MSE. **RMSE** $= \sqrt{MSE}$, back in the same unit as $y$ (MSE's own unit is $y$ squared).
- **Gradient descent** (iterative alternative): (1) start with $\beta_0 = \beta_1 = 0$; (2) compute gradient of MSE w.r.t. each coefficient; (3) update $\beta_j:= \beta_j - \alpha \cdot \text{gradient}$ ($\alpha$ = learning rate) and repeat until the error stops falling.
- **Multiple linear regression**: $y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \dots + \beta_n x_n$ (many inputs, e.g. price from area, rooms, floor).
- Assumptions: linear relation, independent errors, constant error variance, no strong multicollinearity.

> **Worked example** (computed in Python) · $x$ = hours studied, $y$ = test score (out of 10)

| $x$ | $y$ | $x - \bar{x}$ | $y - \bar{y}$ | $(x-\bar{x})(y-\bar{y})$ | $(x-\bar{x})^2$ | $\hat{y}$ | $e = y - \hat{y}$ | $e^2$ |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | −2 | −2 | 4 | 4 | 2.8 | −0.8 | 0.64 |
| 2 | 4 | −1 | 0 | 0 | 1 | 3.4 | 0.6 | 0.36 |
| 3 | 5 | 0 | 1 | 0 | 0 | 4.0 | 1.0 | 1.00 |
| 4 | 4 | 1 | 0 | 0 | 1 | 4.6 | −0.6 | 0.36 |
| 5 | 5 | 2 | 1 | 2 | 4 | 5.2 | −0.2 | 0.04 |
| $\sum$ |  |  |  | 6 | 10 |  |  | 2.40 |

> $\bar{x} = \dfrac{15}{5} = 3$, $\bar{y} = \dfrac{20}{5} = 4$

> $\beta_1 = \dfrac{6}{10} = 0.6$; $\beta_0 = 4 - 0.6 \times 3 = 2.2$ → $\hat{y} = 2.2 + 0.6x$

> Predict $x = 6$: $\hat{y} = 2.2 + 0.6 \times 6 = 5.8$

> $SSE = 2.40$; $MSE = \dfrac{2.40}{5} = 0.48$

> $SST = \sum (y_i - \bar{y})^2 = 4 + 0 + 1 + 0 + 1 = 6$; $R^2 = 1 - \dfrac{2.40}{6} = 0.60$

> $\hat{y} = 2.2 + 0.6x$, $\hat{y}(6) = 5.8$, $MSE = 0.48$, $R^2 = 0.60$

> **Worked example** (computed in Python) · $x$ = study hours, $y$ = marks

| $x$ | $y$ | $x-\bar{x}$ | $y-\bar{y}$ | $(x-\bar{x})(y-\bar{y})$ | $(x-\bar{x})^2$ |
|---|---|---|---|---|---|
| 1 | 35 | −2 | −14 | 28 | 4 |
| 2 | 40 | −1 | −9 | 9 | 1 |
| 3 | 50 | 0 | 1 | 0 | 0 |
| 4 | 55 | 1 | 6 | 6 | 1 |
| 5 | 65 | 2 | 16 | 32 | 4 |
| $\sum$ |  |  |  | 75 | 10 |

> $\bar{x} = \dfrac{15}{5} = 3$, $\bar{y} = \dfrac{245}{5} = 49$

> $\beta_1 = \dfrac{75}{10} = 7.5$; $\beta_0 = 49 - 7.5 \times 3 = 26.5$ → $\hat{y} = 7.5x + 26.5$

> Predict $x = 6$ study hours: $\hat{y} = 7.5 \times 6 + 26.5 = 71.5$

> $\hat{y} = 7.5x + 26.5$; predicted marks for 6 study hours $= 71.5$

> **Worked example** (error metrics; computed in Python) · actual $y$ and predicted $\hat{y}$

> $y = 10, 20, 30, 40$; $\hat{y} = 12, 18, 29, 42$; errors $e = y-\hat{y} = -2, 2, 1, -2$

> $MAE = \dfrac{|-2|+|2|+|1|+|-2|}{4} = \dfrac{7}{4} = 1.75$

> $e^2 = 4,4,1,4 \Rightarrow \sum e^2 = 13 \Rightarrow MSE = \dfrac{13}{4} = 3.25$; $RMSE = \sqrt{3.25} \approx 1.803$

> $\bar{y} = 25$; $SST=\sum(y-\bar{y})^2 = 15^2+5^2+5^2+15^2=500$; $R^2 = 1-\dfrac{13}{500} = 0.974$ (97.4% of the variance is explained)

> $MAE=1.75$, $MSE=3.25$, $RMSE\approx1.803$, $R^2=0.974$

> **Worked example** (computed in Python) · model $\hat{y}=2x+3$ checked against real data, $x=1,\dots,5$, actual $y = 6,7,10,11,14$

> $\hat{y} = 5,7,9,11,13$; $e=y-\hat{y}=1,0,1,0,1$

> $MSE=\dfrac{1+0+1+0+1}{5}=0.6$; $MAE=\dfrac{1+0+1+0+1}{5}=0.6$ (equal here only because every non-zero error happens to be exactly 1); $RMSE=\sqrt{0.6}\approx0.775$

> $MSE=0.6$, $MAE=0.6$, $RMSE\approx0.775$

| Advantages | Disadvantages |
|---|---|
| Simple, fast, closed-form solution | Only captures linear relationships |
| Coefficients are easy to interpret | Very sensitive to outliers (squared error) |
| Basis for many advanced models | Assumptions (constant variance etc.) often violated |

- **Applications**: house price estimation, sales forecasting from ad spend, predicting marks from study hours, crop yield from rainfall.

> **Mnemonic M-S-I-P**: **M**eans, **S**lope, **I**ntercept, **P**redict.

> **Common mistake:** compute $\beta_1$ BEFORE $\beta_0$ ($\beta_0$ needs $\beta_1$). And $R^2 = 1 - SSE/SST$, not $SSE/SST$.

> **Quick recall** $\beta_1 = \frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sum (x_i-\bar{x})^2}, \qquad \beta_0 = \bar{y} - \beta_1 \bar{x}$ least squares minimises $SSE$; $R^2 = 1 - SSE/SST$; $MAE$ and $RMSE$ are the other two common error metrics.

### 2.6 Multiple Linear Regression

Real prices rarely depend on just one thing — a flat's price depends on area AND rooms AND floor together; give the line one slope per input instead of one. (ek nahi, kai factors ek saath)

> **Definition: Multiple Linear Regression** is Linear Regression with **two or more** independent variables: $\hat{y} = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \dots + \beta_n x_n$ found the same way, by least squares, over ALL the inputs at once. *(Class notes write the coefficients as $b_0, b_1, \dots, b_n$ — same meaning as $\beta_0, \beta_1, \dots, \beta_n$.)*

**Fig 2.15 · Multiple linear regression: every input gets its own coefficient before summing**

Diagram labels: Inputs | x₁, x₂, …, xₙ | ŷ = β₀+β₁x₁+…+βₙxₙ | Predicted output ŷ

Draw it: two boxes left to right, arrow labelled with the ŷ formula.

**Fig 2.16 · Reading a coefficient: the effect of one input, holding the others constant**

Diagram labels: x₁ up by 1 | ŷ changes by β₁ (x₂ held fixed) | x₂ up by 1 | ŷ changes by β₂ (x₁ held fixed)

Draw it: two side-by-side boxes, one per input variable, each stating "+1 unit → ŷ changes by its own β".

- **General equation** (two or more inputs): at least TWO independent variables are needed — one input variable is **Simple** Linear Regression (§2.5), not Multiple.
- **Interpreting a coefficient**: $\beta_j$ = expected change in $\hat{y}$ for a one-unit increase in $x_j$, **holding every other input constant**. e.g. if $\hat{y}=20+5x_1+2x_2$ and $x_1$ increases by 3 (with $x_2$ fixed), $\hat{y}$ increases by $5 \times 3 = 15$.
- **Coefficient estimation** uses the same least-squares idea as simple regression, generalised to a matrix **normal equation**: $\beta = (X^TX)^{-1}X^TY$ where $X$ is the design matrix (a column of 1's for the intercept, plus one column per input) and $Y$ is the actual output column.
- **Multicollinearity**: two or more inputs that are themselves highly correlated make the coefficient estimates unstable and hard to interpret. Diagnosed with the **Variance Inflation Factor** $VIF_j = \frac{1}{1-R_j^2}$ (bigger VIF = more collinearity); e.g. $R_j^2=0.80 \Rightarrow VIF_j = 1/(1-0.80) = 5$.
- **Assumptions**: linearity, independent observations, **homoscedasticity** (residual variance roughly constant), residuals roughly normal, and low multicollinearity.
- Error metrics — MSE, MAE, RMSE, $R^2$ — are computed exactly as in §2.5, just summed over every row using this multi-input $\hat{y}$.

> **Worked example** (plugging into the equation; computed in Python)

> Marks model $\hat{y}=10+5x_1+0.2x_2$ ($x_1$ = study hours, $x_2$ = attendance%): for $x_1=5, x_2=80$: $\hat{y}=10+25+16=51$

> House-price model $\hat{y}=50+2x_1+3x_2+5x_3$ ($x_1$ = area, $x_2$ = bedrooms, $x_3$ = location score): for $x_1=100, x_2=3, x_3=8$: $\hat{y}=50+200+9+40=299$

> $\hat{y}=100+6x_1-3x_2$, for $x_1=5, x_2=4$: $\hat{y}=100+30-12=118$; the $-3$ on $x_2$ means each extra unit of $x_2$ LOWERS $\hat{y}$ by 3, with $x_1$ fixed

> $\hat{y}=20+5x_1+2x_2$: if $x_1$ rises by 3 units ($x_2$ fixed), $\Delta\hat{y}=\beta_1 \Delta x_1 = 5(3)=15$

> Predicted marks $=51$; predicted price $=299$; third model $=118$; change in $\hat{y}=+15$

> **Worked example** (complete dataset; computed in Python) · $\hat{y}=15+4x_1+2x_2$

| Obs | $x_1$ | $x_2$ | $y$ | $\hat{y}$ | $e=y-\hat{y}$ |
|---|---|---|---|---|---|
| 1 | 2 | 5 | 30 | 33 | −3 |
| 2 | 4 | 3 | 37 | 37 | 0 |
| 3 | 5 | 6 | 47 | 47 | 0 |

> $MSE = \dfrac{(-3)^2+0^2+0^2}{3} = \dfrac{9}{3} = 3$

> $MAE = \dfrac{3+0+0}{3} = 1$; $RMSE = \sqrt{3} \approx 1.732$

> $MSE=3$, $MAE=1$, $RMSE\approx1.732$

> **Worked example** (normal equation, conceptual) · $x_1=1,2,3$, $y=3,5,7$

> These points lie exactly on $y=1+2x_1$, so the coefficient vector is $\beta=(\beta_0,\beta_1)=(1,2)$ — this is exactly what $\beta=(X^TX)^{-1}X^TY$ returns for this data.

> For a real dataset with noise, the same formula gives the LEAST-SQUARES-best $\beta_0,\beta_1,\dots,\beta_n$ in one matrix computation, instead of the separate mean/slope/intercept steps used for one input variable in §2.5.

> $\beta_0=1, \beta_1=2$ (perfect fit here); in general $\beta=(X^TX)^{-1}X^TY$

> **Worked example** (exam-style; computed in Python) · $\hat{y}=5+4x_1+0.2x_2+0.5x_3$ ($x_1$ = study hours, $x_2$ = attendance%, $x_3$ = assignment score), for $x_1=6, x_2=80, x_3=70$, actual $y=75$

> $\hat{y}=5+24+16+35=80$

> $e=y-\hat{y}=75-80=-5$; $|e|=5$; $e^2=25$

> Predicted score $=80$; error $=-5$; absolute error $=5$; squared error $=25$

| Advantages | Disadvantages |
|---|---|
| Captures the combined effect of several real factors at once (price rarely depends on area alone) | Multicollinearity between inputs makes coefficients unstable and harder to interpret |
| Still a closed-form / least-squares fit — fast to train | Needs more data as the number of inputs grows |
| Coefficients say exactly how much each input matters | Assumptions (linearity, homoscedasticity, normal residuals) are harder to check with many inputs |

- **Applications**: study hours + attendance → marks, experience + education → salary, area + bedrooms + location score → house price.

> **Mnemonic** Assumptions of MLR — **L-I-H-N**: **L**inearity, **I**ndependent observations, **H**omoscedasticity, **N**ormal residuals — plus low multicollinearity.

> **Common mistake:** a model needs at least TWO independent variables to be called "Multiple" Linear Regression — one input variable is Simple Linear Regression (§2.5). Also, $\beta_j$ only means "effect of $x_j$ alone" when every OTHER input is held constant — it is not the total effect if the inputs move together.

> **Quick recall** $\hat{y}=\beta_0+\beta_1x_1+\dots+\beta_nx_n, \qquad \beta=(X^TX)^{-1}X^TY$ each $\beta_j$ = change in $\hat{y}$ per unit $x_j$ with the rest fixed; check multicollinearity via $VIF_j=1/(1-R_j^2)$.

### 2.7 Linear models: Logistic Regression

Take the linear score, squash it into a probability between 0 and 1, then say "Yes" if it is above 0.5. (score ko 0-1 mein dabao)

> **Definition: Logistic regression** is a supervised **classification** method that models the probability of the positive class as $p = \sigma(z) = \frac{1}{1 + e^{-z}}$ where $z = \beta_0 + \beta_1 x_1 + \dots + \beta_n x_n$, and assigns class 1 when $p \ge 0.5$. *(Class notes write $z = wx+b$, where $w=\beta_1$ is the weight and $b=\beta_0$ is the bias.)*

**Fig 2.17 · Sigmoid (S-curve) σ(z), plotted from computed values; threshold 0.5 at z = 0**

Diagram labels: 1.0 | 0.5 | 0 | −6 | 6 | z | z = 1, p = 0.731 | predict 1 (p ≥ 0.5) | predict 0 (p < 0.5)

Draw it: axes, dashed lines at 0.5 and 1, an S-shaped curve passing through (0, 0.5).

**Fig 2.18 · Logistic regression prediction flowchart (weights learned by minimising log-loss)**

Diagram labels: Start | Input x, weights β | z = β₀ + β₁x₁ + … + βₙxₙ | p = 1 / (1 + e^(−z)) | p ≥ 0.5? | Yes: class 1 · No: class 0 | Stop

Draw it: oval, parallelogram, 2 boxes (z, sigmoid), diamond, result box, oval.

- **Sigmoid** $\sigma(z) = \dfrac{1}{1 + e^{-z}}$: $\sigma(0) = 0.5$, $\sigma(+\infty) \to 1$, $\sigma(-\infty) \to 0$.
- **Odds** compare success to failure: $Odds = \frac{p}{1-p}$ e.g. $p=0.8 \Rightarrow Odds = 0.8/0.2 = 4$, meaning success is 4 times as likely as failure.
- **Log-odds (logit)**: $\ln \dfrac{p}{1 - p} = z = \beta_0 + \beta_1 x$. The model is linear in the log-odds, hence a "linear model".
- **Decision boundary**: $p = 0.5$ exactly where $z = 0$, i.e. $\beta_0 + \beta_1 x_1 + \dots = 0$ → a straight line / hyperplane. e.g. $p=\sigma(-6+2x)$: boundary where $-6+2x=0 \Rightarrow x=3$; so $x \gt 3 \to$ class 1, $x \lt 3 \to$ class 0.
- The threshold need not be 0.5 — e.g. disease screening may use $0.3$ so fewer true cases are missed (accepting more false alarms), trading precision for recall.
- **Log-loss** (binary cross-entropy), with $\hat{y}_i = p$ for example $i$: $L = -\frac{1}{n}\sum \left[y_i \log \hat{y}_i + (1-y_i)\log(1-\hat{y}_i)\right]$ weights are learned by minimising it with gradient descent (no closed form).
- Multi-class: one-vs-rest or softmax (multinomial) logistic regression.

> **Worked example** (computed in Python, 4 decimals) · pass / fail from hours studied, learned weights $\beta_0 = -4$, $\beta_1 = 1$

> Student with 5 hours: $z = -4 + 1 \times 5 = 1$

> $p = \dfrac{1}{1 + e^{-1}} = \dfrac{1}{1 + 0.3679} = 0.7311 \ge 0.5$ → Pass

> If actual $y = 1$: log-loss $= -\ln(0.7311) = 0.3133$ (in log loss, $\log$ means the natural log $\ln$)

> Student with 3 hours: $z = -1$, $p = 0.2689 \lt 0.5$ → Fail

> Boundary: $z = 0$ → $-4 + x = 0$ → $x = 4$ hours ($p = 0.5$)

> 5 hours → $p = 0.7311$ → Pass; boundary at 4 hours

> **More sigmoid / multi-feature examples** (computed in Python, 3 decimals)

> $\sigma(z)$ for $z=2.5$: $\sigma(2.5) = \dfrac{1}{1+e^{-2.5}} = \dfrac{1}{1+0.082} \approx 0.924$ → class 1

> $\beta_0=-4,\ \beta_1=0.8,\ x=7$: $z=-4+0.8(7)=1.6$; $p=\sigma(1.6)\approx0.832$ → class 1

> Two features, $z=-3+0.5x_1+1.2x_2$, $x_1=4,\ x_2=2$: $z=-3+2+2.4=1.4$; $p=\sigma(1.4)\approx0.802$ → class 1

> All three examples predict class 1 (each $p \gt 0.5$)

#### Maximum Likelihood Estimation (MLE)

- **Maximum Likelihood Estimation**: choose the weights ($\beta_0,\beta_1,\dots$) that make the OBSERVED training labels most probable under the model — i.e. maximise the likelihood of the data actually seen.
- For logistic regression, maximising the likelihood is the SAME optimisation problem as minimising the log-loss cost function above (log-loss is the negative log-likelihood) — this is why gradient descent on log-loss finds the MLE weights.
- Analogy: among several doctors with different diagnostic accuracy, you would trust the one whose past diagnoses were most often correct; MLE "trusts" the parameter values that best explain the data actually observed.

| Point | Linear regression | Logistic regression |
|---|---|---|
| Task | Regression | Classification |
| Output | Any real number | Probability 0 to 1, then class |
| Function | $\hat{y} = \beta_0 + \beta_1 x$ | $p = \sigma(\beta_0 + \beta_1 x)$ |
| Curve | Straight line | S-shaped sigmoid |
| Loss | Squared error (MSE) | Log-loss (cross-entropy) |
| Fitting | Closed-form least squares | Iterative (gradient descent) |

| Advantages | Disadvantages |
|---|---|
| Gives probabilities, not just labels | Linear decision boundary only |
| Fast, simple, interpretable weights | Needs feature engineering for non-linear data |
| Less prone to overfitting with regularisation | Affected by strongly correlated features |

- **Applications**: credit default risk, email spam detection, disease yes/no prediction, click-through prediction for online ads.

> **Common mistake:** despite the name, logistic regression is a CLASSIFICATION algorithm.

> **Quick recall** $p = 1/(1+e^{-z})$; log-odds linear; boundary at $p = 0.5$ ($z = 0$); loss = log-loss = negative log-likelihood (MLE).

### 2.8 Linear models: Support Vector Machines (SVM)

Separate two groups with the widest possible road, not just any line; the points touching the road's edges decide where it goes. (sabse chaudi sadak beech mein)

> **Definition:** A **Support Vector Machine** is a supervised classifier that finds the **hyperplane** $w^T x + b = 0$ separating two classes with the **maximum margin**; the training points lying on the margin boundaries are called **support vectors**.

**Fig 2.19 · SVM: hyperplane (solid), margin boundaries w·x + b = ±1 (dashed), support vectors ringed**

Diagram labels: −1 | 0 | +1 | margin = 2/‖w‖ | class −1 | class +1 | line labels = value of w·x + b

Draw it: three parallel slanted lines (middle solid), hollow dots on one side, filled dots on the other, ring the dots touching the dashed lines, double arrow for margin.

**Fig 2.20 · SVM training and prediction flowchart**

Diagram labels: Start | Labelled data, yi ∈ {−1, +1} | Choose kernel and C | Solve: maximise margin 2/‖w‖ | subject to yi(w·xi + b) ≥ 1 | Keep support vectors, get w, b | Predict sign(w·x + b) | Stop

Draw it: oval, parallelogram, 4 boxes, parallelogram, oval.

- **Hyperplane**: $w^T x + b = 0$ (a line in 2D, plane in 3D). $w$ = normal (perpendicular) vector, $b$ = bias.
- **Margin**: distance between the planes $w^T x + b = +1$ and $w^T x + b = -1$, equal to ** $\text{margin} = \frac{2}{\lVert w \rVert}$ ** Maximising margin = minimising $\frac{1}{2}\lVert w \rVert^2$.
- **Support vectors**: points with $y_i(w^T x_i + b) = 1$, lying on the margin boundary; only they decide the hyperplane. Removing other points does not change it.
- **Hard margin**: no point allowed inside the margin; works only for perfectly separable data.
- **Soft margin**: slack variables $\xi_i$ allow some violations; minimise $\frac{1}{2}\lVert w \rVert^2 + C \sum \xi_i$. **C** large = few violations, narrow margin (risk overfit); C small = wide margin, more violations. (C = galti ki saza)
- Prediction: class $= \text{sign}(w^T x + b)$. Multi-class via one-vs-one or one-vs-rest.

| Point | Hard margin | Soft margin |
|---|---|---|
| Errors allowed | None | Some (slack $\xi$) |
| Data needed | Linearly separable | Overlapping / noisy is fine |
| Control parameter | None | C (penalty) |
| Outliers | Very sensitive | More robust |

> **Worked example** (computed in Python) · $w = (3, 4)$, $b = -5$

> $\lVert w \rVert = \sqrt{3^2 + 4^2} = \sqrt{25} = 5$

> Margin width $= \dfrac{2}{\lVert w \rVert} = \dfrac{2}{5} = 0.4$; each side $1/\lVert w \rVert = 0.2$

> Point $(2, 0)$: $3(2) + 4(0) - 5 = +1$ → on $+1$ boundary → support vector, class $+1$

> Point $(0, 1)$: $3(0) + 4(1) - 5 = -1$ → on $-1$ boundary → support vector, class $-1$

> Point $(2, 1)$: $6 + 4 - 5 = +5$ → class $+1$ (outside margin)

> Point $(0, 0)$: $0 + 0 - 5 = -5$ → class $-1$

> Margin $= 0.4$; $(2,0)$ and $(0,1)$ are support vectors

| Advantages | Disadvantages |
|---|---|
| Effective in high-dimensional data (text, genes) | Slow on very large datasets |
| Maximum margin gives good generalisation | Choice of kernel, $C$, $\gamma$ needs tuning |
| Memory efficient (only support vectors) | No direct probability output |
| Kernels handle non-linear data | Needs feature scaling; hard to interpret |

- **Applications**: text and spam classification, handwritten digit recognition, face detection, protein / gene classification in bioinformatics.

> **Mnemonic H-M-S**: **H**yperplane in the middle, **M**argin $2/\lVert w \rVert$, **S**upport vectors on the edges.

> **Common mistake:** margin is $2/\lVert w \rVert$, not $2\lVert w \rVert$. Bigger $\lVert w \rVert$ means SMALLER margin.

> **Quick recall** $w^T x + b = 0$; maximise $2/\lVert w \rVert$; support vectors on $\pm 1$; soft margin with $C$.

### 2.9 Nonlinearity and Kernel Methods

Coins mixed on a table cannot be split by one straight stick, but lift the heavy ones up into the air and a flat sheet separates them. (upar utha ke alag karo)

> **Definition: Kernel methods** handle non-linearly separable data by implicitly mapping inputs to a higher-dimensional feature space $\varphi(x)$ where a linear separator exists; a **kernel function** $K(x, z) = \varphi(x) \cdot \varphi(z)$ computes the dot product in that space **without computing $\varphi$ explicitly** (the kernel trick).

**Fig 2.21 · Mapping 1D data x → (x, x²): inseparable on a line, separable by the line x² = 2.5 in 2D**

Diagram labels: 1D: no single cut works | −3 | −2 | −1 | 0 | 1 | 2 | 3 | φ(x) = (x, x²) | 2D: a line separates | x² = 2.5 | filled: |x| ≥ 2 · hollow: |x| ≤ 1

Draw it: left, a number line with filled dots at both ends and hollow dots in the middle; arrow φ; right, a U-shaped set of dots with a horizontal dashed line between the groups.

| $x$ | −3 | −2 | −1 | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|---|
| $x^2$ | 9 | 4 | 1 | 0 | 1 | 4 | 9 |
| Class | A | A | B | B | B | A | A |

**Fig 2.22 · Kernel trick: a linear method in feature space gives a curved boundary in input space**

Diagram labels: Input x | not linearly separable | K(x, z) | Implicit φ(x) | higher dimension | linear SVM | Non-linear boundary | in original space

Draw it: three boxes left to right, arrows labelled "K(x, z)" and "linear SVM".

#### Why a linear boundary fails

- **XOR problem**: points (0,0), (1,1) in class 0 and (0,1), (1,0) in class 1 cannot be split by any single straight line.
- **Circular data**: one class inside a circle, the other in a ring around it; boundary must be a circle, not a line.
- Fix: add features ($x^2$, $xy$, …) so that the data becomes **linearly separable in the new space** (Cover's theorem idea: higher dimension makes separation more likely).
- Problem: explicit mapping to very high (even infinite) dimension is costly. **Kernel trick**: algorithms like SVM only need dot products $x_i \cdot x_j$, so replace them by $K(x_i, x_j)$. (bina upar gaye, upar wala hisaab)
- A valid kernel must be symmetric and positive semi-definite (**Mercer's condition**).

| Kernel | Formula | Use |
|---|---|---|
| Linear | $K(x, z) = x \cdot z$ | Already linearly separable, text data |
| Polynomial | $K(x, z) = (x \cdot z + c)^d$ | Feature interactions, curved boundaries (degree $d$) |
| RBF / Gaussian | $K(x, z) = e^{-\gamma \lVert x-z \rVert^2}$, $\gamma = 1/(2\sigma^2)$ | Most common default; very flexible |
| Sigmoid | $K(x, z) = \tanh(\kappa\, x \cdot z + c)$ | Behaves like a neural-network neuron |

> **Worked example** (computed in Python, 3 decimals) · polynomial kernel, $d = 2$, $c = 0$, $x = (1, 2)$, $z = (3, 4)$

> Kernel way: $x \cdot z = 1 \times 3 + 2 \times 4 = 11$ → $K = 11^2 = 121$

> Explicit map for $d = 2$: $\varphi(v) = (v_1^2,\ \sqrt{2}\, v_1 v_2,\ v_2^2)$

> $\varphi(x) = (1,\ \sqrt{2} \times 2,\ 4) = (1,\ 2.828,\ 4)$

> $\varphi(z) = (9,\ \sqrt{2} \times 12,\ 16) = (9,\ 16.971,\ 16)$

> $\varphi(x) \cdot \varphi(z) = 1 \times 9 + 2.828 \times 16.971 + 4 \times 16 = 9 + 48 + 64 = 121$

> Same answer, but the kernel needed only a 2D dot product, never the 3D vectors.

> Bonus RBF ($\gamma = 0.5$): $\lVert x - z \rVert^2 = 2^2 + 2^2 = 8$ → $K = e^{-4} = 0.018$

> $K(x, z) = (x \cdot z)^2 = 121 = \varphi(x) \cdot \varphi(z)$

| Advantages | Disadvantages |
|---|---|
| Learns non-linear boundaries with linear algorithms | Choosing kernel and parameters ($d$, $\gamma$) is trial-and-error |
| Avoids explicit high-dimensional computation | Kernel matrix is $n \times n$: costly for large $n$ |
| Works with SVM, kernel PCA, kernel ridge regression | Harder to interpret; can overfit (large $\gamma$) |

- **Applications**: image classification with RBF-SVM, handwriting recognition, bioinformatics sequence classification, non-linear regression (kernel ridge / SVR).

> **Mnemonic L-P-R-S** kernels: **L**inear, **P**olynomial, **R**BF, **S**igmoid ("Linear Polynomial Rahe Sada").

> **Common mistake:** the kernel trick does NOT compute $\varphi(x)$; it computes the dot product directly. Also $\sqrt{2}$ appears in $\varphi$ so that the cross term matches $2x_1x_2z_1z_2$.

> **Quick recall** Non-linear data → map $\varphi$ to higher dimension → linear separator; $K(x,z) = \varphi(x) \cdot \varphi(z)$ without $\varphi$.

### 2.10 Hypothesis function and Cost function (with derivation)

The hypothesis is the model's guess; the cost function is one number that says how wrong all the guesses are together. Training = pushing that number down. (guess kitna galat hai, uska ek score)

> **Definition (Hypothesis function):** The **hypothesis function** $h(x)$ is the function a learning algorithm uses to map an input $x$ to a predicted output. For linear regression: $h(x) = \beta_0 + \beta_1 x$ For logistic regression: $h(x) = \sigma(\beta_0 + \beta_1 x) = \frac{1}{1 + e^{-(\beta_0 + \beta_1 x)}}$ The set of all possible $h$ is the **hypothesis space**.

> **Definition (Cost function):** A **cost function** $J(\beta_0, \beta_1)$ measures the average error of the hypothesis over all $m$ training examples. Learning means finding the parameters $\beta_0, \beta_1$ that **minimise $J(\beta_0, \beta_1)$ **.

**Fig 2.23 · How hypothesis, cost function and gradient descent fit together**

Diagram labels: Training data (x, y) | Hypothesis h(x) = β₀ + β₁x | Cost J(β₀, β₁) = (1/2m) Σ (h(x) − y)² | Gradient: ∂J/∂β₀, ∂J/∂β₁ | Update β:= β − α · gradient | J stops decreasing? | Final β₀, β₁ = trained model

Draw it: 7 boxes top to bottom; oval, 4 rectangles, a diamond "converged?", oval. Write the J formula inside the highlighted box.

#### Cost function for linear regression (Mean Squared Error form)

- **Error of one example**: $h(x_i) - y_i = \hat{y}_i - y_i$ (predicted minus actual).
- **Cost**: $J(\beta_0,\beta_1) = \frac{1}{2m}\sum_{i=1}^{m} \big(h(x_i) - y_i\big)^2$
- **Why square?** Positive and negative errors cannot cancel, big errors are punished more, and the result is a smooth bowl that is easy to differentiate. (minus-plus cancel na ho)
- **Why $1/2$?** Only for convenience: the 2 from differentiating the square cancels it. The minimum is at the same $\beta_0, \beta_1$ either way.
- $J(\beta_0, \beta_1)$ for linear regression is **convex** (one bowl, one minimum), so gradient descent cannot get stuck in a wrong valley.

**Fig 2.24 · J(β₁) is a bowl; gradient descent walks downhill to the minimum (β₀ fixed at 2.2, data of the worked example)**

Diagram labels: β₁ | J(β₁) | start: J = 3.76 | minimum β₁ = 0.6, J = 0.24 | each dashed arrow = one gradient-descent step

Draw it: axes, a U-shaped curve, 3-4 dots sliding down one side to the bottom, label the bottom "minimum".

#### Derivation: minimising J (least-squares formulas)

> **Derivation**

> Step 1. $J(\beta_0,\beta_1) = \frac{1}{2m}\sum (\beta_0 + \beta_1 x_i - y_i)^2$

> Step 2. Partial derivative w.r.t. $\beta_0$ (chain rule, the 2 cancels the $1/2$):

> $\frac{\partial J}{\partial \beta_0} = \frac{1}{m}\sum (\beta_0 + \beta_1 x_i - y_i)$

> Step 3. Partial derivative w.r.t. $\beta_1$ (inner derivative is $x_i$):

> $\frac{\partial J}{\partial \beta_1} = \frac{1}{m}\sum (\beta_0 + \beta_1 x_i - y_i) \cdot x_i$

> Step 4. At the minimum both are 0. From $\dfrac{\partial J}{\partial \beta_0} = 0$: $\sum y_i = m\beta_0 + \beta_1 \sum x_i$ ⇒ $\beta_0 = \bar{y} - \beta_1 \bar{x}$

> Step 5. From $\dfrac{\partial J}{\partial \beta_1} = 0$: $\sum x_i y_i = \beta_0 \sum x_i + \beta_1 \sum x_i^2$

> Step 6. Substitute $\beta_0 = \bar{y} - \beta_1 \bar{x}$ and simplify:

> $\beta_1 = \frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sum (x_i-\bar{x})^2}$

> $\beta_1 = \frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sum (x_i-\bar{x})^2}, \qquad \beta_0 = \bar{y} - \beta_1 \bar{x}$

These are exactly the formulas used for $\beta_1$ and $\beta_0$ in section 2.5, so the least-squares line is the line with the **lowest possible cost**.

#### Gradient descent (when there is no closed form, or too many features)

- **Update rule** (repeat until convergence, update both together): $\beta_0:= \beta_0 - \alpha \cdot \frac{1}{m}\sum (h(x_i) - y_i)$ $\beta_1:= \beta_1 - \alpha \cdot \frac{1}{m}\sum (h(x_i) - y_i) \cdot x_i$
- ** $\alpha$ (learning rate)**: too small = very slow; too large = jumps over the minimum and can diverge.
- **Convergence**: stop when the cost barely decreases any further, the gradient is close to 0, or a fixed number of iterations is reached — practically "close enough" to the minimum, not necessarily the exact minimum.

> **Worked example** (computed in Python) · data $x = [1, 2, 3, 4, 5]$, $y = [2, 4, 5, 4, 5]$, $m = 5$

> Cost at $\beta_0 = 0$, $\beta_1 = 0$: predictions all 0, squared errors $4 + 16 + 25 + 16 + 25 = 86$

> $J(0, 0) = \dfrac{86}{2 \times 5} = 8.6$

> Cost at the least-squares line $\beta_0 = 2.2$, $\beta_1 = 0.6$: $SSE = 2.40$ (from 2.5), $J = \dfrac{2.40}{10} = 0.24$

> One gradient step from $(0, 0)$ with $\alpha = 0.05$:

> errors $h - y = [-2, -4, -5, -4, -5]$; $\sum = -20 \Rightarrow \dfrac{\partial J}{\partial \beta_0} = \dfrac{-20}{5} = -4.0$

> $\sum (h - y) \cdot x = -2 - 8 - 15 - 16 - 25 = -66 \Rightarrow \dfrac{\partial J}{\partial \beta_1} = \dfrac{-66}{5} = -13.2$

> $\beta_0 = 0 - 0.05 \times (-4.0) = 0.2$; $\beta_1 = 0 - 0.05 \times (-13.2) = 0.66$

> New cost $J(0.2, 0.66) = 1.8998$ (down from 8.6)

> $J(0,0) = 8.6$ → one step → $J = 1.90$; minimum $J = 0.24$ at $\beta_0 = 2.2$, $\beta_1 = 0.6$

#### Cost function for logistic regression (log loss)

- $J(\beta_0,\beta_1) = -\frac{1}{m}\sum \left[y_i \log h(x_i) + (1-y_i)\log\big(1-h(x_i)\big)\right]$
- **Why not MSE?** Squaring the error of a sigmoid gives a **non-convex** cost with many local minima; log loss is convex.
- **Intuition**: $y = 1$ and $h$ near 1 ⇒ cost near 0; $y = 1$ and $h$ near 0 ⇒ $-\log h$ is huge. Confident wrong answers are punished hardest. (pakka galat = sabse bada penalty)
- Its gradient has the same shape as linear regression: $\dfrac{\partial J}{\partial \beta_j} = \dfrac{1}{m}\sum (h(x_i) - y_i)\, x_{ij}$; only $h$ is different.
- Minimising $J$ here is the same problem as **Maximum Likelihood Estimation**: log loss is the negative log-likelihood, so the $\beta$ that minimises $J$ is exactly the $\beta$ that makes the observed training labels most probable.
- e.g. one example, actual $y=1$, predicted $p=0.8$: $L=-\log(0.8)\approx0.223$ (natural log; small because the model was confident AND correct).

> **Worked example** (logistic regression, one gradient-descent step; computed in Python, 3 decimals) · $x=2$, actual $y=1$, current $\beta_1=0.5$, $\beta_0=-0.2$, learning rate $\alpha=0.1$

> $z = \beta_0+\beta_1 x = -0.2 + 0.5(2) = 0.8$

> $p = \sigma(0.8) = \dfrac{1}{1+e^{-0.8}} \approx 0.690$

> Error $= p - y = 0.690 - 1 = -0.310$

> $\dfrac{\partial J}{\partial \beta_1} = (p-y)x = (-0.310)(2) = -0.620$; $\dfrac{\partial J}{\partial \beta_0} = (p-y) = -0.310$

> $\beta_1:= 0.5 - 0.1(-0.620) = 0.562$; $\beta_0:= -0.2 - 0.1(-0.310) = -0.169$

> After one step: $\beta_1 = 0.562$, $\beta_0 = -0.169$ (both moved to reduce the error)

| Point | Hypothesis function | Cost function |
|---|---|---|
| What it is | The model's prediction rule | A score of how wrong the predictions are |
| Input | One example x | All $m$ examples and the parameters $\beta_0, \beta_1$ |
| Output | Predicted $y$ ($\hat{y}$) | One non-negative number $J$ |
| Linear regression | $\beta_0 + \beta_1 x$ | $\frac{1}{2m}\sum (h - y)^2$ |
| Logistic regression | $\sigma(\beta_0 + \beta_1 x)$ | Log loss (cross-entropy) |
| Goal | Fit the data | Be minimised |

> **Mnemonic H-C-G** = **H**ypothesis guesses, **C**ost grades, **G**radient corrects.

> **Common mistake:** writing the cost without squaring ($\sum (h - y)$), which can be 0 even for a bad line because errors cancel.

> **Quick recall** $h(x) = \beta_0 + \beta_1 x$; $J = \frac{1}{2m}\sum (h - y)^2$; set $\frac{\partial J}{\partial \beta_0} = \frac{\partial J}{\partial \beta_1} = 0 \Rightarrow \beta_1 = \frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sum (x_i-\bar{x})^2}$, $\beta_0 = \bar{y} - \beta_1 \bar{x}$. Logistic uses log loss (= negative log-likelihood); stop at convergence.

### 2.11 Outliers

An outlier is the one value that does not look like the rest, like a ₹5 crore salary in a list of ₹30,000 salaries. (bheed se bilkul alag value)

> **Definition:** An **outlier** is a data point that differs significantly from the other observations in a dataset. It may be caused by measurement or entry error, or it may be a genuine but rare event.

**Fig 2.25 · Box plot of the worked example: whiskers stop at 12 and 20, the point 62 lies beyond the upper fence**

Diagram labels: 10 | 20 | 30 | 40 | 50 | 60 | Q1 = 15 | Q3 = 19 | median 16.5 | upper fence = 25 | 62 = outlier

Draw it: number line, a box from Q1 to Q3 with a line at the median, whiskers to the smallest and largest normal values, a dot far away = outlier.

**Fig 2.26 · Three types of outliers**

Diagram labels: Types of outliers | Global (point) | far from all data | Contextual | odd only in context | Collective | a group is odd together

Draw it: one root box, three child boxes, a 3-word meaning under each.

- **Global / point outlier**: far from every other value, e.g. age = 250 in a student table.
- **Contextual outlier**: normal in one context, abnormal in another, e.g. 35 °C is normal in May in Delhi but abnormal in January.
- **Collective outlier**: individual points look fine but together they are unusual, e.g. many small transfers from one account in one minute (possible fraud).
- **Causes**: typing / measurement errors, sensor faults, data merged from different units (cm vs m), or genuine rare events (fraud, disease).
- **Effects**: pull the mean, inflate variance, tilt a regression line, and distort distance-based methods like KNN and K-means.

#### Detecting outliers

- **IQR method**: $IQR = Q_3 - Q_1$. Outlier if $\text{value} \lt Q_1 - 1.5 \cdot IQR \quad \text{or} \quad \text{value} \gt Q_3 + 1.5 \cdot IQR$ Robust, because quartiles are not moved by the outlier.
- **Z-score method**: $z = \dfrac{x - \mu}{\sigma}$; outlier if $|z| \gt 3$ (sometimes 2 or 2.5). Assumes roughly normal data.
- **Visual**: box plot, scatter plot, histogram.
- **Model based**: distance to nearest neighbours (KNN distance), clustering (points far from every cluster), isolation forest.

> **Worked example** (computed in Python; quartiles by the median-of-halves method taught for hand calculation) · marks: 12, 14, 15, 15, 16, 17, 18, 19, 20, 62

> Sorted, $n = 10$. Median $= \dfrac{16 + 17}{2} = 16.5$

> Lower half 12, 14, 15, 15, 16 ⇒ $Q_1 = 15$; upper half 17, 18, 19, 20, 62 ⇒ $Q_3 = 19$

> $IQR = 19 - 15 = 4$; $1.5 \times IQR = 6$

> Lower fence $= 15 - 6 = 9$; upper fence $= 19 + 6 = 25$

> $62 \gt 25$ ⇒ 62 is an outlier; every other value lies in $[9, 25]$

> Effect: mean with 62 $= \dfrac{208}{10} = 20.8$; mean without $= \dfrac{146}{9} = 16.22$; median $= 16.5$ (barely moved)

> Z-score check: $\mu = 20.8$, $\sigma = 13.92$ (population), $z(62) = \dfrac{62 - 20.8}{13.92} = 2.96$

> IQR flags 62 as an outlier; $|z| = 2.96 \lt 3$, so the z-score rule MISSES it

> **Common mistake:** trusting the z-score on small data. The outlier itself inflates $\sigma$ (13.92 here), which shrinks its own z-score. This is called **masking**. Use IQR for small or skewed data. Other textbook quartile methods (e.g. linear interpolation) give $Q_3 = 18.75$ here; 62 is an outlier under every method.

> **Effect on linear regression** (computed in Python)

> Data of section 2.5: $\hat{y} = 2.2 + 0.6x$

> Add one outlier point (6, 20): new line $\hat{y} = -2.53 + 2.63x$

> One bad point changed the slope from 0.6 to 2.63

#### Handling outliers

| Method | What it does | Use when |
|---|---|---|
| Remove (trim) | Delete the row | Clearly an error (age 250) |
| Cap / winsorize | Replace with the fence value, e.g. 62 → 25 | Keep the row, limit its pull |
| Transform | log or square root shrinks large values | Right-skewed data (income) |
| Impute | Replace with median | Few bad values in a column |
| Robust model | Use median, tree models, Huber loss | Outliers are real and must stay |
| Keep and study | Treat as the signal | Fraud or fault detection |

> **Mnemonic G-C-C** types = **G**lobal, **C**ontextual, **C**ollective. Fences: **"1.5 box-lengths out"**.

> **Quick recall** Outlier = far from the rest. IQR rule: outside $[Q_1 - 1.5 \cdot IQR,\ Q_3 + 1.5 \cdot IQR]$. Z-rule: $|z| \gt 3$. Hurts mean, variance, regression, KNN; median and trees are robust.

### 2.12 Ensemble Learning (Bagging, Boosting, Stacking)

Ask several models instead of one and combine their answers, like a panel of judges instead of one judge. (ek ki jagah kai logon ki raay)

> **Definition: Ensemble learning** combines the predictions of multiple base models (weak learners) to produce a single prediction that is more accurate and stable than any individual model.

**Fig 2.27 · Types of ensemble methods**

Diagram labels: Ensemble methods | Bagging | Random Forest | Boosting | AdaBoost | Gradient Boosting | Stacking | meta-learner | Voting | hard / soft

Draw it: root box, four children (Bagging, Boosting, Stacking, Voting), one example under each.

- **Why it works**: different models make different mistakes; when their errors are not all the same, combining them cancels many errors.
- **Weak learner**: a model only slightly better than random guessing (e.g. a depth-1 decision tree called a stump).
- Bagging mainly reduces **variance** (overfitting); boosting mainly reduces **bias** (underfitting).
- **Condition**: base models must be better than random (accuracy $\gt 50\%$ for 2 classes) and reasonably diverse.

> **Worked example: why voting helps** (computed in Python) · 3 independent classifiers, each 70% accurate, majority vote

> Vote is correct when at least 2 of 3 are correct

> $P(\text{all 3 correct}) = 0.7^3 = 0.343$

> $P(\text{exactly 2 correct}) = 3 \times 0.7^2 \times 0.3 = 0.441$

> $P(\text{ensemble correct}) = 0.343 + 0.441 = 0.784$

> With 5 such classifiers (at least 3 correct): 0.837

> 70% → 78.4% (3 models) → 83.7% (5 models), if their errors are independent

#### 1. Bagging (Bootstrap Aggregating)

**Fig 2.28 · Bagging: models trained in parallel on bootstrap samples, then combined by voting (classification) or averaging (regression)**

Diagram labels: Training data | Bootstrap sample 1 | Bootstrap sample 2 | Bootstrap sample 3 | Model 1 | Model 2 | Model 3 | Vote / average | parallel

Draw it: one box on top, three sample boxes, three model boxes under them, all arrows meeting in one "vote / average" box.

- **Bootstrap sample**: pick m rows **with replacement** from m rows; some rows repeat, some are left out.
- On average a bootstrap sample contains about **63.2%** of the distinct rows ($1 - 1/e$); the left-out rows are the **out-of-bag** data, usable for testing.
- Models are trained **independently and in parallel**, all with equal weight.
- **Random Forest** = bagging of decision trees + at each split only a random subset of features is considered, which makes the trees more different from each other.

#### 2. Boosting

**Fig 2.29 · Boosting: models trained one after another, each correcting the previous one's mistakes**

Diagram labels: Model 1 | equal weights | raise weight of errors | Model 2 | focuses on errors | Model 3 | Weighted vote

Draw it: three model boxes left to right with arrows labelled "increase weight of misclassified", ending in a "weighted vote" box.

- Models are trained **sequentially**; every new model gives more importance to the examples the previous models got wrong.
- **AdaBoost**: increases the weight of misclassified examples; each model gets a vote weight based on its accuracy.
- **Gradient Boosting** (and XGBoost): each new tree is fitted to the remaining errors (residuals) of the ensemble so far.
- Risk: can **overfit noisy data and outliers**, because it keeps chasing hard (possibly wrong) points.

#### 3. Stacking and 4. Voting

- **Stacking**: different kinds of base models (e.g. KNN, SVM, decision tree) make predictions; a second-level **meta-learner** (often logistic regression) learns how to combine them.
- **Hard voting**: majority class label wins. **Soft voting**: average the predicted probabilities, pick the highest.

| Point | Bagging | Boosting |
|---|---|---|
| Training | Parallel, independent | Sequential, dependent |
| Data for each model | Bootstrap samples | Same data, re-weighted |
| Model weights | Equal | Based on accuracy |
| Mainly reduces | Variance (overfitting) | Bias (underfitting) |
| Base learner | Strong, high-variance (deep trees) | Weak (stumps) |
| Noise / outliers | Robust | Sensitive |
| Example | Random Forest | AdaBoost, Gradient Boosting, XGBoost |

| Advantages | Disadvantages |
|---|---|
| Higher accuracy than single models | More computation and memory |
| Less overfitting (bagging), less underfitting (boosting) | Harder to interpret than one tree |
| More stable predictions | Boosting is slow to train (sequential) |

**Applications:** Random Forest for credit scoring and medical diagnosis; gradient boosting (XGBoost) is widely used on tabular data such as fraud detection and click-through prediction.

> **Mnemonic "Bagging = Parallel, Boosting = Before-me mistakes"**. B-B-S-V = **B**agging, **B**oosting, **S**tacking, **V**oting.

> **Quick recall** Ensemble = many models, one answer. Bagging: bootstrap + parallel + vote, cuts variance (Random Forest). Boosting: sequential, re-weight errors, cuts bias (AdaBoost). Stacking: meta-learner combines models.

### 2.13 Comparison of all algorithms

Same goal (predict y from x), six different ways of thinking: neighbours, questions, probabilities, lines, S-curves, widest roads. (ek manzil, chhe raaste)

> **Definition:** Supervised algorithms differ in **how they represent the model** (stored instances, rules, probabilities, weights) and in **how they learn** (lazy vs eager, closed-form vs iterative).

**Fig 2.30 · Family tree of the Unit II algorithms**

Diagram labels: Unit II algorithms | Instance-based | KNN | Rule / tree | Decision tree | Probabilistic | Naive Bayes | Linear models | Linear reg. | Logistic reg. | SVM (+ kernels)

Draw it: root, four family boxes, algorithm names under each.

| Algorithm | Task | Model / idea | Learner type | Key formula | Scaling needed | Boundary | Main weakness |
|---|---|---|---|---|---|---|---|
| KNN | Classif. + regr. | Majority of k nearest | Lazy | Euclidean distance | Yes | Non-linear | Slow prediction |
| Decision tree | Classif. + regr. | If-else splits | Eager | Entropy, gain, Gini | No | Axis-parallel | Overfitting |
| Naive Bayes | Classification | Bayes' theorem | Eager | $P(C)\prod P(x_i \mid C)$ | No | Probabilistic | Independence assumption |
| Linear regression | Regression | Straight-line fit | Eager | $\beta_1 = S_{xy}/S_{xx}$ | Helps (for GD) | Line | Only linear, outliers |
| Logistic regression | Classification | Sigmoid of linear score | Eager | $1/(1+e^{-z})$ | Helps | Linear | Linear boundary |
| SVM | Classif. (+ SVR) | Maximum margin | Eager | margin $2/\lVert w \rVert$ | Yes | Linear / kernel | Tuning, slow on big n |

> **Mnemonic K-D-N-L-L-S**: "**K**ids **D**on't **N**eed **L**ong **L**ectures, **S**ir" = KNN, Decision tree, Naive Bayes, Linear, Logistic, SVM.

> **Quick recall** Only KNN is lazy; only linear regression is pure regression; trees and NB need no scaling.

### 2.14 Short answers (1 mark)

- **Q1. Differentiate regression and classification.**: Regression predicts a continuous value (e.g. price); classification predicts a discrete class label (e.g. spam / not spam). Linear regression vs logistic regression is the standard pair.

- **Q2. Why is KNN called a lazy learner?**: It builds no model during training; it only stores the data and does all computation (distances, voting) at prediction time.

- **Q3. Write the Euclidean and Manhattan distance formulas.**: Euclidean $d = \sqrt{\sum (p_i - q_i)^2}$; Manhattan $d = \sum |p_i - q_i|$.

- **Q4. Why is an odd value of k preferred in KNN?**: For two-class problems an odd k prevents a tie in the majority vote.

- **Q5. Define entropy.**: Entropy measures impurity of a set: $H(S) = -\sum p_i \log_2 p_i$. It is 0 for a pure set and 1 for an equal two-class split.

- **Q6. What is information gain?**: Reduction in entropy after splitting on attribute $A$: $IG(S,A) = H(S) - \sum_v \frac{|S_v|}{|S|} H(S_v)$. ID3 splits on the attribute with the highest gain.

- **Q7. Define Gini index.**: $Gini = 1 - \sum p_i^2$; an impurity measure used by CART; 0 means pure, lower weighted Gini means a better split.

- **Q8. What is pruning?**: Removing branches of a decision tree that add little accuracy, to reduce overfitting. Pre-pruning stops growth early; post-pruning cuts a fully grown tree.

- **Q9. State Bayes' theorem.**: $P(C \mid X) = \dfrac{P(X \mid C)\,P(C)}{P(X)}$: posterior = likelihood × prior / evidence.

- **Q10. Why is Naive Bayes called "naive"?**: It assumes all features are conditionally independent of each other given the class, which is rarely true in practice.

- **Q11. What is Laplace smoothing?**: Adding 1 to every count, $P = \dfrac{\text{count} + 1}{n + k}$, so that an unseen feature value does not make the whole probability zero.

- **Q12. What is the least squares method?**: Choosing regression coefficients that minimise the sum of squared residuals $\sum (y_i - \hat{y}_i)^2$; gives $\beta_1 = \dfrac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sum (x_i-\bar{x})^2}$, $\beta_0 = \bar{y} - \beta_1 \bar{x}$.

- **Q13. What does $R^2$ indicate?**: $R^2 = 1 - \dfrac{SS_{res}}{SS_{tot}}$, the proportion of variance in y explained by the model; closer to 1 means better fit.

- **Q14. Write the sigmoid function and its role.**: $\sigma(z) = \dfrac{1}{1 + e^{-z}}$; it converts the linear score of logistic regression into a probability between 0 and 1.

- **Q15. What are support vectors?**: Training points lying on the margin boundaries $w^T x + b = \pm 1$; they alone determine the SVM hyperplane.

- **Q16. Define margin in SVM.**: The distance between the two margin boundaries on either side of the hyperplane, equal to $2/\lVert w \rVert$; SVM maximises it.

- **Q17. What is the kernel trick?**: Replacing dot products $x_i \cdot x_j$ with a kernel $K(x_i, x_j) = \varphi(x_i) \cdot \varphi(x_j)$, so a linear algorithm works in a higher-dimensional space without computing $\varphi$ explicitly.

- **Q18. Name any four kernel functions.**: Linear $x \cdot z$; polynomial $(x \cdot z + c)^d$; RBF/Gaussian $e^{-\gamma \lVert x-z \rVert^2}$; sigmoid $\tanh(\kappa\, x \cdot z + c)$.

- **Q19. What is a hypothesis function?**: The function $h(x)$ a model uses to map input to predicted output; for linear regression $h(x) = \beta_0 + \beta_1 x$.

- **Q20. Define cost function. Write it for linear regression.**: A function $J(\beta_0, \beta_1)$ measuring the average prediction error over all training examples; $J(\beta_0, \beta_1) = \dfrac{1}{2m}\sum (h(x_i) - y_i)^2$. Training minimises it.

- **Q21. Why is MSE not used as the cost for logistic regression?**: With a sigmoid hypothesis the squared-error cost is non-convex (many local minima); log loss is convex, so gradient descent reaches the global minimum.

- **Q22. What is an outlier? Name its types.**: A data point far from the other observations. Types: global (point), contextual, collective.

- **Q23. State the IQR rule for outliers.**: $IQR = Q_3 - Q_1$; a value below $Q_1 - 1.5 \cdot IQR$ or above $Q_3 + 1.5 \cdot IQR$ is an outlier.

- **Q24. What is ensemble learning?**: Combining predictions of several base models (by voting, averaging or a meta-learner) to get better accuracy and stability than any single model.

- **Q25. Differentiate bagging and boosting.**: Bagging trains models in parallel on bootstrap samples with equal votes and reduces variance (Random Forest). Boosting trains sequentially, re-weighting misclassified points, and reduces bias (AdaBoost).

- **Q26. What is weighted KNN?**: Each neighbour votes with weight $w_i = 1/d_i$ instead of one vote each, so a very close neighbour can outweigh several farther ones; used for classification (weighted vote) and regression (weighted average).

- **Q27. Why must KNN features usually be scaled?**: KNN is purely distance-based, so a feature on a larger numeric scale (e.g. salary) would dominate the distance over a small-scale feature (e.g. age); Min-Max normalisation $x' = \dfrac{x-x_{min}}{x_{max}-x_{min}}$ fixes this.

- **Q28. Write the Minkowski distance and its special cases.**: $d = \left(\sum |p_i-q_i|^p\right)^{1/p}$; $p=1$ gives Manhattan distance, $p=2$ gives Euclidean distance.

- **Q29. What is Gain Ratio, and why does C4.5 use it instead of plain Information Gain?**: $GainRatio(S,A) = IG(S,A)/SplitInfo(A)$. Plain IG is biased toward an attribute with many distinct values (like an ID number); dividing by SplitInfo removes that bias.

- **Q30. What is Gini reduction?**: $Gini(\text{parent}) - \text{weighted } Gini$ of the split; CART picks the split with the highest reduction, equivalent to the lowest weighted Gini.

- **Q31. How does a decision tree split a continuous attribute?**: It tests a threshold value and treats it as a two-way split (" $\le$ threshold" vs " $\gt$ threshold"); the threshold is chosen like any other split, by whichever value gives the maximum gain.

- **Q32. What is Gaussian Naive Bayes?**: The Naive Bayes variant used for continuous features: each feature is assumed normally distributed within a class, $P(x\mid C) = \dfrac{1}{\sqrt{2\pi\sigma_C^2}} e^{-(x-\mu_C)^2/2\sigma_C^2}$, used in place of a simple count ratio.

- **Q33. Why do Naive Bayes implementations use log probabilities?**: Multiplying many small probabilities can underflow to 0 on a computer; $\log P(C) + \sum \log P(x_i\mid C)$ turns the product into a sum, which is numerically stable and gives the same ranking of classes.

### 2.15 Long-answer frames (8 marks)

#### Q1. Explain the K-Nearest Neighbours algorithm with an example. How is k chosen?

1. Define supervised learning in one line; define KNN (instance-based, lazy learner).
2. Distance measures: Euclidean, Manhattan, Minkowski with formulas.
3. Algorithm steps; draw Fig 2.4 (flowchart).
4. Draw Fig 2.3: scatter with query point and circle of k nearest.
5. Worked example: 6 points, query (3,3), distance table, $k = 3$ vote → Red; note $k = 1$ gives Blue.
6. Choosing k: small vs large k, odd k, validation; feature scaling; weighted KNN.
7. Advantages / disadvantages table; applications.
8. Conclusion: simple, accurate for small scaled data, slow for big data.

#### Q2. What is a decision tree? Explain ID3 with entropy and information gain on a dataset.

1. Definition: root, internal node, branch, leaf.
2. Formulas: entropy, information gain; Gini index for CART.
3. ID3 steps; draw Fig 2.6.
4. Worked example on Table 2.3: $H(S) = 0.9710$; gains Outlook 0.6100, Wind 0.4200, Humidity 0.0464 → root Outlook; Rainy branch split on Wind.
5. Draw the final tree, Fig 2.5; classify a new sample.
6. Overfitting; pre-pruning and post-pruning.
7. ID3 vs CART table; advantages / disadvantages; applications.
8. Conclusion: interpretable if-else model, needs pruning.

#### Q3. Explain Bayes' theorem and the Naive Bayes classifier with a numerical example.

1. Bayes' theorem with prior, likelihood, evidence, posterior; draw Fig 2.7.
2. Naive (conditional independence) assumption and resulting formula.
3. Steps; draw Fig 2.8.
4. Worked example Table 2.4: (Sunny, Mild) → scores 0.3000 vs 0.0417 → Yes (0.878).
5. Zero-frequency problem and Laplace smoothing (0.2551 vs 0.0600).
6. Types: Gaussian, Multinomial, Bernoulli; draw Fig 2.9.
7. Advantages / disadvantages; applications (spam filtering).
8. Conclusion.

#### Q4. Explain simple linear regression using least squares. Fit a line to given data and find R².

1. Definition of linear models; $y = \beta_0 + \beta_1 x + \varepsilon$; meaning of slope and intercept.
2. Least squares idea: minimise SSE; formulas for $\beta_1$ and $\beta_0$.
3. Steps; draw Fig 2.11.
4. Worked example: 5 points → $\hat{y} = 2.2 + 0.6x$, $\hat{y}(6) = 5.8$, SSE 2.40, MSE 0.48, $R^2$ 0.60; draw Fig 2.10.
5. Gradient descent idea; multiple linear regression; assumptions.
6. Advantages / disadvantages; applications.
7. Conclusion.

#### Q5. Explain logistic regression. How does it differ from linear regression?

1. Definition: classification using the sigmoid.
2. Sigmoid formula and properties; draw Fig 2.17 (S-curve).
3. Log-odds, decision boundary at $p = 0.5$ ($z = 0$), log-loss, gradient descent.
4. Steps; draw Fig 2.13.
5. Worked example: $\beta_0 = -4$, $\beta_1 = 1$, 5 hours → $p = 0.7311$ → Pass; boundary 4 hours.
6. Linear vs logistic regression table.
7. Advantages / disadvantages; applications; conclusion.

#### Q6. Explain Support Vector Machines: hyperplane, margin, support vectors, hard and soft margin.

1. Definition and idea of maximum margin.
2. Hyperplane $w^T x + b = 0$; margin boundaries $\pm 1$; draw Fig 2.14.
3. Margin $= 2/\lVert w \rVert$; optimisation: minimise $\frac{1}{2}\lVert w \rVert^2$ subject to $y_i(w^T x_i + b) \ge 1$.
4. Support vectors and why only they matter.
5. Hard vs soft margin table, role of C.
6. Worked example: $w = (3,4)$, $b = -5$ → margin 0.4; identify support vectors.
7. Steps (Fig 2.20); advantages / disadvantages; applications; conclusion.

#### Q7. What is nonlinearity in data? Explain kernel methods and the kernel trick with an example.

1. Why linear boundaries fail: XOR, circular data.
2. Mapping to higher dimension $\varphi(x)$; draw Fig 2.21 ($x \to (x, x^2)$) with the value table.
3. Kernel trick: $K(x, z) = \varphi(x) \cdot \varphi(z)$; draw Fig 2.22; Mercer's condition.
4. Kernel types table: linear, polynomial, RBF, sigmoid with formulas.
5. Worked example: $x = (1,2)$, $z = (3,4)$: $(x \cdot z)^2 = 121 = \varphi(x) \cdot \varphi(z)$; RBF value 0.018.
6. Advantages / disadvantages; applications.
7. Conclusion: kernels let linear models learn non-linear boundaries cheaply.

#### Q8. Define hypothesis function and cost function. Derive the least-squares formulas for linear regression.

1. Define hypothesis $h(x) = \beta_0 + \beta_1 x$ and hypothesis space.
2. Define cost $J(\beta_0, \beta_1) = \frac{1}{2m}\sum (h - y)^2$; why square, why $1/2$, convex bowl.
3. Draw Fig 2.23 (hypothesis → cost → gradient) and Fig 2.24 (bowl with descent steps).
4. Derivation: $\frac{\partial J}{\partial \beta_0}$ and $\frac{\partial J}{\partial \beta_1}$, set to 0, get $\beta_0 = \bar{y} - \beta_1 \bar{x}$ and $\beta_1 = \frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sum (x_i-\bar{x})^2}$.
5. Gradient descent update rule and role of $\alpha$.
6. Numerical: $J(0,0) = 8.6$, one step ($\alpha = 0.05$) gives $(\beta_0, \beta_1) = (0.2, 0.66)$, $J = 1.90$; minimum $J = 0.24$.
7. Logistic regression cost (log loss) and why not MSE; conclusion.

#### Q9. What are outliers? Explain their types, detection and handling with an example.

1. Definition with a real example; causes.
2. Types: global, contextual, collective; draw Fig 2.21.
3. Effects on mean, variance, regression slope (0.6 → 2.63), KNN.
4. Detection: IQR rule, z-score rule, box plot (draw Fig 2.25).
5. Numerical: 12 … 62 ⇒ $Q_1 = 15$, $Q_3 = 19$, $IQR = 4$, fences 9 and 25 ⇒ 62 is an outlier; $z = 2.96$ misses it (masking).
6. Handling table: remove, cap, transform, impute, robust model, keep; conclusion.

#### Q10. Explain ensemble learning. Compare bagging and boosting.

1. Definition, weak learner, why combining works; draw Fig 2.22.
2. Numerical: three 70% classifiers ⇒ majority vote 78.4%.
3. Bagging: bootstrap samples, parallel models, vote/average, 63.2% unique rows, Random Forest; draw Fig 2.23.
4. Boosting: sequential, re-weight errors, AdaBoost, gradient boosting; draw Fig 2.24.
5. Stacking and hard/soft voting.
6. Bagging vs boosting table; advantages, disadvantages, applications; conclusion.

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

**Fig 3.1 · Types of clustering methods (hard vs soft, then the method families)**

Diagram labels: Clustering methods | Hard clustering | (one cluster per point) | Partitioning | K-means, PAM, CLARA | Hierarchical | Density-based | Distribution / model-based | Grid-based | Soft clustering | (probability per cluster) | Fuzzy clustering

Draw it: root box at the top, two children (Hard, Soft), five leaves under Hard and one under Soft.

#### Distance measures (used to decide "similar")

- **Euclidean** (straight line): $d = \sqrt{\sum_i (x_i - y_i)^2}$
- **Manhattan** (city block): $d = \sum_i |x_i - y_i|$
- **Minkowski**: $d = \left(\sum_i |x_i - y_i|^p\right)^{1/p}$; $p = 1$ gives Manhattan, $p = 2$ gives Euclidean.
- **Hamming** (for categorical data): count of positions where the two values differ.

> **Example** · $P = (1, 2, 3)$, $Q = (4, 2, 7)$; differences $(-3, 0, -4)$

> Euclidean: $\sqrt{9 + 0 + 16} = \sqrt{25}$

> Manhattan: $3 + 0 + 4$

> Minkowski with $p = 3$: $(27 + 0 + 64)^{1/3} = 91^{1/3}$

> Hamming: the values differ in 2 positions (1st and 3rd)

> Euclidean $= 5$, Manhattan $= 7$, Minkowski ($p=3$) $\approx 4.498$, Hamming $= 2$

#### Two approaches to a cluster

- **Compactness**: points lie close to the cluster centre. K-means uses this idea.
- **Connectivity**: points are linked through neighbours, even if the two ends of a chain are far apart.

**Fig 3.2 · What clustering does with unlabelled data**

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

**Fig 3.3 · K-means flowchart (assign, average, repeat)**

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

> **Pass 1** · distances from the initial centres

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

> **Pass 2** · centres $(2.00, 1.33)$ and $(3.67, 3.67)$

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

> **Pass 3** · centres $(2.00, 1.75)$ and $(4.50, 4.00)$

| Point | d to $v_1$ | d to $v_2$ | Assigned |
|---|---|---|---|
| x1 (1,1) | 1.250 | 4.610 | $v_1$ |
| x2 (2,1) | 0.750 | 3.905 | $v_1$ |
| x3 (2,3) | 1.250 | 2.693 | $v_1$ |
| x4 (3,2) | 1.031 | 2.500 | $v_1$ |
| x5 (4,3) | 2.358 | 1.118 | $v_2$ |
| x6 (5,5) | 4.423 | 1.118 | $v_2$ |

> No point changed cluster, so the algorithm stops. Final: C1 = {(1,1), (2,1), (2,3), (3,2)} with centre (2.00, 1.75); C2 = {(4,3), (5,5)} with centre (4.50, 4.00).

**Fig 3.4 · Final clusters of the class-notes data (k = 2), with computed centres**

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

**Fig 3.5 · Elbow plot: WCSS against k for the class-notes data**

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

> **Application** · colour quantization or compression: keep the k centres (the code-book) and store only one index per pixel or block, so the image needs much less storage. This lossy method is called vector quantization in the notes.

> **Mnemonic** AAR: **A**ssign each point to the nearest centre, **A**verage to get new centres, **R**epeat until nobody moves.

> **Quick recall** K-means minimises WCSS by alternating assign and average; choose k with the elbow; it fails on non-round clusters and depends on the starting centres.

### 3.3 Kernel K-means

Do ring ek ke andar ek, k-means ko dikhao: woh ek seedhi line se cut karega aur dono rings mix ho jaayengi. Kernel k-means data ko ek nayi jagah mein le jaata hai jahan rings alag ho jaate hain. (seedhi line se rings nahi kaat sakte)

> **Definition: Kernel K-means** is K-means carried out in a **feature space** $\phi(x)$ that is reached through a **kernel function** $K(x,z) = \phi(x) \cdot \phi(z)$. The feature map $\phi$ is never computed directly; only kernel values are used.

**Fig 3.6 · Two concentric rings: a straight-line split (plain K-means) mixes them**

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

**Fig 3.7 · Kernel K-means idea: move the points to a space where the groups separate, then cluster there**

Diagram labels: Input space | rings, not separable by a line | feature map φ (implicit) | Feature space | groups become separable | k-means in feature space | Clusters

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

> **Example** · fraction of the cube $[-1,1]^d$ that lies inside the unit ball. $V_d = \dfrac{\pi^{d/2}}{\Gamma(d/2+1)}$ and the fraction is $V_d / 2^d$.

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

**Fig 3.8 · Two ways to reduce dimensions; the notes name forward, backward, PCA and LDA**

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

**Fig 3.9 · Forward selection flowchart (notes' procedure)**

Diagram labels: Start | F = empty set, E = infinity | Add the feature with the least error to F | Does the error still fall? | Output F (yes: go back to the try box) | Stop

Draw it: oval, process box, process box, highlighted box, diamond with a loop back, parallelogram output, oval.

- The procedure may stop earlier if the drop in error is smaller than a threshold set by the application.
- **Cost** (notes): going from n features to k needs $n + (n-1) + \cdots + (n-k)$ trainings, which is $O(n^2)$. For n = 4 and k = 2 this is $4 + 3 + 2 = 9$ trainings.
- **Backward selection**: start with all n features and at each step remove the feature whose removal causes the least error, $m = \arg\min_j E(F_i - \{x_j\})$, stopping when the error stops falling.

**Fig 3.10 · Backward selection flowchart (notes' procedure)**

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

**Fig 3.11 · The four points of the numerical below, with the mean and the two PC directions through it**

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

**Fig 3.12 · PCA steps as a flowchart**

Diagram labels: Start | Data matrix X (N examples, n features) | Standardise if units differ; compute means | Covariance matrix S (divisor N minus 1) | Eigenvalues from det(S minus lambda I) = 0 | Eigenvectors, normalised; sort by eigenvalue | Enough variance kept? (no: keep one more PC) | Project: X_new = F times (X minus mean) | Stop

Draw it: oval, parallelogram, four process boxes, a diamond (no exit goes back up to the eigenvector box), highlighted projection box, oval.

#### Full numerical (class notes): four points, reduce 2-D to 1-D

| Example | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| X1 | 4 | 8 | 13 | 7 |
| X2 | 11 | 4 | 5 | 14 |

> **Example** · values rounded to 4 decimals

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

**Fig 3.13 · Scree plot of the numerical: bar height is the eigenvalue, the label gives the share of total variance**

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

> **Definition: Kernel PCA** is PCA carried out in a feature space $\phi(x)$, reached through a kernel $K(x,z) = \phi(x) \cdot \phi(z)$, so that it can extract **non-linear** principal components. It uses only the $n \times n$ kernel matrix (Schölkopf, Smola and Müller, 1998).

#### Why PCA is not enough

- PCA finds straight axes. If the data lies on a curve or ring, the variance is spread along a bent path, and no straight axis captures it well.
- Kernel PCA uses the kernel trick (topic 3.3): the feature map $\phi$ is never computed, only kernel values.

#### Kernels (from Unit II)

- Linear: $K(x,z) = x \cdot z$ (gives back ordinary PCA).
- Polynomial: $K(x,z) = (x \cdot z + c)^d$.
- Gaussian (RBF): $K(x,z) = e^{-\gamma \lVert x - z \rVert^2}$; $\gamma$ controls the width.

**Fig 3.14 · The three kernels of Unit II and what each gives Kernel PCA**

Diagram labels: Kernel choice | Linear | gives ordinary PCA | Polynomial | (x·z + c)^d | RBF / Gaussian | e^(−γ‖x−z‖²)

Draw it: one root box, three leaves; write the formula under each leaf name.

#### Steps

1. **Kernel matrix**: compute $K_{ij} = K(x_i, x_j)$ for all pairs (an $n \times n$ matrix).
2. **Centre** the kernel matrix (centres the features in feature space): $\tilde{K} = K - 1_n K - K 1_n + 1_n K 1_n$ where $1_n$ is the $n \times n$ matrix with every entry $1/n$.
3. **Eigen**: solve $\tilde{K} \alpha = \lambda \alpha$; sort the eigenvalues from largest to smallest.
4. **Normalise**: scale each eigenvector so that $\lambda_k (\alpha_k \cdot \alpha_k) = 1$, i.e. $\alpha_k \leftarrow \alpha_k / \sqrt{\lambda_k}$ (unit length of the feature-space axis).
5. **Project**: the k-th component of a point $x$ is $y_k(x) = \sum_{i=1}^{n} \alpha_{ki}\, \tilde{K}(x_i, x)$ where $\tilde{K}(x_i, x)$ is the centred kernel between a training point and the new point.

**Fig 3.15 · Kernel PCA steps as a flowchart**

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

**Fig 3.16 · Latent factors on a 3-user, 3-movie example: two hidden factors (action, comedy) give U and Vᵀ; their product R̂ holds a predicted rating for every user-movie cell**

Diagram labels: U: users x factors | action | comedy | A | 2.00 | 0.50 | B | C | 1.50 | × | Vᵀ: factors x movies | M1 | M2 | M3 | = | R̂: predicted | 4.25 | 3.75 | 4.50 | A x M1 = 2.00 x 2.00 + 0.50 x 0.50 = 4.25

Draw it: three grids in a row, U (3 rows, 2 columns), Vᵀ (2 rows, 3 columns), R̂ (3 by 3), with × and = between them; label the factor rows and the movie columns.

- **Row of U** = how strongly one user relates to each of the k hidden features; **row of V** = how strongly one item has each feature.
- **Prediction** for user u and item i is the dot product: $\hat{r}_{ui} = p_u \cdot q_i = \sum_{f=1}^{k} p_{uf}\, q_{if}$ (here $p_u$ is row u of U and $q_i$ is row i of V).
- **Why it helps**: $R$ has $m \cdot n$ cells, but the factors need only $m k + n k$ numbers. For 5 users and 10 items with $k = 2$: 50 cells against 30 numbers. For 1000 users and 1000 items with $k = 20$: 1,000,000 cells against 40,000 numbers.
- **Exact or approximate**: if $R = UV^T$ exactly, the factorization is exact; in recommenders it is only approximate, and the goal is good predictions on the unseen cells, not a perfect copy of the observed ones.
- **Uses**: dimensionality reduction, latent feature extraction, recommendations, data compression, noise reduction, filling missing values.

#### Types of matrix factorization

**Fig 3.17 · Types of matrix factorization: SVD, NMF, and gradient descent on observed ratings**

Diagram labels: Matrix factorization | SVD | (exact, U Σ Vᵀ) | needs a full matrix | NMF | (R ≈ WH) | all entries ≥ 0 | Gradient descent | (learn P, Q from observed ratings) | used for ratings

Draw it: root box, three children (SVD, NMF, Gradient descent), one short note under each.

- **SVD** (Singular Value Decomposition): $R = U \Sigma V^T$, where $\Sigma$ is diagonal and holds the **singular values**; used for compression, noise reduction and low-rank approximation. It needs a matrix with no blanks.
- **NMF** (Non-negative Matrix Factorization): $R \approx WH$ with every entry of W and H $\ge 0$; useful when negative factor values have no meaning (documents, images).
- **Truncated SVD** (keep only the k largest singular values) and **ALS** (alternate least squares) are further standard methods.

#### Learning the factors: error, MSE, gradient descent

**Fig 3.18 · Gradient-descent training loop for matrix factorization (repeat over all observed pairs until the error stops falling)**

Diagram labels: Start | Observed ratings, k, learning rate η | Start P and Q with small random values | Move p_u and q_i a small step against the error | Error small enough, or epochs done? | Output P and Q; predict any missing cell | Stop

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

> **Mnemonic "Error × doosra factor"**: p moves by error times q, q moves by error times p. Each one is pushed by the other.

> **Common mistake:** the notes' derivation line $p' = p + \alpha\,\partial e^2/\partial p$ has the wrong sign. Gradient descent subtracts the gradient, so $p' = p - \alpha\,\partial e^2/\partial p$. With $\partial e^2/\partial p = -2eq$ this gives $p + 2\alpha e q$, which is the correct final update. Numerical 7 uses $\eta e q$ (the factor 2 absorbed into the step size). Both are the same idea with a different step size: with $\eta = 0.1$ and the factor 2, the same one-step update gives 5.72 instead of 3.68. Use the form the question states.

#### Worked numericals (Numericals 1 to 7, recomputed in Python)

> **Numerical 1** · factorize $R = \begin{bmatrix} 4 & 8 \\ 6 & 12 \end{bmatrix}$

> Column 2 = 2 × column 1, so the rank is 1. Choose $U = \begin{bmatrix} 4 \\ 6 \end{bmatrix}$, $V = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$, so $V^T = [1 \;\; 2]$.

> $UV^T = \begin{bmatrix} 4 \cdot 1 & 4 \cdot 2 \\ 6 \cdot 1 & 6 \cdot 2 \end{bmatrix} = \begin{bmatrix} 4 & 8 \\ 6 & 12 \end{bmatrix}$ (checked: equal to R)

> Exact factorization with k = 1.

> **Numerical 2** · $U = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$, $V = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$; find $\hat{R} = UV^T$

> $V^T = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$ (V is symmetric here)

> $\hat{R}_{11} = 1 \cdot 2 + 2 \cdot 1 = 4$, $\hat{R}_{12} = 1 \cdot 1 + 2 \cdot 1 = 3$, $\hat{R}_{21} = 2 \cdot 2 + 1 \cdot 1 = 5$, $\hat{R}_{22} = 2 \cdot 1 + 1 \cdot 1 = 3$

> $\hat{R} = \begin{bmatrix} 4 & 3 \\ 5 & 3 \end{bmatrix}$

> **Numericals 3 and 4** · user $u_A = [2, 1]$; items $v_X = [1, 3]$ and $v_Y = [2, 1]$

> $\hat{r}_{AX} = (2 \cdot 1) + (1 \cdot 3) = 5$

> $\hat{r}_{AY} = (2 \cdot 2) + (1 \cdot 1) = 5$

> Both predicted ratings are 5.

> **Numericals 5 and 6** · actual 4, predicted 3.5; then three movies: actual 4, 5, 2; predicted 3, 4, 3

> $e = 4 - 3.5 = 0.5$, squared error $= 0.5^2 = 0.25$

> Squared errors: $(4-3)^2 = 1$, $(5-4)^2 = 1$, $(2-3)^2 = 1$; $MSE = \frac{1 + 1 + 1}{3} = 1$

> Error 0.5, squared error 0.25; MSE = 1.

> **Numerical 7** · one gradient step: $r = 5$, $p = 2$, $q = 1$, $\eta = 0.1$, no regularization

> Prediction $\hat{r} = p q = 2$; error $e = 5 - 2 = 3$

> $p' = p + \eta e q = 2 + 0.1 \cdot 3 \cdot 1 = 2.3$

> $q' = q + \eta e p = 1 + 0.1 \cdot 3 \cdot 2 = 1.6$ (uses the OLD p = 2)

> $\hat{r}' = p' q' = 2.3 \times 1.6 = 3.68$ (moved from 2 towards 5)

> New prediction 3.68.

> **Common mistake:** in $q'$ use the old $p = 2$, not the new $p' = 2.3$. Using the new value gives $q' = 1.69$ and a prediction of 3.887, which is a different (wrong for this rule) answer.

| Idea | Symbol in notes | Meaning |
|---|---|---|
| Latent factors | $k$ | Hidden features, k ≪ m, n |
| User factor | $p_u$ or row of U | How much user u likes each feature |
| Item factor | $q_i$ or row of V | How much item i has each feature |
| Error | $e_{ui} = r_{ui} - \hat{r}_{ui}$ | Actual minus predicted |
| Step size | $\eta$ | Notes quote a small value, 0.0002 |

**Applications:** recommenders (movies, products), compression of large tables, noise reduction, filling missing values, latent-feature discovery. Matrix completion (next topic) uses the same factors to fill blanks.

> **Quick recall** R ≈ UVᵀ with k latent factors. Predict r̂ = p · q. Error e = r − r̂. Train on observed cells only: p += η e q, q += η e p. MSE = (1/n) Σ e².

### 3.8 Matrix completion

A rating table where most cells are blank. Matrix completion uses the cells that are filled, plus one assumption about the table's shape, to guess the blanks. (khaali jagah ko samajh kar bharna)

> **Definition: Matrix completion** estimates the missing entries of a partially observed matrix using the observed entries and an assumption about its structure, most often that the full matrix has **low rank**.

**Fig 3.19 · Matrix completion pipeline: observed cells and a low-rank assumption give the factors, and the factors fill the blanks**

Diagram labels: Partial matrix | blanks =? | assume low rank | Fit factors | on observed cells | dot product | Completed matrix

Draw it: five boxes left to right, arrows labelled "assume low rank" and "dot product".

- **The problem**: $R = \begin{bmatrix} 5 & 3 &? \\ 4 &? & 2 \\? & 4 & 5 \end{bmatrix}$. Without any restriction the blanks could take any values, so the problem is **underdetermined**.
- **Why it matters**: real datasets have gaps; users rate only a few items; sensors fail; images have missing pixels; gaps reduce model accuracy.
- **Low-rank assumption**: the full matrix can be written with few latent factors, $R \approx UV^T$. Rank 1 means every row is a multiple of one row. Example from the notes: $R = \begin{bmatrix} 2 & 4 \\ 3 & 6 \end{bmatrix}$ has rank 1 because column 2 is twice column 1.
- **Netflix problem**: the rating matrix is expected to be low-rank, because user preferences can often be described by a few factors, such as genre and time of release.
- **Hard in general**: the general completion problem is NP-hard, but tractable algorithms recover the exact matrix with high probability under suitable conditions.

**Fig 3.20 · Methods of matrix completion: algebraic and baseline methods, factorization, and nuclear-norm minimisation**

Diagram labels: Matrix completion methods | Algebraic (rank 1) | determinant = 0 | proportional rows | Baseline averages | user, item, overall | Factorization | learn P, Q; predict p · q | Nuclear norm | convex, λ‖X‖*

Draw it: root box, four children, two leaves under the first child, one leaf under each of the others.

#### Method 1: rank-1 completion (algebra)

- **2 × 2 test**: for $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, rank 1 needs $\det(A) = ad - bc = 0$. If one entry is missing, solve this equation for it.
- **Proportional rows**: if one row is a multiple of another, copy the multiple to the blank.
- **Limit**: the rule works only when the other entries fix the missing value uniquely.

#### Method 2: baseline estimates (averages)

- **Simple average**: predicted = sum of observed values ÷ number of observed values (Numerical 12).
- **User-item baseline**: $\hat{r}_{ui} = \bar{r}_u + \bar{r}_i - \bar{r}$, using the user's average, the item's average and the overall average. It is a baseline, not a factorization.

#### Method 3 and 4 (one point each)

- **Factorization**: learn P and Q from observed ratings (topic 3.7), then fill each blank with $p_u \cdot q_i$.
- **Nuclear-norm minimisation**: the penalty $R(X) = \lambda \lVert X \rVert_*$, where the nuclear norm is the sum of singular values, is a convex stand-in for rank.

#### Worked numericals (Numericals 8 to 13, recomputed in Python)

> **Numerical 8** · $R = \begin{bmatrix} 2 & 4 \\ 3 & x \end{bmatrix}$ has rank 1; find $x$

> Rank 1 means $\det(R) = 0$: $(2 \cdot x) - (4 \cdot 3) = 0$

> $2x - 12 = 0$, so $x = 6$

> $x = 6$; completed matrix $\begin{bmatrix} 2 & 4 \\ 3 & 6 \end{bmatrix}$ (rank checked = 1)

> **Numerical 9** · $R = \begin{bmatrix} 2 & 4 & 6 \\ 4 & x & 12 \\ 6 & 12 & 18 \end{bmatrix}$, rank 1

> Row 2 = 2 × row 1, so $[4, x, 12] = 2 \times [2, 4, 6] = [4, 8, 12]$

> $x = 8$ (rank checked = 1)

> **Numerical 10** · $R = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & x \\ 3 & 6 & 9 \end{bmatrix}$, rank 1

> Use the 2 × 2 minor from rows 1, 2 and columns 1, 3: $\begin{vmatrix} 1 & 3 \\ 2 & x \end{vmatrix} = 1 \cdot x - 3 \cdot 2 = 0$

> $x - 6 = 0$, so $x = 6$

> $x = 6$ (completed matrix has rows 2, 4, 6 and 3, 6, 9)

> **Numerical 11** · $R = \begin{bmatrix} 2 & 4 & 6 \\ 4 & 8 &? \\ 6 & 12 & 18 \end{bmatrix}$, rank 1

> Row 2 = 2 × row 1, so the blank is $2 \times 6 = 12$

> Missing value 12 (rank checked = 1)

> **Numerical 12** · a user rated 4, 5, 3, 4; estimate the fifth rating from the average

> $(4 + 5 + 3 + 4) \div 4 = 16 \div 4 = 4$

> Predicted rating 4 (baseline only; ignores other users and items)

> **Numerical 13** · user A average 4, movie X average 3, overall average 3.5

> $\hat{r}_{AX} = \bar{r}_A + \bar{r}_X - \bar{r} = 4 + 3 - 3.5 = 3.5$

> Predicted rating 3.5

#### Practice-question answers: recomputed

| Question | Notes' key | Recomputed | Check |
|---|---|---|---|
| Q1 factorize $\begin{bmatrix} 3 & 6 \\ 5 & 10 \end{bmatrix}$ | $U = [3, 5]^T$, $V = [1, 2]^T$ | same | $UV^T$ equals R |
| Q2 $u = [3, 2]$, $v = [2, 1]$ | 8 | 8 | $6 + 2$ |
| Q3 actual 4, predicted 3, squared error | 1 | 1 | $(4-3)^2$ |
| Q4 $\begin{bmatrix} 3 & 6 \\ 4 & x \end{bmatrix}$ rank 1 | **8/3** | **8** | $3x - 24 = 0$ gives $x = 8$; with 8/3 the determinant is $-16$ |
| Q5 rows proportional, $x$ in row 2 | 10 | 10 | row 2 = 2 × row 1 |
| Q6 actual 3, 4, 5; predicted 4, 4, 3 | 5/3 ≈ 1.667 | 5/3 ≈ 1.667 | $(1 + 0 + 4)/3$ |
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

> **Mnemonic "Rank 1 = ek row, baaki uske gunaa"**: if rank is 1, every row is a multiple of one row, so every 2 × 2 minor has determinant 0.

> **Quick recall** Completion = fill blanks using observed cells and a low-rank assumption. Rank 1 test: det = ad − bc = 0 or proportional rows. Baseline: $r_u + r_i - r$. Factorization: predict $p \cdot q$.

### 3.9 Ensemble methods and model combination

No single learner is always the most accurate. Take several imperfect learners, combine what they say, and the group is usually more accurate than any one member. (panch imperfect logon ki samajhdaari ek se behtar)

> **Definition:** An **ensemble** combines several **base learners** (weak learners) so that the combined model is more accurate and stable than any single member. A weak learner has high bias or high variance.

**Fig 3.21 · Model-combination schemes: parallel multi-expert methods (global fusion or local selection) and serial multistage methods**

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

**Fig 3.22 · Soft voting with equal weights (1/3 each), using the three probability outputs of the example; the highest average gives class 1**

Diagram labels: Test record x | clf1 | clf2 | clf3 | [0.2, 0.8] | [0.1, 0.9] | [0.8, 0.2] | Average: [0.367, 0.633] | Argmax: class 1

Draw it: input box on top, three classifier boxes with arrows, a probability box under each, arrows meeting in an "average" box, then an "argmax" box.

> **Example: equal-weight soft vote** (three classifiers, recomputed in Python)

> clf1 = [0.2, 0.8], clf2 = [0.1, 0.9], clf3 = [0.8, 0.2]

> Class 0: $\frac{0.2 + 0.1 + 0.8}{3} = \frac{1.1}{3} = 0.367$; Class 1: $\frac{0.8 + 0.9 + 0.2}{3} = \frac{1.9}{3} = 0.633$ (sum = 1)

> Ensemble probabilities $[0.367, 0.633]$ → class 1 (above the 0.5 threshold)

> **Common mistake:** the notes use weight 0.33 and get 0.363 and 0.627, whose sum is 0.99, not 1. The exact weight is 1/3, which gives 0.367 and 0.633. The notes' figure rounds the class-0 average to 36.6%; the exact value is 36.7%.

> **Example: weighted soft vote, notes' [0.6, 0.4]** (checked in Python)

> Notes' working: class 0 = $0.6 \cdot 0.2 + 0.4 \cdot 0.6 = 0.36$; class 1 = $0.6 \cdot 0.8 + 0.4 \cdot 0.4 = 0.64$

> The second term uses $[0.6, 0.4]$, which is not any of the three stated classifiers. Weighting the stated pairs by 0.6 and 0.4 gives $[0.16, 0.84]$ (clf1, clf2), $[0.44, 0.56]$ (clf1, clf3), $[0.38, 0.62]$ (clf2, clf3), and the reversed orders; none gives $[0.36, 0.64]$.

> Method is right: weights multiply probabilities, then sum. The notes' numbers need a second classifier that the text never states.

> **Common mistake:** the notes say "two binary classifiers clf1, clf2 and clf3", then use only two. Write the example with the classifier list stated, or say which one holds [0.6, 0.4].

> **Example: five classifiers** (rows sum to 100%, recomputed)

> Class 1: $(90 + 10 + 1 + 25 + 5)/5 = 26.2\%$; class 2: $(8 + 80 + 85 + 65 + 90)/5 = 65.6\%$; class 3: $(2 + 10 + 14 + 10 + 5)/5 = 8.2\%$

> Average $[26.2\%, 65.6\%, 8.2\%]$ → final prediction class 2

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

> **Quick recall** Ensemble = many weak learners combined. Voting: hard = majority label, soft = average of probabilities, weighted by w. Bagging cuts variance, boosting cuts bias, stacking uses a meta-learner. Unit II §2.12 gives the first look.

### 3.10 Bagging (bootstrap aggregating)

One training set gives one tree, and that tree changes a lot if the data changes a little. Bagging trains many trees on resampled copies of the data and averages them, so the wild swings cancel out. (bahut saare pedon ki ausat raay)

> **Definition: Bagging** (bootstrap aggregating) trains the same base learner on several **bootstrap samples**, each drawn from the training data **with replacement**, then combines the models by **majority vote** (classification) or **averaging** (regression).

**Fig 3.23 · Bagging: B bootstrap samples (drawn with replacement) each train one tree, in parallel; the trees' outputs are aggregated**

Diagram labels: Training data (n rows) | Sample 1 | Sample 2 | Sample B | each sample: n rows drawn WITH replacement | Tree 1 | Tree 2 | Tree B | Vote (classification) or average (regression)

Draw it: one training box on top, three sample boxes (the last one labelled B), a tree box under each, all arrows meeting in a wide "vote or average" box at the bottom.

**Fig 3.24 · Bagging algorithm flowchart: draw, grow, store, repeat B times, then aggregate**

Diagram labels: Start | Training data (n rows), number of trees B | Draw n rows with replacement (one bootstrap sample) | Grow one tree on that sample | Store the tree; keep the rows left out (out-of-bag) | All B trees built? (if no, repeat the draw) | Aggregate: majority vote or average | Output combined prediction | Stop

Draw it: oval, parallelogram, three process boxes, diamond "all B built?" with a loop arrow back to the draw box, a highlighted process box, parallelogram, oval.

#### Bootstrap sampling

- **Bootstrap**: randomly create samples out of the data **with replacement**; each sample has n rows, but some rows repeat and some are missing.
- **Distinct rows**: the chance a given row is never drawn in n draws is $(1 - \frac{1}{n})^n$. As $n$ grows this goes to $e^{-1} \approx 0.368$, so on average about 63.2% of the $n$ original rows appear in a bootstrap sample, for large $n$ (Unit II §2.12).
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

**Fig 3.25 · Boosting: weak learners in sequence, each one re-weighting the examples the previous ones misclassified**

Diagram labels: Model 1 | equal weights | raise weight of errors | Model 2 | focuses on errors | Model 3 | weighted vote | Strong learner

Draw it: four boxes left to right with arrows labelled "raise weight of errors" and "weighted vote".

- **Weak learner**: usually a decision stump (a tree with one split).
- **Bias, not variance**: boosting mainly reduces bias (underfitting) by adding learners that fix what the earlier ones missed.
- **Sequence matters**: unlike bagging, each model depends on the previous ones, so boosting cannot run all models in parallel.
- **AdaBoost**: the first really successful boosting algorithm, built for binary classification; labels are $\pm 1$.

**Fig 3.26 · AdaBoost flowchart: weighted stump, error, vote weight, weight update, repeat T rounds, then the signed weighted vote**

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

> **Example** · $x = 1, \dots, 8$; $y = +1, +1, -1, -1, -1, +1, +1, -1$; stump $h_1$: predict $+1$ if $x \lt 2.5$, else $-1$ (computed in Python; this stump is the unique best)

> Start: $w_i = 1/8 = 0.125$ for all 8 points, so $\sum w = 1$.

> Wrong points: $x = 6$ and $x = 7$ (labelled +1, predicted −1). $\epsilon_1 = 0.125 + 0.125 = 0.25$.

> $\alpha_1 = \tfrac{1}{2}\ln\frac{0.75}{0.25} = \tfrac{1}{2}\ln 3 = 0.5493$; $e^{-\alpha_1} = 0.5774$; $e^{\alpha_1} = 1.7321$.

> Unnormalised: correct $0.125 \times 0.5774 = 0.0722$; wrong $0.125 \times 1.7321 = 0.2165$. Sum $Z = 6(0.0722) + 2(0.2165) = 0.866 = 2\sqrt{0.25 \times 0.75}$.

> Normalised weights: correct points $0.0722 / 0.866 = 1/12 = 0.0833$; wrong points $0.2165 / 0.866 = 1/4 = 0.25$. Check: $6 \times \tfrac{1}{12} + 2 \times \tfrac{1}{4} = 1$.

| $x$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $y$ | +1 | +1 | −1 | −1 | −1 | +1 | +1 | −1 |
| $h_1$ | +1 | +1 | −1 | −1 | −1 | −1 | −1 | −1 |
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
| Model weights | Equal | Based on accuracy (α) |
| Mainly reduces | Variance (overfitting) | Bias (underfitting) |
| Base learner | Deep trees | Stumps (weak) |
| Noise and outliers | Robust | Sensitive |
| Example | Random forest | AdaBoost, gradient boosting |

#### Advantages and disadvantages

- **Advantages**: resilient, versatile across problems, and "provably effective".
- **Disadvantages**: sensitive to outliers, because each model is forced to fix the errors of the one before, including errors on bad points.

> **Common mistake:** the notes say boosting "curbs over-fitting easily". Boosting can overfit noisy data, as the notes themselves say in the risk point of Unit II §2.12. Write both.

> **Common mistake:** the notes say boosting is "almost impossible to scale up". This is overstated: boosting is sequential, so it is harder to parallelise across models, but libraries such as XGBoost and LightGBM are built for large data (check their documentation for current limits).

> **Common mistake:** the notes call weak learners "prone to overfitting" (page 9) but also say they have high bias (page 1). A stump is too simple, so it underfits (high bias). Write "high bias" for weak learners.

> **Mnemonic "E-A-U-N"**: **E**rror of the weak learner (ε), **A**lpha (the vote weight), **U**pdate the weights, **N**ormalise them. Repeat T rounds.

> **Quick recall** Boosting = sequential weak learners that re-weight mistakes; cuts bias. AdaBoost: ε = sum of wrong weights; α = ½ ln((1−ε)/ε); wrong weights ×e^{α}, right ×e^{−α}; normalise; vote sign(Σ α h). Gradient boosting fits residuals.

### 3.12 Random forests

Bagging with one extra rule: at every split, a tree may look at only a few random features. No single strong feature can dominate every tree, so the trees disagree more and their vote is more reliable. (har split par sirf kuch features dekho)

> **Definition:** A **random forest** is bagging of decision trees with one extra rule: each tree is grown on a bootstrap sample, and at each split only a **random subset of m features** out of the p available is considered for the best split.

**Fig 3.27 · Random forest feature sampling: each split gets a fresh random subset of m = 2 features out of p = 4**

Diagram labels: split 1 | x1 | x2 | x3 | x4 | split 2

Draw it: two rows of four small boxes (x1 to x4); in row 1 shade x1 and x3, in row 2 shade x2 and x4; write "split 1" and "split 2" on the left.

**Fig 3.28 · Random forest algorithm: bootstrap rows, random features at every split, B trees, then vote or average**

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

> **Example** · how many features each split may try (computed in Python)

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

- Bagging: 100 trees, max_features = 3, random_state = 0. The notes report a test score of 0.9555555555555556. The test set has 0.3 × 150 = 45 flowers, and $43/45 = 0.9556$, so the bagged model got 2 of 45 wrong.
- Random forest: 100 trees, max_depth = 2. The notes show **no** output for this cell, and its train-test split has no fixed random_state, so its score changes from run to run.
- The notes conclude the two results are "the same". That is not shown: the trees differ in depth (2 versus unlimited) and in features per split (2 versus 3), and the notes report only the bagging score.

> **Common mistake:** the notes say "the final accuracy values of the model are given by the means of accuracies of each individual decision tree". Wrong: a forest does not average the trees' accuracies. It takes a majority vote (classification) or averages the trees' predicted numbers (regression).

> **Common mistake:** the notes say random forests are "generally not applied for regression problems". Wrong as a general claim: regression forests are common (the notes' own code imports RandomForestRegressor). Random forests can be less good than boosting in some cases, but that is not a reason to avoid them for regression.

> **Mnemonic "B-F-V"**: **B**ootstrap rows, **F**eature subset at every split, **V**ote (or average) the trees.

> **Quick recall** Random forest = bagging + m random features per split (√p for classification, p/3 for regression, check your library). Prediction: vote or average, never the mean of tree accuracies. m = p gives bagging. OOB rows give a free error estimate.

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
2. Define kernel PCA: PCA in feature space through a kernel; Schölkopf, Smola and Müller (1998).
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
2. Draw Fig 3.16 (R is m x n, approximated by U (m x k) times Vᵀ (k x n)).
3. Meaning of the factors: a row of U is a user's strength on each hidden feature; a row of V is an item's.
4. Prediction: $\hat{r}_{ui} = p_u \cdot q_i = \sum_f p_{uf} q_{if}$; example $[2, 1] \cdot [1, 3] = 5$.
5. Why it saves space: $m \cdot n$ cells against $(m + n)k$ numbers; 5 x 10 with k = 2 gives 50 against 30.
6. Training on observed cells only: error $e = r - \hat{r}$, squared error, and the regularised loss with $\lambda$.
7. Draw Fig 3.18 (gradient-descent training loop over the observed pairs).
8. Update rules: $p \leftarrow p + \eta e q$ and $q \leftarrow q + \eta e p$, both with old values; one-step example $r = 5$, $p = 2$, $q = 1$, $\eta = 0.1$ gives 2 → 3.68.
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
9. Baselines: average of observed values (4); user + item − overall gives 4 + 3 − 3.5 = 3.5.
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

**Fig 4.1 · The challenges listed on the class slides, grouped by size and by number of labels**

Diagram labels: Scalability challenges | Big data | (size) | Many samples | Many features | Does not fit in memory | Many labels | (categories) | Images: over 10,000 labels | Article tags: millions

Draw it: root box, two children (Big data, Many labels), three leaves under Big data and two under Many labels.

#### Challenges from the slides

- **Large number of samples**: a single pass over the data may already take too long.
- **Large number of features**: the slides' splice-site example has 10 million samples and 11 million features, and needs more than 1 TB of memory (the slide writes "> 1T memory").
- **Data does not fit in memory**: the full matrix cannot be loaded at once.
- **Large number of labels**: image classification with more than 10,000 labels; recommending tags for articles with millions of labels.
- **Graph methods**: some semi-supervised methods build an n × n graph, which is huge when n is in millions.

#### Current ways out (from the slides)

**Fig 4.2 · The three remedies the class slides list for data that does not fit in memory**

Diagram labels: Swap between memory and disk | out-of-core: read the data in pieces | Online algorithms | learn from one sample (or a few) at a time | Parallel algorithms on distributed systems | many machines share the work

Draw it: three stacked rows, top to bottom in the order above; shade the bottom one.

#### Problem families the slides use

- **Regression**: line fitting, polynomial curve fitting, and stock price prediction. For stocks, the slides have more than 20,000 stocks and want a function $f$ with $x_{t+1} \approx f(x_t, x_{t-1}, \dots, x_{t-L})$, where $x_t$ holds the prices of all stocks on day $t$.
- **Recommender systems**: the **Netflix problem** is a users × movies rating matrix in which most cells are empty; the task is to fill the empty cells. (khaali khaane bharne hain)
- **Collaborative filtering**: predict what you like from what similar users liked ("customers who bought this item also bought...").
- **Latent factor model**: each user and each movie gets a few hidden numbers (factors such as romance vs action, comedy vs horror). A predicted rating is the dot product $\hat{r}_{ui} = p_u \cdot q_i$.
- **Ranking**: order players from a subset of comparisons. By pair comparison (chess: A beats B, B beats C) or by group comparison (team games such as Halo or LoL, where the team is the item).
- **Semi-supervised learning**: use labelled and unlabelled data together. Label propagation spreads labels over a graph of all samples, which needs an $n \times n$ graph.

#### Stock prediction input (from the slides)

**Fig 4.3 · Stock prediction as a learning problem: past prices in, next-day prices out**

Diagram labels: Days | t-L | to | t | observed prices | input | Function | f | learned | output | Day | t+1 | predicted prices

Draw it: three boxes left to right, arrows labelled "input" and "output"; label the first box with the day range.

#### Challenge table

| Challenge | What it means | Slide example | Usual remedy |
|---|---|---|---|
| Many samples | Too many rows for one pass or one machine | 10 million samples | Online learning, SGD (4.2) |
| Many features | Very wide data matrix | 11 million features | Feature selection, dimensionality reduction (Unit III §3.4) |
| Data > memory | Whole data cannot be loaded | > 1 TB | Out-of-core, distributed storage |
| Many labels | One binary model per label | 1 million labels | Label-tree or ranking methods (4.4) |
| Huge rating matrix | Scoring every user is slow | Billions of users and items | Factor models, parallel scoring |
| n × n graph | Memory grows with n² | n above 1 million | Sampling, approximation |

#### Worked numericals (the slide arithmetic, recomputed)

> **Example A** · 1 million labels, traditional one-vs-rest (Python, rounded to 1 decimal)

> Training: $10^6$ binary problems × 1 minute = $10^6$ minutes. $\dfrac{10^6}{60 \times 24} = 694.4$ days.

> Model size: $10^6$ models × 1 MB = $10^6$ MB = 1 TB (decimal units, 1 TB = $10^6$ MB).

> Prediction for one test point: $10^6$ binary predictions × $10^{-3}$ s = $1000$ s = 16.7 minutes.

> 694 days to train (694.4 rounded; the slide says 694), 1 TB of models, 1000 s per test point

> **Example B** · recommender: $m = 10^9$ items and $k = 500$ factors (the slide says $k > 500$), $10^9$ users (the slide says billions), 100 s per user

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

**Fig 4.4 · The three approaches listed on the class slides**

Diagram labels: Level 1: faster optimisation algorithms | Level 2: approximation algorithms | Level 3: parallel and distributed computing

Draw it: three stacked rows, top to bottom in the order above; shade the bottom one.

#### Gradient-descent variants

For a line $\hat{y} = \beta_0 + \beta_1 x$, take the per-sample cost $J_i = \frac{1}{2}(\hat{y}_i - y_i)^2$. Its gradient is $\nabla J_i = (\hat{y}_i - y_i)\,(1,\ x_i)$, so $\frac{\partial J_i}{\partial \beta_0} = \hat{y}_i - y_i$ and $\frac{\partial J_i}{\partial \beta_1} = (\hat{y}_i - y_i)\,x_i$.

- **Batch gradient descent** uses all $m$ samples for each update: $\beta:= \beta - \alpha \frac{1}{m}\sum_{i=1}^{m} \nabla J_i$ Exact gradient, but one update needs a full pass over the data.
- **Stochastic gradient descent (SGD)** uses one sample per update: $\beta:= \beta - \alpha \nabla J_i$ Each update is cheap, so it suits data that arrives one row at a time. (ek row, ek update)
- **Mini-batch** uses $b$ samples per update (a set $B$): $\beta:= \beta - \alpha \frac{1}{b}\sum_{i \in B} \nabla J_i$ A middle path, and the usual choice on GPUs.

**Fig 4.5 · Three gradient-descent variants: how many samples one update uses**

Diagram labels: Batch | All | m | samples per update. Exact but slow per update. | Mini-batch | b | samples per update. Balanced. | SGD | One sample per update. Fast, noisy.

Draw it: three cards left to right, the middle one shaded.

**Fig 4.6 · SGD loop, one sample per update**

Diagram labels: Start | Initial | \beta_0 |, | \beta_1 |, learning rate | \alpha | Pick one sample | (x_i, y_i) | Compute | \hat{y}_i |, error and | \nabla J_i | Update | \beta:= \beta - \alpha \nabla J_i | Repeat for the next sample until converged | Stop

Draw it: oval, parallelogram, four process boxes top to bottom with the update box shaded, oval.

#### Worked example: 2 SGD steps, then one batch step, on the same 3 points

Data: $(x, y) = (1, 2), (2, 3), (3, 5)$. Learning rate $\alpha = 0.1$. Start at $\beta_0 = 0$, $\beta_1 = 0$. Values computed in Python, rounded to 3 decimals.

> **Example A** · two SGD steps (one sample each)

> Step 1, sample $(1, 2)$: $\hat{y} = 0 + 0 \times 1 = 0$; error $\hat{y} - y = -2$; $\nabla J = (-2)(1, 1) = (-2, -2)$. Update: $\beta_0 = 0 - 0.1(-2) = 0.2$, $\beta_1 = 0 - 0.1(-2) = 0.2$.

> Step 2, sample $(2, 3)$: $\hat{y} = 0.2 + 0.2 \times 2 = 0.6$; error $= 0.6 - 3 = -2.4$; $\nabla J = (-2.4)(1, 2) = (-2.4, -4.8)$. Update: $\beta_0 = 0.2 - 0.1(-2.4) = 0.44$, $\beta_1 = 0.2 - 0.1(-4.8) = 0.68$.

> After 2 SGD steps: $\beta_0 = 0.44$, $\beta_1 = 0.68$

> **Example B** · one batch update from $(0, 0)$ using all 3 samples

> Errors at $(0,0)$: $-2, -3, -5$. Sum of errors $= -10$. Sum of error × $x$ $= (-2)(1) + (-3)(2) + (-5)(3) = -23$.

> Mean gradient $= \frac{1}{3}(-10, -23) = (-3.333, -7.667)$. Update: $\beta_0 = 0 - 0.1(-3.333) = 0.333$, $\beta_1 = 0 - 0.1(-7.667) = 0.767$.

> One batch update: $(\beta_0, \beta_1) = (0.333, 0.767)$

> **Example C** · the same batch gradient split over 2 mappers (MapReduce, see below)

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

**Fig 4.7 · Data parallelism (top) and model parallelism (bottom); A and B are two machines**

Diagram labels: Data parallelism: split the rows | Shard 1 | Shard 2 | Shard 3 | Worker 1 | Worker 2 | Worker 3 | Sum gradients, update | each worker holds a full copy of the model | Model parallelism: split the model | Data batch | Layers 1-2 (A) | Layers 3-4 (B)

Draw it: top block: three shards, three workers, one sum box; bottom block: data box, then two model parts side by side.

#### MapReduce, Spark and hardware

- **MapReduce for ML**: a batch gradient is a sum over samples, so it splits naturally. **Map** computes partial gradient sums on each shard; **reduce** adds them up; divide by $m$ to get the mean. Worked in Example C above. The MapReduce model comes from the Dean and Ghemawat paper (2004).
- **Hadoop** (named on the slides) is an open-source implementation of the MapReduce idea. **Apache Spark** (UC Berkeley AMPLab, open-sourced 2010) keeps data in memory between steps, which suits iterative training. **Spark MLlib** is its library of distributed ML algorithms.
- **GPUs and TPUs**: chips with thousands of simple cores that do the same operation on many numbers at once, which fits matrix products in gradient computation.

**Fig 4.8 · MapReduce gradient step on the 3-point example (numbers from Example C)**

Diagram labels: Shards of data (samples 1-2 and sample 3) | Map: each shard gives partial sums, | (-5, -8) | and | (-5, -15) | Reduce: add partial sums, | (-10, -23) | Divide by | m = 3 |: mean gradient | (-3.333, -7.667) | Update | \beta | (same as batch GD)

Draw it: a vertical flow of five boxes, the first one a parallelogram; split the Map box into two small boxes side by side if you have room.

#### Approximation algorithms

- **Sampling**: train on a random subset of rows when the full data is too costly. Accept a small loss in accuracy for a big saving in time.
- **Hashing** (the hashing trick): map very many features into a fixed number of buckets, so the model size stays fixed.
- **Dimensionality reduction**: fewer features before learning (PCA, Unit III §3.5).

> **Mnemonic F-A-P**: **F**aster optimisation, **A**pproximation, **P**arallel or distributed.

> **Common mistake:** SGD is not a worse method on purpose. Each step uses one sample's estimate of the full gradient, so a single step is noisy, but the estimate is right on average. The mistake is to judge SGD by one step; judge it over many passes.

> **Common mistake:** parallel does not always mean faster. Machines must exchange gradients or parameters, and that communication costs time. For data that fits in one machine, a multi-core single machine can be the faster choice.

> **Quick recall** Batch = all samples per update; SGD = one; mini-batch = $b$. Data parallel splits rows, model parallel splits the model. MapReduce = partial sums (map) + add (reduce).

### 4.3 Recent trends in learning techniques

One large model can be trained once and then reused for many tasks, and some models can even create new data. (pehle se seekha hua model, phir naya kaam)

> **Definition: Recent trends in learning** are techniques that are central to ML: deep networks, reuse of pre-trained models, learning from unlabelled data, generative models, explaining predictions, learning on devices and learning from streams.

The landmarks here run to 2020; newer models keep building on the same ideas.

**Fig 4.9 · Timeline of landmark models and methods (2012-2020)**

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

**Fig 4.10 · Transfer learning and fine-tuning as a pipeline**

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

**Fig 4.11 · Rough guide: the type of data points to the family of classifier**

Diagram labels: Choose a classifier | Tabular data | (rows and columns) | Gradient-boosted trees | XGBoost, LightGBM, CatBoost | Images | CNN | Text | Transformer | e.g. BERT, fine-tuned | Very few labels | Few-shot, semi-supervised, active learning

Draw it: root box, four children, one leaf under each child.

- **Gradient-boosted trees**: many small decision trees added one after another, each fixing the errors of the last (boosting, Unit III §3.11). **XGBoost** (2016) adds regularisation; **LightGBM** (Microsoft, 2017) grows trees leaf-wise for speed; **CatBoost** (Yandex, 2017) handles categorical columns directly. Strong on tabular data.
- **Deep neural classifiers**: a **CNN** for images (the slides mention image classification with more than 10,000 labels); a **transformer** such as **BERT** (2018) for text, fine-tuned on a labelled set.
- **Ensembles and stacking**: stacking trains a meta-model that learns how to combine the predictions of several base classifiers (Unit III §3.9 covers voting; bagging is §3.10).
- **Semi-supervised learning**: uses a few labels plus many unlabelled points. Label propagation spreads labels over a similarity graph (its cost is the n × n graph of 4.1); self-training adds the model's confident predictions as new labels.
- **Active learning**: the model asks a human to label the points it is least sure about, so a small labelling budget goes further.
- **Extreme multi-label classification**: one item can have many labels out of millions (article tags, from 4.1). Training one binary model per label is too slow, so methods share parameters across labels or search a label tree, and rank the top-k labels.
- **Few-shot classification**: learn a class from only a handful of labelled examples. **Zero-shot classification**: classify a class that was never in the training set, using a text description or a shared embedding space.
- **Explainability**: LIME and SHAP (from 4.3) explain why a classifier chose a label; this matters in credit and medical decisions.

#### Imbalanced data

When one class is rare (fraud, disease), accuracy hides the failure. Three remedies:

- **SMOTE** (Chawla et al., 2002): create synthetic minority samples by interpolating between a minority point $a$ and one of its minority neighbours $b$: $x_{new} = a + t\,(b - a), \qquad 0 \le t \le 1$
- **Class weights**: make a mistake on a rare class cost more in the loss. A common "balanced" weight is $w_c = \dfrac{N}{K\,n_c}$ ($N$ samples, $K$ classes, $n_c$ samples in class $c$).
- **Better metrics**: use precision, recall and F1 for the rare class instead of accuracy.

**Fig 4.12 · SMOTE: the synthetic point lies on the line between two minority points**

Diagram labels: feature 1 | feature 2 | A (2, 2) | B (6, 4) | synthetic (4, 3), t = 0.5 | filled = minority, hollow = majority, square = synthetic

Draw it: two axes, two filled dots (A and B), a dashed line between them, a square at the midpoint, four hollow dots around them.

> **Example** · 1000 transactions, 1 fraud (Python, exact values)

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

**Fig 4.13 · Bayesian learning as a belief-update loop: prior + data gives posterior**

Diagram labels: Start | Prior belief P(h) and training data D | Likelihood P(D | h) for each hypothesis h | Multiply: P(D | h) × P(h) | Divide by evidence P(D) | Posterior P(h | D) | Stop (posterior is the new belief)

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

**Fig 4.14 · Probability tree: multiply along a branch (product rule), add the branches that give "Test +" (sum rule)**

Diagram labels: All patients | Cancer | P = 0.008 | Test + | 0.98 → 0.00784 | Test − | 0.02 → 0.00016 | No cancer | P = 0.992 | 0.03 → 0.02976 | 0.97 → 0.96224

Draw it: root, two branches, two sub-branches each; write the product at each leaf.

> **Example** (computed in Python, 4 decimals) · A test for a disease. $P(\text{cancer}) = 0.008$, $P(+ \mid \text{cancer}) = 0.98$, $P(+ \mid \lnot\text{cancer}) = 0.03$. A patient tests positive. Find $P(\text{cancer} \mid +)$.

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

> **Quick recall** Posterior = likelihood × prior ÷ evidence; evidence = sum over all cases (total probability); a positive test on a rare disease still leaves the posterior low.

### 4.6 MAP and ML hypotheses, Bayes optimal classifier

Two ways to pick "the best hypothesis": pick the most probable one (MAP), or pick the one that makes the data most likely (ML). (sabse zyada sambhavit kaun, ya data ko sabse zyada kaun samjha sakta hai)

> **Definition:** The **MAP hypothesis** is the hypothesis with the highest posterior: $h_{MAP} = \arg\max_{h \in H} P(h \mid D) = \arg\max_{h \in H} P(D \mid h)\,P(h)$ The **ML hypothesis** ignores the prior: $h_{ML} = \arg\max_{h \in H} P(D \mid h)$

**Fig 4.15 · Brute-force MAP learning: score every hypothesis, output the best**

Diagram labels: Start | Hypothesis space H and training data D | For each h in H: compute P(D | h) × P(h) | Divide every score by P(D) (or simply compare them) | Output the h with the largest value: h_MAP | Stop

Draw it: oval, parallelogram, three process boxes, highlighted output box, oval.

#### Brute-force MAP learning (steps)

1. For each hypothesis $h$ in $H$, calculate the posterior $P(h \mid D) = \dfrac{P(D \mid h)\,P(h)}{P(D)}$.
2. Output the $h_{MAP}$ with the largest posterior.

It is called "brute force" because every hypothesis in $H$ is scored. It is correct but slow when $H$ is large.

> **Example** (computed in Python, 4 decimals) · Hypotheses $h_1$ = cancer, $h_2$ = no cancer; the test result $D$ = positive. From the previous topic: $P(+ \mid \text{cancer}) = 0.98$, $P(\text{cancer}) = 0.008$, $P(+ \mid \lnot\text{cancer}) = 0.03$.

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

**Fig 4.16 · Bayes optimal vote: the single best hypothesis (h1) says +, but the weighted majority says −**

Diagram labels: h1 | posterior 0.4 | says | + | adds 0.4 to + | h2 | posterior 0.3 | − | adds 0.3 to − | h3 | Sum for +: 0.4 | vs | Sum for −: 0.6 → answer −

Draw it: three cards with posteriors and votes, then one chain comparing the two sums.

> **Example** (Mitchell's textbook example) · Three hypotheses with posteriors $P(h_1 \mid D) = 0.4$, $P(h_2 \mid D) = 0.3$, $P(h_3 \mid D) = 0.3$. $h_1$ predicts $+$; $h_2$ and $h_3$ predict $-$. Classify the new instance.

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

> **Quick recall** $h_{MAP}$ = likelihood × prior, max; $h_{ML}$ = likelihood only; equal priors make them equal; Bayes optimal = posterior-weighted vote, which can differ from $h_{MAP}$.

### 4.7 Naive Bayes classifier (Bayesian view)

Naive Bayes asks, for each class, "how common is this class, and how typical is each feature of the new item for it?", then multiplies. (class kitni common hai + har feature kitna milta hai = multiply karo)

> **Definition:** The **Naive Bayes classifier** assigns the most probable class $v_{NB}$ for attribute values $a_1, \dots, a_n$, assuming the attributes are **conditionally independent given the class**: $v_{NB} = \arg\max_{v_j \in V} P(v_j) \prod_i P(a_i \mid v_j)$

#### Where the formula comes from (three lines)

1. Bayes: $v_{MAP} = \arg\max_{v_j} P(v_j \mid a_1, \dots, a_n) = \arg\max_{v_j} P(a_1, \dots, a_n \mid v_j)\,P(v_j)$ (the evidence is the same for every class, so it is dropped).
2. Naive assumption: $P(a_1, \dots, a_n \mid v_j) = \prod_i P(a_i \mid v_j)$.
3. Substitute: $v_{NB} = \arg\max_{v_j} P(v_j)\prod_i P(a_i \mid v_j)$.

**Fig 4.17 · Naive Bayes procedure for the PlayTennis table: count, multiply, decide**

Diagram labels: Start | Training table (14 days) and new day x | Count rows: P(v_j) = class count / 14 | Multiply prior × all conditional probabilities, per class | Stop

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

> **Worked example** (computed in Python; the class notes give the same products, 4 decimals) · PlayTennis for Sunny, Cool, High, Strong

> Yes: $P(\text{Yes}) \prod_i P(a_i \mid \text{Yes}) = \dfrac{9}{14} \times \dfrac{2}{9} \times \dfrac{3}{9} \times \dfrac{3}{9} \times \dfrac{3}{9} = 0.0053$

> No: $P(\text{No}) \prod_i P(a_i \mid \text{No}) = \dfrac{5}{14} \times \dfrac{3}{5} \times \dfrac{1}{5} \times \dfrac{4}{5} \times \dfrac{3}{5} = 0.0206$

> Decision: $0.0206 \gt 0.0053$, so $v_{NB} = \text{No}$

> Normalised (divide by the sum $0.0206 + 0.0053 = 0.0259$): $P(\text{No} \mid x) = 0.0206 / 0.0259 = 0.795$; $P(\text{Yes} \mid x) = 0.205$

> PlayTennis = **No**, with probability about 0.795

**Fig 4.18 · The two unnormalised scores as bars: No wins by about four to one**

Diagram labels: Yes | 0.0053 → 0.205 | No | 0.0206 → 0.795 | bar = unnormalised product (No bar = 300 px)

Draw it: two horizontal bars, the No bar about four times longer; label each with its score.

> **Common mistake:** counting $P(\text{Sunny} \mid \text{Yes})$ over all 14 rows. It is counted inside the Yes rows only: 2 of 9, not 2 of 14. Divide by the count of that class.

#### Zero counts and the m-estimate

If a value never occurs in a class, its count is 0. One zero makes the whole product 0, so that class can never win. The **m-estimate** fixes this: $P(a_i \mid v_j) = \frac{n_c + m\,p}{n + m}$ where $n$ = rows in the class, $n_c$ = rows with that value, $p$ = prior estimate $1/k$ ($k$ = number of values of that attribute), and $m$ = equivalent sample size (here $m = 2$).

> **Worked example** (computed in Python, 4 decimals) · New day: Outlook = Overcast, Temperature = Cool, Humidity = High, Wind = Strong. $k$ = 3 for Outlook and Temperature, 2 for Humidity and Wind; $m = 2$.

> Plain counts, class No: $P(\text{Overcast} \mid \text{No}) = 0/5 = 0$, so the whole No product is $0$.

> m-estimate, No: $P(\text{Overcast} \mid \text{No}) = \dfrac{0 + 2 \times (1/3)}{5 + 2} = 0.0952$; Cool $= (1 + 2/3)/7 = 0.2381$; High $= (4 + 1)/7 = 0.7143$; Strong $= (3 + 1)/7 = 0.5714$

> Product No $= \dfrac{5}{14} \times 0.0952 \times 0.2381 \times 0.7143 \times 0.5714 = 0.0033$

> Product Yes (same smoothing): $\dfrac{9}{14} \times 0.4242 \times 0.3333 \times 0.3636 \times 0.3636 = 0.0120$

> Normalised: Yes $= 0.7843$, No $= 0.2157$ → PlayTennis = **Yes**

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

**Fig 4.19 · Bayesian network (Mitchell's storm example): Campfire's parents are Storm and BusTourGroup**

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

> **Worked example** (computed in Python, 4 decimals) · Priors are **not** given in the class notes, so assume $P(S = T) = 0.2$ and $P(B = T) = 0.5$ for this example only. Find $P(S, B, C)$ and $P(C = T)$.

> $P(S = T, B = T, C = T) = P(S = T)\,P(B = T)\,P(C = T \mid S = T, B = T) = 0.2 \times 0.5 \times 0.4 = 0.0400$

> Sum over the four $(S, B)$ cases with $C = T$: $0.04 + 0.01 + 0.32 + 0.08$, where the terms are $(T,T)$: $0.2 \times 0.5 \times 0.4$; $(T,F)$: $0.2 \times 0.5 \times 0.1$; $(F,T)$: $0.8 \times 0.5 \times 0.8$; $(F,F)$: $0.8 \times 0.5 \times 0.2$

> $P(C = T) = 0.4500$ (given the assumed priors)

> **Common mistake:** treating the 0.2 and 0.5 as facts from the notes. They are assumed for this one example only; the notes give only the CPT of Campfire.

#### Inference: asking the network a question

**Fig 4.20 · Exact inference by summing out hidden variables**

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

> **Mnemonic C-G-I**: structure given and all **C**ounted (observed) → count; some hidden → **G**radient ascent; structure unknown → **I**nfer it first.

> **Gradient ascent step** (class notes, form only) · $w_{ijk} \leftarrow w_{ijk} + \eta \sum_{d \in D} \dfrac{P_h(y_{ij}, u_{ik} \mid d)}{w_{ijk}}$, then renormalise so each CPT still sums to 1. $\eta$ is a small learning rate. The process converges to a **locally** maximum-likelihood hypothesis.

| Point | Naive Bayes | Bayesian belief network |
|---|---|---|
| Independence assumed | All attributes independent given the class | Only the stated arcs; partial independence |
| Structure | Fixed: class → every attribute | Any DAG |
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

> **Setup** (class-note special case) · $k$ Normal distributions with the same known variance $\sigma^2$, chosen with equal probability; hypothesis $h = (\mu_1, \dots, \mu_k)$ holds the means. Without hidden variables, the ML mean is simply the sample mean; with hidden variables, use EM.

**Fig 4.21 · EM loop: E-step, M-step, repeat until the means stop changing**

Diagram labels: Start | Initial means h = (μ1, μ2) and known σ | E-step: compute E[z_ij] for every point and every Normal | M-step: μ_j = Σ E[z_ij] x_i / Σ E[z_ij] | Converged? (means stop changing) | Stop: output h = (μ1, μ2)

Draw it: oval, parallelogram, two process boxes, decision box, oval; draw an arrow from "No" back up to the E-step.

#### The two formulas

1. **E-step**: $E[z_{ij}] = \frac{e^{-\frac{(x_i - \mu_j)^2}{2\sigma^2}}}{\sum_{n=1}^{k} e^{-\frac{(x_i - \mu_n)^2}{2\sigma^2}}}$ This is the probability that $x_i$ came from the $j$ -th Normal under the current means.
2. **M-step**: $\mu_j = \frac{\sum_{i=1}^{m} E[z_{ij}]\,x_i}{\sum_{i=1}^{m} E[z_{ij}]}$ A weighted mean: each point pulls the mean in proportion to its membership probability.

> **Common mistake:** in the exponent use $2\sigma^2$, not $2\sigma$. With σ = 2, the exponent denominator is $2 \times 2^2 = 8$, not $2 \times 2 = 4$.

#### Computed example: two Normals, σ = 2

Data $x$ = 1, 2, 3, 8, 9, 10; known $\sigma = 2$; start $\mu_1 = 4$, $\mu_2 = 6$ (values chosen by us, not from the notes). Computed in Python, 4 decimals.

> **Iteration 1, E-step** (worked for $x = 1$) · $(1-4)^2 = 9$, $e^{-9/8} = 0.3247$; $(1-6)^2 = 25$, $e^{-25/8} = 0.0439$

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

> **Iteration 2** (brief) · With $\mu = (2.8501, 7.8294)$ the E-step gives $E[z_{i1}]$ = 0.9955, 0.9846, 0.9485 for x = 1, 2, 3 and 0.0352, 0.0104, 0.0030 for x = 8, 9, 10. The M-step gives $\mu_1 \approx 2.0876$, $\mu_2 \approx 8.8608$

> **Iterations 3 to 5** (computed in Python, 4 decimals) · iteration 3: $\mu_1 = 2.0298$, $\mu_2 = 8.9667$; iteration 4: $\mu_1 = 2.0280$, $\mu_2 = 8.9717$; iteration 5: $\mu_1 = 2.0280$, $\mu_2 = 8.9720$. The means settle at about 2.03 and 8.97 (close to, but not exactly, the group centres 2 and 9, because every point keeps a small share in the other cluster).

**Fig 4.22 · Data on a line with the means after iteration 2: each mean sits in the middle of its group**

Diagram labels: 0 | 12 | Iteration 2: μ1 = 2.0876, μ2 = 8.8608 | dots = data; dashed = iteration-2 means (x = 0 at 40 px)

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

> **Definition: Bayesian inference** updates a probability distribution over an unknown parameter $\theta$ using data $D$: $P(\theta \mid D) \propto P(D \mid \theta)\,P(\theta)$ The posterior is proportional to likelihood × prior; the constant of proportionality is the evidence $P(D)$, which makes the posterior sum to 1.

**Fig 4.23 · Sequential updating: each posterior becomes the prior for the next batch of data**

Diagram labels: Prior | Beta(2, 2) | data 1 | (7 H, 3 T) | Posterior | Beta(9, 5) | more data | New posterior | becomes the next prior

Draw it: three boxes in a row with labelled arrows; write the Beta parameters inside the boxes.

#### Coin example (Beta prior, computed)

The coin's probability of heads is $\theta$. Prior belief: $\theta \sim \text{Beta}(2, 2)$ (symmetric, centred at 0.5). Data: 7 heads and 3 tails in 10 tosses.

> **Rule** (state it, do not derive it) · Beta prior $\text{Beta}(\alpha, \beta)$ with $h$ heads and $t$ tails gives the posterior $\text{Beta}(\alpha + h,\ \beta + t)$.

> Prior: $\text{Beta}(2, 2)$; prior mean $= 2/(2+2) = 0.5$

> Posterior: $\text{Beta}(2 + 7,\ 2 + 3) = \text{Beta}(9, 5)$

> Posterior mean (full Bayesian estimate): $\dfrac{9}{9 + 5} = \dfrac{9}{14} = 0.6429$

> MAP (mode of the posterior): $\dfrac{\alpha - 1}{\alpha + \beta - 2} = \dfrac{8}{12} = 0.6667$

> MLE (likelihood only, no prior): $\dfrac{7}{10} = 0.7000$

> Bayesian posterior mean $\approx 0.643$; MAP $\approx 0.667$; MLE $= 0.700$. The prior pulls the estimates towards 0.5.

**Fig 4.24 · Prior Beta(2, 2) and posterior Beta(9, 5) densities, plotted from computed points (peak of the posterior near θ = 0.67)**

Diagram labels: θ = 0.5 (prior mean) | 0 | 1 | dashed = prior Beta(2, 2) | solid = posterior Beta(9, 5)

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

> **Quick recall** Posterior ∝ likelihood × prior; Beta(α, β) + h heads, t tails → Beta(α + h, β + t); MLE 0.70, MAP 0.667, posterior mean 0.643 in the coin example.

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

- **16. Write Bayes' theorem for a hypothesis h and data D, and name the four parts.**: $P(h \mid D) = \dfrac{P(D \mid h)\,P(h)}{P(D)}$. Posterior $P(h \mid D)$ = likelihood $P(D \mid h)$ × prior $P(h)$ ÷ evidence $P(D)$.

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
3. Challenges: many samples; many features (splice-site: 10 million samples, 11 million features, more than 1 TB of memory); data does not fit in memory; many labels; n × n graphs.
4. Draw Fig 4.1 (challenge tree: big data and many labels).
5. One-vs-rest on 1 million labels: $10^6$ minutes of training = 694.4 days; $10^6$ models × 1 MB = 1 TB; $10^6 \times 10^{-3}$ s = 1000 s per test point.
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
7. Example: $h_1$ (0.4) predicts +; $h_2$ (0.3) and $h_3$ (0.3) predict −.
8. Vote for +: $0.4$; vote for −: $0.3 + 0.3 = 0.6$, so the answer is −.
9. Draw Fig 4.16 (three cards with posteriors and votes, then the two sums).
10. Conclusion: the single best hypothesis says +, but the Bayes optimal answer is −; the weighted vote is what minimises expected error.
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

#### Q10. Explain the EM algorithm with a two-Normal example (σ = 2, start means 4 and 6, data 1, 2, 3, 8, 9, 10).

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

↑ top
