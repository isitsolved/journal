# Fáze 97 · Nezávislý audit ostrého desátého členu

Kontrolovaný commit je 047b6fa. Rešerše proběhla 11. prosince 2026. **Verdikt** – obecný vzorec, postačitelnost čtvrté korekce i přesná kvartická hodnota prošly kontrolou. Audit je metodicky nezávislý výpočet v rámci projektu. Externí recenze této fáze dosud neproběhla.

## Samostatný přesný přepočet kvartiky

Nechť $p(w)=w^4+a_2w^2+a_4$ a $p(f(w))=w^4$, kde $f(w)/w\to1$. Označme $z=w^{-2}$, $g=f(w)/w$ a $r=g^2$. Platí $r^2+a_2zr+a_4z^2=1$. Píšeme-li $r=\sum_{m\ge0}r_mz^m$ a $g=\sum_{m\ge0}g_mz^m$ s $r_0=g_0=1$, pak
$$
2r_m=-a_2r_{m-1}-a_4\mathbf1_{m=2}-\sum_{j=1}^{m-1}r_jr_{m-j},
\qquad 2g_m=r_m-\sum_{j=1}^{m-1}g_jg_{m-j}.
$$
Skript počítá tato dvě trojúhelníková pravidla v racionálních řadách v $s$. Poté získá deficit z plošné identity $D=\sum_{m\ge1}(2m-1)g_m^2$. Samostatný výpočet sdílí plošnou identitu s Laurentovým ověřením, přičemž koeficienty získává rekurzí podle vnějšího módu, bez reziduové formule a bez výpočtu polárního grafu nebo přímého Greenova integrandu z Fáze 97.

Skript znovu určil čtyři posuny z kvadratických úloh při pevném poloměru a potvrdil celou plošnou řadu do $s^{11}$ včetně
$$[s^{11}]D_{\min}(s)=-\frac{23337483902829}{35184372088832}.$$
Formálním dělením 1 pátou mocninou řady $D(s)/s^2$ a vydělením koeficientu u $s^9$ deseti vychází $X_4=22728008227/16307453952$. Pro obecný vzorec jsem ověřil, že inverze pro osmý, devátý i desátý člen používá stejnou parametrizaci $d=s\sqrt{D(s)/s^2}$. Pro desátý člen má exponent hodnotu $-10/2=-5$. Při čtvrté korekci je odchylka od optima $O_n(s^5)$, takže se plocha kvůli stacionaritě liší až o $O_n(s^{12})$.

## Pokus o protipříklad v řádu $s^{9/2}$

Označme čtyřikrát korigovanou dráhu $x^{(4)}(s)$ a zkusme $x=x^{(4)}(s)+s^{9/2}v(s)$ s libovolným omezeným tečným směrem $v(s)$. Odchylka od skutečného optima je $s^{9/2}(v(s)+O_n(\sqrt s))$. Tečný gradient $D(s,x)/s^2$ v minimu mizí a jeho Hessova forma na úsečce je $2Q+O_n(s)$. Proto jednotně na omezených množinách směrů platí
$$D(s,x)-D_{\min}(s)=s^{11}\{Q(v(s))+O_n(\sqrt s)\}.$$
Při stejném deficitu je $D=As^2(1+O_n(s))$, kde $A=K_n^{-2}$, a derivace minimálního deficitu je $2As+O_n(s^2)$. Dostáváme
$$\frac{R_n(D)-s}{D^5}=\frac{Q(v(s))}{2A^6}+O_n(D^{1/4}).$$
Odhad platí i pro oscilující směry. Chyba $o(D^5)$ v této třídě nastane právě tehdy, když $v(s)\to0$. V kvartice má posun $x_4\mapsto x_4+\lambda s^{9/2}$ s $x_2=1-x_4$ cenu $8192\lambda^2/729$ v koeficientu u $D^5$.

Samostatný skript vyzkoušel 12 přesných kvartických drah. Pro exponenty $17/4,9/2,19/4$ a amplitudy $-2,-1/2,1/3,3/2$ vyšly po substituci $s=t^4$ první změny plochy v $t^{42},t^{44},t^{46}$, vždy s kladným koeficientem $4\lambda^2$. První skupina zasahuje před desátým členem, druhá přímo v něm a třetí až po něm.

Globální horní mez pro komplexní a liché směry používá přesnou dvoudotykovou redukci z v9. Po zarovnání skutečných dotyků dává odhad z §10.2 pro odchylku $\eta$ na normalizované koeficientové sféře mezeru $(K_n/2)dQ(\eta)(1+O_n(d+\|\eta\|))$, kde $d=\sqrt D$. Kritická odchylka $\eta=d^{9/2}\tilde v(d)$ tak i zde přináší kladnou kvadratickou penalizaci v $D^5$. Přímé racionální sondy jsou v reálné sudé třídě.

## Priorita

V kontrolovaných veřejných zdrojích jsem nenašel dříve zveřejněný ostrý koeficient u $D^5$ pro toto optimum při pevném stupni. Prošel jsem obecný a matematický index i veřejný vyhledávač isitsolved. Cílené dotazy na „tenth lemniscates“, $22728008227$ a $16307453952$ v API nevrátily žádný záznam. Tematický dotaz na near-maximal area a inradius vrátil našich devět předchozích verzí. Závěr platí pro dohledané veřejné práce.

Goel pokládá pro rovinu otázku po ostrém vedoucím členu. Krishnapur–Lundberg–Ramachandran dávají obecnou plošně-inradiovou nerovnost, Geng–Qiu studují nejmenší inradius při rostoucím stupni a Solynin–Williams studují poměr plochy ke čtverci inradia. Prioritní tvrzení se týká desátého členu globálního optima v režimu $D\downarrow0$ při pevném stupni a volném středu disku. [Goel, Discussion](https://arxiv.org/pdf/2612.02528v2#page=12) · [Krishnapur–Lundberg–Ramachandran](https://arxiv.org/html/2503.18270v1) · [Geng–Qiu](https://arxiv.org/html/2609.06461v1) · [Solynin–Williams](https://www.academia.edu/31230877/Area_and_the_inradius_of_lemniscates) · [Veřejná v9](https://isitsolved.com/journal/897bc1f23879)

[Samostatný ověřovací skript](../scripts/redteam_audit_phase97_lemniscate.py) používá pouze standardní knihovnu Pythonu. [Rukopis v10](FAZE97_ISITSOLVED_V10_DRAFT.md) je připravený s polem revises nastaveným na iis:2612.01234, identifikátor konkrétní v9 z veřejného API.
