import pathlib
root = pathlib.Path(r"C:/Users/ankit/OneDrive/Desktop/SEM5/sessional/_build/tmp/endsem/speech-u3/A")
R = [
 ("(fact sheet, Paliwal and Atal, 1993)", "(Paliwal and Atal, 1993)"),
 ("well below the 1 dB average in the fact sheet", "well below the 1 dB average needed for transparent quantization (Paliwal and Atal)"),
 ("are not in our fact sheet, so", "are not reproduced here, so"),
 ("comes from the fact sheet, not from the notes", "comes from the standard textbook form, not from the notes"),
 ("The fact sheet's rule $\text{SQNR} \approx 6.02B + 1.76$ dB states", "The rule $\text{SQNR} \approx 6.02B + 1.76$ dB from Unit II states"),
 ("(fact sheet numbers)", "(standard LPC-10 numbers)"),
 ("per the fact sheet.", "as a published method."),
 ("(fact sheet)", ""),
 ("(Kabal and Ramachandran, 1986, fact sheet)", "(Kabal and Ramachandran, 1986)"),
 ("(fact sheet).", "."),
 ("as given in the fact sheet", "as published"),
 ("transparent (fact sheet)?", "transparent?"),
 ("(fact sheet, Paliwal", "(Paliwal"),
]
for f in root.glob("*.html"):
    t = f.read_text(encoding="utf-8")
    o = t
    for a, b in R:
        t = t.replace(a, b)
    if t != o:
        f.write_text(t, encoding="utf-8", newline="")
        print("fixed", f.name)
