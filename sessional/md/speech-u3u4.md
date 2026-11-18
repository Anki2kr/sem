## Unit III Scalar Quantization of LPC and Linear Prediction Coding

How LPC coefficients become bits: spectral distortion, reflection coefficients and log area ratios, bit allocation, line spectral frequencies (conversion and quantization); then the LPC coder itself: production model, encoder/decoder structure, voicing detection and limitations.

### 3.1 Quantization of LPC parameters: why and what

Every 20 ms the coder must send the LPC parameters as bits, so each real-valued coefficient has to be rounded to a finite set of levels. (LPC numbers ko bits me bhejne ke liye round karna padta hai)

> **Definition: Quantization of LPC parameters** is the mapping of the real-valued predictor coefficients (or an equivalent representation) to a finite set of levels, so that each frame can be sent as a fixed number of bits. The index of the chosen level is transmitted; the decoder looks up the same level from a codebook.

**Fig 3.1 Â· Representations of the LPC parameters, from the direct predictor coefficients to the representations used in codecs**

Diagram labels: LPC parameters per frame | Direct aâ‚– | Unbounded | Stability not guaranteed | Reflection coeff. kâ‚˜ | Bounded (-1, +1) | Stable if all |kâ‚˜| < 1 | Arcsine RC arcsin kâ‚˜, bounded | Log area ratio gâ‚˜ | Unbounded, clip to [-2, +2] | Line spectral freq. | Inside (0, Ï€) | Ordered, stable

Draw it: root box, then four child boxes (direct, RC, LAR, LSF), each with two short notes underneath.

- **Parameters per frame**: an order- $p$ LPC model needs $p$ numbers (for LPC-10, $p = 10$), plus gain, pitch and voicing. Only the LPC part is discussed here.
- **Why quantize**: the coefficients are real numbers, and storage or transmission needs bits. A 20 ms frame means 50 frames every second, so the bits per frame multiply fast.

**Why direct $a_k$ quantize badly**:

  1. **Unbounded**: no fixed range, so the step size is hard to choose.
  2. **Stability not guaranteed**: after rounding, the poles of $1/A(z)$ can move outside the unit circle, and the synthesis filter can blow up.
  3. **Sensitive**: a small error in one $a_k$ can change the spectrum a lot.
- **Better representations**: reflection coefficients $k_m$ (from Levinson-Durbin, bounded), log area ratios $g_m$ (from $k_m$), and line spectral frequencies (from $A(z)$ through roots). Topics 3.3 and 3.5 cover them.
- **Scalar quantization** (class notes): each coefficient is rounded on its own to the nearest level in its codebook. Simple and cheap, but it ignores the link between coefficients.
- **Vector quantization** (class notes): a group of coefficients is treated as one vector and matched to the nearest codebook vector. It captures the correlation between coefficients and gives lower distortion at the same rate, but the codebook is larger and the search costs more.

**Fig 3.2 Â· Scalar quantization of one LPC coefficient, from the class-notes example**

Diagram labels: aâ‚ = 0.7321 | real number | Round to step 0.1 | nearest level | Index 7 | this is sent | Decoder | level 7 Ã— 0.1 = 0.7

Draw it: four boxes in a row, with arrows: real value, rounding, index, decoder output.

> **Worked Example: Scalar quantization of one coefficient (notes example)**

> Given $a_1 = 0.7321$ and step size $\Delta = 0.1$.

> Index $= \dfrac{0.7321}{0.1} = 7.321$, rounded to the nearest whole number $= 7$

> Quantized value $\hat{a}_1 = 7 \times 0.1 = 0.7$

> Quantization error $= 0.7321 - 0.7 = 0.0321$

> Send index 7. Decoder uses $\hat{a}_1 = 0.7$. (The notes do not state the codebook size, so the number of bits per index is not given here.)

> **Worked Example: Bit rate**

> Rate = bits per frame / frame length in seconds.

> **GSM full-rate LAR part:** 8 LARs with 6, 6, 5, 5, 4, 4, 3, 3 bits = 36 bits per frame. Frame = 20 ms = 0.020 s.

> Rate $= \dfrac{36}{0.020} = 1800$ bit/s $= 1.8$ kbps

> **LPC-10 (US FS-1015):** 54 bits per frame. Frame = 22.5 ms = 180 samples at 8 kHz, so $180 / 8000 = 0.0225$ s.

> Rate $= \dfrac{54}{0.0225} = 2400$ bit/s $= 2.4$ kbps

> GSM LAR part: 1.8 kbps (of the 13 kbps full-rate codec). LPC-10 total: 2.4 kbps.

| Representation | Range | Stable after quantization? | Quantization complexity |
|---|---|---|---|
| Direct $a_k$ | Unbounded | Not guaranteed | Higher (notes) |
| Reflection coefficients $k_m$ | Bounded (-1, +1) | Guaranteed if $\|k_m\| \lt 1$ | Low (notes) |
| Log area ratios $g_m$ | Unbounded, clipped to about [-2, +2] | Guaranteed (via $k_m$) | Moderate (notes) |
| Line spectral frequencies | Inside (0, $\pi$), ordered | Guaranteed if ordered | Lower than LPC (notes) |

> **Mnemonic** "Unbounded, Unstable, Sensitive": why direct $a_k$ quantize badly (no bound, no stability guarantee, sensitive to small errors). Fix: move to $k$, $g$ or LSF.

> **Common mistake:** bit rate is bits per *second*. Dividing bits per frame by the number of frames per frame length is what gives the answer; "54 bits" alone is not the rate. Also 22.5 ms is 180 samples at 8 kHz, not 180 ms.

> **Quick recall** LPC numbers are real, so they are rounded to levels and the index is sent; direct $a_k$ are unbounded and can go unstable; so codecs quantize $k_m$, $g_m$ or LSFs. Rate $=$ bits per frame $/$ frame length: GSM LAR 36/0.020 = 1.8 kbps, LPC-10 54/0.0225 = 2.4 kbps.

### 3.2 Spectral distortion measures

A quantized LPC model is good only if its spectrum still looks like the original, so we need a number that measures the difference between two spectra. (do spectrum kitne milte hain, ye number batata hai)

> **Definition:** A **spectral distortion measure** is a single number that compares two spectra (for example the original and the quantized LPC envelope) over frequency. A small value means the two spectra are close. **Spectral distortion (SD)** is the root-mean-square difference of the two log spectra, in dB.

**Fig 3.3 Â· Original and quantized LPC envelopes (dB against frequency): the two curves differ by only 0.14 to 0.52 dB at the five points**

Diagram labels: +8 | 0 dB | -8 | 0 | Ï€/4 | Ï€/2 | 3Ï€/4 | Ï€ | frequency Ï‰ (rad/sample) | solid: original, a1 = 0.7321 | dashed: quantized, a1 = 0.7

Draw it: axes with 0 to Ï€ on x and -8 to +8 dB on y; draw the solid curve (starts near +5.7 dB at 0, falls to about -6 dB at Ï€), then a dashed curve just below it.

- **Purpose** (class notes): an objective comparison of two processing methods, a check that the coded speech keeps its perceptual quality, and a tool to tune an algorithm.
- **Why dB**: the ear responds roughly to the log of power, so the difference is taken between log spectra. $10\log_{10}$ turns power ratios into dB.
- **SD formula** (sum over $N$ frequency points $k$): $SD = \sqrt{\frac{1}{N}\sum_{k} \Big[10\log_{10} S(k) - 10\log_{10} \hat{S}(k)\Big]^2} \quad \text{dB}$ $S(k)$ is the original spectrum and $\hat{S}(k)$ the quantized one. A continuous form uses $\frac{1}{2\pi}\int_{-\pi}^{\pi}$ over $\omega$ in place of the sum.
- **Transparency criterion** (Paliwal and Atal, 1993): average SD about 1 dB, fewer than 2% of frames with SD between 2 and 4 dB, and no frame above 4 dB. A quantizer that meets this is called transparent.
- **Averaging**: SD is computed per frame; the average over frames is what the transparency test uses.
- **Perceptual check**: SD does not always match what the ear hears, so the notes add listening tests and PESQ (Perceptual Evaluation of Speech Quality).

| Measure (class notes) | Formula | What it compares / use |
|---|---|---|
| Log spectral distance (LSD) | $\sqrt{\frac{1}{N}\sum_i \left[\log S_1(i) - \log S_2(i)\right]^2}$ | Log power spectra; LPC-based speech coding |
| Itakura-Saito distance | $\sum_i \left[\frac{S_1(i)}{S_2(i)} - \log\frac{S_1(i)}{S_2(i)} - 1\right]$ | Ratio of spectra; asymmetric; speech synthesis and enhancement |
| Cepstral distance | $\sqrt{\sum_{i=1}^{M}\left(c_1(i) - c_2(i)\right)^2}$ | Cepstral coefficients; speaker recognition and coding |
| Spectral envelope distance | (no formula in the notes) | Shape of the envelope, not single bins; vocoders and synthesis |

> **Worked Example: SD for one frame, 5 frequency points (computed in Python)**

> Original model: $A(z) = 1 - 0.7321z^{-1} + 0.25z^{-2}$. Quantized model: $a_1 = 0.7$ (step 0.1), $a_2 = -0.25$ unchanged. Gain $G = 1$, so $S(\omega) = \dfrac{1}{|A(e^{j\omega})|^2}$.

> **Point $\omega = 0$:** $A(1) = 1 - 0.7321 + 0.25 = 0.5179$, so $S = \dfrac{1}{0.5179^2} = 3.7283$. Quantized: $A_q(1) = 1 - 0.7 + 0.25 = 0.55$, so $\hat{S} = \dfrac{1}{0.55^2} = 3.3058$.

> $10\log_{10}(3.7283) = 5.7151$ dB and $10\log_{10}(3.3058) = 5.1927$ dB, so the difference is $0.5223$ dB.

> The other four points give differences of $0.1511$, $-0.1857$, $-0.1570$ and $-0.1418$ dB (at $\omega = \pi/4, \pi/2, 3\pi/4, \pi$).

> Squares: $0.2728$, $0.0228$, $0.0345$, $0.0246$, $0.0201$. Sum $= 0.3749$ (from unrounded values).

> $SD = \sqrt{\dfrac{0.3749}{5}} = \sqrt{0.07498} = 0.2738$ dB

> SD = 0.2738 dB. This frame's SD (0.27 dB) is far below 1 dB; transparency itself is judged on the average over many frames and the outlier count. (Illustrative numbers computed from the model; the frequency points are at $\pi/4$ steps.)

**Fig 3.4 Â· Families of spectral distortion measures from the class notes (SD placed with LSD, as its dB form)**

Diagram labels: Spectral distortion measures | Log-spectrum based | LSD | SD (dB form) | Ratio based | Itakura-Saito | Cepstrum based | Cepstral distance | Envelope based | Spectral envelope distance

Draw it: root box, four category boxes, one or two measure boxes under each.

> **Mnemonic** "LICE": **L**og spectrum (LSD, SD), **I**takura-Saito, **C**epstral distance, spectral **E**nvelope distance.

> **Common mistake:** SD is a root-mean-square over frequency points, so the dB differences must be squared before averaging. Averaging the raw dB differences lets positive and negative errors cancel. Also, a single frame can be far above 1 dB even when the average passes; the criterion is about the average and the outlier fraction.

> **Quick recall** SD $= \sqrt{\frac{1}{N}\sum (10\log_{10}S - 10\log_{10}\hat{S})^2}$ in dB; transparent when average SD is about 1 dB and no frame exceeds 4 dB; the notes add LSD, Itakura-Saito (asymmetric), cepstral distance and envelope distance.

### 3.3 Quantization based on reflection coefficients and log area ratio

Reflection coefficients stay between -1 and +1, so they can be quantized on a fixed grid without losing stability; the log area ratio stretches them so that a uniform grid works better. (k ko bounded rakhta hai, LAR use aur accha banata hai)

> **Definition:** The **reflection coefficients** $k_m$ (also called PARCOR coefficients) are produced by the Levinson-Durbin recursion, one per order $m = 1, \dots, p$. The **log area ratio** is $g_m = \log_{10}\dfrac{1 + k_m}{1 - k_m}$, a log transform of $k_m$ that is unbounded.

**Fig 3.5 Â· Vocal-tract model as a tube of four sections with areas 100, 60, 80, 40; the reflection coefficient at each junction is computed from the two neighbouring areas**

Diagram labels: input | A1 = 100 | A2 = 60 | A3 = 80 | A4 = 40 | k1 = 0.25 | k2 = -0.143 | k3 = 0.333

Draw it: four rectangles side by side, heights decreasing and rising (100, 60, 80, 40), a short label of the area under each, and k written above each junction.

- **Reflection coefficient, stability**: the all-pole filter is stable if and only if every $|k_m| \lt 1$, for $m = 1, \dots, p$ (Unit II, Levinson-Durbin).
- **Acoustic-tube picture**: the vocal tract is a chain of tube sections of different area. At each junction, part of the wave is reflected; $k_m$ is that reflection. Common convention: $k = \dfrac{A_m - A_{m+1}}{A_m + A_{m+1}}$ (book conventions differ in sign).
- **Properties** (notes): each RC lies in $(-1, +1)$, there is a one-to-one link with the LPC coefficients, and RCs are more robust to quantization error than LPC coefficients.
- **Quantizing RCs** (notes, 3 steps): (1) normalise, since the range is fixed; (2) uniform or non-uniform steps; (3) build a codebook and map each $k_m$ to its nearest entry.
- **Limitations**: quantization noise still affects speech, and RCs are less perceptually tuned than LSFs (notes).
- **Log area ratio**: $g_m = \log_{10}\dfrac{1+k_m}{1-k_m}$. Inverse: $k_m = \dfrac{10^{g_m} - 1}{10^{g_m} + 1}$.
- **LAR properties**: unbounded (so clip to a practical range such as [-2, +2]).
- **Quantizing LARs** (notes): (1) clip the range; (2) scale and offset to the quantizer range; (3) design a scalar quantizer from the training distribution; (4) allocate more bits to the perceptually important LARs.
- **Used in**: RCs in early vocoders; LARs in GSM full-rate (the 36-bit LAR block, Topic 3.4).

**Fig 3.6 Â· Log area ratio against reflection coefficient:, shown for from -0.95 to 0.95 (marked points:)**

Diagram labels: +2 | 0 | -2 | k = -1 | -0.5 | 0.5 | 1 | steep as |k| goes to 1 | flat near k = 0 | g = \log_{10}\frac{1+k}{1-k} | k | k = -0.5, 0.5, 0.9

Draw it: S-shaped curve through the origin, rising slowly near the middle and steeply near both ends; mark k = 0.5 and k = 0.9.

> **Worked Example: k to LAR (computed in Python), and back**

| $k$ | $g = \log_{10}\frac{1+k}{1-k}$ | Inverse $\frac{10^{g}-1}{10^{g}+1}$ |
|---|---|---|
| 0 | 0.0000 | 0 |
| 0.5 | 0.4771 | 0.5 |
| 0.6 | 0.6021 | 0.6 |
| 0.9 | 1.2788 | 0.9 |
| 0.99 | 2.2989 | 0.99 |
| -0.25 | -0.2218 | -0.25 |

> The Unit II Levinson example ($R(0)=5$, $R(1)=3$, $R(2)=1$) gives $k_1 = 0.6$ and $k_2 = -0.25$, the rows marked 0.6 and -0.25 above.

> The inverse column recovers every $k$ exactly, so the LAR mapping is lossless. The values near $|k| = 1$ grow fast (k = 0.99 gives 2.2989), which is why the LAR grid is fine there.

> **Worked Example: Why the LAR grid is fine where the filter is sensitive**

> $\dfrac{dg}{dk} = \dfrac{2}{\ln 10\,(1 - k^2)}$. Values (computed): $k = 0$: $0.8686$; $k = 0.5$: $1.1581$; $k = 0.9$: $4.5715$; $k = 0.99$: $43.648$.

> A LAR step of $\Delta g = 0.1$ corresponds to a $k$ step of $\Delta k = \Delta g / (dg/dk)$:

> At $k = 0$: $\Delta k = 0.1 / 0.8686 = 0.1151$. At $k = 0.9$: $\Delta k = 0.1 / 4.5715 = 0.0219$.

> The same LAR step gives a k step about five times finer at $k = 0.9$ than at $k = 0$ (0.0219 against 0.1151). Near $|k| \to 1$ (where small errors matter most) the grid is fine. A plain uniform quantizer on $k$ would not do this.

**Fig 3.7 Â· GSM full-rate LAR block: 8 LARs, 36 bits in total (6+6+5+5+4+4+3+3)**

Diagram labels: LAR 1 | 6 bits | LAR 2 | LAR 3 | 5 bits | LAR 4 | LAR 5 | 4 bits | LAR 6 | LAR 7 | 3 bits | LAR 8

Draw it: two rows of four boxes; the top row has 6, 6, 5, 5 bits and the bottom row has 4, 4, 3, 3 bits; write the bits in each box.

> **Worked Example: GSM LAR block rate**

> Bits per frame $= 6 + 6 + 5 + 5 + 4 + 4 + 3 + 3 = 36$ bits.

> Frame length $= 20$ ms $= 0.020$ s, so the LAR rate $= \dfrac{36}{0.020} = 1800$ bps $= 1.8$ kbps.

> The LAR block takes 1.8 kbps of the 13 kbps GSM full-rate codec (260 bits per 20 ms frame). The exact GSM companding constants are not reproduced here, so only the bit counts are shown here.

> **Worked Example: Arcsine reflection coefficient (one point)**

> $\theta = \arcsin(k)$ maps $(-1, 1)$ to $(-\pi/2, \pi/2)$. For $k = 0.6$: $\theta = \arcsin(0.6) = 0.6435$ rad. For $k = -0.25$: $\theta = -0.2527$ rad.

> Also bounded, so it can be quantized on a fixed grid. Your teacher may not teach it; treat it as optional.

| Feature | Reflection coefficients $k_m$ | Log area ratios $g_m$ |
|---|---|---|
| Range | Bounded $(-1, +1)$ | Unbounded; clip to about [-2, +2] |
| Stability after quantization | Guaranteed (if $\|k\| \lt 1$) | Guaranteed through $k$ |
| Perceptual linearity (notes) | Moderate | High |
| Quantization complexity (notes) | Low | Moderate |
| Used in | LPC vocoders, early codecs | GSM full-rate and modern codecs (notes) |

> **Mnemonic** "Keep k below one, log the LAR": $|k_m| \lt 1$ gives stability; $g_m = \log_{10}\frac{1+k}{1-k}$ spreads the values out near $\pm 1$.

> **Sign convention:** some books use $\ln$ instead of $\log_{10}$, or flip the fraction to $\frac{1-k}{1+k}$, because they define $k_m$ with the opposite sign. The filter is the same; only the sign of the stored value changes. Keep one convention within an answer.

> **Common mistake:** the LAR is not $\log k$. It is $\log_{10}\frac{1+k}{1-k}$, and it is undefined at $k = \pm 1$, so $k$ must stay strictly inside $(-1, 1)$.

> **Quick recall** $k_m$ come from Levinson-Durbin, stable if all $|k_m| \lt 1$; $g_m = \log_{10}\frac{1+k_m}{1-k_m}$, inverse $k_m = \frac{10^{g_m}-1}{10^{g_m}+1}$; $dg/dk = \frac{2}{\ln 10\,(1-k^2)}$ shows the LAR grid is finest near $|k| \to 1$; GSM uses 36 LAR bits per 20 ms.

### 3.4 Bit allocation

A frame has only a fixed number of bits, so the coder must decide how many bits each LPC parameter gets; the important ones get more. (bits limited hain, to jahan zaroorat ho wahan zyada bits do)

> **Definition: Bit allocation** is the distribution of a fixed total number of bits among the parameters (or frequency bands) of a signal, so that the total distortion is as small as possible, or the perceived quality as high as possible, for that budget.

**Fig 3.8 Â· Bit allocation procedure: budget, importance, allocation, rounding, quantization**

Diagram labels: Fixed budget: total bits per frame | Measure importance of each parameter | energy, sensitivity, perception | Allocate bits báµ¢ to each parameter | Round to whole bits, keep the total | Quantize each parameter with its báµ¢ bits | Send indices

Draw it: vertical flow of six boxes (two ovals at start and end), the allocation box highlighted.

- **Purpose** (notes): efficiency (compress without losing much quality), optimization (more bits where they matter), adaptability (follow the signal or the channel).

**Factors** (notes), remember as "E-P-E-B":

  1. **E**nergy: high-energy components usually need more bits.
  2. **P**erception: masking and sensitivity of the ear guide the choice.
  3. **E**rror sensitivity: parameters whose small errors do the most damage get more bits.
  4. **B**andwidth: the channel limits the total.
- **Uniform allocation** (notes): every parameter gets the same number of bits. Simple, but inefficient when the parameters differ in importance.
- **Non-uniform / sensitivity-based** (notes): bits follow importance, energy or perceptual relevance.
- **Adaptive** (notes): the split changes from frame to frame according to the signal, as in variable bit rate systems.
- **Rate-distortion optimization** (notes): balance bits against distortion with a mathematical model. The closed form for the high-rate case is the optimal formula below.
- **Greedy marginal-return**: give the next bit to the parameter whose distortion falls the most; repeat until the budget is used up.
- **Static vs dynamic**: a static allocation is a fixed table set once for the codec (the GSM LAR table, Topic 3.3). A dynamic allocation is recomputed for each frame.

> **Worked Example: Optimal high-rate allocation for 4 parameters**

> **Formula**: $b_i = \bar{b} + \dfrac{1}{2}\log_2\dfrac{\sigma_i^2}{G}$, where $G = \left(\prod_{j=1}^{M}\sigma_j^2\right)^{1/M}$ is the geometric mean of the variances. The bits add up to $M\bar{b}$ exactly, because the log terms cancel.

> **Data**: $M = 4$ parameters, variances $\sigma^2 = 9,\ 3,\ 1,\ 0.5$; average $\bar{b} = 3$ bits, so the total is $4 \times 3 = 12$ bits.

> **Geometric mean**: $G = (9 \times 3 \times 1 \times 0.5)^{1/4} = 13.5^{1/4} = 1.9168$

> **Real-valued bits**: $b_1 = 3 + \frac{1}{2}\log_2\frac{9}{1.9168} = 4.1156$; $b_2 = 3.3231$; $b_3 = 2.5306$; $b_4 = 2.0306$. Their sum is $12.0000$.

> **Round down** to $4, 3, 2, 2$ (sum 11). One bit is still free: it goes to the largest fractional part, $0.5306$ (parameter 3).

> Integer allocation: $b = (4, 3, 3, 2)$, total 12 bits. (Rounding rule stated: largest remainder, which keeps the total fixed.)

**Fig 3.9 Â· Rounded allocation for the four-parameter example: the high-variance parameter gets the most bits, total 12**

Diagram labels: Parameter 1 | variance 9 | 4 bits | Parameter 2 | variance 3 | 3 bits | Parameter 3 | variance 1 | Parameter 4 | variance 0.5 | 2 bits

Draw it: four equal boxes in a row, each labelled with its variance and bit count; add the total 12 below.

- **Why the log**: each extra bit halves the quantizer step, which cuts the quantization noise power by a factor of 4 (about 6 dB). The rule $\text{SQNR} \approx 6.02B + 1.76$ dB from Unit II states the same 6 dB per bit.
- **Rounding**: rounding each $b_i$ separately can change the total. Keep the total fixed (largest remainder, as above).
- **Perceptual override**: in real codecs the ear's sensitivity can move bits away from the purely statistical answer.

> **Worked Example: LPC-10 bit rate (standard LPC-10 numbers)**

> LPC-10 uses 54 bits per frame; the frame is 180 samples at 8 kHz, which is $180 / 8000 = 0.0225$ s.

> Bit rate $= \dfrac{54}{0.0225} = 2400$ bps $= 2.4$ kbps.

> LPC-10 runs at 2.4 kbps (US Federal Standard 1015). A codec's total budget is the frame's bits divided by the frame length, so the allocation has to fit inside 54 bits.

| Scheme | How bits are set | Example |
|---|---|---|
| Uniform | Same bits for each parameter | Simple, not efficient |
| Static table (fixed) | One table for the codec | GSM LAR block: 6, 6, 5, 5, 4, 4, 3, 3 |
| Sensitivity / non-uniform | More bits where errors matter | Parameters with high energy or sensitivity |
| Adaptive / dynamic | Recomputed per frame | Variable bit rate systems |
| Optimal (high-rate) | $b_i = \bar{b} + \frac{1}{2}\log_2\frac{\sigma_i^2}{G}$ | 4-parameter example above |

> **Mnemonic** "E-P-E-B": the four factors that set bits: **E**nergy, **P**erception, **E**rror sensitivity, **B**andwidth.

> **Common mistake:** bits do not scale with the variance. The optimal formula uses the log of the variance ratio: variance 9 against variance 1 is a nine-fold ratio, but it buys only $\frac{1}{2}\log_2 9 = 1.58$ extra bits (4.12 against 2.53 before rounding), not nine times as many bits.

> **Quick recall** Bit allocation shares a fixed budget among parameters, using energy, perception, error sensitivity and bandwidth (E-P-E-B); optimal rule $b_i = \bar{b} + \frac{1}{2}\log_2\frac{\sigma_i^2}{G}$ keeps the total $M\bar{b}$; example 9, 3, 1, 0.5 with average 3 gives 4, 3, 3, 2; LPC-10 is 54/0.0225 = 2.4 kbps.

### 3.5 Line spectral frequencies (LSF)

LSFs are another way of writing the same LPC filter: the angles of the roots of two special polynomials that sit on the unit circle. They quantize well, keep the filter stable, and interpolate smoothly. (LSF wahi filter hai, bas ek dusre tareeke se likha hua)

> **Definition: Line spectral frequencies** are the angles $\omega_i$ (in radians, between 0 and $\pi$) of the roots on the unit circle of the two polynomials $P(z)$ and $Q(z)$ built from the LPC polynomial $A(z)$. The set of LSFs describes $A(z)$ exactly, so no information is lost.

**Fig 3.10 Â· Roots of P(z) (filled, brand colour) and Q(z) (plain) on the unit circle for the order-2 example: they interlace**

Diagram labels: Q: Ï‰ = 0 | P: Ï‰ = 0.7227 | Q: Ï‰ = Ï€/2 | P: Ï‰ = Ï€ | A(z) = 1 - 0.75z^{-1} + 0.25z^{-2} | \pi/2 | \pi

Draw it: a circle, a horizontal axis through its centre, then mark four points on the upper half at angles 0, 0.72 rad, and, labelled Q, P, Q, P in turn; mirror them below.

- **Why LSFs** (notes): the filter stays stable after quantization ONLY if the quantized LSFs stay strictly increasing (and interlaced). That is easy to check and to restore (re-sort, minimum gap), unlike the $a_k$. They are also less sensitive to quantization noise, they allow perceptually meaningful bit allocation, and they interpolate smoothly between frames.
- **Polynomials** (order $p$, from $A(z) = 1 - \sum_{k=1}^{p} a_k z^{-k}$): $P(z) = A(z) + z^{-(p+1)}A(z^{-1}), \qquad Q(z) = A(z) - z^{-(p+1)}A(z^{-1})$ Together they give back the filter: $A(z) = \dfrac{P(z) + Q(z)}{2}$.
- **Trivial roots**: for even $p$, $P(z)$ always has the root $z = -1$ (angle $\pi$) and $Q(z)$ always has $z = +1$ (angle 0). These are not LSFs and are removed before use (Topic 3.6).
- **Range and order**: every LSF lies in $(0, \pi)$, and the ordered set $0 \lt \omega_1 \lt \omega_2 \lt \dots \lt \omega_p \lt \pi$ is what keeps the filter stable.
- **Interlacing**: the roots of $P$ and $Q$ alternate around the circle, so the LSFs alternate between the two polynomials.
- **Stability test**: if the LSFs are ordered, the synthesis filter $1/A(z)$ is stable. A quantizer that breaks the order must be fixed (Topic 3.7).
- **Formants**: LSFs that are close together mark a formant (a resonance peak). Wide gaps mean a flat region of the envelope. The notes say each LSF is a resonance or anti-resonance; the sharper statement is the close-pair one.
- **Local sensitivity**: moving one LSF changes the envelope mostly near its own frequency, which is why LSFs suit quantization better than raw $a_k$.

**Fig 3.11 Â· The two LSFs of the order-2 example on the frequency line from 0 to Ï€**

Diagram labels: 0 | Ï€/2 | Ï€ | Ï‰1 = 0.7227 rad | 920 Hz at 8 kHz | Ï‰2 = Ï€/2 rad | 2000 Hz at 8 kHz | \pi/2

Draw it: a horizontal line from 0 to Ï€; mark 0.72 rad (about one-quarter of the way from the left) and (the middle), each with its Hz value above or below.

> **Worked Example: Interlacing check on the order-2 example**

> From Topic 3.6: $A(z) = 1 - 0.75z^{-1} + 0.25z^{-2}$. Roots: $Q$ at $\omega = 0$ (trivial), $P$ at $\omega = 0.7227$, $Q$ at $\omega = 1.5708$, $P$ at $\omega = \pi$ (trivial).

> Order around the circle from 0 to $\pi$: $Q$, $P$, $Q$, $P$ $\Rightarrow$ the roots interlace.

> Ordered LSFs: $0 \lt 0.7227 \lt 1.5708 \lt \pi$ $\Rightarrow$ stable.

> Two non-trivial LSFs: $\omega_1 = 0.7227$ rad (920.2 Hz) and $\omega_2 = 1.5708$ rad (2000 Hz at 8 kHz; $\omega f_s / 2\pi$).

| Feature | LPC coefficients $a_k$ | LSFs $\omega_i$ |
|---|---|---|
| Stability after quantization | Not guaranteed | Guaranteed if ordered |
| Sensitivity to quantization | High | Low |
| Perceptual relevance | Moderate | High |
| Interpolation between frames | Poor | Excellent |
| Quantization complexity | Higher | Lower |

Table values are the class notes' comparison; the stability and interpolation claims also follow from the ordering and smoothness properties above.

| Property | LSF $\omega_i$ | RC $k_m$ | LAR $g_m$ |
|---|---|---|---|
| Range | Inside $(0, \pi)$, ordered | Bounded $(-1, +1)$ | Unbounded; clip to about [-2, +2] |
| Stability check after quantization | Strictly increasing and interlaced; restore by re-sort plus minimum gap | Each $\|k_m\| \lt 1$; clip to the range | Stable through $k$ (inverse gives $\|k\| \lt 1$) |
| Interpolation between frames | Excellent (notes) | Possible, less smooth | Possible, less smooth |
| Sensitivity to quantization | Low (notes) | More robust than $a_k$ (notes) | Fine grid near $\|k\| \to 1$ (Topic 3.3) |
| Use in codecs | GSM-EFR, AMR, G.729 (LSF or LSP) | Early vocoders | GSM full-rate |

> **Mnemonic** "Q-P-Q-P from zero to pi": for even $p$ the roots of $Q$ and $P$ alternate, starting with $Q$ at angle 0 and ending with $P$ at angle $\pi$.

> **Common mistake:** the class notes write $P(z) = A(z) + z^{-p}A(z^{-1})$ (exponent $p$). The correct exponent is $p+1$. Checked on $A(z) = 1 - 0.75z^{-1} + 0.25z^{-2}$: with $z^{-p}$, $P$ gives $\omega = 0.9273$ rad (1180.7 Hz), which is wrong, and $Q$ only gives the trivial roots 0 and $\pi$, so the second LSF is lost. The result still lies on the unit circle, so the error does not show up as an obvious failure. Use $z^{-(p+1)}$, which gives 0.7227 rad and $\pi/2$.

> **Quick recall** $P(z) = A(z) + z^{-(p+1)}A(z^{-1})$, $Q(z) = A(z) - z^{-(p+1)}A(z^{-1})$, $A = (P+Q)/2$; LSFs are root angles in $(0, \pi)$; ordered and interlaced means stable; close LSFs mark formants; example LSFs 0.7227 rad (920 Hz) and $\pi/2$ (2000 Hz).

### 3.6 LPC to LSF conversion

The conversion is a fixed recipe: build two polynomials, remove the two trivial roots, find the roots on the unit circle, take their angles, sort them, and convert to Hz. (recipe fix hai: banao, trivial root hatao, root nikalo, angle lo, sort karo)

> **Definition: LPC to LSF conversion** maps the predictor coefficients $a_1, \dots, a_p$ to the $p$ line spectral frequencies by forming $P(z)$ and $Q(z)$, finding their roots on the unit circle (after removing the trivial roots), and taking the angles of those roots.

**Fig 3.12 Â· Flowchart of LPC to LSF conversion**

Diagram labels: Start: LPC coefficients aâ‚ â€¦ aâ‚š | Find roots on the unit circle of the reduced Pâ€² and Qâ€² | Take angles Ï‰ = arg z of the roots in the upper half | Sort: 0 < Ï‰â‚ < â€¦ < Ï‰â‚š < Ï€ | Convert to Hz: f = Ï‰Â·f_s / 2Ï€ | Stop: p LSFs

Draw it: vertical flow of eight boxes (two ovals at the ends), the root-finding box highlighted.

- **Step 1, form the polynomials**: $P(z)$ and $Q(z)$ as in Topic 3.5, using the exponent $p+1$.
- **Step 2, remove trivial roots**: for even $p$, $P$ has the root $z = -1$ and $Q$ has $z = +1$. Dividing by $(1+z^{-1})$ and $(1-z^{-1})$ leaves reduced polynomials $P'$ and $Q'$, each of degree $p$, whose roots come in conjugate pairs.
- **Step 3, find the roots**: use polynomial root finding, or a grid search on the unit circle for sign changes followed by bisection. Chebyshev-polynomial root finding for LSFs is due to Kabal and Ramachandran (1986), as a published method.
- **Step 4, angles**: the roots that lie on the circle give $\omega = \arg z$. Use one root from each conjugate pair; the pairs give $p/2$ values from $P'$ and $p/2$ from $Q'$.
- **Step 5, sort**: arrange all $p$ values in ascending order (notes: this order keeps the filter stable).
- **Step 6, Hz**: $f = \dfrac{\omega f_s}{2\pi}$. At $f_s = 8$ kHz, $\omega = \pi$ maps to 4000 Hz.
- **Back conversion** (LSF to LPC): rebuild $P'(z) = 1 - 2\cos\omega_1\, z^{-1} + z^{-2}$ and the matching $Q'$ from the LSF pairs, multiply by $(1+z^{-1})$ and $(1-z^{-1})$, then $A(z) = \frac{P(z) + Q(z)}{2}$.

> **Worked Example: Order-2 conversion from $a_1 = 0.75$, $a_2 = -0.25$ **

> **LPC polynomial** (Unit II result): $A(z) = 1 - 0.75z^{-1} + 0.25z^{-2}$, so $p = 2$ and $z^{-(p+1)} = z^{-3}$.

> **Form $P$ **: $P(z) = A(z) + z^{-3}A(z^{-1}) = 1 - 0.5z^{-1} - 0.5z^{-2} + z^{-3}$.

> **Form $Q$ **: $Q(z) = A(z) - z^{-3}A(z^{-1}) = 1 - z^{-1} + z^{-2} - z^{-3}$.

> **Trivial roots**: $P(-1) = 1 + 0.5 - 0.5 - 1 = 0$, so $P = (1 + z^{-1})(1 - 1.5z^{-1} + z^{-2})$. And $Q(1) = 0$, so $Q = (1 - z^{-1})(1 + z^{-2})$.

> **Reduced**: $P' = 1 - 1.5z^{-1} + z^{-2}$ and $Q' = 1 + z^{-2}$.

> **Roots of $P'$ **: $z = 0.75 \pm j\,0.6614$ (both on the circle, $|z| = 1$). Angle: $\omega_1 = \arccos(0.75) = 0.7227$ rad.

> **Roots of $Q'$ **: $z = \pm j$. Angle: $\omega_2 = \pi/2 = 1.5708$ rad.

> **Hz at 8 kHz**: $f_1 = \dfrac{0.7227 \times 8000}{2\pi} = 920.2$ Hz; $f_2 = \dfrac{1.5708 \times 8000}{2\pi} = 2000$ Hz.

> **Interlacing check**: $0$ (Q), $0.7227$ (P), $1.5708$ (Q), $\pi$ (P): alternate, so the set is valid.

> **Back conversion**: $P = (1 + z^{-1})(1 - 1.5z^{-1} + z^{-2})$, $Q = (1 - z^{-1})(1 + z^{-2})$, so $\frac{P + Q}{2} = \dfrac{2 - 1.5z^{-1} + 0.5z^{-2}}{2} = 1 - 0.75z^{-1} + 0.25z^{-2}$. The original $A(z)$ is recovered.

> LSFs: $\omega_1 = 0.7227$ rad (920.2 Hz) and $\omega_2 = 1.5708$ rad (2000 Hz). Back conversion gives $A(z)$ exactly.

> **Mnemonic** "Build, Strip, Root, Angle, Sort, Hertz": the six steps in order.

> **Common mistake:** forgetting to remove the trivial roots. The roots at angle 0 and $\pi$ then look like two extra LSFs, so the count becomes $p + 2$. A second error to avoid is copying the notes' exponent $p$ instead of $p+1$ (checked in Topic 3.5: it gives 0.9273 rad instead of 0.7227 rad).

> **Quick recall** Build $P$, $Q$ with $z^{-(p+1)}$; strip $(1+z^{-1})$ and $(1-z^{-1})$; find unit-circle roots; take angles; sort; $f = \omega f_s/2\pi$. Example: $\omega = 0.7227$ rad (920.2 Hz), $\pi/2$ (2000 Hz); back: $A = (P+Q)/2$.

### 3.7 Quantization based on LSF

LSFs are quantized because they stay ordered and bounded, so a quantizer can keep the filter stable with a simple safeguard. (LSF ko quantize karte waqt bas order aur range bachana hota hai)

> **Definition: LSF quantization** maps each LSF, or a group of LSFs taken together, to a codebook level, so that the quantized LSFs stay inside $(0, \pi)$, stay in increasing order, and are sent as a fixed number of bits per frame.

**Fig 3.13 Â· Families of LSF quantization methods (class notes)**

Diagram labels: LSF quantization methods | Scalar | Each LSF alone | Simple, ignores links | Predictive | Predict from past frames | Quantize the residual | Vector | Whole LSF vector, one codebook | Captures correlation | Split vector | Sub-vectors, one codebook each | Balances cost and quality

Draw it: root box, four method boxes, two short notes under each.

- **Why LSFs are preferred** (notes): stability after quantization only while the quantized LSFs stay ordered, less sensitivity to quantization noise, perceptually meaningful bit allocation, and smooth interpolation between frames.
- **Scalar quantization** (notes): each LSF uses its own levels. Simple and cheap, but it ignores the dependence between neighbouring LSFs and can give larger errors.
- **Predictive quantization** (notes): predict the current LSFs from previous frames and quantize the residual. It reduces redundancy, but needs memory and prediction models.
- **Vector quantization** (notes): the LSF vector is matched to a codebook entry. It captures correlation and gives lower distortion at the same rate, but needs a large codebook and more search.
- **Split vector quantization** (notes): the vector is cut into sub-vectors, each with its own codebook. It balances complexity and performance, but may lose some dependence between sub-vectors.
- **Non-uniform and multistage schemes**: non-uniform steps follow the sensitivity of the LSFs; multistage VQ quantizes a coarse vector first and then the residual.
- **Bit allocation** (notes): give more bits to LSFs that are close together (small errors there are audible), to LSFs in perceptually sensitive regions, and to LSFs that mark formants.
- **Weighted distance**: codebook search uses a weighted squared error $d = \sum_i w_i(\omega_i - \hat{\omega}_i)^2$, where the weights $w_i$ reflect how sensitive the spectrum is to each LSF.

**Fig 3.14 Â· Stability safeguard after LSF quantization: clip, sort, enforce a minimum gap**

Diagram labels: Start: quantized LSF vector | Clip each value to [g, Ï€ âˆ’ g] (range) | Sort in ascending order (order) | Push neighbours apart by at least g (spacing) | Stop: stable LSF set | g

Draw it: vertical flow of five boxes, two ovals at the ends; the spacing box highlighted.

- **Ordering constraint** (notes): the quantized LSFs must stay ordered; the quantizer enforces this in both encoder and decoder.
- **Range limiting** (notes): every quantized LSF must stay between 0 and $\pi$.
- **Minimum spacing**: a small gap $g$ between neighbours guarantees strict ordering, so the synthesis filter stays stable.
- **Interpolation** (notes): the decoder can interpolate LSFs between the previous and current frame, which gives smoother speech and helps packet-loss concealment.
- **Interpolation per subframe** (weights differ by codec): a frame is split into subframes; for each subframe the decoder uses a weighted mix of the previous and current frame's LSFs, with the weight moving from the old frame to the new one across the frame. The filter then changes gradually, with no jump at the frame boundary.
- **Applications** (notes): speech coding in GSM-EFR, AMR and G.729 (the notes say "GSM"; this means GSM-EFR and AMR, not full-rate); speech synthesis (smooth interpolation); speaker recognition and voice conversion.

> **Worked Example: Stability safeguard (computed in Python)**

> Quantized LSFs (rad): $q = (0.70,\ 0.69,\ 1.60,\ 3.20)$, minimum gap $g = 0.05$.

> **Clip** to $[0.05,\ \pi - 0.05] = [0.05,\ 3.0916]$: $3.20$ becomes $3.0916$. Result $(0.70, 0.69, 1.60, 3.0916)$.

> **Sort**: $(0.69,\ 0.70,\ 1.60,\ 3.0916)$.

> **Spacing**, left to right: $0.70 \lt 0.69 + 0.05 = 0.74$, so the second value moves to $0.74$. $1.60 \gt 0.74 + 0.05$, unchanged. $3.0916 \gt 1.60 + 0.05$, unchanged.

> Stable LSF set: $(0.69, 0.74, 1.60, 3.0916)$ rad, with every gap at least 0.05 and all values inside $(0, \pi)$.

> **Worked Example: G.729 18-bit LSP quantizer (G.729 numbers)**

> G.729 quantizes the 10 LSPs with 18 bits: switch $L_0$ (1 bit) + first stage $L_1$ (7 bits) + second stage $L_2$ (5 bits) + $L_3$ (5 bits). Check: $1 + 7 + 5 + 5 = 18$ bits.

> Frame length $= 10$ ms $= 0.010$ s, so the LSP rate $= \dfrac{18}{0.010} = 1800$ bps $= 1.8$ kbps.

> The LSP part of G.729 takes 1.8 kbps. The method is switched MA-predictive two-stage VQ.

| Method | Complexity | Memory or codebook | Captures LSF correlation? |
|---|---|---|---|
| Scalar | Low (notes) | Small | No |
| Predictive | Moderate | Needs past frames and prediction model | Across frames |
| Vector | High (notes) | Large codebook | Yes |
| Split vector | Balanced (notes) | Several smaller codebooks | Within sub-vectors only |

> **Mnemonic** "CSG" for the safeguard: **C**lip to the range, **S**ort into order, keep a **G**ap between neighbours.

> **Be precise:** the class notes list GSM among the LSF codecs. That is true only for the later GSM codecs (Enhanced Full Rate, AMR). The original GSM full-rate codec (GSM 06.10, RPE-LTP) quantizes log area ratios, not LSFs: its 8 LARs take 36 of the 260 bits per 20 ms frame.

> **Quick recall** Quantize LSFs with scalar, predictive, vector or split-vector methods; keep them in $(0, \pi)$ and ordered (clip, sort, gap $g$); G.729 spends 18 bits per 10 ms frame, 1.8 kbps; GSM full-rate uses LARs, not LSFs.

### 3.8 LPC model of speech production

The LPC model says that a speech sample is a weighted sum of the past samples plus a small leftover (the excitation) scaled by a gain. (purane samples ka weighted sum + thoda sa bacha hua hissa = aaj ka sample)

> **Definition:** The **LPC model of speech production** treats speech as the output of an **all-pole** linear filter (the vocal tract) driven by an **excitation** signal (vocal-cord pulses for voiced sounds, noise for unvoiced sounds): $x[n] = \sum_{k=1}^{p} a_k\,x[n-k] + G\,u[n]$ where $u[n]$ is the excitation, $G$ the gain and $p$ the model order.

**Fig 3.15 Â· LPC speech production model: excitation chosen by the voiced/unvoiced switch, scaled by the gain, then shaped by the all-pole vocal-tract filter**

Diagram labels: Pulses, period T | White noise | V/UV switch | Gain G | 1 / A(z) | x[n] | voiced: pulses; unvoiced: noise

Draw it: two source boxes (pulses, noise) feeding a switch box, then a gain box, then the 1/A(z) box, with an arrow out labelled x[n].

- **Source-filter idea**: the vocal cords (source) make the sound, the vocal tract (filter) shapes it. LPC keeps only the filter part as $1/A(z)$ and models the source as a simple excitation. (source = awaaz ka srot, filter = mooh ka aakar)
- **Filter form**: $H(z) = \frac{G}{A(z)}, \qquad A(z) = 1 - \sum_{k=1}^{p} a_k z^{-k}$ The filter has only poles (no zeros), so it is an all-pole (IIR) model. Its peaks are the formants; they are sharp when the poles lie close to the unit circle.

**Excitation switch**: a frame is either voiced or unvoiced.

  1. **Voiced**: a pulse train with one pulse every pitch period $T$ (periodic, like the vocal folds opening and closing).
  2. **Unvoiced**: white noise (random, like air hissing through a narrow gap).
- **Pitch period**: $T = f_s / F_0$ samples. Example: $F_0 = 125$ Hz at $f_s = 8$ kHz gives $T = 8000/125 = 64$ samples, which is $64/8000 = 8$ ms. (pitch jitna chhota, pulses utne paas)
- **Gain $G$ **: sets the loudness. It is the RMS (root mean square) of the residual, so with $E_p$ = average squared residual from Levinson-Durbin, $G = \sqrt{E_p}$.
- **Parameters sent per frame**: the $p$ coefficients, the gain, the voicing flag, and the pitch period (only if voiced). These are sent instead of the raw samples.
- **Assumptions**: the vocal tract is linear; the source and the filter are independent; the vocal tract is stationary inside one 20-30 ms frame.
- **Applications** (class notes): speech compression (CELP, GSM, G.729), speech synthesis from the parameters, speaker recognition (vocal-tract features), and noise reduction.

| Parameter (per frame) | Symbol | What it describes |
|---|---|---|
| **LPC coefficients** | $a_1, \dots, a_p$ | Vocal-tract filter (formants) |
| **Gain** | $G$ | Energy of the excitation |
| **Voicing flag** | V / UV | Which excitation to use (1 bit) |
| **Pitch period** | $T$ | Spacing of the pulses (voiced frames only) |

**Fig 3.16 Â· Voiced excitation: pulses every T = 64 samples inside one 160-sample frame**

Diagram labels: T = 64 samples = 8 ms | n = 0 | n = 64 | n = 128 | one 20 ms frame = 160 samples at 8 kHz

Draw it: a baseline, three equally spaced upright spikes, and a double-headed arrow between the first two spikes labelled T.

> **Worked Example: Gain from the order-2 Levinson result**

> From the Unit II order-2 example: $R(0) = 5$, $R(1) = 3$, $R(2) = 1$ gives $a_1 = 0.75$, $a_2 = -0.25$.

> Residual energy $E_2 = R(0) - a_1 R(1) - a_2 R(2) = 5 - 0.75(3) - (-0.25)(1) = 3.0$

> Gain $G = \sqrt{E_2} = \sqrt{3.0} = 1.732$ (3 decimal places)

> $G = 1.732$

> **Worked Example: Impulse response of the all-pole filter (unit impulse as excitation)**

> Recursion from the model: $h[n] = 0.75\,h[n-1] - 0.25\,h[n-2] + G\,\delta[n]$, with $G = 1.732$

> $h[0] = G = 1.732$; $h[1] = 0.75(1.732) = 1.299$

> $h[2] = 0.75(1.299) - 0.25(1.732) = 0.974 - 0.433 = 0.541$

> $h[3] = 0.75(0.541) - 0.25(1.299) = 0.406 - 0.325 = 0.081$; $h[4] = 0.75(0.081) - 0.25(0.541) = -0.074$ (values rounded to 3 decimals; computed in Python)

> The response is a decaying oscillation that is almost gone after about 7 samples ($h[7] = -0.0098$): the poles sit at radius 0.5, well inside the unit circle.

Sharpness check (same pole angle 0.7227 rad, about 920 Hz, same unit numerator, computed in Python): pole radius 0.5 gives a peak of 6.09 dB and a 3 dB bandwidth of about 1418 Hz (a broad bump, peaking near 452 Hz); pole radius 0.95 gives a peak of 23.81 dB and a bandwidth of about 131 Hz (a sharp peak at 918 Hz). A formant is sharp because its pole lies close to the unit circle; the closer $|z|$ is to 1, the narrower and taller the peak.

> **Sign convention:** the class notes write $A(z) = 1 + \sum a_k z^{-k}$, so their residual is $e(n) = s(n) + \sum a_k s(n-k)$ and their $a_k$ equal minus ours. Both forms give the same filter. In the exam use one convention consistently; these notes use $A(z) = 1 - \sum a_k z^{-k}$, as in Units I-II.

> **Mnemonic AGVT**: **A** = $a_k$ (the filter), **G** = gain, **V** = voiced or unvoiced flag, **T** = pitch period. These four (with the coefficients) are everything the model sends.

> **Quick recall** $x[n] = \sum_{k=1}^{p} a_k x[n-k] + G\,u[n]$, $H(z) = G/A(z)$ with $A(z) = 1 - \sum a_k z^{-k}$. Voiced excitation = pulses every $T$ samples; unvoiced = white noise; $G = \sqrt{E_p}$.

### 3.9 Structures of LPC encoders and decoders

An LPC coder is two machines: the encoder analyses a frame and sends a few numbers, the decoder rebuilds the sound from those numbers. (encoder = analysis karke numbers bhejta hai, decoder = numbers se awaaz wapas banata hai)

> **Definition:** An **LPC encoder** converts each speech frame into a small set of parameters (quantized LPC coefficients, gain, pitch, voicing flag). An **LPC decoder** rebuilds the speech by passing an excitation, chosen from those parameters, through the all-pole synthesis filter $1/A(z)$.

#### Encoder: the steps in order

1. **Pre-emphasis**: $y[n] = x[n] - \alpha\,x[n-1]$, a high-pass filter $1 - \alpha z^{-1}$ that boosts the weaker high frequencies. Use $\alpha$ between 0.9 and 0.97.
2. **Framing and windowing**: cut the signal into 20-30 ms frames (160-240 samples at 8 kHz) and multiply each by a Hamming window to reduce edge effects.
3. **Autocorrelation**: compute $R(i)$ for $i = 0, \dots, p$ on the windowed frame.
4. **Levinson-Durbin**: solve the normal equations to get $a_1, \dots, a_p$ (and the reflection coefficients $k_m$).
5. **Convert the coefficients** to a safer form for transmission (reflection coefficients, log area ratios or LSFs).
6. **Pitch and voicing**: decide voiced or unvoiced; for voiced frames estimate the pitch period $T$.
7. **Gain**: compute the residual $e[n] = x[n] - \sum_{k=1}^{p} a_k x[n-k]$ and take its RMS value as $G$.
8. **Quantize and pack**: quantize every parameter and pack the bits of one frame into a bitstream.

**Fig 3.17 Â· LPC encoder block flow, from raw speech to one frame of bits**

Diagram labels: Speech | x[n] | Pre-emphasis | 1 - \alpha z^{-1} | Framing and Hamming window | 20-30 ms | Autocorrelation | R(i) | Levinson-Durbin: | a_k |, | k_m | Convert: |, LAR or LSF | Pitch | T | and voicing flag | Gain | G | from residual RMS | Quantize and pack bits | Bitstream for one frame

Draw it: 10 boxes top to bottom with arrows: speech, pre-emphasis, framing/window, autocorrelation, Levinson-Durbin, convert (k_m, LAR or LSF), pitch and voicing, gain, quantize and pack, bitstream.

#### Decoder: the steps in order

1. **Unpack and dequantize**: read the frame's bits and recover approximate $a_k$ (or $k_m$ / LSFs), $G$, $T$ and the voicing flag.
2. **Excitation**: voiced frame gives a pulse train with period $T$; unvoiced frame gives white noise.
3. **Gain**: multiply the excitation by $G$.
4. **Synthesis filter**: pass it through $H(z) = G/A(z)$, the all-pole filter built from the same $a_k$.
5. **De-emphasis**: undo the pre-emphasis (the inverse filter of $1 - \alpha z^{-1}$).
6. **Smoothing** (optional): interpolate the parameters between frames so that the sound does not jump.

**Fig 3.18 Â· LPC decoder block flow, from bits back to speech**

Diagram labels: Bitstream in | Unpack and dequantize | a_k |, | G | T |, V/UV | Excitation: pulses or noise | Multiply by gain | Synthesis filter | 1/A(z) | De-emphasis | Speech out

Draw it: 7 boxes top to bottom: bitstream in, unpack, excitation (pulses or noise), gain, 1/A(z), de-emphasis, speech out.

| Point | Encoder (analysis) | Decoder (synthesis) |
|---|---|---|
| **Input** | Raw speech samples | Bits for each frame |
| **Output** | Bits for each frame | Speech samples |
| **Main job** | Find the filter and the excitation parameters | Rebuild the sound from them |
| **Filter used** | $A(z)$ (inverse filtering gives the residual) | $1/A(z)$ (all-pole synthesis) |
| **Cost** | High: autocorrelation, Levinson-Durbin, pitch search | Low: one filter and one excitation generator |

> **Worked Example: Bit rate of a fixed-size frame (GSM full rate)**

> Frame length: 20 ms at 8 kHz = $0.020 \times 8000 = 160$ samples.

> Bits per frame: 260.

> Bit rate $= \dfrac{260 \text{ bits}}{0.020 \text{ s}} = 13000$ bit/s $= 13$ kbps.

> 13 kbps, against 64 kbps for 8-bit PCM at 8 kHz

> **Worked Example: LPC-10 bit rate (US Federal Standard 1015)**

> Frame: 180 samples at 8 kHz, so duration $= 180/8000 = 0.0225$ s $= 22.5$ ms.

> Bits per frame: 54. Bit rate $= \dfrac{54}{0.0225} = 2400$ bit/s.

> Check against the 8 kHz PCM reference: $8000 \times 8 = 64000$ bit/s, so LPC-10 uses $2400/64000 = 3.75\%$ of the PCM rate.

> 2.4 kbps (54 bits per 22.5 ms frame)

**Advantages of LPC-based systems** (notes):

  1. **High compression**: about 13 kbps in GSM, 2.4 kbps in LPC-10.
  2. **Intelligibility**: the essential speech features survive.
  3. **Low complexity**: fit for real-time work on small devices.
  4. **Flexible**: works across speakers and languages once tuned.
- **Limitations** (notes): synthetic, robotic quality at low rates; poor performance in noise; quantization can cause instability or distortion. Unit III Â§3.11 lists them in full.

> **Sign convention:** the class notes write the decoder filter as $S(z) = \dfrac{G}{1 + \sum a_k z^{-k}}$, i.e. $A(z) = 1 + \sum a_k z^{-k}$, so their $a_k$ equal minus ours. Both forms give the same filter. In the exam use one convention consistently; these notes use $H(z) = G/A(z)$ with $A(z) = 1 - \sum a_k z^{-k}$, as in Units I-II.

Pre-emphasis: $\alpha$ is typically 0.9-0.97. At $\alpha = 1$ the filter $1 - z^{-1}$ would remove DC (zero gain at 0 Hz) completely.

> **Mnemonic** encoder steps **P F A L C P G P**: **P**re-emphasis, **F**raming, **A**utocorrelation, **L**evinson, **C**onvert, **P**itch and voicing, **G**ain, **P**ack the bits. Decoder runs them back: unpack, excite, gain, synthesise, de-emphasise.

> **Quick recall** Encoder: frame, window, $R(i)$, Levinson-Durbin, pitch and voicing, gain, quantize. Decoder: dequantize, excitation (pulses or noise), $\times G$, $G/A(z)$, de-emphasis. GSM: $260/0.020 = 13$ kbps; LPC-10: $54/0.0225 = 2.4$ kbps.

### 3.10 Voicing detection

Voicing detection decides, frame by frame, whether the sound came from vibrating vocal cords (voiced) or from air noise (unvoiced). (har frame batao: gala hila (voiced) ya sirf hawa ki awaaz (unvoiced))

> **Definition: Voicing detection** is the classification of each speech frame as **voiced** (quasi-periodic excitation from the vocal folds, e.g. vowels and nasals) or **unvoiced** (noise-like excitation, e.g. the fricatives /s/ and /f/), usually with a binary flag.

**Fig 3.19 Â· Features used for voicing decisions, grouped by what they measure**

Diagram labels: Voicing features | Time domain | ZCR (low = voiced) | Short-time energy | Autocorrelation peak at T | Predictor based | R(1)/R(0) = k1 | Prediction gain G_p | Band energy | Low band vs high band

Draw it: a root box "Voicing features" with three child boxes (Time domain, Predictor based, Band energy), each with 2-3 leaf boxes.

- **Why it matters**: the voiced/unvoiced choice decides the excitation (pulses or noise) in the decoder. The pitch period is estimated only for voiced frames. (galat flag = galat excitation = galat awaaz)
- **Typical frame**: 20-30 ms, decided for every frame; the decisions are then smoothed across neighbouring frames to remove jumps.
- **Zero-crossing rate (ZCR)**: how often the sign changes. Voiced sounds have smooth waveforms (low ZCR); unvoiced sounds are noise-like (high ZCR). $Z = \frac{1}{2N}\sum_{n} \big|\text{sgn}(x[n]) - \text{sgn}(x[n-1])\big|$
- **Short-time energy (STE)**: energy of one frame, $E = \sum_n x^2[n]$. Voiced frames are usually louder; unvoiced frames are weaker and more variable.
- **Autocorrelation at the pitch lag**: voiced frames show a strong peak of $R(T)/R(0)$ at the pitch period $T$; unvoiced frames show a weak or no peak.
- **First reflection coefficient**: $k_1 = R(1)/R(0)$ (the Levinson-Durbin value for order 1). It is large and positive for voiced frames with strong low-frequency energy and close to 0 for noise. Its threshold has to be tuned for each system.
- **Prediction gain**: $G_p = 10\log_{10}(\sigma_x^2/\sigma_e^2)$ dB. Voiced frames predict well (high $G_p$); unvoiced frames do not (low $G_p$), as in Unit II Â§2.2.
- **Band energy**: voiced energy is concentrated in the low frequencies, unvoiced energy is spread over the high frequencies (class notes). Compare the low-band and high-band energy of the frame.
- **Decision logic**: combine several features with thresholds or a rule set (classic methods). Single features fail in noise, so use at least two.

**Fig 3.20 Â· Voicing decision flow: compute the features, then a decision with two conditions**

Diagram labels: Speech frame (20 ms) | Compute ZCR, E, R(1)/R(0) | ZCR low and R(1)/R(0) high? | yes | Voiced: pulse train | no | Unvoiced: noise | Voicing flag sent: 1 = voiced, 0 = unvoiced

Draw it: a box at the top, a box below it, a diamond with the two conditions, a "yes" branch straight down to a voiced box, a "no" branch right to an unvoiced box.

| Feature | Voiced | Unvoiced | Source |
|---|---|---|---|
| **ZCR** | Low | High | Class notes |
| **Short-time energy** | Usually high | Low or variable | Class notes |
| **Autocorrelation at $T$ ** | Strong peak | Weak or none | Class notes |
| ** $R(1)/R(0)$ ** | Large, positive | Near 0 | Tendency only; tune |
| **Prediction gain $G_p$ ** | High | Low | Unit II Â§2.2 |
| **Band energy** | Concentrated low | Spread high | Class notes |

> **Worked Example: Two frames, one voiced-like and one noise-like**

> Frame A (Unit II voiced-like frame): $x = [2, 4, 6, 5, 3, 1, -1, -2]$, $N = 8$.

> Energy $E = 2^2 + 4^2 + \dots + (-2)^2 = 96$.

> Signs: $+ + + + + + - -$, so 1 sign change. $Z = \dfrac{2 \times 1}{2 \times 8} = 0.125$.

> $R(1)/R(0) = 81/96 = 0.844$. Prediction gain $G_p = 6.06$ dB (p = 1, Unit II).

> Decision with the illustrative thresholds $R(1)/R(0) \gt 0.5$ and $Z \lt 0.25$: $0.844 \gt 0.5$ and $0.125 \lt 0.25$, so **voiced**.

> Frame B (Unit II noise-like frame): $x = [-2, -1, 1, -2, 3, 1, 2, -1]$, $N = 8$.

> Energy $E = 25$. Signs: $- - + - + + + -$, so 4 sign changes. $Z = \dfrac{2 \times 4}{16} = 0.5$.

> $R(1)/R(0) = -4/25 = -0.16$. Prediction gain $G_p = 0.32$ dB (p = 1, Unit II).

> Decision: $-0.16 \gt 0.5$ is false, so **unvoiced**. Both tests agree with the decision: $Z = 0.5 \gt 0.25$ as well.

> Frame A: $Z = 0.125$, $E = 96$, $R(1)/R(0) = 0.844$, voiced. Frame B: $Z = 0.5$, $E = 25$, $R(1)/R(0) = -0.16$, unvoiced.

The thresholds 0.5 and 0.25 are chosen only for this example, to show the logic. Real coders set them from data (the class notes do not give values).

> **Common mistake:** a high ZCR means noise-like (unvoiced), not "more voiced". Voiced sounds are smooth and cross zero rarely. Also, energy alone does not decide: a loud fan or a shout can have high energy, so energy is always combined with another feature.

What a wrong decision sounds like:

- **Voiced frame called unvoiced**: the pulses are replaced by noise, so a vowel sounds breathy or whispery (hoarse).
- **Unvoiced frame called voiced**: the noise is replaced by a pulse train, so a fricative gets a buzzy tone.

**Applications** (class notes, inside this syllabus): speech coding (excitation choice), pitch estimation (voiced frames only), speech synthesis, and voice activity detection (telling speech from silence or noise).

> **Mnemonic ZEAR**: **Z**ero-crossing rate, **E**nergy, **A**utocorrelation at the pitch lag, **R**eflection coefficient R(1)/R(0). Voiced = low Z, high E, strong A, high R.

> **Quick recall** Voiced = low ZCR, high energy, strong autocorrelation peak at $T$, $R(1)/R(0)$ large, high $G_p$, low-frequency energy. Unvoiced = the opposite. Use at least two features; the decision is sent as a 1-bit flag.

### 3.11 Limitations of the LPC model

LPC is simple and cheap, but it assumes a lot: a straight-line vocal tract, only poles, one fixed excitation type, and a clean, steady signal. (sasta aur tez, par maante bahut saari baatein: seedhi nali, sirf poles, do hi source, saaf awaaz)

> **Limitation of the LPC model:** a place where the model's assumptions differ from real speech, so the decoded speech is less accurate, less natural or less stable than the original.

**Fig 3.21 Â· Limitations of the LPC model, grouped into model, excitation, analysis and perception/coding**

Diagram labels: LPC limitations | Model | All-pole only (no zeros) | Linear vocal tract | Fixed order p | Excitation | Binary: pulses or noise | Mixed voicing (/z/) | Pitch and voicing errors | Analysis | Stationary frame assumed | Noise corrupts R(i) | Coarticulation ignored | Perception and coding | MSE is not perceptual | Quantization sensitivity | Robotic sound, speaker variation

Draw it: a root box "LPC limitations" with four child boxes, each with three leaf boxes listing one limitation each.

- **All-pole model**: the vocal tract is modelled with poles only. Nasal sounds and fricatives have **zeros** (anti-resonances), and the lip radiation adds zeros too; an all-pole model misses the spectral dips they create.
- **Linearity**: real speech has non-linear parts: turbulent airflow in fricatives, non-linear vocal-fold motion, and coupling between the nasal and oral cavities.
- **Binary excitation**: each frame is pure pulses or pure noise. Mixed sounds such as /z/ (voiced plus fricative) and natural changes in the pitch pulse shape are lost.
- **Quantization sensitivity**: a small error in $a_k$ can move a pole out of the unit circle and make the synthesis filter unstable (worked example below).
- **Not perceptual**: LPC minimises the mean squared error, which does not match human hearing (masking, loudness, pitch sensitivity). Perceptual weighting is the fix.
- **Noise**: the autocorrelation becomes unreliable, the coefficients get distorted, and pitch and voicing detection fail.
- **Stationarity**: a 20-30 ms frame is assumed steady. Plosives change faster than that, and a frame boundary can cut a phoneme in two.
- **Pitch and voicing errors**: a wrong flag or a wrong $T$ gives the wrong excitation, which shows up as buzz or breathiness.
- **Fixed order**: the same $p$ (about 10 at 8 kHz) is used for every sound, so simple sounds are over-modelled and complex sounds under-modelled.
- **Speaker and language variation**: the coefficients differ between speakers and languages, so one setting does not fit all and tuning is needed.
- **Synthetic quality**: decoded speech sounds robotic or flat, especially at low bit rates, because of the simple source-filter split.
- **Coarticulation**: each frame is analysed on its own, so the smooth influence of neighbouring sounds is not modelled.

| Limitation | Effect | Remedy |
|---|---|---|
| All-pole only | Nasal and fricative dips missed | Pole-zero (ARMA) models; higher order |
| Binary excitation | No mixed voicing; buzzy or breathy sound | CELP codebooks; mixed-excitation coders such as MELP |
| Quantization sensitivity | Instability, artifacts | LSF representation; re-sorting and minimum spacing (notes) |
| MSE criterion | Errors audible even when MSE is small | Perceptual weighting (notes) |
| Noise | Wrong coefficients, pitch and voicing | Noise suppression before analysis; robust detectors |
| Stationarity | Artifacts at plosives and frame edges | Shorter or adaptive frames; multi-band or adaptive LPC (notes) |
| Pitch and voicing errors | Wrong excitation type | Better pitch search; smoothing across frames |
| Fixed order | Over- or under-fit | Higher order, with more bits per frame |
| Speaker and language | Needs retuning | Adaptive LPC (notes) |
| Robotic sound | Poor naturalness at low rates | CELP model (notes); LSF quantization (notes) |

> **Worked Example: Why small quantization errors matter (first-order all-pole filter)**

> Take the simplest all-pole filter $H(z) = \dfrac{1}{1 - a\,z^{-1}}$. Its impulse response is $h[n] = a^n$ for $n \ge 0$, and it is stable only if $|a| \lt 1$.

> Case 1, $a = 0.99$ (inside the circle): $h[10] = 0.9044$, $h[100] = 0.366$, $h[200] = 0.134$. The response decays.

> Case 2, $a = 1.01$ (outside the circle): $h[10] = 1.1046$, $h[100] = 2.705$, $h[200] = 7.316$. The response grows without limit.

> The coefficient changed by only $1.01 - 0.99 = 0.02$, and the pole crossed the unit circle. Values rounded to 4 decimals, computed in Python.

> A tiny quantization error on a coefficient can turn a stable vocal-tract filter into an unstable one. Quantize reflection coefficients or LSFs instead, which keeps stability easy to check.

> **Common mistake:** "Levinson-Durbin gives a stable filter, so the quantized filter is stable too." Not true. The stability proof holds for the unquantized coefficients (all $|k_m| \lt 1$). Once the $a_k$ themselves are rounded, the poles can move out. This is why the coders quantize $k_m$, LAR or LSF, where stability is checked directly.

> **Mnemonic MEAP**: **M**odel (all-pole, linear, fixed order), **E**xcitation (binary, mixed voicing, pitch errors), **A**nalysis (stationarity, noise, coarticulation), **P**erception and coding (MSE, quantization, robotic sound, speaker variation).

> **Quick recall** LPC fails on zeros (nasals), mixed excitation (/z/), noise, fast changes, and quantization (instability), and it sounds robotic. Remedies: CELP, LSF, perceptual weighting, pole-zero models, adaptive LPC, MELP. Stable before quantization does not mean stable after it.

### 3.12 Short answers (1.5 marks)

- **1. Why is an LPC coefficient $a_k$ hard to quantize directly?**: It is unbounded, so the step size is hard to choose; after rounding the poles can move outside the unit circle, so the filter may become unstable; and small errors in $a_k$ change the spectrum a lot.

- **2. What does a scalar quantizer do with an LPC coefficient?**: It rounds each coefficient on its own to the nearest level in a codebook and sends the index. It ignores the link between coefficients; vector quantization groups them to capture that link.

- **3. Define spectral distortion (SD).**: $SD = \sqrt{\frac{1}{N}\sum_k [10\log_{10}S(k) - 10\log_{10}\hat{S}(k)]^2}$ dB: the root-mean-square difference of the original and quantized log spectra over $N$ frequency points.

- **4. When is a quantizer called transparent?**: When the average SD is about 1 dB, fewer than 2% of frames have SD between 2 and 4 dB, and no frame is above 4 dB (Paliwal and Atal, 1993, as published).

- **5. Give the reflection coefficient stability condition.**: The all-pole synthesis filter is stable if and only if $|k_m| \lt 1$ for every $m = 1, \dots, p$, where $k_m$ come from Levinson-Durbin.

- **6. Write the log area ratio and its inverse.**: $g_m = \log_{10}\frac{1+k_m}{1-k_m}$ and $k_m = \frac{10^{g_m}-1}{10^{g_m}+1}$. Some books use $\ln$ or swap the fraction (sign convention only).

- **7. Why do LARs suit quantization better than RCs?**: The LAR stretches the range near $k = \pm 1$, where the filter is most sensitive: $dg/dk = 2/(\ln 10\,(1-k^2))$ is large there, so a uniform LAR grid gives a finer $k$ grid exactly where it is needed.

- **8. State the optimal bit allocation rule for M parameters.**: $b_i = \bar{b} + \frac{1}{2}\log_2\frac{\sigma_i^2}{G}$, where $G$ is the geometric mean of the variances. The bits add up to $M\bar{b}$.

- **9. What is the bit rate of GSM's LAR block and of LPC-10?**: GSM LAR block: 36 bits per 20 ms frame, so 1.8 kbps. LPC-10: 54 bits per 22.5 ms frame, so 2.4 kbps.

- **10. Write the LSF polynomials P(z) and Q(z).**: $P(z) = A(z) + z^{-(p+1)}A(z^{-1})$ and $Q(z) = A(z) - z^{-(p+1)}A(z^{-1})$. Their unit-circle root angles are the LSFs, and $A(z) = (P(z)+Q(z))/2$.

- **11. What properties must a valid set of LSFs have?**: Each LSF lies in $(0, \pi)$; they are strictly increasing; the roots of $P$ and $Q$ interlace. Ordered LSFs mean a stable filter.

- **12. Give the LPC to LSF conversion steps in order.**: Form $P$ and $Q$ with exponent $p+1$; remove the trivial roots at $z = -1$ (from $P$) and $z = +1$ (from $Q$); find the unit-circle roots; take their angles; sort; convert to Hz with $f = \omega f_s / 2\pi$.

- **13. What is the stability safeguard after LSF quantization?**: Clip each LSF to the allowed range, sort them into ascending order, and push neighbours apart by a minimum gap. The result is strictly ordered, so the filter stays stable.

- **14. How many bits does the G.729 LSP quantizer use, and what is its rate?**: 18 bits (1 + 7 + 5 + 5, switched MA-predictive two-stage VQ) per 10 ms frame, which is 1.8 kbps.

- **15. Write the LPC model of speech production.**: $x[n] = \sum_{k=1}^{p} a_k x[n-k] + G\,u[n]$, so $H(z) = G/A(z)$ with $A(z) = 1 - \sum_{k=1}^{p} a_k z^{-k}$. The vocal tract is an all-pole filter driven by the excitation $u[n]$.

- **16. What is the excitation for a voiced and an unvoiced frame?**: Voiced: a pulse train with one pulse every pitch period $T$. Unvoiced: white noise. A binary voicing flag chooses between them.

- **17. How is the gain $G$ obtained?**: $G$ is the RMS value of the residual, so $G = \sqrt{E_p}$, where $E_p$ is the residual energy from Levinson-Durbin. It sets the loudness. Example: $E_2 = 3.0$ gives $G = 1.732$.

- **18. A voice has $F_0 = 125$ Hz and $f_s = 8$ kHz. What is the pitch period in samples?**: $T = f_s / F_0 = 8000 / 125 = 64$ samples, which is 8 ms. In a 20 ms frame (160 samples) there are 2 or 3 pulses, depending on where the first pulse falls.

- **19. Give the LPC encoder steps in order.**: Pre-emphasis, framing and windowing, autocorrelation, Levinson-Durbin, conversion of the coefficients, pitch and voicing, gain, then quantization and packing of the bits.

- **20. What does the decoder do?**: Unpacks and dequantizes the parameters, builds the excitation (pulses or noise), multiplies by $G$, passes it through $1/A(z)$, then de-emphasises. Optional smoothing is applied between frames.

- **21. What is the bit rate of LPC-10?**: 54 bits per frame of 180 samples at 8 kHz, so the frame lasts 22.5 ms. Bit rate $= 54 / 0.0225 = 2400$ bit/s $= 2.4$ kbps.

- **22. What is the GSM full-rate bit rate?**: 260 bits per 20 ms frame (160 samples at 8 kHz). Bit rate $= 260 / 0.020 = 13000$ bit/s $= 13$ kbps (fact sheet).

- **23. Define the zero-crossing rate and its value for voiced speech.**: $Z = \frac{1}{2N}\sum_{n} |\text{sgn}(x[n]) - \text{sgn}(x[n-1])|$, the rate at which the sign changes. Voiced frames are smooth and have a low ZCR; unvoiced frames are noise-like and have a high ZCR.

- **24. Why is $R(1)/R(0)$ used for voicing?**: It is the first reflection coefficient $k_1$. It is large for voiced frames with strong low-frequency energy and near 0 for noise. The threshold must be tuned for each system.

- **25. What sound does a voicing error make?**: A voiced frame marked unvoiced sounds breathy or whispery. An unvoiced frame marked voiced gets a buzzy tone.

- **26. Why does the all-pole model fail on nasal sounds?**: Nasals and fricatives have zeros (anti-resonances), which an all-pole model cannot represent. The model then misses the spectral dips.

- **27. Why is quantizing the $a_k$ directly risky?**: A small error can move a pole across the unit circle, so the synthesis filter becomes unstable. Stability from Levinson-Durbin holds only before quantization. Quantizing $k_m$, LAR or LSF keeps stability easy to check.

- **28. Name two remedies for the limitations of LPC.**: CELP (codebook excitation instead of binary pulse or noise) and LSF quantization (stability and better quantization). Perceptual weighting and adaptive LPC are other remedies in the notes.

### 3.13 Long-answer frames (15 marks)

#### Q1. Explain the need for quantization of LPC parameters. Discuss why direct quantization of the predictor coefficients is poor, and name the alternative representations.

1. Definition: quantization maps real-valued LPC parameters to a finite set of levels; the index is sent.
2. Why needed: a 20 ms frame means 50 frames per second; the bits must be limited.
3. Problem 1: direct $a_k$ are unbounded, so the step size is hard to choose.
4. Problem 2: after rounding the poles can leave the unit circle; the filter is unstable.
5. Problem 3: small errors in $a_k$ change the spectrum a lot.
6. Alternatives: reflection coefficients $k_m$ (bounded), log area ratios $g_m$, line spectral frequencies.
7. Draw Fig 3.1 (tree of representations: direct, RC, LAR, LSF, with their range notes).
8. Scalar vs vector quantization of LPC: scalar rounds each coefficient alone; VQ groups them.
9. Worked example: $a_1 = 0.7321$ with step 0.1 gives index 7 and quantized value 0.7; draw Fig 3.2.
10. Bit rate: bits per frame divided by frame length; GSM LAR 36 / 0.020 = 1.8 kbps; LPC-10 54 / 0.0225 = 2.4 kbps.
11. Comparison table: range, stability after quantization, complexity for $a_k$, $k_m$, $g_m$, LSF.
12. Conclusion: quantize a stable, bounded representation, not the raw $a_k$. If asked as 7.5 + 7.5: (a) = points 1-6, (b) = points 7-10.

#### Q2. Define spectral distortion measures. Derive the SD formula, compute it for a short example, and state the transparency criterion.

1. Definition: a single number comparing two spectra; SD is the RMS difference of the log spectra.
2. Why dB: the ear responds roughly to log power; $10\log_{10}$ converts power ratios to dB.
3. Formula: $SD = \sqrt{\frac{1}{N}\sum_k [10\log_{10}S(k) - 10\log_{10}\hat{S}(k)]^2}$ dB.
4. Model spectrum: $S(\omega) = 1/|A(e^{j\omega})|^2$ with $G = 1$.
5. Example: $a_1 = 0.7321$ vs quantized $0.7$, five points $0$ to $\pi$; differences in dB are $0.5223, 0.1511, -0.1857, -0.1570, -0.1418$.
6. Sum of squares 0.3749, $SD = \sqrt{0.3749/5} = 0.2738$ dB.
7. Draw Fig 3.3 (original and quantized envelopes, dB against $\omega$).
8. Transparency criterion: average SD about 1 dB, under 2% of frames at 2-4 dB, none above 4 dB.
9. Other measures from the notes: LSD, Itakura-Saito (asymmetric), cepstral distance, spectral envelope distance; draw Fig 3.4.
10. Perceptual check: listening tests and PESQ, since SD does not always match hearing. If asked as 7.5 + 7.5: (a) = points 1-6, (b) = points 7-10.

#### Q3. Explain reflection coefficients and log area ratios for quantization. Give the LAR definition, its inverse, and show why the LAR grid is fine near $|k| = 1$.

1. Definition: $k_m$ are PARCOR coefficients from Levinson-Durbin, one per order.
2. Stability: all-pole filter stable if and only if every $|k_m| \lt 1$.
3. Acoustic tube: each junction reflects part of the wave; draw Fig 3.5 (four sections with areas 100, 60, 80, 40; $k$ at each junction).
4. Quantizing RCs: normalise, choose uniform or non-uniform steps, codebook, nearest entry.
5. LAR: $g_m = \log_{10}\frac{1+k_m}{1-k_m}$; inverse $k_m = \frac{10^{g_m}-1}{10^{g_m}+1}$.
6. Example: $k_1 = 0.6$, $k_2 = -0.25$ give $g_1 = 0.6021$, $g_2 = -0.2218$; inverse recovers both.
7. Sensitivity: $dg/dk = 2/(\ln 10\,(1-k^2))$; values 0.8686 at $k = 0$ and 4.5715 at $k = 0.9$; draw Fig 3.6 (LAR against $k$).
8. A LAR step of 0.1 is a k step of 0.1151 at $k = 0$ but 0.0219 at $k = 0.9$: a finer grid where the filter is sensitive.
9. GSM full-rate LAR block: 8 LARs, 6, 6, 5, 5, 4, 4, 3, 3 bits = 36 bits per 20 ms = 1.8 kbps; draw Fig 3.7.
10. Comparison RC vs LAR: range, stability, perceptual linearity (notes), complexity (notes), use. If asked as 7.5 + 7.5: (a) = points 1-6, (b) = points 7-11.

#### Q4. Explain bit allocation. Derive the optimal high-rate allocation rule, apply it to a four-parameter example, and state the factors that drive bit allocation.

1. Definition: distribute a fixed budget of bits among parameters to minimise total distortion.
2. Purpose: efficiency, optimization, adaptability (notes).
3. Factors: energy, perception, quantization error sensitivity, bandwidth (E-P-E-B); draw Fig 3.8 (allocation flow).
4. Methods: uniform, static table, sensitivity-based (non-uniform), adaptive, rate-distortion optimization.
5. Greedy marginal-return: give the next bit to the parameter with the largest distortion fall.
6. Optimal rule: $b_i = \bar{b} + \frac{1}{2}\log_2\frac{\sigma_i^2}{G}$, $G$ the geometric mean; bits sum to $M\bar{b}$.
7. Example: variances 9, 3, 1, 0.5, average 3 bits, $G = 1.9168$; real bits 4.1156, 3.3231, 2.5306, 2.0306 (sum 12).
8. Round by largest remainder: $(4, 3, 3, 2)$, total 12; draw Fig 3.9.
9. Why the log: each bit halves the step, cutting noise by 4 (about 6 dB per bit).
10. LPC-10 check: 54 bits per 22.5 ms = 2.4 kbps. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-10.

#### Q5. Explain line spectral frequencies. Define P(z) and Q(z), list the properties of LSFs, and show the interlacing and the stability condition on the order-2 example.

1. Definition: LSFs are angles of the unit-circle roots of $P(z)$ and $Q(z)$; they describe $A(z)$ exactly.
2. Why LSFs (notes): stability after quantization, low sensitivity, perceptual bit allocation, interpolation.
3. $P(z) = A(z) + z^{-(p+1)}A(z^{-1})$, $Q(z) = A(z) - z^{-(p+1)}A(z^{-1})$, $A = (P+Q)/2$.
4. Trivial roots: $z = -1$ in $P$ (angle $\pi$) and $z = +1$ in $Q$ (angle 0) for even $p$.
5. Range: each LSF in $(0, \pi)$; ordering $\omega_1 \lt \dots \lt \omega_p$.
6. Interlacing: roots of $P$ and $Q$ alternate around the circle; draw Fig 3.10 (roots on the unit circle).
7. Example: LSFs 0.7227 rad and $\pi/2$; Hz at 8 kHz: 920.2 Hz and 2000 Hz; draw Fig 3.11.
8. Formants: close LSF pairs mark a resonance peak; wide gaps mean a flat region.
9. Stability: ordered LSFs mean the synthesis filter $1/A(z)$ is stable.
10. Common error to avoid: the exponent must be $p+1$, not $p$; with $p$ the first LSF comes out wrong. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-10.

#### Q6. Describe the conversion of LPC coefficients to LSFs step by step, with a worked order-2 example, and state how LSFs convert back to LPC.

1. Start from $A(z) = 1 - 0.75z^{-1} + 0.25z^{-2}$ ($p = 2$).
2. Form $P(z) = 1 - 0.5z^{-1} - 0.5z^{-2} + z^{-3}$ and $Q(z) = 1 - z^{-1} + z^{-2} - z^{-3}$.
3. Remove trivial roots: $P = (1+z^{-1})(1 - 1.5z^{-1} + z^{-2})$ and $Q = (1-z^{-1})(1+z^{-2})$.
4. Roots of $P'$: $0.75 \pm j0.6614$, angle $\omega_1 = \arccos 0.75 = 0.7227$ rad.
5. Roots of $Q'$: $\pm j$, angle $\omega_2 = \pi/2 = 1.5708$ rad.
6. Hz: $f = \omega f_s/2\pi$ gives 920.2 Hz and 2000 Hz at 8 kHz.
7. Draw Fig 3.12 (flow: build, strip, root, angle, sort, Hz).
8. Interlacing check: $0$ (Q), $0.7227$ (P), $1.5708$ (Q), $\pi$ (P).
9. Root finding: direct polynomial roots, or grid search with sign changes and bisection; Chebyshev method (Kabal and Ramachandran, 1986).
10. Back conversion: $P'(z) = 1 - 2\cos\omega_1 z^{-1} + z^{-2}$, multiply by $(1+z^{-1})$ and $(1-z^{-1})$, then $A = (P+Q)/2$, which gives $1 - 0.75z^{-1} + 0.25z^{-2}$ again. If asked as 7.5 + 7.5: (a) = points 1-6, (b) = points 7-10.

#### Q7. Explain quantization based on LSFs: why they are preferred, the methods (scalar, predictive, vector, split VQ), the stability safeguard, and the G.729 quantizer.

1. Definition: map LSFs (singly or grouped) to codebook levels while keeping them in $(0, \pi)$ and ordered.
2. Why LSFs: stability when ordered, low sensitivity, perceptual bit allocation, smooth interpolation (notes).
3. Scalar: each LSF alone; simple, ignores dependence (notes).
4. Predictive: predict from past frames, quantize the residual; needs memory (notes).
5. Vector: whole vector, captures correlation, large codebook (notes).
6. Split VQ: sub-vectors with own codebooks; balances cost and quality (notes); draw Fig 3.13 (method tree).
7. Stability safeguard: clip to $[g, \pi-g]$, sort, push neighbours apart by $g$; draw Fig 3.14.
8. Example: $(0.70, 0.69, 1.60, 3.20)$ with $g = 0.05$ becomes $(0.69, 0.74, 1.60, 3.0916)$.
9. G.729: 18 bits per 10 ms frame (1 + 7 + 5 + 5), 1.8 kbps; switched MA-predictive two-stage VQ.
10. The notes' list of GSM as an LSF codec is wrong for GSM full-rate (LARs, 36 of 260 bits); GSM-EFR and AMR do use LSFs. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-10.

#### Q8. Explain the LPC model of speech production. Draw the block diagram and explain the excitation.

1. Introduce LPC: speech is the output of a vocal-tract filter driven by an excitation (source-filter idea).
2. State the model: $x[n] = \sum_{k=1}^{p} a_k x[n-k] + G\,u[n]$, with $p$ the order, $a_k$ the coefficients, $G$ the gain, $u[n]$ the excitation.
3. Write the filter: $H(z) = G/A(z)$, $A(z) = 1 - \sum_{k=1}^{p} a_k z^{-k}$; it is all-pole, so its peaks are the formants.
4. Draw Fig 3.15 (pulses or noise, V/UV switch, gain G, 1/A(z), output x[n]).
5. Voiced excitation: a pulse train, one pulse every pitch period $T = f_s/F_0$ samples.
6. Numerical: $F_0 = 125$ Hz, $f_s = 8$ kHz gives $T = 64$ samples (8 ms); draw Fig 3.16 with pulses at n = 0, 64, 128.
7. Unvoiced excitation: white noise, random, with no pitch.
8. Gain: $G = \sqrt{E_p}$ (RMS of the residual). Example: $E_2 = 3.0$, so $G = 1.732$.
9. Parameters per frame: $a_k$, $G$, V/UV flag, $T$. Only these are sent.
10. Assumptions: linear, all-pole, stationary within one 20-30 ms frame.
11. Conclude: LPC gives a compact model of speech; the same parameters can synthesise speech.
12. If asked as 7.5 + 7.5: (a) = points 1-6 (model, filter, figure, excitation), (b) = points 7-11 (noise excitation, gain, parameters, assumptions, conclusion).

#### Q9. Describe the structure of an LPC encoder and of an LPC decoder. Draw both block diagrams.

1. Define the two parts: the encoder analyses a frame and sends parameters; the decoder rebuilds the speech.
2. Encoder step 1: pre-emphasis $y[n] = x[n] - \alpha x[n-1]$, $\alpha$ about 0.9-0.97.
3. Encoder step 2: framing (20-30 ms) and Hamming windowing.
4. Encoder steps 3-4: autocorrelation $R(i)$, then Levinson-Durbin to get $a_k$ and $k_m$.
5. Draw Fig 3.17 (encoder flow, ten boxes from speech to bitstream).
6. Encoder steps 5-8: convert the coefficients, find pitch and voicing, compute the gain from the residual, quantize and pack.
7. Decoder steps: unpack and dequantize, build the excitation, multiply by G, apply $1/A(z)$, de-emphasise.
8. Draw Fig 3.18 (decoder flow, seven boxes from bitstream to speech).
9. Bit-rate numerical: LPC-10 has 54 bits per 180 samples (22.5 ms at 8 kHz), so $54/0.0225 = 2400$ bit/s = 2.4 kbps.
10. Comparison: the encoder is heavy (autocorrelation, Levinson-Durbin, pitch search); the decoder is light (one filter).
11. If asked as 7.5 + 7.5: (a) = points 1-7 (definition, encoder analysis, Fig 3.17, encoder steps 5-8), (b) = points 8-11 (decoder steps, Fig 3.18, bit rate, comparison).

#### Q10. What is voicing detection? Explain the features used and a decision method, with a numerical example.

1. Define voicing detection: classify each frame as voiced (vocal-fold vibration) or unvoiced (noise-like).
2. Why it matters: the flag chooses the excitation (pulses or noise) and decides whether pitch is estimated.
3. Draw Fig 3.19 (feature tree: time domain, predictor based, band energy).
4. Zero-crossing rate: $Z = \frac{1}{2N}\sum_{n} |\text{sgn}(x[n]) - \text{sgn}(x[n-1])|$; voiced low, unvoiced high.
5. Short-time energy $E = \sum_n x^2[n]$; voiced usually high, unvoiced low.
6. Autocorrelation peak at the pitch lag $T$ (strong for voiced) and $k_1 = R(1)/R(0)$.
7. Prediction gain $G_p = 10\log_{10}(\sigma_x^2/\sigma_e^2)$ dB: high for voiced, low for unvoiced.
8. Decision logic: combine at least two features against thresholds; draw Fig 3.20 (two-condition diamond with yes and no branches).
9. Example: frame $x = [2,4,6,5,3,1,-1,-2]$: $Z = 0.125$, $R(1)/R(0) = 0.844$, so voiced (with illustrative thresholds 0.5 and 0.25).
10. Second frame $x = [-2,-1,1,-2,3,1,2,-1]$: $Z = 0.5$, $R(1)/R(0) = -0.16$, so unvoiced.
11. If asked as 7.5 + 7.5: (a) = points 1-6 (definition, why, tree figure, ZCR, STE, autocorrelation), (b) = points 7-10 (prediction gain, decision logic with Fig 3.20, the two-frame example).

#### Q11. Explain the limitations of the LPC model and the methods used to overcome them.

1. Introduce LPC and its limits: it is simple and efficient, but it rests on strong assumptions.
2. Model limits: all-pole only (no zeros for nasals and fricatives); linear vocal tract (no turbulent or nonlinear effects).
3. Excitation limit: binary pulse-or-noise excitation cannot represent mixed sounds such as /z/.
4. Draw Fig 3.21 (tree of limitations: model, excitation, analysis, perception and coding).
5. Quantization sensitivity: a small coefficient error can move a pole outside the unit circle.
6. Numerical: $H = 1/(1 - a z^{-1})$, $a = 0.99$ decays ($h[200] = 0.134$), $a = 1.01$ grows ($h[200] = 7.316$).
7. Perception and noise: MSE is not perceptual, and noise corrupts the autocorrelation and the voicing decision.
8. Stationarity and coarticulation: 20-30 ms frames are assumed steady; neighbouring sounds are ignored.
9. Remedies: CELP (codebook excitation), LSF quantization, perceptual weighting, adaptive or multi-band LPC.
10. Remedies for the rest: pole-zero models, noise suppression, higher order.
11. If asked as 7.5 + 7.5: (a) = points 1-5 (intro, model limits, excitation, Fig 3.21, quantization), (b) = points 6-10 (numerical, perception and noise, stationarity and coarticulation, remedies).

## Unit IV Code Excited Linear Prediction

CELP, the analysis-by-synthesis coder behind modern speech standards: model, encoder and decoder, codebook search (state-save, zero-input zero-state), adaptive codebook, low-delay and algebraic CELP, and the ITU-T G.726, G.728 and G.729 standards.

### 4.1 CELP speech production model

CELP does not guess the excitation as "buzz for voiced, hiss for unvoiced"; it picks the best-matching waveform from two stored lists of candidates. (excitation ko guess nahi, codebook se choose karo)

> **Definition: CELP** (Code-Excited Linear Prediction) is an **analysis-by-synthesis** speech coder. The LPC synthesis filter $\frac{1}{A(z)}$ is excited by a vector taken from an **excitation codebook** (an adaptive part for pitch plus a fixed part for the rest). The encoder sends the LPC parameters, the codebook indices and the gains.

**Fig 4.1 Â· CELP model: past excitation (adaptive part, scaled by Î²) plus codevector c_k (fixed part, scaled by g) gives u[n], which the LPC filter 1/A(z) turns into speech**

Diagram labels: Adaptive codebook | Î² | Fixed codebook c_k | g | + | u[n] | 1 / A(z) | speech out | delayed by T (pitch)

Draw it: two boxes on the left (adaptive, fixed) each into a gain circle (Î², g); both into a + circle; output u[n] into the box 1/A(z); a feedback arrow from u[n] back up to the adaptive box labelled delay T.

**Fig 4.2 Â· Frame and subframe: LPC is sent once per frame, the excitation is searched once per subframe**

Diagram labels: Frame | 30 ms (FS-1016) | Subframe | 7.5 ms, 4 per frame | Codebook search | once per subframe

Draw it: three boxes left to right with arrows: Frame, then Subframe, then Codebook search; write 4 x 7.5 ms under the frame.

- **LPC vocoder (Unit III) excitation**: a hard switch. Voiced frame = impulse train with pitch period T; unvoiced frame = white noise. The decision is made before coding, from simple tests (zero-crossing rate, energy). A wrong decision gives hoarse or buzzy speech. (ek hi switch: voiced ya unvoiced)
- **CELP removes the switch**: no voiced/unvoiced flag is needed. The excitation is whatever codevector wins the search, so mixed voicing and noisy speech are handled automatically.
- **Adaptive codebook** (past excitation): models the pitch (periodicity). It is a buffer of past excitation samples, read at lag T.
- **Fixed codebook** (stored vectors $c_k$): models what the adaptive part misses, such as noise-like detail. Sending the index $k$ of the best vector costs bits.
- **Excitation equation**: $u[n] = \beta\, u[n-T] + g\, c_k[n]$ where $\beta$ = adaptive gain, $T$ = pitch lag, $g$ = fixed gain, $c_k[n]$ = the $k$ -th fixed codevector.
- **Synthesis**: the decoder runs $u[n]$ through $\frac{1}{A(z)}$; so the LPC filter is the same all-pole model as in Unit III.
- **Frame vs subframe**: LPC coefficients change slowly, so they are sent once per frame (30 ms in FS-1016). The adaptive and fixed codebook searches run per subframe (7.5 ms), which follows the pitch and the excitation more closely.
- **Why CELP sounds better**: the encoder chooses the excitation that makes the decoded speech closest to the original (waveform matching). The price is a higher bit rate than LPC-10 (FS-1016 is 4.8 kbps against LPC-10's 2.4 kbps) and more encoder work.
- **Cost**: the encoder must try many candidates; this is the search cost treated in Â§4.5.

| Feature | LPC vocoder (Unit III) | CELP |
|---|---|---|
| **Excitation** | Impulse train or white noise | Codevectors from adaptive and fixed codebooks |
| **Voiced / unvoiced decision** | Explicit, sent as a flag | None; the search picks the excitation |
| **Pitch** | Pitch period T sent as a number | Adaptive codebook lag and gain (T, Î²) |
| **Encoder** | Open loop: analyse, then code | Analysis-by-synthesis: closed loop search |
| **Quality** | Synthetic, buzzy | Natural, waveform-like |
| **Example rate** | LPC-10, 2.4 kbps | FS-1016, 4.8 kbps |

> **Worked Example: Bit rate of FS-1016**

> Bits per frame $= 144$; frame length $= 30$ ms $= 0.030$ s.

> Bit rate $= \dfrac{144}{0.030} = 4800$ bps.

> Check the subframes: $4 \times 7.5 = 30$ ms, so 4 subframes fill one frame. Average bits per subframe $= \dfrac{144}{4} = 36$ (average only; the split between parameters is not given here).

> Compare with G.711 PCM at 64 kbps: $\dfrac{64}{4.8} \approx 13.3$ times fewer bits. (Rounded to 1 decimal.)

> FS-1016 = 4800 bps = 4.8 kbps; 4 subframes of 7.5 ms per 30 ms frame.

> **Worked Example: Excitation from the two codebooks (toy numbers)**

> Given $\beta = 0.8$, $g = 1$, lag $T = 3$, empty past ($u[-3]=u[-2]=u[-1]=0$), fixed codevector $c = [1, 0, -1, 0, 0, 0]$.

> $u[0] = \beta u[-3] + g\,c[0] = 0 + 1 = 1$; $u[1] = 0 + 0 = 0$; $u[2] = 0 + (-1) = -1$.

> $u[3] = \beta u[0] + 0 = 0.8 \times 1 = 0.8$; $u[4] = \beta u[1] = 0$; $u[5] = \beta u[2] = 0.8 \times (-1) = -0.8$.

> $u = [1,\; 0,\; -1,\; 0.8,\; 0,\; -0.8]$. The repeat at lag 3 is the adaptive (pitch) part; the first three values are the fixed codevector.

> **Mnemonic** "Adaptive = Ago (past excitation, pitch); Fixed = Fresh (new codevector)". Formula: $u = \beta \cdot \text{ago} + g \cdot \text{fresh}$.

> **Common mistake:** writing "if voiced use pulse train, else noise" for CELP. That switch is the LPC-10 / LPC vocoder idea. In CELP the excitation is always chosen from codebooks; there is no voiced/unvoiced flag.

> **Quick recall** CELP: $u[n] = \beta u[n-T] + g\,c_k[n]$ fed to $\frac{1}{A(z)}$; LPC once per frame, codebook search once per subframe; no V/UV switch; FS-1016 = 4.8 kbps (144 bits / 30 ms).

### 4.2 Analysis-by-synthesis (AbS)

The encoder keeps a copy of the decoder inside itself, tries many excitations, listens to each one (in the mind) and sends the one that sounds closest to the original. (encoder andar decoder ki copy rakhta hai)

> **Definition: Analysis-by-synthesis** (AbS) is a **closed-loop** search. For each candidate excitation the encoder **synthesises** the speech the decoder would output, compares it with the original speech after **perceptual weighting**, and keeps the candidate with the minimum weighted error.

**Fig 4.3 Â· Open-loop coding (LPC vocoder style): the error is measured on the residual only, and the decoded speech is never checked**

Diagram labels: Speech x[n] | LPC analysis | Residual e[n] | Quantise e[n] | Send bits

Draw it: five boxes in a row with arrows: Speech, LPC analysis, Residual, Quantise, Send. No arrow comes back.

**Fig 4.4 Â· Closed-loop AbS: each candidate is synthesised, subtracted from the speech, weighted, and scored; the least-error candidate is kept**

Diagram labels: Candidate u_k | 1 / A(z) | âˆ’ | W(z) | Min error | Speech x[n]

Draw it: candidate box, then 1/A(z) box, then a minus circle (with speech entering from below), then W(z), then Min error; a long feedback arrow from Min error back to the candidate box labelled "next k".

- **Open loop** (Unit III LPC vocoder): the analysis looks only at the speech. The error is measured in the excitation domain, so a small residual error does not promise good decoded speech.
- **Closed loop** (AbS): the error is measured on the speech the decoder will output. Hence the search can pick an excitation that is best for the listener, not just small on paper.

**Steps of one AbS search**:

  1. Take the next candidate excitation $u_k$ from the codebook.
  2. Pass it through the synthesis filter $\frac{1}{A(z)}$ to get the candidate speech $\hat{x}_k[n]$.
  3. Subtract it from the original speech $x[n]$ and pass the difference through the weighting filter $W(z)$.
  4. Compute the weighted error $E_k$; keep the $k$ with the smallest $E_k$.
  5. Send only the winning index $k$ and gain(s) to the decoder.
- **Weighted error**: $E_k = \sum_n \big(e_{w,k}[n]\big)^2, \qquad e_{w,k} = W(z)\,\big(x[n] - \hat{x}_k[n]\big)$ Here $e_{w,k}$ is the weighted difference signal. (weighted difference ka square ka sum)
- **Perceptual weighting**: the ear tolerates more noise under loud formant peaks and less in the quiet valleys. So the error is shaped to follow the speech spectrum, and the noise hides under the formants.
- **Weighting filter** (classic form): $W(z) = \frac{A(z)}{A(z/\gamma)}, \qquad A(z/\gamma) = 1 - \sum_{k=1}^{p} a_k \gamma^k z^{-k}$ $\gamma$ between 0 and 1. With $\gamma = 1$, $W(z) = 1$ (no weighting). Smaller $\gamma$ gives stronger shaping. Typical classic value: about 0.8-0.9.
- **General form**: $W(z) = \frac{A(z/\gamma_1)}{A(z/\gamma_2)}$ with two separate factors. The classic form is the special case $\gamma_1 = 1$ (so $A(z/1) = A(z)$) and $\gamma_2 = \gamma$.
- **Why AbS beats open loop**: the search minimises the same kind of error the listener hears (after weighting), so for the same excitation bits the decoded speech is closer to the original.

> **Worked Example: Weighting coefficients for $a_1 = 0.75$, $a_2 = -0.25$, $\gamma = 0.8$ **

> $A(z) = 1 - 0.75z^{-1} + 0.25z^{-2}$, so $a_1 = 0.75$ and $a_2 = -0.25$.

> Scale each coefficient by $\gamma^k$: $a_1\gamma = 0.75 \times 0.8 = 0.6$; $a_2\gamma^2 = (-0.25)(0.64) = -0.16$.

> $A(z/\gamma) = 1 - 0.6z^{-1} - (-0.16)z^{-2} = 1 - 0.6z^{-1} + 0.16z^{-2}$.

> Impulse response of $W(z) = \dfrac{A(z)}{A(z/\gamma)}$ (computed in Python; exact to the 4 decimals shown): $h_W[0..3] = 1,\; -0.15,\; 0,\; 0.024$, then a small decaying tail. So the weighting spreads over several samples, not just one.

> $A(z/\gamma) = 1 - 0.6z^{-1} + 0.16z^{-2}$; $W(z)$ starts $1,\; -0.15,\; 0,\; 0.024$.

| Feature | Open loop (LPC vocoder) | Closed loop (AbS / CELP) |
|---|---|---|
| **Where error is measured** | Residual / excitation domain | Speech domain, after weighting |
| **Decoder inside encoder** | No | Yes (synthesis filter in the loop) |
| **Search over candidates** | None; one analysis | Yes; every codebook entry is tried |
| **Perceptual weighting** | Not used in the error | Built into the error, via $W(z)$ |
| **Typical quality** | Lower | Higher |
| **Encoder cost** | Low | High (the search) |

> **Mnemonic** "AbS = Try, Synth, Weigh, Pick": try a candidate, synthesise (hear it), weigh the error, pick the least.

> **Common mistake:** thinking $W(z)$ is the same as the LPC filter $A(z)$. $W(z)$ is a separate filter used only in the error measure; the decoder never uses it. The decoder uses $\frac{1}{A(z)}$ only.

> **Quick recall** AbS = closed-loop search: for each $u_k$, synthesise $\hat{x}_k$, weight $W(z) = \frac{A(z)}{A(z/\gamma)}$, keep the least weighted error $E_k$; send $k$ and the gain; classic $\gamma \approx 0.8$ - $0.9$.

### 4.3 Generic CELP encoder

A CELP encoder works in two loops: a slow loop per frame (LPC shape of the vocal tract) and a fast loop per subframe (the excitation). (frame ka LPC, subframe ka excitation)

> **Definition:** A **generic CELP encoder** analyses each speech frame with LPC, quantises the LPC parameters, and then, for every subframe, searches the adaptive and fixed codebooks for the excitation that gives the smallest weighted error. It transmits the LPC index, the codebook indices and the gains.

**Fig 4.5 Â· Generic CELP encoder: frame-level LPC analysis and quantisation, then the subframe search loop, ending with the memory update**

Diagram labels: Speech input x[n] | Frame + window | 30 ms frame (FS-1016) | LPC analysis | a_k for the frame | LSF quantisation | send LPC index | Interpolate per subframe | smooth change | Subframe target | weighted speech minus ZIR | Adaptive + fixed codebook search | pick T, Î², k, g | Gain quantisation | send gain index | Memory update, send bits

Draw it: nine boxes top to bottom with arrows; the first four form the frame block, the next four are the subframe block; the last box is a terminal oval labelled memory update and send bits.

**Fig 4.6 Â· FS-1016 bit rate: bits per frame divided by frame duration**

Diagram labels: 144 bits | per frame | Ã· 0.030 s | 4.8 kbps | FS-1016

Draw it: box 144 bits, arrow labelled divide by 0.030 s, box 4.8 kbps.

**Frame level (once per 30 ms)**:

  1. **Frame and window**: cut the speech into frames and apply a window (as in Unit II).
  2. **LPC analysis**: find the LPC coefficients $a_k$ for the frame (autocorrelation and Levinson-Durbin, Unit II).
  3. **LSF quantisation**: convert to line spectral frequencies (Unit III, Â§3.5) and send one index for the frame.
  4. **Interpolation**: the decoded LPC is interpolated for each subframe, so the filter changes smoothly and not in jumps.

**Subframe level (4 times per frame, 7.5 ms each)**:

  1. **Target**: take the speech, weight it with $W(z)$, and subtract the zero-input response (ZIR) of the filter memory (Â§4.7). What is left is the target $x$ the codebooks must match.
  2. **Adaptive codebook search**: find the lag $T$ and gain $\beta$ (pitch).
  3. **Fixed codebook search**: find the index $k$ and gain $g$ that match what is left (Â§4.5).
  4. **Gain quantisation**: send the quantised $\beta$ and $g$ (gain index).
  5. **Memory update**: store the chosen excitation in the adaptive buffer and update the filter states for the next subframe (Â§4.6).
- **Bit packing**: the LPC index, the lag and codebook indices, and the gain indices are packed into one frame of bits. The decoder reads them back in the same order.
- **Why two loops**: LPC changes slowly (vocal tract), while the excitation changes fast (pitch and noise-like detail).
- **Why the encoder is heavy**: the subframe search tries every fixed-codebook entry; with $2^B$ entries and 4 subframes, a frame needs $4 \times 2^B$ candidate tests (Â§4.5 for ways to cut this).

> **Worked Example: Bit rate of one FS-1016 frame**

> Bits per frame $= 144$; frame duration $= 30$ ms $= 0.030$ s.

> Bit rate $R = \dfrac{\text{bits per frame}}{\text{frame duration}} = \dfrac{144}{0.030} = 4800$ bps.

> In kbps: $R = 4800 / 1000 = 4.8$ kbps. Average per subframe: $\dfrac{144}{4} = 36$ bits on average.

> $R = 4.8$ kbps.

> **Worked Example: Search cost (toy size $B = 4$)**

> Toy fixed codebook with $2^B = 2^4 = 16$ entries (a teaching size, not the real FS-1016 codebook).

> Candidates tested per frame $= 4 \text{ subframes} \times 16 = 64$.

> 64 candidate tests per 30 ms frame in this toy case.

> **Mnemonic** "LSF once, Search four": LPC and LSF are sent once per frame; the search runs four times (once per subframe). Order: L (LPC), I (interpolate), T (target), A (adaptive), F (fixed), G (gain), M (memory).

> **Common mistake:** searching the codebook once per frame. CELP searches per subframe (7.5 ms in FS-1016), so the excitation follows the speech more closely. The LPC is sent once per frame, not once per subframe.

> **Quick recall** Frame: window, LPC, LSF quantise, interpolate. Subframe (x4): target (weighted speech minus ZIR), adaptive search, fixed search, gain, memory update. FS-1016: 144 bits / 30 ms = 4.8 kbps.

### 4.4 Generic CELP decoder

The decoder does no searching at all. It only looks things up, scales them, runs one filter and polishes the sound. (decoder sirf lookup, scale, filter, polish karta hai)

> **Definition:** A **generic CELP decoder** reads the transmitted indices, rebuilds the excitation $u[n]$ from the adaptive and fixed codebooks with gains $\beta$ and $g$, passes it through the synthesis filter $\frac{1}{A(z)}$, and then applies **postfilters** to improve the sound.

**Fig 4.7 Â· Generic CELP decoder: unpack, decode LPC, fetch and scale the two codevectors, filter through 1/A(z), postfilter**

Diagram labels: Received bits | Unpack indices | LPC, lag T, k, gains | Decode LPC | LSF to a_k, interpolate | Fetch vectors | adaptive (lag T) and fixed c_k | Scale and add | u[n] = Î²Â·past + gÂ·c_k | Synthesis filter 1 / A(z) | Postfilter | see Fig 4.8 | Output speech

Draw it: a vertical flow of eight shapes (oval for input, boxes for the middle steps, highlighted box for 1/A(z), oval for output) with arrows between them.

**Fig 4.8 Â· Adaptive postfilter chain at the decoder (applied to the output only, not inside the encoder's search loop)**

Diagram labels: Synthesised speech | Short-term postfilter | formant peaks | Long-term postfilter | pitch peaks | Tilt compensation | undo the tilt | Output

Draw it: five boxes left to right with arrows: synthesised speech, short-term postfilter, long-term postfilter, tilt compensation, output.

- **Unpack**: read the frame's bits in the same order the encoder packed them (LPC index, lag and codebook indices, gain indices).
- **LPC decode**: turn the LSF indices back into LSFs, then into $a_k$, and interpolate them for each subframe.
- **Excitation rebuild**: $u[n] = \beta\, u[n-T] + g\, c_k[n]$; the adaptive part reads the buffer at lag $T$, the fixed part reads entry $k$ of the fixed codebook.
- **Synthesis**: $\hat{x}[n] = u[n] + \sum_{k=1}^{p} a_k\, \hat{x}[n-k]$, which is the output of $\frac{1}{A(z)}$ with input $u$. The same filter the encoder used in its search loop.
- **Short-term postfilter**: $\dfrac{A(z/\gamma_n)}{A(z/\gamma_d)}$. In plain words, it makes the formant peaks sharper and the valleys between them deeper, which hides some quantisation noise.
- **Long-term (pitch) postfilter**: emphasises the harmonics at the pitch period, so the periodic part of the speech is clearer.
- **Tilt compensation**: the postfilter tends to make the sound duller (low-pass). A simple first-order filter corrects this tilt, so the output is not muffled.
- **Not in the decoder**: no codebook search, no weighting filter $W(z)$, no analysis of the input speech.

> **Worked Example: Synthesis $1/A(z)$ on a scaled pulse**

> Given $a_1 = 0.75$, $a_2 = -0.25$ (Unit II example), gain $g = 2$, excitation $u = [1, 0, 0, 0, 0, 0]$, so $g\,u = [2, 0, 0, 0, 0, 0]$.

> Recursion: $\hat{x}[n] = g\,u[n] + a_1\hat{x}[n-1] + a_2\hat{x}[n-2]$ (since $A(z) = 1 - a_1z^{-1} - a_2z^{-2}$).

> $\hat{x}[0] = 2$; $\hat{x}[1] = 0 + 0.75(2) = 1.5$; $\hat{x}[2] = 0.75(1.5) + (-0.25)(2) = 1.125 - 0.5 = 0.625$.

> $\hat{x}[3] = 0.75(0.625) - 0.25(1.5) = 0.46875 - 0.375 = 0.09375$; $\hat{x}[4] = 0.75(0.09375) - 0.25(0.625) = -0.0859$ (rounded to 4 decimals).

> $\hat{x}[5] = 0.75(-0.0859) - 0.25(0.09375) = -0.0879$ (rounded to 4 decimals).

> Output $\hat{x} = [2,\; 1.5,\; 0.625,\; 0.09375,\; -0.0859,\; -0.0879]$. The single pulse rings and decays: that is what an all-pole filter does.

| Feature | Encoder | Decoder |
|---|---|---|
| **Input** | Speech samples | Transmitted indices and gains |
| **Main job** | Search for the best indices | Look up and synthesise |
| **Filters used** | $A(z)$, $\frac{1}{A(z)}$, $W(z)$ | $\frac{1}{A(z)}$ and postfilters only |
| **Codebook use** | Searches every entry | Reads one entry per codebook |
| **Computational load** | High | Low |
| **Postfilter** | Not in the search loop | Applied to the output |

> **Mnemonic** "Decoder = Lookup, Scale, Filter, Polish" (L-S-F-P): unpack and look up, scale with Î² and g, filter with 1/A(z), polish with the postfilters.

> **Common mistake:** saying the decoder runs the weighting filter $W(z)$ or the codebook search. $W(z)$ and the search are encoder-only; the decoder uses $\frac{1}{A(z)}$ and the postfilters.

> **Quick recall** Decoder: unpack, decode LPC, rebuild $u[n] = \beta u[n-T] + g\,c_k[n]$, filter by $\frac{1}{A(z)}$, postfilter (short-term, long-term, tilt). It never searches.

### 4.5 Excitation codebook search

Searching the codebook means: for every candidate, filter it, measure how well it matches the target, and keep the best. (har candidate ko filter karo, match napo, best rakho)

> **Definition:** The **excitation codebook search** finds the codevector $c_k$ and gain $g$ that make the weighted synthesised output $y_k = H c_k$ closest to the target vector $x$, measured by the squared error $E_k = \lVert x - g\,y_k \rVert^2$.

**Fig 4.9 Â· Codebook search loop: filter each candidate, score it with the criterion, keep the best, then compute its gain**

Diagram labels: Target x (after weighting and ZIR removal) | For each candidate k: y_k = H c_k | filter the codevector | Compute xÂ·y_k and y_kÂ·y_k | Criterion (xÂ·y_k)Â² / (y_kÂ·y_k) | keep the maximum | Gain g = (xÂ·y_k) / (y_kÂ·y_k) | Send index k and gain g

Draw it: an oval for the input, then four boxes (filter, two dot products, criterion, gain), then an oval for the output; a loop arrow from the criterion box back to the filter box labelled next k.

**Fig 4.10 Â· How the filter is applied to a codevector: the impulse response forms a lower-triangular matrix H, and the product H c_k is the filtered candidate**

Diagram labels: Impulse response h[n] | Lower-triangular H | built from h | y_k = H c_k

Draw it: box h[n], arrow, box H (write the 3 x 3 lower-triangular pattern: h0 0 0 / h1 h0 0 / h2 h1 h0), arrow, box y_k = H c_k.

- **Set-up**: the target $x$ is a vector of $N$ samples for the subframe. Each codevector $c_k$ is a vector of $N$ samples, and $H$ is the $N \times N$ lower-triangular matrix built from the impulse response $h[n]$ of the weighted synthesis filter.
- **Filtered candidate**: $y_k = H c_k$. Each column of $H$ is $h$ shifted down by one more sample. Row $i$ of $H$ is $h[i], h[i-1], \dots, h[0]$ followed by zeros. So $y_k$ is the output of the filter when it is fed $c_k$ (with zero starting memory).
- **Gain, derived in 3 lines**: $E(g) = \lVert x - g\,y_k \rVert^2 = x^Tx - 2g\,x^Ty_k + g^2\,y_k^Ty_k$ $\frac{dE}{dg} = 0 \;\Rightarrow\; g = \frac{x^Ty_k}{y_k^Ty_k}$ $E_{min} = x^Tx - \frac{(x^Ty_k)^2}{y_k^Ty_k}$
- **Search criterion**: since $x^Tx$ is fixed, the smallest $E_{min}$ comes from the largest $\frac{(x^Ty_k)^2}{y_k^Ty_k}$ So each candidate needs two dot products, one square and one division.
- **Sign note**: if the gain must be positive, only candidates with $x^Ty_k \gt 0$ can win.
- **Index and gain sent**: the decoder receives $k$ and $g$, and rebuilds $g\,c_k$ as the fixed-codebook part of the excitation.

> **Worked Example: Toy search with $h = [1, 0.5, 0.25]$ and three codevectors (computed in Python)**

> $H = \begin{bmatrix} 1 & 0 & 0 \\ 0.5 & 1 & 0 \\ 0.25 & 0.5 & 1 \end{bmatrix}$; target $x = [1,\; 1,\; 0.5]$, so $x^Tx = 2.25$.

> Candidate $c_1 = [1,0,0]$: $y_1 = Hc_1 = [1,\; 0.5,\; 0.25]$; $x^Ty_1 = 1.625$; $y_1^Ty_1 = 1.3125$; criterion $= \dfrac{1.625^2}{1.3125} = 2.0119$; $g = \dfrac{1.625}{1.3125} = 1.2381$.

> Candidate $c_2 = [0,1,0]$: $y_2 = [0,\; 1,\; 0.5]$; $x^Ty_2 = 1.25$; $y_2^Ty_2 = 1.25$; criterion $= 1.2500$; $g = 1.0000$.

> Candidate $c_3 = [1,-1,1]$: $y_3 = [1,\; -0.5,\; 0.75]$; $x^Ty_3 = 0.875$; $y_3^Ty_3 = 1.8125$; criterion $= 0.4224$; $g = 0.4828$.

| Candidate | $x^Ty_k$ | $y_k^Ty_k$ | Criterion | Gain $g$ | Error $E_{min}$ |
|---|---|---|---|---|---|
| $c_1$ | 1.6250 | 1.3125 | **2.0119** | 1.2381 | **0.2381** |
| $c_2$ | 1.2500 | 1.2500 | 1.2500 | 1.0000 | 1.0000 |
| $c_3$ | 0.8750 | 1.8125 | 0.4224 | 0.4828 | 1.8276 |

> Error $E_{min} = x^Tx - \text{criterion} = 2.25 - \text{criterion}$ (4 decimals).

> Winner: $c_1$ (largest criterion, smallest error), gain $g = 1.2381$ (4 decimals), residual error $0.2381$. Check: $\lVert x - g y_1 \rVert^2 = 0.2381$ directly.

> **Mnemonic** "Dot, Dot, Square, Divide, Max": dot $x$ with $y_k$; dot $y_k$ with itself; square the first; divide by the second; keep the Max.

> **Common mistake:** picking the codevector with the largest $x^Tc_k$ (the raw target, not the filtered $y_k = Hc_k$) or forgetting the division by $y_k^Ty_k$. The criterion must use the filtered candidate and be normalised, otherwise a candidate with large energy wins unfairly.

- **Complexity**: the search costs one filtering (H c_k) and two dot products per candidate. With $2^B$ candidates, that is $2^B$ filterings per subframe.

**Ways to cut it**:

  - **Overlapping codebook**: each candidate is a shifted copy of the previous one, so the filter work is shared.
  - **Sparse codevectors**: few non-zero entries, so $H c_k$ is cheap to compute.
  - **Ternary codevectors**: values only $-1$, $0$, $+1$.
  - **Algebraic codebook**: pulse positions are chosen by rule, not stored (Â§4.11).

> **Quick recall** $y_k = Hc_k$; $g = \frac{x^Ty_k}{y_k^Ty_k}$; $E_{min} = x^Tx - \frac{(x^Ty_k)^2}{y_k^Ty_k}$; choose the $k$ with the largest $\frac{(x^Ty_k)^2}{y_k^Ty_k}$.

### 4.6 State-save method

Every candidate must start the filter from the same memory, so the method saves that memory, restores it for each candidate, and updates it only for the winner. (memory save karo, har candidate ke liye wapas restore karo)

> **Definition:** The **state-save method** is a way to run the codebook search efficiently. The **filter state** (the memory of the synthesis filter: its past output values) is saved once at the start of the subframe. Each candidate is run from that saved state, and the state is advanced only once, using the winning candidate.

**Fig 4.11 Â· State-save flow: save once, restore for each candidate, pick the best, then advance the state with the winner only**

Diagram labels: Save filter state s0 | For candidate k: restore s0, filter c_k, compute error E_k | All candidates tried? (no: next k) | Pick the k with least E_k | Filter the winner from s0 with gain g | Store its last output as new state | Ready for next subframe

Draw it: oval (save), box (restore and filter), diamond (all candidates tried? with a note: no, next k), box (pick least error), box (filter the winner), highlighted box (new state), oval (ready).

- **What the state is**: for $\frac{1}{A(z)}$ with order $p$, the state is the last $p$ output samples $\hat{x}[n-1], \dots, \hat{x}[n-p]$. It is the only information from the past the filter needs.

**Steps**:

  1. Save the state $s_0$ (memory after the previous subframe).
  2. For each candidate $k$: restore $s_0$, run the filter on $g\,c_k$, and compute the error $E_k$ (as in Â§4.5).
  3. Keep the candidate with the least error.
  4. Advance the state: filter the winner from $s_0$ once more and store its last output as the new state.
- **Why restore**: without restoring, the second candidate would start from the end of the first candidate's output, and the search would compare unequal starting points.
- **Cost**: per candidate, one filtering of the subframe (length $N$) with the saved state, plus a copy of $p$ state values. The history is never re-run.
- **Decoder match**: the decoder advances its state with the winner only, so the encoder's state and the decoder's state stay identical.

> **Worked Example: Three candidates from saved state $s_0 = 2$ **

> Filter $y[n] = u[n] + 0.5\,y[n-1]$ (i.e. $\frac{1}{1-0.5z^{-1}}$), saved memory $s_0 = y[-1] = 2$. Target $x = [1.8,\; 1.4,\; 0.6]$ (toy). Each candidate is restored to $s_0 = 2$.

> $c_1 = [1,0,0]$: $y_1 = [2,\; 1,\; 0.5]$; $x^Ty_1 = 5.3000$, $y_1^Ty_1 = 5.2500$, $g = 1.0095$, $E_1 = 0.2095$.

> $c_2 = [0,1,0]$: $y_2 = [1,\; 1.5,\; 0.75]$; $x^Ty_2 = 4.3500$, $y_2^Ty_2 = 3.8125$, $g = 1.1410$, $E_2 = 0.5967$.

> $c_3 = [0,0,1]$: $y_3 = [1,\; 0.5,\; 1.25]$; $x^Ty_3 = 3.2500$, $y_3^Ty_3 = 2.8125$, $g = 1.1556$, $E_3 = 1.8044$.

> Winner $c_1$ (least error $0.2095$). Advance the state once: run the filter on $g\,c_1$ from $s_0 = 2$. The output is $y_{ZIR} + g\,Hc_1 = [1,\; 0.5,\; 0.25] + [1.0095,\; 0.5048,\; 0.2524] = [2.0095,\; 1.0048,\; 0.5024]$ (4 decimals). Its last value, $0.5024$, is the new state.

> Winner $c_1$, gain $1.0095$, error $0.2095$; new filter state $0.5024$. All values rounded to 4 decimals.

| Feature | State-save | Naive (re-run from the start) |
|---|---|---|
| **Past history** | Saved once as $p$ state values | Re-run for every candidate |
| **Per candidate** | One filter pass over $N$ samples | Filter the whole history again |
| **State update** | Winner only | Not needed as a separate step |
| **Work** | Low | High |

> **Mnemonic** "Save, Restore, Compare, Advance": save $s_0$; restore it for each candidate; compare the errors; advance the state with the winner only.

> **Common mistake:** updating the filter memory after every candidate instead of restoring $s_0$ each time. Then later candidates start from the wrong memory and the errors are not comparable. Only the winner advances the state.

> **Quick recall** Save $s_0$ once; for each candidate restore $s_0$, filter, measure $E_k$; keep the least; advance the state using the winner only. Cost: one $N$ -sample filter pass per candidate plus $p$ state values.

### 4.7 Zero-input zero-state method

The filter output splits into two parts: what the old memory produces by itself, and what the new input produces starting from zero. Compute the first part once, and only the second part for each candidate. (memory wala part ek baar, input wala part har candidate ke liye)

> **Definition:** By **superposition** of a linear filter, the total output is the sum of two parts: the **zero-input response** (ZIR), produced by the filter memory alone with the input set to zero; and the **zero-state response** (ZSR), produced by the input alone with the memory set to zero. So $y[n] = y_{ZIR}[n] + y_{ZSR}[n]$.

**Fig 4.12 Â· Superposition: the memory alone gives the ZIR (computed once); the candidate input alone gives the ZSR; their sum is the full output**

Diagram labels: Memory y[âˆ’1] | Filter (input 0) | ZIR | Input c_k | Filter (state 0) | ZSR = H c_k | + | Full output | full output = zero-input response + zero-state response

Draw it: two rows of boxes. Top row: memory, filter (input 0), ZIR. Bottom row: input c_k, filter (state 0), ZSR = H c_k. Both rows meet at a + circle, then an arrow to Full output.

- **Superposition**: the filter is linear, so the response to (memory + input) equals the response to memory plus the response to input. Hence $y[n] = y_{ZIR}[n] + y_{ZSR}[n]$.
- **ZIR**: set the input to zero, keep the memory. It depends only on the saved state, so it is the same for every candidate. Compute it once per subframe.
- **ZSR**: set the memory to zero, feed the candidate. For codevector $c_k$ this is $y_{ZSR} = H c_k$ (the same $H$ as Â§4.5).
- **New target**: $x' = x - y_{ZIR}$. Subtract the ZIR once from the target, then search: each candidate needs only $H c_k$.
- **ZIR is not scaled by the gain**: the gain multiplies only the candidate part. The equation is $x - y_{ZIR} - g\,H c_k$, so $x' - g\,Hc_k$ is correct; $g$ must not multiply the ZIR.
- **Same answer**: in general both methods pick exactly the same codevector and give the same error, by superposition (Â§4.6). This method only computes it with fewer operations.
- **State update**: after the winner is chosen, the filter is run with the winner's full excitation so the memory is ready for the next subframe.

> **Worked Example: Full output = ZIR + ZSR for $y[n] = 0.5\,y[n-1] + x[n]$ **

> Memory $y[-1] = 2$, input $c = [1,\; 0,\; -1]$. Recursion $y[n] = 0.5\,y[n-1] + c[n]$.

> ZIR (input 0, memory 2): $y_{ZIR}[0] = 0.5(2) = 1$; $y_{ZIR}[1] = 0.5$; $y_{ZIR}[2] = 0.25$. So $y_{ZIR} = [1,\; 0.5,\; 0.25]$.

> ZSR (input $c$, memory 0): $y_{ZSR}[0] = 1$; $y_{ZSR}[1] = 0.5(1) + 0 = 0.5$; $y_{ZSR}[2] = 0.5(0.5) + (-1) = -0.75$. So $y_{ZSR} = [1,\; 0.5,\; -0.75]$.

> Add: $y = [1 + 1,\; 0.5 + 0.5,\; 0.25 - 0.75] = [2,\; 1,\; -0.5]$. Direct run from memory 2 with input $c$ gives $[2,\; 1,\; -0.5]$: the same.

> CELP form (toy target $x = [1.5,\; 0.8,\; -0.2]$): $x' = x - y_{ZIR} = [0.5,\; 0.3,\; -0.45]$. For $c_1 = [1,0,-1]$: $y_{ZSR} = Hc_1 = [1,\; 0.5,\; -0.75]$; $x'^Ty = 0.9875$; $y^Ty = 1.8125$; $g = 0.5448$; error $E = 0.0045$ (4 decimals). For $c_2 = [0,1,0]$: $y = [0,\; 1,\; 0.5]$; $g = 0.0600$; error $0.5380$. The error for $c_1$ is smaller, so $c_1$ wins.

> $y_{ZIR} = [1, 0.5, 0.25]$; $y_{ZSR} = [1, 0.5, -0.75]$; full $y = [2, 1, -0.5]$. Winner $c_1$ with gain $0.5448$ and error $0.0045$ (4 decimals).

| Feature | State-save (Â§4.6) | Zero-input zero-state (this section) |
|---|---|---|
| **Memory handling** | Restore saved state for each candidate | ZIR computed once, subtracted from the target |
| **Per-candidate work** | Full filter pass with the restored state | Only the ZSR, $H c_k$ (no memory term) |
| **Target used** | $x$ | $x' = x - y_{ZIR}$ |
| **Result** | Chosen codevector and error | Same codevector and error in general; fewer operations |
| **Gain applies to** | Candidate part, after restoring the state | Candidate part only (ZIR is subtracted, not scaled) |

> **Mnemonic** "ZIR = Once (memory, once per subframe); ZSR = Each (one per candidate)". Formula: $y = y_{ZIR} + y_{ZSR}$.

> **Common mistake:** multiplying the ZIR by the gain $g$, or subtracting the ZIR from each candidate instead of from the target once. The ZIR is a fixed vector; only the candidate's contribution is scaled by $g$.

> **Quick recall** $y = y_{ZIR} + y_{ZSR}$; compute $y_{ZIR}$ once, set $x' = x - y_{ZIR}$; each candidate needs $H c_k$ only; $g$ scales the candidate part only. Example: $[1, 0.5, 0.25] + [1, 0.5, -0.75] = [2, 1, -0.5]$.

### 4.8 CELP based on adaptive codebook

Voiced speech repeats itself every pitch period, so the excitation can be predicted from its own past: the adaptive codebook searches that past. (pitch period ke baad wahi pattern repeat hota hai, to purana excitation hi codebook ban jaata hai)

> **Definition:** The **adaptive codebook** (ACB) is a buffer that stores the **past excitation** $u[n]$. The codevector for **lag** $T$ is the buffer segment that starts $T$ samples back: $v_T[n] = u[n-T]$. It does the job of the long-term (pitch) predictor of Unit II, but as a codebook searched inside the analysis-by-synthesis loop.

**Fig 4.13 Â· Adaptive codebook: the codevector for lag T is the buffer segment T samples back, copied into the current subframe**

Diagram labels: older excitation | u[nâˆ’T] segment | recent | current subframe | lag T samples | codevector v_T[n] = u[nâˆ’T]

Draw it: a long strip (past buffer) with the current-subframe box at its right end; a double arrow from the segment start to the subframe start labelled lag T; a down arrow from the segment to the codevector box under it.

- **Pitch redundancy**: voiced speech is quasi-periodic. One pitch period is about 2.5 to 20 ms (F0 about 50 to 400 Hz), so the excitation at time $n$ looks much like the excitation one pitch period earlier. (awaaz ka sur ek cycle ke baad dohrta hai)
- **Buffer = codebook**: the coder keeps the excitation samples of the last few pitch periods. The decoder keeps the same buffer, so the adaptive codebook needs no stored table of vectors.
- **Index = lag**: the transmitted index is the lag $T$ (not a codebook number). The codevector is $v_T[n] = u[n-T]$ for $n = 0, \dots, N-1$, where $N$ is the subframe length.

**Lag shorter than the subframe** ($T \lt N$): the codevector would need samples of the current subframe that are not yet known. The fix is **periodic extension**: once a sample is built, it is reused $T$ samples later, so $v[n] = v[n-T]$ inside the subframe.

  1. Take $v[n] = u[n-T]$ from the buffer while $n - T \lt 0$.
  2. For $n - T \ge 0$, copy the already-built value $v[n-T]$.
- **Fractional lags**: a real pitch period is not a whole number of samples. The buffer is then interpolated (with a band-limited, FIR-type interpolation filter) to give a value between two samples. G.729 uses 1/3-sample steps for lags 19 1/3 to 84 2/3 (see Â§4.14).
- **Gain $\beta$ **: the adaptive part is scaled by $\beta$ and the fixed codebook adds the rest of the excitation: $u[n] = \beta\,u[n-T] + g\,c_k[n]$. (pitch wala hissa beta se, baaki fixed codebook g se)
- **Why it helps**: after the adaptive part removes the periodic component, the fixed codebook only has to model the noise-like residue. The fixed codebook then has less to model, so it needs fewer bits for the same quality.

| Point | Adaptive codebook | Fixed codebook (stochastic or algebraic) |
|---|---|---|
| **Source of vectors** | Past excitation (the buffer) | Stored table (stochastic) or pulses built by rule (algebraic, Â§4.11) |
| **What it models** | Pitch (periodic part) | Remaining noise-like innovation |
| **Transmitted index** | Lag $T$ (integer or fractional) | Codevector index $k$ |
| **Gain** | $\beta$ | $g$ |
| **Memory** | The buffer changes every subframe | Table fixed (stochastic) or no table (algebraic) |

> **Worked Example: Two adaptive codevectors from one buffer (N = 4)**

> Past excitation (toy values): $u[-8] = 0.5$, $u[-7] = -0.2$, $u[-6] = 0.8$, $u[-5] = 0.1$, $u[-4] = -0.6$, $u[-3] = 0.3$, $u[-2] = 0.9$, $u[-1] = -0.4$.

> Lag $T = 5 \ge N$: $v[n] = u[n-5]$ gives $u[-5], u[-4], u[-3], u[-2]$ = $0.1, -0.6, 0.3, 0.9$. No extension needed.

> Lag $T = 3 \lt N$: $v[0] = u[-3] = 0.3$, $v[1] = u[-2] = 0.9$, $v[2] = u[-1] = -0.4$, and $v[3] = v[0] = 0.3$ (periodic extension, because $u[0]$ is inside the subframe).

> $T = 5$: $v = [0.1, -0.6, 0.3, 0.9]$. $T = 3$: $v = [0.3, 0.9, -0.4, 0.3]$.

> **Mnemonic** "Adaptive = Ago (the lag looks back), Fixed = Fresh (a new innovation)." Lag T is the adaptive index; codeword k is the fixed index.

> **Common mistake:** for $T \lt N$ do not read $u[n-T]$ straight from the buffer for all $N$ samples. The later samples of the subframe are not stored yet. Use periodic extension, as in the worked example.

> **Quick recall** The adaptive codebook is the past excitation buffer. Codevector $v_T[n] = u[n-T]$, with periodic extension when $T \lt N$. Excitation $u[n] = \beta\,u[n-T] + g\,c_k[n]$. Lag can be fractional (G.729: 1/3 sample).

### 4.9 Adaptive codebook search

The coder first makes a rough guess of the pitch lag from the signal, then tests the nearby lags one by one in the analysis-by-synthesis loop and keeps the one that fits best. (pehle rough pitch, phir paas wale lags ka asli test)

> **Definition: Adaptive codebook search** finds the lag $T$ and gain $\beta$ that minimise the weighted error between the target $x$ and the synthesised adaptive codevector $\beta\,y_T$, where $y_T = H\,v_T$ is the adaptive codevector passed through the weighted synthesis filter (impulse response $h$, matrix $H$).

**Fig 4.14 Â· Adaptive codebook search: open-loop pitch, closed-loop lag test, gain, then the target update for the fixed codebook**

Diagram labels: Open-loop pitch | T_{ol} | (rough, once per frame) | Candidate lags near | (integer, then fractional) | For each | T |: build | v_T |, filter to | y_T = Hv_T | Score | \dfrac{(x^T y_T)^2}{y_T^T y_T} | and keep the best | Gain | \beta = \dfrac{x^T y_T}{y_T^T y_T} | and new target | x_2 = x - \beta\,y_T | Fixed-codebook search on | x_2 | (Â§4.5, Â§4.11)

Draw it: six boxes top to bottom: open-loop pitch, candidate lags, filter to y_T, score and best T (highlight), gain and new target, fixed-codebook search (oval).

- **Open-loop pitch**: a rough lag is estimated directly from the speech (for example from the autocorrelation peak), without any codebook. It is cheap, but it is not exact enough alone.
- **Closed-loop search**: the lags near the open-loop value are tested with the real synthesis filter. This is the step that matches the decoder's output. (closed loop = decoder jaisa output bana kar check karna)
- **Why the criterion has a square**: for a gain $\beta$ the error is $\lVert x - \beta y \rVert^2$. Setting its derivative to zero gives $\beta = \frac{x^T y}{y^T y}$. Putting this back gives the minimum error $\lVert x \rVert^2 - \frac{(x^T y)^2}{y^T y}$, so the lag to choose is the one that **maximises** $\frac{(x^T y)^2}{y^T y}$.
- **Positive gain only**: candidates with $x^T y \le 0$ are skipped, because in the usual scheme the adaptive gain is kept positive.
- **Fractional lag**: once the best integer lag is found, the fractional positions next to it are tested in the same way (G.729 uses 1/3-sample steps).
- **Target update**: the adaptive part is removed from the target, $x_2 = x - \beta\,y_T$. The fixed codebook then searches only for what is left.
- **Relative lag coding**: in G.729 the first subframe sends its lag $P_1$ with 8 bits. The second subframe sends $P_2$ with only 5 bits, as an offset from $P_1$ (Fig 4.15). The second lag is near the first one, so 3 bits are saved.

**Fig 4.15 Â· G.729 lag coding: the first subframe gives an absolute lag, the second only an offset (saves 3 bits)**

Diagram labels: P1: 8 bits, absolute lag (subframe 1) | offset | P2: 5 bits, relative to P1 (subframe 2)

Draw it: two boxes side by side with an arrow between them labelled offset; write 8 bits under the first and 5 bits under the second.

> **Worked Example: Choosing the lag (N = 4, toy values, 4 decimal places)**

> Target $x = [0.8,\ 0.5,\ -0.2,\ 0.4]$, weighted synthesis response $h = [1,\ 0.5,\ 0.25]$. Past buffer as in Â§4.8. Candidate lags $T = 3, 4, 5$.

> Lag $T = 3$: $v_3 = [0.3, 0.9, -0.4, 0.3]$ (periodic extension), $y_3 = Hv_3 = [0.3, 1.05, 0.125, 0.325]$. Then $x^T y_3 = 0.8700$, $y_3^T y_3 = 1.3138$, score $= 0.8700^2 / 1.3138 = 0.5761$.

> Lag $T = 4$: $v_4 = [-0.6, 0.3, 0.9, -0.4]$, $y_4 = [-0.6, 0, 0.9, 0.125]$. Here $x^T y_4 = -0.6100 \lt 0$, so this lag is skipped.

> Lag $T = 5$: $v_5 = [0.1, -0.6, 0.3, 0.9]$, $y_5 = [0.1, -0.55, 0.025, 0.9]$. Then $x^T y_5 = 0.1600$, $y_5^T y_5 = 1.1231$, score $= 0.0228$.

> Best lag is $T = 3$. Gain $\beta = 0.8700 / 1.3138 = 0.6622$. New target $x_2 = x - 0.6622\,y_3 = [0.6013, -0.1953, -0.2828, 0.1848]$.

> Best lag $T = 3$ (score 0.5761); $\beta = 0.6622$; $x_2 = [0.6013, -0.1953, -0.2828, 0.1848]$. Check: $x_2^T y_3 \approx 0$.

> **Mnemonic** "L-F-S-G-T": Lag test, Filter the candidate, Score it, Gain from the best, Target update for the fixed codebook.

> **Common mistake:** the score must use the filtered vector $y_T = Hv_T$, which is what the decoder actually outputs, not the raw codevector $v_T$. The raw codevector ignores the synthesis filter, so the best lag can come out different.

> **Quick recall** Open-loop pitch gives a rough lag; closed loop tests $T$ with score $(x^T y_T)^2 / (y_T^T y_T)$; gain $\beta = x^T y_T / (y_T^T y_T)$; target $x_2 = x - \beta y_T$ goes to the fixed codebook. G.729: $P_1$ 8 bits, $P_2$ 5 bits relative.

### 4.10 Low-Delay CELP (LD-CELP)

LD-CELP keeps the delay tiny by coding 5 samples at a time and by never waiting for future samples: all the adaptation is done from past decoded speech. (chhote vectors, peeche ki history se adapt, aage ka wait nahi)

> **Definition: Low-Delay CELP** is a CELP coder whose algorithmic delay is kept very small. It uses short excitation vectors and **backward adaptation** of the LPC synthesis filter and the gain, so it needs no frame buffering and no look-ahead. ITU-T G.728 is the standard example, with a delay of 0.625 ms.

**Fig 4.16 Â· The four parts of coding delay; LD-CELP removes the first two**

Diagram labels: Frame buffering (wait for a full frame) | Look-ahead (future samples) | Processing (search, bit packing) | Transmission (bits on the link)

Draw it: four boxes in a row, left to right: frame buffering, look-ahead, processing, transmission; mark the first two with a tick.

**Where delay comes from**:

  1. **Frame buffering**: the encoder must collect a whole frame before it can code it (G.729: 10 ms frames).
  2. **Look-ahead**: extra future samples are needed for the analysis window (G.729: 5 ms).
  3. **Processing**: time for the search and the bit packing.
  4. **Transmission**: time to send the bits over the link.
- The algorithmic delay is buffering plus look-ahead. (coder ka apna delay = buffering + look-ahead)
- **Why low delay matters**: in a two-way call, a long round-trip delay makes echo more annoying and conversation feel slow. Delay also adds up when speech passes through several coders in a network (tandeming).
- **Delay limits**: ITU-T Recommendation G.114 (see Unit I): up to 150 ms one-way delay is acceptable for most users, 150-400 ms depends on the application, above 400 ms is unacceptable.
- **Vector size**: LD-CELP searches 5 samples at a time. At 8 kHz, 5 samples last $5 \times 0.125 = 0.625$ ms, so the coder never waits for a 10 to 30 ms frame.
- **Backward LPC**: the 50th-order synthesis filter is re-estimated from past decoded speech every 4 vectors, that is every 20 samples (2.5 ms). Nothing has to be sent.
- **Backward gain**: the excitation gain is predicted from past gains by a 10th-order predictor on the log gain.
- **Weighting filter**: the perceptual weighting filter is computed in the encoder by LPC analysis of past input speech (backward in time), so nothing is transmitted. The 50th-order synthesis filter and the gain are backward-adapted from past decoded speech and excitation, which the decoder also has.
- **Result**: G.728 has an algorithmic delay of 0.625 ms and a one-way coding delay under 2 ms, at 16 kbps (Â§4.13).

**Fig 4.17 Â· Forward adaptation sends its parameters; backward adaptation re-estimates them from past decoded speech at both ends**

Diagram labels: Forward: parameters are sent | Frame analysis | Bits: LPC + gain | Decoder uses bits | Backward: nothing is sent | Past decoded speech | Re-estimate LPC | Same on both sides

Draw it: two rows of three boxes. Top row labelled forward: frame analysis, bits, decoder. Bottom row labelled backward: past decoded speech, re-estimate, same on both sides.

| Point | Forward adaptation | Backward adaptation |
|---|---|---|
| **Parameters come from** | The current frame (encoder side) | Past decoded speech (both sides) |
| **Side information sent** | Yes, bits every frame | No |
| **Look-ahead needed** | Yes, for the analysis window | No |
| **Accuracy** | Matches the current frame | Lags a little behind the speech |
| **Example in this unit** | G.729 (LSP, pitch and gains sent) | G.726 and G.728 (no parameters sent) |

**Fig 4.18 Â· LD-CELP loop: the synthesis filter comes from past decoded speech, so only the 10-bit index is sent for each vector**

Diagram labels: Past decoded speech | backward | LPC and gain re-estimated (every 2.5 ms) | Synthesis filter (50th order) | Search 5-sample vector

Draw it: four boxes in a row with the first arrow labelled backward; under the last box, write index out (10 bits).

> **Worked Example: One vector in time**

> Sampling rate 8000 samples/s, so one sample lasts $1/8000 = 0.125$ ms.

> One vector = 5 samples, so duration $= 5 \times 0.125 = 0.625$ ms. Vectors per second $= 8000 / 5 = 1600$.

> LPC update every 4 vectors = 20 samples, so $20 \times 0.125 = 2.5$ ms.

> One vector = 0.625 ms; 1600 vectors per second; LPC re-estimated every 2.5 ms (400 times per second).

> **Mnemonic** "SBN" for LD-CELP: Short vectors, Backward adaptation, No look-ahead.

> **Common mistake:** low delay is not low bit rate. LD-CELP at 16 kbps (G.728) has less delay than G.729 at 8 kbps, which has a 15 ms algorithmic delay. The two numbers measure different things.

> **Quick recall** Delay = buffering + look-ahead + processing + transmission. LD-CELP: 5-sample vectors (0.625 ms), backward LPC every 2.5 ms, backward gain, no look-ahead. G.728 algorithmic delay 0.625 ms.

### 4.11 Algebraic CELP (ACELP)

ACELP stores no codebook at all: each fixed codevector is built from a few signed pulses placed by a rule, so memory is tiny and the search is fast. (table nahi, rule se pulses rakho aur vector bana lo)

> **Definition: Algebraic CELP** (ACELP) uses an **algebraic fixed codebook**. Each codevector is **sparse**: it has only a few non-zero pulses, each of amplitude $+1$ or $-1$, placed at positions fixed by an interleaved rule. The codevector is computed from its index instead of being read from a stored table.

**Fig 4.19 Â· ACELP tracks (G.729): each pulse may sit only on its own track; the large circles mark an example codevector with 4 pulses**

Diagram labels: i0 | i1 | i2 | i3 (3, 8..) | i3 (4, 9..) | 0 | subframe positions (40 samples) | 39

Draw it: five dotted rows (i0, i1, i2, i3 with 3 and 8, i3 with 4 and 9) on one axis 0 to 39; each track has every 5th position; mark four pulses with bigger circles.

- **Sparse codevector**: a G.729 subframe has 40 samples, but only **4 non-zero pulses**. The other 36 entries are zero.
- **Amplitude $\pm 1$ **: every pulse is $+1$ or $-1$. The gain $g$ scales the whole vector afterwards, so the pulses do not need their own sizes.

**Tracks (interleaved single-pulse permutation)**: the 40 positions are split into four tracks, and pulse $i$ may only sit on track $i$. In G.729 the tracks are:

| Pulse | Allowed positions | Choices | Bits |
|---|---|---|---|
| $i_0$ | 0, 5,..., 35 | 8 | 3 |
| $i_1$ | 1, 6,..., 36 | 8 | 3 |
| $i_2$ | 2, 7,..., 37 | 8 | 3 |
| $i_3$ | 3, 8,..., 38 and 4, 9,..., 39 | 16 | 4 (the extra bit picks the set) |

- **Bit count**: positions $3 + 3 + 3 + 4 = 13$ bits, signs $4$ bits (one per pulse), total **17 bits per subframe**. Two subframes give 34 bits per frame, the same as C1 + S1 and C2 + S2 in Â§4.14.
- **Size of the codebook**: $8 \times 8 \times 8 \times 16 = 8192 = 2^{13}$ position patterns, and $2^4$ sign patterns, so $2^{17} = 131072$ codevectors per subframe, with no table in memory.
- **Search**: only a few positions per pulse are allowed, so the search is a small, focused search over pulse positions. It does not test every stored vector.
- **Where used**: G.729 (Â§4.14) is ACELP-based. The GSM-EFR and AMR family are also described as ACELP-based coders.

**Fig 4.20 Â· Building an algebraic codevector: positions and signs come from the index; nothing is read from a table**

Diagram labels: Choose a pulse position on each track | Choose the sign (+1 or -1) of each pulse | Build | c[n] |: zero everywhere except the 4 pulses | Scale by gain | g |: | g\,c[n] | Add to the adaptive part (Â§4.8): | u[n] = \beta\,u[n-T] + g\,c[n]

Draw it: a vertical chain of five boxes; first and last are ovals; the third box (build c[n]) is highlighted.

| Point | Stochastic codebook (stored) | Algebraic codebook (ACELP) |
|---|---|---|
| **Storage** | A table of vectors in memory | None: built from the index |
| **Content** | Stored (often dense) noise-like vectors | Sparse: 4 pulses of $\pm 1$ in G.729 |
| **Index means** | Row number in the table | Pulse positions and signs |
| **Search** | Test many stored vectors | Focused search over few positions |

> **Worked Example: Build one codevector from its index (G.729 track rules)**

> Pulses chosen: $i_0 = 10$ (sign $+1$), $i_1 = 16$ (sign $-1$), $i_2 = 22$ (sign $+1$), $i_3 = 38$ (sign $-1$).

> Check each position is on its track: $10 = 0 + 5 \times 2$ (track 0); $16 = 1 + 5 \times 3$ (track 1); $22 = 2 + 5 \times 4$ (track 2); $38 = 3 + 5 \times 7$ (track 3, set 3, 8,...).

> Position bits: $i_0$ index 2 = 010; $i_1$ index 3 = 011; $i_2$ index 4 = 100; $i_3$ set bit 0 then index 7 = 0111. Together 0100111000111 (13 bits).

> Sign bits (convention for this example: 0 = $+1$, 1 = $-1$): $+, -, +, -$ = 0101 (4 bits).

> Codevector: $c[10] = +1$, $c[16] = -1$, $c[22] = +1$, $c[38] = -1$, all other 36 entries zero.

> 17-bit word 01001110001110101 (13 position bits + 4 sign bits); $c[10]=+1,\ c[16]=-1,\ c[22]=+1,\ c[38]=-1$; sum of $|c|$ = 4.

> **Mnemonic** "Four pulses, four tracks, four signs": 3 + 3 + 3 + 4 = 13 position bits, plus 4 sign bits = 17 bits per subframe.

> **Common mistake:** "algebraic" does not mean ACELP drops the other parts. It still has the LPC filter and the adaptive codebook (Â§4.8). Only the fixed codebook is algebraic.

> **Quick recall** ACELP fixed codebook: 4 pulses of $\pm 1$ on 4 interleaved tracks (every 5th position). G.729: 13 position bits + 4 sign bits = 17 bits per subframe, $2^{17}$ codevectors, no stored table.

### 4.12 ITU-T G.726 (ADPCM)

G.726 codes only the difference between each sample and its prediction, and both ends adapt the step size and the predictor from the codes they already share, so no side information is sent. (difference code karo, aur dono taraf same cheezein peeche ke data se adapt hoti hain)

> **Definition: ITU-T G.726** (1990) is an **ADPCM** standard (adaptive differential PCM) for 8 kHz speech. It runs at 40, 32, 24 or 16 kbps, that is 5, 4, 3 or 2 bits per sample. Its input is 64 kbps G.711 A-law or Î¼-law PCM, which is converted to uniform PCM inside the coder.

**Fig 4.21 Â· G.726 encoder: the difference from the prediction is quantized; the predictor works on reconstructed samples, so no side information is sent**

Diagram labels: x[n] PCM in | âˆ’ | Adaptive quantizer | Code I[n] out | Inverse quantizer | + | Reconstructed xÌƒ | Predictor | feedback: predictor runs on reconstructed samples

Draw it: top row x[n], minus circle, adaptive quantizer, code out; below the quantizer an inverse quantizer, then a plus circle and the reconstructed box; predictor at bottom left fed back from the reconstructed box.

**Fig 4.22 Â· G.726 decoder: the same predictor and step-size adaptation run on the received codes, so the decoder stays in step with the encoder**

Diagram labels: Code I[n] in | Inverse quantizer | + | Reconstructed xÌƒ[n] out | Adaptive predictor | step size and predictor both adapt from past codes

Draw it: code in, inverse quantizer, plus circle, reconstructed output box on the right; predictor below the inverse quantizer, with a long feedback line from the output box back to the predictor.

- **Difference coding**: the coder quantizes $d[n] = x[n] - \hat{x}[n]$, the difference between the sample and its prediction. A good predictor makes $d[n]$ small, so fewer bits are needed.
- **Backward-adaptive quantizer**: the step size (scale factor) is updated from past codes. A large code means the step is too small, so it grows; a small code means it shrinks. The decoder makes the same change, so the step size is never sent.
- **Backward-adaptive predictor**: a pole-zero predictor with 2 poles and 6 zeros, driven by the reconstructed signal (not the original), so both ends compute the same prediction.
- **No side information**: because both ends hold the same reconstructed samples and codes, the step size and the predictor stay identical. Only the codes are transmitted.
- **Delay**: one sample, that is 0.125 ms at 8 kHz.
- **Place in the family**: G.726 replaces G.721 (32 kbps) and G.723 (24 and 40 kbps). The 32 kbps mode is used in DECT cordless phones.

| Bits per sample | Rate (8000 samples/s) | Compression vs 64 kbps PCM |
|---|---|---|
| 5 | 40 kbps | 1.6: 1 |
| 4 | 32 kbps | 2: 1 |
| 3 | 24 kbps | 2.67: 1 |
| 2 | 16 kbps | 4: 1 |

> **Worked Example: Rate of a 32 kbps stream**

> Sampling rate $= 8000$ samples per second. At 4 bits per sample, bit rate $= 4 \times 8000 = 32000$ bit/s $= 32$ kbps.

> Reference: 64 kbps PCM uses $8 \times 8000 = 64000$ bit/s, so the ratio is $64 / 32 = 2$.

> One sample lasts $1/8000 = 0.125$ ms, which is the coder delay.

> 32 kbps = 4 bits x 8000 samples/s; half the PCM rate; delay 0.125 ms.

> **Mnemonic** "Five, four, three, two bits: forty, thirty-two, twenty-four, sixteen kbps" (5 x 8 = 40, 4 x 8 = 32, 3 x 8 = 24, 2 x 8 = 16).

> **Common mistake:** G.726 does not send the predictor coefficients or the step size. Do not write "the coefficients are sent every frame" for G.726. That describes forward adaptation (as in G.729), not G.726.

> **Quick recall** G.726 = ADPCM, 5/4/3/2 bits per sample at 8 kHz = 40/32/24/16 kbps. Input G.711 PCM (64 kbps). Quantizer and predictor are backward-adaptive from reconstructed codes, so no side info. Delay 0.125 ms.

### 4.13 ITU-T G.728 (LD-CELP at 16 kbps)

G.728 is LD-CELP packed into 16 kbps: every 5-sample vector costs 10 bits, and the filters and gains are rebuilt at the decoder from past decoded speech, so nothing else is sent. (5 sample ka vector, 10 bits, bas yahi bheja jaata hai)

> **Definition: ITU-T G.728** (1992) is a **low-delay CELP** coder at 16 kbps (Â§4.10). It codes 5 samples at a time with a 10-bit index from a shape codebook and a gain codebook. The LPC synthesis filter, the gain and the postfilter are all adapted **backward** from decoded speech.

| Parameter | G.728 value |
|---|---|
| **Standard and type** | ITU-T, 1992; LD-CELP |
| **Bit rate** | 16 kbps |
| **Vector (block) size** | 5 samples = 0.625 ms |
| **Bits per vector** | 10 = 7 (shape) + 3 (gain) |
| **Shape codebook** | 128 vectors (7 bits) |
| **Gain** | 3 bits: 1 sign + 2 magnitude; adapted backward (10th-order predictor on the log gain) |
| **Synthesis filter** | 50th order, adapted backward from decoded speech, updated every 4 vectors (2.5 ms) |
| **Perceptual weighting filter** | Computed in the encoder by LPC analysis of past input speech (backward in time); never transmitted |
| **Postfilter** | Adaptive, at the decoder |
| **Delay** | Algorithmic 0.625 ms; one-way coding delay under 2 ms |
| **Sent to the decoder** | Only the 10-bit index per vector (no LPC, no pitch) |

**Fig 4.23 Â· G.728 structure: the synthesis filter and gain are adapted backward from decoded speech, so only the 10-bit index crosses the channel**

Diagram labels: Input speech | Search: shape + gain | Index out (10 bits) | Gain predictor | Backward LPC analysis | Index in | Codebook and gain | Synthesis filter | Postfilter | decoded speech

Draw it: top row of three boxes for the encoder search and index; bottom row of decoder boxes (index in, codebook and gain, synthesis filter, postfilter) left to right; two boxes above (gain predictor and backward LPC) with arrows down into the decoder and one arrow up from the synthesis filter output to backward LPC.

- **Encoder**: the coder is analysis-by-synthesis (Â§4.2): it tries the shape and gain codevectors, runs each through the synthesis filter, and keeps the index with the smallest weighted error. The search uses the perceptual weighting filter, which the encoder computes from past input speech; nothing is sent.
- **Index**: 7 bits pick one of 128 shape vectors; 3 bits pick the gain (1 sign bit and 2 magnitude bits, so 8 gain levels). Together 10 bits per 5 samples.
- **Backward LPC**: the 50th-order synthesis filter is recomputed from the decoded speech itself, every 4 vectors (2.5 ms). Both encoder and decoder do the same calculation, so no coefficients are sent.
- **Backward gain**: a 10th-order predictor forecasts the log of the gain from past gains. The predictor runs at both ends and is never sent; only the 3 gain bits inside the 10-bit index are transmitted.
- **Postfilter**: an adaptive postfilter at the decoder reshapes the output to make the coding noise less audible. It is part of the decoder only.
- **Why it is "low delay"**: 5-sample vectors and backward adaptation mean no frame buffering and no look-ahead (Â§4.10). The algorithmic delay is 0.625 ms.

> **Worked Example: The 16 kbps figure**

> Vectors per second $= 8000 / 5 = 1600$.

> Bits per vector $= 7 + 3 = 10$, so bit rate $= 10 \times 1600 = 16000$ bit/s.

> Check: one vector lasts $5 / 8000 = 0.625$ ms, and $10 / 0.000625 = 16000$ bit/s.

> Bit rate $= 16$ kbps (= 2 bits per sample $\times$ 8000 samples/s).

> **Mnemonic** "Five samples, ten bits, sixteen kbps": 5 samples per vector, 10 bits per vector, 1600 vectors per second.

> **Common mistake:** G.728 does not send LPC coefficients, pitch or the weighting filter each frame. Only the 10-bit index is sent. Writing "LSP and pitch are sent" describes G.729 (Â§4.14), not G.728.

> **Quick recall** G.728 = LD-CELP, 16 kbps, 5-sample vectors (0.625 ms), 10-bit index (7 shape + 3 gain), 128 shape vectors, backward 50th-order synthesis filter updated every 2.5 ms, backward gain, postfilter at the decoder, algorithmic delay 0.625 ms.

### 4.14 ITU-T G.729 (CS-ACELP at 8 kbps)

G.729 packs each 10 ms of speech into 80 bits, which is 8 kbps, and it is widely used in VoIP. (10 ms = 80 bits = 8 kbps, bas yahi formula yaad rakho)

> **Definition: ITU-T G.729** (1996) is a **conjugate-structure ACELP** (CS-ACELP) coder at 8 kbps. It works on 10 ms frames, each with two 5 ms subframes. It sends the LPC as line spectral pairs, the pitch lags, the algebraic (ACELP) codevectors and the gains, with a total of 80 bits per frame.

**Fig 4.24 Â· G.729 timing: a 10 ms frame with two 5 ms subframes; the 5 ms look-ahead makes the algorithmic delay 15 ms**

Diagram labels: Frame 1 = 10 ms = 80 samples | SF 1 (5 ms) | SF 2 (5 ms) | Look-ahead (5 ms) | 0 ms | 5 | 10 | 15 ms

Draw it: a time axis 0 to 15 ms; first 10 ms split into two 5 ms boxes (SF 1, SF 2); a dashed 5 ms box for the look-ahead; a bracket under all 15 ms labelled algorithmic delay.

- **Frame and subframes**: 10 ms = 80 samples at 8 kHz; each subframe is 5 ms = 40 samples. The LPC is updated once per frame, and the pitch and codebook are searched per subframe.
- **Look-ahead and delay**: 5 ms of future speech is used for the analysis, so the algorithmic delay is $10 + 5 = 15$ ms $= 120$ samples. Compare Â§4.10: G.728 has 0.625 ms.
- **LPC as LSPs**: the 10th-order LPC is converted to line spectral frequencies (LSF, Â§3.5; G.729 calls them LSPs) and quantized with 18 bits: a switched, MA-predictive two-stage VQ with indices L0 (1 bit), L1 (7), L2 (5), L3 (5).
- **Pitch**: subframe 1 sends an absolute lag $P_1$ with 8 bits. Its fractional lags run from 19 1/3 to 84 2/3 in steps of 1/3, and its integer lags run from 85 to 143. That is 197 + 59 = 256 codes = $2^8$. Subframe 2 sends $P_2$ with 5 bits, relative to $P_1$. A parity bit $P_0$ (1 bit) goes with $P_1$.
- **Fixed codebook**: 4 pulses of $\pm 1$ on the ACELP tracks (Â§4.11): 13 position bits and 4 sign bits = 17 bits per subframe.
- **Gains**: a two-stage gain codebook, GA (3 bits) and GB (4 bits) per subframe, so 7 bits per subframe.
- **Weighting filter**: $W(z) = \dfrac{A(z/\gamma_1)}{A(z/\gamma_2)}$, with $\gamma_1$ and $\gamma_2$ adapted each frame.
- **Annex A**: a reduced-complexity version of G.729 for cheaper hardware. It simplifies the weighting filter to a fixed form.
- **Annex B**: voice activity detection (VAD: is this speech?), discontinuous transmission (DTX: send almost nothing in silence) and comfort noise generation (CNG: a soft background noise at the receiver, so silence does not sound dead). (VAD = awaaz hai ya nahi, DTX = silence mein kam bits, CNG = halka background noise)

| Item (per 10 ms frame) | Bits |
|---|---|
| LSP quantizer, L0 1 + L1 7 + L2 5 + L3 5 | 18 |
| Pitch delay P1 (subframe 1) | 8 |
| Parity P0 | 1 |
| Pitch delay P2 (subframe 2, relative) | 5 |
| Fixed codebook C1 13 + signs S1 4 (subframe 1) | 17 |
| Fixed codebook C2 13 + signs S2 4 (subframe 2) | 17 |
| Gains GA1 3 + GB1 4 (subframe 1) | 7 |
| Gains GA2 3 + GB2 4 (subframe 2) | 7 |
| **Total** | **80** |

**Fig 4.25 Â· G.729 bit tree: 18 + 33 + 29 = 80 bits per 10 ms frame**

Diagram labels: Frame: 80 bits | LSP: 18 bits | Subframe 1: 33 bits | Pitch P1 8 + parity P0 1 | Codebook C1 + signs S1: 17 | Gains GA1 + GB1: 7 | Subframe 2: 29 bits | Pitch P2: 5 | Codebook C2 + signs S2: 17 | Gains GA2 + GB2: 7

Draw it: root box Frame 80 bits; three children (LSP 18, Subframe 1 33, Subframe 2 29); under each subframe three leaves with their bit counts.

> **Worked Example: Bit rate and delay of G.729**

> Bits per frame $= 18 + 33 + 29 = 80$, and frames per second $= 1 / 0.01 = 100$.

> Bit rate $= 80 \times 100 = 8000$ bit/s $= 8$ kbps.

> Algorithmic delay $= 10 + 5 = 15$ ms $= 15 \times 8 = 120$ samples.

> 8 kbps (80 bits per 10 ms frame); algorithmic delay 15 ms (120 samples). Pitch lags $197 + 59 = 256 = 2^8$.

| Point | G.711 | G.726 | G.728 | G.729 |
|---|---|---|---|---|
| **Rate** | 64 kbps | 40, 32, 24 or 16 kbps | 16 kbps | 8 kbps |
| **Technique** | PCM (A-law / Î¼-law companding) | ADPCM | LD-CELP | CS-ACELP |
| **Frame / vector size** | One sample at a time | One sample | 5-sample vector (0.625 ms) | 10 ms frame, 5 ms subframes |
| **Delay** | No frame delay (sample by sample) | 0.125 ms | 0.625 ms (under 2 ms one-way) | 15 ms |
| **Adaptation** | None (fixed companding) | Backward (step size, predictor) | Backward (LPC, gain) | Forward (LSP, pitch and gains sent) |
| **Typical use** | Telephone PCM (reference) | DECT at 32 kbps | Low-delay 16 kbps speech | VoIP |

> **Mnemonic** "10, 80, 8": a 10 ms frame carries 80 bits, which is 8 kbps. "15 = 10 + 5": delay is frame plus look-ahead.

> **Common mistake:** the 15 ms delay is the frame (10 ms) plus the look-ahead (5 ms). It is not the subframe length (5 ms). Also $P_2$ is a relative offset from $P_1$, not an absolute lag.

> **Quick recall** G.729 = CS-ACELP, 8 kbps; frame 10 ms = 80 bits; subframes 5 ms (40 samples); look-ahead 5 ms, delay 15 ms; LSP 18, P1 8, P0 1, P2 5, codebook 17 + 17, gains 7 + 7; Annex A reduced complexity, Annex B VAD/DTX/CNG.

### 4.15 Short answers (1.5 marks)

- **1. Define CELP (Code-Excited Linear Prediction).**: An analysis-by-synthesis coder that excites the LPC synthesis filter $\frac{1}{A(z)}$ with a vector chosen from an adaptive and a fixed codebook; the encoder sends LPC parameters, codebook indices and gains.

- **2. Why does CELP need no voiced/unvoiced decision?**: The excitation is not switched between impulse train and noise. The encoder searches the codebooks and keeps whatever vector gives the smallest error, so voiced, unvoiced and mixed sounds are handled by the search itself.

- **3. What is analysis-by-synthesis (AbS)?**: A closed-loop search: for each candidate excitation the encoder synthesises the speech the decoder would produce, compares it with the original (after weighting) and keeps the candidate with the minimum error.

- **4. Differentiate open-loop and closed-loop coding.**: Open loop measures the error on the residual and never checks the decoded speech (LPC vocoder). Closed loop measures the error on the decoded speech, with the decoder inside the encoder (AbS / CELP).

- **5. What is perceptual weighting and what is $W(z)$?**: The ear tolerates more noise under the formant peaks. $W(z)$ shapes the error to follow the speech spectrum; the classic form is $W(z) = \frac{A(z)}{A(z/\gamma)}$ with $\gamma$ about 0.8-0.9. With $\gamma = 1$, $W(z) = 1$.

- **6. Write the weighted error criterion for a candidate $k$.**: $E_k = \sum_n \big(e_{w,k}[n]\big)^2$, where $e_{w,k} = W(z)\,(x[n] - \hat{x}_k[n])$ and $\hat{x}_k$ is the synthesised speech for candidate $k$. The candidate with the smallest $E_k$ is kept.

- **7. Write the CELP excitation equation.**: $u[n] = \beta\, u[n-T] + g\, c_k[n]$: $\beta$ and $T$ are the adaptive (pitch) gain and lag, $g$ the fixed gain and $c_k$ the chosen fixed codevector.

- **8. What is the adaptive codebook and what does its lag $T$ model?**: A buffer of past excitation samples. Reading it at lag $T$ repeats the excitation with period $T$, which models the pitch (periodicity) of voiced speech.

- **9. Give the optimal gain and the search criterion for a codevector $c_k$.**: With $y_k = Hc_k$: $g = \frac{x^Ty_k}{y_k^Ty_k}$, $E_{min} = x^Tx - \frac{(x^Ty_k)^2}{y_k^Ty_k}$. The best $k$ maximises $\frac{(x^Ty_k)^2}{y_k^Ty_k}$.

- **10. What is the state-save method?**: Save the synthesis filter memory once per subframe. For each candidate, restore that saved state, filter the candidate and compute its error. Only the winning candidate advances the state.

- **11. What is the zero-input response (ZIR) and when is it computed?**: The output produced by the filter memory alone, with the input set to zero. It depends only on the saved memory, so it is computed once per subframe and subtracted from the target: $x' = x - y_{ZIR}$.

- **12. Write the superposition formula for a linear filter output.**: $y[n] = y_{ZIR}[n] + y_{ZSR}[n]$, where $y_{ZSR}$ is the zero-state response to the input alone; for codevector $c_k$, $y_{ZSR} = Hc_k$.

- **13. What is the bit rate of FS-1016 and how is it computed?**: 144 bits per 30 ms frame: $\frac{144}{0.030} = 4800$ bps $= 4.8$ kbps. The frame has 4 subframes of 7.5 ms each; LPC is sent per frame, the codebook search runs per subframe.

- **14. What do the decoder postfilters do?**: The short-term postfilter $\frac{A(z/\gamma_n)}{A(z/\gamma_d)}$ sharpens the formant peaks and hides some noise between them; the long-term postfilter emphasises the pitch harmonics; tilt compensation undoes the dull (low-pass) tilt the postfilter adds.

- **15. What is the adaptive codebook in CELP?**: A buffer of past excitation samples $u[n]$. The codevector for lag $T$ is $v_T[n] = u[n-T]$. The decoder keeps the same buffer, so no table of vectors is stored.

- **16. How is the codevector built when the lag $T$ is shorter than the subframe length $N$?**: Use periodic extension: for $n - T \ge 0$ copy the already built value, $v[n] = v[n-T]$. The later samples of the subframe are not stored in the buffer yet.

- **17. What criterion does the closed-loop adaptive search maximise?**: $\dfrac{(x^T y_T)^2}{y_T^T y_T}$, where $y_T = H v_T$ is the filtered candidate. Gain: $\beta = \dfrac{x^T y_T}{y_T^T y_T}$.

- **18. What target goes to the fixed codebook search?**: $x_2 = x - \beta\,y_T$: the target after removing the adaptive (pitch) part. The fixed codebook searches only for what is left.

- **19. Name the four parts of coding delay.**: Frame buffering, look-ahead, processing and transmission. Algorithmic delay = frame buffering + look-ahead; LD-CELP removes buffering and look-ahead.

- **20. How does LD-CELP reach a delay of 0.625 ms?**: Vectors of 5 samples (0.625 ms at 8 kHz). The synthesis filter and gain are adapted backward from decoded speech, and the weighting filter backward from past input speech, so there is no look-ahead and no side information.

- **21. Forward versus backward adaptation.**: Forward: parameters of the current frame are computed by the encoder and sent (G.729). Backward: parameters are re-estimated from past decoded speech at both ends, nothing is sent (G.726, G.728).

- **22. What is an algebraic (ACELP) fixed codebook?**: A sparse codebook built by rule, with no stored table. Each codevector has a few pulses of amplitude $\pm 1$ placed on interleaved tracks. G.729 uses 4 pulses per subframe.

- **23. How many bits does a G.729 ACELP subframe use for the fixed codebook?**: 13 position bits ($3 + 3 + 3 + 4$) plus 4 sign bits = 17 bits per 5 ms subframe. Two subframes give 34 bits per frame.

- **24. Bit rates of G.726 and its input.**: 40, 32, 24 and 16 kbps, which is 5, 4, 3 and 2 bits per sample at 8 kHz. The input is 64 kbps G.711 A-law or Î¼-law PCM, converted to uniform PCM.

- **25. Bit rate of G.728 and how it is reached.**: 16 kbps: 5-sample vectors, 10 bits per vector (7-bit shape + 3-bit gain). $1600 \text{ vectors/s} \times 10 \text{ bits} = 16000$ bit/s.

- **26. Delay of G.728 and G.729.**: G.728: algorithmic delay 0.625 ms, one-way under 2 ms. G.729: 15 ms = 10 ms frame + 5 ms look-ahead (120 samples).

- **27. Bit rate and frame of G.729.**: 80 bits per 10 ms frame, which is 8 kbps. Two 5 ms subframes of 40 samples each. Bit allocation: 18 (LSP) + 33 (subframe 1) + 29 (subframe 2) = 80.

- **28. What are VAD, DTX and comfort noise in G.729 Annex B?**: VAD decides speech or not. DTX sends very little during silence. Comfort noise generation makes a soft background noise at the receiver, so silence does not sound dead.

### 4.16 Long-answer frames (15 marks)

#### Q1. Explain the CELP speech production model. Why is its excitation better than that of the LPC vocoder? Draw the model and compute the bit rate of FS-1016.

1. Definition: CELP is an analysis-by-synthesis coder; the LPC synthesis filter $\frac{1}{A(z)}$ is excited by vectors taken from codebooks.
2. LPC vocoder excitation: an impulse train for voiced frames, white noise for unvoiced frames, chosen by an explicit voiced/unvoiced flag; the hard switch gives buzzy, synthetic speech.
3. CELP removes the switch: the excitation is whatever codevector the search picks, so mixed and noisy sounds are handled automatically.
4. Draw Fig 4.1 (adaptive codebook scaled by $\beta$ and fixed codebook scaled by $g$, summed into $u[n]$, then $\frac{1}{A(z)}$, with a feedback arrow for the delay $T$).
5. Excitation equation: $u[n] = \beta\, u[n-T] + g\, c_k[n]$; explain $\beta$, $T$, $g$, $c_k$ in one line each.
6. Frame and subframe: LPC is sent once per 30 ms frame; the excitation is searched in four 7.5 ms subframes (Draw Fig 4.2, frame, subframe, codebook search as a chain).
7. Numerical: 144 bits per frame, frame = 0.030 s, so the rate is $\frac{144}{0.030} = 4800$ bps $= 4.8$ kbps.
8. Table: LPC vocoder vs CELP on excitation, voiced/unvoiced decision, pitch handling, encoder type and quality.
9. Conclusion: CELP gives waveform-like speech at a low rate; the price is the encoder search cost.
10. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-9.

#### Q2. What is analysis-by-synthesis? Differentiate open-loop and closed-loop coding and explain perceptual weighting with the weighting filter $W(z)$.

1. Definition: analysis-by-synthesis (AbS) is a closed-loop search; each candidate is synthesised and scored against the speech.
2. Open loop (LPC vocoder): analysis of the speech only; the error is measured on the residual, and the decoded speech is never checked.
3. Draw Fig 4.3 (speech, LPC analysis, residual, quantise, send, in a straight chain with no feedback).
4. Closed loop (AbS): the decoder sits inside the encoder; the error is measured on the speech the decoder will output.
5. Draw Fig 4.4 (candidate, $\frac{1}{A(z)}$, minus circle with the speech entering from below, $W(z)$, min error, feedback to the next candidate).
6. Steps of one search: take a candidate, synthesise it, weight the difference, compute the weighted error, keep the least, send its index and gain.
7. Weighted error: $E_k = \sum_n (e_{w,k}[n])^2$ with $e_{w,k} = W(z)\,(x[n] - \hat{x}_k[n])$.
8. Perceptual weighting: the ear tolerates more noise under the formant peaks; $W(z) = \frac{A(z)}{A(z/\gamma)}$; $\gamma = 1$ gives $W(z) = 1$; classic $\gamma$ about 0.8-0.9.
9. Numerical: $a_1 = 0.75$, $a_2 = -0.25$, $\gamma = 0.8$ gives $A(z/\gamma) = 1 - 0.6z^{-1} + 0.16z^{-2}$; $W(z)$ impulse response starts $1,\ -0.15,\ 0,\ 0.024$.
10. Table: open loop vs closed loop on error domain, decoder inside encoder, search, and typical quality.
11. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-10.

#### Q3. Describe the generic CELP encoder. Explain its frame-level and subframe-level steps and compute the FS-1016 bit rate.

1. Definition: the encoder analyses each frame with LPC, quantises the LPC, and searches the codebooks for every subframe.
2. Frame level: frame and window the speech, compute the LPC $a_k$, quantise the LSFs and send one LPC index per frame.
3. Interpolation: the LPC is interpolated for each subframe so that the filter changes smoothly.
4. Draw Fig 4.5 (nine blocks in a flow: the first four are the frame level, the next four the subframe level, the last is memory update and send bits).
5. Subframe level: target = weighted speech minus the zero-input response; then the adaptive codebook search (lag $T$, gain $\beta$).
6. Fixed codebook search (index $k$, gain $g$), gain quantisation, then the memory update for the next subframe.
7. Why two loops: LPC changes slowly with the vocal tract; the excitation changes fast with the pitch and the noise-like detail.
8. Numerical: $\frac{144}{0.030} = 4800$ bps $= 4.8$ kbps (Draw Fig 4.6, 144 bits, divide by 0.030 s, 4.8 kbps as a chain).
9. Search cost: with $2^B$ fixed-codebook entries and 4 subframes, a frame needs $4 \times 2^B$ tests; for the toy $B = 4$ this is 64.
10. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-9.

#### Q4. Describe the generic CELP decoder and the adaptive postfilter. Compute the output of the synthesis filter for a pulse excitation.

1. Definition: the decoder reads the indices, rebuilds the excitation from the codebooks, filters it through $\frac{1}{A(z)}$ and postfilters the result.
2. Unpack the bits in the encoder's order, decode the LSFs into $a_k$ and interpolate them for each subframe.
3. Draw Fig 4.7 (unpack, decode LPC, fetch vectors, scale and add, $\frac{1}{A(z)}$, postfilter, output, as a vertical flow).
4. Excitation rebuild: $u[n] = \beta\, u[n-T] + g\, c_k[n]$; the adaptive part is read at lag $T$, the fixed part is entry $k$.
5. Synthesis: $\hat{x}[n] = u[n] + \sum_{k=1}^{p} a_k\, \hat{x}[n-k]$.
6. Short-term postfilter $\frac{A(z/\gamma_n)}{A(z/\gamma_d)}$: sharpens formant peaks and hides some noise between them.
7. Long-term postfilter: emphasises the pitch harmonics; tilt compensation undoes the dull (low-pass) tilt (Draw Fig 4.8, the postfilter chain).
8. Numerical: $a_1 = 0.75$, $a_2 = -0.25$, $g = 2$, pulse $u = [1,0,0,0,0,0]$ gives $\hat{x} = [2,\ 1.5,\ 0.625,\ 0.09375,\ -0.0859,\ -0.0879]$ (4 decimals).
9. The decoder never runs the codebook search or the weighting filter $W(z)$.
10. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-9.

#### Q5. Explain the excitation codebook search. Derive the optimal gain and the search criterion, and work a small example.

1. Definition: find the codevector $c_k$ and gain $g$ that minimise $E_k = \lVert x - g\,y_k \rVert^2$, where $y_k = Hc_k$.
2. Draw Fig 4.10 (impulse response $h[n]$, lower-triangular matrix $H$, product $y_k = Hc_k$).
3. Gain derivation: $E(g) = x^Tx - 2g\,x^Ty_k + g^2 y_k^Ty_k$; set $\frac{dE}{dg} = 0$.
4. Optimal gain $g = \frac{x^Ty_k}{y_k^Ty_k}$ and minimum error $E_{min} = x^Tx - \frac{(x^Ty_k)^2}{y_k^Ty_k}$.
5. Criterion: maximise $\frac{(x^Ty_k)^2}{y_k^Ty_k}$; if the gain must be positive, only $x^Ty_k \gt 0$ candidates are eligible.
6. Draw Fig 4.9 (filter each candidate, two dot products, criterion, gain, send $k$ and $g$, with a loop to the next $k$).
7. Numerical: $h = [1, 0.5, 0.25]$, $x = [1, 1, 0.5]$; $c_1$ gives criterion 2.0119 and $g = 1.2381$; $c_2$ gives 1.2500; $c_3$ gives 0.4224; so $c_1$ wins with error $0.2381$.
8. Complexity: each candidate needs one filtering and two dot products; ways to cut it are overlapping, sparse, ternary and algebraic codebooks.
9. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-8.

#### Q6. Explain the state-save method for the codebook search. Why must the filter state be restored for each candidate, and what does it cost?

1. Definition: the state-save method saves the synthesis filter memory once per subframe and runs every candidate from that saved state.
2. The state is the last $p$ output samples of $\frac{1}{A(z)}$, the only past information the filter needs.
3. Steps: save $s_0$; for each candidate restore $s_0$, filter it and compute $E_k$; keep the least $E_k$.
4. Draw Fig 4.11 (flow: save, loop over candidates through a decision diamond, pick the least error, filter the winner, store the new state).
5. Why restore: without restoring, each candidate would start where the previous one ended, so the errors would not be comparable.
6. Advance the state once, with the winner only: run the filter on $g\,c_{winner}$ from $s_0$; its last output value is the new state (for the toy case, the filter on $1.0095\,c_1$ from $s_0 = 2$ gives $[2.0095,\ 1.0048,\ 0.5024]$, so the new state is $0.5024$).
7. Numerical: $s_0 = 2$ with three candidates; $c_1$ wins with $g = 1.0095$, error $0.2095$, new state $0.5024$ (4 decimals).
8. Cost: one $N$ -sample filter pass per candidate plus a copy of $p$ state values; the history is never re-run.
9. Common mistake: updating the memory after every candidate; only the winner advances the state.
10. If asked as 7.5 + 7.5: (a) = points 1-4, (b) = points 5-9.

#### Q7. Explain the zero-input zero-state method. Show with a numerical example that the full output is the sum of ZIR and ZSR, and say how the codebook search uses this.

1. Definition: by superposition, $y[n] = y_{ZIR}[n] + y_{ZSR}[n]$.
2. ZIR: input set to zero, only the memory acts; it is the same for all candidates, so it is computed once per subframe.
3. ZSR: memory set to zero, only the input acts; for a codevector $c_k$ it is $y_{ZSR} = Hc_k$.
4. Draw Fig 4.12 (memory into a filter giving ZIR, input into a filter giving ZSR, both into a plus circle, then full output).
5. Numerical: $y[n] = 0.5\,y[n-1] + x[n]$, $y[-1] = 2$, $c = [1, 0, -1]$: $y_{ZIR} = [1,\ 0.5,\ 0.25]$, $y_{ZSR} = [1,\ 0.5,\ -0.75]$, sum $[2,\ 1,\ -0.5]$.
6. Search use: the target becomes $x' = x - y_{ZIR}$; each candidate needs only $Hc_k$; the gain multiplies only the candidate part.
7. Toy check: $x' = [0.5, 0.3, -0.45]$; $c_1$ gives $g = 0.5448$ and error $0.0045$ (4 decimals). In general both methods pick the same codevector and error (superposition); this method only computes it with fewer operations.
8. Common mistake: multiplying the ZIR by the gain, or subtracting it from each candidate instead of from the target once.
9. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-8.

#### Q8. Explain the adaptive codebook in CELP. How is the codevector for lag T formed, and what happens when T is shorter than the subframe?

1. **Definition**: the adaptive codebook is a buffer of past excitation $u[n]$; its codevector for lag $T$ is $v_T[n] = u[n-T]$.
2. **Why it works**: voiced speech is quasi-periodic (pitch period about 2.5 to 20 ms), so the excitation one pitch period back predicts the present excitation.
3. **Draw Fig 4.13** (long buffer strip, current subframe at its right end, double arrow for lag T, codevector box copied from the buffer segment).
4. Lag $T \ge N$: the codevector is a plain copy of $N$ buffer samples, $v[n] = u[n-T]$.
5. Lag $T \lt N$: some samples would be inside the current subframe and not yet known. Use periodic extension: $v[n] = v[n-T]$ for $n - T \ge 0$.
6. Excitation equation: $u[n] = \beta\,u[n-T] + g\,c_k[n]$; $\beta$ is the adaptive gain, $c_k$ the fixed codevector.
7. Fractional lags: the buffer is interpolated; G.729 uses 1/3-sample steps for lags 19 1/3 to 84 2/3.
8. Worked check (N = 4, buffer $u[-8..-1] = 0.5, -0.2, 0.8, 0.1, -0.6, 0.3, 0.9, -0.4$): $T = 5$ gives $[0.1, -0.6, 0.3, 0.9]$; $T = 3$ gives $[0.3, 0.9, -0.4, 0.3]$ with periodic extension.
9. Table: adaptive codebook (past excitation, models pitch, lag index, gain $\beta$) against fixed codebook (stored or algebraic, models the innovation, codeword index, gain $g$).
10. **Conclusion**: the adaptive codebook removes the periodic part of the excitation, so the fixed codebook only has to model the remaining noise-like part.
11. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-10.

#### Q9. Explain the closed-loop adaptive codebook search in CELP: the criterion, the gain, and the target update for the fixed codebook.

1. **Definition**: the search finds the lag $T$ and gain $\beta$ that minimise $\lVert x - \beta\,y_T \rVert^2$, where $y_T = H\,v_T$ is the filtered adaptive codevector.
2. **Open-loop pitch**: a rough lag is estimated from the speech once per frame, without the codebook.
3. **Draw Fig 4.14** (six boxes: open-loop pitch, candidate lags, filter to $y_T$, score and best $T$, gain and target, fixed-codebook search).
4. **Derivation**: the best gain is $\beta = \dfrac{x^T y}{y^T y}$; the minimum error is $\lVert x \rVert^2 - \dfrac{(x^T y)^2}{y^T y}$, so the best lag maximises $\dfrac{(x^T y)^2}{y^T y}$.
5. Only candidates with $x^T y \gt 0$ are kept (the adaptive gain is positive in the usual scheme).
6. Fractional refinement: after the best integer lag, the fractional positions next to it are tested the same way.
7. Worked check (N = 4, $h = [1, 0.5, 0.25]$, $x = [0.8, 0.5, -0.2, 0.4]$): $T = 3$ scores 0.5761, $T = 4$ is skipped ($x^T y \lt 0$), $T = 5$ scores 0.0228. Best $T = 3$, $\beta = 0.6622$, $x_2 = [0.6013, -0.1953, -0.2828, 0.1848]$.
8. **Draw Fig 4.15** (G.729 lag coding: $P_1$ with 8 bits, then $P_2$ with 5 bits as an offset).
9. Common error: score the raw codevector instead of $y_T = Hv_T$; the filter is part of the decoder, so the score must include it.
10. **Conclusion**: after $x_2 = x - \beta\,y_T$ the fixed codebook is searched on $x_2$; the lag costs 8 bits in subframe 1 and 5 bits in subframe 2 in G.729.
11. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-10.

#### Q10. What is LD-CELP? Explain how it achieves low coding delay, and why low delay matters.

1. **Definition**: LD-CELP is a CELP coder with very small algorithmic delay, using short vectors and backward adaptation; ITU-T G.728 is the standard example (0.625 ms).
2. **Delay parts**: frame buffering, look-ahead, processing and transmission. Algorithmic delay = buffering + look-ahead.
3. **Draw Fig 4.16** (four boxes in a row; mark buffering and look-ahead as removed).
4. **Why it matters**: long round-trip delay makes echo annoying and conversation slow; delay adds up over tandem coders. ITU-T Recommendation G.114 (see Unit I): up to 150 ms one-way delay is acceptable for most users, 150-400 ms depends on the application, above 400 ms is unacceptable.
5. **Forward and backward adaptation**: forward sends side information from the current frame; backward re-estimates from past decoded speech with nothing sent and no look-ahead.
6. **Draw Fig 4.17** (two rows of three boxes: forward and backward).
7. **Mechanism**: 5-sample vectors (5 x 0.125 = 0.625 ms); 50th-order synthesis filter re-estimated every 4 vectors (2.5 ms); backward gain from a 10th-order predictor; weighting filter computed in the encoder by LPC analysis of past input speech and never sent.
8. **Draw Fig 4.18** (backward chain: past decoded speech, LPC and gain, synthesis filter, search of a 5-sample vector).
9. Worked check: one vector lasts 0.625 ms; 1600 vectors per second; LPC updated every 2.5 ms (400 times per second).
10. Common error: low delay is not low bit rate. G.728 (16 kbps, 0.625 ms) and G.729 (8 kbps, 15 ms) trade bits and delay differently.
11. **Conclusion**: LD-CELP gets low delay by making every vector short and every adaptation backward, at the cost of more computation in the decoder.
12. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-11.

#### Q11. Explain Algebraic CELP (ACELP) and the algebraic fixed codebook of G.729. Include the track structure and the bit count.

1. **Definition**: ACELP uses an algebraic fixed codebook: each codevector is sparse, with a few pulses of amplitude $\pm 1$ placed by an interleaved rule, so no codebook table is stored.
2. **Contrast**: a stochastic codebook is a stored table of vectors; the algebraic codebook is built from its index.
3. **Draw Fig 4.19** (five dotted rows for tracks i0, i1, i2 and the two sets of i3, on a 0 to 39 axis, with four example pulses).
4. **Track table (G.729)**: $i_0$: 0, 5,..., 35 (8 choices, 3 bits); $i_1$: 1, 6,..., 36 (8, 3 bits); $i_2$: 2, 7,..., 37 (8, 3 bits); $i_3$: 3, 8,..., 38 and 4, 9,..., 39 (16, 4 bits).
5. **Bit count**: 3 + 3 + 3 + 4 = 13 position bits and 4 sign bits, so 17 bits per 5 ms subframe, and 34 bits per 10 ms frame.
6. **Codebook size**: $8 \times 8 \times 8 \times 16 = 8192 = 2^{13}$ position patterns and $2^4$ sign patterns give $2^{17} = 131072$ codevectors per subframe.
7. **Draw Fig 4.20** (chain: choose positions, choose signs, build $c[n]$, scale by $g$, add the adaptive part).
8. Worked check: pulses $i_0 = 10$ (+1), $i_1 = 16$ (-1), $i_2 = 22$ (+1), $i_3 = 38$ (-1) give the 17-bit word 01001110001110101 (sign convention 0 = +1, 1 = -1).
9. **Search**: only a few positions per pulse are allowed, so the search is a focused search rather than a test of every stored vector.
10. **Where used**: G.729 is ACELP-based; the GSM-EFR and AMR family are also described as ACELP-based.
11. **Conclusion**: ACELP trades a stored table for a rule, which saves memory and speeds up the search; the LPC filter and adaptive codebook are still present.
12. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-11.

#### Q12. Explain ITU-T G.726 (ADPCM): its encoder and decoder, its bit rates, and why it needs no side information.

1. **Definition**: G.726 (1990) is an ADPCM standard for 8 kHz speech at 40, 32, 24 or 16 kbps, that is 5, 4, 3 or 2 bits per sample.
2. **Input**: 64 kbps G.711 A-law or Î¼-law PCM, converted to uniform PCM inside the coder.
3. **Difference coding**: the coder quantizes $d[n] = x[n] - \hat{x}[n]$, and rebuilds $\tilde{x}[n] = \hat{x}[n] + \hat{e}[n]$.
4. **Draw Fig 4.21** (encoder loop: minus circle, adaptive quantizer, code out, inverse quantizer, plus circle, predictor fed by the reconstructed signal).
5. **Backward quantizer**: the step size is updated from past codes (large code: step grows; small code: step shrinks).
6. **Backward predictor**: 2 poles and 6 zeros, driven by reconstructed samples.
7. **Draw Fig 4.22** (decoder: code in, inverse quantizer, plus circle, output, predictor with a feedback line).
8. **No side information**: encoder and decoder hold the same reconstructed samples and codes, so the step size and predictor stay identical; only the codes are sent.
9. Rate table: 5 bits = 40 kbps (1.6: 1 against 64 kbps); 4 bits = 32 kbps (2: 1); 3 bits = 24 kbps (2.67: 1); 2 bits = 16 kbps (4: 1).
10. Worked check: 4 bits x 8000 samples/s = 32000 bit/s; one sample lasts 0.125 ms, which is the coder delay.
11. **Conclusion**: G.726 halves the PCM rate at 32 kbps, has a one-sample delay, and replaces G.721 and G.723; 32 kbps is used in DECT cordless phones.
12. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-11.

#### Q13. Describe ITU-T G.728 (LD-CELP at 16 kbps): its parameters, its backward-adaptation blocks, and its bit rate.

1. **Definition**: G.728 (1992) is an LD-CELP coder at 16 kbps, with 5-sample vectors (0.625 ms).
2. **Index**: 10 bits per vector = 7-bit shape index (128 vectors) + 3-bit gain (1 sign bit, 2 magnitude bits).
3. **Encoder**: analysis-by-synthesis search of the shape and gain codevectors, scored through the synthesis filter and the perceptual weighting filter, which the encoder computes from past input speech.
4. **Draw Fig 4.23** (top row: input, search, index out; bottom row: index in, codebook and gain, synthesis filter, postfilter; above: gain predictor and backward LPC; arrow up from the synthesis output to backward LPC).
5. **Backward LPC**: 50th-order synthesis filter recomputed from decoded speech every 4 vectors (2.5 ms).
6. **Backward gain**: a 10th-order predictor on the log gain, run at both ends.
7. **Postfilter**: adaptive, at the decoder only.
8. Worked check: 8000 / 5 = 1600 vectors per second; 1600 x 10 = 16000 bit/s = 16 kbps.
9. **Delay**: algorithmic 0.625 ms; one-way coding delay under 2 ms (see the LD-CELP topic, Â§4.10).
10. **Sent to the decoder**: only the 10-bit index; no LPC coefficients, no pitch, no weighting filter.
11. **Conclusion**: G.728 gets low delay and 16 kbps by sending a tiny index per 5 samples and doing all adaptation backward.
12. If asked as 7.5 + 7.5: (a) = points 1-5, (b) = points 6-11.

#### Q14. Describe ITU-T G.729 (CS-ACELP at 8 kbps): its frame structure, bit allocation and delay, and compare G.711, G.726, G.728 and G.729.

1. **Definition**: G.729 (1996) is a conjugate-structure ACELP coder at 8 kbps; it works on 10 ms frames with two 5 ms subframes.
2. **Draw Fig 4.24** (timeline: frame 1 with subframes SF 1 and SF 2, a dashed 5 ms look-ahead, and a bracket of 15 ms algorithmic delay).
3. **Delay**: 10 ms + 5 ms look-ahead = 15 ms = 120 samples.
4. **LSP**: 10th-order LPC as line spectral frequencies, quantized with 18 bits (L0 1, L1 7, L2 5, L3 5).
5. **Pitch**: $P_1$ with 8 bits (fractional lags 19 1/3 to 84 2/3 in 1/3 steps, integer lags 85 to 143; 197 + 59 = 256 codes); $P_2$ with 5 bits relative to $P_1$; parity $P_0$ with 1 bit.
6. **Draw Fig 4.25** (bit tree: frame 80 bits = LSP 18 + subframe 1 33 + subframe 2 29).
7. **Fixed codebook and gains**: 17 bits per subframe for the ACELP codebook (13 + 4 signs); 7 bits per subframe for the gains (3 + 4).
8. Worked check: 18 + 33 + 29 = 80 bits per frame; 80 x 100 frames per second = 8000 bit/s = 8 kbps.
9. **Annexes**: Annex A is a reduced-complexity version; Annex B adds VAD, DTX and comfort noise generation.
10. Comparison table: G.711 (64 kbps, PCM, no frame delay, no adaptation); G.726 (40 to 16 kbps, ADPCM, 0.125 ms, backward); G.728 (16 kbps, LD-CELP, 0.625 ms, backward LPC and gain); G.729 (8 kbps, CS-ACELP, 15 ms, forward LSP, pitch and gains sent).
11. **Conclusion**: G.729 gives the lowest rate of the four but the longest delay; G.728 gives low delay at twice the rate; G.726 keeps delay at one sample at the cost of more bits.
12. If asked as 7.5 + 7.5: (a) = points 1-6, (b) = points 7-11.

â†‘ top
