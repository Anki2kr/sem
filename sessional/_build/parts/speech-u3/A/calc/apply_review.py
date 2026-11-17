import pathlib, re
D = pathlib.Path(r"C:/Users/ankit/OneDrive/Desktop/SEM5/sessional/_build/tmp/endsem/speech-u3/A")
def edit(fname, pairs):
    p = D / fname
    t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        n = t.count(old)
        assert n == 1, (fname, n, old[:70])
        t = t.replace(old, new)
    p.write_text(t, encoding="utf-8", newline="")
    print("ok", fname, len(pairs))

# ---- 01 ----
edit("01-lpcquant.html", [
 ('<div class="ex"><b>Worked Example: Bit rate = bits per frame / frame length</b>',
  '<div class="ex"><b>Worked Example: Bit rate</b>\n<div class="step">Rate = bits per frame / frame length in seconds.</div>'),
 ('<div class="step">Bit rate $= \dfrac{36}{0.020} = 1800$ bps $= 1.8$ kbps</div>',
  '<div class="step">Rate $= \dfrac{36}{0.020} = 1800$ bit/s $= 1.8$ kbps</div>'),
 ('<div class="step">Bit rate $= \dfrac{54}{0.0225} = 2400$ bps $= 2.4$ kbps</div>',
  '<div class="step">Rate $= \dfrac{54}{0.0225} = 2400$ bit/s $= 2.4$ kbps</div>'),
 ('"Unbounded, Unstable, Uncorrelated": why direct $a_k$ quantize badly (no bound, no stability, sensitive to small errors).',
  '"Unbounded, Unstable, Sensitive": why direct $a_k$ quantize badly (no bound, no stability guarantee, sensitive to small errors).'),
 ('<li><span>Stable if all $|k_m| \lt 1$</span></li></ul></li>',
  '<li><span>Stable if all $|k_m| \lt 1$</span></li><li><span>Arcsine RC $\arcsin k_m$, bounded</span></li></ul></li>'),
])

# ---- 02 ----
edit("02-sd.html", [
 ('<span class="ans">SD = 0.2738 dB, well below the 1 dB average needed for transparent quantization (Paliwal and Atal). This one frame is transparent.',
  '<span class="ans">SD = 0.2738 dB. This frame\'s SD (0.27 dB) is far below 1 dB; transparency itself is judged on the average over many frames and the outlier count.'),
 ('the two curves differ by only 0.15 to 0.52 dB at the five points',
  'the two curves differ by only 0.14 to 0.52 dB at the five points'),
])

# ---- 03 ----
ex_old_start = '<div class="ex"><b>Worked Example: Unit II reflection coefficients to LAR and back</b>'
t = (D / "03-rclar.html").read_text(encoding="utf-8")
i = t.index(ex_old_start); j = t.index('</div>\n', t.index('<span class="ans">LAR: $g_1 = 0.6021$', i)) + len('</div>\n')
new_ex = '''<div class="ex"><b>Worked Example: k to LAR (computed in Python), and back</b>
<div class="tw"><table>
<tr><th>$k$</th><th>$g = \log_{10}\frac{1+k}{1-k}$</th><th>Inverse $\frac{10^{g}-1}{10^{g}+1}$</th></tr>
<tr><td>0</td><td>0.0000</td><td>0</td></tr>
<tr><td>0.5</td><td>0.4771</td><td>0.5</td></tr>
<tr><td>0.6</td><td>0.6021</td><td>0.6</td></tr>
<tr><td>0.9</td><td>1.2788</td><td>0.9</td></tr>
<tr><td>0.99</td><td>2.2989</td><td>0.99</td></tr>
<tr><td>-0.25</td><td>-0.2218</td><td>-0.25</td></tr>
</table></div>
<div class="step">The Unit II Levinson example ($R(0)=5$, $R(1)=3$, $R(2)=1$) gives $k_1 = 0.6$ and $k_2 = -0.25$, the rows marked 0.6 and -0.25 above.</div>
<span class="ans">The inverse column recovers every $k$ exactly, so the LAR mapping is lossless. The values near $|k| = 1$ grow fast (k = 0.99 gives 2.2989), which is why the LAR grid is fine there.</span>
</div>
'''
t = t[:i] + new_ex + t[j:]
(D / "03-rclar.html").write_text(t, encoding="utf-8", newline="")
print("ok 03 table")
edit("03-rclar.html", [
 ('the notes also claim a more linear link with perceived quality, which I have not verified.',
  'the notes also claim a more linear link with perceived quality, not checked here.'),
])

# ---- 05 ----
edit("05-lsf.html", [
 ('<li><mark>Why LSFs</mark> (notes): stability is preserved when the LSFs are quantized, they are less sensitive',
  '<li><mark>Why LSFs</mark> (notes): the filter stays stable after quantization ONLY if the quantized LSFs stay strictly increasing (and interlaced). That is easy to check and to restore (re-sort, minimum gap), unlike the $a_k$. They are also less sensitive'),
 ('The result still lies on the unit circle, so the error does not show up as an obvious failure.',
  'The result still lies on the unit circle, so the error does not show up as an obvious failure.'),
 ('Check on $A(z)', 'Checked on $A(z)'),
 ('<p>Table values are the class notes\' comparison; the stability and interpolation claims also follow from the ordering and smoothness properties above.</p>',
  '''<p>Table values are the class notes' comparison; the stability and interpolation claims also follow from the ordering and smoothness properties above.</p>

<div class="tw"><table>
<tr><th>Property</th><th>LSF $\omega_i$</th><th>RC $k_m$</th><th>LAR $g_m$</th></tr>
<tr><td>Range</td><td>Inside $(0, \pi)$, ordered</td><td>Bounded $(-1, +1)$</td><td>Unbounded; clip to about [-2, +2]</td></tr>
<tr><td>Stability check after quantization</td><td>Strictly increasing and interlaced; restore by re-sort plus minimum gap</td><td>Each $|k_m| \lt 1$; clip to the range</td><td>Stable through $k$ (inverse gives $|k| \lt 1$)</td></tr>
<tr><td>Interpolation between frames</td><td>Excellent (notes)</td><td>Not rated in the notes</td><td>Not rated in the notes</td></tr>
<tr><td>Sensitivity to quantization</td><td>Low (notes)</td><td>More robust than $a_k$ (notes)</td><td>Fine grid near $|k| \to 1$ (Topic 3.3)</td></tr>
<tr><td>Use in codecs</td><td>GSM-EFR, AMR, G.729 (LSF or LSP)</td><td>Early vocoders</td><td>GSM full-rate</td></tr>
</table></div>'''),
])

# ---- 07 ----
edit("07-lsfquant.html", [
 ('stability after quantization (when ordered), less sensitivity',
  'stability after quantization only while the quantized LSFs stay ordered, less sensitivity'),
 ('<li><mark>Interpolation</mark> (notes): the decoder can interpolate LSFs between the previous and current frame, which gives smoother speech and helps packet-loss concealment.</li>',
  '''<li><mark>Interpolation</mark> (notes): the decoder can interpolate LSFs between the previous and current frame, which gives smoother speech and helps packet-loss concealment.</li>
<li><mark>Interpolation per subframe</mark> (textbook, codec-specific weights): a frame is split into subframes; for each subframe the decoder uses a weighted mix of the previous and current frame's LSFs, with the weight moving from the old frame to the new one across the frame. The filter then changes gradually, with no jump at the frame boundary.</li>
<li><mark>Applications</mark> (notes): speech coding in GSM-EFR, AMR and G.729 (the notes say "GSM"; this means GSM-EFR and AMR, not full-rate); speech synthesis (smooth interpolation); speaker recognition and voice conversion.</li>'''),
 ('(standard LPC-10 numbers)', '(G.729 numbers)'),
 ('the notes\' list of GSM as an LSF codec is wrong.',
  'the notes\' list of GSM as an LSF codec is wrong for GSM full-rate; GSM-EFR and AMR do use LSFs.'),
])

