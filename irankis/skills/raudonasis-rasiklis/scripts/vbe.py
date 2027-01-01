#!/usr/bin/env python3
"""VBE įrankis: kūrinių paieška, rašinio patikra, citatos, balai, versija. Tik standartinė biblioteka."""
import argparse
import collections
import concurrent.futures
import difflib
import functools
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.stdout.reconfigure(encoding="utf-8")   # Windows konsolė kitaip lūžta ties „ė“

RIBA = {"A": 450, "B": 400}          # minimumas; iki tiek žodžių vertinama kalba
TIK_TURINYS = {"A": 300, "B": 250}   # mažiau – vertinamas tik turinys
SIEKIAMA = {"A": (470, 510), "B": (420, 460)}
# Didžiausias klaidų skaičius 7, 6, 5, 4, 3, 2, 1 taškui (NŠA, VK-470, 2026-05-18)
LENTELES = {
    "A": {"gr": (1, 3, 5, 7, 9, 11, 13), "rš": (1, 3, 5, 8, 10, 13, 15),
          "v": (2, 4, 6, 8, 10, 12, 14), "st": (2, 4, 7, 10, 13, 16, 19)},
    "B": {"gr": (2, 4, 6, 9, 11, 13, 15), "rš": (2, 4, 7, 10, 13, 15, 17),
          "v": (3, 5, 7, 9, 11, 13, 16), "st": (3, 6, 9, 12, 15, 18, 21)},
}
TURINIO_MAX = (4, 7, 3, 2)
ATIMTI = ((10, 0), (30, 1), (50, 2), (70, 3), (90, 4), (110, 5), (130, 6), (150, 7))


def skaityk(kelias):
    return unicodedata.normalize("NFC", pathlib.Path(kelias).read_text(encoding="utf-8-sig"))


def be_antrastes(txt):
    return re.sub(r"\A---\n.*?\n---\n", "", txt, flags=re.S)


def duomenys(vardas):
    p = ROOT / "data" / f"{vardas}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []


def paprastai(s):
    s = unicodedata.normalize("NFD", (s or "").lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def bauda(kursas, zodziai):
    truksta = RIBA[kursas] - zodziai
    if truksta <= 0:
        return 0
    return next((b for iki, b in ATIMTI if truksta <= iki), None)


# ---------------------------------------------------------- biblioteka
# Įrankyje yra tik privalomų kūrinių konspektai ir tekstai. Visi kiti – viešoje repozitorijoje.
REPO = "https://github.com/raudonasis-rasiklis/raudonasis-rasiklis.github.io"
BE_RYSIO = f"RYŠIO SU GITHUB NĖRA: turiu tik privalomus kūrinius. Visi kiti – {REPO}"


def atsiusk(url, sek=8):
    import urllib.request
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=sek) as ats:
        return ats.read(5_000_000).decode("utf-8", "replace")


def vienas_failas(kelias):
    """Vienas failas be git. „Claude“ aplinkoje leidžiamas github.com, o raw nukreipia kitur, todėl yra ir puslapio kelias."""
    try:
        return atsiusk(f"{REPO}/raw/main/{kelias}")
    except (OSError, ValueError):
        pass
    try:
        m = re.search(r'"rawLines":(\[.*?\]),"styling', atsiusk(f"{REPO}/blob/main/{kelias}?plain=1"), re.S)
        return "\n".join(json.loads(m.group(1))) + "\n" if m else None
    except (OSError, ValueError):
        return None


@functools.lru_cache(None)
def biblioteka():
    """Aplankas su visais konspektais ir tekstais iš GitHub (laikomas parą) arba None, jei ryšio nėra."""
    kur = pathlib.Path(tempfile.gettempdir()) / "raudonasis-rasiklis-biblioteka"
    zyma = kur / "data/tekstai.json"
    if zyma.exists() and time.time() - zyma.stat().st_mtime < 86400:
        return kur
    laikinas = pathlib.Path(tempfile.mkdtemp(prefix="rasiklis-"))
    try:
        nauja = laikinas / "b"
        try:
            for k in (["clone", "-q", "--depth", "1", "--filter=blob:none", "--sparse", REPO, str(nauja)],
                      ["-C", str(nauja), "sparse-checkout", "set", "konspektai", "tekstai", "data"]):
                subprocess.run(["git", *k], check=True, capture_output=True, timeout=60, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
        except (OSError, subprocess.SubprocessError):
            shutil.rmtree(nauja, ignore_errors=True)
            keliai = [k["file"] for k in duomenys("konspektai") + duomenys("tekstai")] + ["data/tekstai.json"]
            if vienas_failas(keliai[-1]) is None:
                return None
            with concurrent.futures.ThreadPoolExecutor(8) as ex:
                for k, t in zip(keliai, ex.map(vienas_failas, keliai)):
                    if t is None:
                        return None
                    (nauja / k).parent.mkdir(parents=True, exist_ok=True)
                    (nauja / k).write_text(t, encoding="utf-8")
        if not (nauja / "data/tekstai.json").exists():
            return None
        shutil.rmtree(kur, ignore_errors=True)
        try:
            shutil.move(str(nauja), str(kur))
        except OSError:
            return None
        return kur
    finally:
        shutil.rmtree(laikinas, ignore_errors=True)


def rodyk_biblioteka(a):
    b = biblioteka()
    print(f"Visi konspektai ir laisvi tekstai: {b}\nIeškoti: grep -rn \"žodis\" {b}/tekstai" if b else BE_RYSIO)


# ---------------------------------------------------------- konspektas
def konspektas(a):
    q = a.uzklausa.strip()
    zodziai = re.findall(r"\w+", paprastai(q))
    visi = duomenys("konspektai")
    vardas = lambda k: pathlib.PurePosixPath(k["file"]).stem
    rasta = [k for k in visi if vardas(k) == q.removesuffix(".md")] or [k for k in visi if zodziai and all(
        z in paprastai(" ".join((vardas(k), k["autorius"], k["kurinys"], k.get("tinka_ir", "")))) for z in zodziai)]
    if len(rasta) == 1:
        f = rasta[0]["file"]
        p = ROOT / f
        if not p.exists():
            p = (biblioteka() or ROOT) / f
        if p.exists():
            print(f"[{p}]\n{skaityk(p)}")
        else:
            print(f"{BE_RYSIO}\nŠis konspektas: {REPO}/blob/main/{f}\nJo turinio neatkurk iš atminties.")
    elif rasta:
        print("Tinka keli:")
        for k in rasta:
            print(f"- {vardas(k)}: {k['autorius']}. {k['kurinys']}")
    else:
        print("Tokio konspekto nėra. Kūrinį ir nuorodas rodo komanda rask.")


# ---------------------------------------------------------------- rask
def rask(a):
    irasai = [dict(r, _programa=True) for v in ("lietuviu_autoriai", "pasaulio_autoriai") for r in duomenys(v)]
    irasai += duomenys("papildomi_9_10")
    if a.privalomi:
        rasta = [r for r in irasai if r.get("statusas") == "privalomas" and a.privalomi in r.get("kursas", "")]
    else:
        zodziai = paprastai(a.uzklausa).split()
        if not zodziai:
            sys.exit("Nurodyk autorių ar kūrinį arba --privalomi A|B")
        rasta = [r for r in irasai if all(z in paprastai(" ".join(
            str(r.get(k) or "") for k in ("autorius", "autorius_orig", "kurinys", "kurinys_orig"))) for z in zodziai)]
    if not rasta:
        print("Programos sąraše nerasta. Remtis galima ir kitu kūriniu: kultūrinės patirties sąrašas atviras.")
        return
    prieiga, tekstai, saltiniai = duomenys("prieiga"), duomenys("tekstai"), duomenys("saltiniai")
    konspektai = collections.defaultdict(list)
    for k in duomenys("konspektai"):
        konspektai[k["autorius"]].append(k)
    rodyta = set()
    for r in rasta:
        kl = r["klase"]
        kursas = f", {r['kursas']} kursas, {r['statusas']}" if r.get("_programa") else ", tinka kultūrinei patirčiai"
        print(f"\n## {r['autorius']}. {r['kurinys']}  ({kl} kl.{kursas})")
        if r.get("epocha"):
            print(f"Epocha: {r['epocha']}")
        if r.get("mires") or r.get("gimes"):
            print(f"Autorius: {r.get('gimes') or '?'}–{r.get('mires') or ''}")
        for v in r.get("vertimas_lt") or []:
            print(f"Vertė: {v.get('vertejas')} ({v.get('metai') or 'metai nežinomi'})")
        if a.privalomi:
            continue
        for n in prieiga:
            if n["autorius"] == r["autorius"] and n["kurinys"] == r["kurinys"]:
                zyma = "" if n.get("patikrinta") else " [nuoroda netikrinta]"
                print(f"- {n['tipas']}: {n['url']} ({n['saltinis']}){zyma}")
        if r["autorius"] in rodyta:
            continue
        rodyta.add(r["autorius"])
        for t in tekstai:
            if t["autorius"] == r["autorius"]:
                yra = (ROOT / t["file"]).exists()
                print(f"- Visas laisvas tekstas „{t['kurinys']}“: " + (t["file"] if yra else f"{REPO}/blob/main/{t['file']} (failą atsiunčia komanda biblioteka)"))
        for k in konspektai.get(r["autorius"], []):
            print(f"- Konspektas „{k['kurinys']}“: python3 scripts/vbe.py konspektas {pathlib.PurePosixPath(k['file']).stem}")
        for s in saltiniai:
            if s["autorius"] == r["autorius"]:
                print(f"- Apie autorių: {s['url']}")


# ------------------------------------------------------------- tikrink
SPASTAI = [
    ("gr", r"todėl,? nes", "todėl, kad… arba nes…"),
    ("gr", r"kad \w+(?:yti|ėti|oti|uoti|auti|inti|asti|esti|usti|kti|pti)\b(?! (?:reikia|galima|verta|svarbu|būtina))", "ar ne „kad“ + bendratis (= kad + tariamoji)?"),
    ("gr", r"vietoj to,? kad", "užuot + dalyvis"),
    ("gr", r"tuo tarpu,? kai", "o, bet"),
    ("gr", r"\w+ (?:pasėkoje|įtakoje|rezultate)\b", "dėl"),
    ("gr", r"\bdėka\b", "tik kai priežastis asmuo"),
    ("gr", r"sąlygose\b", "tokiomis sąlygomis"),
    ("gr", r"\bpagrinde\b", "daugiausia"),
    ("gr", r"\b(?:visumoje|bendrai|aplamai)\b", "apskritai"),
    ("gr", r"\bypatingai\b", "ypač"),
    ("gr", r"\bpilnai\b", "visiškai"),
    ("gr", r"\bpakankamai\b", "gana (jei ne „užtektinai“)"),
    ("gr", r"\bsekan(?:tis|ti|čio|čios|čiu|čią|tį)\b", "kitas, toks"),
    ("gr", r"\b(?:pa)?naudoja\w*", "vartoja (žodį, metaforą)"),
    ("gr", r"\biššauk\w+", "sukelia"),
    ("gr", r"\bvardan\b", "dėl"),
    ("gr", r"\b(?:kad|idant) (?:iš|į|su|pa|ap|at|nu|pri|už|per)\w*(?:avus|ėjus|ojus|inus|tus|dus|kus|gus)\b", "tikslas: kad + tariamoji (kad suprastų)"),
    ("gr", r"\b(?:jei|jeigu) \w+(?:yti|ėti|oti|uoti|auti|inti|asti|elgti|imti)\b", "jei + asmenuojama forma (jei sakytume)"),
    ("gr", r"\w+ (?:bėgyje|laikotarpyje)\b", "per (metus)"),
    ("gr", r"\btame (?:tarpe|skaičiuje)\b", "tarp jų, iš jų"),
    ("gr", r"\b(?:esmė|reikalas|dalykas|problema) tame\b", "esmė ta, kad"),
    ("gr", r"\b(?:principe|tikrumoje)\b", "iš esmės, iš tikrųjų"),
    ("gr", r"\b(?:kartas nuo karto|laikas nuo laiko)\b", "kartais, retkarčiais"),
    ("gr", r"(?<!\bsu )\b\w+ pagalba\b", "jei priemonė: metafora (ne „metaforos pagalba“)"),
    ("gr", r"\b(?:yra|nėra|buvo) apie\b", "kalbama apie"),
    ("gr", r"\bšiai dienai\b", "iki šiol"),
    ("gr", r"\b(?:pergyven|pasimet|atsiek|apjung|pašvęs|praanaliz)\w*", "jaudintis, sutrikti, pasiekti, sujungti, skirti, išanalizuoti"),
    ("gr", r"\b(?:išsireišk|išsireiškim)\w*|\btaipogi\b|\bliteraliai\b|\bpasėk\w+", "pasakyti, posakis; taip pat; tiesiog; padarinys"),
    ("gr", r"\btitulin\w+ veikėj\w+", "pagrindinis veikėjas"),
    ("gr", r"\bpastar(?:asis|oji|ojo|osios|ajam|ajai|ąjį|ąją)\b", "jis, šis, jei minėtas vienas"),
    ("gr", r"\b(?:sutinkam|stebim)\w+", "jei „yra, pasitaiko, matoma“, rašyk taip"),
    ("gr", r"\b(?:stat|pakel)\w+ klausim\w+", "kelia, iškelia klausimą"),
    ("gr", r"\bkaip taisyklė\b|\bkas (?:liečia|link)\b|\bmatomai\b", "paprastai; dėl, apie; matyt"),
    ("gr", r"\b(?:yra|buvo|būti|bus|jaustis|jaučiasi) \w+(?:u|ais|omis)\b", "būsena vardininku? (nori būti laimingas)"),
    ("gr", r"\b(?:apmąst|svarst|domi)\w* apie\b", "apmąsto ką, domisi kuo"),
    ("gr", r"\bpožiūr\w+ apie\b", "požiūris į ką"),
    ("gr", r"\b(?:kažkas|kažką|kažkada|kažkur|kažkoks|kažkokia)\b", "kas nors, kada nors, jei neapibrėžta"),
    ("gr", r"\bdėl ko\b", "ar tinka reikšmė?"),
    ("rš", r"\bV\. ?M\. ?Putin\w+|\bJ\. ?T\. ?Vaižgant\w+", "V. Mykolaitis-Putinas, J. Tumas-Vaižgantas"),
    ("rš", r"\b[IVX\d]+-(?:os|as|o|ą|oje|ame|ų)\b", "II pusės, XX a."),
    ("v", r"(?i:\b(?:anot|pasak|kaip (?:rašo|teigia|sako)))[^.:„]{1,50}:\s*„", "po „anot“ dvitaškio nereikia"),
    ("v", r", (?:tačiau|taip pat),", "„tačiau“, „taip pat“ kaip įterpiniai neskiriami"),
    ("v", r"(?<![,;:–(„])(?<!\b[Kk]ai)(?<!\b[Ii]r)(?<!\bar)(?<!\bbet)(?<!\btik)(?<!\bnet)(?<!\bo)(?<!\bį)(?<!\bsu)(?<!\bbe)(?<!\bper)(?<!\bapie)(?<!\biš)(?<!\bprie)(?<!\bdėl)(?<!\bant)(?<!\bpo)(?<!\bnuo)(?<!\buž)(?<!\bpro)(?<!\btaip)(?<!\bvien)(?<!\bypač)(?<!\bnebent)(?<=\w)\s(?:kad|jog|nes|kuris|kuri|kurie|kurios|kurio|kurią|kurį|kuriame|kurioje|jei|jeigu|nors)\b", "ar nereikia kablelio prieš šalutinį sakinį?"),
    ("v", r"\.“\.", "du taškai"),
    ("v", r"[^:.!?…] „[^“]*\.“", "įpintos citatos viduje taško nereikia"),
]
# Ne klaidos: rodoma atskirai, kad vertintojas į balą neįtrauktų. Paaiškinimai – references/vengtini-zodziai.md
KLISES = [
    (r"\b(?:nuo seno|nuo senų laikų|nuo senų senovės|visais laikais|nuo neatmenamų laikų)\b", "pradėk nuo to, kas klausime sudėtinga"),
    (r"\bši(?:ų dienų|uolaikin\w+|andienin\w+) (?:visuomen|pasaul|žmo)\w+|\bgyvename (?:pasaulyje|laikais|visuomenėje)\b", "konkretus reiškinys: kas, kur, kada"),
    (r"\bšiame rašinyje\b|\b(?:savo )?rašinyje (?:aptarsiu|remsiuosi|nagrinėsiu)\b|\bremsiuosi\b", "iškart teiginys"),
    (r"\b(?:verta|svarbu|būtina|reikia) (?:paminėti|pabrėžti|pažymėti|atkreipti dėmesį)\b", "išbrauk, palik mintį"),
    (r"\b(?:kaip (?:visi )?žinome|kiekvienas žino|visi žino|žmonės (?:teigia|sako))\b", "kas ir kuo remdamasis"),
    (r"\b(?:puikiai|meistriškai|nuostabiai) (?:atskleidžia|parodo|pavaizduoja|perteikia)\b", "kuo atskleidžia ir ką tai keičia"),
    (r"\b(?:priverčia|verčia|skatina) (?:\w+ )?susimąstyti\b", "kokį klausimą palieka"),
    (r"\b(?:turime|privalome|turėtume) (?!omeny)\w+ti\b", "išvada, ne pamokslas"),
    (r"\b(?:vykd|atliek|atlik)\w+ \w+(?:imą|ymą)\b", "vienas veiksmažodis"),
    (r"\bnėra tik \w+[,–— ]+(?:tai|bet)\b", "sakyk teigiamai ir įrodyk"),
]
APIBENDRINIMAI = r"\b(?:vis(?:i|os|ada|ur|us|as|ų|iems|oms|uomet)|dauguma|daugum(?:os|ą|ai)|dažniausiai|niekad\w*|nieka[ms]|tik|vien|kiekvien\w+|neabejotinai)\b"


def aplink(txt, m, n=32):
    s = txt[max(0, m.start() - n):m.end() + n].replace("\n", " ")
    return "…" + s + "…"


def tikrink(a):
    txt = skaityk(a.failas).strip()
    zodz = [(m.start(), m.end()) for m in re.finditer(r"\S+", txt)]
    zenklai = sum(1 for s, e in zodz if not re.search(r"\w", txt[s:e]))
    n, k = len(zodz), a.kursas
    # pastraipą skiria tuščia eilutė arba įtrauka; jei nėra nei vienos – kiekviena eilutė
    rx = r"\n\s*\n|\n(?=[ \t]{2,}\S)"
    pastr = [p for p in re.split(rx if re.search(rx, txt) else r"\n", txt) if p.strip()]
    print(f"KURSAS {k}. Žodžių: {n} (kaip „Word“; iš jų {zenklai} atskiri brūkšniai ar ženklai). Šį skaičių duok komandai balai.")
    if any(len(p.split()) < 12 for p in pastr):
        print("DĖMESIO: yra labai trumpa pastraipa. Jei tai antraštė ar ne rašinio dalis, išimk ją ir paleisk iš naujo.")
    b = bauda(k, n)
    if n < TIK_TURINYS[k]:
        print(f"Mažiau nei {TIK_TURINYS[k]}: vertinamas tik turinys.")
    elif b:
        print(f"Trūksta {RIBA[k] - n} iki {RIBA[k]}: atimama {b}.")
    print(f"Pavyzdinio rašinio siekis {SIEKIAMA[k][0]}–{SIEKIAMA[k][1]} (mokiniui neprivaloma).")
    for i, p in enumerate(pastr, 1):
        sak = [s for s in re.split(r"(?<=[.!?…])[“”\"]?\s+(?=[„A-ZĄČĘĖĮŠŲŪŽ])", p.strip()) if s]
        ilgi = [s for s in sak if len(s.split()) > 35]
        print(f"  {i} pastraipa: {len(p.split())} žodž., apie {len(sak)} sak.")
        for s in ilgi:
            print(f"    ilgas ({len(s.split())} žodž.): {s[:70]}…")
    riba = len(txt)
    if n > RIBA[k]:
        riba = zodz[RIBA[k] - 1][1]
        print(f"KALBOS RIBA ({RIBA[k]}-as žodis): „…{txt[max(0, riba - 70):riba]}“. Toliau vertinamas tik turinys.")
    kalba = txt[:riba]

    print("\nRAŠMENYS")
    svet = sorted({c for c in txt if c.isalpha() and not unicodedata.name(c, "").startswith("LATIN")})
    if svet:
        for m in re.finditer(r"\w*[" + "".join(svet) + r"]\w*", txt):
            print(f"  ne lotyniška raidė žodyje: {m.group()} ({', '.join(unicodedata.name(c, '?') for c in m.group() if c in svet)})")
    if re.search(r"[\"«»]|“[^\s.,;:!?)–]|(?<!\w)''", txt):
        print("  yra nelietuviškų kabučių; lietuviškos: „…“")
    if txt.count("„") != txt.count("“"):
        print(f"  atidarytų kabučių „ yra {txt.count('„')}, uždarytų “ yra {txt.count('“')}")
    print("  patikrinta")

    print("\nKANDIDATAI (skriptas tik parodo vietą; ar klaida, spręsk pats)")
    for tipas, rx, kaip in SPASTAI:
        for m in re.finditer(rx, kalba, re.I if not rx.startswith("(?i:") and "[A" not in rx else 0):
            print(f"  {tipas}: {aplink(kalba, m)}  → {kaip}")
    print("\nKLIŠĖS IR TUŠTI ŽODŽIAI (ne klaidos, į klaidų skaičių NEĮTRAUKTI)")
    be_cit = re.sub(r"„[^“]*“", lambda x: " " * len(x.group()), txt)
    rasta = [(m, kaip) for rx, kaip in KLISES for m in re.finditer(rx, be_cit, re.I)]
    for m, kaip in rasta:
        print(f"  {aplink(txt, m)}  → {kaip}")
    if not rasta:
        print("  nerasta")
    print("\nPADALYVIAI IR PUSDALYVIAI: ar to paties veikėjo -dam-, kito -ant/-int?")
    for m in re.finditer(r"\b\w{2,}(?:ant|int|iant|antis|damas|dama|dami|damos|damasis|damiesi)\b", kalba):
        print(f"  {aplink(kalba, m)}")
    print("\nNEIGINIAI: ar papildinys kilmininko linksnio?")
    neig = []
    for m in re.finditer(r"\b(?:ne|nė)(?!t\b|tgi\b|gu\b|bent\b|s\b|i\b|vilt|rim|laim|igiam|paisant\b)[a-ząčęėįšųūž]{3,}(?:\s+[^\s.;:!?]+){0,4}", kalba):
        neig.append(re.sub(r"\s+", " ", m.group()))
    # rodomi tik tie, prie kurių yra galininką primenanti galūnė
    neig = [x for x in neig if re.search(r"(?<!\bį)(?<!\bper)(?<!\bapie)(?<!\bpro)(?<!\bprieš) \w+(?:ą|ę|į|us|es)\b", x)]
    print("  " + " | ".join(neig) if neig else "  įtartinų nėra")
    print("\nAPIBENDRINIMAI: ar kita rašinio vieta jiems neprieštarauja?")
    for m in re.finditer(APIBENDRINIMAI, re.sub(r"„[^“]*“", lambda x: " " * len(x.group()), txt), re.I):
        if re.search(r"\b(?:ne|nėra)\s$", txt[:m.start()]):
            continue
        if m.group().lower() == "tik" and re.search(r"\bką\s$", txt[:m.start()], re.I):   # „ką tik gimęs“
            continue
        print(f"  {aplink(txt, m)}")


# -------------------------------------------------------------- tekstas
def skyreliai(saknis=ROOT):
    """Kiekvienas laisvų tekstų eilėraštis ar skyrius: (failas, pavadinimas, tekstas)."""
    for p in sorted((saknis / "tekstai").rglob("*.md")):
        if p.name == "README.md":
            continue
        for d in re.split(r"^(?=#{1,4} )", be_antrastes(skaityk(p)), flags=re.M):
            m = re.match(r"#{1,4} (.+)\n", d)
            if m:
                yield p.relative_to(saknis).as_posix(), m.group(1).strip(), d.strip()


def tekstas(a):
    q = paprastai(a.pavadinimas).strip(" „“\"")
    b = biblioteka()
    if not b:
        print(BE_RYSIO + "\n")
    visi = list(skyreliai(b or ROOT))
    rasta = [x for x in visi if paprastai(x[1]).strip(" „“\"") == q] or [x for x in visi if q in paprastai(x[1])]
    if len(rasta) == 1 or (rasta and a.visi):
        for f, _, t in rasta:
            print(f"[{f}]\n{t}\n")
    elif rasta:
        print("Tinka keli (visus rodo --visi):")
        for f, v, _ in rasta:
            print(f"- {v}  [{f}]")
    else:
        zod = [(f, v) for f, v, t in visi if q in paprastai(t)]
        print(("Tokio pavadinimo nėra." if b else "Tarp privalomų kūrinių tokio pavadinimo nėra; kitų patikrinti negaliu.") + (" Žodis yra šių kūrinių tekste:" if zod else ""))
        for f, v in zod[:40]:
            print(f"- {v}  [{f}]")


# ------------------------------------------------------------- citatos
ZOD = re.compile(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*")   # be skaitmenų: prie žodžių prilipę išnašų numeriai


class Tekstas:
    def __init__(self, vardas, txt):
        self.vardas, self.txt = vardas, txt
        self.zodz = [(m.group(), m.start(), m.end()) for m in ZOD.finditer(txt)]
        self.maz = [z[0].lower() for z in self.zodz]
        self.eil = " " + " ".join(self.maz) + " "
        self._rod = None

    def yra(self, zodziai):
        return " " + " ".join(zodziai) + " " in self.eil

    def artimiausia(self, zodziai):
        if self._rod is None:
            self._rod = collections.defaultdict(list)
            for i, z in enumerate(self.maz):
                self._rod[z[:4]].append(i)
        balsai = collections.Counter()
        for i, z in enumerate(zodziai):
            for poz in self._rod.get(z[:4], ()):
                balsai[(poz - i) // 2] += 1
        geriausia = (0.0, "")
        for start, _ in balsai.most_common(12):
            for s in range(max(0, start * 2 - 2), start * 2 + 4):
                for ilg in range(max(1, len(zodziai) - 2), len(zodziai) + 4):
                    langas = self.maz[s:s + ilg]
                    if not langas:
                        continue
                    r = difflib.SequenceMatcher(None, " ".join(zodziai), " ".join(langas), autojunk=False).ratio()
                    if r > geriausia[0]:
                        e = min(s + ilg, len(self.zodz)) - 1
                        geriausia = (r, re.sub(r"\s+", " ", self.txt[self.zodz[s][1]:self.zodz[e][2]]))
        return geriausia


def citatos(a):
    txt = skaityk(a.failas)
    saltiniai = [Tekstas(pathlib.Path(p).name, be_antrastes(skaityk(p))) for p in a.tekstas]
    laisvi, b = [], a.tekstai and biblioteka()
    saknis = b or ROOT
    if a.tekstai:
        if not b:
            print(BE_RYSIO + "\n")
        laisvi = [Tekstas(p.relative_to(saknis).as_posix(), be_antrastes(skaityk(p)))
                  for p in sorted((saknis / "tekstai").rglob("*.md")) if p.name != "README.md"]
    if not saltiniai and not laisvi:
        sys.exit("Nurodyk --tekstas FAILAS ir (arba) --tekstai")
    pavad = {paprastai(r["kurinys"]) for v in ("lietuviu_autoriai", "pasaulio_autoriai", "papildomi_9_10", "tekstai")
             for r in duomenys(v)} | {
        paprastai(re.sub(r"\s*\(.*", "", v)).strip(" „“.") for _, v, _ in skyreliai(saknis)} - {""}

    def pavadinimas(c):
        """Tikslus ar prie sakinio priderintas pavadinimas: „Vakare“, „Dievų miške“."""
        z = [re.sub(r"\W", "", w) for w in paprastai(c).split()]
        return c[:1].isupper() and any(len(z) == len(p.split()) and all(
            w[:max(3, len(q) - 2)] == q[:max(3, len(q) - 2)] and abs(len(w) - len(q)) < 5
            for w, q in zip(z, p.split())) for p in pavad)

    # „…“; angliškos “…” ir tiesios "…" taip pat, kad citata nepraslystų dėl kabučių
    rastos = [(m.start(), next(g for g in m.groups() if g is not None))
              for m in re.finditer(r"„([^„“”\"]+)[“”\"]|“([^„“”]+)”|\"([^\"„“]+)\"", txt)]
    if not rastos:
        print("Citatų kabutėse nėra.")
    blogos = 0
    for _, c in rastos:
        dalys = [[z.lower() for z in ZOD.findall(d)]
                 for d in re.split(r"[<\[(]\s*(?:…|\.{2,3})\s*[>\])]|…|\.{3}", c)]
        dalys = [d for d in dalys if d]
        if not dalys:
            continue
        rodyk = re.sub(r"\s+", " ", c)
        kur = next((t for t in saltiniai if all(t.yra(d) for d in dalys)), None)
        if not kur and pavadinimas(c.strip()):
            print(f"PAVADINIMAS „{rodyk}“")
            continue
        if not kur and sum(map(len, dalys)) > 2:
            kur = next((t for t in laisvi if all(t.yra(d) for d in dalys)), None)
            if kur and sum(map(len, dalys)) < 5:
                print(f"SUTAMPA?   „{rodyk}“  [{kur.vardas}; trumpas junginys, gali būti sutapimas: ar tas kūrinys?]")
                continue
        if kur:
            print(f"SUTAMPA    „{rodyk}“  [{kur.vardas}]")
            continue
        # eilėraščio eilutės, sujungtos „/“: kiekviena gali būti kitoje vietoje, jei PDF tekstas dviem stulpeliais
        eil = [[z.lower() for z in ZOD.findall(d)] for d in re.split(r"[/\n]", c)]
        eil = [d for d in eil if d]
        kur = len(eil) > 1 and next((t for t in saltiniai + laisvi if all(t.yra(d) for d in eil)), None)
        if kur:
            print(f"SUTAMPA    „{rodyk}“  [{kur.vardas}; eilutės rastos po vieną, jų tvarką patikrink]")
            continue
        r, vieta, vardas = 0.0, "", ""
        # laisvuose tekstuose panašumo ieškoma tik ilgesnėms citatoms: trumpos visur į ką nors panašios
        for t in saltiniai + (laisvi if sum(map(len, dalys)) >= 4 else []):
            rez = [t.artimiausia(d) for d in dalys]
            vid = sum(x[0] for x in rez) / len(rez)
            if vid > r:
                r, vieta, vardas = vid, " <…> ".join(x[1] for x in rez), t.vardas
        if r >= 0.72:
            blogos += 1
            gal = "  Jei tai pavadinimas, forma derinama prie sakinio." if len(c.split()) < 3 else ""
            print(f"NESUTAMPA  „{rodyk}“\n           tekste: „{vieta}“  [{vardas}]{gal}")
        elif a.tekstai and not b:
            blogos += 1
            print(f"NEPATIKRINTA „{rodyk}“  (ne iš privalomų kūrinių; be ryšio su GitHub patikrinti negaliu – taip ir pasakyk)")
        else:
            blogos += 1
            print(f"NERASTA    „{rodyk}“  (pavadinimas, sąvoka, kitas kūrinys arba išgalvota)")
    print(f"\nIš viso {len(rastos)}, peržiūrėti {blogos}. Lyginami žodžiai; skyrybą, didžiąsias raides ir tai, kas citatą sako, tikrink pats.")


# --------------------------------------------------------------- balai
def balai(a):
    try:
        t = [int(x) for x in a.turinys.split(",")]
        kl = {}
        for x in a.klaidos.split(","):
            if x.strip():
                r, sk = x.split("=")
                kl[r.strip().lower().replace("rs", "rš")] = int(sk)
    except ValueError:
        sys.exit("Forma: --turinys 4,6,3,2 --klaidos gr=1,rs=0,v=2,st=1")
    if len(t) != 4 or any(not 0 <= x <= m for x, m in zip(t, TURINIO_MAX)):
        sys.exit("Turinys – 4 skaičiai, ne didesni kaip 4,7,3,2: supratimas, analizė ar argumentavimas, kontekstas ar pateiktas tekstas, struktūra")
    if set(kl) != {"gr", "rš", "v", "st"} or min(kl.values()) < 0:
        sys.exit("Reikia visų keturių: gr, rs, v, st")
    tur = sum(t) * 2.625
    f = lambda x: f"{x:.3f}".rstrip("0").rstrip(".").replace(".", ",")
    print(f"Turinys: {'+'.join(map(str, t))} = {sum(t)} iš 16 × 2,625 = {f(tur)} iš 42")
    if sum(t) == 0:
        print("IŠ VISO: 0. Jei darbas atitinka nulio sąlygą (kitas tekstas, sava tema), kalba nevertinama.")
        return
    if a.zodziai < TIK_TURINYS[a.kursas]:
        print(f"Žodžių {a.zodziai} < {TIK_TURINYS[a.kursas]}: kalba nevertinama.\nIŠ VISO: {f(tur)} iš 70")
        return
    kalba = 0
    for r in ("gr", "rš", "v", "st"):
        tsk = next((7 - i for i, m in enumerate(LENTELES[a.kursas][r]) if kl[r] <= m), 0)
        kalba += tsk
        print(f"{r}: {kl[r]} kl. → {tsk} iš 7")
    b = bauda(a.kursas, a.zodziai) or 0
    print(f"Kalba: {kalba} iš 28\nAtimta už apimtį ({a.zodziai} žodž.): {b}\nIŠ VISO: {f(max(0, tur + kalba - b))} iš 70")


def kalbejimas(a):
    maks = (4, 3, 2, 1, 3, 3)
    try:
        d = [int(x) for x in a.detalus.split(",")]
    except ValueError:
        d = []
    if len(d) != 6 or any(not 0 <= x <= m for x, m in zip(d, maks)):
        sys.exit("--detalus – 6 skaičiai, ne didesni kaip 4,3,2,1,3,3: analizė, požiūris, struktūra, situacija, pokalbis, kalba")
    viso = a.bendras + sum(d)
    print(f"Bendras {a.bendras} iš 4 + detalus {'+'.join(map(str, d))} = {sum(d)} iš 16")
    print(f"IŠ VISO: {viso} iš 20 × 1,5 = {viso * 1.5:g} iš 30".replace(".", ","))


# ------------------------------------------------------------- versija
SVETAINE = "https://raudonasis-rasiklis.github.io/ATSISIUSTI/"


def skaiciai(v):
    return tuple(int(x) for x in re.findall(r"\d+", v))


def versija(a):
    p = ROOT / "VERSIJA.json"
    if not p.exists():
        print("Versija nežinoma: įrankis paleistas ne iš atsisiųsto rinkinio.")
        return
    mano = json.loads(p.read_text(encoding="utf-8"))
    print(f"Raudonasis rašiklis {mano['versija']} ({mano['data']})")
    # „Claude“ aplinkoje github.com dažniausiai pasiekiamas, kiti adresai – ne visada, todėl yra ir atsarginiai
    saltiniai = (REPO + "/raw/main/ATSISIUSTI/versija.json", REPO + "/blob/main/ATSISIUSTI/versija.json", SVETAINE + "versija.json")
    for url in saltiniai:
        try:
            rasta = re.findall(r'versija\\?"\s*:\s*\\?"(\d+\.\d+\.\d+)', atsiusk(url, 6))
        except (OSError, ValueError):
            continue
        if rasta:
            nauja = max(rasta, key=skaiciai)
            if skaiciai(nauja) > skaiciai(mano["versija"]):
                print(f"YRA NAUJESNĖ: {nauja}. Kaip atnaujinti: {SVETAINE}")
            else:
                print("Naujausia.")
            return
    print("Patikrinti, ar yra naujesnė, nepavyko.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    s = p.add_subparsers(dest="k", required=True)
    q = s.add_parser("rask")
    q.add_argument("uzklausa", nargs="?", default="")
    q.add_argument("--privalomi", choices="AB")
    q.set_defaults(f=rask)
    q = s.add_parser("konspektas")
    q.add_argument("uzklausa")
    q.set_defaults(f=konspektas)
    q = s.add_parser("tekstas")
    q.add_argument("pavadinimas")
    q.add_argument("--visi", action="store_true")
    q.set_defaults(f=tekstas)
    q = s.add_parser("tikrink")
    q.add_argument("failas")
    q.add_argument("--kursas", choices="AB", required=True)
    q.set_defaults(f=tikrink)
    q = s.add_parser("citatos")
    q.add_argument("failas")
    q.add_argument("--tekstas", action="append", default=[])
    q.add_argument("--tekstai", action="store_true")
    q.set_defaults(f=citatos)
    q = s.add_parser("balai")
    q.add_argument("--kursas", choices="AB", required=True)
    q.add_argument("--turinys", required=True)
    q.add_argument("--klaidos", required=True)
    q.add_argument("--zodziai", type=int, required=True)
    q.set_defaults(f=balai)
    q = s.add_parser("kalbejimas")
    q.add_argument("--bendras", type=int, choices=range(5), required=True)
    q.add_argument("--detalus", required=True)
    q.set_defaults(f=kalbejimas)
    s.add_parser("biblioteka").set_defaults(f=rodyk_biblioteka)
    s.add_parser("versija").set_defaults(f=versija)
    a = p.parse_args()
    try:
        a.f(a)
    except BrokenPipeError:   # išvestis nukreipta į head
        sys.stderr.close()


if __name__ == "__main__":
    main()
