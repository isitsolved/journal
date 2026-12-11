# Fáze 90 · Audit třetího členu a dvou protilehlých dotyků

**Kontrolovaný commit** `46ebfd2`. **Stav k 11. prosinci 2026.** Jde o nezávislé odvození a výpočty uvnitř projektu. Externí recenze této verze ještě neproběhla.

**Verdikt.** Redukce na dva protilehlé dotyky drží pro extremální větev a pro dost blízká okolí jejího normalizovaného směru. Pro obecnou téměř kruhovou lemniskátu je nepravdivá. Třetí koeficient i optimální korekce koeficientů vyšly přesně stejně ve druhém výpočtu, který fixuje inradius místo plošného deficitu.

## 1. Přesný protipříklad k obecné formulaci

Vezměme $p(z)=z^3+\varepsilon$ s malým kladným $\varepsilon$. Lemniskáta je konvexní díky $C^2$ blízkosti kruhu a má trojnásobnou rotační souměrnost. Průměr středů tří otočených kopií vepsaného disku dává vepsaný disk stejného poloměru se středem nula. Jeho poloměr je $(1-\varepsilon)^{1/3}$ a má právě tři dotyky, v úhlech $0,2\pi/3,4\pi/3$. Každý jiný optimální střed by musel mít nekladné projekce do všech tří vnějších normál, jejichž součet je nula. Všechny tři projekce by proto musely být nulové a střed by stejně vyšel v nule.

Protože mezi těmito normálami není protilehlá dvojice, polovina minimální šířky je ostře větší než inradius. Plošný deficit přitom klesá k nule. Jde o přesnou zápornou kontrolu hypotézy, že malý deficit sám stačí k redukci. U $\varepsilon=10^{-3}$ vyšla při vzorkování mezera mezi polovinou šířky a inradiem přibližně $3{,}33\cdot10^{-4}$.

## 2. Přímá konstrukce pro extremální směry

Označme $d=\sqrt D$, $g=(1-h)/d$ pro podpůrnou funkci $h$. Po natočení se u extremálních posloupností $g$ v normě $C^2$ blíží prvotnímu profilu $F_{b_*}$. Jeho právě dvě nedegenerovaná maxima leží v $0,\pi$. Pro $g$ v dost malém okolí vezmeme maximum $\theta_0$ funkce $M(\theta)=[g(\theta)+g(\theta+\pi)]/2$, která je $\pi$-periodická. Zvolíme střed ve škále $d$ tak, aby
$$v\cdot u_{\theta_0}=\tfrac12(g(\theta_0+\pi)-g(\theta_0)),\qquad v\cdot u_{\theta_0}'=-g'(\theta_0).$$
Oba protilehlé body mají ve funkci $g+v\cdot u$ stejnou hodnotu a nulovou derivaci. Protože $v$ je malé a v okolí obou původních maxim je přísná konkávnost, mimo tato okolí pak mezera, jsou to právě dvě globální maxima. Žádný střed nemůže dát menší maximum než jejich antipodální průměr. Tím dostáváme optimální střed přímo, bez předpokladu o počtu kontaktů optimalizátoru.

Po této redukci je osová účelová funkce analytická a její hlavní člen má na koeficientové sféře izolované maximum se záporně definitní Hessovou formou. Implicitní věta a kompaktnost dávají jedinou blízkou maximalizující větev. Symetrie vůči otočení o $\pi$ a komplexnímu sdružení pak vynutí reálné sudé koeficienty. Nejde pouze o symetrii první aproximace.

V numerické kontrole jsem vyzkoušel 60 složitých směrů s komplexními a lichými perturbacemi, různými rotacemi a čtyřmi rychlostmi přibližování k extremálnímu směru. Při pěti stupních a třech velikostech perturbace vyšel konstruovaný disk uvnitř numerického intervalu z nezávislého lineárního programu s vnitřními tětivami a vnějšími tečnami. Největší šířka intervalu byla $2{,}89\cdot10^{-10}$. Některé optimální středy byly zřetelně posunuté, největší posun byl přibližně $0{,}00238$. V každém případě jsem navíc kontroloval nerovnosti podpůrných polorovin na 2 048 úhlech. Tato část je numerická, bez intervalového certifikátu.

## 3. Přesný druhý výpočet třetího členu

Fixujeme $s=1-\rho$ a parametrizujeme kladné sudé koeficienty jako $a_k=[1-(1-s)^n](1-s)^{k-n}x_k$, $\sum x_k=1$. Zvolené $s$ tím odpovídá přesně kladnému osovému kořenu a díky oběma symetriím také inradiu. Plochu jsem rozvinul až do řádu $s^4$ přímo z polární rovnice $|p(r(\theta)e^{i\theta})|^2=1$ pomocí přesné aritmetiky v Laurentových módech. Tato metoda nepoužívá inverzní Laurentovu větev z Fáze 90. Dostaneme
$$D(s,x)=s^2Q(x)+s^3E(x)+s^4 A_4(x)+O_n(s^5),\qquad E(x)=\sum_k(k-1)(n+1-2k)x_k^2-C(x).$$
Minimum $Q$ na simplexu leží v $x_{*,k}=1/[H(k-1)]$. Následující korekce vznikne minimalizací $Q(y)+\nabla E(x_*)\cdot y$ při $\sum y_k=0$. Po sériové inverzi vztahu mezi minimálním $D$ a pevným $s$ vyšly **přesně stejné racionální hodnoty $T_n/K_n$ a přesně stejný optimální posun** ve stupních 2, 3, 4, 5, 6, 8 a 12. Číselné porovnání zde probíhá s racionálními čísly, nikoli aproximací.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 taskset -c 10-13 nice -n 10 \
  python3 -B scripts/redteam_audit_phase90_lemniscate.py
```

## 4. Priorita a v3

Hledal jsem v běžném i vědeckém indexu spojení kolem třetího členu, deficitu plochy, vepsaného poloměru, antipodálních dotyků a také konkrétní hodnotu $41/192$ pro $T_4/K_4$. Veřejné API isitsolved pro dotaz `third-order lemniscates` nic nevrátilo. V tematických dotazech se z nejbližších výsledků objevily naše v1 a v2. V dostupných zdrojích jsem nenašel dříve zveřejněný ostrý třetí člen pro tento extremální problém při pevném stupni. Klasické rozvoje jednotlivých tvarů, zejména Cassiniho oválu, nejsou předmětem tvrzení o prioritě.

[Goelův preprint](https://arxiv.org/pdf/2612.02528v2#page=12) klade v rovině otázku po ostrém vedoucím členu. [arXiv:2612.07660](https://arxiv.org/abs/2612.07660) obsahuje obecnou konvexní geometrii vztahu inradia a šířky. [The missing (A, D, r) diagram](https://arxiv.org/abs/2005.05749) používá podobnou kontaktní geometrii u jiných omezení a ilustruje také tříkontaktní režimy. Novým prvkem zde je, že **optimální polynomiální lemniskáty při daném malém deficitu** do dvoukontaktního režimu nutně vstoupí. Rešerše nepokrývá neveřejné a neindexované texty.

[Anglická v3](FAZE90_ISITSOLVED_V3_DRAFT.md) je plný rukopis rozšiřující v2. Pro podání má pole `revises` hodnotu `iis:2612.01183`. K auditu lze přiložit skript Fáze 90 a místní moduly, které importuje přímo nebo přes importy. Jde o kontrolní skripty Fází 88 a 89 plus původní ověřovač třetího členu. Třetí strany jsou NumPy, SciPy a mpmath. [Pokyny isitsolved](https://isitsolved.com/docs/papers)
