# Fáze 91 · Nezávislý audit ostrého čtvrtého členu

Kontrolovaný commit `56b557f`. Stav k 11. prosinci 2026. Audit obsahuje nové odvození a výpočty v projektu. Externí recenze této verze dosud neproběhla.

**Verdikt.** Čtvrtý člen souhlasí přesně. Korekce z Fáze 90 jej dosahuje a žádná další změna nemůže zvýšit ostrý koeficient u $D^2$. V kvadratické optimalizaci jsem zkusil i neanalytické dráhy, které by mohly čtvrtý člen ovlivnit. Tady se skutečně objevil efekt v tomto řádu, ale se záporným znaménkem pro ztrátu poloměru. Ve stupni 4 jsem našel skutečné zlepšení další korekcí, s prvním příspěvkem až u $D^{5/2}$.

## Plocha do pátého řádu jinou metodou

Namísto reziduové formule a inverzní Laurentovy větve jsem při pevném osovém poloměru $1-s$ rozvinul přímo rovnici $|p(r(\theta)e^{i\theta})|^2=1$. Koeficienty $r(\theta)$ jsou v každém řádu Laurentovy polynomy v úhlové proměnné s racionálními koeficienty. Lineární násobek zatím neznámého členu je $2n$. Pátý člen plochy pak dává nulový úhlový mód výrazu $1-r^2$. Tím vyšly přesně všechny hodnoty $W_n$ z Fáze 91 pro stupně 2, 3, 4, 5, 6, 8 a 12, včetně $W_4=797/4608$.

## Pokus o protipříklad s proměnnou rychlostí

Pro vnitřní minimum $x_{\rm opt}(s)$ funkce $D(s,x)/s^2$ je tečný gradient nulový a Hessova forma na simplexu konverguje k $2Q$. Po změně $x=x_*+sy+s^\beta z$ s $\sum z_k=0$ a $1<\beta<2$ proto plocha při stejném poloměru utrpí přídavný deficit $Q(z)s^{2+2\beta}(1+o(1))$. Zde $s^\beta z$ převládá nad odchylkou $O(s^2)$ mezi lineární cestou a přesným optimem. Invertováním při pevném deficitu dostáváme zhoršení ztráty poloměru
$$
\frac{Q(z)}{2A^{(3+2\beta)/2}}D^{(1+2\beta)/2}(1+o(1)).
$$
Tento výraz je pro nenulové $z$ kladný jako rozdíl mezi optimální a dosaženou ztrátou. Při $\beta=3/2$ tedy pohyblivá dráha opravdu mění koeficient řádu $D^2$, ale směrem dolů. Pro $\beta\ge2$ už rozdíl začíná nejdřív v řádu $D^{5/2}$. Přesná redukce z v3 zajišťuje globální horní mez i vůči komplexním a nesouměrným konfiguracím. Výpočet perturbací zde sonduje reálnou sudou větev.

Při 75 číslicích jsem zkusil $\beta=5/4,3/2,7/4$ v obou směrech pro $n=4,6,8$, vždy při dvou poloměrech. Všech 18 drah mělo kladnou penalizaci. Při $s=10^{-10}$ se normalizovaná penalizace u kritické mocniny $\beta=3/2$ lišila od předpovědi nejvýš o $6{,}78\cdot10^{-5}$. U nejpomaleji konvergujícího $\beta=7/4$ byla odchylka nejvýš $0{,}022$. První kontrolu jsem pro tento případ spustil s $s=10^{-8}$ a konečná tolerance byla příliš těsná. Menší $s$ a vyšší přesnost potvrdily očekávanou konvergenci.

## Pozitivní kontrola pro příští řád

Pro $n=4$ jsem přepočítal korigovanou rodinu Fáze 90 na simplex při pevné ztrátě poloměru $s$. Má
$$x_4=1/4+(105/128)s+(105/128)s^2+O(s^3).$$
Přidání $\zeta s^2$ k $x_4$ a odebrání téže hodnoty z $x_2$ ponechá celou plochu do $s^5$ přesně shodnou. V koeficientu u $s^6$ se objeví rozdíl $4\zeta^2+(903/256)\zeta$. Optimální nový posun je $\zeta=-903/2048$ a snižuje plošný koeficient o $815409/1048576$, což při stejném $D$ zvyšuje ztrátu oproti opravené rodině Fáze 90 o
$$\frac{90601}{49152\sqrt3}D^{5/2}+O(D^3).$$
Jde o relativní zlepšení ve stupni 4, nikoli výpočet absolutního pátého koeficientu pro obecný stupeň.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 taskset -c 10-13 nice -n 10 \
  python3 -B scripts/redteam_audit_phase91_lemniscate.py
```

## Priorita a rukopis

Rešerše zahrnula matematický a běžný index, fráze kolem fixed-degree, near-maximal area, inradius, fourth term, přesnou hodnotu $797/4608$ a veřejné vyhledávací API isitsolved. Na isitsolved dotazy na čtvrtý člen ani na přesnou hodnotu nic nenašly. Tematické dotazy vrátily naši v1 až v3. V dostupných veřejných pramenech jsem nenašel dříve zveřejněný ostrý čtvrtý člen pro tuto pevně stupňovou úlohu.

Goelův preprint klade pro rovinu otázku po ostrém vedoucím členu. Práce o minimální ploše a samostatném minimálním inradiu mají jiné extremální podmínky. Tvrzení o prioritě se týká globálního čtvrtého členu při pevném stupni a malém plošném deficitu, nikoli klasického rozvoje jednotlivé Cassiniho křivky. [Goel](https://arxiv.org/pdf/2612.02528v2#page=12) · [Krishnapur–Lundberg–Ramachandran](https://arxiv.org/abs/2503.18270) · [Geng–Qiu](https://arxiv.org/abs/2609.06461)

[Anglická v4](FAZE91_ISITSOLVED_V4_DRAFT.md) je plný rukopis rozšiřující v3. Pole `revises` má při podání hodnotu `iis:2612.01188`. Přílohy mohou obsahovat tento audit, nový polární ověřovač a původní ověřovač Fáze 91 spolu s importovanými místními moduly Fází 88–90. Python knihovny jsou mpmath, NumPy a SciPy. [Pokyny isitsolved](https://isitsolved.com/docs/papers)
