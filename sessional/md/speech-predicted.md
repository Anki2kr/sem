BCG-307-V · BCA SEMESTER V

# Speech and Audio Processing

Predicted questions · end-semester · 75 marks = 10 × 1.5 + 4 × 15 · Full notes: speech-full-notes.html

## Predicted questions End-semester · 15-mark answers

Paper: Q1 = 10 × 1.5 marks over the whole syllabus, then any 4 of 6 questions × 15 marks. Each answer below is written to the 15-mark length and says what to keep when a smaller part is asked.

### Why these questions

Evidence ledger and topic frequency analysis based on the JC Bose University end-semester examination papers.

| Examination Paper | Paper Code | Slot / Syllabus Status | Evidence Tier |
|---|---|---|---|
| Dec 2025 BCA (General) V Sem · Speech and Audio Processing | EEU-322-V / BCA-23-309 (Paper ID 311505) | Exact current syllabus match (3 h, 75 marks, Part A 10 × 1.5, Part B 4 of 6 × 15 as 7.5 + 7.5 pairs) | GOLD |

**Topic frequency in past papers:**

| Topic Name | Syllabus Unit | Appearances | Tier |
|---|---|---|---|
| Waveform vs parametric vs hybrid speech coders | Unit I | 2 (Part A & Part B Q2a) | Very likely |
| Human auditory system (parts, pathway, diagram) | Unit I | 2 (Part A & Part B Q2b) | Very likely |
| Speech codec requirements (quality, delay, robustness, G.711) | Unit I | 2 (Part A & Part B) | Very likely |
| Pitch and pitch period estimation (autocorrelation, AMDF) | Unit I | 1 (Part B Q3a) | Very likely |
| Non-stationary signal & short-time frame LP analysis (windowing, prediction gain) | Unit II | 2 (Part A & Part B Q3b) | Very likely |
| Levinson-Durbin algorithm, reflection coefficients & filter stability | Unit II | 1 (Part B Q4a) | Very likely |
| Logarithmic quantizer (μ-law, A-law) & uniform quantizer SQNR | Unit II | 2 (Part A & Part B Q4b) | Very likely |
| Line spectral frequencies (meaning, LPC to LSF conversion, properties) | Unit III | 2 (Part A & Part B Q5a) | Very likely |
| Limitations of the LPC model of speech production & coder remedies | Unit III | 1 (Part B Q5b) | Very likely |
| Simplified LPC encoder / decoder & speech production model | Unit III | 2 (Part A & Part B Q6a) | Very likely |
| Zero-input (ZI) and zero-state (ZS) decomposition in CELP codebook search | Unit IV | 1 (Part B Q6b) | Very likely |
| Low-Delay CELP (LD-CELP) vs conventional CELP & backward adaptation | Unit IV | 1 (Part B Q7a) | Very likely |
| CELP decoder components & analysis-by-synthesis working | Unit IV | 2 (Part A & Part B Q7b) | Very likely |
| Moving average (MA) prediction & AR vs MA vs ARMA models | Unit II | 1 (Part A) | Likely |
| Vocal tract filter transfer function & all-pole resonators | Unit I | 1 (Part A) | Likely |

**"Appearances" here counts places inside that one paper (Part A and Part B), not separate papers.** Only one Speech and Audio Processing paper exists anywhere: the university archive (searched in full, 28 Nov 2026) has it only for Dec 2025, the first year of this subject. The archive's "Speech and Natural Language Processing" papers (B.Tech 7th sem) are a different subject (grammars, parsing, HMM) with no overlap, so they are not used.

**Related papers used for Unit II.** Communication and signal-processing papers from the same archive share some of your Unit II topics. Only those questions are counted:

| Paper | What overlaps your syllabus |
|---|---|
| B.Tech (ECE) Analog and Digital Communication, EC401, May 2025 | PCM SQNR numerical with a 7-bit uniform quantizer (Q4, 15); DPCM transmitter and receiver, DPCM vs PCM (Q3(b), 10); delta modulation block diagram (A(c)); sampling theorem (A(h)) |
| Same paper, May 2024 and May 2023 | Advantages of delta modulation over PCM (2024 A(b)); PCM, its sampling rate and SQNR (2024, 5); compare PAM, DM, PCM and DPCM (2023 Q4, 15) |
| B.Tech (EEIOT) Principles of Communication System, EEN-401, May 2025 and May 2024 | A-law and μ-law companding (2025 Q7(iii)); delta modulation and adaptive DM (2025 Q6(a), 8); PCM numerical, 512 levels (2025 Q5(c)); granular noise, companding, standard sampling rate for speech (2024 A(a, b, c)); PCM vs DPCM vs DM (2024 Q4, 15) |
| B.Tech (ENC) Analog Communication, ECU-205-V, Dec 2025 | What is companding and why we need it (Q6(c)); "quantization is a necessary evil" (A(h)); noise in DM and why adaptive DM (A(i, j)) |
| M.Tech (ECE) Advanced Digital Signal Processing, MEC-202, May 2025 and May 2024 | Forward linear prediction (2025 Q5(b), 7.5; derive the filter, 2024 Q4(a), 15); ARMA model (2025 A(g)); PSD, periodogram, parametric vs non-parametric spectrum estimation (2024 Q5, A(j); 2025 Q6(b)); DSP in speech coding (2024 Q7(b); 2025 Q7) |

What this changes: Q6 (logarithmic quantizer) gains two worked PCM numericals; Q14 (adaptive and differential quantizers) moves from "Syllabus gap" to "Likely" and now covers delta modulation, adaptive DM, and granular and slope-overload noise; Q13 and Q16 cite the DSP questions.

> **Evidence strength:** one paper with your exact code (Dec 2025, EEU-322-V / BCA-23-309, paper 311505), with every Part B question split 7.5 + 7.5 and three halves per unit. That paper tells you the shape of the exam well and the exact questions poorly: the twelve halves it asked are a sample of the syllabus, not a list. Study every syllabus line. The related papers support only Unit II.

### Predicted paper

Complete predicted end-semester theory question paper for Speech and Audio Processing (Dec 2026 examination, 3 hours, 75 marks).

> **Why this shape:** the official scheme asks the examiner for "one and half questions from each Unit" in Part B. The Dec 2025 paper did exactly that: every Part B question was split 7.5 + 7.5, and the twelve halves went three to a unit, in syllabus order. This paper keeps that shape: Unit I in Q2 and Q3(a), Unit II in Q3(b) and Q4, Unit III in Q5 and Q6(a), Unit IV in Q6(b) and Q7.

**Part A (Compulsory · 10 × 1.5 marks = 15 marks · answer in 3–5 lines):**

1. (a) Name the three major anatomical divisions of the human auditory system and their primary functions.
2. (b) State the four core performance requirements of speech codecs.
3. (c) What is G.711 and what bit rate and sampling rate does it use?
4. (d) Define a non-stationary signal and give an example from speech.
5. (e) What is the primary role of a quantizer in a digital speech transmission system?
6. (f) What does moving average (MA) prediction do, and how does it differ from autoregressive (AR) prediction?
7. (g) What is the physical and mathematical meaning of Line Spectral Frequencies (LSFs)?
8. (h) Define the vocal tract filter and give its transfer function in the source-filter model.
9. (i) What condition on reflection coefficients guarantees the stability of an all-pole synthesis filter?
10. (j) What is meant by analysis-by-synthesis in speech coding?

**Part B (Attempt any 4 of 6 questions × 15 marks = 60 marks):**

- **Q2.** (a) Differentiate waveform, parametric, and hybrid speech coders with standard examples (7.5 marks). (b) Draw a neatly labelled diagram of the human auditory system and explain how hearing works (7.5 marks) → Q1, Q2
- **Q3.** (a) What are pitch and pitch period? Explain autocorrelation and AMDF methods of pitch estimation with a numerical example (7.5 marks). (b) Why is speech non-stationary? Explain short-time LP frame analysis, windowing, and prediction gain (7.5 marks) → Q3, Q4
- **Q4.** (a) Describe the Levinson-Durbin algorithm step by step, its applications, and solve for order $p=2$ (7.5 marks). (b) Explain logarithmic companding (μ-law and A-law), its key benefits, and uniform quantizer SQNR (7.5 marks) → Q5, Q6
- **Q5.** (a) Explain LPC to LSF conversion step by step with a worked order-2 example and properties of LSFs (7.5 marks). (b) What are the limitations of the LPC model of speech production, and how do later coders overcome them? (7.5 marks) → Q7, Q8
- **Q6.** (a) Draw a simplified block diagram of an LPC encoder and decoder, and explain the speech production model (7.5 marks). (b) What is the purpose of decomposing the total filter response into zero-input (ZI) and zero-state (ZS) responses in CELP codebook search? (7.5 marks) → Q9, Q10
- **Q7.** (a) How does Low-Delay CELP (LD-CELP) differ from conventional CELP, and how does backward adaptation work? (7.5 marks). (b) Describe the main components and working of a CELP decoder using analysis-by-synthesis (7.5 marks) → Q11, Q12

### Cue sheet — every answer in one screen

Revise from this first: each line is the skeleton of that answer — the recall points, the figure to draw, and the mnemonic. Expand it into sentences in the exam.

- **Q1. Differentiate waveform, parametric and hybrid speech coders; general structure of a speech coder; requirements of speech codecs (quality, delay, robustness); G.711 as an example standard.**: Speech coder = Encoder (Analysis + Quantization) + Channel + Decoder (Synthesis). Waveform (PCM G.711 @ 64 kbps, MOS 4.3) preserves shape; Parametric (LPC-10 @ 2.4 kbps) sends model parameters; Hybrid (CELP G.729 @ 8 kbps) blends both. Core requirements: BQCD (Bit rate, Quality, Complexity, Delay ≤ 150 ms per ITU-T G.114). · **Draw:** Fig 1.4 · Fig 1.5 · Fig 1.6 · **Mnemonic** Coders **W-P-H**: **W**aveform (high rate, true shape), **P**arametric (low rate, synthetic model), **H**ybrid (medium rate, toll quality). Requirements **BQCD**: **B**it rate, **Q**uality, **C**omplexity, **D**elay.

- **Q2. Draw a neatly labelled diagram of the human auditory system and explain its parts; speech production and the vocal tract filter.**: Outer ear collects sound, Middle ear ossicles (MIS) amplify vibrations, Inner ear cochlea performs tonotopic spectral analysis along the basilar membrane (high freq at base, low at apex). Speech production = glottal excitation $\times$ all-pole vocal tract filter $H(z) = G/A(z)$. Auditory range = 20 Hz–20 kHz; telephone band = 300–3400 Hz. · **Draw:** Fig 1.3 · Fig 1.13 · Fig 1.2 · **Mnemonic** Ossicles in order **MIS**: **M**alleus → **I**ncus → **S**tapes. Pathway **CSLIMA**: **C**ochlear → **S**uperior olivary → **L**ateral lemniscus → **I**nferior colliculus → **M**edial geniculate → **A**uditory cortex. Stages **CFA**: **C**onceptualize → **F**ormulate → **A**rticulate.

- **Q3. What are pitch and pitch period? Common methods of pitch period estimation (autocorrelation, AMDF) with example.**: Pitch period $T_0 = 1/F_0$ (males 80–160 Hz, females 150–300 Hz). Autocorrelation $R(k) = \sum x[n]x[n+k]$ finds secondary peak at $k = P_0$; AMDF $\frac{1}{N}\sum |x[n]-x[n+k]|$ finds dips without multipliers. SIFT filters out formants; Cepstrum separates source from filter in the quefrency domain. · **Draw:** Fig 1.7 · Fig 1.17 · Fig 1.18 · **Mnemonic** Methods **ACSW**: **A**utocorrelation, **C**epstrum, **S**IFT, **W**avelet. Procedure **PFDP**: **P**re-processing, **F**raming + Windowing, **D**etection, **P**ost-processing.

- **Q4. What is a non-stationary signal? Challenges with standard LPC for non-stationary signals; frame-based analysis with windowing and overlap; prediction gain.**: Speech is non-stationary → analyze in 20–30 ms quasi-stationary frames with Hamming windowing and 50% overlap: $x_m[n] = x[n]w[n-mL]$. Produces dynamic $a_k(m)$. Prediction gain $G_p = 10\log_{10}(\sigma_x^2/\sigma_e^2)$ dB (voiced $\approx 6$ –12 dB, unvoiced $\approx 0$ –3 dB); SPG is the multi-frame average. · **Draw:** Fig 2.2 · Fig 2.12 · **Mnemonic** "Frame-Window-Analyze-Track": **F**rame (20–30 ms), **W**indow (Hamming), **A**nalyze ($R(k)$ & Levinson), **T**rack ($a_k(m)$ & $G_p$). Gain formula: "Original over Error in dB".

- **Q5. Levinson-Durbin algorithm: steps, worked numerical, reflection coefficients and stability, applications.**: Levinson-Durbin solves Yule-Walker equations in $O(p^2)$ operations by exploiting Toeplitz symmetry. Computes $k_m$, updates $a_j^{(m)} = a_j^{(m-1)} - k_m a_{m-j}^{(m-1)}$, and updates error $E_m = (1-k_m^2)E_{m-1}$. Filter is stable $\iff |k_m| \lt 1$ for all $m$. Used across LPC, CELP, and speech synthesis. · **Draw:** Fig 2.3 · Fig 2.11 · **Mnemonic** "R → E → K → a → E": $R(0\dots p)$ → Init $E_0$ → Reflection $k_m$ → Coefficients $a_j^{(m)}$ → Energy update $E_m$. Stability: "k strictly between minus one and one".

- **Q6. Explain a logarithmic quantizer (μ-law, A-law) with its key benefits over other quantizers; role of a quantizer; uniform quantizer and SQNR.**: Quantization maps continuous amplitudes to discrete levels, adding noise $\sigma_q^2 = \Delta^2/12$. Uniform quantizers obey the 6 dB/bit rule ($SQNR \approx 6.02B + 1.76$). Logarithmic quantizers (μ-law $\mu=255$, A-law $A=87.6$) compress dynamic range, keeping SQNR flat over 40 dB and matching 12-bit uniform quality with only 8 bits (64 kbps G.711). · **Draw:** Fig 2.5 · Fig 2.6 · **Mnemonic** "CQE": **C**ompress → **Q**uantize uniformly → **E**xpand. Rule: "6 dB per bit" ($6.02B + 1.76$). Parameters: $\mu = 255$ (US/Japan), $A = 87.6$ (Europe).

- **Q7. Meaning of LSFs; explain LPC to LSF conversion with a worked example; properties of LSFs.**: LSFs are angles $\omega_i \in (0, \pi)$ of unit-circle roots of $P(z) = A(z) + z^{-(p+1)}A(z^{-1})$ and $Q(z) = A(z) - z^{-(p+1)}A(z^{-1})$. Roots interlace ($Q, P, Q, P$). Filter is stable $\iff 0 \lt \omega_1 \lt \dots \lt \omega_p \lt \pi$. Close LSFs indicate formants; local sensitivity prevents global distortion. Example: $\omega_1 = 0.7227$ rad (920 Hz), $\omega_2 = \pi/2$ (2000 Hz). · **Draw:** Fig 3.10 · Fig 3.11 · Fig 3.12 · **Mnemonic** "Q-P-Q-P from 0 to $\pi$ ": roots alternate starting with Q at 0 and ending with P at $\pi$. Conversion steps: "Build, Strip, Root, Angle, Sort, Hertz".

- **Q8. What are the limitations of the LPC model? How later coders overcome them.**: LPC fails because of all-pole modeling (misses nasal zeros), binary pulse/noise excitation (robotic buzz), MSE optimization (not perceptual), and quantization instability. Modern codecs fix these: CELP uses dual codebooks (adaptive + fixed), perceptual weighting $W(z) = A(z)/A(z/\gamma)$ hides noise under formants, and LSFs guarantee stability. · **Draw:** Fig 3.21 · Fig 4.1 · **Mnemonic** Limitations **MEAP**: **M**odel (all-pole, linear), **E**xcitation (binary switch, buzz/hiss), **A**nalysis (stationarity, noise), **P**erception (MSE, quantization instability). Remedies: "CELP replaces switch, LSF preserves stability, Weighting hides noise".

- **Q9. Draw a simplified diagram of an LPC encoder (and decoder) and explain each block; LPC model of speech production; voicing detection.**: LPC model: $x[n] = \sum a_k x[n-k] + G u[n]$. Encoder extracts $a_k$, $G$, $T$, and V/UV flag using pre-emphasis, framing, autocorrelation, and Levinson-Durbin; decoder excites $1/A(z)$ with pitch pulses or white noise. Voiced speech exhibits low ZCR, high energy, and strong peak at lag $T$; unvoiced has high ZCR and noise-like ACF. · **Draw:** Fig 3.15 · Fig 3.17 · Fig 3.18 · Fig 3.20 · **Mnemonic** Encoder steps **PFALCPGP**: **P**re-emphasis, **F**raming, **A**utocorrelation, **L**evinson-Durbin, **C**oefficient conversion, **P**itch/voicing, **G**ain, **P**acking. Voicing features **ZEAR**: **Z**CR, **E**nergy, **A**utocorrelation, **R**eflection $R(1)/R(0)$.

- **Q10. Purpose of decomposing the total response into zero-input (ZI) and zero-state (ZS) responses in CELP codebook search; state-save method.**: Superposition decomposes filter response: $y = y_{ZIR} + y_{ZSR}$. ZIR depends only on historical memory (computed once); target becomes $x' = x - y_{ZIR}$; each candidate evaluates $y_{ZSR} = H c_k$ with optimal gain $g = x'^T y / y^T y$. State-save saves $s_0$, restores for each candidate, and advances state only for the winner. · **Draw:** Fig 4.12 · Fig 4.11 · **Mnemonic** "ZIR = Once, ZSR = Each": ZIR from memory is computed once per subframe; ZSR ($H c_k$) is evaluated for each candidate. State-Save: **SRCA** (Save state, Restore per candidate, Compare error, Advance with winner).

- **Q11. How does low-delay CELP differ from conventional CELP? Backward adaptation; ITU-T G.728.**: LD-CELP (G.728 @ 16 kbps) achieves 0.625 ms algorithmic delay using 5-sample vectors, backward 50th-order LPC filter (updated every 2.5 ms from past decoded speech), and backward 10th-order log-gain predictor; transmits only a 10-bit index (7 shape + 3 gain) per vector; zero look-ahead, no side information. · **Draw:** Fig 4.16 · Fig 4.17 · Fig 4.18 · Fig 4.23 · **Mnemonic** LD-CELP core pillars **SBN**: **S**hort vectors (5 samples), **B**ackward adaptation (LPC & gain), **N**o look-ahead. Delay breakdown **FLPT**: **F**rame buffering, **L**ook-ahead, **P**rocessing, **T**ransmission.

- **Q12. Main components of the CELP decoder and how CELP decoding works; CELP encoder and analysis-by-synthesis; perceptual weighting.**: Decoder rebuilds $u[n] = \beta u[n-T] + g c_k[n]$, synthesizes speech via $1/A(z)$, applies postfilters (short-term, long-term, tilt); never searches. Encoder uses Analysis-by-Synthesis: filters candidates, weights error with $W(z) = A(z)/A(z/\gamma)$ to hide noise under formants, transmits best indices and gains. · **Draw:** Fig 4.7 · Fig 4.8 · Fig 4.4 · **Mnemonic** Decoder operations **LSFP**: **L**ookup codevectors, **S**cale by gains, **F**ilter through $1/A(z)$, **P**olish with postfilter. Analysis-by-Synthesis **TSWP**: **T**ry candidate, **S**ynthesize, **W**eigh error, **P**ick minimum.

- **Q13. Basic linear prediction and the normal equations; long-term and short-term prediction; what moving average prediction does.**: LP estimates $\hat{x}[n] = \sum a_k x[n-k]$; MSE minimization yields normal equations $\sum a_k R(i-k) = R(i)$. Short-term LP ($p \approx 10$) models formants; long-term LP models pitch periodicity $T$; gains add in dB ($G_{total} = G_{short} + G_{long}$). MA prediction uses past errors $\sum b_k e[n-k]$, has finite impulse response (FIR), is unconditionally stable, and models spectral zeros. · **Draw:** Fig 2.1 · Fig 2.4 · Fig 2.15 · Fig 2.16 · **Mnemonic** "AR = Output feedback (Poles/Peaks); MA = Error feedforward (Zeros/Dips)". Prediction stages: "Short-term = Formants; Long-term = Pitch".

- **Q14. Adaptive and differential quantizers; vector quantization, LBG codebook design and codebook types.**: AQF transmits explicit step size; AQB estimates step size from past codes without side info; DPCM quantizes difference $e[n] = x[n] - \hat{x}[n]$ with predictor in feedback loop; VQ blocks samples into vectors, achieving lower distortion via LBG codebook design (partition, centroid update, convergence check). · **Draw:** Fig 2.7 · Fig 2.8 · Fig 2.9 · Fig 2.10 · **Mnemonic** LBG iterative design **PIC**: **P**artition (Voronoi nearest-neighbor), **I**terate (Centroid update), **C**heck convergence ($\epsilon$). DPCM principle: "Difference in, Reconstructed out".

- **Q15. Spectral distortion measures; quantization of reflection coefficients and log area ratios; bit allocation; LSF quantization.**: Transparent quantization: average $SD \le 1$ dB, $<2\%$ between 2-4 dB, 0% $>4$ dB; LAR $g = \log_{10}\frac{1+k}{1-k}$ provides fine quantization near $|k|=1$; optimal bit allocation $b_i = \bar{b} + \frac{1}{2}\log_2(\sigma_i^2/G)$; LSF quantization guarantees stability by enforcing $0 \lt \omega_1 \lt \dots \lt \omega_p \lt \pi$ with minimum spacing gap $g$. · **Draw:** Fig 3.3 · Fig 3.6 · Fig 3.7 · Fig 3.14 · **Mnemonic** Distortion measures **LICE**: **L**SD, **I**takura-Saito, **C**epstral distance, **E**nvelope distance. LSF safeguard **CSG**: **C**lip to range, **S**ort ascending, **G**ap minimum spacing. Bit allocation **EPEB**: **E**nergy, **P**erception, **E**rror sensitivity, **B**andwidth.

- **Q16. Adaptive codebook and its search; algebraic CELP; ITU-T G.726, G.728 and G.729 comparison; all-pole/all-zero filters and PSD.**: ACB models pitch from past excitation buffer $u[n-T]$ with periodic extension for $T \lt N$; ACELP builds sparse excitation (4 pulses of $\pm 1$ on 4 tracks = 17 bits per 5 ms in G.729) without stored tables; Standards: G.711 (64 kbps, PCM), G.726 (32 kbps, ADPCM), G.728 (16 kbps, LD-CELP, 0.625 ms delay), G.729 (8 kbps, CS-ACELP, 15 ms delay); All-pole IIR models formants (stable if $|z| \lt 1$); All-zero FIR models nasal zeros (always stable); PSD = Fourier transform of autocorrelation. · **Draw:** Fig 4.13 · Fig 4.19 · Fig 1.8 · Fig 1.10 · **Mnemonic** International standards bit rate staircase: **64 → 32 → 16 → 8** (G.711 PCM → G.726 ADPCM → G.728 LD-CELP → G.729 ACELP). ACELP: "4 pulses, 4 tracks, 4 signs, 17 bits". Convolution: **FSMS** (Flip, Shift, Multiply, Sum).

### Q1. Differentiate waveform, parametric and hybrid speech coders; general structure of a speech coder; requirements of speech codecs (quality, delay, robustness); G.711 as an example standard.

Unit I · 15 marks · Very likely · Dec 2025 Gold paper Part B Q2(a) and Part A; core syllabus topic on speech coder classification, architecture, and design constraints.

> **Definition:** A **speech coder** consists of an **encoder** that analyzes and quantizes digital speech parameters into a compact bitstream, and a **decoder** that synthesizes reconstructed speech from the received bitstream. Speech codecs are classified into three architectural families: **waveform coders** (preserves exact sample-by-sample shape), **parametric coders / vocoders** (extracts speech production model parameters without matching shape), and **hybrid coders** (combines linear prediction synthesis with analysis-by-synthesis codebook matching).

**Fig 1.4 · General Architecture of a Speech Encoder and Decoder System**

Diagram labels: ENCODER | Filter/Sample | Analysis | Quantize | Bitstream Channel | DECODER | Decode | Synthesis | Output Speech

Draw it: top pipeline for Encoder (Filter/Sample → Analysis → Quantize), channel box in middle, bottom pipeline for Decoder (Decode → Synthesis → Output).

**Fig 1.5 · Classification Hierarchy of Speech Coding Techniques**

Diagram labels: Speech Coding Classification | Waveform Coders | PCM (64 kbps) | DPCM / ADPCM (32 kbps) | Parametric Coders | LPC-10 (2.4 kbps) | Mel-Vocoders | Hybrid Coders | CELP (4.8 - 16 kbps) | MELP / EFR

Draw it: root node splitting into Waveform Coders, Parametric Coders, and Hybrid Coders with key examples under each.

- **General Structure — Encoder Stages**: Digital speech input undergoes bandpass filtering (300–3400 Hz) and sampling; analysis extracts spectral envelope parameters, pitch period, and voicing state; quantization maps parameters into binary codeword indices for channel transmission.
- **General Structure — Decoder Stages**: Receives binary bitstream; decoding stage reconstructs parametric values; synthesis stage excites the synthesis filter to rebuild speech and outputs analog audio.
- **Waveform Coders**: Strives to preserve the exact time-domain signal shape sample-by-sample without assuming any speech production model; treats speech and background noise identically; high bit rates (16 to 64 kbps), excellent speech naturalness (MOS 4.0–4.5), low computational complexity, and very low algorithmic delay (< 1 ms); examples: PCM (G.711 @ 64 kbps), ADPCM (G.726 @ 32 kbps), Sub-band coding (SBC).
- **Parametric Coders (Vocoders)**: Discards exact waveform shape; estimates physiological speech production parameters (vocal tract formants as all-pole LPC coefficients, pitch period $T_0$, voicing decision, gain $G$); very low bit rates (1.2 to 4.8 kbps); synthetic and robotic quality (MOS 2.5–3.2); breakdown in noisy environments; examples: LPC-10 (FS-1015 @ 2.4 kbps), MELP.
- **Hybrid Coders**: Bridges the gap between waveform fidelity and vocoder compression; couples an LPC synthesis filter with an analysis-by-synthesis codebook excitation search; intermediate bit rates (4.8 to 16 kbps), toll quality (MOS 3.8–4.2), high complexity due to codebook searches; dominant in modern mobile and VoIP networks; examples: CELP (FS-1016 @ 4.8 kbps), G.729 (8 kbps), AMR.
- **Core Codec Requirements**: Every speech codec must optimize four competing trade-off dimensions: Bit Rate, Speech Quality, Coding Delay, and Robustness.
- **Quality Evaluation**: Evaluated subjectively using the Mean Opinion Score (MOS, 1 to 5 scale; Toll Quality $\ge 4.0$); evaluated objectively via PESQ, Spectral Distortion (SD in dB), and Signal-to-Noise Ratio (SNR).
- **Coding Delay (ITU-T G.114)**: Total one-way delay consists of algorithmic frame delay (buffering 10–30 ms) plus look-ahead (5 ms), processing computation delay, and transmission delay; total one-way delay $\le 150$ ms is acceptable for interactive conversation; delay $> 400$ ms is unacceptable.
- **Robustness**: Resistance against channel bit errors, packet loss on IP networks, and acoustic background noise; assisted by Voice Activity Detection (VAD) to suppress transmission during silence and Comfort Noise Generation (CNG) at the receiver.
- **G.711 Standard**: ITU-T benchmark standard for 64 kbps Pulse Code Modulation (PCM); samples speech band (300–3400 Hz) at 8 kHz with 8 bits per sample using logarithmic companding (μ-law in North America/Japan, A-law in Europe); establishes toll quality with MOS $\approx 4.3$ and virtually zero delay ($< 0.125$ ms).

**Fig 1.6 · Four Core Trade-off Dimensions of Speech Codecs**

Diagram labels: Bit Rate | Speech Quality | Coding Delay | Robustness

Draw it: a 2x2 card grid showing Bit Rate, Speech Quality, Coding Delay, and Robustness.

| Feature / Dimension | Waveform Coders | Parametric Coders (Vocoders) | Hybrid Coders |
|---|---|---|---|
| **Goal / Mechanism** | Preserve exact time-domain waveform shape | Extract vocal tract and excitation model parameters | LPC filter excited by analysis-by-synthesis codebook |
| **Bit Rate Range** | High (16 kbps – 64 kbps) | Very low (1.2 kbps – 4.8 kbps) | Medium (4.8 kbps – 16 kbps) |
| **Speech Quality (MOS)** | High / Toll (4.0 – 4.5) | Synthetic / Robotic (2.5 – 3.2) | Toll / High (3.8 – 4.2) |
| **Noise Robustness** | High (treats speech and noise alike) | Low (model breaks down in noise) | Moderate (perceptual filtering) |
| **Computational Complexity** | Low | Moderate | High (codebook search) |
| **Algorithmic Delay** | Minimal (< 1 ms) | Moderate (20–30 ms frames) | Moderate (20–35 ms frame + look-ahead) |
| **Standard Examples** | PCM (G.711 @ 64 kbps), ADPCM (G.726) | LPC-10 (FS-1015 @ 2.4 kbps), MELP | CELP (G.729 @ 8 kbps), AMR, AMR-WB |

> **Worked Example: Compression Ratio and Delay Budget Calculation**

> 1. **Compression Ratio vs 64 kbps G.711 PCM:** Reference PCM $= 8000 \text{ samples/s} \times 8 \text{ bits/sample} = 64 \text{ kbps}$.

> Hybrid CELP at 8 kbps: $\text{Ratio} = \dfrac{64}{8} = 8: 1$.

> Vocoder LPC-10 at 2.4 kbps: $\text{Ratio} = \dfrac{64}{2.4} = 26.67: 1$.

> Vocoder at 1.2 kbps: $\text{Ratio} = \dfrac{64}{1.2} = 53.33: 1$.

> 2. **Call Delay Budget (ITU-T G.114 check):** Frame size 20 ms + look-ahead 5 ms gives algorithmic delay $= 25$ ms.

> Add DSP processing 10 ms and network transmission 100 ms: $\text{Total one-way delay} = 25 + 10 + 100 = 135 \text{ ms}$.

> Since $135 \text{ ms} \lt 150 \text{ ms}$, the call falls in the first G.114 band.

> Compression: CELP is 8:1; LPC-10 is 26.67:1. Total delay of 135 ms is acceptable for most users under ITU-T G.114.

> **Mnemonic** Coders **W-P-H**: **W**aveform (high rate, true shape), **P**arametric (low rate, synthetic model), **H**ybrid (medium rate, toll quality). Requirements **BQCD**: **B**it rate, **Q**uality, **C**omplexity, **D**elay.

> **If asked for fewer marks:** 7.5/8 marks = write the comparative table, draw Fig 1.5, explain encoder/decoder blocks with Fig 1.4, and summarize G.711 parameters; 5 marks = give the three coder definitions with Fig 1.5 and the comparison table.

> **Quick recall** Speech coder = Encoder (Analysis + Quantization) + Channel + Decoder (Synthesis). Waveform (PCM G.711 @ 64 kbps, MOS 4.3) preserves shape; Parametric (LPC-10 @ 2.4 kbps) sends model parameters; Hybrid (CELP G.729 @ 8 kbps) blends both. Core requirements: BQCD (Bit rate, Quality, Complexity, Delay ≤ 150 ms per ITU-T G.114).

### Q2. Draw a neatly labelled diagram of the human auditory system and explain its parts; speech production and the vocal tract filter.

Unit I · 15 marks · Very likely · Dec 2025 Gold paper Part B Q2(b) and Part A; core syllabus topic on biological perception and speech production anatomy.

> **Definition:** The **human auditory system** processes acoustic sound pressure waves through three anatomical divisions: the outer ear, middle ear, and inner ear (**cochlea**), decomposing sound into frequency-mapped neural signals along the basilar membrane. In speech production, the **vocal tract filter** is an acoustic resonant cavity (pharynx, oral cavity, and nasal cavity) whose time-varying transfer function $H(z) = G/A(z)$ shapes the glottal excitation into distinct formants.

**Fig 1.3 · Three major divisions of the Human Auditory System**

Diagram labels: Outer Ear | Pinna & Canal | Middle Ear | Eardrum & Ossicles | Inner Ear | Cochlea | Basilar Membrane

Draw it: three consecutive boxes for Outer Ear, Middle Ear (Ossicles), and Inner Ear (Cochlea/Basilar membrane).

**Fig 1.13 · Auditory pathway from the cochlea to the auditory cortex**

Diagram labels: Hair cells (cochlea) | vibration to electrical signal | Auditory nerve | Cochlear nucleus | brainstem | Superior olivary nucleus | compares both ears | Lateral lemniscus | Inferior colliculus | midbrain | Medial geniculate body | thalamus relay | Auditory cortex | temporal lobe: sound gets meaning

Draw it: a vertical chain of 8 boxes joined by down arrows, from Hair cells (cochlea) to Auditory cortex (temporal lobe).

- **Outer Ear Anatomy**: Consists of the pinna (auricle) that gathers acoustic pressure waves and assists vertical localization; ear canal (external auditory meatus) acting as a quarter-wave acoustic resonator; terminates at the eardrum (tympanic membrane) which separates the outer and middle ear and vibrates synchronously with incoming waves.
- **Middle Ear Anatomy**: Air-filled cavity housing three delicate auditory ossicles — malleus (hammer), incus (anvil), and stapes (stirrup); provides acoustic impedance matching between air and fluid in the cochlea, amplifying mechanical sound pressure; Eustachian tube equalizes air pressure across the eardrum.
- **Inner Ear (Cochlea)**: Snail-shaped, fluid-filled spiral cavity containing the organ of Corti and the basilar membrane; performs biological spectral decomposition.
- **Tonotopic Organization**: The basilar membrane maps frequency to spatial location; high frequencies resonate at the narrow, stiff base (near the oval window); low frequencies resonate at the wide, flexible apex. Hair-cell stereocilia bend, triggering electrochemical nerve impulses.
- **Auditory Pathway to the Brain**: Nerve signals travel via the auditory nerve → cochlear nucleus (brainstem) → superior olivary nucleus (bilateral comparison for spatial localization) → lateral lemniscus → inferior colliculus (midbrain) → medial geniculate body (thalamus) → auditory cortex in the temporal lobe.
- **Hearing Bandwidth & Masking**: Human hearing spans 20 Hz to 20,000 Hz (most sensitive 1 kHz to 4 kHz); telephone bandwidth is standardized to 300–3400 Hz (sampled at 8 kHz); auditory masking occurs when a loud sound elevates the hearing threshold, rendering nearby frequencies inaudible (exploited in codecs to hide quantization noise).
- **Speech Production Mechanism**: Lungs expel airflow (acoustic energy source); vocal cords inside the larynx vibrate quasi-periodically to generate voiced sounds (pitch period $T_0$) or remain abducted for turbulent unvoiced sounds.
- **Vocal Tract Resonances (Formants)**: The pharynx, oral cavity, and nasal cavity form an acoustic tube whose shape is altered by articulators (tongue, lips, jaw, velum); resonances create prominent spectral peaks called formants ($F_1, F_2, F_3$), which define vowel identities.
- **Vocal Tract All-Pole Filter**: In speech processing, the vocal tract is modeled as an all-pole linear time-varying digital filter: $H(z) = \frac{G}{A(z)} = \frac{G}{1 - \sum_{k=1}^{p} a_k z^{-k}}$ where poles model the acoustic formant resonances, and $G$ represents the excitation gain.
- **Three Production Stages**: Conceptualization (message intent formed in the brain), Formulation (lexical selection and grammatical structuring), and Articulation (coordinated motor execution of respiratory and vocal tract muscles).

**Fig 1.2 · Source-Filter Block Diagram model of speech production**

Diagram labels: Impulse Train (P) | White Noise (N) | Switch | Gain G | Filter H(z) | s[n]

Draw it: periodic impulse and noise sources feeding a switch, followed by Gain G box, Vocal Tract Filter H(z) box, and speech output s[n].

| Auditory Division | Anatomical Structures | Primary Function |
|---|---|---|
| **Outer Ear** | Pinna, ear canal, tympanic membrane (eardrum) | Captures sound waves, funnels pressure, vibrates eardrum |
| **Middle Ear** | Ossicles (malleus, incus, stapes), Eustachian tube | Mechanical amplification, acoustic impedance matching, pressure balance |
| **Inner Ear** | Cochlea, basilar membrane, hair cells, organ of Corti | Tonotopic frequency decomposition, mechanical-to-electrical signal transduction |
| **Auditory Pathway** | Auditory nerve, brainstem nuclei, auditory cortex | Signal transmission, binaural localization, perception of pitch and meaning |

> **Step-by-Step: The Five Stages of Human Hearing**

> 1. **Acoustic capture:** Sound waves travel down the ear canal and strike the eardrum, causing it to vibrate.

> 2. **Ossicular lever action:** Vibrations pass through the malleus → incus → stapes, amplifying force $\approx 20\times$.

> 3. **Fluid displacement:** Stapes footplate pushes against the oval window, creating fluid pressure waves in the cochlea.

> 4. **Tonotopic hair-cell firing:** Basilar membrane resonates (base = high freq, apex = low freq); hair cells bend and release neurotransmitters.

> 5. **Neural perception:** Electrochemical impulses travel via the auditory nerve to the auditory cortex in the temporal lobe where sounds are recognized.

> Result: Acoustic waves become frequency-analyzed perceptual neural representations.

> **Mnemonic** Ossicles in order **MIS**: **M**alleus → **I**ncus → **S**tapes. Pathway **CSLIMA**: **C**ochlear → **S**uperior olivary → **L**ateral lemniscus → **I**nferior colliculus → **M**edial geniculate → **A**uditory cortex. Stages **CFA**: **C**onceptualize → **F**ormulate → **A**rticulate.

> **If asked for fewer marks:** 7.5/8 marks = draw Fig 1.3, describe outer/middle/inner ear and the 5 steps of hearing, and draw Fig 1.2 for the source-filter model; 5 marks = draw Fig 1.3 and write the three ear divisions with the auditory range and telephone bandwidth.

> **Quick recall** Outer ear collects sound, Middle ear ossicles (MIS) amplify vibrations, Inner ear cochlea performs tonotopic spectral analysis along the basilar membrane (high freq at base, low at apex). Speech production = glottal excitation $\times$ all-pole vocal tract filter $H(z) = G/A(z)$. Auditory range = 20 Hz–20 kHz; telephone band = 300–3400 Hz.

### Q3. What are pitch and pitch period? Common methods of pitch period estimation (autocorrelation, AMDF) with example.

Unit I · 15 marks · Very likely · Dec 2025 Gold paper Part B Q3(a); core syllabus topic on pitch tracking fundamentals and algorithms.

> **Definition:** The **pitch period** $T_0$ is the time duration of one complete cycle of vocal cord vibration during voiced speech, and the **fundamental frequency** is $F_0 = 1/T_0$. Pitch is the subjective auditory sensation corresponding to $F_0$. **Pitch period estimation** (pitch tracking) is the process of determining $T_0$ (or pitch lag $P_0 = T_0 \cdot f_s$ in samples) for successive speech analysis frames.

**Fig 1.7 · Autocorrelation curve R(k) displaying secondary peak at pitch period lag k = P0**

Diagram labels: k=0 (Max) | Secondary Peak at k=4 (Pitch Lag P0) | Pitch Period P0 = 4 samples

Draw it: horizontal lag axis, peak at k=0, decaying curve with a clear secondary peak at pitch period lag P0.

**Fig 1.17 · SIFT and cepstrum pitch-detection pipelines**

Diagram labels: SIFT method | Frame x[n] | windowed | LP analysis | find LPC coeffs | Inverse A(z) | remove formants | Autocorrelate | residual e[n] | Largest peak | lag = T0 | Cepstrum method | FFT | spectrum |X(w)| | log |X(w)| | log magnitude | Inverse FFT | cepstrum c[n] | Peak | quefrency = T0

Draw it: two rows of five boxes with arrows. SIFT: Frame, LP analysis, Inverse A(z), Autocorrelate residual, Largest peak. Cepstrum: Frame, FFT, log, Inverse FFT, Peak.

- **Physiological Origin**: Subglottal lung pressure forces the vocal folds to oscillate open and closed during voiced sounds, producing quasi-periodic acoustic pulses. Unvoiced sounds lack vocal fold oscillation and exhibit no pitch.

**Human Fundamental Frequency ($F_0$) Ranges**:

  - Adult Males: 80 Hz to 160 Hz ($T_0 \approx 6.25 \text{ ms to } 12.5 \text{ ms}$).
  - Adult Females: 150 Hz to 300 Hz ($T_0 \approx 3.33 \text{ ms to } 6.67 \text{ ms}$).
  - Children: 200 Hz to 500 Hz ($T_0 \approx 2.0 \text{ ms to } 5.0 \text{ ms}$).
- **Autocorrelation Function (ACF)**: Computes time-domain self-similarity across time lag $k$: $R(k) = \sum_{n} x[n]\,x[n+k]$ $R(0)$ represents total frame energy. For periodic voiced speech, $R(k)$ exhibits a secondary peak at lag $k = P_0$, yielding pitch period $T_0 = P_0 / f_s$.
- **ACF Weakness**: Vocal tract resonances (formants) superimpose ripples on the autocorrelation curve that can create false secondary peaks larger than the true pitch peak.
- **AMDF Method (Average Magnitude Difference Function)**: Alternative time-domain detector that measures differences rather than multiplications: $\text{AMDF}[k] = \frac{1}{N}\sum_{n} |x[n] - x[n+k]|$ Instead of searching for a peak, AMDF searches for a deep notch/minimum; at true pitch lag $k = P_0$, the difference drops toward zero. It is multiplier-free, making it computationally ideal for mobile DSPs.
- **Cepstrum Method**: Quefrency-domain pitch tracker computed as $c[n] = \mathcal{F}^{-1}\{\log |X(\omega)|\}$. Taking the logarithm separates the slowly varying vocal tract envelope (at low quefrencies) from the rapidly varying glottal pulse train, which produces a sharp spike at quefrency $n = T_0$.
- **SIFT (Simple Inverse Filtering Technique)**: Uses an LP inverse filter $A(z)$ to whiten the speech frame (removing formant peaks), and then autocorrelates the LP residual $e[n]$: $R_e(k) = \sum e[n]e[n+k]$. The largest peak yields an unambiguous pitch period.
- **Four-Step Pitch Detection Procedure**: Pre-processing (low-pass filtering to 1 kHz and digitization) → Framing and windowing (20–30 ms frames with 50% overlap: $x_m[n] = x[n]w[n-mL]$) → Pitch Detection (ACF / AMDF / SIFT) → Post-processing (median filtering to eliminate pitch halving and doubling errors).
- **Why Pitch Estimation Matters**: Crucial for parametric speech coders (LPC-10, CELP adaptive codebook search), natural-sounding speech synthesis, speaker verification, and automated speech pathology analysis.

**Fig 1.18 · General four-step procedure for pitch-period estimation**

Diagram labels: Pre-processing | filter noise, digitise | Framing + Windowing | 20-30 ms frames | Pitch Detection | ACF, cepstrum, SIFT | Post-processing | smooth the contour

Draw it: four boxes in a row joined by arrows: Pre-processing, Framing + Windowing, Pitch Detection, Post-processing.

| Method | Domain | Detection Marker | Multiplications Needed? | Formant Distortion Susceptibility |
|---|---|---|---|---|
| **Autocorrelation (ACF)** | Time domain | Prominent secondary peak | Yes ($N$ multiplications per lag) | High (formant peaks can mislead detector) |
| **AMDF** | Time domain | Deep valley / local minimum | No (subtractions and absolute values only) | Moderate |
| **Cepstrum** | Quefrency domain | Peak in high-quefrency region | High (forward FFT, log, inverse FFT) | Low (homomorphic deconvolution separates formants) |
| **SIFT** | Time domain (residual) | Peak of residual autocorrelation | Moderate (LPC inverse filter + residual ACF) | Lowest (formants removed prior to ACF) |

> **Worked Example: Pitch Period Autocorrelation Estimation**

> Given synthetic periodic sequence ($N = 12$): `x = [2, 4, 1, -1, 2, 4, 1, -1, 2, 4, 1, -1]`.

> Compute autocorrelation values $R(k) = \sum_n x[n]\,x[n+k]$ for lags $k = 0 \dots 5$:

> $R(0) = 2^2 + 4^2 + 1^2 + (-1)^2 + 2^2 + 4^2 + 1^2 + (-1)^2 + 2^2 + 4^2 + 1^2 + (-1)^2 = 66.0$.

> $R(1) = 2(4) + 4(1) + 1(-1) + (-1)(2) + 2(4) + 4(1) + 1(-1) + (-1)(2) + 2(4) + 4(1) + 1(-1) = 29.0$.

> $R(2) = 2(1) + 4(-1) + 1(2) + (-1)(4) + 2(1) + 4(-1) + 1(2) + (-1)(4) + 2(1) + 4(-1) = -10.0$.

> $R(3) = 2(-1) + 4(2) + 1(4) + (-1)(1) + 2(-1) + 4(2) + 1(4) + (-1)(1) + 2(-1) = 16.0$.

> $R(4) = 2(2) + 4(4) + 1(1) + (-1)(-1) + 2(2) + 4(4) + 1(1) + (-1)(-1) = 44.0$.

> $R(5) = 2(4) + 4(1) + 1(-1) + (-1)(2) + 2(4) + 4(1) + 1(-1) = 20.0$.

> Excluding lag 0, the maximum peak occurs at lag $k = 4$ with $R(4) = 44.0$.

> Frequency conversion: At sampling rate $f_s = 8000 \text{ Hz}$, $T_0 = \dfrac{4}{8000} = 0.5 \text{ ms}$ ($F_0 = 2000 \text{ Hz}$). If peak were at lag $k = 80$: $T_0 = \dfrac{80}{8000} = 0.01 \text{ s} = 10 \text{ ms} \implies F_0 = 100 \text{ Hz}$ (adult male range).

> Detected pitch period lag $P_0 = 4$ samples ($T_0 = 4/f_s$).

> **Mnemonic** Methods **ACSW**: **A**utocorrelation, **C**epstrum, **S**IFT, **W**avelet. Procedure **PFDP**: **P**re-processing, **F**raming + Windowing, **D**etection, **P**ost-processing.

> **If asked for fewer marks:** 7.5/8 marks = define pitch and fundamental frequency, explain autocorrelation with Fig 1.7 and the worked numerical, and outline AMDF; 5 marks = define pitch period, draw Fig 1.7, and write the ACF peak detection formula with typical pitch ranges.

> **Quick recall** Pitch period $T_0 = 1/F_0$ (males 80–160 Hz, females 150–300 Hz). Autocorrelation $R(k) = \sum x[n]x[n+k]$ finds secondary peak at $k = P_0$; AMDF $\frac{1}{N}\sum |x[n]-x[n+k]|$ finds dips without multipliers. SIFT filters out formants; Cepstrum separates source from filter in the quefrency domain.

### Q4. What is a non-stationary signal? Challenges with standard LPC for non-stationary signals; frame-based analysis with windowing and overlap; prediction gain.

Unit II · 15 marks · Very likely · Dec 2025 Gold paper Part B Q3(b) and Part A; core syllabus topic on short-time linear prediction and prediction gain.

> **Definition:** A **non-stationary signal** is a signal whose statistical characteristics (mean, variance, autocorrelation, and power spectral density) vary with time. Because vocal cord tension and articulatory vocal tract shapes change continuously during speech, speech is non-stationary over long intervals. **Short-time LP analysis** resolves non-stationarity by segmenting speech into short quasi-stationary frames (20 ms – 30 ms) multiplied by an analysis window. The **prediction gain** $G_p = 10\log_{10}(\sigma_x^2 / \sigma_e^2)$ dB measures the efficiency with which the linear predictor eliminates signal redundancy.

**Fig 2.2 · Frame-by-frame LP analysis processing of non-stationary speech**

Diagram labels: Speech x[n] | Framing (20ms) | Hamming w[n] | Autocorrelation

Draw it: chain from Speech x[n] to Framing box to Hamming Window box to Autocorrelation box.

**Fig 2.12 · Short-time (frame-based) LP analysis flow, from framing to prediction gain**

Diagram labels: Speech signal x[n] | Framing | 20-30 ms, 50% overlap | Windowing | Hamming / Hanning | LP analysis per frame | Time-varying a_k(m) | Prediction error e[n] | Prediction gain G_p

Draw it: 7 boxes top to bottom joined by arrows: Speech → Framing → Windowing → LP analysis → time-varying coefficients → error e[n] → gain.

- **Why Speech is Non-Stationary**: Vocal cord tension, glottal opening, and articulators (tongue, lips, jaw, velum) move continuously; vowels persist for 40–100 ms while stop bursts last < 10 ms. Statistical properties fluctuate across phonemes.
- **Failure of Standard Global LPC**: Classical linear prediction assumes wide-sense stationarity where autocorrelation $R(k)$ is constant over the entire signal. Computing one static set of predictor coefficients $a_k$ across a sentence averages out formants, producing inaccurate modeling, huge prediction error, and muffled or unstable synthesized speech.
- **Quasi-Stationary Assumption**: Over short intervals of 20 to 30 ms, the physical geometry of the vocal tract remains relatively stationary, allowing speech to be modeled as locally stationary.
- **Frame Segmentation Equation**: Speech is segmented into overlapping frames: $x_m[n] = x[n]\,w[n - mL]$ where $m$ is the frame index, $L$ is the frame hop size (shift), and $w[n]$ is the window function. For an 8 kHz sampling rate with a 20 ms frame ($N = 160$ samples) and 50% overlap, $L = 80$ samples (10 ms shift).
- **Need for Windowing**: Abrupt rectangular truncation introduces artificial edge discontinuities, creating severe spectral leakage. Smooth tapered windows (such as the Hamming window $w[n] = 0.54 - 0.46\cos\left(\frac{2\pi n}{N-1}\right)$) taper boundary samples toward zero, attenuating leakage sidelobes.
- **Purpose of 50% Overlap**: Because windowing attenuates samples near frame boundaries, overlapping successive frames by 50% ensures all samples are fully analyzed and guarantees smooth cross-frame parameter transitions.
- **Dynamic Coefficients $a_k(m)$ **: Solving normal equations per frame yields time-varying coefficient sets $a_k(m)$, providing an adaptive all-pole filter that tracks changing vocal-tract formants over time.
- **Autocorrelation vs Covariance Formulation**: Autocorrelation method zero-pads the windowed frame outside $[0, N-1]$, producing a symmetric Toeplitz matrix that guarantees filter stability; covariance method analyzes unwindowed speech, avoiding windowing distortion but lacking a stability guarantee.
- **Prediction Gain ($G_p$) Definition**: Quantifies the energy reduction achieved by the linear predictor: $G_p = 10\log_{10}\left(\frac{\sigma_x^2}{\sigma_e^2}\right) = 10\log_{10}\left(\frac{R(0)}{E_p}\right) \ \text{dB}$ where $\sigma_x^2$ is speech variance and $\sigma_e^2$ is prediction residual variance. High $G_p$ indicates an effective predictor that leaves only a small white-noise-like residual.
- **Voiced vs Unvoiced Frames**: Voiced frames (vowels) exhibit high sample-to-sample correlation, yielding high prediction gain ($G_p \approx 6\text{ to }12$ dB); unvoiced frames (fricatives) are noise-like with low correlation, yielding low gain ($G_p \approx 0\text{ to }3$ dB).
- **Segmental Prediction Gain (SPG)**: To assess whole-utterance performance, per-frame gains in dB are averaged across $M$ frames: $SPG = \frac{1}{M}\sum_{m=1}^{M} G_p(m)$
- **Order Selection ($p$)**: Increasing prediction order $p$ increases $G_p$ up to roughly 2 coefficients per formant plus 2–4 for spectral tilt ($p \approx 10$ at 8 kHz); beyond this, gain saturates as higher taps model noise.

| Point | Stationary LP | Non-Stationary (Short-Time) LP |
|---|---|---|
| **Assumed Signal Model** | Strictly stationary (time-invariant statistics) | Quasi-stationary (locally stationary for 20–30 ms) |
| **Coefficient Behavior** | Single fixed set of $a_k$ for entire signal | Dynamic time-varying $a_k(m)$ updated each frame |
| **Autocorrelation Scope** | Global over infinite or long time horizon | Local over short windowed frames ($N \approx 160 \text{ to } 240$) |
| **Windowing Requirement** | Not necessary | Essential (Hamming/Hanning) to prevent spectral leakage |
| **Speech Quality Match** | Fails completely (muffled, averaged resonances) | Standard foundation for modern speech codecs |

> **Worked Example: Prediction Gain for Voiced vs Unvoiced Frames ($p = 1$)**

> 1. **Frame A (Voiced-like, correlated):** $x_A = [2, 4, 6, 5, 3, 1, -1, -2]$, $N = 8$.

> $R(0) = \sum x^2[n] = 96$, $R(1) = \sum x[n]x[n-1] = 81$.

> Order-1 coefficient: $a_1 = \dfrac{R(1)}{R(0)} = \dfrac{81}{96} = 0.844$ (exact $0.84375$).

> Signal power $\sigma_x^2 = \dfrac{96}{8} = 12$. Residual error energy $\sum e^2[n] = 20.81$ over 7 samples $\implies \sigma_e^2 = \dfrac{20.81}{7} = 2.97$.

> $G_p = 10\log_{10}\left(\dfrac{12}{2.97}\right) = 10\log_{10}(4.04) = 6.06 \text{ dB}$ (High gain: predictable speech).

> 2. **Frame B (Unvoiced-like, noisy):** $x_B = [-2, -1, 1, -2, 3, 1, 2, -1]$, $N = 8$.

> $R(0) = 25$, $R(1) = -4 \implies a_1 = \dfrac{-4}{25} = -0.16$.

> Signal power $\sigma_x^2 = \dfrac{25}{8} = 3.125$. Residual error power $\sigma_e^2 = \dfrac{20.334}{7} = 2.905$.

> $G_p = 10\log_{10}\left(\dfrac{3.125}{2.905}\right) = 10\log_{10}(1.076) = 0.32 \text{ dB}$ (Low gain: noise-like).

> 3. **Segmental Prediction Gain:** $SPG = \dfrac{6.06 + 0.32}{2} = 3.19 \text{ dB}$.

> Frame A gain is 6.06 dB (voiced); Frame B gain is 0.32 dB (unvoiced); Segmental gain is 3.19 dB.

> **Mnemonic** "Frame-Window-Analyze-Track": **F**rame (20–30 ms), **W**indow (Hamming), **A**nalyze ($R(k)$ & Levinson), **T**rack ($a_k(m)$ & $G_p$). Gain formula: "Original over Error in dB".

> **If asked for fewer marks:** 7.5/8 marks = explain why speech is non-stationary, draw Fig 2.2 and Fig 2.12, write the framing equation $x_m[n] = x[n]w[n-mL]$, and define prediction gain with the Frame A example; 5 marks = define non-stationarity, state frame size and windowing reason, and give the $G_p$ formula.

> **Quick recall** Speech is non-stationary → analyze in 20–30 ms quasi-stationary frames with Hamming windowing and 50% overlap: $x_m[n] = x[n]w[n-mL]$. Produces dynamic $a_k(m)$. Prediction gain $G_p = 10\log_{10}(\sigma_x^2/\sigma_e^2)$ dB (voiced $\approx 6$ –12 dB, unvoiced $\approx 0$ –3 dB); SPG is the multi-frame average.

### Q5. Levinson-Durbin algorithm: steps, worked numerical, reflection coefficients and stability, applications.

Unit II · 15 marks · Very likely · Dec 2025 Gold paper Part B Q4(a); core syllabus topic on normal equations solver, reflection coefficients, and filter stability.

> **Definition:** The **Levinson-Durbin algorithm** is an efficient recursive algorithm that solves the Yule-Walker normal equations for the autocorrelation method of linear prediction in $O(p^2)$ operations (compared to $O(p^3)$ for direct matrix inversion), by exploiting the symmetric Toeplitz structure of the autocorrelation matrix. It computes the predictor coefficients $a_1, \dots, a_p$, intermediate **reflection coefficients** $k_1, \dots, k_p$, and minimum prediction error energy $E_p$ order-by-order.

**Fig 2.3 · Flowchart of the Levinson-Durbin Recursive Algorithm**

Diagram labels: Initialize E0 = R(0), m = 1 | Update residual energy: E_m = (1 - k_m^2) E_{m-1} | m = p? | Stop: output a_k and k_m

Draw it: vertical recursion flow initializing E0, computing km, updating predictor coefficients and Em, with a loop decision diamond m == p.

**Fig 2.11 · Order-3 linear predictor: each past sample is weighted by its coefficient and the products are added**

Diagram labels: past samples × coefficients | x[n−1] = 10 | x[n−2] = 12 | x[n−3] = 14 | ×0.5 | ×0.3 | ×0.2 | 5 | 3.6 | 2.8 | Σ | x̂[n] = 11.4

Draw it: 3 boxes for x[n−1], x[n−2], x[n−3]; arrow down from each into a multiplier circle (a1, a2, a3); join all into one Σ circle whose output is x̂[n].

- **Yule-Walker Equations**: Minimizing Mean Squared Error $E = \frac{1}{N}\sum e^2[n]$ yields the normal matrix equations: $\sum_{k=1}^{p} a_k\,R(|i-k|) = R(i), \quad i = 1, \dots, p$
- **Toeplitz Matrix Structure**: The autocorrelation matrix $\mathbf{R}$ is symmetric and Toeplitz, meaning every diagonal holds a single constant value ($R(0)$ on the main diagonal, $R(1)$ on the first off-diagonal). Levinson-Durbin takes advantage of this special symmetry.
- **Computational Complexity**: Reduces solution time from $O(p^3)$ (for standard Gaussian elimination) to $O(p^2)$ operations; space complexity is $O(p)$, saving execution cycles on mobile processors.
- **Step 1 — Initialization**: Set initial error energy to zero-lag autocorrelation: $E_0 = R(0), \quad a_j^{(0)} = 0$
- **Step 2 — Compute Reflection Coefficient ($k_m$)**: At each order $m = 1, 2, \dots, p$: $k_m = \frac{R(m) - \sum_{j=1}^{m-1} a_j^{(m-1)}\,R(m-j)}{E_{m-1}}$
- **Step 3 — Update Predictor Coefficients**: Set current coefficient $a_m^{(m)} = k_m$, and update previous order coefficients for $j = 1, \dots, m-1$: $a_j^{(m)} = a_j^{(m-1)} - k_m\,a_{m-j}^{(m-1)}$ (new coefficient = old coefficient minus $k_m \times$ mirror coefficient).
- **Step 4 — Update Prediction Error Energy**: $E_m = (1 - k_m^2)\,E_{m-1}$ Because $k_m^2 \ge 0$, prediction error energy strictly decreases with increasing order: $E_m \le E_{m-1}$.
- **Physical Meaning of Reflection Coefficients ($k_m$)**: Also known as PARCOR (partial correlation) coefficients; they represent acoustic wave reflection at the boundaries between adjacent cross-sectional areas of an acoustic tube model of the human vocal tract.
- **Filter Stability Guarantee**: The all-pole synthesis filter $H(z) = G/A(z)$ is strictly stable (all poles strictly inside the unit circle, $|z| \lt 1$) if and only if: $|k_m| \lt 1 \quad \text{for all } m = 1, \dots, p$ This provides a simple stability test during speech analysis.
- **Applications**: Speech coding standards (LPC-10, GSM, CELP, AMR), speech synthesis, spectral estimation, seismic exploration, and adaptive echo cancellation.

| Symbol | Name / Parameter | Physical / Mathematical Meaning |
|---|---|---|
| $R(i)$ | Autocorrelation sequence | Measures sample correlation across lag $i$ |
| $p$ | Prediction order | Number of past samples used to predict $x[n]$ |
| $a_k = a_k^{(p)}$ | Final predictor coefficients | Weights of the all-pole vocal tract filter $1/A(z)$ |
| $k_m$ | Reflection (PARCOR) coefficient | Acoustic reflection at stage $m$; stability indicator |
| $E_m$ | Residual prediction error energy | Remaining unpredicted error variance at order $m$ |

> **Worked Example: Order-2 Levinson-Durbin Recursion Step-by-Step**

> Given autocorrelation values: $R(0) = 5.0$, $R(1) = 3.0$, $R(2) = 1.0$. Solve for order $p = 2$.

> **Initialization:** $E_0 = R(0) = 5.0$.

> **Iteration 1 ($m = 1$):**

> $k_1 = \dfrac{R(1)}{E_0} = \dfrac{3.0}{5.0} = 0.6$ (Since $|0.6| \lt 1$, stable).

> $a_1^{(1)} = k_1 = 0.6$.

> $E_1 = (1 - k_1^2)\,E_0 = (1 - 0.36) \times 5.0 = 0.64 \times 5.0 = 3.2$.

> **Iteration 2 ($m = 2$):**

> $k_2 = \dfrac{R(2) - a_1^{(1)} R(1)}{E_1} = \dfrac{1.0 - (0.6)(3.0)}{3.2} = \dfrac{1.0 - 1.8}{3.2} = \dfrac{-0.8}{3.2} = -0.25$ (Since $|-0.25| \lt 1$, stable).

> $a_2^{(2)} = k_2 = -0.25$.

> $a_1^{(2)} = a_1^{(1)} - k_2\, a_1^{(1)} = 0.6 - (-0.25)(0.6) = 0.6 + 0.15 = 0.75$.

> $E_2 = (1 - k_2^2)\,E_1 = (1 - (-0.25)^2) \times 3.2 = (1 - 0.0625) \times 3.2 = 0.9375 \times 3.2 = 3.0$.

> **Direct Matrix Verification:** $\begin{bmatrix} 5.0 & 3.0 \\ 3.0 & 5.0 \end{bmatrix} \begin{bmatrix} a_1 \\ a_2 \end{bmatrix} = \begin{bmatrix} 3.0 \\ 1.0 \end{bmatrix} \implies a_1 = 0.75, a_2 = -0.25$. Matches exact solution.

> Reflection coefficients: $k_1 = 0.6, k_2 = -0.25$; Predictor coefficients: $a_1 = 0.75, a_2 = -0.25$; Minimum Error Energy: $E_2 = 3.0$.

> **Mnemonic** "R → E → K → a → E": $R(0\dots p)$ → Init $E_0$ → Reflection $k_m$ → Coefficients $a_j^{(m)}$ → Energy update $E_m$. Stability: "k strictly between minus one and one".

> **If asked for fewer marks:** 7.5/8 marks = draw Fig 2.3, state the recursive equations, solve the order-2 numerical, and state the stability condition $|k_m| \lt 1$; 5 marks = give the algorithm steps, formulas, and state the stability property.

> **Quick recall** Levinson-Durbin solves Yule-Walker equations in $O(p^2)$ operations by exploiting Toeplitz symmetry. Computes $k_m$, updates $a_j^{(m)} = a_j^{(m-1)} - k_m a_{m-j}^{(m-1)}$, and updates error $E_m = (1-k_m^2)E_{m-1}$. Filter is stable $\iff |k_m| \lt 1$ for all $m$. Used across LPC, CELP, and speech synthesis.

### Q6. Explain a logarithmic quantizer (μ-law, A-law) with its key benefits over other quantizers; role of a quantizer; uniform quantizer and SQNR.

Unit II · 15 marks · Very likely · Asked for 7.5 marks in the paper with your own code (Dec 2025 311505 Q4(b)), with the role of a quantizer in its Part A (e). Companding also comes up in related communication papers: A-law and μ-law as a short note (B.Tech Principles of Communication, May 2025 Q7(iii)), "what is companding and why do we need it" (B.Tech Analog Communication, Dec 2025 Q6(c)), and two PCM SQNR numericals, worked below.

> **Definition:** A **quantizer** is a lossy system that maps a continuous amplitude sample $x$ to a discrete reconstruction level $y_k = Q(x)$ from a set of decision boundaries $d_k$, introducing irreversible quantization distortion. A **logarithmic quantizer** (compander) applies non-uniform quantization by compressing the dynamic range of speech via a logarithmic transfer function (μ-law or A-law) prior to uniform quantization, and expanding it at the receiver.

**Fig 2.5 · Uniform Quantizer Staircase Input-Output Characteristic**

Diagram labels: Input x | Output Q(x)

Draw it: x-y axes with a stepped staircase curve jumping at decision boundaries d_k up to output levels y_k.

**Fig 2.6 · Logarithmic Companding Architecture (Compressor → Uniform Quantizer → Expander)**

Diagram labels: Compressor log | Uniform Quantizer | Expander exp

Draw it: 3-step chain from Compressor box to Uniform Quantizer box to Expander box.

- **Role of Quantizer in Speech Coding**: Converts continuous speech amplitudes into a finite set of discrete binary indices, setting the transmission bit rate. Fewer quantization bits reduce network bandwidth but increase quantization noise (the fundamental bit-rate vs speech quality trade-off).
- **Uniform Quantizer Structure**: Divides input dynamic range $[x_{min}, x_{max}]$ into $L = 2^B$ equal intervals of constant step size: $\Delta = \frac{x_{max} - x_{min}}{L}$ Mid-tread quantizers include zero as a reconstruction level; mid-rise quantizers place zero at a decision boundary.
- **Quantization Error & Noise**: Quantization error $e_q = x - Q(x)$ is uniformly distributed between $[-\Delta/2, +\Delta/2]$, with noise variance $\sigma_q^2 = \frac{\Delta^2}{12}$.
- **Uniform SQNR Formula & 6 dB Rule**: For a full-scale sinusoidal signal of amplitude $A$, range is $2A = L\Delta$, giving: $SQNR = 10\log_{10}\left(\frac{A^2/2}{\Delta^2/12}\right) \approx 6.02B + 1.76 \ \text{dB}$ *Each additional bit adds approximately 6.02 dB to the Signal-to-Quantization-Noise Ratio.*
- **The Problem with Uniform Quantization for Speech**: Speech signals have a Laplacian (exponential) probability distribution: low amplitudes occur over 80% of the time, while high peaks occur rarely. A uniform quantizer provides the same coarse step size $\Delta$ to quiet whispery sounds as to loud peaks, causing severe relative distortion and low SQNR for low-level speech.
- **Logarithmic Companding Principle**: Compressing before uniform quantization allocates smaller step sizes to low amplitudes and wider step sizes to loud peaks, expanding back at the receiver.
- **μ-law Companding Standard**: Used in North America and Japan (ITU-T G.711) with parameter $\mu = 255$: $C(x) = \text{sgn}(x)\,\frac{\ln(1 + \mu|x|)}{\ln(1 + \mu)}, \quad |x| \le 1$
- **A-law Companding Standard**: Used in Europe and internationally (ITU-T G.711) with parameter $A = 87.6$: $C(x) = \begin{cases} \text{sgn}(x)\,\dfrac{A|x|}{1 + \ln A}, & 0 \le |x| \le \dfrac{1}{A} \\[8pt] \text{sgn}(x)\,\dfrac{1 + \ln(A|x|)}{1 + \ln A}, & \dfrac{1}{A} \le |x| \le 1 \end{cases}$

**Key Benefits of Logarithmic Quantizer over Uniform**:

  1. **Flat Dynamic Range SQNR**: Maintains a nearly constant SQNR over a wide 35–40 dB dynamic range, ensuring low-volume speakers are heard with the same fidelity as loud speakers.
  2. **Idle Channel Noise Suppression**: Fine step size near zero eliminates audible quantization hum during conversational pauses.
  3. **Saves 4 Bits per Sample**: 8-bit μ-law/A-law companding achieves perceptual quality equivalent to 12-bit uniform PCM, reducing required bit rate from 96 kbps to 64 kbps.
- **Optimum Lloyd-Max Quantizer**: Non-uniform quantizer that minimizes Mean Squared Error for a known signal PDF using two alternating conditions: (1) Decision boundary is the midpoint $d_k = (y_k + y_{k+1})/2$; (2) Level $y_k$ is the conditional centroid of the interval PDF.

| Feature | Uniform Quantizer | Logarithmic Compander (μ-law / A-law) | Optimum Lloyd-Max Quantizer |
|---|---|---|---|
| **Step Size ($\Delta$)** | Constant across all amplitudes | Logarithmically increasing with $\|x\|$ | Optimized per interval based on signal PDF |
| **SQNR Performance** | Degrades severely at low signal levels | Constant SQNR over 35–40 dB dynamic range | Minimum Mean Squared Error for known PDF |
| **Implementation** | Very simple linear ADC | Compressor → Uniform Quantizer → Expander | Iterative table search or lookup |
| **Standard Application** | General DSP, CD Audio (16-bit) | Telephony G.711 PCM (8-bit @ 64 kbps) | Specialized speech and audio codecs |

> **Worked Example: Uniform SQNR and μ-law Companding Calculation**

> 1. **Uniform Quantizer SQNR for $B = 3$ bits:** Number of levels $L = 2^3 = 8$.

> $SQNR \approx 6.02(3) + 1.76 = 18.06 + 1.76 = 19.82 \text{ dB}$. (If $B = 8$: $SQNR \approx 6.02(8) + 1.76 = 49.92 \text{ dB}$).

> 2. **Logarithmic μ-law Compression ($\mu = 255$ for input $x = 0.5$):**

> $C(0.5) = \dfrac{\ln(1 + 255 \times 0.5)}{\ln(1 + 255)} = \dfrac{\ln(1 + 127.5)}{\ln(256)} = \dfrac{\ln(128.5)}{\ln(256)}$.

> $\ln(128.5) = 4.8559$, $\ln(256) = 5.5452$.

> $C(0.5) = \dfrac{4.8559}{5.5452} = 0.8757$.

> 3-bit uniform SQNR is 19.82 dB; μ-law compressed output for $x = 0.5$ is $C(0.5) = 0.8757$.

> **PCM numericals asked in related papers** (both use a full-load sinusoid, so $SQNR = 1.76 + 6.02n$ dB)

> 1. **B.Tech Analog and Digital Communication, May 2025, Q4:** a PCM system uses a uniform quantizer and a 7-bit encoder; bit rate $50 \times 10^6$ b/s. Find (i) the maximum message bandwidth and (ii) the SQNR.

> Samples per second: $f_s = \dfrac{\text{bit rate}}{n} = \dfrac{50 \times 10^6}{7} = 7.143 \times 10^6$ samples/s.

> (i) Nyquist needs $f_s \ge 2W$, so $W_{max} = \dfrac{f_s}{2} = \dfrac{7.143 \times 10^6}{2} = 3.571$ MHz.

> (ii) $SQNR = 1.76 + 6.02 \times 7 = 1.76 + 42.14 = 43.90$ dB.

> 2. **B.Tech Principles of Communication System, May 2025, Q5(c):** a signal band-limited to 4.2 MHz is sent by PCM with 512 levels. Find the bits per sample, the bit rate and the SQNR.

> Bits per sample: $n = \log_2 512 = 9$.

> Sampling at the Nyquist rate: $f_s = 2 \times 4.2 = 8.4$ MHz, so bit rate $= n f_s = 9 \times 8.4 \times 10^6 = 75.6$ Mb/s.

> $SQNR = 1.76 + 6.02 \times 9 = 1.76 + 54.18 = 55.94$ dB.

> (1) Maximum bandwidth 3.571 MHz, SQNR 43.90 dB. (2) 9 bits per sample, 75.6 Mb/s, SQNR 55.94 dB. Each extra bit adds 6.02 dB.

> **Mnemonic** "CQE": **C**ompress → **Q**uantize uniformly → **E**xpand. Rule: "6 dB per bit" ($6.02B + 1.76$). Parameters: $\mu = 255$ (US/Japan), $A = 87.6$ (Europe).

> **If asked for fewer marks:** 7.5/8 marks = draw Fig 2.6, write the μ-law and A-law formulas with key benefits, and derive uniform SQNR $6.02B + 1.76$ dB with the worked example; 5 marks = draw Fig 2.6, write the μ-law formula, and list the 3 benefits over uniform quantizers.

> **Quick recall** Quantization maps continuous amplitudes to discrete levels, adding noise $\sigma_q^2 = \Delta^2/12$. Uniform quantizers obey the 6 dB/bit rule ($SQNR \approx 6.02B + 1.76$). Logarithmic quantizers (μ-law $\mu=255$, A-law $A=87.6$) compress dynamic range, keeping SQNR flat over 40 dB and matching 12-bit uniform quality with only 8 bits (64 kbps G.711).

### Q7. Meaning of LSFs; explain LPC to LSF conversion with a worked example; properties of LSFs.

Unit III · 15 marks · Very likely · Dec 2025 Gold paper Part B Q5(a) and Part A; core syllabus topic on line spectral frequency transformation and mathematical properties.

> **Definition: Line Spectral Frequencies** (LSFs, also called Line Spectrum Pairs, LSPs) are a frequency-domain representation of the linear prediction polynomial $A(z)$. They are defined as the angular frequencies $\omega_i \in (0, \pi)$ of the roots located on the unit circle of two auxiliary polynomials, $P(z)$ (symmetric) and $Q(z)$ (antisymmetric), formed by decomposing $A(z)$ with an artificial boundary condition of complete acoustic reflection (closure and opening) at the glottis.

**Fig 3.10 · Roots of P(z) (filled, brand colour) and Q(z) (plain) on the unit circle for the order-2 example A(z) = 1 − 0.75z⁻¹ + 0.25z⁻²: they interlace**

Diagram labels: Q: w = 0 | P: w = 0.7227 | Q: w = pi/2 | P: w = pi

Draw it: a circle, a horizontal axis through its centre, then mark four points on the upper half at angles 0, 0.72 rad, π/2 and π, labelled Q, P, Q, P in turn; mirror them below.

**Fig 3.11 · The two LSFs of the order-2 example on the frequency line from 0 to pi**

Diagram labels: 0 | pi/2 | pi | w1 = 0.7227 rad | 920 Hz at 8 kHz | w2 = pi/2 rad | 2000 Hz at 8 kHz

Draw it: a horizontal line from 0 to π; mark 0.72 rad (about one-quarter of the way from the left) and π/2 (the middle), each with its Hz value above or below.

- **Why LSFs Replace Direct $a_k$ **: Predictor coefficients $a_k$ are unbounded and extremely sensitive to quantization; rounding errors often push filter poles outside the unit circle ($|z| \ge 1$), causing instability. LSFs solve this because filter stability is preserved simply by keeping LSFs ordered.
- **Formation of $P(z)$ and $Q(z)$ **: For an order- $p$ prediction polynomial $A(z) = 1 - \sum_{k=1}^{p} a_k z^{-k}$: $P(z) = A(z) + z^{-(p+1)}\,A(z^{-1})$ $Q(z) = A(z) - z^{-(p+1)}\,A(z^{-1})$ Note that the exponent is $p+1$ (not $p$). The original filter is recovered losslessly as $A(z) = \dfrac{P(z) + Q(z)}{2}$.
- **Physical Meaning in Acoustic Tubes**: In an acoustic tube model of the vocal tract, $P(z)$ corresponds to complete acoustic closure at the glottis ($k_{p+1} = 1$, vocal cords closed), while $Q(z)$ corresponds to complete acoustic opening at the glottis ($k_{p+1} = -1$, vocal cords open).
- **Property 1 — Unit Circle Roots**: If $A(z)$ is minimum phase (stable, all poles inside unit circle), all zeros of $P(z)$ and $Q(z)$ lie strictly on the unit circle in the complex $z$ -plane ($|z| = 1$), expressed as $e^{\pm j\omega_i}$.
- **Property 2 — Interlacing Property**: The roots of $P(z)$ and $Q(z)$ alternate strictly (interlace) around the unit circle from $0$ to $\pi$: $0 = \omega_{Q,0} \lt \omega_{P,1} \lt \omega_{Q,1} \lt \omega_{P,2} \dots \lt \pi$
- **Property 3 — Stability Guarantee**: The quantized synthesis filter $1/\hat{A}(z)$ is strictly stable if and only if the quantized LSFs remain monotonically increasing: $0 \lt \hat{\omega}_1 \lt \hat{\omega}_2 \lt \dots \lt \hat{\omega}_p \lt \pi$ Stability is verified and enforced simply by checking if numbers are sorted.
- **Property 4 — Formant Resonance Clustered Indication**: Two adjacent LSFs that cluster closely together indicate the presence of a sharp vocal-tract formant (resonance peak) at that frequency; wide spacing indicates flat spectral valleys.
- **Property 5 — Localized Sensitivity**: Perturbation of a single LSF $\omega_i$ due to quantization alters the spectral envelope only in the immediate neighborhood of $\omega_i$, preventing global distortion.
- **Property 6 — Smooth Frame Interpolation**: LSFs interpolate linearly between frames without creating transient instability or audible clicks, enabling smooth subframe synthesis.

**LPC to LSF Conversion Steps**:

  1. Form polynomials $P(z)$ and $Q(z)$ with exponent $p+1$.
  2. Remove trivial roots: for even $p$, divide $P(z)$ by $(1+z^{-1})$ (trivial root at $z = -1, \omega = \pi$) and $Q(z)$ by $(1-z^{-1})$ (trivial root at $z = +1, \omega = 0$), leaving reduced polynomials $P'(z)$ and $Q'(z)$.
  3. Solve for roots on the unit circle of $P'$ and $Q'$ using Chebyshev polynomials or bisection search.
  4. Compute angles $\omega_i = \arccos(\text{Re}(z))$ for upper-half roots.
  5. Sort all $p$ frequencies in ascending order.
  6. Convert to Hertz: $f_i = \dfrac{\omega_i f_s}{2\pi}$.

**Fig 3.12 · Flowchart of LPC to LSF conversion**

Diagram labels: Start: LPC coefficients a1 … ap | Find roots on the unit circle of the reduced P′ and Q′ | Take angles w = arg z of the roots in the upper half | Sort: 0 < w1 < … < wp < pi | Convert to Hz: f = w·f_s / 2pi | Stop: p LSFs

Draw it: vertical flow of eight boxes (two ovals at the ends), the root-finding box highlighted.

| Feature / Property | Direct LPC Coefficients $a_k$ | Reflection Coefficients $k_m$ | Line Spectral Frequencies $\omega_i$ |
|---|---|---|---|
| **Domain / Units** | Time-domain polynomial filter taps | Acoustic reflection ratios | Frequency / angular radians in $(0, \pi)$ |
| **Parameter Range** | Unbounded ($-\infty, +\infty$) | Bounded: $(-1, +1)$ | Bounded: $(0, \pi)$, ordered |
| **Stability Check** | Complex (Schur-Cohn or roots) | Simple: $\|k_m\| \lt 1$ for all $m$ | Trivial: strictly increasing ($0 \lt \omega_1 \lt \dots \lt \pi$) |
| **Quantization Sensitivity** | Extremely high (poles easily move) | Moderate | Low (localized spectral impact) |
| **Inter-frame Interpolation** | Poor (causes instability/pops) | Moderate | Excellent (linear interpolation is stable) |
| **Codec Usage** | Rarely quantized directly | GSM Full-Rate (as LARs) | Modern codecs: G.729, AMR, AMR-WB, MELP |

> **Worked Example: Order-2 LPC to LSF Conversion ($p = 2$)**

> Given predictor polynomial from Unit II: $A(z) = 1 - 0.75z^{-1} + 0.25z^{-2}$ ($a_1 = 0.75, a_2 = -0.25$).

> Prediction order $p = 2 \implies \text{exponent } p+1 = 3$.

> **1. Form $P(z)$ and $Q(z)$:**

> $P(z) = A(z) + z^{-3}A(z^{-1}) = (1 - 0.75z^{-1} + 0.25z^{-2}) + z^{-3}(1 - 0.75z + 0.25z^2)$

> $P(z) = 1 - 0.5z^{-1} - 0.5z^{-2} + z^{-3}$.

> $Q(z) = A(z) - z^{-3}A(z^{-1}) = (1 - 0.75z^{-1} + 0.25z^{-2}) - z^{-3}(1 - 0.75z + 0.25z^2)$

> $Q(z) = 1 - z^{-1} + z^{-2} - z^{-3}$.

> **2. Remove Trivial Roots:**

> Trivial root of $P(z)$ at $z = -1$: $P(-1) = 1 + 0.5 - 0.5 - 1 = 0 \implies P(z) = (1 + z^{-1})(1 - 1.5z^{-1} + z^{-2})$.

> Reduced polynomial $P'(z) = 1 - 1.5z^{-1} + z^{-2}$.

> Trivial root of $Q(z)$ at $z = +1$: $Q(1) = 1 - 1 + 1 - 1 = 0 \implies Q(z) = (1 - z^{-1})(1 + z^{-2})$.

> Reduced polynomial $Q'(z) = 1 + z^{-2}$.

> **3. Find Unit-Circle Roots:**

> Roots of $P'(z) = 0$: $z^2 - 1.5z + 1 = 0 \implies z = \dfrac{1.5 \pm \sqrt{2.25 - 4}}{2} = 0.75 \pm j\dfrac{\sqrt{1.75}}{2} = 0.75 \pm j0.6614$.

> Magnitude $|z| = \sqrt{0.75^2 + 0.6614^2} = \sqrt{0.5625 + 0.4375} = 1.0$ (on unit circle).

> Angular frequency: $\omega_1 = \arccos(0.75) = 0.7227 \text{ rad}$.

> Roots of $Q'(z) = 0$: $z^2 + 1 = 0 \implies z = \pm j$.

> Angular frequency: $\omega_2 = \arccos(0) = \dfrac{\pi}{2} = 1.5708 \text{ rad}$.

> **4. Interlacing Check:** Angles: $0 \ (Q) \lt 0.7227 \ (P) \lt 1.5708 \ (Q) \lt \pi \ (P)$. Strictly alternating and ordered $\implies$ filter is strictly stable!

> **5. Hertz Conversion at $f_s = 8000 \text{ Hz}$:**

> $f_1 = \dfrac{0.7227 \times 8000}{2\pi} = 920.2 \text{ Hz}$, \quad $f_2 = \dfrac{1.5708 \times 8000}{2\pi} = 2000.0 \text{ Hz}$.

> **6. Back-Conversion Check:** $A(z) = \dfrac{P(z) + Q(z)}{2} = \dfrac{(1+z^{-1})P'(z) + (1-z^{-1})Q'(z)}{2} = 1 - 0.75z^{-1} + 0.25z^{-2}$ (Original restored exactly).

> LSFs: $\omega_1 = 0.7227 \text{ rad } (920.2 \text{ Hz})$, $\omega_2 = 1.5708 \text{ rad } (2000.0 \text{ Hz})$. Back-conversion restores $A(z)$.

> **Mnemonic** "Q-P-Q-P from 0 to $\pi$ ": roots alternate starting with Q at 0 and ending with P at $\pi$. Conversion steps: "Build, Strip, Root, Angle, Sort, Hertz".

> **If asked for fewer marks:** 7.5/8 marks = define LSFs, write $P(z)$ and $Q(z)$ formulas, draw Fig 3.10 and Fig 3.12, solve the order-2 numerical example, and state the stability condition; 5 marks = define LSFs, list their 4 core properties, and draw Fig 3.10.

> **Quick recall** LSFs are angles $\omega_i \in (0, \pi)$ of unit-circle roots of $P(z) = A(z) + z^{-(p+1)}A(z^{-1})$ and $Q(z) = A(z) - z^{-(p+1)}A(z^{-1})$. Roots interlace ($Q, P, Q, P$). Filter is stable $\iff 0 \lt \omega_1 \lt \dots \lt \omega_p \lt \pi$. Close LSFs indicate formants; local sensitivity prevents global distortion. Example: $\omega_1 = 0.7227$ rad (920 Hz), $\omega_2 = \pi/2$ (2000 Hz).

### Q8. What are the limitations of the LPC model? How later coders overcome them.

Unit III · 15 marks · Very likely · Dec 2025 Gold paper Part B Q5(b); core syllabus topic on linear predictive modeling bottlenecks and modern coder solutions.

> **Definition:** The **limitations of the LPC model** refer to discrepancies between theoretical modeling assumptions (all-pole transfer function, binary pulse-or-noise excitation, linear acoustic tube, frame stationarity, and mean squared error minimization) and the physical realities of human speech production. These limitations lead to robotic synthetic speech quality, vulnerability to ambient acoustic noise, and potential filter instability. Later coders (such as CELP, ACELP, MELP, and AMR) overcome these limitations through multi-codebook excitation, perceptual weighting, and robust LSF quantization.

**Fig 3.21 · Limitations of the LPC model, grouped into model, excitation, analysis and perception/coding**

Diagram labels: LPC limitations | Model | All-pole only (no zeros) | Linear vocal tract | Fixed order p | Excitation | Binary: pulses or noise | Mixed voicing (/z/) | Pitch and voicing errors | Analysis | Stationary frame assumed | Noise corrupts R(i) | Coarticulation ignored | Perception and coding | MSE is not perceptual | Quantization sensitivity | Robotic sound, speaker variation

Draw it: a root box "LPC limitations" with four child boxes, each with three leaf boxes listing one limitation each.

**Fig 4.1 · CELP model: past excitation (adaptive part, scaled by β) plus codevector c_k (fixed part, scaled by g) gives u[n], which the LPC filter 1/A(z) turns into speech**

Diagram labels: Adaptive codebook | β | Fixed codebook c_k | g | + | u[n] | 1 / A(z) | speech out | delayed by T (pitch)

Draw it: two boxes on the left (adaptive, fixed) each into a gain circle (β, g); both into a + circle; output u[n] into the box 1/A(z); a feedback arrow from u[n] back up to the adaptive box labelled delay T.

- **1. All-Pole Assumption (No Zeros)**: Classical LPC assumes an all-pole transfer function $H(z) = G/A(z)$. While this models non-nasal vowel formants well, it fails on nasal consonants (/m/, /n/, /ng/) and unvoiced fricatives (/s/, /sh/), which introduce anti-resonances (spectral zeros) due to acoustic coupling of the nasal tract and vocal tract constrictions. All-pole filters cannot create spectral dips without an impractically high order.
- **2. Binary Excitation Flaw**: LPC models excitation strictly as a binary choice: a periodic impulse train for voiced speech or random white noise for unvoiced speech. Real speech frequently exhibits mixed voicing (e.g., voiced fricative /z/ contains simultaneous glottal pulses and turbulent noise). The binary assumption creates an unnatural, buzzy, mechanical timbre.
- **3. Non-Linearities Ignored**: The vocal tract is treated as a linear acoustic filter, ignoring turbulent vortex shedding, non-linear vocal fold collision dynamics, and pressure-velocity interactions.
- **4. Non-Perceptual MSE Criterion**: LPC optimizes predictor coefficients by minimizing time-domain Mean Squared Error (MSE). Human auditory perception does not perceive spectral errors uniformly; quantization noise in high-energy formant peaks is masked by human hearing, whereas noise in spectral valleys between formants is highly audible.
- **5. Quantization Sensitivity & Filter Instability**: Small quantization errors in direct coefficients $a_k$ can shift poles outside the unit circle ($|z| \ge 1$), causing the synthesis filter to oscillate uncontrollably. Stability guaranteed by Levinson-Durbin holds only before quantization.
- **6. Short-Time Stationarity Assumption**: Analysis assumes speech is stationary across 20–30 ms frames. Plosive bursts (/p/, /t/, /k/) change abruptly in < 5 ms; framing causes time-smearing, pre-echoes, and distortion at phonetic boundaries.
- **7. Pitch Tracking and Voicing Errors**: Pitch doubling/halving errors or misclassifications severely degrade decoded speech: a voiced vowel marked unvoiced sounds whispery/hoarse, while an unvoiced consonant marked voiced produces an irritating buzz.
- **8. Vulnerability to Background Noise**: Ambient noise corrupts autocorrelation lags $R(k)$, flattening formant resonance peaks, destroying prediction gain, and corrupting voicing decisions.
- **9. Remedy — CELP Codebook Excitation**: Code-Excited Linear Prediction (Fig 4.1) completely removes the binary pulse/noise switch; it models excitation as $u[n] = \beta u[n-T] + g c_k[n]$, combining an adaptive codebook (pitch periodicity) with a stochastic/algebraic fixed codebook (residual detail) chosen via closed-loop waveform matching.
- **10. Remedy — Perceptual Error Weighting**: Uses a weighting filter $W(z) = A(z)/A(z/\gamma)$ ($0 \lt \gamma \lt 1$) to shape quantization noise beneath the formant envelope, exploiting human auditory masking so coding noise becomes inaudible.
- **11. Remedy — Line Spectral Frequencies (LSF)**: Modern codecs replace $a_k$ with LSFs; sorting LSFs in strictly increasing order guarantees all-pole filter stability regardless of quantization coarseness.
- **12. Remedy — Mixed-Excitation Linear Prediction (MELP)**: Splits excitation into multiple frequency bands with individual voicing strengths, reproducing natural mixed-voicing sounds like /z/.

| LPC Limitation | Physical / Perceptual Effect | Modern Coder Remedy |
|---|---|---|
| **All-pole filter only** | Cannot model spectral zeros (anti-resonances) in nasals (/m/, /n/) | Pole-zero (ARMA) models; higher order $p$; CELP codebook excitation |
| **Binary excitation switch** | Buzzy, robotic voice; cannot reproduce mixed voicing (/z/) | CELP dual codebooks (adaptive + fixed); MELP multi-band excitation |
| **Time-domain MSE criterion** | Distortion in spectral valleys is audible despite low MSE | Perceptual weighting filter $W(z) = A(z)/A(z/\gamma)$ in closed-loop search |
| **Direct $a_k$ quantization sensitivity** | Rounding errors push poles outside $\|z\|=1$, causing instability | Line Spectral Frequency (LSF) quantization with order-enforcement safeguard |
| **20–30 ms frame stationarity** | Time-smearing and pre-echo distortion on rapid stop consonants | Shorter subframes (5 ms in CELP); adaptive frame sizing |
| **Vulnerability to acoustic noise** | Autocorrelation formants flatten; voicing detector fails | Pre-filtering noise suppression; robust autocorrelation estimators |
| **Pitch tracking errors** | Pitch halving/doubling causes pitch buzz or raspiness | Closed-loop fractional pitch search in adaptive codebook |
| **Robotic, flat output sound** | Synthetic timbre due to strict source-filter decoupling | Analysis-by-synthesis waveform matching in CELP, ACELP, AMR |

> **Worked Example: Why Small Coefficient Quantization Errors Cause Instability**

> Take a first-order all-pole filter: $H(z) = \dfrac{1}{1 - a\,z^{-1}}$. Impulse response is $h[n] = a^n$ for $n \ge 0$.

> Filter is stable if and only if pole magnitude $|a| \lt 1$.

> **Case 1 (Unquantized, $a = 0.99$ — inside unit circle):**

> $h[10] = 0.99^{10} = 0.9044$, \quad $h[100] = 0.99^{100} = 0.3660$, \quad $h[200] = 0.99^{200} = 0.1340$.

> The impulse response decays toward zero $\implies$ stable filter.

> **Case 2 (Quantized with $+0.02$ error, $a = 1.01$ — outside unit circle):**

> $h[10] = 1.01^{10} = 1.1046$, \quad $h[100] = 1.01^{100} = 2.7048$, \quad $h[200] = 1.01^{200} = 7.3160$.

> The impulse response grows exponentially without bound $\implies$ unstable filter!

> A minute parameter error of $+0.02$ pushes the pole across the unit circle, causing instability. LSF quantization prevents this because stability is guaranteed by simple monotonic sorting.

> **Mnemonic** Limitations **MEAP**: **M**odel (all-pole, linear), **E**xcitation (binary switch, buzz/hiss), **A**nalysis (stationarity, noise), **P**erception (MSE, quantization instability). Remedies: "CELP replaces switch, LSF preserves stability, Weighting hides noise".

> **If asked for fewer marks:** 7.5/8 marks = draw Fig 3.21, write the limitations vs remedies table, and explain how CELP (Fig 4.1) and LSF overcome the excitation and stability flaws; 5 marks = list the 4 main limitations of LPC and explain the binary excitation flaw and how CELP fixes it.

> **Quick recall** LPC fails because of all-pole modeling (misses nasal zeros), binary pulse/noise excitation (robotic buzz), MSE optimization (not perceptual), and quantization instability. Modern codecs fix these: CELP uses dual codebooks (adaptive + fixed), perceptual weighting $W(z) = A(z)/A(z/\gamma)$ hides noise under formants, and LSFs guarantee stability.

### Q9. Draw a simplified diagram of an LPC encoder (and decoder) and explain each block; LPC model of speech production; voicing detection.

Unit III · 15 marks · Very likely · Dec 2025 Gold paper Part B Q6(a) and Part A; core syllabus topic on linear predictive vocoder architecture, speech production source-filter model, and excitation voicing classification.

> **Definition:** The **LPC model of speech production** represents speech as the output of an all-pole linear filter (modeling the resonant vocal tract) driven by an excitation source: a periodic impulse train for voiced speech and random white noise for unvoiced speech. The **LPC encoder** analyzes digital speech frame-by-frame to extract and quantize filter coefficients, gain, pitch period, and voicing state. The **LPC decoder** reconstructs speech by exciting the all-pole synthesis filter $H(z) = G/A(z)$ with the specified excitation source.

**Fig 3.15 · LPC speech production model: excitation chosen by the voiced/unvoiced switch, scaled by the gain, then shaped by the all-pole vocal-tract filter**

Diagram labels: Pulses, period T | White noise | V/UV switch | Gain G | 1 / A(z) | x[n] | voiced: pulses; unvoiced: noise

Draw it: two source boxes (pulses, noise) feeding a switch box, then a gain box, then the 1/A(z) box, with an arrow out labelled x[n].

**Fig 3.17 · LPC encoder block flow, from raw speech to one frame of bits**

Diagram labels: Speech x[n] | Pre-emphasis 1 - α z | -1 | Framing and Hamming window | 20-30 ms | Autocorrelation R(i) | Levinson-Durbin: a_k, k_m | Convert: k_m, LAR or LSF | Pitch T and voicing flag | Gain G from residual RMS | Quantize and pack bits | Bitstream for one frame

Draw it: 10 boxes top to bottom with arrows: speech, pre-emphasis, framing/window, autocorrelation, Levinson-Durbin, convert (k_m, LAR or LSF), pitch and voicing, gain, quantize and pack, bitstream.

**Fig 3.18 · LPC decoder block flow, from bits back to speech**

Diagram labels: Bitstream in | Unpack and dequantize | a_k, G, T, V/UV | Excitation: pulses or noise | Multiply by gain G | Synthesis filter 1/A(z) | De-emphasis | Speech out

Draw it: 7 boxes top to bottom: bitstream in, unpack, excitation (pulses or noise), gain, 1/A(z), de-emphasis, speech out.

**Fig 3.20 · Voicing decision flow: compute the features, then a decision with two conditions**

Diagram labels: Speech frame (20 ms) | Compute ZCR, E, R(1)/R(0) | ZCR low and R(1)/R(0) high? | yes | Voiced: pulse train | no | Unvoiced: noise | Voicing flag sent: 1 = voiced, 0 = unvoiced

Draw it: a box at the top, a box below it, a diamond with the two conditions, a "yes" branch straight down to a voiced box, a "no" branch right to an unvoiced box.

- **Source-Filter Model Equation**: In discrete-time speech processing, the acoustic speech sample $x[n]$ is synthesized as $x[n] = \sum_{k=1}^{p} a_k\,x[n-k] + G\,u[n]$, where $a_k$ are the linear prediction filter coefficients, $G$ is the excitation gain, and $u[n]$ is the normalized excitation sequence.
- **All-Pole Vocal Tract Filter**: The vocal tract transfer function is $H(z) = \dfrac{G}{A(z)} = \dfrac{G}{1 - \sum_{k=1}^{p} a_k z^{-k}}$. It contains only poles (no zeros), modeling the acoustic resonance peaks (formants) of the human pharynx and oral cavities.
- **Two-State Excitation Source**: Excitation $u[n]$ is switched between two fundamental sources: (1) **Voiced sounds** (vowels, nasals) use a periodic impulse train with pulse spacing equal to the pitch period $T = f_s / F_0$; (2) **Unvoiced sounds** (fricatives /s/, /f/, stops) use zero-mean pseudo-random white noise.
- **Excitation Gain $G$ **: Sets the speech loudness and energy scale; computed as the root-mean-square (RMS) value of the prediction residual: $G = \sqrt{E_p} = \sqrt{\frac{1}{N}\sum_{n} e^2[n]}$.
- **Transmitted Parameters per Frame**: For each 20–30 ms frame, the encoder transmits: (1) $p$ quantized LPC parameters (typically represented as LSFs or LARs); (2) Excitation gain $G$; (3) 1-bit Voiced/Unvoiced (V/UV) decision flag; (4) Pitch period $T$ (sent only if voiced).
- **Encoder Pre-Emphasis Stage**: Speech signal $x[n]$ passes through a first-order FIR high-pass filter $y[n] = x[n] - \alpha\,x[n-1]$ with $\alpha \approx 0.9\text{--}0.97$. This compensates for the $-6\text{ dB/octave}$ glottal spectral tilt and radiation losses, boosting high-frequency formant energy.
- **Framing and Windowing**: Continuous speech is segmented into quasi-stationary frames of 20–30 ms (160–240 samples at 8 kHz sampling) and multiplied by a Hamming window $w[n]$ to minimize spectral leakage and boundary discontinuity artifacts.
- **Autocorrelation and Levinson-Durbin**: The windowed speech autocorrelation values $R(0), R(1), \dots, R(p)$ feed the Levinson-Durbin algorithm, which computes predictor coefficients $a_k$ and reflection coefficients $k_m$ recursively in $O(p^2)$ operations.
- **Parameter Transformation & Bit Packing**: Predictor coefficients are converted into bounded reflection coefficients ($k_m$), Log Area Ratios ($g_m$), or Line Spectral Frequencies ($\omega_i$) to guarantee stability after quantization, then multiplexed into the channel bitstream.
- **Decoder Synthesis Operations**: The decoder un-packs the bitstream, dequantizes parameters, generates the pulse train (at period $T$) or white noise, scales by $G$, excites the all-pole filter $1/A(z)$, and applies de-emphasis $\dfrac{1}{1 - \alpha z^{-1}}$ to output reconstructed speech.
- **Voicing Classification Principles**: Classification relies on distinct acoustic properties: voiced frames have high energy ($E = \sum x^2[n]$), low Zero-Crossing Rate (ZCR), strong autocorrelation peak at lag $T$ ($R(T)/R(0) \approx 1$), high prediction gain ($G_p \gt 6\text{ dB}$), and positive $R(1)/R(0)$; unvoiced frames exhibit low energy, high ZCR, no periodic correlation peak, and low prediction gain.
- **Perceptual Impact of Voicing Errors**: A voiced frame classified as unvoiced substitutes noise for pitch pulses, causing speech to sound whispery and hoarse; an unvoiced consonant classified as voiced injects periodic pulses, creating an unnatural, buzzy tone.

| Feature / Dimension | LPC Encoder (Analysis) | LPC Decoder (Synthesis) |
|---|---|---|
| **Primary Input** | Digital speech samples $x[n]$ (8 kHz) | Binary frame bitstream |
| **Primary Output** | Binary frame bitstream ($a_k$, $G$, $T$, V/UV) | Reconstructed digital speech $\hat{x}[n]$ |
| **Core Operation** | Feature extraction & parameter quantization | Excitation generation & recursive filtering |
| **Filters Employed** | Pre-emphasis ($1-\alpha z^{-1}$), inverse filter $A(z)$ | Synthesis filter $1/A(z)$, de-emphasis $\frac{1}{1-\alpha z^{-1}}$ |
| **Computational Complexity** | High ($R(i)$ computation, Levinson-Durbin, pitch search) | Very low (single all-pole recursive filter) |
| **Operating Domain** | Analysis-based open-loop parameter estimation | Synthesis-based acoustic reconstruction |

| Acoustic Feature | Voiced Speech (Vowels, Nasals) | Unvoiced Speech (Fricatives, Stops) |
|---|---|---|
| **Vocal Cord State** | Tightly tensioned, vibrating periodically | Relaxed and open; no periodic vibration |
| **Short-Time Energy ($E$)** | High and concentrated | Low and diffuse |
| **Zero-Crossing Rate (ZCR)** | Low (smooth, slow oscillations) | High (frequent sign changes, noise-like) |
| **Autocorrelation Peak $R(T)/R(0)$ ** | Prominent, sharp peak at pitch period $T$ | No significant secondary peak; decays rapidly |
| **First Correlation $R(1)/R(0)$ ** | Large, positive ($0.7\text{--}0.9$) | Near zero or negative |
| **Prediction Gain ($G_p$)** | High ($6\text{--}15\text{ dB}$, highly predictable) | Low ($0\text{--}3\text{ dB}$, non-predictable) |
| **Spectral Energy Distribution** | Dominant low-frequency harmonics (< 1 kHz) | Broadband high-frequency noise (> 2 kHz) |

> **Worked Example: Gain Calculation, Voicing Classification, and Bit Rate Budgets**

> 1. **Excitation Gain Calculation:** Given residual energy $E_2 = 3.0$ from order-2 Levinson-Durbin recursion.

> Excitation Gain $G = \sqrt{E_2} = \sqrt{3.0} \approx 1.732$.

> 2. **Voicing Classification on Frame A vs Frame B ($N=8$ samples):**

> **Frame A (Voiced-like):** $x_A = [2, 4, 6, 5, 3, 1, -1, -2]$. Energy $E = \sum x^2 = 96$; Signs $(+,+,+,+,+,+,-,-) \implies 1$ sign change $\implies ZCR = \frac{1}{8} = 0.125$.

> Adjacent product sum $R(1) = 81 \implies \frac{R(1)}{R(0)} = \frac{81}{96} = 0.8438$. Since $ZCR \lt 0.25$ and $\frac{R(1)}{R(0)} \gt 0.5 \implies$ Classified as **Voiced**.

> **Frame B (Unvoiced-like):** $x_B = [-2, -1, 1, -2, 3, 1, 2, -1]$. Energy $E = 25$; Signs $(-,-,+,-,+,+,+,-) \implies 4$ sign changes $\implies ZCR = \frac{4}{8} = 0.500$.

> Adjacent product sum $R(1) = -4 \implies \frac{R(1)}{R(0)} = \frac{-4}{25} = -0.160$. Since $ZCR \gt 0.25$ and $\frac{R(1)}{R(0)} \le 0.5 \implies$ Classified as **Unvoiced**.

> 3. **Standard Vocoder Bit Rates:**

> LPC-10 (FS-1015): 54 bits per frame of 180 samples at 8 kHz (duration $= 180/8000 = 0.0225\text{ s} = 22.5\text{ ms}$).

> $\text{Bit Rate} = \dfrac{54\text{ bits}}{0.0225\text{ s}} = 2400\text{ bps} = 2.4\text{ kbps}$.

> GSM Full-Rate (GSM 06.10): 260 bits per frame of 160 samples at 8 kHz (duration $= 160/8000 = 0.020\text{ s} = 20\text{ ms}$).

> $\text{Bit Rate} = \dfrac{260\text{ bits}}{0.020\text{ s}} = 13000\text{ bps} = 13.0\text{ kbps}$.

> Gain $G = 1.732$; Frame A is Voiced ($ZCR=0.125, R(1)/R(0)=0.844$), Frame B is Unvoiced ($ZCR=0.50, R(1)/R(0)=-0.16$); LPC-10 rate is 2.4 kbps, GSM rate is 13 kbps.

> **Mnemonic** Encoder steps **PFALCPGP**: **P**re-emphasis, **F**raming, **A**utocorrelation, **L**evinson-Durbin, **C**oefficient conversion, **P**itch/voicing, **G**ain, **P**acking. Voicing features **ZEAR**: **Z**CR, **E**nergy, **A**utocorrelation, **R**eflection $R(1)/R(0)$.

> **If asked for fewer marks:** 7.5/8 marks = draw Fig 3.15, Fig 3.17 and Fig 3.18, explain encoder and decoder blocks, and summarize voicing detection with the feature table; 5 marks = draw Fig 3.15, write the model equation, and give the voiced vs unvoiced feature table.

> **Quick recall** LPC model: $x[n] = \sum a_k x[n-k] + G u[n]$. Encoder extracts $a_k$, $G$, $T$, and V/UV flag using pre-emphasis, framing, autocorrelation, and Levinson-Durbin; decoder excites $1/A(z)$ with pitch pulses or white noise. Voiced speech exhibits low ZCR, high energy, and strong peak at lag $T$; unvoiced has high ZCR and noise-like ACF.

### Q10. Purpose of decomposing the total response into zero-input (ZI) and zero-state (ZS) responses in CELP codebook search; state-save method.

Unit IV · 15 marks · Very likely · Dec 2025 Gold paper Part B Q6(b); core syllabus topic on computational optimization of codebook search in CELP speech coders.

> **Definition:** In linear system theory, the **decomposition of total response** splits the output of the LPC synthesis filter into two additive components via the superposition principle: $y[n] = y_{ZIR}[n] + y_{ZSR}[n]$. The **Zero-Input Response (ZIR)** is the natural ringing produced by the filter's past memory states alone with zero excitation input. The **Zero-State Response (ZSR)** is the response produced by the candidate excitation codevector alone assuming zero initial filter memory. The **state-save method** is an alternative implementation that preserves initial filter memory $s_0$ across candidate trials, advancing filter state only once for the winning codevector.

**Fig 4.12 · Superposition: the memory alone gives the ZIR (computed once); the candidate input alone gives the ZSR; their sum is the full output**

Diagram labels: Memory y[−1] | Filter (input 0) | ZIR | Input c_k | Filter (state 0) | ZSR = H c_k | + | Full output | full output = zero-input response + zero-state response

Draw it: two rows of boxes. Top row: memory, filter (input 0), ZIR. Bottom row: input c_k, filter (state 0), ZSR = H c_k. Both rows meet at a + circle, then an arrow to Full output.

**Fig 4.11 · State-save flow: save once, restore for each candidate, pick the best, then advance the state with the winner only**

Diagram labels: Save filter state s0 | For candidate k: restore s0, filter c_k, compute error E_k | All candidates tried? (no: next k) | Pick the k with least E_k | Filter the winner from s0 with gain g | Store its last output as new state | Ready for next subframe

Draw it: oval (save), box (restore and filter), diamond (all candidates tried? with a note: no, next k), box (pick least error), box (filter the winner), highlighted box (new state), oval (ready).

- **Superposition Principle in CELP**: Because the LPC synthesis filter $1/A(z)$ and perceptual weighting filter $W(z)$ are linear time-invariant (LTI) systems, the total filtered speech vector for any candidate excitation equals the sum of the memory response and the excitation response: $y_k = y_{ZIR} + g\,y_{ZSR,k}$.
- **Computational Bottleneck of Naive Search**: A typical fixed codebook contains $2^7$ to $2^{10}$ (128 to 1024) candidate vectors per subframe. Filtering each candidate through the historical recursive filter from subframe start requires millions of multiply-accumulate (MAC) operations per second.
- **Invariance of the ZIR Component**: The Zero-Input Response depends solely on the filter internal state variables $\hat{x}[-1], \dots, \hat{x}[-p]$ remaining from the preceding subframe. Because this initial state is completely identical for all candidate codevectors within the current subframe, $y_{ZIR}$ is calculated exactly **once per subframe**.
- **Target Vector Transformation**: Subtracting the pre-computed ZIR from the perceptually weighted speech target $x$ produces a modified target: $x' = x - y_{ZIR}$. This strips historical memory entirely out of the candidate loop.
- **Zero-State Matrix Formulation**: With initial memory removed, the Zero-State Response for candidate codevector $c_k$ simplifies to a matrix-vector product $y_{ZSR,k} = H\,c_k$, where $H$ is an $N \times N$ lower-triangular Toeplitz convolution matrix constructed from the impulse response $h[n]$ of the weighted synthesis filter.
- **Gain Isolation & Scaling Integrity**: The codebook gain $g$ scales only the zero-state excitation response ($g H c_k$); it does **not** scale $y_{ZIR}$. Subtracting $y_{ZIR}$ from the target first ensures that candidate gain optimization does not artificially attenuate or amplify past signal continuity.
- **Closed-Form Optimal Gain & Search Criterion**: The subframe squared error is $E_k = \lVert x' - g\,H c_k \rVert^2 = x'^T x' - 2g\,x'^T y_k + g^2 y_k^T y_k$. Setting $\frac{\partial E_k}{\partial g} = 0$ yields: $g = \frac{x'^T y_k}{y_k^T y_k}, \qquad E_{min} = x'^T x' - \frac{(x'^T y_k)^2}{y_k^T y_k}$ The encoder searches for candidate $k$ maximizing $\dfrac{(x'^T y_k)^2}{y_k^T y_k}$ with $x'^T y_k \gt 0$.
- **Exact Mathematical Equivalence**: By linearity, the winning codevector selected by minimizing error against modified target $x'$ is mathematically identical to the codevector obtained by filtering each candidate through full historical memory.
- **State-Save Method Operational Mechanism**: Rather than computing ZIR, the state-save method saves the $p$ filter state values $s_0 = [\hat{x}[-1], \dots, \hat{x}[-p]]$ at subframe onset. For each candidate $c_k$, $s_0$ is restored, the candidate is filtered, error is evaluated, and state memory is discarded.
- **State Advancement with Winner Only**: In state-save, intermediate candidate states are never allowed to corrupt filter memory. Only after the optimal codevector $c_{winner}$ and gain $g$ are chosen is the filter advanced from $s_0$, and its final $p$ outputs stored as the initial state for the subsequent subframe.
- **Complexity Contrast**: State-save requires running an $N$ -sample recursive IIR filter for every candidate; ZI/ZS decomposition requires only zero-state FIR matrix-vector multiplications $H c_k$, which can be accelerated using recursive end-point updates or sparse/algebraic codebooks.

| Evaluation Dimension | State-Save Method | Zero-Input Zero-State (ZI/ZS) Method |
|---|---|---|
| **Memory Handling** | Saves state $s_0$; restores it before testing each candidate | Computes ZIR once per subframe; sets memory to zero for search |
| **Target Vector Used** | Raw weighted speech target $x$ | Modified target vector $x' = x - y_{ZIR}$ |
| **Per-Candidate Work** | Full recursive filtering over $N$ samples with state $s_0$ | Matrix-vector multiplication $y_k = H c_k$ (pure zero-state FIR) |
| **Scaling by Gain $g$ ** | Applies to candidate excitation inside recursive loop | Scales zero-state vector $H c_k$ only; $y_{ZIR}$ is unscaled |
| **Arithmetic Operations** | Higher (repeated recursive IIR filtering) | Substantially lower (ZIR computed once; fast FIR matrix search) |
| **Search Outcome** | Identical winning codevector $c_k$ and gain $g$ | Identical winning codevector $c_k$ and gain $g$ |

| Property | Zero-Input Response (ZIR) | Zero-State Response (ZSR) |
|---|---|---|
| **Source of Response** | Past filter memory states ($\hat{x}[-1], \dots, \hat{x}[-p]$) | Current subframe excitation codevector $c_k$ |
| **Input Condition** | Current input excitation is set strictly to zero ($u[n] = 0$) | Filter initial memory states are set strictly to zero ($s = 0$) |
| **Computation Frequency** | Evaluated once per subframe | Evaluated for every candidate codevector $k$ |
| **Mathematical Form** | Natural decaying ringing of the all-pole filter | Convolution matrix product $y_{ZSR,k} = H\,c_k$ |
| **Candidate Dependency** | Completely independent of candidate index $k$ | Directly determined by candidate codevector $c_k$ |

> **Worked Example: Superposition Verification and ZI/ZS Candidate Search**

> 1. **Superposition Verification on First-Order Filter:** Filter $y[n] = 0.5\,y[n-1] + u[n]$, initial memory $y[-1] = 2$, input vector $c = [1, 0, -1]$ ($N=3$).

> **Zero-Input Response ($u = [0, 0, 0]$, $y[-1] = 2$):**

> $y_{ZIR}[0] = 0.5(2) + 0 = 1.0$

> $y_{ZIR}[1] = 0.5(1.0) + 0 = 0.5$

> $y_{ZIR}[2] = 0.5(0.5) + 0 = 0.25 \implies y_{ZIR} = [1.0,\; 0.5,\; 0.25]$.

> **Zero-State Response ($c = [1, 0, -1]$, initial state $= 0$):**

> $y_{ZSR}[0] = 0.5(0) + 1 = 1.0$

> $y_{ZSR}[1] = 0.5(1.0) + 0 = 0.5$

> $y_{ZSR}[2] = 0.5(0.5) + (-1) = -0.75 \implies y_{ZSR} = [1.0,\; 0.5,\; -0.75]$.

> **Sum:** $y = y_{ZIR} + y_{ZSR} = [1.0+1.0,\; 0.5+0.5,\; 0.25-0.75] = [2.0,\; 1.0,\; -0.5]$.

> **Direct Filtering Check:** $y[0] = 0.5(2)+1 = 2.0$; $y[1] = 0.5(2)+0 = 1.0$; $y[2] = 0.5(1)-1 = -0.5$. Matches superposition exactly.

> 2. **ZI/ZS Codebook Search on Target $x = [1.5,\; 0.8,\; -0.2]$:**

> Modified Target: $x' = x - y_{ZIR} = [1.5 - 1.0,\; 0.8 - 0.5,\; -0.2 - 0.25] = [0.5,\; 0.3,\; -0.45]$. Energy $x'^T x' = 0.5^2 + 0.3^2 + (-0.45)^2 = 0.25 + 0.09 + 0.2025 = 0.5425$.

> **Candidate 1 ($c_1 = [1, 0, -1]$):** $y_1 = [1.0,\; 0.5,\; -0.75]$.

> $x'^T y_1 = (0.5)(1.0) + (0.3)(0.5) + (-0.45)(-0.75) = 0.5 + 0.15 + 0.3375 = 0.9875$.

> $y_1^T y_1 = 1.0^2 + 0.5^2 + (-0.75)^2 = 1.0 + 0.25 + 0.5625 = 1.8125$.

> Criterion $= \dfrac{(0.9875)^2}{1.8125} = \dfrac{0.97516}{1.8125} = 0.5380$; Optimal gain $g_1 = \dfrac{0.9875}{1.8125} = 0.5448$.

> Residual Error $E_1 = x'^T x' - \text{Criterion} = 0.5425 - 0.5380 = 0.0045$.

> **Candidate 2 ($c_2 = [0, 1, 0]$):** $y_2 = [0,\; 1.0,\; 0.5]$.

> $x'^T y_2 = (0.5)(0) + (0.3)(1.0) + (-0.45)(0.5) = 0 + 0.3 - 0.225 = 0.075$.

> $y_2^T y_2 = 0^2 + 1.0^2 + 0.5^2 = 1.25$.

> Criterion $= \dfrac{(0.075)^2}{1.25} = \dfrac{0.005625}{1.25} = 0.0045$; Optimal gain $g_2 = \dfrac{0.075}{1.25} = 0.0600$.

> Residual Error $E_2 = 0.5425 - 0.0045 = 0.5380$.

> Candidate $c_1$ wins with maximum criterion $0.5380$, optimal gain $g = 0.5448$, and minimum error $E = 0.0045$ (compared to $E_2 = 0.5380$ for $c_2$).

> **Mnemonic** "ZIR = Once, ZSR = Each": ZIR from memory is computed once per subframe; ZSR ($H c_k$) is evaluated for each candidate. State-Save: **SRCA** (Save state, Restore per candidate, Compare error, Advance with winner).

> **If asked for fewer marks:** 7.5/8 marks = define ZIR and ZSR, draw Fig 4.12 and Fig 4.11, explain the target modification $x' = x - y_{ZIR}$, solve the superposition numerical, and give the comparison table; 5 marks = define ZIR and ZSR with Fig 4.12, and provide the State-Save vs ZI/ZS comparison table.

> **Quick recall** Superposition decomposes filter response: $y = y_{ZIR} + y_{ZSR}$. ZIR depends only on historical memory (computed once); target becomes $x' = x - y_{ZIR}$; each candidate evaluates $y_{ZSR} = H c_k$ with optimal gain $g = x'^T y / y^T y$. State-save saves $s_0$, restores for each candidate, and advances state only for the winner.

### Q11. How does low-delay CELP differ from conventional CELP? Backward adaptation; ITU-T G.728.

Unit IV · 15 marks · Very likely · Dec 2025 Gold paper Part B Q7(a); core syllabus topic on low-delay speech coding architecture, backward adaptation mechanisms, and the ITU-T G.728 standard.

> **Definition: Low-Delay CELP (LD-CELP)** is a speech coding architecture specifically designed to achieve two-way conversational delay comparable to toll PCM (< 2 ms) by processing ultrashort 5-sample excitation vectors (0.625 ms) and eliminating forward frame buffering and look-ahead. **Backward adaptation** dynamically recomputes the LPC synthesis filter coefficients and excitation gains directly from past reconstructed speech and excitation signals available at both the transmitter and receiver. **ITU-T G.728** is the 16 kbps international standard implementation of LD-CELP.

**Fig 4.16 · The four parts of coding delay; LD-CELP removes the first two**

Diagram labels: Frame buffering (wait for a full frame) | Look-ahead (future samples) | Processing (search, bit packing) | Transmission (bits on the link)

Draw it: four boxes in a row, left to right: frame buffering, look-ahead, processing, transmission; mark the first two with a tick.

**Fig 4.17 · Forward adaptation sends its parameters; backward adaptation re-estimates them from past decoded speech at both ends**

Diagram labels: Forward: parameters are sent | Frame analysis | Bits: LPC + gain | Decoder uses bits | Backward: nothing is sent | Past decoded speech | Re-estimate LPC | Same on both sides

Draw it: two rows of three boxes. Top row labelled forward: frame analysis, bits, decoder. Bottom row labelled backward: past decoded speech, re-estimate, same on both sides.

**Fig 4.18 · LD-CELP loop: the synthesis filter comes from past decoded speech, so only the 10-bit index is sent for each vector**

Diagram labels: Past decoded speech | backward | LPC and gain re-estimated (every 2.5 ms) | Synthesis filter (50th order) | Search 5-sample vector

Draw it: four boxes in a row with the first arrow labelled backward; under the last box, write index out (10 bits).

**Fig 4.23 · G.728 structure: the synthesis filter and gain are adapted backward from decoded speech, so only the 10-bit index crosses the channel**

Diagram labels: Input speech | Search: shape + gain | Index out (10 bits) | Gain predictor | Backward LPC analysis | Index in | Codebook and gain | Synthesis filter | Postfilter | decoded speech

Draw it: top row of three boxes for the encoder search and index; bottom row of decoder boxes (index in, codebook and gain, synthesis filter, postfilter) left to right; two boxes above (gain predictor and backward LPC) with arrows down into the decoder and one arrow up from the synthesis filter output to backward LPC.

- **Four Pillars of Transmission Delay**: Total end-to-end delay consists of: (1) Frame buffering delay (waiting to accumulate 10–30 ms of samples); (2) Look-ahead delay (future samples required for windowing); (3) Processing delay (DSP computation); (4) Transmission delay (channel serialization). Algorithmic delay is the sum of buffering and look-ahead.
- **Conventional CELP Latency Bottleneck**: Standard forward-adaptive CELP codecs (FS-1016, G.729) require 10–30 ms frames plus 5 ms look-ahead, producing 15–35 ms algorithmic delay. While acceptable for broadcast streaming, this causes noticeable conversational echo, latency spikes, and degradation across multiple cellular-PSTN transcodings.
- **Ultrashort Vector Processing (0.625 ms)**: LD-CELP processes speech in tiny blocks of 5 samples. At an 8 kHz sampling rate, 5 samples span exactly $5 \times 0.125\text{ ms} = 0.625\text{ ms}$. Frame buffering delay is virtually eliminated.
- **Zero Look-Ahead Requirement**: Forward LPC windowing into future samples is abandoned; analysis is performed entirely on past speech samples, reducing look-ahead delay to zero.
- **Backward LPC Synthesis Filter**: Instead of calculating and transmitting LPC coefficients, a high-order (50th order) all-pole synthesis filter is re-estimated backward from past reconstructed speech every 4 vectors (20 samples = 2.5 ms) using a hybrid window and Levinson-Durbin recursion.
- **Why 50th Order LPC**: Conventional CELP uses order 10 with an explicit adaptive codebook (pitch predictor). G.728 cannot wait for pitch periods (2.5–20 ms) to search pitch lags; a 50th-order LPC filter simultaneously models vocal tract formant envelopes AND glottal pitch harmonics, eliminating the adaptive codebook.
- **Backward Gain Adaptation**: Excitation gain $g$ is predicted from previous quantized excitation gains using a 10th-order linear predictor operating on logarithmic gains. Since both transmitter and receiver maintain identical excitation histories, the gain predictor runs synchronously without side bits.
- **Perceptual Weighting Filter Adaptation**: In G.728, the 10th-order perceptual weighting filter $W(z) = \frac{A(z/\gamma_1)}{A(z/\gamma_2)}$ ($\gamma_1 = 0.9, \gamma_2 = 0.6$) is updated backward from unquantized input speech in the encoder.
- **10-Bit Bitstream Format**: Every 5-sample vector is coded into exactly 10 bits: 7 bits for the shape codebook (128 vectors) + 3 bits for the gain codebook (1 sign bit + 2 magnitude bits). Transmitted bit rate is $(10\text{ bits} / 0.625\text{ ms}) = 16\text{ kbps}$.
- **Decoder Postfiltering**: An adaptive postfilter at the decoder (short-term formant filter, long-term pitch filter, and spectral tilt compensator) attenuates inter-formant quantization noise, achieving toll quality (MOS $\gt 4.0$) matching 64 kbps G.711 PCM.
- **ITU-T G.114 Strict Compliance**: G.728 exhibits an algorithmic delay of only 0.625 ms and a total one-way coding delay under 2 ms, safely below the 150 ms threshold for interactive international calls.

| Feature / Parameter | Conventional CELP (e.g. FS-1016 / G.729) | Low-Delay CELP (ITU-T G.728) |
|---|---|---|
| **Operating Bit Rate** | 4.8 kbps (FS-1016) / 8.0 kbps (G.729) | 16.0 kbps |
| **Block / Vector Size** | 30 ms frame (FS-1016) / 10 ms (G.729) | 5 samples = 0.625 ms (no frame buffer) |
| **Algorithmic Delay** | 15 ms (G.729) to 35 ms (FS-1016) | 0.625 ms (< 2 ms one-way delay) |
| **LPC Adaptation Mode** | Forward (LPC calculated from current frame & sent) | Backward (re-estimated from past decoded speech) |
| **LPC Model Order** | Order $p = 10$ (short-term formants only) | Order $p = 50$ (captures formants + pitch harmonics) |
| **Pitch Modeling Mechanism** | Adaptive codebook (pitch lag $T$ & gain $\beta$ transmitted) | Absorbed into 50th-order LPC filter; no lag sent |
| **Gain Adaptation Mode** | Forward (gain codebook index transmitted) | Backward (10th-order log-gain predictor) |
| **Transmitted Side Information** | LPC parameters (LSFs), pitch lag, excitation gains | Zero side information (only 10-bit vector index sent) |

| Adaptation Strategy | Forward Adaptation | Backward Adaptation |
|---|---|---|
| **Information Source** | Current incoming unquantized speech frame | Past reconstructed speech and excitation signals |
| **Channel Overhead** | Requires transmission of parameter bits (side info) | Zero transmission overhead; parameters inferred |
| **Algorithmic Delay** | Requires frame accumulation and window look-ahead | Zero look-ahead; immediate sample-by-sample update |
| **Error Propagation** | Localized to current frame; channel errors don't drift | Channel errors can cause decoder state drift until reset |
| **Codec Examples** | G.711 (PCM), G.729 (CS-ACELP), AMR, GSM-EFR | G.726 (ADPCM), G.728 (LD-CELP) |

> **Worked Example: G.728 Operational Calculations and Delay Comparison**

> 1. **Bit Rate Derivation:** Speech sampled at $f_s = 8000\text{ Hz}$. Vector length $= 5\text{ samples}$.

> Vector duration $= \dfrac{5}{8000} = 0.000625\text{ s} = 0.625\text{ ms}$.

> Number of vectors per second $= \dfrac{8000}{5} = 1600\text{ vectors/s}$.

> Bits transmitted per vector $= 10\text{ bits}$ (7 bits shape $+ 3$ bits gain).

> $\text{Bit Rate} = 1600\text{ vectors/s} \times 10\text{ bits/vector} = 16000\text{ bps} = 16.0\text{ kbps}$.

> 2. **Algorithmic Delay Comparison:**

> **G.728:** Frame buffering $= 5\text{ samples} = 0.625\text{ ms}$; Look-ahead $= 0\text{ ms} \implies \text{Algorithmic delay} = 0.625\text{ ms}$.

> **G.729:** Frame buffering $= 10\text{ ms}$; Look-ahead $= 5\text{ ms} \implies \text{Algorithmic delay} = 10 + 5 = 15.0\text{ ms}$ (24 times higher).

> 3. **LPC Update Periodicity:** LPC coefficients re-estimated every 4 vectors $= 4 \times 5 = 20\text{ samples} = 2.5\text{ ms}$ (400 updates/second).

> G.728 bit rate is exactly 16 kbps; algorithmic delay is 0.625 ms (compared to 15 ms in G.729); LPC filter updates every 2.5 ms.

> **Mnemonic** LD-CELP core pillars **SBN**: **S**hort vectors (5 samples), **B**ackward adaptation (LPC & gain), **N**o look-ahead. Delay breakdown **FLPT**: **F**rame buffering, **L**ook-ahead, **P**rocessing, **T**ransmission.

> **If asked for fewer marks:** 7.5/8 marks = draw Fig 4.17 and Fig 4.23, explain backward adaptation of the 50th-order LPC filter and gain predictor, write the comparison table, and compute the 16 kbps bit rate; 5 marks = define LD-CELP, list the four components of coding delay (Fig 4.16), and give the conventional vs LD-CELP comparison table.

> **Quick recall** LD-CELP (G.728 @ 16 kbps) achieves 0.625 ms algorithmic delay using 5-sample vectors, backward 50th-order LPC filter (updated every 2.5 ms from past decoded speech), and backward 10th-order log-gain predictor; transmits only a 10-bit index (7 shape + 3 gain) per vector; zero look-ahead, no side information.

### Q12. Main components of the CELP decoder and how CELP decoding works; CELP encoder and analysis-by-synthesis; perceptual weighting.

Unit IV · 15 marks · Very likely · Dec 2025 Gold paper Part B Q7(b) and Part A; core syllabus topic on CELP decoder architecture, analysis-by-synthesis optimization loop, and psychoacoustic perceptual error weighting.

> **Definition:** The **CELP decoder** is the speech synthesis subsystem that unpacks received channel indices, reconstructs the excitation sequence $u[n] = \beta\,u[n-T] + g\,c_k[n]$ from adaptive and fixed codebooks, drives the all-pole synthesis filter $1/A(z)$, and applies postfiltering to produce natural speech. The **CELP encoder** operates via **analysis-by-synthesis (AbS)**, an optimization loop containing an internal replica of the decoder that searches for the codebook indices minimizing the error between original and synthesized speech after **perceptual weighting** $W(z)$.

**Fig 4.7 · Generic CELP decoder: unpack, decode LPC, fetch and scale the two codevectors, filter through 1/A(z), postfilter**

Diagram labels: Received bits | Unpack indices | LPC, lag T, k, gains | Decode LPC | LSF to a_k, interpolate | Fetch vectors | adaptive (lag T) and fixed c_k | Scale and add | u[n] = β·past + g·c_k | Synthesis filter 1 / A(z) | Postfilter | see Fig 4.8 | Output speech

Draw it: a vertical flow of eight shapes (oval for input, boxes for the middle steps, highlighted box for 1/A(z), oval for output) with arrows between them.

**Fig 4.8 · Adaptive postfilter chain at the decoder (applied to the output only, not inside the encoder's search loop)**

Diagram labels: Synthesised speech | Short-term postfilter | formant peaks | Long-term postfilter | pitch peaks | Tilt compensation | undo the tilt | Output

Draw it: five boxes left to right with arrows: synthesised speech, short-term postfilter, long-term postfilter, tilt compensation, output.

**Fig 4.4 · Closed-loop AbS: each candidate is synthesised, subtracted from the speech, weighted, and scored; the least-error candidate is kept**

Diagram labels: Candidate u_k | 1 / A(z) | − | W(z) | Min error | Speech x[n]

Draw it: candidate box, then 1/A(z) box, then a minus circle (with speech entering from below), then W(z), then Min error; a long feedback arrow from Min error back to the candidate box labelled "next k".

- **Decoder Functional Architecture**: The CELP decoder contains seven primary blocks: (1) Bitstream unpacker; (2) LSF parameter dequantizer and subframe interpolator; (3) Adaptive codebook buffer; (4) Fixed codebook lookup; (5) Gain multipliers; (6) All-pole synthesis filter $1/A(z)$; (7) Postfilter chain.
- **Excitation Reconstruction**: For each subframe, the total excitation vector is assembled as $u[n] = \beta\,u[n-T] + g\,c_k[n]$, where $u[n-T]$ is the pitch excitation fetched from the adaptive codebook buffer at lag $T$ scaled by $\beta$, and $c_k[n]$ is the innovation codevector scaled by fixed gain $g$.
- **Synthesis Filter Operation**: Excitation $u[n]$ drives the direct-form all-pole synthesis filter $H(z) = 1/A(z)$: $\hat{x}[n] = u[n] + \sum_{k=1}^{p} a_k\,\hat{x}[n-k]$, reconstructing speech formants.

**Adaptive Postfiltering Chain**: Applied strictly at the decoder output (never inside encoder):

  - **Short-Term Postfilter**: $\dfrac{A(z/\gamma_n)}{A(z/\gamma_d)}$ sharpens formant peaks and depresses inter-formant valleys, attenuating audible quantization noise.
  - **Long-Term Postfilter**: Comb filter reinforcing harmonic peaks at the pitch frequency.
  - **Tilt Compensation Filter**: First-order filter correcting low-pass spectral muffling.
- **Decoder Computational Simplicity**: The decoder performs NO codebook searches and NO perceptual weighting calculations; it executes simple vector fetches, multiplications, and linear recursive filtering ($< 5\%$ of encoder DSP load).
- **Encoder Analysis-by-Synthesis (AbS)**: Operates in a closed loop. For every candidate excitation, the encoder synthesizes candidate speech $\hat{x}_k[n] = u_k[n] * h[n]$, subtracts it from original speech $x[n]$, filters difference through $W(z)$, and selects candidate minimizing weighted error $E_k = \sum e_{w,k}^2[n]$.
- **Why Open-Loop Coding Fails**: Open-loop vocoders optimize residual error $e[n] = x[n] - \hat{x}[n]$ without verifying reconstructed speech; small time-domain residual errors can cause severe perceptual phase and timbre distortions in decoded speech.
- **Role of Perceptual Error Weighting**: Human auditory masking elevates the hearing threshold near high-energy formants (loud sounds mask neighboring quieter noise). An unweighted MSE criterion distributes quantization noise flatly across frequency, making noise in quiet spectral valleys between formants highly audible.
- **Perceptual Weighting Filter Transfer Function**: $W(z) = \dfrac{A(z)}{A(z/\gamma)} = \dfrac{1 - \sum a_k z^{-k}}{1 - \sum a_k \gamma^k z^{-k}}$ with $0 \lt \gamma \lt 1$ (typically $\gamma \approx 0.8\text{--}0.9$). Replacing $z$ with $z/\gamma$ pushes poles radially inward toward the origin, widening formant bandwidths.
- **De-Emphasis of Formants in Error**: $W(z)$ attenuates error energy at formant frequencies and amplifies error in spectral valleys. The encoder is forced to allocate precision to valleys, hiding quantization noise directly under formant peaks.
- **Sequential Subframe Search**: In each subframe, the encoder searches the adaptive codebook first to determine optimal lag $T$ and gain $\beta$, updates the target $x_2 = x - \beta y_T$, and then searches the fixed codebook for index $k$ and gain $g$.

| System Dimension | CELP Encoder | CELP Decoder |
|---|---|---|
| **Primary Task** | Closed-loop analysis-by-synthesis parameter search | Open-loop parametric speech synthesis |
| **Filters Active** | LPC inverse $A(z)$, Synthesis $1/A(z)$, Weighting $W(z)$ | Synthesis filter $1/A(z)$ and postfilter chain |
| **Codebook Operations** | Exhaustive / focused search over all candidates | Direct vector fetch using transmitted index $k$ |
| **Error Minimization** | Minimizes perceptually weighted squared error $E_w$ | None (purely feedforward synthesis) |
| **Computational Load** | Very high (matrix-vector products, inner products) | Very low (vector additions and recursive filter) |
| **Perceptual Weighting** | Essential core of the optimization loop | Not used (absent from decoder) |

| Coding Paradigm | Open-Loop Coding (LPC Vocoder) | Closed-Loop Coding (Analysis-by-Synthesis CELP) |
|---|---|---|
| **Error Domain** | Excitation / residual domain ($x[n] - \hat{x}_{pred}[n]$) | Perceptually weighted speech domain ($x[n] - \hat{x}_{synth}[n]$) |
| **Decoder in Loop** | No (parameter estimation decoupled from synthesis) | Yes (encoder contains a local synthesis replica) |
| **Search Mechanism** | None (deterministic mathematical parameter solve) | Codebook search testing multiple candidates |
| **Perceptual Modeling** | None (minimizes unweighted time-domain MSE) | Built-in psychoacoustic masking via $W(z)$ |
| **Decoded Speech Quality** | Synthetic, buzzy, mechanical (MOS 2.5–3.2) | Natural, toll quality (MOS 3.8–4.2) |

> **Worked Example: Weighting Filter Bandwidth Expansion and All-Pole Synthesis**

> 1. **Perceptual Weighting Filter Derivation:** Given order-2 LPC filter $A(z) = 1 - 0.75z^{-1} + 0.25z^{-2}$ and weighting factor $\gamma = 0.8$.

> Denominator polynomial: $A(z/\gamma) = 1 - 0.75(0.8)z^{-1} + 0.25(0.8^2)z^{-2} = 1 - 0.60z^{-1} + 0.16z^{-2}$.

> Weighting Transfer Function: $W(z) = \dfrac{1 - 0.75z^{-1} + 0.25z^{-2}}{1 - 0.60z^{-1} + 0.16z^{-2}}$.

> Impulse response $h_W[n]$ evaluated recursively:

> $h_W[0] = 1.0$

> $h_W[1] = -0.75 - (-0.60)(1.0) = -0.150$

> $h_W[2] = 0.25 + 0.60(-0.15) - 0.16(1.0) = 0.25 - 0.09 - 0.16 = 0.000$

> $h_W[3] = 0.60(0) - 0.16(-0.15) = 0.024 \implies h_W = [1.0,\; -0.15,\; 0.0,\; 0.024]$.

> 2. **Synthesis Filter Response to Scaled Impulse:** $y[n] = g\,u[n] + 0.75\,y[n-1] - 0.25\,y[n-2]$ with $g=2.0$ and $u = [1, 0, 0, 0, 0, 0]$.

> $y[0] = 2.0(1) = 2.0$

> $y[1] = 2.0(0) + 0.75(2.0) = 1.500$

> $y[2] = 0 + 0.75(1.50) - 0.25(2.0) = 1.125 - 0.50 = 0.625$

> $y[3] = 0 + 0.75(0.625) - 0.25(1.50) = 0.46875 - 0.375 = 0.0938$

> $y[4] = 0 + 0.75(0.09375) - 0.25(0.625) = 0.07031 - 0.15625 = -0.0859$

> $y[5] = 0 + 0.75(-0.08594) - 0.25(0.09375) = -0.06445 - 0.02344 = -0.0879$.

> Weighting filter $A(z/\gamma) = 1 - 0.6z^{-1} + 0.16z^{-2}$; synthesized speech samples are $[2.0,\; 1.50,\; 0.625,\; 0.0938,\; -0.0859,\; -0.0879]$.

> **Mnemonic** Decoder operations **LSFP**: **L**ookup codevectors, **S**cale by gains, **F**ilter through $1/A(z)$, **P**olish with postfilter. Analysis-by-Synthesis **TSWP**: **T**ry candidate, **S**ynthesize, **W**eigh error, **P**ick minimum.

> **If asked for fewer marks:** 7.5/8 marks = draw Fig 4.7 and Fig 4.4, explain decoder excitation reconstruction and postfilter stages, detail analysis-by-synthesis with $W(z)$ derivation, and work the synthesis numerical; 5 marks = draw Fig 4.7, give the encoder vs decoder table, and define perceptual weighting with $W(z)$.

> **Quick recall** Decoder rebuilds $u[n] = \beta u[n-T] + g c_k[n]$, synthesizes speech via $1/A(z)$, applies postfilters (short-term, long-term, tilt); never searches. Encoder uses Analysis-by-Synthesis: filters candidates, weights error with $W(z) = A(z)/A(z/\gamma)$ to hide noise under formants, transmits best indices and gains.

### Q13. Basic linear prediction and the normal equations; long-term and short-term prediction; what moving average prediction does.

Unit II · 15 marks · Likely · The paper with your own code asked "what does moving average prediction do" in Part A (Dec 2025 311505 A(f)). The derivation of the linear predictor is also asked in related signal-processing papers: "derive the equation for the forward linear prediction filter" (M.Tech Advanced DSP, May 2024 Q4(a), 15 marks), "explain forward linear prediction" (May 2025 Q5(b), 7.5 marks) and "what is the ARMA model" (May 2025 Part A (g)). The normal equations below are that derivation.

> **Definition: Linear prediction (LP)** estimates the current speech sample $x[n]$ as a linear combination of $p$ past samples: $\hat{x}[n] = \sum_{k=1}^{p} a_k\,x[n-k]$. Minimizing the mean squared prediction error yields the **normal equations (Yule-Walker equations)**. A complete speech coding system combines **short-term prediction** (modeling vocal tract formants) and **long-term prediction** (modeling pitch periodicity). **Moving average (MA) prediction** models the sample as a weighted sum of past prediction error excitation samples $e[n-k]$ using an all-zero FIR filter without feedback.

**Fig 2.1 · Linear Prediction Error Filter Block Diagram**

Diagram labels: x[n] | + | e[n] | Predictor P(z) | x̂[n]

Draw it: input x[n] going to summer, feedback loop to Predictor P(z) box producing x̂[n], error e[n] output.

**Fig 2.4 · Cascaded Short-Term and Long-Term Prediction Error Filter system**

Diagram labels: Speech x[n] | Short-Term Filter | A(z), order~10 | e[n] | Long-Term Filter | P(z), pitch period T | r[n] (Residual)

Draw it: horizontal cascade from Speech input x[n] through Short-Term Filter A(z), giving e[n], then Long-Term Filter P(z), giving the final residual r[n].

**Fig 2.15 · AR(1) uses the delayed OUTPUT (feedback loop), MA(1) uses the delayed INPUT (no feedback)**

Diagram labels: AR(1): feedback (IIR) | u[n] | x[n] | z−1 | ×a1 | + | x[n] = a1 x[n−1] + u[n] | MA(1): feed-forward (FIR) | ×b1 | x[n] = u[n] + b1 u[n−1]

Draw it: two small diagrams. AR: adder, output tapped back through z⁻¹ and a₁ into the adder. MA: input tapped before the adder through z⁻¹ and b₁ into the adder.

**Fig 2.16 · Impulse responses when both coefficients are 0.8: AR(1) decays forever, MA(1) stops after two samples**

Diagram labels: AR(1): h[n] = 0.8ⁿ, never ends | 1 | 0.8 | 0.64 | 0.51 | 0 | 2 | 3 | 4 | 5 | 6 | 7 | infinite, decays (IIR) | MA(1): h[n] = 1, 0.8, 0, 0 … ends | finite: q + 1 = 2 terms (FIR)

Draw it: two stem plots over eight samples on a time axis. Left: stems 1, 0.8, 0.64 … shrinking but never zero. Right: stems 1 and 0.8, then dots on the axis.

- **Linear Predictive Model Formulation**: Speech samples exhibit strong temporal correlation due to mechanical inertia of articulators. The predictor estimates sample $x[n]$ from $p$ immediate past samples: $\hat{x}[n] = a_1 x[n-1] + a_2 x[n-2] + \dots + a_p x[n-p]$.
- **Prediction Error Filter**: The prediction residual is $e[n] = x[n] - \hat{x}[n] = x[n] - \sum_{k=1}^p a_k x[n-k]$. In the $z$ -domain, $E(z) = A(z) X(z)$, where $A(z) = 1 - \sum_{k=1}^p a_k z^{-k}$ is the FIR prediction error filter.
- **Derivation of Normal Equations**: Total squared prediction error over a frame is $E = \sum_n e^2[n] = \sum_n \Big(x[n] - \sum_{k=1}^p a_k x[n-k]\Big)^2$. Setting partial derivatives with respect to each coefficient to zero, $\dfrac{\partial E}{\partial a_i} = 0$ for $i = 1, \dots, p$: $\sum_n \Big(x[n] - \sum_{k=1}^p a_k x[n-k]\Big) x[n-i] = 0 \implies \sum_{k=1}^p a_k \sum_n x[n-k] x[n-i] = \sum_n x[n] x[n-i]$ Substituting short-time autocorrelation $R(i-k) = \frac{1}{N}\sum_n x[n-k]x[n-i]$ yields the **Yule-Walker Normal Equations**: $\sum_{k=1}^{p} a_k\,R(i-k) = R(i), \quad i = 1, \dots, p$
- **Autocorrelation Toeplitz Structure**: Because $R(-m) = R(m)$, the $p \times p$ matrix is symmetric and Toeplitz (constant along all diagonals). Levinson-Durbin recursion solves it in $O(p^2)$ operations without general matrix inversion ($O(p^3)$).
- **Short-Term Prediction (STP)**: Uses near past samples ($x[n-1]$ to $x[n-p]$ with order $p \approx 10\text{--}16$) to model vocal tract acoustic resonances (formants). Operates on 20–30 ms windowed frames; filter transfer function is all-pole: $H(z) = G/A(z)$.
- **Long-Term Prediction (LTP)**: Models glottal pitch periodicity by predicting residual $e[n]$ from its value one pitch period earlier: $e[n] \approx \beta\,e[n-T]$, where $T$ is the pitch lag (20–160 samples at 8 kHz) and $\beta$ is the pitch gain. Long-term filter is $P(z) = 1 - \beta z^{-T}$.
- **Two-Stage Prediction Gain**: Short-term gain $G_{p,short} = 10\log_{10}\frac{\sigma_x^2}{\sigma_e^2}$ and long-term gain $G_{p,long} = 10\log_{10}\frac{\sigma_e^2}{\sigma_r^2}$ are additive in decibels: $G_{p,total} = G_{p,short} + G_{p,long} = 10\log_{10}\frac{\sigma_x^2}{\sigma_r^2} \ \text{dB}$
- **Moving Average (MA) Prediction Model**: While Autoregressive (AR) models use past output samples $x[n-k]$, a Moving Average (MA) model of order $q$ predicts the current sample from past excitation errors $e[n-k]$: $\hat{x}[n] = \sum_{k=1}^q b_k\,e[n-k]$.
- **Feed-Forward FIR Structure of MA**: MA filters contain no feedback loop ($H(z) = 1 + \sum b_k z^{-k}$). Its impulse response is strictly finite ($q+1$ nonzero terms: $h[n] = \{1, b_1, \dots, b_q, 0, \dots\}$), guaranteeing unconditional stability regardless of coefficient magnitudes.
- **Why AR Dominates Speech Modeling**: Speech formant resonances are sharp spectral peaks. All-pole AR filters create sharp peaks efficiently with very low order ($p \approx 10$). An all-zero MA filter creates broad dips (notches); synthesizing sharp peaks with an MA filter requires an impractically high order.
- **Role of MA in Speech Processing**: MA components model nasal anti-resonances (spectral zeros in /m/, /n/), high-frequency pre-emphasis ($1 - \alpha z^{-1}$), and the zeros of combined ARMA pole-zero systems.

| Model Category | Predictor Inputs Used | Filter Architecture | Impulse Response | Filter Stability | Spectral Shape Modeled Well |
|---|---|---|---|---|---|
| **Autoregressive (AR)** | Past outputs $x[n-k]$ | All-pole (IIR feedback) | Infinite decaying ($a_1^n$) | Requires poles inside $\|z\| \lt 1$ | Sharp resonant peaks (formants) |
| **Moving Average (MA)** | Past errors $e[n-k]$ | All-zero (FIR feedforward) | Finite ($q+1$ terms) | Unconditionally stable | Broad dips / notches (anti-resonances) |
| **ARMA (Pole-Zero)** | Past outputs + errors | Pole-zero (IIR + FIR) | Infinite decaying | Requires poles inside $\|z\| \lt 1$ | Both formant peaks and nasal nulls |

| Feature / Property | Short-Term Prediction (LPC) | Long-Term Prediction (LTP) |
|---|---|---|
| **Target Correlation** | Short-lag sample-to-sample correlation | Long-lag pitch period periodicity |
| **Acoustic Origin** | Vocal tract resonance geometry (formants) | Vocal fold glottal vibration cycle (pitch) |
| **Filter Order / Taps** | Order $p \approx 10\text{--}16$ coefficients | 1-tap (lag $T$, gain $\beta$) or 3-tap ($\beta_{-1}, \beta_0, \beta_1$) |
| **Operating Lag Range** | Nearby samples: 1 to $p$ samples (0.125–2 ms) | Distant samples: 20 to 160 samples (2.5–20 ms) |
| **Input Signal Operated On** | Original speech waveform $x[n]$ | Short-term LPC prediction residual $e[n]$ |
| **Prediction Error Filter** | $A(z) = 1 - \sum_{k=1}^p a_k z^{-k}$ | $P(z) = 1 - \beta z^{-T}$ |

> **Worked Example: Order-2 Yule-Walker Solution and Two-Stage Prediction Gain**

> 1. **Order-2 Normal Equations Solution:** Given autocorrelation values $R(0) = 5.0, R(1) = 3.0, R(2) = 1.0$.

> Set up matrix Yule-Walker equation: $\begin{bmatrix} 5.0 & 3.0 \\ 3.0 & 5.0 \end{bmatrix} \begin{bmatrix} a_1 \\ a_2 \end{bmatrix} = \begin{bmatrix} 3.0 \\ 1.0 \end{bmatrix}$

> Determinant: $\Delta = (5.0)(5.0) - (3.0)(3.0) = 25.0 - 9.0 = 16.0$.

> $a_1 = \dfrac{(3.0)(5.0) - (1.0)(3.0)}{16.0} = \dfrac{15.0 - 3.0}{16.0} = \dfrac{12.0}{16.0} = 0.75$.

> $a_2 = \dfrac{(5.0)(1.0) - (3.0)(3.0)}{16.0} = \dfrac{5.0 - 9.0}{16.0} = \dfrac{-4.0}{16.0} = -0.25$.

> Minimum residual error energy: $E_2 = R(0) - a_1 R(1) - a_2 R(2) = 5.0 - (0.75)(3.0) - (-0.25)(1.0) = 5.0 - 2.25 + 0.25 = 3.0$.

> 2. **Two-Stage Prediction Gain Addition:** Given speech variance $\sigma_x^2 = 100$, LPC residual $\sigma_e^2 = 10$, LTP final residual $\sigma_r^2 = 5$.

> $G_{p,short} = 10\log_{10}\left(\dfrac{100}{10}\right) = 10\log_{10}(10) = 10.0\text{ dB}$.

> $G_{p,long} = 10\log_{10}\left(\dfrac{10}{5}\right) = 10\log_{10}(2) = 10(0.30103) = 3.01\text{ dB}$.

> Total Prediction Gain: $G_{p,total} = 10.0 + 3.01 = 13.01\text{ dB}$. Direct check: $10\log_{10}\left(\frac{100}{5}\right) = 10\log_{10}(20) = 13.01\text{ dB}$.

> 3. **AR(1) vs MA(1) Impulse Response Contrast ($a_1 = b_1 = 0.8$):**

> AR(1) $x[n] = 0.8 x[n-1] + u[n] \implies h[n] = 0.8^n$: $\{1.0,\; 0.8,\; 0.64,\; 0.512,\; 0.4096, \dots\}$ (infinite decaying tail, IIR).

> MA(1) $x[n] = u[n] + 0.8 u[n-1] \implies h[n] = \{1.0,\; 0.8,\; 0,\; 0, \dots\}$ (finite 2 taps, FIR).

> Predictor coefficients: $a_1 = 0.75, a_2 = -0.25$, residual energy $E_2 = 3.0$; Two-stage gain $G_{p,total} = 10.0 + 3.01 = 13.01\text{ dB}$; AR(1) is infinite decaying while MA(1) terminates after 2 taps.

> **Mnemonic** "AR = Output feedback (Poles/Peaks); MA = Error feedforward (Zeros/Dips)". Prediction stages: "Short-term = Formants; Long-term = Pitch".

> **If asked for fewer marks:** 7.5/8 marks = derive the Normal Equations from MSE minimization, draw Fig 2.1 and Fig 2.4, solve the order-2 numerical, and explain the AR vs MA comparison table; 5 marks = define LP, write the Yule-Walker equations, and contrast short-term and long-term prediction.

> **Quick recall** LP estimates $\hat{x}[n] = \sum a_k x[n-k]$; MSE minimization yields normal equations $\sum a_k R(i-k) = R(i)$. Short-term LP ($p \approx 10$) models formants; long-term LP models pitch periodicity $T$; gains add in dB ($G_{total} = G_{short} + G_{long}$). MA prediction uses past errors $\sum b_k e[n-k]$, has finite impulse response (FIR), is unconditionally stable, and models spectral zeros.

### Q14. Adaptive and differential quantizers; vector quantization, LBG codebook design and codebook types.

Unit II · 15 marks · Likely · Not asked in the one Speech paper, but adaptive, differential and vector quantizers are all named in the Unit II syllabus, and Unit II needs about 1.5 Part B questions. Related communication papers ask the same ideas: DPCM at transmitter and receiver (B.Tech Analog and Digital Communication, May 2025 Q3(b), 10 marks), PCM vs DPCM vs DM (May 2023 Q4, 15 marks; Principles of Communication, May 2024 Q4), delta modulation and adaptive DM (Principles of Communication, May 2025 Q6(a), 8 marks), granular noise (May 2024 Part A (a)) and "why adaptive delta modulation" (Analog Communication, Dec 2025 Part A (j)).

> **Definition: Adaptive quantization** adjusts the quantizer step size $\Delta[n]$ dynamically to match the local variance of the speech signal. **Differential PCM (DPCM)** quantizes the prediction difference $e[n] = x[n] - \hat{x}[n]$ rather than raw speech samples, reducing signal dynamic range. **Vector Quantization (VQ)** maps a $k$ -dimensional block of samples $\mathbf{x} = [x_1, \dots, x_k]^T$ simultaneously to the closest codevector $\mathbf{y}_i$ in a codebook $C = \{\mathbf{y}_1, \dots, \mathbf{y}_N\}$, transmitting only index $i$. The **LBG algorithm** (Linde-Buzo-Gray / Generalized Lloyd Algorithm) is an iterative clustering procedure that designs an optimal codebook from training vectors.

**Fig 2.7 · Forward Adaptive (AQF) vs Backward Adaptive (AQB) Quantization**

Diagram labels: Forward Adaptive (AQF) | Frame Energy | Transmit Delta | Backward Adaptive (AQB) | Past Quant Output | Estimate Delta

Draw it: left block for AQF transmitting explicit step size Delta, right block for AQB estimating Delta from past output.

**Fig 2.8 · DPCM Encoder Block Diagram with Predictor in Feedback Loop**

Diagram labels: x[n] | + | Quantizer | I[n] | Predictor

Draw it: input summer computing error, Quantizer block, feedback loop from output to Predictor box back to summer.

**Fig 2.9 · Vector Quantization Encoder Codebook Search and Decoder Lookup**

Diagram labels: Vector x | VQ Encoder | Codebook Search | Index i | VQ Decoder | Lookup y_i

Draw it: input Vector x to VQ Encoder (Search), transmitting Index i to VQ Decoder (Lookup y_i).

**Fig 2.10 · Flowchart of the LBG (Generalized Lloyd) Codebook Design Algorithm**

Diagram labels: Initial Codebook C0 | Partition training vectors into Voronoi regions R_i | Update codevectors: y_i = centroid of region R_i | Compute total average distortion D | (D_old - D_new) / D_old < ε? | Stop (Final Codebook)

Draw it: vertical flow from Initial Codebook to Partitioning to Centroid Update to Distortion Check decision diamond.

- **Motivation for Adaptive Quantization**: Speech displays an extensive dynamic range (30–40 dB between stressed vowels and weak consonants). Fixed uniform quantizers suffer from severe granular noise during quiet passages and slope overload clipping during loud phonemes.
- **Forward Adaptive Quantization (AQF)**: Computes variance $\sigma^2$ across an entire input speech frame (160–240 samples), computes optimal step size $\Delta = c \cdot \sigma$, quantizes samples, and explicitly transmits $\Delta$ as side information to the decoder.
- **Backward Adaptive Quantization (AQB)**: Adjusts step size $\Delta[n] = \Delta[n-1] \cdot M(|I[n-1]|)$ recursively based on previous quantized output levels using multiplier tables. Requires zero side information, but channel bit errors cause step-size mistracking.
- **Differential PCM (DPCM) Concept**: Highly correlated consecutive samples ($R(1)/R(0) \approx 0.85$) share significant mutual information. By predicting sample $\hat{x}[n] = \sum a_k \tilde{x}[n-k]$ and quantizing the prediction error $e[n] = x[n] - \hat{x}[n]$, the variance of the signal presented to the quantizer is reduced by 6–12 dB (saving 1–2 bits per sample).
- **Predictor in the Feedback Loop**: The encoder predictor MUST be fed with reconstructed speech $\tilde{x}[n] = \hat{x}[n] + \hat{e}[n]$ (where $\hat{e}[n]$ is the quantized error), not raw unquantized speech $x[n]$. This ensures encoder and decoder predictors maintain identical internal states, preventing quantization error accumulation.

**Delta Modulation (DM)**: the simplest differential quantizer, a 1-bit DPCM.

  - **How it works:** the predictor is just the previous reconstructed sample, and the quantizer has two levels, $+\Delta$ and $-\Delta$. Each sample sends one bit: 1 if the input is above the staircase (step up), 0 if below (step down).
  - **Bit rate:** one bit per sample, so bit rate = $f_s$. DM must sample far above the Nyquist rate (heavy oversampling) for the staircase to keep up.
  - **Slope overload noise:** when the input rises or falls faster than the staircase can climb, the staircase lags behind. It is avoided when $\Delta f_s \ge \max|dx/dt|$; for $x(t) = A\sin(2\pi f_m t)$ that means $\Delta f_s \ge 2\pi f_m A$.
  - **Granular noise:** when the input is nearly flat, the staircase keeps hunting $+\Delta, -\Delta$ around it. A larger $\Delta$ makes this worse.
  - **The conflict:** a large $\Delta$ cures slope overload but raises granular noise; a small $\Delta$ does the opposite. One fixed step cannot fix both.
  - **Adaptive Delta Modulation (ADM):** changes $\Delta$ as it goes. When consecutive bits are the same (input is climbing steeply) the step grows, for example $\Delta_n = 1.5\,\Delta_{n-1}$; when bits alternate (input is flat) the step shrinks, $\Delta_n = \Delta_{n-1}/1.5$. This reduces both kinds of noise.
  - **DM vs PCM:** DM is far simpler (one comparator, one bit per sample, no word framing) but needs a much higher sampling rate for the same quality.
- **Adaptive Differential PCM (ADPCM)**: Blends backward adaptive step sizing with a backward adaptive linear predictor (e.g. ITU-T G.726 @ 32 kbps with 2 poles and 6 zeros), delivering toll quality at 32 kbps without transmitting side bits.
- **Shannon's Vector Quantization Foundation**: Shannon's Rate-Distortion Theorem proves that coding vectors of samples always achieves lower average distortion than scalar quantization at the same bit rate, because VQ exploits: (1) Linear/nonlinear correlation among components; (2) Multi-dimensional sphere-packing efficiency; (3) Non-spherical vector probability density functions.

**VQ Distortion Measures**: Distance between input vector $\mathbf{x}$ and codevector $\mathbf{y}_i$ is evaluated via:

  - **Squared Euclidean Distance**: $d(\mathbf{x}, \mathbf{y}) = \lVert \mathbf{x} - \mathbf{y} \rVert^2 = \sum_{j=1}^k (x_j - y_j)^2$.
  - **Weighted Euclidean Distance**: $d(\mathbf{x}, \mathbf{y}) = (\mathbf{x} - \mathbf{y})^T \mathbf{W} (\mathbf{x} - \mathbf{y})$.
  - **Itakura-Saito Distance**: Measures spectral log-likelihood ratios for LPC vectors.

**LBG Codebook Design Algorithm**: Alternates two optimality conditions until fractional distortion reduction drops below threshold $\epsilon$:

  1. **Nearest-Neighbor Partitioning**: Assign each training vector $\mathbf{x}_m$ to Voronoi partition $R_i$ if $d(\mathbf{x}_m, \mathbf{y}_i) \le d(\mathbf{x}_m, \mathbf{y}_j)$ for all $j \ne i$.
  2. **Centroid Updating**: Recompute each codevector as the mathematical centroid (center of mass) of all training vectors falling into its partition: $\mathbf{y}_i^* = \dfrac{1}{|R_i|}\sum_{\mathbf{x} \in R_i} \mathbf{x}$.
- **LBG Initialization by Splitting**: Starts with an initial 1-vector codebook (overall centroid of all training data), splits it into two vectors $\mathbf{y} \pm \mathbf{\delta}$, runs LBG to convergence, and repeats binary splitting until desired codebook size $N = 2^B$ is reached.

**Structured VQ Architectures**:

  - **Full-Search VQ**: Unstructured codebook; exhaustively tests all $N$ vectors ($O(N)$ complexity); optimal distortion but high memory.
  - **Tree-Structured VQ (TSVQ)**: Organizes codevectors into a binary tree; search tests 2 branches per level ($O(\log_2 N)$ complexity); slightly sub-optimal distortion.
  - **Multistage VQ (MSVQ)**: Quantizes coarse vector first, then quantizes the residual vector in sequential stages; reduces codebook storage dramatically.
  - **Split VQ**: Splits a high-dimensional vector (e.g. 10th-order LSF) into smaller sub-vectors (e.g. $4+3+3$) quantized by separate codebooks; standard in modern cellular codecs.

| Quantization Scheme | Core Operating Principle | Side Information Sent | Algorithmic Delay | Computational Cost | Speech Codec Usage |
|---|---|---|---|---|---|
| **Forward Adaptive (AQF)** | Step size $\Delta$ computed from frame variance $\sigma^2$ | Yes ($\Delta$ transmitted) | Frame delay (20–30 ms) | Low (variance sum) | Sub-band coders |
| **Backward Adaptive (AQB)** | Step size $\Delta[n]$ updated from past output levels | None (zero side bits) | Zero (sample-by-sample) | Very low (table lookup) | ITU-T G.726 ADPCM |
| **Differential PCM (DPCM)** | Quantizes error $e[n] = x[n] - \hat{x}[n]$ with feedback loop | Depends on adaptation | Zero to subframe | Moderate (linear predictor) | ADPCM cordless phones |
| **Delta Modulation (DM)** | 1-bit DPCM: step $+\Delta$ or $-\Delta$ after the previous sample | None | Zero (sample-by-sample) | Very low (one comparator) | Simple low-cost voice links |
| **Vector Quantization (VQ)** | Maps $k$ -dimensional vector to nearest codevector | Only codebook index $i$ | Block buffering ($k$ samples) | High (codebook search) | CELP fixed/LPC codebooks |

| Codebook Architecture | Search Complexity | Memory Requirement | Distortion Quality | Primary Application |
|---|---|---|---|---|
| **Full-Search (Unstructured)** | $O(N)$ (High — tests all entries) | $O(N \cdot k)$ floats | Optimal (lowest MSE) | Small codebooks ($N \le 128$) |
| **Tree-Structured (TSVQ)** | $O(\log_2 N)$ (Very low — binary tree) | $O(2N \cdot k)$ floats | Slightly sub-optimal | Fast real-time searching |
| **Multistage (MSVQ)** | $O(M \cdot N^{1/M})$ (Low) | Very low (sum of small tables) | Sub-optimal (structural constraint) | Large codebooks at low complexity |
| **Split VQ** | Low (independent sub-vector search) | Very low ($k_1 N_1 + k_2 N_2$) | Near-optimal for independent bands | LPC / LSF parameter quantization |

> **Worked Example: LBG 2D Centroid Update and Uniform SQNR Calculations**

> 1. **LBG 2D Centroid Update:** Given 4 training vectors: $P_1(1,2), P_2(2,4), P_3(7,8), P_4(9,10)$.

> Initial overall centroid: $C = \left(\dfrac{1+2+7+9}{4},\; \dfrac{2+4+8+10}{4}\right) = \left(\dfrac{19}{4},\; \dfrac{24}{4}\right) = (4.75,\; 6.0)$.

> Binary split produces two initial test codevectors: $C_1 = (4.0,\; 5.0)$ and $C_2 = (5.0,\; 7.0)$.

> **Nearest-Neighbor Partitioning (Squared Euclidean Distance):**

> $d(P_1, C_1) = (1-4)^2 + (2-5)^2 = 9 + 9 = 18$; \quad $d(P_1, C_2) = (1-5)^2 + (2-7)^2 = 16 + 25 = 41 \implies P_1 \in R_1$.

> $d(P_2, C_1) = (2-4)^2 + (4-5)^2 = 4 + 1 = 5$; \quad $d(P_2, C_2) = (2-5)^2 + (4-7)^2 = 9 + 9 = 18 \implies P_2 \in R_1$.

> $d(P_3, C_1) = (7-4)^2 + (8-5)^2 = 9 + 9 = 18$; \quad $d(P_3, C_2) = (7-5)^2 + (8-7)^2 = 4 + 1 = 5 \implies P_3 \in R_2$.

> $d(P_4, C_1) = (9-4)^2 + (10-5)^2 = 25 + 25 = 50$; \quad $d(P_4, C_2) = (9-5)^2 + (10-7)^2 = 16 + 9 = 25 \implies P_4 \in R_2$.

> **Centroid Update:**

> $C_1^* = \left(\dfrac{1+2}{2},\; \dfrac{2+4}{2}\right) = (1.5,\; 3.0)$.

> $C_2^* = \left(\dfrac{7+9}{2},\; \dfrac{8+10}{2}\right) = (8.0,\; 9.0)$.

> 2. **Uniform Quantizer SQNR and Companding:**

> For a $B=3$ bit uniform quantizer ($L = 2^3 = 8$ levels) on a full-scale sinusoid:

> $SQNR \approx 6.02B + 1.76 = 6.02(3) + 1.76 = 18.06 + 1.76 = 19.82\text{ dB}$.

> Logarithmic $\mu$ -law compression ($\mu = 255$) on normalized sample $x = 0.5$:

> $C(0.5) = \dfrac{\ln(1 + 255 \times 0.5)}{\ln(1 + 255)} = \dfrac{\ln(128.5)}{\ln(256)} = \dfrac{4.8559}{5.5452} = 0.8757$.

> Updated LBG centroids: $C_1^* = (1.5, 3.0)$ and $C_2^* = (8.0, 9.0)$; 3-bit uniform quantizer SQNR is 19.82 dB; $\mu$ -law compressed value for $x=0.5$ is 0.8757.

> **Worked Example: DM slope overload**

> A tone $x(t) = 1\sin(2\pi \times 1000\,t)$ V is delta-modulated at $f_s = 64$ kHz. Find the smallest step size that avoids slope overload.

> Steepest slope of the input: $\max|dx/dt| = 2\pi f_m A = 2\pi \times 1000 \times 1 = 6283$ V/s.

> The staircase can climb $\Delta f_s$ per second, so we need $\Delta \times 64000 \ge 6283$.

> $\Delta_{min} = \dfrac{6283}{64000} = 0.0982$ V.

> Step size Δ ≥ 0.0982 V (about 98 mV). A bigger step avoids slope overload but adds granular noise.

> **Mnemonic** LBG iterative design **PIC**: **P**artition (Voronoi nearest-neighbor), **I**terate (Centroid update), **C**heck convergence ($\epsilon$). DPCM principle: "Difference in, Reconstructed out".

> **If asked for fewer marks:** 7.5/8 marks = draw Fig 2.7, Fig 2.8, Fig 2.10, explain DPCM feedback loop and the LBG algorithm steps, work the LBG numerical, and give the codebook comparison table; 5 marks = define AQF, AQB, DPCM, and VQ, and draw Fig 2.8 and Fig 2.9.

> **Quick recall** AQF transmits explicit step size; AQB estimates step size from past codes without side info; DPCM quantizes difference $e[n] = x[n] - \hat{x}[n]$ with predictor in feedback loop; VQ blocks samples into vectors, achieving lower distortion via LBG codebook design (partition, centroid update, convergence check).

### Q15. Spectral distortion measures; quantization of reflection coefficients and log area ratios; bit allocation; LSF quantization.

Unit III · 15 marks · Syllabus gap · Core syllabus topic on objective distortion metrics, reflection and log area ratio quantization, optimal bit budgeting, and line spectral frequency quantization.

> **Definition: Spectral Distortion (SD)** is the root-mean-square difference in decibels between the original and quantized LPC power spectra across frequency. **Reflection coefficients ($k_m$)** are bounded intermediate parameters from Levinson-Durbin recursion ($|k_m| \lt 1$ guarantees filter stability). The **Log Area Ratio (LAR)** is an unbounded nonlinear transform $g_m = \log_{10}\frac{1+k_m}{1-k_m}$ that spreads reflection coefficients near $\pm 1$ where the filter is most sensitive. **Bit allocation** distributes a finite total bit budget among parameter quantizers to minimize overall distortion. **LSF quantization** quantizes line spectral frequencies while enforcing an ordering safeguard to preserve filter stability.

**Fig 3.3 · Original and quantized LPC envelopes (dB against frequency): the two curves differ by only 0.14 to 0.52 dB at the five points**

Diagram labels: +8 | 0 dB | -8 | 0 | π/4 | π/2 | 3π/4 | π | frequency ω (rad/sample) | solid: original, a1 = 0.7321 | dashed: quantized, a1 = 0.7

Draw it: axes with 0 to π on x and -8 to +8 dB on y; draw the solid curve (starts near +5.7 dB at 0, falls to about -6 dB at π), then a dashed curve just below it.

**Fig 3.6 · Log area ratio against reflection coefficient:, shown for from -0.95 to 0.95 (marked points:)**

Diagram labels: +2 | 0 | -2 | k = -1 | -0.5 | 0.5 | 1 | steep as |k| goes to 1 | flat near k = 0 | g = \log_{10}\frac{1+k}{1-k} | k | k = -0.5, 0.5, 0.9

Draw it: S-shaped curve through the origin, rising slowly near the middle and steeply near both ends; mark k = 0.5 and k = 0.9.

**Fig 3.7 · GSM full-rate LAR block: 8 LARs, 36 bits in total (6+6+5+5+4+4+3+3)**

Diagram labels: LAR 1 | 6 bits | LAR 2 | LAR 3 | 5 bits | LAR 4 | LAR 5 | 4 bits | LAR 6 | LAR 7 | 3 bits | LAR 8

Draw it: two rows of four boxes; the top row has 6, 6, 5, 5 bits and the bottom row has 4, 4, 3, 3 bits; write the bits in each box.

**Fig 3.14 · Stability safeguard after LSF quantization: clip, sort, enforce a minimum gap**

Diagram labels: Start: quantized LSF vector | Clip each value to [g, π − g] (range) | Sort in ascending order (order) | Push neighbours apart by at least g (spacing) | Stop: stable LSF set | g

Draw it: vertical flow of five boxes, two ovals at the ends; the spacing box highlighted.

- **Spectral Distortion Formulation**: Evaluates the objective root-mean-square distance between unquantized power spectrum $S(f)$ and quantized power spectrum $\hat{S}(f)$ in dB: $SD = \sqrt{\frac{1}{f_2 - f_1}\int_{f_1}^{f_2} \Big[10\log_{10} S(f) - 10\log_{10} \hat{S}(f)\Big]^2 df} \ \text{dB}$ In discrete form over $N$ frequency evaluation bins: $SD = \sqrt{\frac{1}{N}\sum_{k=1}^N \Big[10\log_{10} S(k) - 10\log_{10} \hat{S}(k)\Big]^2} \text{ dB}$.

**Paliwal & Atal Transparency Criteria (1993)**: Quantization is perceptually transparent (indistinguishable from unquantized LPC) if:

  1. Average Spectral Distortion $\le 1.0\text{ dB}$;
  2. Fewer than $2\%$ of outlier frames exhibit $2\text{ dB} \lt SD \le 4\text{ dB}$;
  3. Strictly $0\%$ outlier frames exhibit $SD \gt 4.0\text{ dB}$.

**Alternative Spectral Distortion Metrics**:

  - **Log Spectral Distance (LSD)**: Non-scaled natural log difference: $\sqrt{\frac{1}{N}\sum (\ln S_1 - \ln S_2)^2}$.
  - **Itakura-Saito Distance**: Asymmetric cross-entropy ratio: $d_{IS} = \frac{1}{N}\sum \Big(\frac{S_1}{S_2} - \ln\frac{S_1}{S_2} - 1\Big)$.
  - **Cepstral Distance (CD)**: Euclidean distance between cepstral coefficients: $CD = \sqrt{\sum_{i=1}^M (c_1(i) - c_2(i))^2}$.
- **Direct $a_k$ Quantization Pitfalls**: Direct predictor coefficients $a_k$ are unbounded, have non-uniform spectral sensitivity, and small rounding errors easily shift poles outside the unit circle ($|z| \ge 1$), resulting in catastrophic filter instability.
- **Reflection Coefficients ($k_m$) Properties**: Produced by Levinson-Durbin recursion; strictly bounded in $(-1, +1)$; filter is stable if and only if all $|k_m| \lt 1$. Physical interpretation corresponds to acoustic tube cross-sectional reflection: $k_m = \dfrac{A_m - A_{m+1}}{A_m + A_{m+1}}$.
- **Log Area Ratio Non-Linear Transformation**: $g_m = \log_{10}\left(\dfrac{1 + k_m}{1 - k_m}\right)$ with inverse $k_m = \dfrac{10^{g_m} - 1}{10^{g_m} + 1}$.
- **High Sensitivity Near Boundaries**: The derivative $\dfrac{dg_m}{dk_m} = \dfrac{2}{\ln 10\,(1 - k_m^2)}$ approaches infinity as $|k_m| \to 1$. Uniform quantization of LAR automatically yields non-uniform, ultra-fine quantization of $k_m$ near stability boundaries $\pm 1$ where human ear formant sensitivity is greatest.
- **GSM Full-Rate LAR Bit Allocation**: In GSM 06.10, the 8 LARs receive non-uniform bit allocation: LAR 1–2 (6 bits each), LAR 3–4 (5 bits each), LAR 5–6 (4 bits each), LAR 7–8 (3 bits each) = 36 bits per 20 ms frame ($1.8\text{ kbps}$).
- **High-Rate Optimal Bit Allocation Rule**: Distributes total budget $B_{total} = M \bar{b}$ across $M$ parameters using their variances $\sigma_i^2$: $b_i = \bar{b} + \frac{1}{2}\log_2\left(\frac{\sigma_i^2}{G}\right), \qquad G = \left(\prod_{j=1}^M \sigma_j^2\right)^{1/M}$ High-variance or high-sensitivity parameters receive proportionally more bits; each extra bit cuts quantization noise power by 4 ($\approx 6\text{ dB}$).
- **Factors Governing Bit Allocation (EPEB)**: **E**nergy (higher variance parameters require more bits); **P**erception (formant frequencies receive priority); **E**rror sensitivity (filter stability critical parameters); **B**andwidth (total bit budget limit).
- **LSF Quantization & Stability Safeguard**: Line Spectral Frequencies $\omega_i \in (0, \pi)$ have localized spectral sensitivity and interpolate smoothly. Quantization can scramble frequency ordering; the decoder applies a three-step safeguard: (1) Clip frequencies to $[g, \pi - g]$; (2) Sort into strict monotonic ascending order $\omega_1 \lt \omega_2 \lt \dots \lt \omega_p$; (3) Enforce a minimum separation gap $g$ (e.g. 50 Hz) between adjacent frequencies.

| Parameter Representation | Numerical Range | Stability Guarantee After Quantization | Spectral Sensitivity | Primary Codec Applications |
|---|---|---|---|---|
| **Direct Predictor $a_k$ ** | Unbounded ($-\infty, +\infty$) | Not guaranteed (poles can cross $\|z\|=1$) | Extreme / Non-linear | Mathematical analysis only; never quantized |
| **Reflection Coeffs $k_m$ ** | Bounded: $(-1, +1)$ | Guaranteed if clipped to $\|k_m\| \lt 1$ | High near $\|k_m\| \to 1$ | Early LPC vocoders (LPC-10) |
| **Log Area Ratios $g_m$ ** | Clipped practical: $[-2, +2]$ | Guaranteed via inverse $k_m$ map | Perceptually linear | GSM Full-Rate (GSM 06.10 @ 13 kbps) |
| **Line Spectral Frequencies $\omega_i$ ** | Strictly bounded: $(0, \pi)$ | Guaranteed by sorting: $0 \lt \omega_1 \dots \lt \pi$ | Localized & well-behaved | Modern standards: G.729, AMR, AMR-WB, MELP |

| Metric Name | Mathematical Formula | Symmetry | Primary Use Case |
|---|---|---|---|
| **Spectral Distortion (SD)** | $\sqrt{\frac{1}{N}\sum [10\log_{10} S(k) - 10\log_{10}\hat{S}(k)]^2}\text{ dB}$ | Symmetric | LPC filter transparency benchmark |
| **Log Spectral Distance (LSD)** | $\sqrt{\frac{1}{N}\sum [\ln S(k) - \ln\hat{S}(k)]^2}$ | Symmetric | Speech coding objective evaluation |
| **Itakura-Saito Distance ($d_{IS}$)** | $\frac{1}{N}\sum [\frac{S(k)}{\hat{S}(k)} - \ln\frac{S(k)}{\hat{S}(k)} - 1]$ | Asymmetric | Speech enhancement & synthesis |
| **Cepstral Distance ($CD$)** | $\sqrt{\sum_{i=1}^M (c_1(i) - c_2(i))^2}$ | Symmetric | Speaker recognition & vector quantization |

> **Worked Example: SD Computation, LAR Sensitivity, and Optimal Bit Allocation**

> 1. **Spectral Distortion on 5-Point Spectrum:** Original $a_1 = 0.7321, a_2 = -0.25$ vs quantized $\hat{a}_1 = 0.70, \hat{a}_2 = -0.25$.

> Log spectral differences at 5 frequency points $\omega = (0, \pi/4, \pi/2, 3\pi/4, \pi)$:

> Differences in dB: $\Delta = [0.5223,\; 0.1511,\; -0.1857,\; -0.1570,\; -0.1418]\text{ dB}$.

> Squared differences: $\Delta^2 = [0.2728,\; 0.0228,\; 0.0345,\; 0.0246,\; 0.0201]$. Sum $= 0.3749$.

> $SD = \sqrt{\dfrac{0.3749}{5}} = \sqrt{0.07498} = 0.2738\text{ dB}$. Since $0.2738\text{ dB} \ll 1.0\text{ dB}$, this frame satisfies the transparency threshold.

> 2. **LAR Non-Linear Sensitivity Mapping:**

> For $k_1 = 0.6$: $g_1 = \log_{10}\left(\dfrac{1+0.6}{1-0.6}\right) = \log_{10}(4.0) = 0.6021$. Inverse: $\dfrac{10^{0.6021}-1}{10^{0.6021}+1} = \dfrac{3.0}{5.0} = 0.6$.

> For $k_2 = -0.25$: $g_2 = \log_{10}\left(\dfrac{0.75}{1.25}\right) = \log_{10}(0.60) = -0.2218$.

> Derivative sensitivity: $\dfrac{dg}{dk}\Big|_{k=0} = \dfrac{2}{\ln 10 (1-0)} = 0.8686$; \quad $\dfrac{dg}{dk}\Big|_{k=0.9} = \dfrac{2}{\ln 10 (1-0.81)} = \dfrac{2}{2.3026 \times 0.19} = 4.5715$.

> A step of $\Delta g = 0.1$ corresponds to $\Delta k = 0.1 / 0.8686 = 0.1151$ at $k=0$, but $\Delta k = 0.1 / 4.5715 = 0.0219$ at $k=0.9$ (over 5 times finer!).

> 3. **Optimal High-Rate Bit Allocation ($M=4$ parameters, Total $= 12$ bits, $\bar{b}=3$):**

> Variances: $\sigma_1^2 = 9.0, \sigma_2^2 = 3.0, \sigma_3^2 = 1.0, \sigma_4^2 = 0.5$.

> Geometric Mean $G = (9.0 \times 3.0 \times 1.0 \times 0.5)^{1/4} = (13.5)^{0.25} = 1.9168$.

> Real-valued bits $b_i = 3 + 0.5\log_2(\sigma_i^2 / 1.9168)$:

> $b_1 = 3 + 0.5\log_2(4.6953) = 3 + 0.5(2.2312) = 4.1156$

> $b_2 = 3 + 0.5\log_2(1.5651) = 3 + 0.5(0.6462) = 3.3231$

> $b_3 = 3 + 0.5\log_2(0.5217) = 3 + 0.5(-0.9387) = 2.5306$

> $b_4 = 3 + 0.5\log_2(0.2608) = 3 + 0.5(-1.9387) = 2.0306$. (Sum $= 12.0000$).

> Truncating to integers gives $(4, 3, 2, 2)$ with sum 11. Remaining 1 bit is assigned to parameter 3 (largest fractional part $0.5306$).

> Spectral Distortion $SD = 0.2738\text{ dB}$; LAR sensitivity at $k=0.9$ is 4.5715 vs 0.8686 at $k=0$; Integer bit allocation: $(4, 3, 3, 2)$ bits, total 12 bits.

> **Mnemonic** Distortion measures **LICE**: **L**SD, **I**takura-Saito, **C**epstral distance, **E**nvelope distance. LSF safeguard **CSG**: **C**lip to range, **S**ort ascending, **G**ap minimum spacing. Bit allocation **EPEB**: **E**nergy, **P**erception, **E**rror sensitivity, **B**andwidth.

> **If asked for fewer marks:** 7.5/8 marks = write the SD formula and Paliwal-Atal criteria, draw Fig 3.6 and Fig 3.7, explain why LAR has fine grid near $|k|=1$, solve the optimal bit allocation numerical, and draw Fig 3.14 for LSF safeguard; 5 marks = define SD, compare $a_k, k_m, g_m$, and LSF in the summary table, and explain the LSF safeguard.

> **Quick recall** Transparent quantization: average $SD \le 1$ dB, $<2\%$ between 2-4 dB, 0% $>4$ dB; LAR $g = \log_{10}\frac{1+k}{1-k}$ provides fine quantization near $|k|=1$; optimal bit allocation $b_i = \bar{b} + \frac{1}{2}\log_2(\sigma_i^2/G)$; LSF quantization guarantees stability by enforcing $0 \lt \omega_1 \lt \dots \lt \omega_p \lt \pi$ with minimum spacing gap $g$.

### Q16. Adaptive codebook and its search; algebraic CELP; ITU-T G.726, G.728 and G.729 comparison; all-pole/all-zero filters and PSD.

Unit IV / Unit I · 15 marks · Syllabus gap · The codebook and standards half has not been asked anywhere; it is named in the Unit IV syllabus. The PSD half has related evidence: power spectral density and the periodogram (M.Tech Advanced DSP, May 2024 Q5(a, b)), parametric vs non-parametric spectrum estimation (May 2024 Part A (j); May 2025 Q6(b)). Power spectral density and the periodogram are named in the Unit I syllabus, so a short PSD question is possible.

> **Definition:** The **adaptive codebook (ACB)** in CELP stores past excitation history $u[n]$, modeling pitch periodicity at lag $T$ via $v_T[n] = u[n-T]$. **Algebraic CELP (ACELP)** structures the fixed codebook as a sparse algebraic combination of signed unit pulses ($\pm 1$) placed on interleaved tracks, eliminating codebook storage. **All-pole (IIR) filters** $H(z) = G/A(z)$ model vocal tract formants via feedback, whereas **all-zero (FIR) filters** $H(z) = B(z)$ model feedforward anti-resonances. **Power Spectral Density (PSD)** represents signal power distribution across frequency, related to autocorrelation via the Wiener-Khinchin theorem.

**Fig 4.13 · Adaptive codebook: the codevector for lag T is the buffer segment T samples back, copied into the current subframe**

Diagram labels: older excitation | u[n−T] segment | recent | current subframe | lag T samples | codevector v_T[n] = u[n−T]

Draw it: a long strip (past buffer) with the current-subframe box at its right end; a double arrow from the segment start to the subframe start labelled lag T; a down arrow from the segment to the codevector box under it.

**Fig 4.19 · ACELP tracks (G.729): each pulse may sit only on its own track; the large circles mark an example codevector with 4 pulses**

Diagram labels: i0 | i1 | i2 | i3 (3, 8..) | i3 (4, 9..) | 0 | subframe positions (40 samples) | 39

Draw it: five dotted rows (i0, i1, i2, i3 with 3 and 8, i3 with 4 and 9) on one axis 0 to 39; each track has every 5th position; mark four pulses with bigger circles.

**Fig 1.8 · Block Diagram representation of All-Zero (FIR) and All-Pole (IIR) Linear Filters**

Diagram labels: All-Zero (FIR) Filter | x[n] | z^-1 | + | y[n] | All-Pole (IIR) Filter

Draw it: left diagram for feedforward FIR with delay z^-1, right diagram for feedback IIR with feedback loop z^-1.

**Fig 1.10 · Comparison between noisy Periodogram spectrum and smooth AR Model spectrum**

Diagram labels: Periodogram (High Variance) | AR Model Spectrum (Smooth)

Draw it: left jagged curve for Periodogram PSD vs right smooth envelope curve for AR Model PSD.

- **Adaptive Codebook Operating Principle**: Speech excitation in voiced phonemes repeats quasi-periodically. The adaptive codebook stores past synthesized excitation in a circular memory buffer. Codevector $v_T[n]$ is extracted by reading the buffer $T$ samples back ($v_T[n] = u[n-T]$), capturing pitch periodicity without generating synthetic pulse tables.
- **Periodic Extension Rule for $T \lt N$ **: When pitch period $T$ is shorter than subframe length $N$ (e.g. high-pitched female or child speech where $T=30$ in a 40-sample subframe), samples beyond lag $T$ do not yet exist in the buffer. The codebook uses periodic extension: $v_T[n] = v_T[n-T]$ for $n \ge T$, replicating the completed waveform.
- **Closed-Loop Pitch Search**: Candidate lags $T$ surrounding an open-loop estimate are tested through the weighted synthesis filter $y_T = H v_T$. The optimal lag maximizes normalized correlation $\dfrac{(x^T y_T)^2}{y_T^T y_T}$ with $x^T y_T \gt 0$. Pitch gain is $\beta = \dfrac{x^T y_T}{y_T^T y_T}$, and target is updated as $x_2 = x - \beta y_T$.
- **Fractional Pitch Resolution**: True glottal pitch periods are continuous analog intervals, not exact multiples of the sampling period. Coders (such as G.729) employ fractional pitch interpolation (1/3-sample resolution using a polyphase Hamming-windowed $\text{sinc}$ FIR filter), eliminating pitch roughness and buzz.
- **Algebraic Codebook (ACELP) Architecture**: Replaces stochastic random codebooks with deterministic algebraic sparse vectors. In G.729, a 40-sample subframe contains exactly 4 non-zero pulses of amplitude $\pm 1$ distributed across 4 interleaved tracks ($T_0: 0,5,\dots,35$; $T_1: 1,6,\dots,36$; $T_2: 2,7,\dots,37$; $T_3: 3,8,\dots,38$ and $4,9,\dots,39$).
- **Memory & Search Benefits of ACELP**: G.729's 4 tracks use $3+3+3+4 = 13$ position bits plus 4 sign bits = 17 bits/subframe, generating $2^{17} = 131,072$ virtual codevectors. Requires 0 ROM storage and enables focused nested-loop pulse searches with fast matrix multiplication.
- **Standard Suite Overview (G.711, G.726, G.728, G.729)**: Forms the international telecommunications hierarchy: G.711 (64 kbps PCM reference); G.726 (16–40 kbps ADPCM cordless DECT); G.728 (16 kbps LD-CELP low-delay video conferencing); G.729 (8 kbps CS-ACELP toll VoIP).
- **All-Pole (IIR) vs All-Zero (FIR) Filters**: All-pole filters $H(z) = \dfrac{G}{1 - \sum a_k z^{-k}}$ employ recursive feedback, produce infinite impulse responses, model formant resonance peaks, and require all poles inside the unit circle ($|z| \lt 1$) for stability. All-zero filters $H(z) = 1 + \sum b_k z^{-k}$ have no feedback, finite impulse responses, are unconditionally stable, and model spectral dips (anti-resonances).
- **Discrete-Time Convolution**: Output of a linear time-invariant system is $y[n] = x[n] * h[n] = \sum_{k} x[k] h[n-k]$; output sequence length is $L = N + M - 1$. In the frequency domain, convolution translates to direct multiplication: $Y(\omega) = X(\omega) H(\omega)$.
- **Power Spectral Density & Wiener-Khinchin Theorem**: For a stationary discrete-time signal, PSD is the Fourier transform of its autocorrelation sequence: $S(\omega) = \sum_{k=-\infty}^{\infty} R(k) e^{-j\omega k}$.
- **Periodogram vs Parametric AR Spectrum**: The nonparametric periodogram $\hat{S}(\omega) = \frac{1}{N}|X(\omega)|^2$ exhibits high variance and severe spectral leakage from windowing; parametric Autoregressive (AR) spectral estimation models speech through all-pole coefficients, yielding a smooth, continuous spectral envelope matching true formant resonance peaks.

| Standard | Bit Rate (kbps) | Underlying Algorithm | Block / Frame Duration | Algorithmic Delay | Parameter Adaptation | Primary Network Application |
|---|---|---|---|---|---|---|
| **ITU-T G.711** | 64 kbps | Logarithmic PCM (μ-law / A-law) | Sample-by-sample (0.125 ms) | 0.125 ms (< 0.1 ms) | None (fixed non-linear table) | PSTN backbone & ISDN standard |
| **ITU-T G.726** | 32 kbps (16–40) | Adaptive Differential PCM (ADPCM) | Sample-by-sample (0.125 ms) | 0.125 ms | Backward (step size & predictor) | DECT cordless telephony, trunking |
| **ITU-T G.728** | 16 kbps | Low-Delay CELP (LD-CELP) | 5 samples = 0.625 ms | 0.625 ms (< 2 ms one-way) | Backward (50th-order LPC, gain) | Video conferencing, low-delay links |
| **ITU-T G.729** | 8.0 kbps | Conjugate-Structure ACELP (CS-ACELP) | 10 ms frame (two 5 ms subframes) | 15.0 ms (10 ms + 5 ms look-ahead) | Forward (LSP, pitch, gain sent) | VoIP, mobile networks, satellite |

| System Dimension | All-Pole Linear Filter (IIR) | All-Zero Linear Filter (FIR) |
|---|---|---|
| **Transfer Function $H(z)$ ** | $H(z) = \dfrac{G}{1 - \sum_{k=1}^p a_k z^{-k}}$ (constant numerator) | $H(z) = 1 + \sum_{k=1}^q b_k z^{-k}$ (polynomial numerator) |
| **Feedback Structure** | Recursive feedback loop ($y[n]$ depends on past $y[n-k]$) | Feedforward only ($y[n]$ depends only on inputs $x[n-k]$) |
| **Impulse Response Length** | Infinite Impulse Response (IIR) — decays toward zero | Finite Impulse Response (FIR) — exactly $q+1$ nonzero taps |
| **Stability Condition** | Conditional: strictly stable if all poles lie inside $\|z\| \lt 1$ | Unconditional: always stable (all poles sit at origin $z=0$) |
| **Spectral Manifestation** | Sharp resonant peaks (formants / acoustic energy poles) | Broad spectral notches / dips (anti-resonances / nulls) |
| **Role in Speech Production** | Vocal tract resonance transfer function (LPC filter) | Nasal coupling nulls (/m/, /n/) and pre-emphasis filter |

> **Worked Example: Adaptive Codebook Lag, ACELP Codeword, Convolution, and PSD**

> 1. **Adaptive Codebook Extraction with Periodic Extension ($N=4$):** Past buffer $u[-5 \dots -1] = [0.1,\; -0.6,\; 0.3,\; 0.9,\; -0.4]$.

> For $T=5 \ge N$: $v_5[n] = u[n-5] \implies [u[-5], u[-4], u[-3], u[-2]] = [0.1,\; -0.6,\; 0.3,\; 0.9]$.

> For $T=3 \lt N$: $v_3[0] = u[-3] = 0.3$; $v_3[1] = u[-2] = 0.9$; $v_3[2] = u[-1] = -0.4$; $v_3[3] = v_3[3-3] = v_3[0] = 0.3$ (periodic extension). Output: $[0.3,\; 0.9,\; -0.4,\; 0.3]$.

> 2. **G.729 ACELP 17-Bit Codeword Construction:** Subframe of 40 samples ($0 \dots 39$).

> Track positions: $i_0 = 10$ ($10 = 0 + 5 \times 2 \implies$ Track 0, index 2 = `010`, sign $+1 \implies 0$);

> $i_1 = 16$ ($16 = 1 + 5 \times 3 \implies$ Track 1, index 3 = `011`, sign $-1 \implies 1$);

> $i_2 = 22$ ($22 = 2 + 5 \times 4 \implies$ Track 2, index 4 = `100`, sign $+1 \implies 0$);

> $i_3 = 38$ ($38 = 3 + 5 \times 7 \implies$ Track 3 set 1, index 7 = `0111`, sign $-1 \implies 1$).

> Position bits (13): `010 011 100 0111`; Sign bits (4): `0 1 0 1`. Total 17-bit word: `01001110001110101`.

> Nonzero samples in 40-sample vector: $c[10]=+1, c[16]=-1, c[22]=+1, c[38]=-1$; all other 36 entries $= 0$.

> 3. **Discrete Convolution Computation:** Input $x[n] = [1, 2, 3]$ ($N=3$), impulse response $h[n] = [2, 1]$ ($M=2$).

> Output length: $L = 3 + 2 - 1 = 4$ samples ($n = 0, 1, 2, 3$).

> $y[0] = x[0]h[0] = 1(2) = 2$

> $y[1] = x[0]h[1] + x[1]h[0] = 1(1) + 2(2) = 1 + 4 = 5$

> $y[2] = x[1]h[1] + x[2]h[0] = 2(1) + 3(2) = 2 + 6 = 8$

> $y[3] = x[2]h[1] = 3(1) = 3 \implies y[n] = [2,\; 5,\; 8,\; 3]$.

> 4. **Biased vs Unbiased Autocorrelation ($N=5$, $x = [3, 1, -2, 4, 2]$):**

> Lag 0 sum: $3^2 + 1^2 + (-2)^2 + 4^2 + 2^2 = 9 + 1 + 4 + 16 + 4 = 34$.

> Lag 1 sum: $3(1) + 1(-2) + (-2)(4) + 4(2) = 3 - 2 - 8 + 8 = 1$.

> Lag 2 sum: $3(-2) + 1(4) + (-2)(2) = -6 + 4 - 4 = -6$.

> Biased ($\div N=5$): $\hat{R}_b = [6.8,\; 0.2,\; -1.2]$. Unbiased ($\div (N-k)$): $\hat{R}_u = [6.8,\; 0.25,\; -2.0]$.

> Periodic extension for $T=3$ yields $[0.3, 0.9, -0.4, 0.3]$; G.729 ACELP codeword is 17-bit binary `01001110001110101`; Convolved output $y = [2, 5, 8, 3]$; Biased ACF is $[6.8, 0.2, -1.2]$.

> **Mnemonic** International standards bit rate staircase: **64 → 32 → 16 → 8** (G.711 PCM → G.726 ADPCM → G.728 LD-CELP → G.729 ACELP). ACELP: "4 pulses, 4 tracks, 4 signs, 17 bits". Convolution: **FSMS** (Flip, Shift, Multiply, Sum).

> **If asked for fewer marks:** 7.5/8 marks = draw Fig 4.13, Fig 4.19, Fig 1.8, explain the standards comparison table, detail closed-loop ACB search and ACELP track layout, and solve the convolution and ACB numericals; 5 marks = give the 4-standard comparison table, define ACB and ACELP, and contrast all-pole and all-zero filters.

> **Quick recall** ACB models pitch from past excitation buffer $u[n-T]$ with periodic extension for $T \lt N$; ACELP builds sparse excitation (4 pulses of $\pm 1$ on 4 tracks = 17 bits per 5 ms in G.729) without stored tables; Standards: G.711 (64 kbps, PCM), G.726 (32 kbps, ADPCM), G.728 (16 kbps, LD-CELP, 0.625 ms delay), G.729 (8 kbps, CS-ACELP, 15 ms delay); All-pole IIR models formants (stable if $|z| \lt 1$); All-zero FIR models nasal zeros (always stable); PSD = Fourier transform of autocorrelation.

### 1.5-mark questions

- **1. Name the three major anatomical divisions of the human auditory system and their primary functions.**: The outer ear (pinna and ear canal) collects acoustic sound waves; the middle ear (tympanic membrane and three ossicles) matches acoustic impedance and amplifies vibrations; the inner ear (fluid-filled cochlea and basilar membrane) performs biological frequency spectrum analysis, converting mechanical motion into auditory nerve impulses.

- **2. State the four core performance requirements of speech codecs.**: The four fundamental trade-off requirements are: (1) Bit rate (bandwidth consumption in kbps); (2) Speech quality (measured via Mean Opinion Score, MOS ≥ 4.0 for toll quality); (3) Coding delay (one-way algorithmic latency ≤ 150 ms per ITU-T G.114); (4) Robustness (resilience against channel bit errors, acoustic background noise, and packet dropouts).

- **3. What is G.711 and what bit rate and sampling rate does it use?**: ITU-T G.711 is the international benchmark standard for Pulse Code Modulation (PCM) telephony. It samples telephone-band speech (300–3400 Hz) at 8 kHz and encodes each sample with 8 bits using logarithmic companding (μ-law in North America/Japan, A-law in Europe), producing a bit rate of 64 kbps with negligible delay (< 0.125 ms).

- **4. Define a non-stationary signal and give an example from speech.**: A non-stationary signal is one whose statistical properties (such as mean, variance, and autocorrelation) vary continuously over time. Human speech is non-stationary because articulatory movements continuously alter vocal tract shape and glottal excitation; for example, the phonetic transition from a periodic vowel /a/ to a noisy unvoiced stop /t/.

- **5. What is the primary role of a quantizer in a digital speech transmission system?**: A quantizer converts a continuous-amplitude signal (or real-valued model parameters) into a discrete finite set of reconstruction levels represented by binary codeword indices. This limits the required channel transmission bit rate while minimizing mean squared quantization distortion and auditory noise.

- **6. What does moving average (MA) prediction do, and how does it differ from autoregressive (AR) prediction?**: Moving average prediction estimates the current sample as a weighted sum of past prediction error excitation samples: $\hat{x}[n] = \sum_{k=1}^q b_k e[n-k]$. Unlike AR prediction which uses output feedback to generate all-pole resonant formant peaks, MA uses feedforward FIR filtering without feedback, is unconditionally stable, and models spectral dips and nasal zeros.

- **7. What is the physical and mathematical meaning of Line Spectral Frequencies (LSFs)?**: Mathematically, LSFs are the angular frequencies $\omega_i \in (0, \pi)$ of the roots of symmetric $P(z)$ and antisymmetric $Q(z)$ polynomials formed from $A(z)$ on the unit circle. Physically, they represent the resonant frequencies of an idealized lossless acoustic vocal tube under completely open and completely closed glottal boundary conditions.

- **8. Define the vocal tract filter and give its transfer function in the source-filter model.**: The vocal tract filter represents the acoustic resonant cavity formed by the pharynx, oral cavity, and nasal cavity. In the linear predictive source-filter model, it is modeled as an all-pole transfer function $H(z) = \dfrac{G}{A(z)} = \dfrac{G}{1 - \sum_{k=1}^p a_k z^{-k}}$, where $G$ is the excitation gain and $a_k$ are predictor coefficients shaping formant peaks.

- **9. What is a CELP encoder and how does it determine excitation?**: A Code-Excited Linear Prediction (CELP) encoder is a closed-loop analysis-by-synthesis speech coder. Instead of using a binary pulse/noise switch, it searches an adaptive codebook (pitch periodicity) and a fixed stochastic/algebraic codebook for excitation vectors that minimize perceptually weighted error against the input speech.

- **10. State an example of a speech coding standard with its bit rate, algorithm, and typical application.**: ITU-T G.729 operates at 8 kbps using Conjugate-Structure Algebraic CELP (CS-ACELP) on 10 ms speech frames with 5 ms look-ahead (15 ms algorithmic delay). It provides wireline toll quality (MOS $\approx 4.0$) and is the dominant speech compression standard in Voice over IP (VoIP) telephony.

- **11. What condition on reflection coefficients guarantees the stability of an all-pole synthesis filter?**: The all-pole linear predictive synthesis filter $H(z) = 1/A(z)$ is strictly stable (all poles lie strictly inside the unit circle, $|z| \lt 1$) if and only if all reflection coefficients satisfy $|k_m| \lt 1$ for every order $m = 1, 2, \dots, p$, as determined by the Levinson-Durbin recursion.

- **12. What is meant by analysis-by-synthesis in speech coding?**: Analysis-by-synthesis (AbS) is a closed-loop optimization technique where the encoder incorporates an internal replica of the decoder. It synthesizes candidate speech signals for various candidate excitations, compares each against the original speech through a psychoacoustic perceptual weighting filter, and transmits the candidate minimizing weighted error.

- **13. Differentiate voiced and unvoiced speech sounds.**: Voiced sounds (e.g. vowels /a/, /i/) are produced by tightly tensioned vocal cords vibrating quasi-periodically, yielding high energy, low ZCR, and harmonic line spectra. Unvoiced sounds (e.g. fricatives /s/, /f/) are produced by air flowing through open cords and vocal tract constrictions, creating turbulent random noise with low energy and high ZCR.

- **14. Define pitch period ($T_0$) and fundamental frequency ($F_0$).**: The pitch period $T_0$ is the time duration of one complete vocal fold opening and closing cycle (typically 2.5 to 20 ms, corresponding to 20 to 160 samples at an 8 kHz sampling rate). The fundamental frequency $F_0 = 1/T_0$ is the rate of vocal fold vibration (typically 80–160 Hz for adult males, 150–300 Hz for females).

- **15. How is pitch period estimated using autocorrelation?**: A windowed speech frame $x[n]$ is autocorrelated via $R(k) = \sum x[n] x[n+k]$. The algorithm ignores the maximum peak at lag $k=0$ (frame energy) and searches for the highest secondary peak within the physiologically plausible pitch lag range ($k \in [20, 160]$ at 8 kHz); the location of this peak gives pitch period $P_0$ in samples.

- **16. State the Yule-Walker normal equations and explain their symbols.**: The Yule-Walker equations are $\sum_{k=1}^p a_k R(i-k) = R(i)$ for $i = 1, \dots, p$. Here $p$ is the prediction order, $a_k$ are the linear predictor coefficients to be solved, and $R(m)$ is the short-time autocorrelation of the speech frame at lag $m$, forming a symmetric Toeplitz matrix.

- **17. Define Prediction Gain (PG) and Segmental Prediction Gain (SPG).**: Prediction Gain is the logarithmic ratio of speech signal power to prediction residual error power: $G_p = 10\log_{10}(\sigma_x^2 / \sigma_e^2)\text{ dB}$, measuring the redundancy removed by linear prediction. Segmental Prediction Gain (SPG) averages the per-frame prediction gains over $M$ frames: $SPG = \frac{1}{M}\sum_{m=1}^M G_p(m)$.

- **18. State the computational complexity of the Levinson-Durbin algorithm compared to direct matrix inversion.**: The Levinson-Durbin algorithm solves the $p \times p$ Yule-Walker normal equations in $O(p^2)$ mathematical operations by exploiting the symmetric Toeplitz structure of the autocorrelation matrix. In contrast, standard Gaussian elimination or direct matrix inversion requires $O(p^3)$ operations.

- **19. Differentiate short-term and long-term linear prediction in speech processing.**: Short-term LP (order $p \approx 10\text{--}16$) operates across adjacent samples to remove vocal tract acoustic resonances (formants), producing filter $A(z)$. Long-term LP operates across samples separated by a pitch period $T$ (20–160 samples) to remove glottal pitch periodicity, producing pitch filter $P(z) = 1 - \beta z^{-T}$.

- **20. State the SQNR formula for a $B$ -bit uniform quantizer and the 6 dB rule.**: For a $B$ -bit uniform quantizer with full-scale sinusoidal input, the Signal-to-Quantization-Noise Ratio is $SQNR \approx 6.02B + 1.76\text{ dB}$. The 6 dB rule of thumb dictates that each additional bit allocated to the quantizer doubles the reconstruction levels and increases the SQNR by approximately 6 dB.

- **21. Define Log Area Ratio (LAR) and write its formula.**: The Log Area Ratio is a logarithmic transformation of reflection coefficients: $g_m = \log_{10}\left(\frac{1+k_m}{1-k_m}\right)$. Because its derivative $\frac{dg}{dk} = \frac{2}{\ln 10(1-k^2)}$ is large near $\pm 1$, uniform quantization of $g_m$ yields very fine quantization of $k_m$ near the stability boundaries where filter sensitivity is highest.

- **22. State the Paliwal and Atal criteria for transparent LPC quantization.**: Paliwal and Atal (1993) established that LPC parameter quantization is perceptually transparent if: (1) Average Spectral Distortion $SD \le 1.0\text{ dB}$; (2) Fewer than $2\%$ of outlier frames have $2\text{ dB} \lt SD \le 4\text{ dB}$; (3) Strictly $0\%$ of frames have $SD \gt 4.0\text{ dB}$.

- **23. What is the stability safeguard applied after LSF quantization?**: Quantization noise can disturb LSF ordering, risking synthesis filter instability. The decoder safeguard: (1) Clips frequencies to $[g, \pi - g]$; (2) Sorts them into strict ascending order $\omega_1 \lt \omega_2 \dots \lt \omega_p$; (3) Enforces a minimum spacing gap $g$ (e.g. 50 Hz) between adjacent frequencies, guaranteeing all-pole filter stability.

- **24. What is the zero-crossing rate (ZCR) and how does it distinguish voiced from unvoiced speech?**: Zero-crossing rate measures the frequency of signal sign changes per frame: $Z = \frac{1}{2N}\sum |\text{sgn}(x[n]) - \text{sgn}(x[n-1])|$. Voiced speech exhibits smooth, low-frequency periodic waveforms resulting in low ZCR; unvoiced speech consists of turbulent high-frequency noise, resulting in high ZCR.

- **25. What is the purpose of decomposing the total filter response into ZIR and ZSR in CELP?**: Superposition divides filter output into Zero-Input Response (ZIR, memory ringing) and Zero-State Response (ZSR, input response). Because ZIR depends only on prior memory, it is computed once per subframe and subtracted from the target ($x' = x - y_{ZIR}$), allowing candidate codevectors to be evaluated using fast zero-state matrix products without recursive filtering.

- **26. How does the adaptive codebook handle pitch lag $T$ shorter than subframe length $N$?**: When pitch lag $T \lt N$, required excitation samples inside the current subframe are not yet available in the buffer. The adaptive codebook applies periodic extension: samples beyond lag $T$ are generated by copying already built samples from earlier in the subframe ($v[n] = v[n-T]$ for $n \ge T$).

- **27. How does Low-Delay CELP (ITU-T G.728) achieve a sub-millisecond algorithmic delay?**: G.728 achieves 0.625 ms algorithmic delay by processing ultrashort 5-sample excitation vectors (0.625 ms at 8 kHz) and adapting both its 50th-order LPC synthesis filter and 10th-order gain predictor backward from past decoded speech, completely eliminating frame buffering and look-ahead.

- **28. What is an algebraic fixed codebook in ACELP and what are its advantages?**: An ACELP fixed codebook is a sparse algebraic vector structure where 4 non-zero pulses of amplitude $\pm 1$ are positioned across interleaved tracks (e.g. 17 bits for $2^{17} = 131,072$ codevectors in G.729). Advantages include zero ROM codebook storage, extremely fast focused searching, and high-quality toll speech reconstruction.

↑ top
