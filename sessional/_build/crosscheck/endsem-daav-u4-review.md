File checked: C:\Users\ankit\OneDrive\Desktop\SEM5\sessional\_build\frag\daav-u4.html (key daav, N 4). Topic sections read: 10 (u4-analysis, u4-classify, u4-regress, u4-cluster, u4-assoc, u4-graph, u4-mrdata, u4-workflow, u4-anatomy, u4-classic), plus u4-short (28 items) and u4-long (15 frames). Every worked number recomputed in C:\Users\ankit\OneDrive\Desktop\SEM5\sessional\_build\tmp\review\daav-u4\verify_u4.py.

Counts: HIGH 4 | MED 2 | LOW 6

Format: section id | level | quote | what is wrong | correct version

u4-assoc | HIGH | "ABC 1 (drop), ACE 1 (drop), BCE 2 (keep). ABE is not a candidate, because AB is infrequent." | Self-contradictory, and contradicts Fig 4.11 ("Drop candidates with an infrequent subset; count the rest"). ABC (subset AB infrequent) and ACE (subset AE infrequent) are pruned before counting, for the same reason as ABE. The join of frequent pairs yields only BCE (subsets BC, BE, CE all frequent). Final answer unchanged. | Only BCE is a 3-itemset candidate. ABC, ACE and ABE are pruned without counting (each has an infrequent pair). BCE count 2, kept.

u4-long (Q6) | HIGH | "ABC 1, ACE 1 dropped; ABE is not a candidate (AB is infrequent)." | Same contradiction as u4-assoc. | "BCE 2 is frequent; ABC, ACE and ABE are pruned before counting (they contain infrequent AB or AE)."

u4-graph | HIGH | "The notes name graph analysis with these tasks: nodes and edges, degree centrality, shortest path, PageRank and community detection." (also: "The notes list community detection among the graph tasks but give no algorithm.") | No class-note file in the folder contains graph analysis. classnotes\daav-u4\u4-r17a0528-...\text.txt ends at PAGE 119. Its analytics section (pages 100-119) has ML list, clustering, collaborative filtering, association rules, Apriori, decision trees, and no graph section. No degree centrality, PageRank formula or community detection there. The only PageRank mention is one line in the MapReduce pages (text.txt ~line 2740, no formula). ENDSEM-JD scope for u4-A does not list graph analysis. CAVEAT: notes beyond page 119 are not in the folder, so this is unverified, not proven absent. Check the student's full PDF before keeping any "notes" attribution. | Attribute 4.6 to the verified fact sheet / textbook, or cite the page of the full notes where it appears. Drop "The notes name" and "(notes)".

u4-graph | HIGH | "Tools (notes): Google Pregel (2010): a large-scale graph processing system. Apache Giraph, Spark GraphX, and Neo4j: graph processing and graph database tools named in the same list." | Same root. No Pregel, Giraph or GraphX in the notes text. Neo4j appears only in a NoSQL list (text.txt ~line 890), not as a graph-analysis tool. | Remove "(notes)" and "named in the same list". Keep the tools as general knowledge (Pregel 2010 is correct as a date).

u4-graph | MED | "The notes' form above starts with PR = 1 and the scores sum to N (here 3). The textbook form with a 1/N term starts from 1/N" | No PageRank formula in the class notes, so the "notes' form" label is unsupported (see HIGH line above). The maths is right: iteration 1 sums to 3.0 and iteration 2 sums to 3.0. | "The (1-d) + d form sums to N; the form with (1-d)/N sums to 1. State which one the course uses." Remove "notes'".

u4-short | MED | "20. What is a map-only job, and when is it used? ... The mapper output is written straight to disk, one file per mapper." | A map-only job writes its output straight to HDFS, not to the mapper's local disk (local disk holds intermediate map output in a normal job). Contradicts u4-mrdata table ("output goes straight to HDFS"). | "... The mapper output is written straight to HDFS, one part file per mapper."

u4-cluster | LOW | "R7 (3.5, 4.5) | 4.301 | 2.916" (iteration 1) | sqrt(8.5) = 2.91548, so 2.915. Same error in u4-long Q7 point 2. | 2.915

u4-cluster | LOW | "R1 | 1.572 | 5.377" (iteration 2) | sqrt(28.90625) = 5.37644, so 5.376. Same error in u4-long Q7 point 5. | 5.376

u4-long (Q7) | LOW | "R7 4.301 and 2.916" and "R1 1.572 and 5.377" | Rounding, as above. | "R7 4.301 and 2.915"; "R1 1.572 and 5.376".

u4-long (Q1) | LOW | "Comparison table: input data, goal, examples, evaluation. Write it as a table with three rows." | The 4.1 comparison table has four data rows. | "Write it as a table with four rows."

u4-long (Q1) | LOW | "If asked as 7.5 + 7.5: (a) = points 1-5 (analytics types); (b) = points 6-11 (learning types)." | Wrong numbering. Analytics types are points 4-7 (definition and steps are 1-2, Fig 4.1 is 3, Fig 4.2 is 8). Learning types are points 9-11. | "(a) = points 1-8 (definition, steps, analytics types); (b) = points 9-11 (learning types)."

u4-assoc | LOW | Common-mistake box: "the notes compute the lift of Bread gives Milk as 0.6/(0.8 x 0.8) = 0.9" | Box is right that the notes print 0.9 (class notes text.txt ~line 4998). But 0.9 is 0.9375 rounded to one decimal. Box reads as an error in the notes; it is a rounding. | "The notes round 0.9375 to 0.9. Write 0.9375 (about 0.94) in the exam."

Checked, no problem found:
- Arithmetic (all recomputed by script): H(S) 0.9183; IG Shampoo 0.3789, Raining 0.2516; NB scores 0.3333 and 0.1111, P(Yes|x) 0.75; confusion matrix accuracy 0.85, precision 0.889, recall 0.80, F1 0.842; LS b1 0.6, b0 2.2, SSE 2.40, SST 6, R2 0.60, RMSE 0.69, adj R2 0.47, prediction 5.8; k-means iteration assignments and centres (1.833, 2.333), (4.125, 5.375), (1.25, 1.5), (3.9, 5.1), WCSS 8.525, iteration 3 stable; 5-transaction rules (Bread=>Milk lift 0.9375, Diapers=>Beer lift 1.25); 4-transaction frequent itemsets (A, B, C, E, AC, BC, BE, CE, BCE), all 14 rules and their confidences, the 5 rules at 80%; PageRank iteration 1 (1.000, 0.575, 1.425) and iteration 2 (1.361, 0.575, 1.064); word count pairs 9 -> 8 after combiner, shuffle lists (bear [1,1], car [2,1], deer [1,1], river [1,1]), reducer output (bear 2, car 3, deer 2, river 2); mean example (4.5 wrong, 4.0 with (sum, count)); workflow job 2 and job 3 outputs; 5% of 200 = 10; 10 x 2 = 20 slots; 100 / 20 = 5 waves.
- Figures: Fig 4.5, 4.9 and 4.13 SVG coordinates match their stated numbers. Fig 4.4 matches the class-notes figure on PNG p117 (shampoo / raining tree, same leaves). Fig 4.15 pairs match the three input lines.
- Common-mistake boxes verified as correct: 4.2 algorithm list (notes print "Zero (developed by J.R. Quinlan)" and "Chi-Square Automation Interaction Detection"); 4.5 anti-virus box (notes' second explanation reverses the antecedent); 4.9 checkpointing box (notes list "checkpointing" under steps to overcome task failure, u4-bda text ~line 229; Hadoop reruns the task from its input split, so the box is right).
- Past paper btechmay25 p01-p02 (read as PNG): Q3(a) NB 5 marks; Q3(b) regression 10 marks; Q4(a) Apriori 10 marks with the same data and 50/50; Q5(a) decision tree 5 marks; Q6(a) MapReduce phases 8 marks (u4-long Q11; marks not written in the file); Q6(b) k-means 7 marks with the same records and initial centres. All six map to a u4 frame. Past-paper YARN architecture (Q7(a), 15-mark short note) is covered by daav-u1 section 1.11 (Fig 1.19), so not a u4 gap.
- YARN job run (4.9) and classic MapReduce (4.10): steps, order, 5% reduce slowstart, uber task, YarnChild, localisation, waitForCompletion one-second poll, 4 attempts per task, NodeManager failure by missing heartbeats, JobTracker single point of failure, MR1 vs YARN table. No error found. Step-by-step match with the class notes text (u4-bda-map-reduce pages 4-6). Checked against my knowledge of Tom White, Hadoop: The Definitive Guide (4th ed.) from memory, not against the book text. Fig 4.20 numbering (1, 2, 3, 4, 5a, 8, 9a, 10, 11) matches White's sequence as I recall it.
- Scope: every sub-topic listed in ENDSEM-JD for daav-u4-A and daav-u4-B is present.
- Writing rules: no hype words, no exclamation marks, no italics, every $ paired.

Outside the file (not counted, for the owner):
- Class notes u4-bda-map-reduce text ~lines 276-300 say the JobTracker keeps job metadata in Apache Derby or MySQL, and some failure text mixes MR1 and YARN. The file does not repeat this. Doubtful for Hadoop 1; check before the student relies on it.
- Class notes u4-r17a0528 text ~line 2914 places the JobTracker "in Name node". Doubtful MR1 claim, not in the file.

Not checked: the analytics and maths content beyond the numbers (e.g. Golomb and gamma codes in 4.7 are supported by notes text ~line 2460, but the wording of general-knowledge bullets was only read, not researched). Notes beyond page 119 are not in the folder.
