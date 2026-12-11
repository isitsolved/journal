# Fáze 94 · Nezávislý audit ostrého sedmého členu

Kontrolovaný commit je 0cb852a. Rešerše proběhla 11. prosince 2026. **Verdikt** – obecný vzorec, třetí korekce i přesná kvartická hodnota a zisk prošly kontrolou. Audit je nezávislý výpočetní metodou v rámci projektu. Externí recenze této fáze dosud neproběhla.

## Samostatný přesný přepočet

Zaveďme $\xi=f(w)/w$ a $u=w^{-1}$, kde $p(f(w))=w^n$ a $f(w)/w\to1$. Skript řeší formální rovnici
$$\xi^n+\sum_k a_k(s)u^k\xi^{n-k}=1$$
Newtonovou iterací v racionálních řadách. Derivace podle $\xi$ má na začátku nenulovou konstantu $n$ a každý krok zdvojnásobí řád vymizení rezidua. Z Fourierových módů $\xi$ se deficit určí Greenovou plošnou identitou. Samostatný skript nemá importy z projektu a nevyužívá polární, reziduovou ani kvartickou odmocninovou rekurzi Fáze 94. Všechny tři korekce znovu určuje z kvadratických úloh na simplexu. Inverzi provádí samostatnou formální iterací
$$s\ \leftarrow\ t\left(\frac{D(s)}{A s^2}\right)^{-1/2},\qquad t=\sqrt{D/A}.$$
Každý krok přidá jeden správný koeficient. Tato metoda potvrdila $Z_n/K_n$ ve stupních 2, 3, 4, 5, 6, 8 a 12.

V analytickém odvození jsem zvlášť ověřil, že tečný gradient $D(s,x)/s^2$ na kvadratické dráze je $O_n(s^3)$. Součin s posunem řádu $s^3$ proto vstupuje do deficitu poprvé v $s^8$. Tečná Hessova forma má v limitě hodnotu $2Q$. Přesný koeficient $[s^8]D$ je tedy kvadratická funkce třetí korekce a její minimum je jednoznačné. Po přidání této korekce je vzdálenost od přesného minima $O_n(s^4)$, což dává deficitní mezeru $O_n(s^{10})$.

## Pokus o protipříklad v řádu $s^3$

Označme kvadratickou dráhu z Fáze 92 $x_{\rm tr}(s)$ a zkusme libovolný omezený tečný posun $x(s)=x_{\rm tr}(s)+s^3v(s)$. Skutečné optimum je $x_{\rm opt}(s)=x_{\rm tr}(s)+s^3u_*+O_n(s^4)$. Z integrálního Taylorova vzorce od minima a z jednotného odhadu Hessovy formy dostáváme
$$
D(s,x)-D_{\min}(s)=s^8\{Q(v(s)-u_*)+O_n(s)\}.
$$
Při pevném deficitu je $D=As^2(1+O_n(s))$ a derivace minimálního deficitu je $2As+O_n(s^2)$. Proto
$$
\frac{R_n(D)-s}{D^{7/2}}=\frac{Q(v(s)-u_*)}{2A^{9/2}}+O_n(\sqrt D).
$$
Odhady jsou stejnoměrné na omezených množinách směrů. Střídající se nebo oscilující směr může mít víc podposloupnostních hodnot. Ostrého členu dosáhne s chybou $o(D^{7/2})$ právě při $v(s)\to u_*$. Ve stupni 4 je při posunu o $\lambda s^3$ od již opravené dráhy penalizace sedmého koeficientu přesně $1024\lambda^2/(81\sqrt3)$.

Ve stupních 4, 6 a 8 jsem ověřil celkem 36 přesných drah. Ve všech třech stupních skript zkouší čtyři směry s různými znaménky a velikostmi pro každý z exponentů $11/4$, $3$ a $13/4$. Po substituci $s=t^4$ se první kladná plošná penalizace objeví v $t^{30}$, $t^{32}$ a $t^{34}$, vždy přesně $Q$ zvoleného směru. První exponent vede k penalizaci před sedmým členem, druhý přímo v něm a třetí až po něm.

Horní mez pro komplexní a liché směry nadále používá přesnou dvoudotykovou redukci z v6. V souřadnicích zarovnaných podle skutečných dotyků dává §10.2 v6 ztrátu vůči ostré obálce $(K_n/2)d Q(\eta)(1+O_n(d+\|\eta\|))$, kde $d=\sqrt D$ a $\eta$ je tečná odchylka na normalizované koeficientové sféře od analytického maxima. Dosazením $\eta=d^3\tilde v(d)$ vyjde kladná kvadratická penalizace právě v $D^{7/2}$. Čisté rotace a translace už byly odstraněny při volbě souřadnic. Přímé racionální sondy jsou v reálné sudé třídě.

## Stupeň 4

Samostatný výpočet dává $u_{*,4}=-19923/131072$ a $u_{*,2}=19923/131072$. Starý plošný koeficient u $s^8$ je $71201505/268435456$, nový $742298151/4294967296$. Rozdíl prvního a druhého je $396925929/4294967296=4(19923/131072)^2$. Inverzí obou řad vychází
$$
Z_4^{(92)}=\frac{105241181}{452984832\sqrt3},\qquad
Z_4=\frac{927929}{1769472\sqrt3},\qquad
Z_4-Z_4^{(92)}=\frac{44102881}{150994944\sqrt3}.
$$

## Priorita

V kontrolovaných veřejných zdrojích jsem nenašel dříve zveřejněný ostrý koeficient u $D^{7/2}$ pro optimum při každém pevném stupni. Prošel jsem matematický a obecný index a veřejné vyhledávání isitsolved. Cílené dotazy na „seventh lemniscates“, $927929$ a $44102881$ v API nevrátily žádný záznam. Tematický dotaz na near-maximal area a inradius vrátil našich šest předchozích verzí. Závěr se týká pouze dohledaných veřejných prací.

Goel pokládá pro rovinu otázku po ostrém vedoucím členu. Krishnapur–Lundberg–Ramachandran dávají obecnou plošně-inradiovou nerovnost, Geng–Qiu určují nejmenší inradius při rostoucím stupni a Solynin–Williams studují poměr plochy ke čtverci inradia. Prioritní tvrzení se týká sedmého členu globálního optima při pevném stupni, malém deficitu a volném středu disku. [Goel, Discussion](https://arxiv.org/pdf/2612.02528v2#page=12) · [Krishnapur–Lundberg–Ramachandran](https://arxiv.org/html/2503.18270v1) · [Geng–Qiu](https://arxiv.org/html/2609.06461v1) · [Solynin–Williams](https://www.academia.edu/31230877/Area_and_the_inradius_of_lemniscates) · [Veřejná v6](https://isitsolved.com/journal/19bbb9d1d8ee)

[Samostatný ověřovací skript](../scripts/redteam_audit_phase94_lemniscate.py) používá pouze standardní knihovnu Pythonu. [Rukopis v7](FAZE94_ISITSOLVED_V7_DRAFT.md) je připravený s polem revises nastaveným na iis:2612.01231, identifikátor konkrétní v6 z veřejného API.
