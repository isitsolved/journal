# Fáze 96 · Nezávislý audit ostrého devátého členu

Kontrolovaný commit je 1aebaa4. Rešerše proběhla 11. prosince 2026. **Verdikt** – obecný vzorec, čtvrtá korekce i přesná kvartická hodnota a zisk prošly kontrolou. Audit je metodicky nezávislý výpočet v rámci projektu. Externí recenze této fáze dosud neproběhla.

## Samostatný přesný přepočet

Položme $\xi=f(w)/w$, kde $p(f(w))=w^n$ a $\xi\to1$ pro $w\to\infty$. Ověřovač počítá inverzní koeficienty iterací pevného bodu v racionálních řadách
$$\xi\ \leftarrow\ \left(1+\sum_k a_k(s) w^{-k}\xi^{-k}\right)^{-1/n}.$$
Každý $a_k$ začíná řádem $s$, takže každá iterace zvyšuje přesnost nejméně o jeden řád v $s$. Poté se plocha získá z Fourierovy plošné identity. Skript nepřebírá polární ani reziduovou rekurzi či kvartický výpočet z přímého integrandu Fáze 96. Korekce určuje postupně z přesné kvadratické úlohy v každém řádu.

Pro inverzi vytvoří $P=D(s)/s^2$, umocní $P/A$ na devátou, formálním dělením najde převrácenou řadu a z rovnice pro čtverec určí její odmocninu s konstantou 1. Koeficient u $s^8$ po vydělení $9A^4$ dává $N_n/K_n$. Kontrola se shodla v sedmi stupních 2, 3, 4, 5, 6, 8 a 12.

## Pokus o protipříklad v řádu $s^4$

Označme třikrát korigovanou dráhu $x^{(3)}(s)$ a zkusme $x=x^{(3)}(s)+s^4v(s)$ s libovolným omezeným tečným směrem $v(s)$. Skutečné optimum je $x_{\rm opt}(s)=x^{(3)}(s)+s^4v_*+O_n(s^5)$. Tečný gradient $D(s,x)/s^2$ v minimu mizí a jeho Hessova forma na úsečce je $2Q+O_n(s)$. Proto jednotně na omezených množinách směrů platí
$$D(s,x)-D_{\min}(s)=s^{10}\{Q(v(s)-v_*)+O_n(s)\}.$$
Při stejném deficitu je $D=As^2(1+O_n(s))$, kde $A=K_n^{-2}$, a derivace minimálního deficitu je $2As+O_n(s^2)$. Dostáváme
$$\frac{R_n(D)-s}{D^{9/2}}=\frac{Q(v(s)-v_*)}{2A^{11/2}}+O_n(\sqrt D).$$
Odhad nevyužívá derivaci směru a zahrnuje i oscilující korekce. V této třídě má kandidát chybu $o(D^{9/2})$ právě tehdy, když $v(s)\to v_*$. V kvartice má dodatečný posun $x_4\mapsto x_4+\lambda s^4$ od čtvrté opravené dráhy s $x_2=1-x_4$ cenu $4096\lambda^2/(243\sqrt3)$ v devátém koeficientu.

Skript vyzkoušel ve stupních 4 a 6 celkem 24 přesných drah. Ve dvou stupních zkouší čtyři směry pro každý z exponentů $15/4$, $4$ a $17/4$. Po substituci $s=t^4$ vyšly první změny plochy v $t^{38},t^{40},t^{42}$, vždy s kladným koeficientem $Q$ zvoleného směru. První skupina zasahuje před devátým členem, druhá přímo v něm a třetí až po něm.

Globální horní mez pro komplexní a liché směry používá přesnou dvoudotykovou redukci z v8. Po zarovnání skutečných dotyků dává odhad z §10.2 pro odchylku $\eta$ na normalizované koeficientové sféře mezeru $(K_n/2)dQ(\eta)(1+O_n(d+\|\eta\|))$, kde $d=\sqrt D$. Kritická odchylka $\eta=d^4\tilde v(d)$ tak i zde přináší kladnou kvadratickou penalizaci v $D^{9/2}$. Přímé racionální sondy jsou v reálné sudé třídě.

## Stupeň 4

Samostatný výpočet dává $v_{*,4}=-367713/2097152$ a $v_{*,2}=367713/2097152$. Plošný koeficient u $s^{10}$ je na staré dráze $1572158978427/2199023255552$ a na nové $1301733277689/2199023255552$. Rozdíl je $135212850369/1099511627776=4(367713/2097152)^2$. Inverzí obou řad vychází
$$
N_4^{(3)}=\frac{615792918845}{782757789696\sqrt3},\qquad
N_4=\frac{7979933359}{6115295232\sqrt3},\qquad
N_4-N_4^{(3)}=\frac{556431483}{1073741824\sqrt3}.
$$

## Priorita

V kontrolovaných veřejných zdrojích jsem nenašel dříve zveřejněný ostrý koeficient u $D^{9/2}$ pro toto optimum při pevném stupni. Prošel jsem obecný a matematický index i veřejný vyhledávač isitsolved. Cílené dotazy na „ninth lemniscates“, $7979933359$ a $556431483$ v API nevrátily žádný záznam. Tematický dotaz na near-maximal area a inradius vrátil našich osm předchozích verzí. Závěr platí pro dohledané veřejné práce.

Goel pokládá pro rovinu otázku po ostrém vedoucím členu. Krishnapur–Lundberg–Ramachandran dávají obecnou plošně-inradiovou nerovnost, Geng–Qiu studují nejmenší inradius při rostoucím stupni a Solynin–Williams studují poměr plochy ke čtverci inradia. Prioritní tvrzení se týká devátého členu globálního optima v režimu $D\downarrow0$ při pevném stupni a volném středu disku. [Goel, Discussion](https://arxiv.org/pdf/2612.02528v2#page=12) · [Krishnapur–Lundberg–Ramachandran](https://arxiv.org/html/2503.18270v1) · [Geng–Qiu](https://arxiv.org/html/2609.06461v1) · [Solynin–Williams](https://www.academia.edu/31230877/Area_and_the_inradius_of_lemniscates) · [Veřejná v8](https://isitsolved.com/journal/fdaeb509145e)

[Samostatný ověřovací skript](../scripts/redteam_audit_phase96_lemniscate.py) používá pouze standardní knihovnu Pythonu. [Rukopis v9](FAZE96_ISITSOLVED_V9_DRAFT.md) je připravený s polem revises nastaveným na iis:2612.01233, identifikátor konkrétní v8 z veřejného API.
