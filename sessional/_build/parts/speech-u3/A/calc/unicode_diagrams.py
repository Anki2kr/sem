import re, glob
pat = re.compile(r'(<div class="(?:tree|chain|flow|stack|boxes c\d)">)(.*?)(</div></div><figcaption>)', re.S)
M = {
 r'$a_k$': 'aₖ', r'$k_m$': 'kₘ', r'$|k_m| \lt 1$': '|kₘ| < 1', r'$\arcsin k_m$': 'arcsin kₘ',
 r'$g_m$': 'gₘ', r'$\pi$': 'π', r'$a_1 = 0.7321$': 'a₁ = 0.7321', r'$\times$': '×',
 r'$b_i$': 'bᵢ', r'$a_1 \dots a_p$': 'a₁ … aₚ',
 r'$P(z) = A(z) + z^{-(p+1)}A(z^{-1})$': 'P(z) = A(z) + z⁻⁽ᵖ⁺¹⁾A(z⁻¹)',
 r'$Q(z) = A(z) - z^{-(p+1)}A(z^{-1})$': 'Q(z) = A(z) − z⁻⁽ᵖ⁺¹⁾A(z⁻¹)',
 r'$(1+z^{-1})$': '(1+z⁻¹)', r'$(1-z^{-1})$': '(1−z⁻¹)',
 r"$P'$": 'P′', r"$Q'$": 'Q′', r'$P$': 'P', r'$Q$': 'Q', r'$p$': 'p',
 r'$\omega = \arg z$': 'ω = arg z', r'$0 \lt \omega_1 \lt \dots \lt \omega_p \lt \pi$': '0 < ω₁ < … < ωₚ < π',
 r'$f = \dfrac{\omega f_s}{2\pi}$': 'f = ω·f_s / 2π', r'$[g, \pi - g]$': '[g, π − g]', r'$g$': 'g',
}
for f in sorted(glob.glob('0*.html')):
    t = open(f, encoding='utf-8').read()
    n = 0
    def fix(m):
        global n
        body = m.group(2)
        for k in sorted(M, key=len, reverse=True):
            c = body.count(k)
            if c:
                body = body.replace(k, M[k]); n += c
        if '$' in body:
            raise SystemExit(f'leftover $ in {f}: {body[:200]}')
        return m.group(1) + body + m.group(3)
    t2 = pat.sub(fix, t)
    if t2 != t:
        open(f, 'w', encoding='utf-8', newline='').write(t2)
    print(f, 'replacements so far', n)
