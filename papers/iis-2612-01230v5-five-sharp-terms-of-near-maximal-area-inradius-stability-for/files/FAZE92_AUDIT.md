# Fáze 92 · Nezávislý audit pátého členu

Kontrolovaný commit je b374c64. Stav rešerše k 11. prosinci 2026. **Verdikt** – obecný vzorec i kvartický zisk souhlasí. Zkouška s koeficienty měnícími směr s deficitem neodhalila protipříklad. Audit je nezávislý metodou výpočtu v rámci projektu. Externí recenze této fáze dosud neproběhla.

## Nezávislý výpočet

Původní Fáze 92 počítá polární graf hranice. Zde se série plochy sestavuje z reziduí vnější inverze $f$ určené rovnicí $p(f(w))=w^n$ a normalizací $f(w)/w\to1$. Pro $k\ge2$ má její člen $b_k=[w^{1-k}]f(w)$ přesný vzorec
$$b_k=-\frac1{k-1}[u^k]\left(1+\sum_j a_j u^j\right)^{(k-1)/n},\qquad D=\sum_{k\ge2}(k-1)|b_k|^2.$$
První identitu dává substituce $w=p(z)^{1/n}$ po integraci rezidua per partes. Druhá plyne z Greenova vzorce a ortogonality Fourierových módů. Každý $b_k$ začíná řádem $s$, takže pro $s^6$ stačí členy do $s^5$ včetně a \(k\le5n\).

Skript určí oba posuny $y,z_*$ z přesných směrových rozdílů na simplexu. Hodnoty z původního skriptu vstupují pouze do závěrečných srovnání. Inverzi plošné řady tentokrát řeší přímým dosazením ansatzu $s=t+\sum_{j=2}^5 c_jt^j$ do $D(s)/A=t^2$, kde $t=\sqrt{D/A}$. Při hledání $c_j$ je dosud neznámý člen lineární s násobkem $2A$. Dostaneme $V_n/K_n=c_5/A^2$ a přesnou shodu ve stupních 2, 3, 4, 5, 6, 8 a 12.

## Pohyblivé korekce a pokus o protipříklad

Pišme $D(s,x)=s^2 G(s,x)$ a $\xi=x-x_{\rm opt}(s)$ v tečném prostoru simplexu. Hessova forma $G(s,\cdot)$ je $2Q+O_n(s)$ jednotně v okolí analytického minima. Tečný gradient v minimu mizí. Taylorův vzorec po úsečce proto dává
$$D(s,x)-D_{\min}(s)=s^2 Q(\xi)(1+O_n(s)).$$
Odhad platí bodově po celém okolí a neobsahuje derivaci dráhy $x(s)$. Je-li $s_*=R_n(D)$ při stejném deficitu $D=D(s,x)$ a $\xi\to0$, pak $s_*/s=1+O_n(\|\xi\|^2)$ a ze střední hodnoty pro $D_{\min}$ dostaneme
$$s_*-s=\frac{s}{2A}Q(\xi)(1+O_n(s+\|\xi\|^2)).$$
Při zápisu korekce jako $x=x_*+sy+s^2(z_*+v(D))$ s omezeným $v(D)$ to znamená
$$\frac{R_n(D)-s}{D^{5/2}}=\frac{Q(v(D))}{2A^{7/2}}+O_n(\sqrt D),$$
kde konstanta v chybě závisí i na mezi pro $v$. Oscilující korekce může způsobit, že kandidát sám nemá jediný pátý koeficient. Nemůže překonat obálku. Dosáhne jejího koeficientu s chybou $o(D^{5/2})$ právě tehdy, když $v(D)\to0$. Pro větší odchylku s $\|\xi\|/s^2\to\infty$ a $\xi\to0$ poměr ztráty k $D^{5/2}$ diverguje.

Skript přepočítal 60 přesných směrových posunů v pěti stupních a zvlášť 30 zlomkových drah v mocninách $\beta=7/4,2,9/4$ s oběma znaménky. Použil substituci $s=t^4$. Při $\beta=7/4$ se kladná plošná penalizace objeví už v $t^{22}$, při $\beta=2$ přesně v $t^{24}$ a při $\beta=9/4$ jsou všechny koeficienty do $t^{24}$ shodné. Obecný odhad pokrývá také střídání směrů a logaritmické odchylky. Přímé perturbace ve skriptu jsou reálné sudé. Horní mez pro komplexní a nesouměrné polynomy používá přesnou redukci z §7 původního článku. Audit ověřil, že redukce nepotřebuje hladkou závislost směru na $D$. Její lokální předpoklad se uplatní na jednotlivé polynomy po natočení a kompaktnost vyřazuje vzdálené směry.

## Stupeň 4

Pro přesný starší polynom je $x_4=1/4+(105/128)s+(105/128)s^2+O(s^3)$. Nezávislý výpočet z reziduí dává optimální druhý posun $777/2048$ a plošnou řadu
$$D_{\min}(s)=\tfrac34s^2-\tfrac{27}{64}s^3+\tfrac{231}{4096}s^4+\tfrac{1695}{65536}s^5-\tfrac{166901}{2097152}s^6+O(s^7).$$
Plošný rozdíl staré a nové rodiny při stejném $s$ má koeficient $815409/1048576=4(903/2048)^2$ u $s^6$. Přímá inverze obou řad dává
$$V_4=\frac{21833}{55296\sqrt3},\qquad V_4^{(90)}=-\frac{640745}{442368\sqrt3},\qquad V_4-V_4^{(90)}=\frac{90601}{49152\sqrt3}.$$

## Priorita

V kontrolovaných veřejných zdrojích jsem nenašel dříve zveřejněný ostrý koeficient u $D^{5/2}$ pro optimum při každém pevném stupni. Prošel jsem matematický a obecný index a veřejný vyhledávač isitsolved. Tematické dotazy zahrnuly „fixed degree“, „near-maximal area“, „area deficit“, „inradius“ a „fifth“. Dotazy na čitatele $21833$ a $90601$ v isitsolved nevrátily žádný záznam. Tematický dotaz na lemniskáty našel předchozí verze našeho článku. V4 už výslovně obsahuje **relativní** zisk ve stupni 4. Nové je obecné ostré optimum v pátém řádu, absolutní kvartická hodnota a druhá optimální korekce pro libovolný pevný stupeň. Závěr není nárokem na prvenství rozvojů jednotlivých Cassiniho oválů.

Goel pokládá pro rovinu otázku po ostrém vedoucím řádu a rozebírá případ dvou bodů. Krishnapur–Lundberg–Ramachandran dávají obecnou plošně-inradiovou nerovnost, Geng–Qiu studují samostatný nejmenší inradius při rostoucím stupni a Solynin–Williams kvocient plochy a čtverce inradia. [Goel, Discussion](https://arxiv.org/pdf/2612.02528v2#page=12) · [Rozšířený Goelův preprint](https://hexagonmath.org/pdf/2611.00701v3#page=19) · [Krishnapur–Lundberg–Ramachandran](https://arxiv.org/html/2503.18270v1) · [Geng–Qiu](https://arxiv.org/html/2609.06461v1) · [Solynin–Williams](https://doi.org/10.1016/j.jmaa.2009.01.012) · [Veřejná v4](https://isitsolved.com/journal/421a8b52fc0d)

[Ověřovací skript](../scripts/redteam_audit_phase92_lemniscate.py) používá pouze standardní knihovnu Pythonu. [Anglický rukopis v5](FAZE92_ISITSOLVED_V5_DRAFT.md) je připravený s `revises: iis:2612.01203`, což je identifikátor konkrétní v4 ve veřejném API. Čtenářská stránka označuje tutéž verzi `iis:2612.01181v4`.

Rukopis také zpřesňuje dřívější větu o jednoduchých kořenech. Obecné narušení $o(\varepsilon)$ v §5 zachová vedoucí člen. Pro druhý člen je v §6.2 explicitně uvedena menší perturbace a v §9 je přímo dokázána jednoduchost kořenů nové větve.
