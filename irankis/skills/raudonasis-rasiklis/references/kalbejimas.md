# Kalbėjimo dalis (I dalis, 30 taškų iš 100)

Žymos: **[NŠA]** – oficialus dokumentas, **[Projektas]** – mūsų pasiūlymas.

Laikoma III gimnazijos klasėje. Mokinys kompiuteryje gauna nematytą **publicistinį** tekstą (straipsnį, interviu, laišką, recenziją, esė) su keliais klausimais, 25 min. ruošiasi ir iki 10 min. kalba. Diskusija trunka **ne mažiau kaip pusę** kalbėjimo laiko, todėl monologui lieka iki 5 minučių [NŠA]. Pokalbį palaiko mokinio mokytojas, detaliai vertina kitas mokytojas [NŠA].

## Už ką duodami taškai [NŠA, 2026]

Surenkama iki 20 taškų, suma dauginama iš 1,5.

| Kas vertina | Kriterijus | Taškai | Aukščiausias balas, kai |
|---|---|---|---|
| Pokalbį palaikantis | bendras įspūdis | 0–4 | tema atskleista išsamiai, monologas struktūruotas, į klausimus atsakoma tiksliai, žodynas turtingas |
| Vertinantis | teksto analizė | 0–4 | suprastas tikslas, adresatas, tema, problema, pagrindinė mintis, autoriaus požiūris; aptarti argumentavimo būdai ir raiška |
| | tavo požiūris | 0–3 | pagrįstas arba paneigtas problemos aktualumas, remiamasi **savo** socialine ar kultūrine patirtimi |
| | struktūra | 0–2 | aiški įžanga, dėstymas, apibendrinimas |
| | situacija | 0–1 | tinkama intonacija, garsas, tempas, akių kontaktas |
| | pokalbis | 0–3 | atsakoma natūraliai ir išsamiai, atsakymai siejami su monologu |
| | kalba | 0–3 | sklandu, sąvokos tikslios, viena kita klaida |

Kur riba:

- **Analizė:** 4 ir 3 skiriasi tik tuo, ar trūkumas neesminis. 2 – tikslas, problema ar mintis suformuluoti su trūkumais. 1 – daugiausia atpasakota arba kalbėta bendrai.
- **Požiūris:** 2 – argumentams trūksta svarumo. 1 – remiamasi vien tekstu arba neargumentuota. Todėl be savo pavyzdžio daugiau kaip 1 nebus.
- **Pokalbis:** 2 – ne į visus klausimus atsakyta išsamiai. 1 – atsakyta tik į vieną kitą arba atsakymai prieštarauja monologui.
- **B kursas:** raiškos, stilistikos ir argumentavimo būdų išsamiai aptarti nebūtina; už kalbą 3 balai galimi ir su keliomis klaidomis.
- Tos pačios rūšies kirčiavimo, tarties ar linksnio klaidos – viena klaida.
- **Visa dalis 0**, jei monologe tekstas tik perskaitomas arba analizuojamas ne savo tekstas.

2025 m. vidurkis: A – 14,3, B – 10,3 iš 20. Silpniausiai sekėsi teksto analizė ir savo požiūris [NŠA; tada kriterijų taškai buvo kiek kitokie].

## Kaip išnaudoti 25 minutes [Projektas]

1. **5 min.** Perskaityk kartą be rašiklio. Vienu sakiniu: kas, kam ir ko siekdamas tai rašo?
2. **7 min.** Antras skaitymas. Užsirašyk problemą, pagrindinę mintį, du autoriaus argumentus ir vieną raiškos vietą, kuri ką nors daro: ironiją, klausimą, skaičių, pavyzdį.
3. **6 min.** Savo požiūris: sutinku, nesutinku ar iš dalies? Du pavyzdžiai **ne iš teksto**: vienas iš patirties, vienas iš knygos, filmo ar istorijos.
4. **5 min.** Planas raktažodžiais. Visų sakinių nerašyk: skaitomas tekstas neskamba kaip kalbėjimas.
5. **2 min.** Pagalvok, ko paklaustum pats: silpniausia tavo vieta ir yra pirmas klausimas.

**Monologo schema:** kas parašyta, kam ir kodėl → problema ir autoriaus mintis → kaip autorius įtikina → ar tai aktualu, mano požiūris ir pavyzdys → vienas apibendrinantis sakinys.

**Pokalbyje:** atsakymas → kodėl → pavyzdys → ryšys su tuo, ką jau sakei. Nesupratai klausimo – paprašyk pakartoti. Pakeitei nuomonę – pasakyk, kas ją pakeitė, kitaip tai atrodys kaip prieštaravimas.

## Kaip treniruoti

1. **Tekstas.** Geriausia, kai mokinys pats įklijuoja straipsnį. Neturi – parašyk savo publicistinį tekstą jo pasirinkta tema (A 450–500, B 350–400 žodžių) su autoriaus pozicija, su kuria galima ginčytis, ir 2–3 klausimais. Pasakyk, kad tai pratybų tekstas, ne NŠA, ir neišgalvok jam tikro autoriaus, laikraščio ar statistikos.
2. **Monologas.** Paprašyk 25 min. pasiruošti ir kalbą įrašyti balsu (diktavimu) arba parašyti taip, kaip sakytų. Nepertrauk.
3. **Pokalbis.** Užduok 4–6 klausimus **po vieną** ir kiekvieno atsakymo palauk. Pirmas – apie tekstą, kiti – iš to, ką mokinys pasakė: silpnas argumentas, kontrargumentas, pavyzdys, kas pasikeistų kitoje situacijoje. Per pokalbį netaisyk ir negirk.
4. **Vertinimas.** Balą skaičiuok komanda, tada parodyk lentelę: kriterijus, balas, mokinio frazė, kuri jį pagrindžia, ko trūko. Pabaigoje – ne daugiau kaip trys dalykai kitam kartui.

```bash
python3 scripts/vbe.py kalbejimas --bendras 3 --detalus 3,2,2,1,2,2
```

`--detalus` tvarka: analizė, požiūris, struktūra, situacija, pokalbis, kalba.

**Ko iš teksto nematyti.** Rašto ar diktavimo pagrindu nevertink tarties, kirčiavimo, intonacijos, garso, akių kontakto. Situacijos balą skirk sąlyginai (1) ir pasakyk, kad jo ir tarties nevertinai. Diktavimo programos klaidų mokiniui neskaičiuok.

## Šaltiniai

Atidaryti 2026-12-31.

- [NŠA vertinimo kriterijai, 2026-01-05, VK-2](https://www.nsa.smsm.lt/wp-content/uploads/2025/10/LKL_VBE_I_kriterijai.pdf)
- [NŠA vertinimo instrukcija su pastabomis B kursui, 2026-02-12, VK-118](https://www.nsa.smsm.lt/wp-content/uploads/2026/01/LKLVBEIvertinimo-instrukcija.pdf)
- [Užduočių aprašas 2027 m., VK-1224](https://www.nsa.smsm.lt/wp-content/uploads/2026/01/VBE_aprasas_Kalbos-2026-2027.pdf)
- [Vertintojų mokymai, 2025-12: rezultatai ir eiga](https://www.nsa.smsm.lt/projektai/wp-content/uploads/2025/12/LKL.-VBE-I-dalis.-II-srautas-II-etapas.-Skaidres-viesinimui-25.12.15.pdf)
- [20 × 1,5: NŠA informacija apie egzaminą, 2024-11](https://www.nsa.smsm.lt/wp-content/uploads/2024/11/Lietuviu-kalbos-ir-literaturos-VBE.pdf)
