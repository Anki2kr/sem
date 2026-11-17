FILE CHECKED: C:\Users\ankit\OneDrive\Desktop\SEM5\sessional\_build\frag\ml-u4.html (key ml, N 4). Topic sections read: 12 (u4-scalable, u4-scale-methods, u4-trends-learning, u4-trends-classify, u4-bayes, u4-map, u4-nb, u4-bbn, u4-em, u4-inference, u4-short, u4-long) plus the unit wrapper u4.

Totals: HIGH 1 | MED 3 | LOW 10

Sources used: ENDSEM.md fact sheet; class notes text.txt for u4-scalable-machine-learning (all 19 slides) and u4-bayesian-inference (all 11 pages); PNG checks of bayesian p03, p05, p06, p08, p11. Dhillon-figure PNGs in the scalable folder were not opened (no numbers depend on them).
Scratch script (numpy, all worked numericals recomputed): C:\Users\ankit\OneDrive\Desktop\SEM5\sessional\_build\tmp\review\ml-u4\check_u4.py

## Findings

u4-bayes | HIGH | "Bayes: $P(\text{cancer} \mid +) = \dfrac{0.0078}{0.0376} = 0.2085$" (line 362); same in u4-long Q6 item 8: "$P(\text{cancer} \mid +) = 0.0078 / 0.0376 = 0.2085 \approx 0.21$" (line 808) | The printed step does not compute. 0.0078 / 0.0376 = 0.2074. The 0.2085 comes from the unrounded numerator 0.00784 (0.00784 / 0.0376 = 0.20851). Final answer 0.21 is unaffected. | Write "$= \dfrac{0.00784}{0.0376} = 0.2085$" (or write "0.0078/0.0376 = 0.2074 with rounded inputs; 0.2085 unrounded"). Fix in both places.

u4-em | MED | "The means approach 2 and 9, the centres of the two groups." (Iteration 3 block) | Recomputed with numpy: it.3 mu = (2.0298, 8.9667), it.4 = (2.0280, 8.9717), it.5 = (2.0280, 8.9720). EM converges to about (2.028, 8.972), not to (2, 9). Soft memberships keep the means slightly off the group centres. The section never states the limit. | "...after 5 iterations the means settle at about 2.028 and 8.972: close to the group centres 2 and 9, but not equal, because each point keeps a small membership in the other Normal." Add an iteration-4 or -5 line to the Convergence block.

u4-scalable | MED | "The slide's own example is multi-label." (Common mistake box on the "Multi-label (or multi-class)" heading) | Slide 2 lists two examples: "Image classification --> 10000 labels" (the slide does not say whether it is multi-label or multi-class) and "Recommending tags for articles: millions of labels" (clearly multi-label). Only the tag example is shown to be multi-label. The box is wrong about "the slide's own example". | "The slide's tag-recommendation example is multi-label; the 10,000-label image example does not say which." The rest of the box (multi-class = one label, multi-label = a set) is correct.

u4-trends-learning | MED | "Today one large model is trained once and then reused for many tasks" (hook) and the 2012-2020 timeline (Fig 4.9) | Section is about recent trends, today is 2026-11-05, and every dated landmark stops at 2020. Nothing in the section body says so (honesty rule 4: a topic that may have changed since the cutoff must be flagged). The only hint is in u4-long Q4 item 1 (see LOW below), which is not a caveat for the reader. | Add one line under the timeline: "Landmarks are dated only to 2020 (fact sheet). The field has changed since; check a current source before quoting any newer model."

u4-scale-methods | LOW | "The three levels of scaling named on the class slides" (Fig 4.4 caption) | Slide 19 has one heading, "Algorithmic level", with three bullets (faster optimisation, approximation, parallel). The "three levels" grouping is the writer's, not the slide's. | "The three approaches listed on the class slides under 'Algorithmic level' ..." (ENDSEM also calls them levels, so decide once).

u4-scalable | LOW | "694 days to train (slide rounds down)" (Example A answer) | Slide 3 says "Need 694 days". 694.4 rounds to 694 under standard rounding too. "Rounds down" is loose. | "694 days (694.4 rounded; the slide says 694)."

u4-scalable | LOW | "$10^9$ users, 100 s per user (slide figures)" (Example B heading) and "$k = 500$ factors" | Slide 11 says "billions of users", "m > 1,000,000,000" and "k > 500". 10^9 users and k = 500 are the writer's chosen lower bounds, not stated figures. | "10^9 users (the slide says 'billions'), k = 500 (slide: k > 500); 100 s per user from the slide."

u4-scalable | LOW | "the 12 bytes per rating is my inference from the slide's "more than 1200 GB"; the slide does not state it" (Example B, memory step) | The number is derivable from slide 11 (">100 billions of observations" and "> 1200 GBytes" give 12 bytes per rating). The note hides where the 10^11 ratings comes from. The arithmetic is right. | Cite both slide numbers: "slide 11: more than 10^11 observations and more than 1200 GB, so 12 bytes per rating."

u4-map | LOW | "Mitchell's text bounds its expected error at twice that of the Bayes optimal classifier." (Gibbs bullet) | Not in the ENDSEM fact sheet or the class notes. I believe it is correct (Mitchell ch. 6, Gibbs bound from Haussler et al. 1994), but I have not verified it against the book here. | Keep only with attribution, or verify in Mitchell section 6.8 before it goes to the student.

u4-nb | LOW | "Errors in the individual probabilities often cancel when multiplied, so the winning class stays the same." (Why naive works) | Loose. Naive Bayes only needs the correct ranking of class scores; the errors do not systematically cancel. | "Only the ranking of the class scores matters, so the winner often stays the same even when each probability is off."

u4-long | LOW | "State the source: standard textbook knowledge and fact-sheet dates; check a current source before quoting." (Q4 item 1) | Writer's build note leaked into a student-facing exam frame. | Replace with a student point, e.g. "Name the landmark year and the author for each trend (fact-sheet dates only)."

u4-trends-classify | LOW | "(Unit III §3.9 covers voting and bagging)" (Ensembles bullet) | Bagging is section 3.10 in ENDSEM (10-bagging.html); 3.9 is ensembles and voting. Wrong cross-reference. | "(Unit III §3.9 covers voting; bagging is §3.10.)"

u4-trends-classify | LOW | "four hollow dots far away" (Fig 4.12 draw note) | Two of the four hollow points sit close to A, at (180,120) and (120,100) in the SVG. "Far away" is loose. | "four hollow dots, two near A and two near B's side" or drop the phrase.

u4-trends-learning | LOW | "Deep reinforcement learning</mark>: an agent learns actions that give the most reward through trial and error; a deep network represents the policy or value. Example: a game-playing agent or a robot arm." | ENDSEM asks each trend to give what / why it matters / one example. Deep RL has no "why it matters" line. | Add: "Why: learns from reward when no labelled data exists."

## Checked and OK (no finding)

- u4-scalable: 2.5 EB/day, 90 % in two years, Wal-Mart 2.5 PB/h, Twitter 7 TB/day, Facebook 10 TB/day, splice-site 10M samples / 11M features / >1 TB, 20,000 stocks, 1 million labels, n x n graph: all match class slides 1-3, 5, 11, 17, 18. Challenge-table and Fig 4.1 captions match.
- u4-scalable Common mistake on "pL input variables": correct. Slide 5 says "pL input variables"; the formula x_t, x_{t-1}, ..., x_{t-L} has L+1 days, so p(L+1) is right.
- Example A (1 million labels): 694.4 days, 1 TB, 1000 s, 16.7 min. Correct.
- Example B: 5x10^11 operations, 5x10^9 ops/s implied, 10^11 s = 3168.8 years, 1200 GB. Correct.
- u4-scale-methods: SGD (0.2, 0.2) then (0.44, 0.68); batch mean gradient (-3.333, -7.667) and update (0.333, 0.767); mappers (-5,-8) and (-5,-15) summing to (-10,-23); mini-batch b=2 (0.25, 0.4); SGD table row (0.2, 0.2). All correct.
- u4-trends-classify: 999/1000 = 99.9 %, recall 0, w_normal = 0.5005, w_fraud = 500 (ratio about 1000), SMOTE (4,3) at t=0.5 and (3,2.5) at t=0.25, Fig 4.12 geometry (scale 60 px/unit, 40 px/unit). Correct.
- Dates in 4.3/4.4 (AlexNet 2012, GANs 2014, ResNet 2015, LIME 2016, XGBoost 2016, Transformer 2017, federated 2017, SHAP 2017, LightGBM 2017, CatBoost 2017, BERT 2018, GPT-3 2020, DDPM 2020, SMOTE 2002, Spark 2010, MapReduce 2004): all in the ENDSEM fact sheet.
- u4-bayes: prior 0.008 / 0.98 / 0.03; tree leaves 0.00784, 0.00016, 0.02976, 0.96224; P(+) = 0.0376; P(not cancer | +) = 0.7915. Correct (apart from the HIGH above). Mitchell feature list: correct.
- u4-map: h_MAP = not-cancer (0.0298 vs 0.0078); equal priors 0.49 vs 0.015; Bayes optimal votes 0.4 (+) vs 0.6 (-). Correct.
- u4-nb: PlayTennis table re-counted from the 14 rows in class notes page 2: 9 Yes / 5 No; Sunny 2/3, Cool 3/1, High 3/4, Strong 3/3, Overcast 4/0. Products 0.0053 and 0.0206 match class notes page 3 image. P(No|x) = 0.795 (exact 0.7954). m-estimate (m=2, p=1/k, k=3,3,2,2): No values 0.0952, 0.2381, 0.7143, 0.5714; Yes values 0.4242, 0.3333, 0.3636, 0.3636; products 0.0033 and 0.0120; normalised 0.7843 / 0.2157. All correct.
- u4-bbn: all 7 arcs in Fig 4.19 match class-notes page 5; Campfire CPT (0.4/0.6, 0.1/0.9, 0.8/0.2, 0.2/0.8) matches page 6 image; joint 0.04 for (S,B,C=T) with assumed priors 0.2, 0.5; C=T total 0.45; 2^6 = 64. Correct. "NP-hard" and "gradient ascent on ln P(D|h)" match class notes pages 6-8. Gradient formula matches page 8 equ (2).
- u4-em: E-step exponent uses 2 sigma^2 (class notes page 11). Iteration 1 table: all six E-values, sums 2.8069 / 3.1931, sum E*x = 8.00 / 25.00, mu = (2.8501, 7.8294). Iteration 2 E-values (0.9955, 0.9846, 0.9485; 0.0352, 0.0104, 0.0030) and mu = (2.0876, 8.8608). Iteration 3 mu = (2.0298, 8.9667). All correct. Fig 4.22 dot and dash positions match the 36 px/unit scale.
- u4-inference: posterior Beta(9,5); mean 9/14 = 0.6429; mode 8/12 = 0.6667; MLE 0.7. Figure values at 6 of 21 sampled theta points for each curve (0.05, 0.25, 0.5, 0.55, 0.65, 0.95): all match the formula at the stated scale. The rest were not checked point by point.
- u4-short and u4-long numbers: all re-derived from the sections above; no further mismatch. Figure numbers Fig 4.1 to 4.24 are complete with no gaps, and every "Draw Fig N.k" reference in u4-long points to a figure that exists.
- Notation: E[z_ij], mu_j update, Bayes, MAP/ML, v_NB, m-estimate, belief-network joint all match ENDSEM notation.
- Unit cross-refs: Unit III §3.4 (dimensionality reduction), §3.5 (PCA), §3.11 (boosting) are correct; §3.9 bagging ref is the LOW finding above.

Not done: I did not run the layout or KaTeX checks (not in scope for this review). No file was edited except this report and the scratch script.
