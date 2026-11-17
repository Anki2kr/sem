Checked: frag\speech-u4.html (key speech, N 4, groups A+B combined in one file). Topic sections read: 16 (u4-celpmodel, u4-abs, u4-encoder, u4-decoder, u4-search, u4-statesave, u4-zizs, u4-adaptive, u4-acbsearch, u4-ldcelp, u4-acelp, u4-g726, u4-g728, u4-g729, u4-short, u4-long). Fig 4.1 to 4.25 read (captions, SVG labels, draw notes).

Counts: HIGH 4 | MED 2 | LOW 3

Process note: one read-only Bash call (wc/grep) plus mkdir -p on tmp\review\speech-u4 and crosscheck was run before the no-shell rule was applied. No content edits. Arithmetic was redone in tmp\review\speech-u4\check_u4.py (run with the DSA-Tracker venv python). Grep was used on classnotes and Speech Audio (text only; classnotes PNGs were not checked).

## Findings

u4-search | HIGH | "Each row of $H$ is a shifted copy of $h$" | Wrong. In the lower-triangular Toeplitz H, each COLUMN is h shifted down one more place. Row 3 of H is [h2, h1, h0], a reversed slice, not a shifted copy. | "Each column of H is h shifted down by one more sample. Row i of H is h_i, h_(i-1), ..., h_0, then zeros (reversed)." (The example matrix [[1,0,0],[0.5,1,0],[0.25,0.5,1]] is correct.)

u4-statesave | HIGH | "Advance the state once: $g\,y_1 = [2.0095,\; 1.0048,\; 0.5024]$" (also Q6 point 6: "using the winner's gain and its last output sample") | Arithmetic/label wrong. g*y1 with g = 1.0095 and y1 = [2, 1, 0.5] is [2.0190, 1.0095, 0.5048]. The printed vector is filter(g*c1 from s0), which equals ZIR + g*H c1 = [1+g, 0.5(1+g), 0.25(1+g)] = [2.0095, 1.0048, 0.5024]. The final new state 0.5024 IS correct. Reading Q6 literally (g times last sample of y1) gives 0.5048, which is wrong. | "Advance the state: re-run the filter on g*c1 from s0: y[0] = 0.5*2 + g = 2.0095, y[1] = 0.5*2.0095 = 1.0048, y[2] = 0.5024. New state = last output = 0.5024." Q6 point 6: "re-run the filter on g*c1 from s0; the new state is its last output (0.5024)".

u4-ldcelp (Def vs bullet); u4-g728 (table and encoder bullet); u4-long Q10 point 8 and Q13 point 3; u4-short #20 | HIGH | §4.10 Def: "backward adaptation of the LPC filter, the gain and the weighting filter"; §4.10 bullet: "the perceptual weighting filter is computed in the encoder from the input speech and is never transmitted" | Internal contradiction. §4.10 Def, short answer 20 and the Unit IV fact sheet say the weighting filter is backward-adapted. §4.10 bullet, the §4.13 table ("Computed from the input speech"), the §4.13 encoder bullet, Q10 point 8 and Q13 point 3 say it comes from the input. | Make all of them agree. Which version is right depends on the fact-sheet finding below (I believe backward). Then: "weighting filter adapted backward from decoded speech, never transmitted" in each place.

ENDSEM.md, G.728 fact-sheet line (feeds u4-ldcelp bullet, u4-g728 table, u4-long Q10/Q13) | HIGH (verify before applying) | Fact sheet: "perceptual weighting filter computed from the input speech, never transmitted" | I believe this is wrong. In G.728 (LD-CELP) the perceptual weighting filter is also updated backward from past decoded speech, the same way as the synthesis filter and gain. My confidence is moderate (about 75%). I could not check the ITU-T G.728 Recommendation or Chu/Kondoz from this file-only review. | Verify in ITU-T G.728 or Kondoz "Digital Speech" (LD-CELP section). If confirmed, change the fact sheet to "perceptual weighting filter also backward-adapted from decoded speech, never transmitted", then apply the same wording in the frag places above.

u4-g729 (weighting bullet, §4.14) and ENDSEM.md G.729 line | MED (verify) | "$W(z) = \dfrac{A(z/\gamma_1)}{A(z/\gamma_2)}$, with $\gamma_1$ and $\gamma_2$ adapted each frame." | I believe the G.729 weighting constants are fixed in the Recommendation (commonly quoted: gamma1 = 0.94, gamma2 = 0.6). The adaptive parts I recall are in the postfilter and pitch sections, not the weighting filter. Confidence moderate (about 65%). | Verify in the G.729 spec. If fixed: "W(z) = A(z/0.94)/A(z/0.6) with fixed constants (check the Recommendation)." Remove "adapted each frame" from the fact sheet and the frag.

u4-ldcelp (bullet "Delay limits") and u4-long Q10 point 4 | MED | "the Unit I class notes quote ITU-T G.114: 0 to 150 ms is acceptable for most users, 150 to 400 ms depends on the impact, and above 400 ms is not acceptable" | Attribution not verified. Grep of classnotes text for "G.114", "150 ms" and "400 ms" found nothing (PNG-only pages not checked). The G.114 mentions I found are in the writers' own Unit I fragment (frag\speech-u1.html, Fig 1.16) and in Speech Audio\speech-audio-notes.html line 465, which says "<150 ms (ITU G.114)". Neither is the class notes. The three-band wording matches G.114 as I recall it, but I did not verify it from the Recommendation. | Either cite "ITU-T G.114" as the source (not "the Unit I class notes"), or find the class-note page that says it. Keep the wording as a paraphrase unless confirmed.

u4-zizs Q7 point 7 | LOW | "Toy check: ... $c_1$ gives $g = 0.5448$ and error $0.0045$ ... the same minimum as the state-save method." | The state-save example (§4.6) uses a different target and memory, so these numbers do not show equality with it. The general claim (same minimum error) is correct in theory; the example does not show it. | "...the same kind of minimum as the state-save method (same candidate, same memory), see §4.6 for its own numbers." Or drop the phrase.

u4-long Q2, Q5, Q7, Q10, Q11, Q13 | LOW | "(a) = points 1-5, (b) = points 6-9" (Q2, Q5, Q7); "(b) = points 6-10" (Q10, Q11, Q13) | Split counts do not match item counts. Q2 has 10 substantive points, so point 10 is unassigned. Q5 and Q7 have 8 substantive points, so (b) 6-9 includes the "If asked" line. Q10, Q11, Q13 have 11 substantive points, so point 11 is unassigned. | Q2 (b) = points 6-10; Q5 (b) = points 6-8; Q7 (b) = points 6-8; Q10, Q11, Q13 (b) = points 6-11.

u4-short (4.15) | LOW | "1. Define CELP ..." to "28. What are VAD, DTX and comfort noise ..." | 28 pairs. The ENDSEM.md writer contract for short.html asks for 10-14 pairs. Content checked; no factual error found in the 28. | Trim to 14 pairs, or accept the extra pairs as a coordinator decision (contract deviation only).

## Checked and found correct (redone in check_u4.py)

- 4.1: FS-1016 144/0.030 = 4800 bps; 4 x 7.5 ms; 64/4.8 = 13.3; excitation toy u = [1, 0, -1, 0.8, 0, -0.8].
- 4.2: A(z/gamma) = 1 - 0.6z^-1 + 0.16z^-2; W(z) impulse response 1, -0.15, 0, 0.024, 0.0144, 0.0048, ... (text matches the first 4 values; tail decays).
- 4.4: xhat = [2, 1.5, 0.625, 0.09375, -0.0859375, -0.0878906] (text rounds correctly).
- 4.5: H matrix; c1: y = [1, 0.5, 0.25], xy = 1.625, yy = 1.3125, criterion 2.0119, g = 1.2381, Emin 0.2381 (direct check 0.2381); c2: criterion 1.25, g = 1.0, Emin 1.0; c3: y = [1, -0.5, 0.75], criterion 0.4224, g = 0.4828, Emin 1.8276. Winner c1. All match.
- 4.6 (other than the g*y1 line): c1 E = 0.2095, g = 1.0095; c2 E = 0.5967, g = 1.1410; c3 E = 1.8044, g = 1.1556. Winner c1. Matches.
- 4.7: ZIR [1, 0.5, 0.25]; ZSR [1, 0.5, -0.75]; sum [2, 1, -0.5] equals direct run; x' = [0.5, 0.3, -0.45]; c1 g = 0.5448, E = 0.0045; c2 g = 0.0600, E = 0.5380. All match.
- 4.8: buffer rules; T = 5 gives [0.1, -0.6, 0.3, 0.9]; T = 3 gives [0.3, 0.9, -0.4, 0.3]. Match.
- 4.9: T = 3 y = [0.3, 1.05, 0.125, 0.325], xy = 0.87, yy = 1.31375, score 0.5761; T = 4 xy = -0.61 (skipped); T = 5 score 0.0228; beta = 0.6622; x2 = [0.6013, -0.1953, -0.2828, 0.1848]; x2.y3 = 0. All match.
- 4.10: 0.625 ms per vector; 1600 vectors/s; LPC every 2.5 ms (400/s).
- 4.11: track positions (8, 8, 8, 8+8); 13 + 4 = 17 bits; 8192 = 2^13 positions; 2^17 codevectors; worked word 01001110001110101 reproduced exactly; Fig 4.19 dot positions match the example codevector (10, 16, 22, 38).
- 4.12: 40/32/24/16 kbps; ratios 1.6, 2, 2.67, 4.
- 4.13: 1600 x 10 = 16000 bps.
- 4.14: 18 + 33 + 29 = 80 (table rows sum to 80); subframe 1 = 33, subframe 2 = 29; 100 frames/s gives 8 kbps; 15 ms = 120 samples; fractional lags 197 values (19 1/3 to 84 2/3 by 1/3) + integer 85-143 (59) = 256 = 2^8. Match.
- Fact-sheet-consistent numbers in frag (not re-derived from outside sources): FS-1016 30 ms / 144 bits / 4 subframes; G.726 2 poles 6 zeros, 0.125 ms delay, DECT 32 kbps, replaces G.721/G.723; G.728 16 kbps, 10 bits = 7 + 3, 50th order, update every 4 vectors (2.5 ms), 10th-order gain predictor, 0.625 ms delay, under 2 ms one-way; G.729 10 ms / 80 bits / 5 ms look-ahead / 15 ms delay, LSP 1+7+5+5, P1 8, P0 1, P2 5, C 13 + S 4, GA 3 + GB 4, Annex A reduced complexity, Annex B VAD/DTX/CNG.
- Not flagged: 4.8 "pitch period about 2.5 to 20 ms (F0 50 to 400 Hz)" is arithmetically correct (1/400 and 1/50 s) and is standard textbook, not in the fact sheet.
- Figures: captions match the SVG/chain labels (checked Fig 4.1 to 4.25 against text, including the 9-box and 8-box flows of Fig 4.5 and 4.7). No dangling "Fig 4.x" reference found (all cited figures exist). Numbering is sequential 4.1-4.25; the coordinator renumbers group B.
- Notation matches ENDSEM.md: A(z) = 1 - sum a_k z^-k; W(z) = A(z)/A(z/gamma); y_k = H c_k; E_k; g = x'y/y'y; criterion (x'y)^2/(y'y); u[n] = beta u[n-T] + g c_k[n]; x' = x - y_ZIR.

## Could not verify (no web or PNG check in this review)

- G.728 weighting-filter adaptation (HIGH finding above; my belief is moderate).
- G.729 weighting constants (MED finding above; my belief is moderate).
- G.114 band wording (MED finding above; the classnotes PNGs were not searched).
