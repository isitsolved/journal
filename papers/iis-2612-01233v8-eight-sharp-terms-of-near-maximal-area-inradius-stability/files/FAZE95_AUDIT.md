# Fáze 95 · Nezávislý audit ostrého osmého členu

Kontrolovaný commit je cf3d848. Rešerše proběhla 11. prosince 2026. **Verdikt** – obecný vzorec, postačitelnost třetí korekce i přesná kvartická hodnota prošly kontrolou. Audit je metodicky nezávislý výpočet v rámci projektu. Externí recenze této fáze dosud neproběhla.

## Samostatný přepočet kvartiky

Při $p(w)=w^4+a_2w^2+a_4$ a $p(f(w))=w^4$ lze z kvadratické rovnice pro $f(w)^2$ vyčíst
$$f(w)^2=w^2R(u),\qquad R(u)=\sqrt{1+\gamma u^4}-\tfrac12a_2u^2,\qquad
u=w^{-1},\quad\gamma=a_2^2/4-a_4.$$
Greenův integrand pro plochu dělenou $\pi$ je na jednotkové kružnici $\operatorname{Re}(\overline f\, w f')$. Po dosazení $f^2$ je plocha konstantní Fourierův mód
$$[u^0]\left(1+\gamma u^4\right)^{-1/2}
\frac{R(u^{-1})}{\sqrt{R(u)R(u^{-1})}}.$$
Zjednodušení používá $R-uR'/2=(1+\gamma u^4)^{-1/2}$. Všechny koeficienty jsou reálné, takže konstantní mód je reálný. Tato metoda rozvíjí přímo integrand. Skript nepřebírá polární rekurzi, součet čtverců Laurentových módů ani Newtonův výpočet z Fáze 95.

Z přesných směrových rozdílů v koeficientech u $s^4,s^6,s^8$ skript samostatně získá $x_4(s)=1/4+(105/128)s+(777/2048)s^2-(19923/131072)s^3$. Potvrdil celý plošný rozvoj do $s^9$, včetně
$$[s^9]D_{\min}(s)=-\frac{27892154757}{68719476736}.$$
Formálním dělením 1 čtvrtou mocninou řady $D(s)/s^2$ a vydělením koeficientu u $s^7$ osmi vychází
$$Y_4=\frac{387411847}{509607936}.$$

## Pokus o protipříklad v řádu $s^{7/2}$

Označme třikrát korigovanou dráhu $x_{\rm tr}(s)$. Přesné minimum se od ní liší o $O_n(s^4)$. Zkusíme-li $x=x_{\rm tr}(s)+s^{7/2}v(s)$ s libovolným omezeným tečným směrem $v(s)$, je vzdálenost od minima $s^{7/2}(v(s)+O_n(\sqrt{s}))$. Tečný gradient $D(s,x)/s^2$ v minimu mizí a jeho Hessova forma na úsečce je $2Q+O_n(s)$. Proto jednotně na omezených množinách směrů platí
$$D(s,x)-D_{\min}(s)=s^9\{Q(v(s))+O_n(\sqrt s)\}.$$
Při stejném deficitu je $D=As^2(1+O_n(s))$, kde $A=K_n^{-2}$, a derivace minimálního deficitu je $2As+O_n(s^2)$. Z toho plyne
$$\frac{R_n(D)-s}{D^4}=\frac{Q(v(s))}{2A^5}+O_n(D^{1/4}).$$
Tento odhad zahrnuje oscilující směry. Ostrého členu při chybě $o(D^4)$ dosáhne tato třída právě při $v(s)\to0$. V kvartice má posun $x_4\mapsto x_4+\lambda s^{7/2}$ s $x_2=1-x_4$ cenu $2048\lambda^2/243$ v koeficientu u $D^4$.

Samostatný skript vyzkoušel 12 přesných kvartických drah. Pro exponenty $13/4,7/2,15/4$ a amplitudy $-2,-1/2,1/3,3/2$ vyšly po substituci $s=t^4$ první změny plochy v $t^{34},t^{36},t^{38}$. Vždy měly kladný koeficient $4\lambda^2$. První skupina zasahuje před osmým členem, druhá přímo v něm a třetí až po něm.

Globální horní mez pro komplexní a liché směry používá přesnou redukci z v7. Po zarovnání skutečných dotyků dává odhad z §10.2 pro odchylku $\eta$ na normalizované koeficientové sféře mezeru $(K_n/2)dQ(\eta)(1+O_n(d+\|\eta\|))$, kde $d=\sqrt D$. Kritická odchylka $\eta=d^{7/2}\tilde v(d)$ tak i zde přináší kladnou kvadratickou penalizaci v $D^4$. Přímé racionální sondy jsou v reálné sudé třídě.

## Priorita

V kontrolovaných veřejných zdrojích jsem nenašel dříve zveřejněný ostrý koeficient u $D^4$ pro toto optimum při pevném stupni. Prošel jsem obecný a matematický index i veřejný vyhledávač isitsolved. Cílené dotazy na „eighth lemniscates“, $387411847$ a $509607936$ v API nevrátily žádný záznam. Tematický dotaz na near-maximal area a inradius vrátil našich sedm předchozích verzí. Závěr platí pro dohledané veřejné práce.

Goel pokládá pro rovinu otázku po ostrém vedoucím členu. Krishnapur–Lundberg–Ramachandran dávají obecnou plošně-inradiovou nerovnost, Geng–Qiu studují nejmenší inradius při rostoucím stupni a Solynin–Williams studují poměr plochy ke čtverci inradia. Prioritní tvrzení se týká osmého členu globálního optima v režimu $D\downarrow0$ při pevném stupni a volném středu disku. [Goel, Discussion](https://arxiv.org/pdf/2612.02528v2#page=12) · [Krishnapur–Lundberg–Ramachandran](https://arxiv.org/html/2503.18270v1) · [Geng–Qiu](https://arxiv.org/html/2609.06461v1) · [Solynin–Williams](https://www.academia.edu/31230877/Area_and_the_inradius_of_lemniscates) · [Veřejná v7](https://isitsolved.com/journal/b9e85d6d3a98)

[Samostatný ověřovací skript](../scripts/redteam_audit_phase95_lemniscate.py) používá pouze standardní knihovnu Pythonu. [Rukopis v8](FAZE95_ISITSOLVED_V8_DRAFT.md) je připravený s polem revises nastaveným na iis:2612.01232, identifikátor konkrétní v7 z veřejného API.
