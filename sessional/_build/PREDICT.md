# End-sem PREDICTED questions — writer contract (read fully)

BUILD = `C:\Users\ankit\OneDrive\Desktop\SEM5\sessional\_build`. PY = `C:\Users\ankit\OneDrive\Desktop\Coding\DSA-Tracker\venv\Scripts\python.exe`.
You write ONE file: `BUILD\parts-pred\<key>\<G>.html` (G = A or B). Nothing else outside `BUILD\parts-pred\<key>\<G>-calc\`.

## The exam
End-semester theory paper, 3 h, 75 marks: Q1 = 10 short parts × 1.5 marks over the whole syllabus (answer in 3-5
lines); then attempt 4 of 6 questions × 15 marks (a 15 often comes as 8 + 7, 10 + 5 or 7.5 + 7.5). So each answer
below is written to the 15-mark length (about 600-900 words + 1-2 diagrams + table/program/numerical where it fits)
and ends with a split note saying what to write if only an 8/7/5-mark part is asked.

## Source of content (accuracy, non-negotiable)
Build every answer FROM the subject's verified full-syllabus fragments (facts, numbers, programs already checked):
- ml: `BUILD\frag\ml-u1.html ml-u2.html ml-u3.html ml-u4.html`
- speech: `speech-u1 .. speech-u4`
- java: `java-u1.html java-u2-full.html java-u3.html java-u4.html`
- daav: `daav-u1 .. daav-u4`
Add NO new facts, statistics, dates or company claims. Re-compose; do not research.
- Figures: COPY the whole `<figure class="fig">…</figure>` block verbatim with its original `Fig N.M` number (the
  student finds it in the full notes by that number). The same figure may appear in two answers.
- Numericals: copy the worked example verbatim, or recompute in PY before writing any new number. Past-paper
  numericals listed in your scope MUST be solved fully (recompute in PY; scripts in `<G>-calc\`).
- Java programs: copy verbatim WITH `data-file` and the pasted `<pre class="out">`. Inside the whole subject file
  every `data-file` name must be unique (each group renames every program it copies: group A adds the suffix A, group B the suffix B to the class
  name AND data-file, then recompiles + reruns with the JDK
  `C:\Users\ankit\AppData\Local\Temp\claude\e42864bb4af34f1d\bc58aadb-6b23-47d4-a9f3-65e2388c01fb\scratchpad\jdk\jdk-21.0.13+9\bin`).
- Maths (ml, speech, daav): LaTeX `$...$` / `$$...$$` as in the fragments, `\lt` `\gt` inside maths; never `$...$`
  inside `.n` / `.tree` / `.chain` boxes or SVG text. Java: no `$` outside code.
- No `href="#..."` except `#top`. No `style=`, no emoji except ✍ ↑. No process words ("fact sheet", "fragment",
  "coordinator", "group A", first person, "(textbook)"). Points, never paragraphs; nested lists for 3+ sub-items.
- Unslop: plain specific words, no hype, no exclamation marks, no filler intro/outro lines.

## Markup (copy exactly)
Each important question:
```html
<section class="topic" id="iq<n>"><h3>Q<n>. <question in examiner wording></h3>
<p class="hook">Unit <N> · 15 marks · <tier> · <one line: why it is likely (which past paper / syllabus line)></p>
<div class="def"><b>Definition:</b> ...</div>
<figure class="fig">…copied…</figure>
<ul> 8-14 points, <mark> on each keyword </ul>
<div class="tw"><table>…</table></div>   (differentiate / compare / types)
<div class="ex">…</div> or program        (numerical / example / code)
<div class="mn"><b>Mnemonic</b> …</div>   (only for a list)
<div class="note"><b>If asked for fewer marks:</b> 8/7 marks = …; 5 marks = … (name the points and figure).</div>
<div class="recall"><b>Quick recall</b> 1-2 lines.</div>
<a class="top" href="#top">↑ top</a></section>
```
`<tier>` is exactly one of: `Very likely`, `Likely`, `Syllabus gap` (as given in your scope).

Group A ALSO writes, BEFORE its first iq section, two sections from the data in this file (no new claims):
```html
<section class="topic" id="pred-evidence"><h3>Why these questions</h3> … the evidence ledger as a table (paper, code,
tier) + a frequency table (topic → appearances) + one honest line on how strong the evidence is …
<a class="top" href="#top">↑ top</a></section>
<section class="topic" id="pred-paper"><h3>Predicted paper</h3> … Part A list (10 × 1.5) and Part B Q2-Q7 with
marks, each Part-B line ending "→ Q<n>" (the important question below that answers it) …
<a class="top" href="#top">↑ top</a></section>
```
Group B ALSO writes, AFTER its last iq section:
```html
<section class="topic" id="iq-1m"><h3>1.5-mark questions</h3><dl class="sa"><dt>…</dt><dd>3-5 lines</dd> … 25-30
pairs over all 4 units, past-paper Part-A questions first (examiner wording) … </dl><a class="top" href="#top">↑ top</a></section>
```

## Self-check
`"PY" "BUILD\check_pred.py" <key> <G>` → no HARD lines (tags, ids, maths, Java programs, process words).
Reply: questions written, figures reused, numericals solved with answers, anything you could not answer from the
fragments, last check line.

---------------------------------------------------------------------------------------------------------------

# Evidence and scopes (v2, 2026-11-17: real JC Bose papers from the university DSpace added)

Evidence rule: same code as this year = GOLD; same subject, same paper slot or old scheme of the same subject = STRONG;
B.Tech paper with the same topics = MEDIUM (only in-syllabus questions are used). Out-of-syllabus questions are named
in the ledger as "asked, but not in your syllabus" and are not predicted. Tiers: `Very likely` = asked in the gold
paper(s) or in most papers; `Likely` = asked at least once; `Syllabus gap` = syllabus line never asked yet.
Exam: Dec 2026, every paper 9:30-12:30 (Java 8 Dec, DAAV 12 Dec, Speech 15 Dec, ML 17 Dec).

## JAVA (BCG-301-V, paper 311501, Tue 8 Dec 2026)
Papers (8): GOLD Dec 2025 BCA (General) BCG-301-V/BCA-23-301 (311501). STRONG: Dec 2022, Dec 2023, Dec 2024 BCA
"Object Technologies & Programming Using Java" BCA-17-301 (same slot 311501); Dec 2025 BCA-17-301 BCA (311508) and
B.Sc (MAC) (326507). MEDIUM: May 2023, May 2024 BCA(DS) Programming in Java BCA-DS-212.
Asked but not in your syllabus: String class / String vs StringBuffer (5 papers), garbage collection / finalize (5),
autoboxing, volatile, string programs (vowel count, sorting strings).
Frequency (of 8): inheritance types 8 · exception handling (keywords + program) 8 · packages (create/import/classpath)
8 · interface vs abstract class + multiple inheritance 8 · thread creation and life cycle 7 · constructors (types,
overloading program, vs method) 7 · streams and file programs 7 · OOP pillars / OO vs procedure-oriented / features 7 ·
polymorphism: overloading vs overriding 6 · final keyword (Part A) 6 · JVM / bytecode / JDK-JRE 5 · this keyword 5 ·
thread synchronization / priority 5 · checked vs unchecked + user-defined exception 4 · access modifiers 3 · static
methods 3 · data types 2 · command-line arguments 1 · serialization 1.
Predicted Part A: (a) OO vs procedure-oriented; is Java purely object oriented? (b) class vs object (c) uses of the
this keyword (d) three uses of final (e) abstract class vs interface (f) checked vs unchecked exceptions (g) run() vs
start(); extends Thread vs implements Runnable (h) thread synchronization / thread priority (i) byte vs character
streams (j) JVM and bytecode.
Predicted Part B: Q2 four pillars of OOP with example (15) → iq8 · Q3 (a) types of inheritance (10) (b) constructor
with a parameterized constructor program (5) → iq1, iq6 · Q4 polymorphism: compile-time vs runtime, program with
overloading and overriding (Shape area) (15) → iq9 · Q5 (a) create a package and import it (5) (b) interface vs
abstract class, multiple inheritance program (10) → iq3, iq4 · Q6 (a) exception handling keywords program (10)
(b) custom exception InvalidAgeException (5) → iq2, iq10 · Q7 (a) thread life cycle and creation (8) (b) stream
program: keyboard to file / read a file (7) → iq5, iq7.
### Scope java A → iq1-iq8
iq1 Very likely (U2): What is inheritance? Explain the different types of inheritance with examples; program on multilevel inheritance with a parameterized constructor in each class.
iq2 Very likely (U3): Explain the exception handling mechanism with try, catch, finally, throw and throws; one try with multiple catch blocks; program using all five keywords.
iq3 Very likely (U2): What is a package? Types; steps to create a user-defined package (e.g. pack.Addition), import it in another class, add a class to an existing package; CLASSPATH; access modifiers across packages.
iq4 Very likely (U2): Define an interface. How is it different from an abstract class? Program to demonstrate multiple inheritance using interfaces.
iq5 Very likely (U3): How do we create a thread in Java (Thread class and Runnable)? States of the thread life cycle; program with two threads (e.g. one prints odd and one prints even numbers, deterministic output); run() vs start().
iq6 Very likely (U2): What is a constructor? Why is it needed? Types; how it differs from a method; program demonstrating constructor overloading (e.g. class Room with length and breadth computing area).
iq7 Very likely (U4): What is a stream? Types of streams (byte vs character) and stream classes; programs: read data from the keyboard and write it to myfile.txt; read and display a file; count words in a text file.
iq8 Very likely (U1): Explain the four pillars of object-oriented programming (encapsulation, abstraction, inheritance, polymorphism) with examples; OO vs procedure-oriented; features of Java.
### Scope java B → iq9-iq16 + 1.5-mark bank
iq9 Very likely (U2): Define polymorphism. Differentiate compile-time and runtime polymorphism. Program: base class Shape with area(), Circle and Rectangle override it (runtime polymorphism), plus method overloading.
iq10 Likely (U3): Differentiate checked and unchecked exceptions; create a custom exception InvalidAgeException thrown when age is less than 18; built-in exception classes.
iq11 Likely (U1): What is the JVM? Need and architecture; bytecode; JDK vs JRE vs JVM; how Java is platform independent; what the JVM does when an exception occurs.
iq12 Likely (U3): Thread synchronization (synchronized block program), thread priority, producer-consumer with wait() and notify().
iq13 Likely (U4): Object serialization: why needed, program to serialize and deserialize objects, transient.
iq14 Likely (U1): Data types in Java (sizes, default values), operators, command-line arguments (program printing a table a*b = c).
iq15 Likely (U2): Short notes: static methods; final; this; super; access modifiers; objects as method arguments; containership.
iq16 Syllabus gap (U1/U4): Arrays (1D, 2D) and control statements; reading from and writing to the console (BufferedReader, Scanner, printf).

## ML (BCG-321-V, paper 311505, Thu 17 Dec 2026)
Papers (4): GOLD Dec 2025 BCA (General) V sem BCG-321-V/BCA-DS-23-305 (311504) and Dec 2025 B.Sc (MAC) V sem same
code (326504). MEDIUM: Dec 2024 B.Tech CE PCC-CS-D-501; Dec 2021 B.Tech IT PEC-ITD-702.
Asked but not in your syllabus: self-organizing feature maps, AR/ARMA/ARIMA, neural-network backpropagation,
activation functions, time-series components. Asked twice in the gold papers but not identifiable: "RPL algorithm"
(not in the class notes or the notes; ask the teacher what it stands for).
Gold Part A asked: learning from data and bias-variance; linear vs logistic; key concept of SVD; data preprocessing;
KNN algorithm; regularization in the matrix-factorization objective; fill-ins (SVM line w·x + b = 0, sigmoid,
KNN tie-breaking); true/false (SVM maximizes the margin; linear regression on transformed data; large k underfits);
feature engineering; overfitting; numerical vs graph representation; training vs testing data; training vs
generalization error; precision, recall, accuracy from a confusion matrix; regularization; kernel K-means; AI vs ML
vs deep learning; ML in medicine; reinforcement learning; entropy and information gain.
Frequency (of 4): PCA 3 (both gold, 15 marks each) · SVM / soft margin / MMH / kernels 4 · decision tree entropy-IG
4 · naive Bayes / Bayes theorem 4 · Bayesian learning and inference 3 · matrix factorization / completion / SVD 4 ·
linear vs logistic + cost function 4 · evaluation metrics / overfitting / bias-variance 4 · KNN 2 · scalability 2 ·
recent trends (deep learning, RL, federated) 3 · data representation 2 · K-means 2 · ensembles 1.
Predicted Part A: (a) bias-variance trade-off (b) linear vs logistic regression (c) key idea of SVD (d) overfitting
with example (e) precision, recall and accuracy from a confusion matrix (f) kernel K-means vs K-means (g) AI vs ML
vs deep learning (h) reinforcement learning (i) entropy and information gain (j) training vs generalization error.
Predicted Part B: Q2 (a) soft-margin SVM with outliers (10) (b) data representation (5) → iq2, iq11 · Q3 (a) kernel
trick (10) (b) decision tree with entropy and IG (5) → iq3, iq4 · Q4 PCA: reduce 2 → 1 (15) → iq1 · Q5 (a)
scalability (10) (b) naive Bayes (5) → iq7, iq5 · Q6 (a) recent trends (10) (b) Bayesian inference (5) → iq8, iq6 ·
Q7 short notes: matrix factorization and completion; evaluation metrics; federated learning → iq13, iq12, iq8.
### Scope ml A → iq1-iq8
iq1 Very likely (U3): PCA: derive the covariance matrix, compute eigenvalues and eigenvectors, and reduce the data X1 = 4, 8, 13, 7; X2 = 11, 4, 5, 14 from 2 to 1 dimension (solve fully, all steps); curse of dimensionality.
iq2 Very likely (U2): What are support vector machines? Hyperplane, support vectors, derive the maximum-margin hyperplane (margin 2/||w||); soft margin and how it handles outliers and overlapping classes.
iq3 Very likely (U2): Role of the kernel trick in turning non-linear problems into linearly separable ones; significance of kernel functions; list kernels; kernel K-means.
iq4 Very likely (U2): Decision tree learning algorithm step by step; entropy and information gain with a worked example; issues in decision tree learning (overfitting, continuous attributes, missing values) and their solutions; Gini index.
iq5 Very likely (U2): Bayes theorem and the naive Bayes classifier: in a dataset 60% of emails are spam, P(offer | spam) = 0.8, P(offer | not spam) = 0.1; compute P(spam | offer) (solve fully); how naive Bayes performs classification.
iq6 Very likely (U4): What is Bayesian learning and inference? Importance of Bayesian inference in probabilistic models; MAP and ML hypotheses; belief networks.
iq7 Likely (U4): Challenges of applying traditional algorithms to large datasets and how scalability is achieved (SGD and mini-batch, data and model parallelism, distributed systems).
iq8 Likely (U4): Recent trends in ML: deep learning, reinforcement learning, federated learning, transfer learning; AI vs ML vs deep learning.
### Scope ml B → iq9-iq16 + 1.5-mark bank
iq9 Very likely (U2): Derive the expression for minimizing the cost function in linear regression (gradient descent, normal equation); linear vs logistic regression; regularization.
iq10 Likely (U2): KNN algorithm; worked numerical (classify a point with K = 2 or 3 from labelled points); choosing k (small k overfits, large k underfits), tie-breaking.
iq11 Likely (U1): How data is represented in ML systems: numerical, categorical and graph-based representations; data preprocessing; feature engineering.
iq12 Likely (U1/U2): Model evaluation: confusion matrix, accuracy, precision, recall, F1; training vs testing data; training vs generalization error; overfitting and bias-variance trade-off.
iq13 Likely (U3): Matrix factorization and matrix completion; SVD; role of regularization in the matrix-factorization objective; recommender systems.
iq14 Likely (U3): K-means algorithm with a numerical ({2, 4, 10, 12, 3, 20, 30, 11, 25}, m1 = 2, m2 = 4); kernel K-means.
iq15 Likely (U3): Ensemble methods: bagging vs boosting; random forest; when to prefer random forest over a decision tree.
iq16 Syllabus gap (U1): Types of machine learning (supervised, unsupervised, reinforcement); designing a learning system; perspectives and issues; applications (including medicine).

## SPEECH (EEU-322-V / BCG-307-V, paper 311504, Tue 15 Dec 2026)
Papers (1): GOLD Dec 2025 BCA (General) V sem Speech and Audio Processing EEU-322-V/BCA-23-309 (311505). Every
Part-B question in it is a 7.5 + 7.5 pair, so each answer below must also stand alone as a 7.5-mark answer.
Gold Part A asked: parts of the human auditory system; speech codec requirements; G.711; non-stationary signal with
example; role of a quantizer; what moving average prediction does; meaning of LSFs; vocal tract filter; CELP encoder;
example of a speech coding standard.
Gold Part B asked: waveform vs parametric coders · human auditory system diagram · pitch and pitch period, pitch
estimation methods · challenges of standard LPC for non-stationary signals · applications of Levinson-Durbin ·
logarithmic quantizer and its benefits · LPC to LSF conversion · limitations of the LPC model · simplified LPC
encoder diagram · purpose of decomposing the response into zero-input and zero-state · low-delay CELP vs CELP · CELP
decoder components and working.
Predicted Part A: (a) parts of the human auditory system (b) requirements of speech codecs (c) G.711 / an example of
a speech coding standard (d) non-stationary signal with example (e) role of a quantizer (f) moving average
prediction (g) meaning of LSFs (h) vocal tract filter (i) reflection coefficient and stability (j) analysis-by-synthesis.
Predicted Part B: Q2 (a) waveform vs parametric vs hybrid coders (b) human auditory system → iq1, iq2 · Q3 (a) pitch
estimation (b) LPC for non-stationary signals → iq3, iq4 · Q4 (a) Levinson-Durbin (b) logarithmic quantizer → iq5,
iq6 · Q5 (a) LPC to LSF (b) limitations of LPC → iq7, iq8 · Q6 (a) LPC encoder (b) zero-input zero-state → iq9,
iq10 · Q7 (a) LD-CELP vs CELP (b) CELP decoder → iq11, iq12 (each 7.5).
### Scope speech A → iq1-iq8
iq1 Very likely (U1): Differentiate waveform, parametric and hybrid speech coders; general structure of a speech coder; requirements of speech codecs (quality, delay, robustness); G.711 as an example standard.
iq2 Very likely (U1): Draw a neatly labelled diagram of the human auditory system and explain its parts; speech production and the vocal tract filter.
iq3 Very likely (U1): What are pitch and pitch period? Common methods of pitch period estimation (autocorrelation, AMDF) with example.
iq4 Very likely (U2): What is a non-stationary signal? Challenges with standard LPC for non-stationary signals; frame-based analysis with windowing and overlap; prediction gain.
iq5 Very likely (U2): Levinson-Durbin algorithm: steps, worked numerical, reflection coefficients and stability, applications.
iq6 Very likely (U2): Explain a logarithmic quantizer (μ-law, A-law) with its key benefits over other quantizers; role of a quantizer; uniform quantizer and SQNR.
iq7 Very likely (U3): Meaning of LSFs; explain LPC to LSF conversion with a worked example; properties of LSFs.
iq8 Very likely (U3): What are the limitations of the LPC model? How later coders overcome them.
### Scope speech B → iq9-iq16 + 1.5-mark bank
iq9 Very likely (U3): Draw a simplified diagram of an LPC encoder (and decoder) and explain each block; LPC model of speech production; voicing detection.
iq10 Very likely (U4): Purpose of decomposing the total response into zero-input (ZI) and zero-state (ZS) responses in CELP codebook search; state-save method.
iq11 Very likely (U4): How does low-delay CELP differ from conventional CELP? Backward adaptation; ITU-T G.728.
iq12 Very likely (U4): Main components of the CELP decoder and how CELP decoding works; CELP encoder and analysis-by-synthesis; perceptual weighting.
iq13 Likely (U2): Basic linear prediction and the normal equations; long-term and short-term prediction; what moving average prediction does.
iq14 Syllabus gap (U2): Adaptive and differential quantizers; vector quantization, LBG codebook design and codebook types.
iq15 Syllabus gap (U3): Spectral distortion measures; quantization of reflection coefficients and log area ratios; bit allocation; LSF quantization.
iq16 Syllabus gap (U4/U1): Adaptive codebook and its search; algebraic CELP; ITU-T G.726, G.728 and G.729 comparison; all-pole/all-zero filters and PSD.

## DAAV (BCD-301-V, paper 311508, Sat 12 Dec 2026)
Papers (2 + list): MEDIUM-STRONG: May 2024 and May 2025 B.Tech CE(DS) VI sem "Data Acquisition Analysis and
Visualization" PCC-DS-602 (same subject; many questions repeat between the two years); the teacher's sessional list
for Units I-II. Asked but not in your syllabus: charts for time-series data, ways to visualize data, outliers in visualization.
Repeated in BOTH papers: role of the multiplexer in a DAS · data sampling rate · Agile Manifesto · scale-up vs
scale-out · sharding · NoSQL vs SQL / traditional databases · five P's of data science · components of a DAS with
diagram · signal conditioning (short note) · YARN (short note) · MapReduce (failures 2024; phases 2025) ·
classification (performance metrics 2024; naive Bayes + decision tree 2025) · clustering (vs classification 2024;
K-means numerical 2025). Once: Apriori numerical, regression types, HDFS components, data ingestion, SLA, two
applications of big data, approaches/tools to acquire data for ML, NoSQL design for a university student.
Predicted Part A: (a) role of the multiplexer in a DAS (b) data sampling rate (c) Agile Manifesto (d) scale-up vs
scale-out (e) sharding (f) five P's of data science (g) features of NoSQL databases (h) structured vs unstructured
data (i) commodity hardware (j) two benefits of a DAS / SLA.
Predicted Part B: Q2 (a) NoSQL vs SQL, types of NoSQL (10) (b) sharding (5) → iq3 · Q3 (a) five P's (10) (b)
components of data science and process steps (5) → iq5 · Q4 (a) components of a DAS with diagram (10) (b) DAS vs data
logger (5) → iq1 · Q5 (a) failures in MapReduce / phases with example (10) (b) classification performance metrics (5)
→ iq6, iq9 · Q6 (a) Apriori numerical (10) (b) K-means two iterations (5) → iq7, iq8 · Q7 short notes: signal
conditioning, YARN, data ingestion → iq2, iq4, iq11.
### Scope daav A → iq1-iq8
iq1 Very likely (U3): Explain the components of a data acquisition system with a suitable diagram; role of the multiplexer; benefits of a DAS; how a DAS differs from a data logger.
iq2 Very likely (U3): Signal conditioning: differential amplifier and instrumentation amplifier (gain, CMRR), filtering, isolation.
iq3 Very likely (U1): Differentiate NoSQL and traditional (SQL) databases; types of NoSQL storage with examples; features of NoSQL; design a NoSQL (document) database for a university student and compare it with the SQL design; sharding and its methods.
iq4 Very likely (U1): YARN architecture; HDFS components; Hadoop architecture.
iq5 Very likely (U2): Five P's of data science; components of data science; major steps of the data science process.
iq6 Very likely (U4): MapReduce: map, shuffle and sort, reduce phases with an example; how failures are handled (task, node and master failures; classic MapReduce vs YARN).
iq7 Very likely (U4): Dataset D: T100 {A,C,D}, T200 {B,C,E}, T300 {A,B,C,E}, T400 {B,E}; minimum support 50%, minimum confidence 50%; apply Apriori, find frequent itemsets and generate association rules (solve fully).
iq8 Very likely (U4): K-means for R1 (1,1), R2 (1.5,2), R3 (3,4), R4 (5,7), R5 (3.5,5), R6 (4.5,5), R7 (3.5,4.5), initial centres (1,1) and (5,7), two iterations (solve fully); how clustering differs from classification with an example.
### Scope daav B → iq9-iq16 + 1.5-mark bank
iq9 Very likely (U4): Classification: how naive Bayes solves a classification problem; major steps of decision tree classification; how classifier performance is measured (accuracy, precision, recall, F1) and the use of each.
iq10 Likely (U4): What is regression? Types; linear vs logistic regression; least-squares example.
iq11 Likely (U2): Big data management: data ingestion (short note), storage, quality, operations (Agile Manifesto, DataOps, SLA), scalability (scale-up vs scale-out) and security.
iq12 Likely (U1): Big data: characteristics, types (structured, semi-structured, unstructured), sources, two applications; commodity hardware; open source vs licensed software; parallel vs distributed processing.
iq13 Likely (U3): Data sampling rate; ADC types (flash, successive approximation, dual slope) with resolution example; sample and hold.
iq14 Likely (U3): Approaches to acquire data (real-time vs offline acquisition; transducers and instrumentation systems; tools and techniques).
iq15 Syllabus gap (U3): Design a temperature and a pressure measurement system using a DAS; data logger.
iq16 Syllabus gap (U4): Data analysis techniques overview; association analysis concepts (support, confidence, lift); graph analysis (PageRank example).
