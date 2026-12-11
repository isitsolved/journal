# Nezávislá kontrola Fáze 88 · Rovinné lemniskáty

**Datum:** 10. prosince 2026
**Kontrolovaný stav:** commit `03c400d`. Jde o nezávislé odvození a implementaci kontrolních výpočtů v rámci projektu. Externí recenze zatím neproběhla.

**Verdikt.** Důkaz ostrého asymptotického koeficientu prošel. Ve dvou klíčových krocích jsem použil jiné odvození než ve Fázi 88. Našel jsem analytický protipříklad k silnější interpretaci bez zbytku, kterou původní tvrzení nepoužívalo. V prohledaných zdrojích jsem nenašel dříve zveřejněnou stejnou konstantu.

## Kontrola důkazu

| Co mohlo selhat | Nezávislá kontrola |
|---|---|
| Konfigurace s kořeny v nekonečnu nebo s oddělenými komponentami by minula lokální rozvoj. | Je-li průměr kořenů $L$, pak každý bod lemniskáty je nejvýš $(2/L)^{1/(n-1)}$ od nějakého kořene. Pro pevné $n$ by $L\to\infty$ vedlo k ploše nula. Po vystředění následuje kompaktnost, spojitost plochy a návrat k $z^n$ z rovnostního případu Pólyovy věty. |
| Chybné znaménko, váha nebo nelineární člen v ploše. | Místo polárního Taylorova rozvoje jsem odvodil přesnou identitu $D=\sum_{\ell\ge1}\ell\lvert b_\ell\rvert^2$ z Greenovy věty, kde $f(w)=w+\sum b_\ell w^{-\ell}$ parametrizuje hranici a splňuje $p(f(w))=w^n$. Už linearizace $b_{k-1}=-a_k/n+O_n(\eta^2)$ dává stejnou váhu $k-1$. Rovnoměrný odhad kubického zbytku plyne z Cauchyova odhadu na pevném mezikruží. |
| Původní výpočet mohl zaměnit vystředěný disk za největší disk. | Blízko $z^n$ je hranice striktně konvexní. Použil jsem přesnou podmínku $s+c\cdot u\le h(u)$ pro disk s poloměrem $s$ a středem $c$. Podpůrná funkce má shodný první člen s polárním poloměrem. Odstranění volného středu pak vede skutečně na míry s nulovým prvním momentem. |
| Párování módů mohlo vynechat poslední člen nebo připustit lepší tříbodovou míru. | Přímá kontrola přes Cauchyovu–Schwarzovu nerovnost: pro $m_1=0$ je $m_{k+1}=\mathbb E[Z(Z^k-m_k)]$, tedy $\lvert m_{k+1}\rvert^2\le 1-\lvert m_k\rvert^2$. Sudý člen má větší váhu než následující lichý. Případný poslední sudý člen je nejvýš $1/(n-1)$. Dvoubodová antipodální míra současně dosahuje všech rovností. |
| Režim různých kořenů nebo pořadí limit by měnily konstantu. | Jednoduché kořeny lze získat perturbací koeficientů $o(\varepsilon)$ a oba hlavní členy se zachovají. Chyby jsou rovnoměrné v koeficientovém směru při pevném $n$. Z odvození neplyne společný odhad zbytku pro rostoucí $n$. |

### Jistý protipříklad k verzi bez zbytku

Pro $p(z)=z^2+\varepsilon$ platí $\rho=\sqrt{1-\varepsilon}$. Lemniskáta je pro malé $\varepsilon$ konvexní a středově souměrná, takže může být největší disk vystředěný. Integrací uzavřeného polárního vzorce dostaneme $D=\varepsilon^2/4+O(\varepsilon^4)$. Tedy $(1-\rho)/\sqrt D=1+\varepsilon/4+O(\varepsilon^2)>1$ pro malé kladné $\varepsilon$. Ostrá limita $K_2=1$ tím zůstává beze změny. Tuto hranici tvrzení výslovně uvádí rukopis.

## Hledání protipříkladů v datech

[Skript](../scripts/redteam_audit_phase88_lemniscate.py) počítá hranici Newtonovou metodou z rovnice $p(f(w))=w^n$, plochu Greenovou formulí a poloměr mezi výsledky dvou lineárních programů. Vnitřní polygon používá tětivy a vnější polygon tečny. Jde o kontrolu ve Float64 se vzorkovanou kontrolou konvexity, bez intervalového certifikátu.

- **153 konfigurací**, stupně 2, 3, 4, 8, 16, 32, tři velikosti perturbace od $10^{-2}$ do $10^{-4}$. Kromě explicitních extremálů zahrnuje nesouměrné a deterministicky náhodné směry.
- Číselný rozestup odhadů poloměru byl nejvýš $2{,}96\times10^{-7}$. Maximální reziduum inverzní rovnice bylo $3{,}56\times10^{-15}$.
- Největší relativní chyba kvadratické předpovědi plochy klesla z $5{,}62\times10^{-3}$ na $6{,}20\times10^{-5}$. U nejmenší perturbace byl nejvyšší normalizovaný horní odhad mezi zkoušenými neextremálními směry $0{,}826\,K_n$.
- U nesouměrného kubického příkladu s perturbací $10^{-3}$ zlepšil volný střed odhad poloměru alespoň o $6{,}39\times10^{-5}$ v rámci numerické kontroly. Kontrola vystředěného kruhu sama by tedy neověřila předmět věty.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 taskset -c 10-13 nice -n 10 \
  python3 scripts/redteam_audit_phase88_lemniscate.py > /tmp/phase88-audit.json
```

## Prověření priority

Prohledal jsem web a vědecký index pro výrazy kolem near-maximal area, area deficit, planar inradius a pro přesnější hledání s Goelem a harmonickým součtem. Přímo přes veřejné API isitsolved jsem hledal `lemniscate`, `inradius stability` a `Goel`. Nejbližší výsledek je Goelův záznam [IIS-C-1417](https://isitsolved.com/claims/1417). Jeho [arXiv v2](https://arxiv.org/abs/2612.02528v2) i [rozšířený text](https://hexagonmath.org/2611.00701v3) formulují rovinnou otázku jako otevřenou. Podobné práce řeší jiné optimalizační úlohy:

- Solynin a Williams odhadují podíl plochy a kvadrátu poloměru na celé třídě lemniskát. [J. Math. Anal. Appl. 354 (2009), 507–517](https://doi.org/10.1016/j.jmaa.2009.01.012)
- Krishnapur, Lundberg a Ramachandran dávají obecnou plošnou mez pro poloměr a studují režim minimální plochy. [arXiv:2503.18270](https://arxiv.org/abs/2503.18270)
- Geng a Qiu řeší nejmenší poloměr při kořenech v jednotkovém disku a rostoucím stupni. [arXiv:2609.06461](https://arxiv.org/abs/2609.06461)
- Zhang maximalizuje délku hranice, při odlišné extremální konfiguraci. [arXiv:2611.12830](https://arxiv.org/abs/2611.12830)

Rešerše nepokrývá každý neveřejný nebo neindexovaný text. Rukopis proto váže vymezení priority na kontrolované zdroje.

## Rukopis pro isitsolved

[Anglický rukopis](FAZE88_ISITSOLVED_DRAFT.md) obsahuje abstrakt, stručný souhrn, MSC, klíčová slova a plný důkaz. Odpovídá formátu [isitsolved pro články](https://isitsolved.com/docs/papers). Pro odeslání použít druh `paper`, samostatně vyplnit nadpis, abstrakt a stručné shrnutí a jako přílohu přidat kontrolní skript. Rukopis připomíná původ otázky u Goela. Stav je připravený k podání.
