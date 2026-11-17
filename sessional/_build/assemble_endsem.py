"""End-semester Units III/IV: assemble writer-agent part folders into one fragment.

Parts live in parts/<key>-u<N>/<G>/ (G = A or B):
  NN-<slug>.html  one complete <section class="topic" id="uN-slug">...</section> (NN orders topics across groups)
  short.html      <dt>question</dt><dd>answer</dd> pairs (no numbers; numbered here)
  long.html       <h4>question</h4><ol>...</ol> frames (no Q numbers; numbered here)
Provisional figure numbers: group A uses Fig N.1-N.39, group B Fig N.40-N.79; --write renumbers in document order.

Usage:
  python assemble_endsem.py <key> <N> [--group A|B]   check only (writes nothing in frag/)
  python assemble_endsem.py <key> <N> --write         check, renumber figures, write frag/<key>-u<N>.html
Exit 1 on any HARD problem."""
import os, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from build import Balance, ROMAN, SUBJECTS, text_of  # noqa: E402  (build.py runs nothing on import)

SUB = {
    ("ml", 3): "Clustering with K-means and kernel K-means, dimensionality reduction with PCA and kernel PCA, "
               "matrix factorization and completion for recommender systems, and ensemble methods: voting, bagging, "
               "boosting and random forests.",
    ("ml", 4): "Why machine learning must scale and how (faster algorithms, parallel and distributed training), "
               "Bayesian learning and inference (Bayes theorem, MAP, naive Bayes, belief networks, EM), and recent "
               "trends in learning and classification methods.",
    ("speech", 3): "How LPC coefficients become bits: spectral distortion, reflection coefficients and log area "
                   "ratios, bit allocation, line spectral frequencies (conversion and quantization); then the LPC "
                   "coder itself: production model, encoder/decoder structure, voicing detection and limitations.",
    ("speech", 4): "CELP, the analysis-by-synthesis coder behind modern speech standards: model, encoder and decoder, "
                   "codebook search (state-save, zero-input zero-state), adaptive codebook, low-delay and algebraic "
                   "CELP, and the ITU-T G.726, G.728 and G.729 standards.",
    ("java", 3): "Exception handling (try, catch, finally, throw, throws, multiple catch, exception classes, user-defined "
                 "exceptions) and multithreading (processes and threads, thread life cycle, creating threads, priority, "
                 "synchronization and the producer-consumer problem).",
    ("java", 4): "Java I/O: streams and stream classes, the predefined streams, reading from and writing to the console, "
                 "reading and writing files, and object serialization.",
    ("daav", 3): "Real-time data acquisition: transducers, instrumentation systems, the data acquisition system (DAS) block "
                 "by block, signal conditioners (DA, IA), ADC, sample and hold, pressure and temperature DAS designs, and "
                 "the data logger.",
    ("daav", 4): "Data analysis techniques (classification, regression, clustering, association analysis, graph analysis) "
                 "and how MapReduce runs them: workflows, the anatomy of a job run, and classic MapReduce.",
}
JDK_BIN = (r"C:\Users\ankit\AppData\Local\Temp\claude\e42864bb4af34f1d\bc58aadb-6b23-47d4-a9f3-65e2388c01fb"
           r"\scratchpad\jdk\jdk-21.0.13+9\bin")
# a figure reference: "Fig 3.4", "Fig. 3.4", "Figs 3.4 and 3.5", "figure 3.4", "Figures 3.4, 3.5 to 3.7"
REF = re.compile(r"([Ff]ig(?:ure)?s?\.?\s*)(\d+\.\d+(?:\s*(?:,|and|&amp;|or|to|-|–)\s*\d+\.\d+)*)")
NUM = re.compile(r"\d+\.\d+")
META = re.compile(r"fact[ -]sheet|fact list|coordinator'?s? (?:note|says|asked|addition|fix)|ENDSEM|not in the (?:class )?notes|"
                  r"\(textbook\)|standard textbook|\bI (?:checked|used|did|have|could|chose|left|read)\b|"
                  r"\bmy (?:own|arithmetic|inference)\b|writer'?s? note", re.I)  # "Oozie coordinator", "I am alive" are content
FIG_RANGE = {"A": range(1, 40), "B": range(40, 80)}
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-⛿✀-✌✎-➿]")


def main():
    args = sys.argv[1:]
    key, n = args[0], int(args[1])
    write = "--write" in args
    groups = [args[args.index("--group") + 1]] if "--group" in args else ["A", "B"]
    root = HERE / "parts" / f"{key}-u{n}"
    hard, soft = [], []
    topics, shorts, longs = [], [], []
    for g in groups:
        d = root / g
        if not d.exists():
            soft.append(f"group {g}: folder {d} missing")
            continue
        for f in sorted(d.glob("[0-9][0-9]-*.html")):
            topics.append((f.name, g, f))
        for name, bucket in (("short.html", shorts), ("long.html", longs)):
            if (d / name).exists():
                bucket.append((g, d / name))
            else:
                soft.append(f"group {g}: {name} missing")
    topics.sort()

    texts = []
    for name, g, f in topics:
        s = read(f, hard)
        rel = f"{g}/{name}"
        secs = re.findall(r'<section class="topic" id="([^"]+)">', s)
        if len(secs) != 1:
            hard.append(f"{rel}: needs exactly one <section class=\"topic\" id=...>, found {len(secs)}")
        elif not secs[0].startswith(f"u{n}-"):
            hard.append(f"{rel}: section id {secs[0]!r} must start with u{n}-")
        h3 = re.search(r"<h3>(.*?)</h3>", s, flags=re.S)
        if not h3 or not h3.group(1).startswith(f"{n}."):
            hard.append(f"{rel}: first <h3> must start with '{n}.'")
        nfig = s.count('<figure class="fig"')
        if nfig == 0:
            soft.append(f"{rel}: no figure (every topic needs at least one)")
        if s.count('<p class="draw">') < nfig:
            soft.append(f"{rel}: {nfig} figures but only {s.count('<p class=\"draw\">')} 'Draw it' lines")
        for num in re.findall(r"<figcaption><b>Fig\.?\s*(\d+)\.(\d+)</b>", s):
            if int(num[0]) != n or int(num[1]) not in FIG_RANGE[g]:
                hard.append(f"{rel}: Fig {num[0]}.{num[1]} outside group {g} range "
                            f"{n}.{FIG_RANGE[g].start}-{n}.{FIG_RANGE[g].stop - 1}")
        for tag in ("<style", "<script", " style=", "<img"):
            if tag in s:
                hard.append(f"{rel}: forbidden {tag.strip()}")
        # writer-process text leaking into student text (every Haiku writer did this at least once)
        if (m := META.search(text_of(s))):
            hard.append(f"{rel}: process text in student notes: {m.group()!r} (state the fact plainly)")
        texts.append(s.strip())

    short_html = []
    for g, f in shorts:
        s = read(f, hard)
        if "<section" in s or "<dl" in s:
            hard.append(f"{g}/short.html: only <dt>/<dd> pairs, no <section>/<dl> wrapper")
        short_html.append(s.strip())
    long_html = []
    for g, f in longs:
        s = read(f, hard)
        if "<section" in s:
            hard.append(f"{g}/long.html: only <h4>/<ol> frames, no <section> wrapper")
        long_html.append(s.strip())

    k = len(topics)
    i = iter(range(1, 999))
    short_all = re.sub(r"<dt>\s*(?:\d+\.\s*)?", lambda m: f"<dt>{next(i)}. ", "\n".join(short_html))
    j = iter(range(1, 999))
    long_all = re.sub(r"<h4>\s*(?:Q\d+\.\s*)?", lambda m: f"<h4>Q{next(j)}. ", "\n\n".join(long_html))
    title = SUBJECTS[key]["units"][n - 1]
    frag = (f'<section class="unit" id="u{n}">\n<h2><span class="uno">Unit {ROMAN[n - 1]}</span>{title}</h2>\n'
            f'<p class="unit-sub">{SUB[(key, n)]}</p>\n\n' + "\n\n".join(texts) +
            f'\n\n<section class="topic" id="u{n}-short">\n<h3>{n}.{k + 1} Short answers (1.5 marks)</h3>\n'
            f'<dl class="sa">\n{short_all}\n</dl>\n<a class="top" href="#top">↑ top</a></section>\n\n'
            f'<section class="topic" id="u{n}-long">\n<h3>{n}.{k + 2} Long-answer frames (15 marks)</h3>\n\n'
            f'{long_all}\n<a class="top" href="#top">↑ top</a></section>\n</section>\n')

    p = Balance(); p.feed(frag); p.close()
    hard += [f"tags: {e}" for e in p.errors[:10]]
    if p.stack:
        hard.append(f"tags: unclosed {[t for t, _ in p.stack[:6]]}")
    hard += [f"duplicate id {x}" for x in sorted({x for x in p.ids if p.ids.count(x) > 1})]
    for a in set(re.findall(r'href="#([^"]+)"', frag)):
        if a not in p.ids and a != "top" and not re.match(r"u[12]-", a):
            hard.append(f"dead anchor #{a}")
    if re.search(r"[─-╿]", frag):
        hard.append("box-drawing characters (ASCII art banned)")
    if (m := EMOJI.search(frag)):
        hard.append(f"emoji {m.group()!r} (only ✍ and ↑ allowed)")
    nfig, ncap = frag.count('<figure class="fig"'), frag.count("<figcaption")
    if nfig != ncap:
        hard.append(f"figures {nfig} != figcaptions {ncap}")
    caps = re.findall(r"<figcaption><b>Fig\.?\s*(\d+\.\d+)</b>", frag)
    if len(caps) != ncap:
        hard.append(f"{ncap - len(caps)} figcaption(s) not starting with <b>Fig {n}.k</b>")
    hard += [f"duplicate figure number {c}" for c in sorted({c for c in caps if caps.count(c) > 1})]
    def unit_file(u):
        f = HERE / "frag" / f"{key}-u{u}-full.html"
        return f if f.exists() else HERE / "frag" / f"{key}-u{u}.html"
    other = {u: set(re.findall(r"<figcaption><b>Fig\.?\s*(\d+\.\d+)</b>", unit_file(u).read_text(encoding="utf-8")))
             for u in (1, 2)}
    for ref in sorted({n for m in REF.finditer(frag) for n in NUM.findall(m.group(2))}):
        u = int(ref.split(".")[0])
        if (u == n and ref not in caps) or (u in other and ref not in other[u]) or u not in (1, 2, n):
            hard.append(f"reference to Fig {ref} but no such figure")

    # maths (KaTeX, throwOnError) on the assembled text
    tmp_in = root / f"check-{os.getpid()}.html"
    tmp_out = root / f"check-{os.getpid()}-out.html"
    root.mkdir(parents=True, exist_ok=True)
    tmp_in.write_text(frag, encoding="utf-8")
    r = subprocess.run(["node", str(HERE / "render_math.mjs"), str(tmp_in), str(tmp_out)], capture_output=True,
                       text=True, encoding="utf-8")
    if r.returncode:
        hard.append("math: " + " | ".join(l for l in r.stderr.splitlines()
                                          if "KaTeX" in l or "source:" in l or "unpaired" in l)[:600])
    for t in (tmp_in, tmp_out):
        t.unlink(missing_ok=True)

    if key == "java":
        if "$" in re.sub(r"<(pre|code)\b.*?</\1>", " ", frag, flags=re.S):
            hard.append("a $ outside code: Java notes use no LaTeX (write formulas as plain text)")
        files = [str(f) for _, _, f in topics]
        if files:
            env = dict(os.environ, JDK_BIN=os.environ.get("JDK_BIN") or JDK_BIN)
            r = subprocess.run([sys.executable, str(HERE / "check_java.py"), *files], capture_output=True, text=True,
                               encoding="utf-8", env=env)
            hard += [f"java: {l.strip()}" for l in r.stdout.splitlines()
                     if any(w in l for w in ("COMPILE FAIL", "MISMATCH", "TIMEOUT", "NO OUTPUT"))]
            if r.returncode and not any(h.startswith("java:") for h in hard):
                hard.append("java: check_java.py failed: " + (r.stdout + r.stderr).strip()[-300:])
            print("  java:", (r.stdout.strip().splitlines() or ["?"])[-1])
    txt = text_of("\n".join(texts + [short_all, long_all])).lower()  # agent text only, not the unit-sub line
    missing = [w for w in SUBJECTS[key]["kw"][n - 1] if w.lower() not in txt]
    if missing and groups == ["A", "B"]:
        soft.append(f"syllabus keywords not found: {missing}")

    if write and not hard:
        mapping = {c: f"{n}.{idx}" for idx, c in enumerate([c for c in caps if c.startswith(f"{n}.")], 1)}
        frag = REF.sub(lambda m: m.group(1) + NUM.sub(lambda k: mapping.get(k.group(), k.group()), m.group(2)), frag)
        (HERE / "frag" / f"{key}-u{n}.html").write_bytes(frag.encode("utf-8"))
        print(f"WROTE frag/{key}-u{n}.html")
    print(f"== {key} unit {n} groups={''.join(groups)}: topics={k} figures={nfig} "
          f"short={short_all.count('<dt>')} long={long_all.count('<h4>')} words={len(txt.split())}")
    for h in hard:
        print("  HARD:", h)
    for w in soft:
        print("  soft:", w)
    sys.exit(1 if hard else 0)


def read(f, hard):
    raw = f.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        hard.append(f"{f.parent.name}/{f.name}: BOM")
    if re.search(rb"[\x00-\x08\x0b\x0c\x0e-\x1f]", raw):
        hard.append(f"{f.parent.name}/{f.name}: control character (a backslash got eaten?)")
    s = raw.decode("utf-8", errors="replace").replace("\r\n", "\n")
    # LaTeX commands whose backslash became a JSON escape: \theta -> TAB+heta, \rho -> CR+ho, \neq -> LF+eq
    if re.search(r"\t(heta|imes|ext|au|ilde|riangle|op|frac)|\r", s):
        hard.append(f"{f.parent.name}/{f.name}: TAB/CR inside text (eaten \\t or \\r of a LaTeX command?)")
    for blk in re.findall(r"\$\$(.*?)\$\$", s, flags=re.S):
        if re.search(r"\n\s*(eq|abla|ot|ewline|exists|eg)\b", blk):
            hard.append(f"{f.parent.name}/{f.name}: display maths line starts with eq/abla/ot (eaten \\n?)")
    return s


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
