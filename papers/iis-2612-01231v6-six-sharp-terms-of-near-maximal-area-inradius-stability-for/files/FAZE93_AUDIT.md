# Fáze 93 · Nezávislý audit ostrého šestého členu

Kontrolovaný commit je abdb17f. Rešerše proběhla 11. prosince 2026. **Verdikt** – vzorec pro každý pevný stupeň, postačitelnost dosavadní korekce i přesná kvartická hodnota prošly kontrolou. Audit využívá samostatné odvození a výpočet v rámci projektu. Externí recenze této fáze dosud neproběhla.

## Samostatný přepočet kvartiky

Při $p(w)=w^4+a_2w^2+a_4$ dostaneme řešením kvadratické rovnice pro $f(w)^2$ přesnou vnější větev
$$
\frac{f(w)}{w}=\sqrt{\sqrt{1+(a_2^2/4-a_4)w^{-4}}-(a_2/2)w^{-2}},
\qquad p(f(w))=w^4.
$$
Obě odmocniny volíme s hodnotou 1 v nekonečnu. Skript roznásobí oba binomické rozvoje v racionální aritmetice a použije Greenovu plošnou identitu z Fourierových módů. Nepřebírá ani polární rekurzi, ani obecnou reziduovou formuli z Fáze 93. Z přesného směrového srovnání v řádech $s^4$ a $s^6$ znovu určí $x_4=1/4+(105/128)s+(777/2048)s^2$. Koeficienty $[s^2,\ldots,s^7]D_{\min}(s)$ vyšly
$$
\left(\tfrac34,-\tfrac{27}{64},\tfrac{231}{4096},\tfrac{1695}{65536},-\tfrac{166901}{2097152},-\tfrac{546195}{33554432}\right).
$$
Poté skript vydělí 1 třetí mocninou řady $D(s)/s^2$ a vezme šestinu koeficientu u $s^5$. Z Lagrangeovy formule je to přesně $U_4=\mathbf{167801/442368}$. Obecný vzorec prošel i algebraickou kontrolou. Ve stupni pět v proměnné $s$ jsou v rozvoji převrácené třetí mocniny příspěvky s násobnostmi $1$, $2+2$, $3+3$, $4$ a $1$ pro jednu až pět složek. S binomickými koeficienty $-3,6,-10,15,-21$ dávají všech pět členů z Fáze 93.

## Kritické korekce a pokus o protipříklad

Na reálné sudé větvi pišme $x=x_*+sy+s^2z_*+s^{5/2}v(s)$ s omezeným tečným $v(s)$. Skutečné optimum se od kvadratické dráhy liší o $O_n(s^3)$, takže $\xi=x-x_{\rm opt}(s)=s^{5/2}(v(s)+O_n(\sqrt s))$. Hessova forma $D(s,\cdot)/s^2$ je rovna $2Q+O_n(s)$ a tečný první diferenciál v minimu mizí. Taylorův vzorec podél úsečky proto dává jednotně
$$
D(s,x)-D_{\min}(s)=s^7\{Q(v(s))+O_n(\sqrt s)\}.
$$
Konstanta v chybě závisí i na mezi pro $v$. Při stejném deficitu je $D=As^2(1+O_n(s))$, $D_{\min}'(s)=2As+O_n(s^2)$ a odtud
$$
\frac{R_n(D)-s}{D^3}=\frac{Q(v(s))}{2A^4}+O_n(D^{1/4}).
$$
Důkaz je bodový a funguje i pro střídající se a oscilující směry. Mohou vést k různým podposloupnostním hodnotám koeficientu podle $Q(v(s))$. Ostrého členu tato třída dosahuje s chybou $o(D^3)$ právě při $v(s)\to0$. Ve stupni 4 a pro posun $x_4\mapsto x_4+\lambda s^{5/2}$ je $Q(v)=4\lambda^2$, takže přesná penalizace koeficientu je $512\lambda^2/81$.

Přímý kvartický výpočet zkusil 12 drah. Pro exponenty $9/4$, $5/2$ a $11/4$ a amplitudy $-2,-1/2,1/3,3/2$ se po substituci $s=t^4$ první rozdíl v deficitu objevil přesně v mocninách $t^{26}$, $t^{28}$ a $t^{30}$, vždy s koeficientem $4\lambda^2$. První dvě skupiny tedy mohou zasáhnout nejpozději do šestého členu jen se ztrátou. Třetí skupina šestý člen zachová.

### Kontrola směru mimo reálnou sudou větev

U každé posloupnosti s vedoucím optimálním chováním se přesná redukce z §7 v5 uplatní bodově po natočení antipodální dvojice. Označme $d=\sqrt D$, $Q$ váženou kvadratickou formu na komplexních koeficientech chápaných jako reálný vektorový prostor a $b_*$ normalizovaný první optimální směr. Lokální souřadnice na sféře $Q(b)=1$ je $b=\sqrt{1-Q(u)}\,b_*+u$, kde $u$ leží v tečné rovině. Normalizovaný axiální cíl při $d=0$ je $K_n\sqrt{1-Q(u)}$. Jeho Hessova forma v počátku je $-K_n Q$ a pro malé $d$ existuje analytický lokální maximátor $u_{\rm opt}(d)=O_n(d)$. Hodnota při skutečných natočených kontaktech se rovná inradiové ztrátě.

Taylorův vzorec tedy dává pro $\eta=u-u_{\rm opt}(d)$ ztrátu vůči ostré obálce ve tvaru
$$
R_n(D)-(1-\rho)=\frac{K_n}{2}d\,Q(\eta)(1+O_n(d+\|\eta\|)).
$$
Tím se znaménko ověří i pro pohyblivé komplexní a liché směry, včetně kritického $\eta=d^{5/2}\tilde v(d)$. Čisté rotace a translace už byly odstraněny při volbě souřadnic. Tento argument přebírá přesnou geometrickou redukci z v5. Samostatný kvartický skript ověřuje reálnou sudou větev.

## Priorita

V kontrolovaných veřejných zdrojích jsem nenašel dříve zveřejněný ostrý koeficient u $D^3$ pro tuto extrémní úlohu s pevným stupněm. Prošel jsem obecný a matematický index, dotazy kolem „near-maximal area“, „fixed degree“, „inradius“, „sixth term“ a cílené dotazy na čísla $167801$ a $442368$. Veřejné API isitsolved pro „sixth lemniscates“ a obě čísla nevrátilo žádný záznam. Tematický dotaz na near-maximal area a inradius vrátil našich pět předchozích verzí. Toto je výsledek rešerše veřejných prací, ne absolutní doklad prvenství.

Goel pokládá pro rovinu otázku po ostrém vedoucím členu. Krishnapur–Lundberg–Ramachandran studují jiné extrémy a dokazují obecnou nerovnost s inradiem. Geng–Qiu určují asymptotiku nejmenšího inradia při rostoucím stupni. Solynin–Williams optimalizují poměr plochy ke čtverci inradia. Závěr o prioritě se týká globálního šestého členu v režimu $D\downarrow0$ při pevném stupni a zahrnuje volný střed vepsaného disku. [Goel, Discussion](https://arxiv.org/pdf/2612.02528v2#page=12) · [Krishnapur–Lundberg–Ramachandran](https://arxiv.org/html/2503.18270v1) · [Geng–Qiu](https://arxiv.org/html/2609.06461v1) · [Solynin–Williams](https://www.academia.edu/31230877/Area_and_the_inradius_of_lemniscates) · [Veřejná v5](https://isitsolved.com/journal/9609b0436b18)

[Samostatný ověřovací skript](../scripts/redteam_audit_phase93_lemniscate.py) používá pouze standardní knihovnu Pythonu. [Rukopis v6](FAZE93_ISITSOLVED_V6_DRAFT.md) je připravený s polem revises nastaveným na iis:2612.01230, identifikátor konkrétní v5 z veřejného API.
