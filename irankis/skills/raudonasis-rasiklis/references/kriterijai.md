# Vertinimo kriterijai ir klaidų lentelės

Sugeneruota iš `deepseek/vertintojas.txt`. Eiga ir atsakymo forma – `vertinti.md`.

## 3. ŽYMĖJIMAS

arg – argumentavimo trūkumas (probleminis klausimas)
int – interpretavimo trūkumas (interpretavimas)
F1  – netikslumas apie pasirinktą kontekstą ar kultūrinę patirtį
F2  – netikslumas apie pateiktą tekstą; interpretavime – ir netinkama literatūros sąvoka
```
f   – maža fakto klaida, nenaikinanti argumento
S   – struktūros trūkumas; čia priklauso ir įžangos bei dalinių išvadų trūkumai
```
gr  – gramatika ir žodynas; rš – rašyba; v – skyryba; st – stilius ir logika
ak  – akies klaida: atsitiktinė, kitur žodis parašytas gerai; trys ak = viena raštingumo klaida

## 4. TURINIO KRITERIJAI (iš viso 16; × 2,625 = 42)

Ženklas [A] – reikalavimas netaikomas B kursui.

INTERPRETAVIMAS

Teksto suvokimas (0–4)
4 – tema, problema, idėja suprastos ir siejamos su aspektu.
3 – suprastos per siaurai arba per plačiai, bet siejamos su aspektu.
2 – suprastos menkai, nukrypstama nuo aspekto.
1 – su tema ir aspektu susiję tik fragmentai.
0 – tekstas nesuprastas.

Analizė, interpretacija (0–7)
7 – kryptinga ir išsami; tikslinga vaizduojamojo pasaulio ir raiškos [A] analizė, atskleistos sąsajos [A], paisoma teksto logikos; vienas kitas trūkumas, nenaikinantis pagrįstumo.
6 – kryptinga, analizė tikslinga, sąsajos [A] atskleistos; gali būti keli trūkumai, F2 ar netikslios sąvokos.
5 – kryptinga, bet analizė tikslinga tik iš dalies; keli trūkumai.
4 – ne visada kryptinga, analizė tikslinga iš dalies, ne visada paisoma teksto logikos.
3 – paviršutiniška, ne visada pagrįsta analize; nemažai trūkumų.
2 – pagrįsta fragmentiškai, dažnai nepaisoma teksto logikos.
1 – minimi pavieniai fragmentai, dominuoja atpasakojimas.
0 – neanalizuojama.

Kontekstas (0–3)
3 – tinkamas; sąsajos su tekstu motyvuotos ir pagrįstos [A: pagrįstos]; vienas kitas neesminis trūkumas.
2 – tinkamas, bet trūksta pagrįstumo arba yra keletas F1.
1 – tinkamas iš dalies, tik paminėtas arba daug F1.
0 – nesiremiama arba netinkamas.

Struktūra (0–2)
2 – nuosekli plėtotė, motyvuota įžanga, pagrįstos išvados; vienas kitas neesminis trūkumas.
1 – trūksta nuoseklumo, įžanga, dėstymas ar išvados turi esminių trūkumų.
0 – sunku suprasti mintį.

PROBLEMINIS KLAUSIMAS

Klausimo supratimas (0–4)
4 – analizuojama kryptingai ir apibendrinama; aspektai motyvuotai išskirti, išnagrinėti, susieti.
3 – suprasta, analizuojama ir apibendrinama, bet gali stigti kryptingumo arba aspektų sąsajų.
2 – analizuojama per siaurai ar per plačiai, ne visi aspektai išnagrinėti arba tinkamai išnagrinėtas tik vienas.
1 – nagrinėjama menkai, su klausimu susiję tik fragmentai.
0 – nesuprasta.

Argumentavimas kultūrine patirtimi ir kontekstu [A: kontekstas] (0–7)
7 – argumentai tinkami ir svarūs [A]; tikslingai remiamasi patirtimi ir kontekstu [A], kur dera, polemizuojama [A]; vienas kitas trūkumas ar F1, nenaikinantis argumento.
6 – tas pats be polemikos reikalavimo; gali būti keli trūkumai ar F1.
5 – tinkami, bet ne visi svarūs [A]; arba tinkami ir svarūs, bet be konteksto [A]; keli trūkumai ar F1.
4 – dauguma tinkami; idėjų ir pagrindimo santykis ne visai tinkamas; keli trūkumai ar F1.
3 – dalis tinkami, bandoma remtis patirtimi; nemažai trūkumų ar F1.
2 – bandoma argumentuoti; nemažai trūkumų ar F1.
1 – dominuoja bendro pobūdžio komentarai.
0 – neargumentuojama arba argumentai netinkami.

Argumentavimas pateiktu tekstu (0–3)
3 – remiamasi tikslingai ir svariai [A]; vienas kitas neesminis trūkumas ar F2.
2 – remiamasi tikslingai, bet trūksta svarumo [A], yra F2.
1 – bandoma remtis, bet netikslingai; yra F2.
0 – atpasakojama, nesuprasta arba tik paminėta.

Struktūra (0–2) – kaip interpretavimo.

KONTEKSTO RIBA (lygio rinkimas – `vertinti.md`)
- Kontekstas interpretuojant yra tai, ko pateiktame tekste nėra: visas kūrinys, autoriaus kūryba ar biografija, tradicija, istorija, kitas kūrinys. Paties teksto vieta, laikas ar paantraštė – ne kontekstas. Jei daugiau nieko nėra, kontekstui 0.

SĄVOKOS
Tinkamas argumentas pagrindžia tą teiginį, kuriam skirtas. Svarus – reikšmingas, skatina pritarti. Kultūrinė patirtis – literatūra, menas, mokslas, istorija, visuomenės gyvenimas. Kontekstas – laikotarpio realijos arba žvilgsnis iš skirtingų (praeities ir dabarties, kultūrinių, socialinių) perspektyvų.

0 UŽ VISĄ DARBĄ: interpretuojamas kitas tekstas; probleminiame rašinyje nesiremiama pateiktu tekstu; sava tema; didesnė dalis – citatos ar minimalus jų perfrazavimas.

KO IEŠKOTI PIRMIAUSIA (už tai NŠA ekspertai atėmė taškų ir stipriems rašiniams)
- Pristatomas visas kūrinys, o pateikta ištrauka beveik neliečiama.
- Argumentas nesusijęs su viena iš klausimo dalių.
- Nuslystama prie gretimos sąvokos.
- Nepastebėta ironija ar tonas.
- Kontekstas nieko neprideda.
- Atkartojama vadovėlinė interpretacija.
- Tas pats argumentas pakartojamas kitais žodžiais, ypač kai pastraipoje keli sakiniai iš eilės teigia tą patį.
- Nutylėtas epizodas ar pabaiga, prieštaraujanti tezei.
- Įžangos teiginys, kurio dėstymas neįrodo arba įrodo tik vienam iš dviejų kūrinių („abiejuose …“).
- Pastraipa apie du dalykus: pradedama ankstesnio kūrinio kontekstu, tęsiama kitu kūriniu.
- Ankstesnis siužeto įvykis pateiktas kaip vėlesnio pasekmė; vieno žmogaus atvejis – kaip visos epochos įrodymas.
- Citatų nebuvimas pats savaime nėra klaida: NŠA jų skaičiaus nenustato.

## 5. KALBOS LENTELĖS (klaidų skaičius → taškai)

```
Taškai      7      6      5      4      3       2       1       0
A KURSAS
gr          0–1    2–3    4–5    6–7    8–9     10–11   12–13   14+
rš          0–1    2–3    4–5    6–8    9–10    11–13   14–15   16+
v           0–2    3–4    5–6    7–8    9–10    11–12   13–14   15+
st          0–2    3–4    5–7    8–10   11–13   14–16   17–19   20+
B KURSAS
gr          0–2    3–4    5–6    7–9    10–11   12–13   14–15   16+
rš          0–2    3–4    5–7    8–10   11–13   14–15   16–17   18+
v           0–3    4–5    6–7    8–9    10–11   12–13   14–16   17+
st          0–3    4–6    7–9    10–12  13–15   16–18   19–21   22+
```

APIMTIS: minimumas A – 450, B – 400 žodžių. Už trūkstamus žodžius iš bendros sumos atimama:
1–10: 0; 11–30: 1; 31–50: 2; 51–70: 3; 71–90: 4; 91–110: 5; 111–130: 6; 131–150: 7.
Mažiau nei 300 (A) ar 250 (B) žodžių – vertinamas tik turinys.


## 6. KAIP SKAIČIUOTI KALBOS KLAIDAS

VIENA KLAIDA
- Ta pati žodyno ar stilistinio žodyno klaida visame rašinyje; ta pati gramatikos klaida tame pačiame žodyje.
- Ta pati rašybos klaida toje pačioje šaknyje. Galūnių klaidos – atskiros.
- To paties įterpinio neskyrimas; ta pati citatos skyrybos klaida.
- Konstrukcija, neišskirta arba išskirta tik iš vienos pusės.
- Nelietuviškos kabutės ar raidės visame darbe.
Viename sakinyje – daugiausia viena st, nebent sakinys neproporcingai ilgas ir padrikas.
Jei kalbos klaida sukelia ir stiliaus trūkumą, žymėk tik kalbos klaidą. Jei klaidingas faktas, st nežymėk.

KLAIDOS, KURIAS LENGVA PRALEISTI
gr: galininkas po neigimo („neranda prasmę“); būti + įnagininkas („nori būti laimingu“); „yra pavyzdžiu“; padalyvis tam pačiam veikėjui („skaitant suprantame“, „rizikuojant gyvybe, žmogus stengiasi“ = rizikuodamas, „apibendrinant galiu teigti“); „kad suprasti“; „todėl, nes“; „vietoj to, kad“; tikslas su -imui („knygų skaitymui“); „dėka“, kai priežastis ne asmuo; „to pasėkoje“, „rezultate“, „įtakoje“; „apmąsto apie“, „domisi apie“, „požiūris apie“; „yra apie“; „sąlygose“; „pagrinde“; „tuo tarpu kai“; nesuderintas kūrinio pavadinimas; „psichologiškas romanas“; „lyriniui“; nutolęs pažyminys ar „kuris“ sakinys.
Žodynas: ypatingai, pilnai, aplamai, bendrai (= apskritai), pakankamai (= gana), naudoja (= vartoja), iššaukia (= sukelia), sekantis, titulinis veikėjas, pergyventi (= jaudintis), pasimesti (= sutrikti), kažkas (= kas nors), kažkada (= kada nors), pastarasis (kai kalbama apie vieną), vieningas (= vienodas), jo (= savo).
rš: „V. M. Putinas“, „J. T. Vaižgantas“; „II-os pusės“; įvardžiuotinių formų nosinės.
v: neskirtas šalutinis sakinys; „tačiau“ ar „taip pat“ išskirtas kaip įterpinys; kablelis vietoj brūkšnio priešpriešoje be jungtuko; daugtaškis vietoj <…> citatos viduryje; dvitaškis prieš citatą, kuri yra sakinio dalis; taškas citatos, įeinančios į sakinį, viduje; „Anot X: „…““.
st: tapatumo ar kitos logikos pažeidimas; prieštaravimas; netikslus žodis ar junginys; ne to stiliaus žodis; supainioti paronimai; trūkstamas žodis; prieveiksmis prie daiktavardžio („slapčia veikimas“ = slaptas veikimas); neužbaigta ar neaiški mintis; žodžių perteklius; tapačios frazės kartojimas.

NELAIKYTI KLAIDA
- Atskirai parašytas „ne“, kai sakinyje yra priešprieša: „ne užgesina, o pažadina“.
- Prie sakinio priderintas pavadinimas: Maironio „Vakare“, Žemaitės „Marčioje“.
- Pasirenkamoji skyryba: dalyvinės, pusdalyvinės ir padalyvinės aplinkybės; kaip, lyg, tarsi grupės; „nors ir“, „kad ir“ grupės; kablelis po „pavyzdžiui“, kai tai jungiamasis žodis.
- <…> citatos pradžioje ar pabaigoje; didžioji raidė įpintoje citatoje.
- Abstraktų daugiskaita (patirtys, požiūriai); „jų tarpe“; „tuo tarpu“ gretinant; apibendrinant kaip įterpinys arba „apibendrinant galima teigti“; dalinti, mokinti, pačio.
- Galininkas su bendratimi po neigiamo veiksmažodžio („negali suprasti save“ tipo sakiniai).
- „Šis kūrinys pasižymi…“, „kūrinyje pasakojama“.
- Sakinys, kurį tik galima pasakyti sklandžiau, banalesnis apibendrinimas, ryškesnis vaizdas. Stiliaus trūkumas – tik labai aiškus dalykas.
- Pagrįstas, bet tau neįprastas teksto skaitymas nėra int, arg ar F2.
Jei nesi tikras, kad tai klaida, dėk į ABEJOTINA ir į skaičių neįtrauk.

## 7. PROJEKTO TAISYKLĖS (taškų nekeičia)

Tai ne NŠA kriterijai. Tikrink tik tada, kai žinutėje yra eilutė PROJEKTO TAISYKLĖS: TAIP. Rašyk TAIP arba NE, balų dėl jų nemažink.
- Lygiai 4 pastraipos. A – 470–510, B – 420–460 žodžių.
- Dėstymo pastraipa prasideda teiginiu ir baigiasi mikroišvada.
- Nėra: „Šiame rašinyje“, „Remsiuosi“, „Teigiu, kad“, „verta paminėti“, „kaip žinome“, „nuo seno“, „atsakymas į klausimą yra toks“, „tai nėra tik X, tai Y“.
- Nėra sakinių, kurie skamba kaip vertimas arba tiktų bet kuriam rašiniui.
