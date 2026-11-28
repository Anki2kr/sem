# SEM5 — BCA Semester V notes

Handoff for a future Claude session. Last updated 2026-11-05.

## END-SEM BUILD (2026-11-05) — full syllabus, Units I–IV, 4 subjects: ML, Speech, Java, DAAV (nothing else, no labs, no SE)

Deliverables in `sessional\`: `<key>-full-notes.html` + `<key>-full-revision.html` (key = ml, speech, java, daav),
linked from `index.html` (end-sem section on top, the September sessional cards below). Sessional outputs are
byte-identical to before (checked with git diff after every rebuild) — the same `build.py` makes both.
Final datesheet (Ref COE/Conduct/Final Date-Sheet/Dec-2026/2373, 30-10-2026), all 9:30-12:30: Java BCG-301-V (old BCA-23-301, paper 311501) Tue 8 Dec · DAAV BCD-301-V (old BCA-DS-23-303, 311508) Sat 12 Dec · Speech EEU-322-V/BCG-307-V (old BCA-23-309, 311504) Tue 15 Dec · ML BCG-321-V (old BCA-DS-23-305, 311505) Thu 17 Dec. Paper IDs repeat year to year (Dec 2025 Java was also 311501), so past papers can be found by paper ID / old code.
Exam shape (syllabus PDF): 3 h, 75 marks, Q1 = 10 × 1.5-mark short parts over the whole syllabus, then 4 of 6 × 15.

How it was built (`sessional\_build\`):
- `build.py`: `SUBJECTS[key]["units"]` now has 4 titles for ml/speech/java/daav; `build(key, units)` writes the
  sessional pair for `(1,2)` and the full pair for `(1,2,3,4)`; `frag\java-u2-full.html` (= `backup_pre_scope`, the
  complete Unit II before the 4-question sessional cut) is used instead of `java-u2.html` in the full build only;
  `FULL_MATH={"daav"}` turns KaTeX on for DAAV only in the full build; `US$` → `US&#36;` there.
- `ENDSEM.md` (ML + Speech) and `ENDSEM-JD.md` (Java + DAAV) = writer contracts: scopes per unit/group, notation
  tables, verified fact sheets (codec numbers, Mitchell examples, Java facts, DAS formulas). Each unit was written
  by two Haiku agents (group A = Fig N.1-N.39, B = N.40-N.79) into `parts\<key>-u<N>\<A|B>\NN-slug.html` +
  `short.html` + `long.html`.
- `assemble_endsem.py <key> <N> [--group A|B] [--write]`: checks tags/ids/figure ranges/dangling `Fig` refs
  (REF regex covers Fig/Figs/figure/Figures lists)/emoji/eaten LaTeX backslashes, KaTeX-renders, compiles+runs Java
  programs (`JDK_BIN` env or the scratchpad JDK path in the file), then `--write` renumbers figures in document
  order and writes `frag\<key>-u<N>.html`. Re-run `--write` after any part-file edit; never hand-edit `frag\*-u3/u4`.
- `probe.py --full <key>`: layout probe on the full file. `check_java.py` honours `JDK_BIN`; all 105 Java programs
  (U1-U4) pass. **JDK (since Nov 2026):** `C:\Program Files\Eclipse Adoptium\jdk-21.0.13.10002-hotspot\bin` —
  set `JDK_BIN` to it. The old scratchpad copy was partly wiped by temp cleanup (only javac.exe left); do not use it.
- Review: `CROSSCHECK-ENDSEM.md` contract; Haiku examiner-reviewers wrote `crosscheck\endsem-<key>-u<N>-review.md`
  (agy was out of quota). Every HIGH/MED was fixed by the owning writer agent. Reviewer numbers were re-derived.
- Class notes extracted to `classnotes\<key>-u<N>\<pdf>\text.txt` + `pNN.png` (PyMuPDF; Read cannot open PDFs).
  Speech Unit IV has NO class notes (textbooks + fact sheet). `java\U3_NOTES.pdf` is a duplicate of `u2.pdf`
  (same md5) — Java Unit III was written from textbooks. `ML21.pdf`, `ML24.pdf`, `java\PYQ*.pdf`, `bca_g_25.pdf`,
  `DAAV\BTECHmay25.pdf` are PAST PAPERS, not notes; their in-scope questions are covered by long frames.
- Rules learned: no `$`/KaTeX inside `.n/.tree/.chain` boxes or SVG text (overflows) — plain Unicode there; no
  provenance tags ("textbook", "not in the notes", "fact sheet", first person) in student text; a different sign
  convention (A(z)=1+Σ) or a swapped P/Q name is a "Sign convention" note, never a "Common mistake".
- Class-note mistakes found this round (all in the files as Common-mistake notes): ML K-means scan prints wrong
  centres (2.00,1.33)/(3.67,3.67)/(4.00,4.50)/(2.00,4.75) — correct (2.00,1.75)/(4.50,4.00); MF practice Q4 key
  8/3 → 8; bagging "without replacement" → with; RF "mean of accuracies"/"not for regression" wrong; soft-vote
  36.6% → 36.7%; DAAV lift 0.6/0.64 = 0.94 not 0.9, Computer⇒Anti-virus confidence read backwards; Speech LSF
  P(z) exponent must be p+1 not p; GSM full-rate quantizes LARs not LSFs; Java I/O tree: Data* and Buffered* are
  siblings under Filter*; MapReduce tasks are rerun, not checkpointed.

## PREDICTED v2 (2026-11-17) — `<key>-predicted.html`, 16 Qs each, from real PYQs
Evidence ledger + scopes in `_build\PREDICT.md` (v2 section); papers in each subject's `pyq\` (JC Bose DSpace scrape).
Writers: agy (ml/speech/daav, `tmp\agy-chain.sh <key>`, rules `PREDICT-AGY.md`) and Haiku (java) write
`parts-pred\<key>\A.html|B.html`; `check_pred.py <key> <A|B>` checks; `build.py` merges into `frag\<key>-pred.html`.
Verified: all 8 parts check clean, java-pred 24 programs FAILS 0, `probe.py --pred` 0 issues (Speech only the old
Fig 1.7), numericals re-computed (PCA, spam 0.923, ML/DAAV K-means, Apriori, Levinson). Open: "RPL algorithm"
(both Dec 2025 ML papers) unidentified, student asks teacher; when new papers arrive, add to the v2 ledger, rerun writers.

## PYQ sweep + prediction v3 (2026-11-28)
- DSpace (`dspace-jcboseust.refread.com`, PYQ → BCA → 5th Semester, handle 284) read in full 2021–2025: every
  Java/ML/Speech paper was already in hand; **no BCD-301-V (DAAV) paper exists**; Speech has only Dec 2025.
  PYQFort = B.Tech only. Added as RELATED (in-syllabus questions only): DAAV ← MCA Big Data (5493, 4211),
  B.Tech Big Data Fundamentals PCC-DS-603 (4422, 2957); Speech Unit II ← Analog & Digital Communication EC401
  (4445, 3203, 2309), Principles of Communication EEN-401 (4481, 3202), Analog Communication ECU-205-V (5585),
  M.Tech Advanced DSP MEC-202 (4398, 2994). Speech & NLP (PEC-CS-D-701) is a different subject — not used.
- Official scheme (BCA-DS 2023, as on 16.06.2026): Part B = "one and half questions from each Unit". Every
  predicted paper now carries a "Why this shape" note; Java paper rebalanced to 15/30/30/15 by unit.
- Hooks rewritten with real paper + question numbers (DAAV, ML all 16; Java Q11/Q13 → Very likely; Speech
  Q13/Q14/Q16). Speech Q6 gained 2 PCM numericals, Q14 gained delta modulation / ADM / granular + slope
  overload (Likely). `md/pyq.md` = 27 papers. `.ans` CSS was `inline-flex` (split maths into columns) → `inline-block`.
- `to_md.py` now writes `md/<key>-u3u4.md` (the 11-18 hand-made copies had mojibake + BOM, and llms.txt
  wrongly said end-sem = Units III–IV only; end-sem is I–IV). `sitemap.xml` lists 46 URLs; robots points at it.
- Backups go inside this project (`_build/tmp/`), never `~/.agents/_backup/` (owner, 2026-11-28).

## Final site + Markdown copies (2026-11-17)
`sessional\index.html` is the landing page (how-to-use steps, exam countdown, 4 end-sem cards, September archive collapsed).
`python _build\to_md.py [key ...]` (stdlib only) writes `sessional\md\<key>-<predicted|full-revision|full-notes>.md`
(math as `$..$`, code fenced, figures as caption + label list); re-run after every `build.py` run, never hand-edit.
`.github\workflows\pages.yml` publishes `sessional\*.html` + `md\` to GitHub Pages on push to main (not pushed by Claude).

## What this is (September sessional)

Offline HTML study files for the student's **1st sessional exam (Unit I + Unit II only)**, section **BCA 5th (DS)**.
The student must be able to **redraw every diagram by hand**. Content comes from the syllabus plus the student's own
class-notes PDFs in this folder.

**Exam timetable (from the official datesheet; each paper 1.5 h):**

| Date | Shift | Subject | Code |
|---|---|---|---|
| Tue 22 Sep 2026 | 9:30–11:00 AM | Machine Learning-1 | BCG-321-V |
| Tue 22 Sep 2026 | 2:00–3:30 PM | Software Engineering | **CEU-314-V** (not BCG-303-V, which the notes wrongly used until 2026-09-18) |
| Thu 24 Sep 2026 | 9:30–11:00 AM | Data Acquisition, Analysis & Visualization | BCD-301-V |
| Thu 24 Sep 2026 | 2:00–3:30 PM | Java Programming | BCG-301-V |
| Sat 26 Sep 2026 | 9:30–11:00 AM | Speech and Audio Processing | BCG-307-V |

Section G writes Analysis of Design and Algorithms (BCG-305-V) in the DAAV slot. The student is DS — they gave
Big-Data important questions and DAAV class notes.

**Deliverables — `SEM5\sessional\`** (open `index.html`: it lists the papers in exam order with all three links):
- `<key>-important.html` — **Important Qs**. Every important/probable question written as a full 8-mark exam
  answer (definition, a diagram reused from the fragment by its real Fig number, points, table/numerical where it
  fits, an "if it comes as 4 marks" trim note) plus a 20-25-pair 1-mark bank. Built from `frag\<key>-imp.html` by
  `build.py::build_imp()` — same shell/CSS/KaTeX as the full notes. **Read this first**, it is the highest-yield file.
- `<key>-revision.html` — **Quick revision**. Generated from the same fragments: per topic it keeps the
  definition, figures, difference tables, mnemonics, common-mistake notes and quick-recall line; the short-answer,
  long-frame, important-question and Java ready-answer sections stay whole.
- `<key>-sessional-u1-u2.html` — **Full notes**: every explanation, worked example and program.
- key = `ml`, `se`, `daav`, `java`, `speech`. Keep every file in that folder; the links are relative.

## Important-question files — built, cross-checked, DONE (2026-09-18)

Contract: `_build\IMPNOTES.md`. Each `frag\<key>-imp.html` is a NEW composition (no research) built only from
the already-verified `frag\<key>-u1/u2.html` — every fact/number/figure it uses must already exist there.
- **ML** (13 Qs, student's own teacher list, order preserved) and **DAAV** (13 Qs, teacher list) used a
  teacher-supplied important-question list verbatim.
- **Java** (13 Qs: 8 covering Unit I in full + the 5 Unit-II teacher topics, one split into (a)/(b)) and **SE**
  (12 Qs) and **Speech** (12 Qs) had no teacher list, so questions were derived from the fragments' own
  long-answer frames to cover the whole syllabus (SE, Speech) or the scoped Unit II (Java).
- **Cross-checked by agy and opencode CLIs** (read-only, `_build\CROSSCHECK.md`, one subject each) against the
  source fragments: ML and Java (agy), DAAV/SE/Speech (opencode). **4 of 5: NO PROBLEMS FOUND.** SE's one flag
  ("No feedback to the feasibility study" claimed unsourced) was a false positive — verified present verbatim in
  `se-u1.html`; no fix needed. One real gap the process itself caught: Java's iq10 cited "Fig 2.2" without
  including that figure in the file — fixed by copying it in from `java-u2.html` (all other figures in all 5
  important files were double-checked with a dangling-reference scan afterward — 0 remaining).
- Java's iq10 fix aside, **0 factual defects found across 5 files, 63 questions, ~90 figures.**

## Build system — `SEM5\sessional\_build\`

It was copied out of a session scratchpad (a temp folder) so it would survive. **Never hand-edit the output
files; edit a fragment and rebuild.**

```
_build\build.py          python _build\build.py [key ...]  -> writes BOTH <key>-sessional-u1-u2.html and <key>-revision.html
                         SUBJECTS config at the top: title, code, exam slot, units, syllabus keyword lists (soft check)
                         revision() = the filter that makes the Quick revision file (KEEP_WHOLE / KEEP_BLOCKS)
_build\frag\             THE SOURCE: java-u1/u2, daav-u1/u2, ml-u1/u2, se-u1/u2, speech-u1/u2
_build\frag_parked\      Java Unit II sections taken OUT of scope (see Rules #3) — kept, not built
_build\CONTRACT.md       how a fragment is written (markup, diagram rules, Java program rules, accuracy rules)
_build\LATEX.md          maths conventions, in the notation from the student's own older notes (ML + Speech)
_build\*NOTES.md         class-notes alignment contracts per subject (Speech, ML, Java, DAAV) — all DONE
_build\backup_pre_*\     revert points (pre_latex, pre_notes, pre_jd = before Java/DAAV class notes,
                         pre_final = before the last merges, pre_scope = Java U2 before the scope cut)
```

**Checkers — run them; each one has caught real defects:**
- `check_java.py` — compiles and RUNS every `<pre class="code" data-file>` and diffs against the pasted output.
- `check_merge.py <GROUP...> --frag=<fragment> [--write]` — merges agent output from `tmp\merge\<GROUP>\`, checks
  tags, figure ranges, duplicate figures, lost numbers; `--write` renumbers figures / headings / Q-numbers.
- `remap_figs.py <GROUP> <fragment> [--write]` — repairs an agent folder whose copied sections carry stale figure
  numbers, matching each pre-existing figure by its caption text.
- `probe.py [key ...]` — headless-Chrome layout probe (text overlap, clipped SVG labels, overflow at 390 px).
- `check_numbers.py`, `check_math.py`, `render_math.mjs` (build-time KaTeX, ML + Speech only).
- `check_java.py` needs a JDK 17+; the one used lived in the session scratchpad (`jdk-21.0.12.1+1`). Point `BIN`
  at the top of the script at whatever JDK exists.

## Rules the student set (do not re-litigate)

1. Unit I and Unit II only.
2. **Nothing out of syllabus.** Class-notes material beyond the syllabus is skipped, not added.
   Java excluded: Scanner, String class, garbage collection / `finalize()`, `Object` class, Console class.
   DAAV excluded: DevOps-vs-DataOps team tables, vendor catalogues, data-science job roles, "evolution of data
   science" history, course advertising.
3. **Java Unit II = ONLY these four questions** (student, 2026-09-18: "java ke unit mai bs yhi topics and unit 1 full"):
   (1) method overloading vs overriding with example, (2) abstract class and interface, (3) short notes on array of
   objects and on class & objects, (4) packages. Unit II therefore has: classes & objects, array of objects, methods
   & overloading, polymorphism, static vs dynamic binding, abstract class, interface (with the multiple-inheritance
   and diamond figures moved into it), packages, ready answers, and short/long answers filtered to those topics.
   Constructors, static, inheritance types, access modifiers, super, final, containership, scope, objects as
   arguments are in `frag_parked\java-u2-parked.html`. **Java Unit I stays complete.**
4. The student's important-topic lists decide depth (`JAVANOTES.md`, `DAAVNOTES.md`, the ML list in `MLNOTES.md`).
5. Diagrams must be hand-drawable (≤10 boxes, short labels, CSS primitives or simple inline SVG, no images).
6. Java code is easy and real: every program compiled and run, the pasted output is the real output.
7. Maths in LaTeX in the easy form the student already learned (ML + Speech).
8. Never delete fragment content silently — out-of-scope material is parked, not destroyed.
9. Never invent a statistic, source or company fact; unverifiable numbers from notes are dropped or attributed.
10. **Mobile is the primary reading surface** (student, 2026-09-22: "priority mobile view"). Below 640px the shell
    drops the card-in-card boxing — `.topic`, `figure`, `.def`/`.mn`/`.note`/`.recall`/`.ex`/`.hook`/`.draw` become
    flat blocks with a coloured left bar — SVG figures keep natural size and pan inside `.canvas` (shrinking them
    to fit dropped labels to 5-7px), and `.chain` pipelines stack vertically. Reference format the student approved:
    plain text, bold lead-in per point, generous spacing, no nested boxes.
11. **Points > paragraphs, in the `-imp` files too** (vault house rule; student, 2026-09-22: "isme points hona
    chahiye tha"). A bullet that packs 3+ bold sub-items into one sentence must become a nested `<ul>`/`<ol>`.
    The `-imp` fragments are the repeat offenders — they were composed by compressing the unit fragments, which
    already nest correctly. A multi-stage process written inline as `a → b → c → d` is the same defect: make it a
    numbered sub-list (keep `→` only for type promotions, menu paths, "implies", and "Draw Fig N (...)" frames).

## Status (2026-09-18) — everything built and verified

| Subject | Full notes | Quick revision | Class notes aligned |
|---|---|---|---|
| ML | 53 figures, 22.4k words | ~16k words* | yes, U1 + U2 |
| SE | 36 figures, 12.5k words | ~7.8k words | n/a (no class notes, no important list) |
| DAAV | 57 figures, 23k words | ~12.5k words | yes, U1 + U2 |
| Java | 51 figures, 18.4k words, 46 programs (23 + 23) | ~9.4k words | yes, U1 + U2 (U2 scoped to the 4 questions) |
| Speech | 36 figures, 18k words | ~16k words* | yes, U1 + U2 |

\* ML/Speech word counts are inflated by KaTeX's hidden MathML copy of every formula.

Verified on the final build: `check_java.py` FAILS: 0; no duplicate program class names; no dangling figure
references; no duplicate ids or dead anchors (full and revision files); no control characters; layout probe 0
issues on Java and DAAV (ML and Speech were 0 earlier and have not changed since).

Open, low priority: the "Important questions" index sections in `daav-u1`/`daav-u2` use literal heading numbers as
link text ("→ 1.1, 1.2"); the anchors are right, only the text can drift after a renumber.

## Gotchas

- **The Read tool cannot render PDF pages on this machine (`pdftoppm`/poppler missing).** The Java notes are scanned
  handwriting, so render pages to PNG with PyMuPDF from the DSA-Tracker venv and read the PNGs:
  `import pymupdf; doc=pymupdf.open(pdf); [pg.get_pixmap(dpi=150).save(f"p{i:02d}.png") for i,pg in enumerate(doc,1)]`.
  The DAAV PDFs have selectable text.
- **Never merge a fragment while another agent that owns a section of the same fragment is still running.**
  `--write` renumbers all figures and the survivors' copied sections go stale (this happened once; `remap_figs.py`
  exists because of it). Wait for every group on that fragment and merge them in one `check_merge.py A B --write`.
- Fragments may be CRLF. Normalise on read and write back in the same style, or exact-match edits silently miss.
- Writing a literal backslash-u escape through the Write tool once produced a NUL byte; use `&#92;u0000` entities.
- ML and Speech outputs are ~2 MB because the KaTeX fonts are inlined — deliberate, it keeps them offline.
- The student's machine is shut down often. Anything living only in a session scratchpad is lost.
- **The mobile `@media (max-width:640px)` block must stay at the END of the CSS string in `build.py`.** It was
  written before the base rules once and `svg.sv{max-width:100%}` (later in source, equal specificity) silently
  overrode the mobile `max-width:none`, so the diagram fix appeared to do nothing. Same trap for any rule the
  media query overrides.
- **The favicon is emitted by `build.py`** (🎓 inline-SVG data URI in the `<head>`). Before 2026-09-22 it existed
  only in the committed HTML outputs and not in the builder, so a plain rebuild silently stripped it from all 15
  files. If a shipped file has something the builder does not produce, the next rebuild deletes it — diff a built
  file against git after changing the shell.
- **Headless Chrome on Windows clamps the viewport to ~504 CSS px**, so `--window-size=390` renders at 504 and just
  crops the screenshot (looks like "text cut off on the right" and hides real ≤390 behaviour). For mobile QA use the
  Playwright MCP (`browser_resize` 390×844) and serve the folder over `python -m http.server` — Playwright blocks `file:`.

## Mistakes found in the student's class notes (verified; the corrections are in the files as "Common mistake" notes)

**Speech:** Frame A σₑ² of 4.455 is wrong (correct 2.97, prediction gain 6.06 dB); Frame B is internally
inconsistent (replaced with a self-computed frame); pitch lag "20–200 ms" should be ~2.5–20 ms; Levinson E₂ = 6.375.
**ML:** the T/P/E learning-problem example is Samuel's **checkers** program, not chess.
**Java:** `"Madhu".substring(2,4)` is `dh`; `endsWith` takes a suffix; MaxNumber does not compile (`MaxFunction`
vs `maxFunction`, `man` vs `max`); one public class per **source file**, not per package; `private` methods also
cannot be overridden and a same-signature static method **hides**; `jdb` is the debugger, not the program runner;
the final-variable example assigns `Speedlimit` while declaring `speedLimit` (fails on the name, not on `final`; that section is now parked).
**DAAV:** "Scala and Hadoop are big data frameworks" — Scala is a language; the framework is **Apache Spark**; the
five-P's diagram in `data science unit 2[1].pdf` is a Scrum team diagram that contradicts the same PDF's text.
