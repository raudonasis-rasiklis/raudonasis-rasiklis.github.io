# Raudonasis rašiklis: atsisiųsk ir įdiek

Aiškiau pamatyti? [Vaizdo pamoka, 85 s](https://github.com/raudonasis-rasiklis/raudonasis-rasiklis.github.io/raw/main/ATSISIUSTI/vaizdo-pamoka.mp4). Claude langai joje atkurti, tad mygtukai gali šiek tiek skirtis.

Du būdai. **Pirmas geresnis: įrankis pats atsinaujina.** Antras parodytas vaizdo pamokoje. Abu kartu nereikalingi.

Abiem pirma [claude.ai](https://claude.ai) įjunk **Settings → Capabilities → Code execution and file creation** (naujame lange – „Create and edit files“). Be šito įrankis neveiks.

# A būdas: atsinaujina pats

1. Kompiuterio ar telefono **naršyklėje** atidaryk [claude.ai/plugins](https://claude.ai/plugins) ir prisijunk. Nemokama paskyra tinka.
2. **Add → Add marketplace**. Įklijuok ir patvirtink:

   ```
   raudonasis-rasiklis/raudonasis-rasiklis.github.io
   ```
3. Atsiradusiame sąraše prie „Raudonasis rašiklis“ spausk **Add** (arba **+**).
4. Šio šaltinio meniu **…** įjunk **Sync automatically**, jei dar neįjungta.

Viskas. Naujos versijos ateis pačios, ir telefono programėlėje. Nori iškart – tame pačiame meniu spausk **Check for updates**.

Neranda „Add marketplace“ ar rodo klaidą – naudok B būdą.

# B būdas: ZIP failas

## 1. Atsisiųsk

### ➜ [ATSISIŲSTI raudonasis-rasiklis.zip](https://github.com/raudonasis-rasiklis/raudonasis-rasiklis.github.io/raw/main/ATSISIUSTI/raudonasis-rasiklis.zip)

„GitHub“ paskyros nereikia. Failo **neišpakuok**: Claude reikia paties ZIP. Jei „Safari“ jį išpakavo pats, atsisiųsk su „Chrome“ arba suspausk aplanką atgal.

## 2. Prisijunk prie Claude

Atidaryk [claude.ai](https://claude.ai) ir prisijunk su „Google“, „Apple“ arba el. paštu. Neturi paskyros – ji sukuriama ten pat, nemokama tinka.

## 3. Įjunk failų kūrimą

Žr. puslapio pradžią: **Settings → Capabilities**.

## 4. Įkelk

1. Šone spausk **Plugins** (arba atidaryk [claude.ai/plugins](https://claude.ai/plugins)).
2. **Add → Upload plugin**.
3. Pasirink `raudonasis-rasiklis.zip`. Jis atsiras skiltyje „Your plugins“.

Jei šone vietoj „Plugins“ matai **Customize**: Customize → Skills → + → Create skill → Upload a skill.

## Kaip atnaujinti ZIP

ZIP pats neatsinaujina. Kai atsiras nauja versija, Claude vertindamas rašinį apie ją pasakys, jei turi ryšį. Pasitikrinti gali ir pats: parašyk „kokia tavo versija?“ ir palygink su [naujausia](versija.json).

1. Skiltyje „Your plugins“ atidaryk „raudonasis-rasiklis“ ir jo meniu spausk **Remove**.
2. Atsisiųsk ZIP iš naujo ir įkelk kaip pirmą kartą.

Pokalbiai nedingsta. Nenori to kartoti – pereik prie A būdo, o senąjį pašalink.

# Išbandyk

Naujame pokalbyje parašyk:

> Įvertink mano rašinį. B kursas, interpretavimas. Užduotis: … Tekstas: … Rašinys: …

Daugiau pavyzdžių ir ką jis moka – [KA-MOKA.md](KA-MOKA.md).

# Jei neveikia

| Kas nutiko | Ką daryti |
|---|---|
| Įkėlimas nepavyksta | Įkelk patį ZIP, ne išpakuotą aplanką ir ne visą repozitoriją (mygtukas „Code“ atsiunčia ją) |
| Nėra „Plugins“ ar įkelti neleidžia | Įmonės ar mokyklos paskyroje tai gali būti išjungęs administratorius. Naudok asmeninę |
| Claude įrankio nenaudoja | Patikrink 3 žingsnį, tada parašyk „naudok Raudonąjį rašiklį“ |
| Claude sako, kad nėra ryšio su GitHub | Įrankyje yra privalomų kūrinių konspektai ir laisvi jų tekstai, kitus jis pasiima iš GitHub. „Claude“ nustatymuose: Settings → Capabilities → įjunk „Allow network egress“. Mokyklos paskyroje tai daro administratorius |
| Claude mato du „Raudonuosius rašiklius“ | Įdiegei abiem būdais. Pašalink tą, kurį įkėlei kaip ZIP |
| Turi senąjį „vbe-literatura“ | Pašalink jį ir įkelk šį. Tai tas pats įrankis nauju pavadinimu |

[Oficiali Claude instrukcija](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

# Claude Code

```
/plugin marketplace add raudonasis-rasiklis/raudonasis-rasiklis.github.io
/plugin install raudonasis-rasiklis@raudonasis-rasiklis
```

Kad atsinaujintų pats: `/plugin` → Marketplaces → raudonasis-rasiklis → įjunk auto-update. Reikia Python 3. Arba be papildinio: išpakuok ZIP į `~/.claude/skills/`, kad būtų `~/.claude/skills/raudonasis-rasiklis/SKILL.md`.

Naudojimo sąlygos: [LEGAL.md](../LEGAL.md).
