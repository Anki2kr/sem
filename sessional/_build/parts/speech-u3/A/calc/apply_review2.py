import pathlib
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

edit("07-lsfquant.html", [
 (r'stability after quantization (when ordered), less sensitivity',
  r'stability after quantization only while the quantized LSFs stay ordered, less sensitivity'),
 (r'<li><mark>Interpolation</mark> (notes): the decoder can interpolate LSFs between the previous and current frame, which gives smoother speech and helps packet-loss concealment.</li>',
  r'''<li><mark>Interpolation</mark> (notes): the decoder can interpolate LSFs between the previous and current frame, which gives smoother speech and helps packet-loss concealment.</li>
<li><mark>Interpolation per subframe</mark> (textbook, codec-specific weights): a frame is split into subframes; for each subframe the decoder uses a weighted mix of the previous and current frame's LSFs, with the weight moving from the old frame to the new one across the frame. The filter then changes gradually, with no jump at the frame boundary.</li>
<li><mark>Applications</mark> (notes): speech coding in GSM-EFR, AMR and G.729 (the notes say "GSM"; this means GSM-EFR and AMR, not full-rate); speech synthesis (smooth interpolation); speaker recognition and voice conversion.</li>'''),
 (r'(standard LPC-10 numbers)', r'(G.729 numbers)'),
])

edit("long.html", [
 (r"GSM full-rate uses LARs (36 of 260 bits), not LSFs; the notes' list of GSM as an LSF codec is wrong.",
  r"The notes' list of GSM as an LSF codec is wrong for GSM full-rate (LARs, 36 of 260 bits); GSM-EFR and AMR do use LSFs."),
])
