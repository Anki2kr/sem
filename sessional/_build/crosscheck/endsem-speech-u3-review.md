Checked: frag\speech-u3.html (key speech, N 3). Read all 1031 lines. Topic sections read: 13 (3.1-3.11 topic sections, 3.12 short answers, 3.13 long-answer frames).

Counts: HIGH 1 | MED 6 | LOW 11

Scratch: `C:\Users\ankit\OneDrive\Desktop\SEM5\sessional\_build\tmp\review\speech-u3\check_all.py` (all numericals below recomputed with numpy, venv python).

## Findings

Format: `<section id> | <level> | <quote> | <what is wrong> | <correct version>`

u3-lpcmodel | HIGH | "poles near the centre of the plane give resonance, which is why LPC gives formants" | Wrong. The poles of 1/A(z) = 1/(1 - 0.75z^-1 + 0.25z^-2) are z = 0.375 +/- j0.3307, so |z| = 0.5 (well inside the unit circle, far from where sharp resonance comes from). The impulse response decays as about 0.5^n and the peak is very broad (-fs/pi ln r gives about 1.77 kHz bandwidth). Sharp resonance (formant) needs poles close to the unit circle. | "Poles at radius 0.5, angle +/-0.7227 rad (920 Hz). The response decays fast, about 0.5^n, and the peak is broad (about 1.8 kHz). Sharp formants need poles close to the unit circle."

u3-lsf | MED | "Why LSFs</mark> (notes): stability is preserved when the LSFs are quantized" | Overclaim. Quantized LSFs keep the filter stable only if they stay ordered and inside (0, pi). The file's own 3.5 stability-test bullet and 3.7 safeguard say this. The class notes (text.txt line 370) make the same overclaim, so attribution to notes is accurate but the statement needs the qualifier. Same issue in Q5 item 2 (u3-long). | "Stability is kept when the quantized LSFs stay ordered and inside (0, pi); the 3.7 safeguard enforces this."

u3-lsfquant | MED | Q7 item 10: "the notes' list of GSM as an LSF codec is wrong." (versus the 3.7 box: "true only for the later GSM codecs") | Two parts contradict. Class notes (text.txt lines 65 and 433) list GSM among LSF codecs. That is imprecise for GSM full rate (LARs, per the fact sheet) but correct for GSM-EFR / AMR. Q7 states it flatly as wrong. | "The notes' GSM mention is imprecise: GSM full rate uses LARs (36 of 260 bits per 20 ms); the GSM-EFR / AMR family uses LSFs."

u3-lsfquant | MED | (no Applications bullet in 3.7; scope asks for "applications (notes: GSM, AMR, G.729)" and "subframe interpolation") | Missing sub-topic. Notes (text.txt lines 431-441) list LSF applications: speech coding (GSM, AMR, G.729), synthesis, voice conversion, speaker recognition. The 3.7 interpolation bullet also covers frames only, not subframes. | "Add an 'Applications of LSF' bullet from notes lines 431-441 (GSM, AMR, G.729; synthesis; voice conversion; speaker recognition) and note the subframe-level interpolation of G.729."

u3-lpc2lsf / u3-lsf | MED | Table under 3.5: "Feature | LPC coefficients a_k | LSFs" | Scope asks for an "LSF vs RC/LAR table (notes)". The file has only LPC vs LSF. The notes give LPC vs LSF (text.txt lines 445-465) and no LSF vs RC/LAR table, so the scope's "(notes)" attribution is itself unsupported. | "Add an LSF vs RC/LAR comparison (stability, sensitivity, perceptual relevance, interpolation, complexity), marked as the file's own summary, or fix the ENDSEM.md scope line."

u3-sd | MED | Scope (ENDSEM.md 3.2) names "log-likelihood ratio" and "weighted Euclidean LSF distance" as notes measures; the file has LSD, Itakura-Saito, cepstral, envelope. | The file matches the notes. Class-note PNGs p03 and p04 list exactly four metrics: LSD, Itakura-Saito, cepstral, spectral envelope distance. No LLR anywhere in the notes. Weighted LSF distance appears only in 3.7. So the defect is in the ENDSEM.md scope, not in the file. | "Keep the file's four measures. Correct ENDSEM.md 3.2 (or add LLR and weighted LSF distance from a labelled non-notes source)."

u3-codec | MED | Fig 3.17 caption "LPC encoder block flow" with draw text "9 boxes top to bottom ... Levinson-Durbin, pitch and voicing, gain, quantize and pack" | The text lists 8 encoder steps, including step 5 "Convert the coefficients to a safer form (RC, LAR or LSF)". The figure has no conversion box. | "Add a 'Convert to RC / LAR / LSF' box between Levinson-Durbin and pitch/voicing, and update the box count in the draw note."

u3-lpcquant | LOW | Mnemonic: "Unbounded, Unstable, Uncorrelated" | Body text says "Sensitive", not "Uncorrelated". | "Unbounded, Unstable, Sensitive."

u3-lpcquant | LOW | "Dividing bits per frame by the number of frames per frame length is what gives the answer" | Garbled. The rate is bits per frame divided by frame length in seconds. | "Rate = bits per frame / frame length in seconds (54 / 0.0225 s = 2400 bps)."

u3-lpcquant | LOW | Fig 3.1 tree (direct, RC, LAR, LSF) | Scope asks the representations tree to include "arcsine RC". It is only mentioned in 3.3. | "Add an 'Arcsine RC' leaf (marked textbook, not notes)."

u3-sd | LOW | "This one frame is transparent." | Transparency is defined on the average SD and the outlier fraction (as the file's own box says), not on one frame. | "This frame's SD (0.27 dB) is far below 1 dB; transparency is judged on the average over frames."

u3-sd | LOW | Fig 3.3 caption "differ by only 0.15 to 0.52 dB at the five points" | Smallest absolute difference is at pi: |-0.1418| = 0.14 dB. | "0.14 to 0.52 dB."

u3-rclar | LOW | "the notes also claim a more linear link with perceived quality, which I have not verified." | First person in a study note; reads as the author's own check. | "The notes also claim a more linear link with perceived quality; not checked here."

u3-rclar | LOW | Scope asks "computed k -> LAR table" | Done as a two-line worked example, not a table. | "Add a small k -> g table (k1 = 0.6 -> 0.6021; k2 = -0.25 -> -0.2218)."

u3-lsfquant | LOW | Worked example heading "G.729 18-bit LSP quantizer (standard LPC-10 numbers)" | G.729 is not LPC-10. | "(G.729 numbers)."

u3-voicing | LOW | "Prediction gain G_p = 6.06 dB (Unit II)" and "G_p = 0.32 dB (Unit II)" | Values are first-order (p = 1) in Unit II. Verified: Frame A sigma_e^2 = 20.81/7 = 2.97, G_p = 6.06 dB at p = 1; Frame B G_p = 0.317 dB at p = 1. At p = 2 they would be 7.92 and 0.33 dB, so the order matters and is not stated. | "... G_p = 6.06 dB (order p = 1, as Unit II)."

u3-short | LOW | Q18: "In a 20 ms frame (160 samples) there are 3 pulses." | Count depends on where the first pulse falls (T = 64): 2 or 3 pulses in 160 samples. | "2 or 3 pulses, depending on the first pulse position."

u3-short | LOW | 3.12 has 28 Q/A pairs | Writer contract says 10-14 per group. Fine if this is groups A and B merged; otherwise trim. | "Confirm the merge, or trim to contract size."

## Class-note "Common mistake" boxes (the ones that say the notes are wrong)

- u3-lsf box (P(z) exponent p): CORRECT. Notes write P = A + z^-p A(z^-1) (text.txt lines 385-386). Recomputed: exponent p gives P roots 0.6 +/- 0.8j, angle 0.9273 rad (1180.7 Hz); Q gives only the trivial roots +/-1. The correct exponent is p+1 (gives 0.7227 rad, pi/2).
- u3-lsfquant "Be precise" box (GSM and LSF): box's technical claim CORRECT (GSM 06.10 quantizes LARs, 36 of 260 bits). The notes do list GSM as an LSF codec (text.txt line 433). The box's qualifier is fair; the contradicting wording in Q7 is the MED finding above.
- u3-codec sign-convention note (notes write S(z) = G/(1 + sum a_k z^-k), text.txt line 953): CORRECT as a convention difference, not an error. Not flagged.
- u3-lpcmodel sign-convention note (A = 1 + sum): CORRECT, not flagged.
- Other "Common mistake" boxes (3.1, 3.2, 3.3, 3.4, 3.6, 3.10, 3.11) are student-error warnings, not claims that the notes are wrong. Checked their numbers: 3.4 (1.58 bits; 4.12 vs 2.53) correct; 3.6 (0.9273 rad, p+2 count) correct; 3.11 (Levinson stability only before quantization) correct; 3.3 (LAR is not log k) correct; 3.2 (squaring before averaging) correct; 3.10 (high ZCR = noise) correct.

## Numerical redo (all worked numericals; script check_all.py)

- 3.1 scalar quantization: 0.7321/0.1 = 7.321 -> index 7, 0.7, error 0.0321. OK.
- 3.1 / 3.3 / 3.9 bit rates: 36/0.020 = 1800 bps; 54/0.0225 = 2400 bps; 260/0.020 = 13000 bps; G.729 18/0.010 = 1800 bps; 2400/64000 = 3.75%. OK.
- 3.2 SD: S(0) = 3.7283 / 3.3058; dB 5.7151 / 5.1927; diffs 0.5223, 0.1511, -0.1857, -0.1570, -0.1418; sum of squares 0.3749; SD = 0.2738 dB. OK. Fig 3.3 polyline values at pi/4, pi/2, pi match these diffs.
- 3.3 RC/LAR: Levinson R = [5,3,1] -> k1 = 0.6, k2 = -0.25, a = (0.75, -0.25), E2 = 3.0. g1 = 0.6021, g2 = -0.2218; inverses 0.6, -0.25. dg/dk = 0.8686, 1.1581, 4.5715, 43.648 (numeric derivative agrees). Delta k for dg = 0.1: 0.1151 (k=0) and 0.0219 (k=0.9), ratio 5.26. Tube k from areas 100,60,80,40 = 0.25, -0.143, 0.333. Fig 3.6 polyline points at k = -0.95, -0.5, 0.5, 0.9, 0.95 match g = log10((1+k)/(1-k)). OK.
- 3.4 bit allocation: G = 13.5^(1/4) = 1.9168; real bits 4.1156, 3.3231, 2.5306, 2.0306 (sum 12.0000); floors 4,3,2,2 (sum 11); largest remainder (parameter 3, 0.5306) -> (4,3,3,2) total 12. OK.
- 3.5 / 3.6 LSF: P, Q with p+1 verified (P(-1) = 0, Q(1) = 0); roots P' = 0.75 +/- j0.6614, Q' = +/-j; omega = 0.7227 rad (920.2 Hz) and pi/2 (2000 Hz); back-conversion (P+Q)/2 = 1 - 0.75z^-1 + 0.25z^-2. Interlacing Q, P, Q, P. OK.
- 3.7 safeguard: clip [0.05, 3.0916] -> sort -> (0.69, 0.74, 1.60, 3.0916), min gap 0.05. OK.
- 3.8 gain / impulse response: E2 = 5 - 0.75(3) + 0.25 = 3.0; G = 1.732; h = 1.732, 1.299, 0.541, 0.081, -0.074 (exact -0.0744), OK. Pole radius wrong: see HIGH.
- 3.8 pitch: T = 8000/125 = 64 samples = 8 ms. OK.
- 3.10 voicing: Frame A x = [2,4,6,5,3,1,-1,-2]: E = 96, Z = 0.125 (1 sign change), R(1) = 81, R(1)/R(0) = 0.844, G_p = 6.06 dB (p = 1). Frame B x = [-2,-1,1,-2,3,1,2,-1]: E = 25, Z = 0.5 (4 changes), R(1) = -4, R(1)/R(0) = -0.16, G_p = 0.32 dB (p = 1). Both match Unit II. OK.
- 3.11 first-order all-pole: 0.99^10 = 0.9044, 0.99^100 = 0.366, 0.99^200 = 0.134; 1.01^10 = 1.1046, 1.01^100 = 2.705, 1.01^200 = 7.316. OK.
- Sign convention A(z) = 1 - sum a_k z^-k used throughout, as instructed. Not flagged.

## Scope coverage (ENDSEM.md, speech-u3-A and -B)

Present: 3.1 all items; 3.2 SD, example, transparency, LSD / IS / cepstral / envelope table, figure; 3.3 tube, dg/dk, LAR inverse, arcsine, GSM 36-bit; 3.4 formula, 4-parameter example, LPC-10; 3.5 P/Q, properties, unit-circle SVG, back-conversion; 3.6 steps, flowchart, order-2 example; 3.8 model, gain, impulse response; 3.9 encoder/decoder lists and figures, LPC-10 rate; 3.10 features, decision SVG, two-frame example, error sounds; 3.11 all limitations, remedy table, figure.
Missing or thin: see MED findings (3.7 applications, 3.5 LSF vs RC/LAR table, 3.2 two named measures, 3.9 conversion box).
