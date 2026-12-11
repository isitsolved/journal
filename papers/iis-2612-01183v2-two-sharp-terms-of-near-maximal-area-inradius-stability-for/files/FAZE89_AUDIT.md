# Fáze 89 · Nezávislá kontrola ostrého druhého členu

Kontrola vychází z commitu `0b06c37`. Analytické přepočty a nový numerický pokus proběhly v projektu. Externí recenze této verze zatím neproběhla.

**Verdikt.** Ostrý koeficient $B_n$ vychází stejně z druhého odvození a pokrývá i směry libovolně závislé na $D$. Explicitní polynom z Fáze 88 dosahuje ostrého druhého členu. Zkoušené pohyblivé směry neposkytly protipříklad k asymptotickému tvrzení.

## 1. Přepočet mimo důkaz Fáze 89

**Plocha.** Místo inverzní Laurentovy řady jsem vzal přímo polární rovnici. Pro $a=t b$, $Q(b)=1$, definujme $S=\sum b_ke^{-ik\theta}$, $T=\sum k b_ke^{-ik\theta}$, $V=\sum k^2 b_ke^{-ik\theta}$. Položme $F=\Re S$, $G=\Re T$, $W=\Re V$, $A=\Re S^2$ a $B=\Re ST$. Při $r=e^s$ je rovnice do třetího stupně

$$
0=ns+tF-tsG+\frac{ts^2}2W-\frac{t^2}2 A+t^2s B+\frac{t^3}3\Re S^3+O_n(t^4).
$$

Po vložení řešení do průměru $e^{2s}$ má kubický koeficient deficitu dva příspěvky

$$
\frac{\langle 2FG^2+F^2W-4F^2G+\tfrac43 F^3\rangle}{n^3}
+
\frac{\langle -AG-2FB+2FA\rangle}{n^2}.
$$

Pro uspořádanou trojici indexů $i+j=k$ dávají průměry váhy $(k-1)^2$ a $-(k-1)$. Tím znovu vyjde původní váha $-(k-1)(n+1-k)/n^3$ u $\Re(b_i b_j\bar b_k)$. Rozvoj je rovnoměrný na sféře směrů a zahrnuje komplexní i liché koeficienty.

**Volný střed a pohyblivé směry.** Místo sledování posloupnosti zvolených středů použijeme přesnou dualitu už u konečného deficitu. Z podpůrné funkce $h$ je ztráta inradia maximum $\int(1-h)d\nu$ přes pravděpodobnostní míry s nulovým prvním momentem. Pak přímo zafixujeme $d=\sqrt D$, analyticky invertujeme jednotný převod z $t$ a maximalizujeme na kompaktním součinu sféry směrů a množiny měr. Výraz má jednotný tvar $dL+d^2N+O_n(d^3)$ s oběma funkcemi spojitými. Každý limitní bod maximalizátorů leží na množině maxim $L$. Při odečtení $d\max L$ je odchylka prvního členu nekladná. Druhý člen je proto přesně maximum $N$ na této množině. Obě rovnostní podmínky, Besselova i Cauchyova–Schwarzova, zde fixují směr a míru až na společnou rotaci. Výpočet $N$ na této orbitě vrací $B_n$.

Tento krok zahrnuje nejen libovolně rotující směry, ale i směry, které na měřítku $D^{1/4}$ v normalizovaných koeficientech mění druhý člen, a posouvající či rozdělující se body dotyku.

**Přesný negativní kontrolní případ.** Pro $p(z)=z^2+\varepsilon$ platí po integraci explicitní hranice $D=\varepsilon^2/4+3\varepsilon^4/64+O(\varepsilon^6)$. Z $\rho=\sqrt{1-\varepsilon}$ vyjde
$$1-\rho=\sqrt D+\tfrac12D+\tfrac18D^{3/2}+O(D^2).$$
Přísná horní mez $\sqrt D+\frac12D$ by tedy selhala už u kvadratického polynomu. Kladné překročení odpovídá zbytku v asymptotickém tvrzení.

## 2. Vyhledávání pohyblivých směrů

[Přepočet](../scripts/redteam_audit_phase89_lemniscate.py) používá 216 konfigurací, z toho 196 pohyblivých, pro stupně 3, 4, 5, 8 a 12. Prohledané rodiny mění směr jako $\varepsilon^\alpha$ pro $\alpha\in\{1/4,1/2,3/4,1,3/2\}$ a čtyři hodnoty $\varepsilon$ od $10^{-2}$ do $3\cdot10^{-4}$. Zahrnují liché komplexní posuny, míchané sudé a liché posuny, směr tečný k rotační orbitě a vyvážený přesun mezi sudými koeficienty. Disk má vždy volný střed. Dva lineární programy dávají odhady z vnitřních tětiv a vnějších tečen, s adaptivním zahuštěním poblíž dotyků. Plocha se kontroluje přes Laurentovy koeficienty na 256 a 512 úhlech. Jde o výpočet v běžné plovoucí aritmetice, bez intervalového certifikátu.

U 15 pohyblivých případů první numerický interval pro $(1-\rho-K_n\sqrt D)/D$ zasahoval hodnotu $B_n$. Po zpřesnění zůstaly horní odhady všech 196 pohyblivých případů pod příslušným $B_n$. Nejbližší horní odhad zaostal přibližně o $1{,}10\cdot10^{-5}$ a patřil stupni 5 s nesouměrnou perturbací směru řádu $\varepsilon^{3/2}$ při $\varepsilon=10^{-3}$. Tyto porovnávací výsledky jsou numerické. Horní asymptotickou mez dokazuje kompaktní maximizační argument.

Přímé numerické srovnání obou kubických rozvojů na 20 smíšených komplexních směrech dalo maximální absolutní odchylku $5{,}90\cdot10^{-17}$. Při zdvojení počtu úhlů byl největší relativní rozdíl plošného deficitu $3{,}42\cdot10^{-13}$.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 taskset -c 10-13 nice -n 10 \
  python3 scripts/redteam_audit_phase89_lemniscate.py > /tmp/phase89-audit.json
```

## 3. Priorita a rukopis

Hledal jsem výrazy kolem second-order, near-maximal area, area-deficit, stability a inradius spolu s Goelem a identifikátory příslušných prací. Veřejný index isitsolved pro hledání `second-order lemniscates` nic nevrátil. Dotazy na stabilitu inradia a deficit vracely Goelův záznam a naši v1. V [Goelově závěru](https://arxiv.org/pdf/2612.02528v2#page=12) se otázka o dalším členu výslovně týká režimu $d\ge3$. Pro rovinu je tam otevřena už ostrá vedoucí mez při pevném počtu bodů. Práce [Solynin–Williams](https://doi.org/10.1016/j.jmaa.2009.01.012), [Krishnapur–Lundberg–Ramachandran](https://arxiv.org/abs/2503.18270) a [Geng–Qiu](https://arxiv.org/abs/2609.06461) se vztahují k odlišným extremálním režimům, které už rozlišovala v1. V prohledaných veřejných zdrojích jsem nenašel stejný koeficient $B_n$ ani tvrzení ekvivalentní ostré druhé asymptotice. Výsledek rešerše je omezený na dostupné indexované zdroje.

[Anglická v2](FAZE89_ISITSOLVED_V2_DRAFT.md) je plný rukopis včetně původního prvního členu a nového důkazu ve společném formátu isitsolved. Při podání má pole `revises` hodnotu `iis:2612.01181`. Jako přílohy slouží tento audit, tento kontrolní skript a dva moduly, které importuje, `check_lemniscate_second_order.py` a `redteam_audit_phase88_lemniscate.py`. [Pokyny isitsolved pro revize](https://isitsolved.com/docs/papers)
