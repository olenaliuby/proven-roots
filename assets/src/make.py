"""Draw every picture in this repository. Needs Google Chrome and Pillow.

    python3 assets/src/make.py [records] [diagrams] [demo]
"""
import base64, io, os, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
ASSETS, DEMO = ROOT / "assets", ROOT / "demo"
SKILL = ROOT / ".claude/skills/family-history"
IMAGES = SKILL / "references/images"
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Alumni+Sans:wght@300;400&family=Onest:wght@400;500;600&family=Marck+Script&family=Old+Standard+TT:wght@400;700&display=block" rel="stylesheet">'
BASE = """*{box-sizing:border-box;margin:0}body{background:#f8f8f8;color:#1a1a1a;font:400 24px/1.4 Onest}
.h{font-family:'Alumni Sans';font-weight:300;line-height:.95}svg{display:block}
.rec{position:relative;background:#e9dfc8;color:#3a2c1c;font-family:'Old Standard TT'}
.rec table{border-collapse:collapse;width:100%}.rec td,.rec th{border:1.5px solid #8d7a5c;padding:10px 12px;vertical-align:top;font-weight:400}
.rec th{font-size:19px;line-height:1.15;text-align:center}.hand{font-family:'Marck Script';color:#33291f;font-size:33px;line-height:1.08}
.grain{position:absolute;inset:0;pointer-events:none;mix-blend-mode:multiply;opacity:.55}"""
GRAIN = """<svg class="grain" width="100%" height="100%"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".012 .02" numOctaves="4" seed="SEED"/><feColorMatrix values="0 0 0 0 .72 0 0 0 0 .6 0 0 0 0 .42 .9 0 0 0 -.25"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg>"""


def shot(html, out, w, h, scale=1, raw=False):
    with tempfile.TemporaryDirectory() as tmp:
        page, png = Path(tmp) / "p.html", Path(tmp) / "p.png"
        page.write_text(html if raw else f'<!DOCTYPE html><meta charset="utf-8">{FONTS}<style>{BASE}</style>{html}', encoding="utf-8")
        frag = "" if not raw else raw if isinstance(raw, str) else ""
        subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--disable-gpu", f"--user-data-dir={tmp}/u",
                        f"--force-device-scale-factor={scale}", f"--window-size={w},{h}", "--virtual-time-budget=8000",
                        f"--screenshot={png}", page.as_uri() + frag], check=True, capture_output=True, timeout=90)
        im = Image.open(png).convert("RGB")
        if str(out).endswith(".png"):
            # a page screenshot keeps every colour: a reduced palette merges the family lines
            (im if raw else im.quantize(200, dither=Image.Dither.NONE)).save(out, optimize=True)
        else:
            im.save(out, quality=80)
        print(out.relative_to(ROOT), im.size, out.stat().st_size // 1024, "KB")


# ---------- invented records ----------
VILLAGE = "дер. Вымысловка"
KIDS = [  # name, father, mother, surname as written in the margin
    ("Анна", "Иванъ Григорьевъ", "Марія Павлова", "Барвинокъ"), ("Стефанъ", "Лука Андреевъ", "Ирина Ильина", "Кленъ"),
    ("Іосифъ", "Карпъ Семеновъ", "Ефимія Данилова", "Сокирко"), ("Параскева", "Яковъ Петровъ", "Агафія Иванова", "Журавель"),
    ("Ѳеодоръ", "Маркъ Ивановъ", "Анна Лукина", "Ластовка"), ("Евдокія", "Романъ Ильинъ", "Марѳа Петрова", "Дубъ"),
    ("Захарія", "Павелъ Ѳоминъ", "Елена Карпова", "Дубъ"), ("Марія", "Тихонъ Лукинъ", "Дарія Маркова", "Калина"),
    ("Андрей", "Наумъ Яковлевъ", "Анна Романова", "Ковальчукъ"), ("Татіана", "Игнатъ Павловъ", "Софія Наумова", "Лисъ")]
KIDS = [tuple(x.replace("Ѳ", "Ф").replace("ѳ", "ф") for x in k) for k in KIDS]


def spread(n):
    rows = ""
    for r in range(4):
        k = KIDS[(n * 4 + r) % len(KIDS)]
        no, day = n * 4 + r + 1, 2 + r * 6
        rows += f'''<tr style="height:268px"><td class="hand" style="padding:0;position:relative"><div style="position:absolute;left:66px;top:10px;width:250px;transform-origin:0 0;transform:rotate(90deg);font-size:40px">{k[3]}</div></td>
        <td class="hand" style="text-align:center">{no}</td><td class="hand" style="text-align:center">{day}</td><td class="hand" style="text-align:center">{day + 1}</td><td class="hand" style="font-size:40px">{k[0]}</td>
        <td class="hand">{VILLAGE}, крестьянинъ {k[1]} {k[3]} и законная жена его {k[2]}, оба православнаго исповѣданія</td>
        <td class="hand">{KIDS[(n + r + 3) % 10][1]} {KIDS[(n + r + 3) % 10][3]} и {KIDS[(n + r + 5) % 10][2]}</td><td class="hand">Священникъ Петръ</td></tr>'''.replace("исповѣданія", "исповеданія")
    return f'''<div class="rec" style="width:2000px;height:1400px;padding:46px 60px 40px">
    <div style="display:flex;justify-content:space-between;font-size:25px;letter-spacing:.04em;margin-bottom:14px"><span>ЧАСТЬ ПЕРВАЯ</span><span>О РОДИВШИХСЯ</span><span>на 1899 годъ</span></div>
    <table><colgroup><col style="width:92px"><col style="width:66px"><col style="width:78px"><col style="width:78px"><col style="width:200px"><col style="width:720px"><col style="width:400px"><col></colgroup>
    <tr><th></th><th>№</th><th>Рож&shy;денія</th><th>Кре&shy;щенія</th><th>Имена родившихся</th><th>Званіе, имя, отчество и фамилія родителей и какого вѣроисповѣданія</th><th>Званіе, имя, отчество и фамилія воспріемниковъ</th><th>Кто совершалъ таинство</th></tr>{rows}</table>
    <div style="position:absolute;inset:0;background:linear-gradient(90deg,#0002,transparent 3%,transparent 46%,#0003 50%,transparent 54%,transparent 97%,#0002)"></div>{GRAIN.replace("SEED", str(n + 3))}</div>'''


def record(cells, seed):
    head = "".join(f"<th>{a}</th>" for a, _, _ in cells)
    body = "".join(f'<td class="hand" style="width:{w}px">{b}</td>' for _, b, w in cells)
    return f'<div class="rec" style="width:1500px;height:430px;padding:26px"><table><tr>{head}</tr><tr style="height:290px">{body}</tr></table>{GRAIN.replace("SEED", str(seed))}</div>'


def records():
    for d in ("scans", "proofs"):
        (DEMO / d).mkdir(exist_ok=True)
    for n in range(5):
        shot(spread(n), DEMO / "scans" / f"{n + 1:04d}.jpg", 2000, 1400)
    shot(record([("№", "9", 60), ("Рожденія", "2 февр.", 130), ("Имя", "Анна", 180), ("Родители", "дер. Вымысловка, крестьянинъ Иванъ Григорьевъ Барвинокъ и законная жена его Марія", 640), ("Воспріемники", "Лука Кленъ и Ирина Сокирко", 330)], 11), DEMO / "proofs/birth1899.jpg", 1500, 430)
    shot(record([("№", "17", 60), ("Рожденія", "25 марта", 130), ("Имя", "Матрона", 180), ("Родители", "дер. Вымысловка, крестьянинъ Феодоръ Ластовка и законная жена его Іустина", 640), ("Воспріемники", "Маркъ Калина и Анна Дубъ", 330)], 12), DEMO / "proofs/birth1908.jpg", 1500, 430)
    shot(record([("№", "5", 60), ("Число", "28 января", 120), ("Женихъ", "дер. Вымысловка, крестьянинъ Иванъ Григорьевъ Барвинокъ, первымъ бракомъ", 400), ("Лѣта", "22", 66), ("Невѣста", "тойже деревни крестьянская дочь Марія Павлова Дубъ, первымъ бракомъ", 400), ("Лѣта", "18", 66), ("Поручители", "Лука Кленъ и Карпъ Сокирко", 250)], 13), DEMO / "proofs/marriage1896.jpg", 1500, 430)
    shot(record([("№", "31", 60), ("Народження", "14 березня 1930", 170), ("Ім’я", "Барвінок Василь", 220), ("Батько", "Барвінок Петро, 25 років, с. Вимислівка", 460), ("Мати", "Барвінок Мотря, 22 роки", 400)], 14), DEMO / "proofs/civil1930.jpg", 1500, 430)


# ---------- diagrams ----------
def data(path, size=1400):
    im = Image.open(path).convert("RGB"); im.thumbnail((size, size)); b = io.BytesIO(); im.save(b, "JPEG", quality=85)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def card(x, y, name, dates, kind="", w=230):
    style = {"": "background:#fff;border:1px solid #cfcfcf", "on": "background:#1a1a1a;color:#fff", "q": "background:#fff;border:1.5px dashed #b98a1e"}[kind]
    mark = '<path d="M6 8.5a4 4 0 1 1 5.6 3.4c-1.2.7-1.7 1.3-1.7 2.6M9.900 18.200v.1"/>' if kind == "q" else '<path d="M3 11l5 5L18 5"/>'
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:74px;padding:11px 14px;{style};font-size:19px;line-height:1.3"><b style="font-weight:600">{name}</b><br><span style="opacity:.75;font-size:17px">{dates}</span><svg style="position:absolute;right:10px;top:12px" width="21" height="21" fill="none" stroke="{"#7a5200" if kind == "q" else "currentColor"}" stroke-width="2" stroke-linecap="round">{mark}</svg></div>'


def diagrams():
    page = data(DEMO / "scans/0001.jpg")
    # hero
    wires = [("M1000 397H1050V247H1100", 1), ("M1000 397H1050V547H1100", 0), ("M1330 247H1365V147H1400", 1), ("M1330 247H1365V347H1400", 0), ("M1330 547H1365V487H1400", 0), ("M1330 547H1365V607H1400", 0)]
    lines = "".join(f'<path d="{d}" stroke="{"#fabe2c" if g else "#8a8a8a"}" stroke-width="{6 if g else 2}"/>' for d, g in sorted(wires, key=lambda z: z[1]))
    shot(f'''<div style="position:relative;width:1680px;height:760px;overflow:hidden;background:#f8f8f8">
    <div style="position:absolute;left:0;top:0;width:640px;height:760px;overflow:hidden"><img src="{page}" style="position:absolute;left:-30px;top:-64px;height:1180px"></div>
    <div style="position:absolute;left:20px;top:73px;width:620px;height:226px;border:5px solid #fabe2c;border-right:0"></div>
    <svg style="position:absolute;inset:0" width="1680" height="760" fill="none"><path d="M640 186H705V397H770" stroke="#fabe2c" stroke-width="6"/>{lines}</svg>
    {card(770, 360, "Anna Barvinok", "born 1988", "on")}{card(1100, 210, "Petro Barvinok", "about 1905–1943")}{card(1100, 510, "Motria Lastivka", "1908–1986")}
    {card(1400, 110, "Ivan Barvinok", "about 1874–1931")}{card(1400, 310, "Maria Dub", "about 1878")}{card(1400, 450, "Fedir Lastivka", "about 1880–1919")}{card(1400, 570, "Yustyna Koval", "about 1884–1947")}</div>''', ASSETS / "hero.png", 1680, 760)
    # plan
    steps = [("Collect", "Relatives, papers, photos"), ("Map", "Village, faith, parish"), ("Search", "Indexes and catalogues"), ("Read", "The books, page by page"), ("Weigh", "What fits, what does not"), ("Show", "The tree with its proofs"), ("Ask", "One exact file per letter"), ("Keep", "Plain files that last")]
    cells = ""
    for i, (a, b) in enumerate(steps):
        x, y = 60 + (i % 4) * 400, 60 + (i // 4) * 260
        cells += f'<div style="position:absolute;left:{x}px;top:{y}px;width:360px"><div style="display:flex;align-items:center;height:48px"><span style="width:44px;height:44px;border-radius:50%;background:#fabe2c;display:grid;place-items:center;font-weight:600;font-size:21px">{i + 1}</span></div><div class="h" style="font-size:66px;margin-top:14px">{a}</div><div style="font-size:23px;color:#5c5c5c;margin-top:6px">{b}</div></div>'
    shot(f'<div style="position:relative;width:1680px;height:560px"><svg style="position:absolute;inset:0" width="1680" height="560" fill="none" stroke="#1a1a1a" stroke-width="2"><path d="M82 84H1282M1282 84H1590Q1620 84 1620 114V262Q1620 292 1590 292H70Q40 292 40 314T82 344M82 344H1282" stroke="#b5b5b5"/></svg>{cells}</div>', ASSETS / "plan.png", 1680, 560)
    # evidence
    levels = [("Document", "A record names this person and it is clearly them.", "Vasyl Barvinok", "1930–1998", ""), ("Family", "Relatives confirm it. No document yet.", "Olha Barvinok", "1936–2004", ""), ("Likely", "Documents exist. One link in the chain is unproven, and the card says which.", "Ivan Barvinok", "about 1874–1931", ""), ("Question", "A candidate, or two people with one name.", "Hryhorii Barvinok", "about 1845", "q")]
    cells = "".join(f'<div style="position:absolute;left:{60 + i * 400}px;top:50px;width:350px"><div class="h" style="font-size:62px">{a}</div><div style="font-size:23px;color:#5c5c5c;margin-top:12px">{b}</div></div>{card(60 + i * 400, 300, c, d, k, 320)}' for i, (a, b, c, d, k) in enumerate(levels))
    shot(f'<div style="position:relative;width:1680px;height:430px">{cells}</div>', IMAGES / "evidence.png", 1680, 430)
    # margin trick, made with the real tool
    with tempfile.TemporaryDirectory() as tmp:
        strips = Path(tmp) / "s.jpg"
        subprocess.run([sys.executable, str(SKILL / "scripts/margin_strips.py"), str(DEMO / "scans"), str(strips), "--left", "0.03", "--right", "0.076", "--top", "0.11", "--bottom", "0.90"], check=True)
        s = data(strips, 1800)
    shot(f'''<div style="position:relative;width:1680px;height:640px"><div style="position:absolute;left:60px;top:40px;font-size:25px;width:640px">One page, surname written sideways in the margin</div>
    <img src="{page}" style="position:absolute;left:60px;top:100px;width:680px"><div style="position:absolute;left:78px;top:151px;width:36px;height:380px;border:4px solid #fabe2c"></div>
    <svg style="position:absolute;left:750px;top:300px" width="90" height="40" fill="none" stroke="#1a1a1a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M8 20H78M64 7l14 13-14 13"/></svg>
    <div style="position:absolute;left:860px;top:40px;font-size:25px;width:760px">Only the margins, turned and stacked. Five pages at a glance</div><img src="{s}" style="position:absolute;left:860px;top:100px;width:760px"></div>''', IMAGES / "margin-trick.png", 1680, 640)
    # anatomy

    k = 1560 / 2000
    marks = ""
    for label, x1, x2, up in [("Surname", 62, 152, 1), ("Number, born, baptised", 154, 374, 0), ("Child", 376, 574, 1), ("Village, rank, father, mother, faith", 576, 1290, 0), ("Godparents, often relatives", 1292, 1690, 1), ("Who baptised", 1692, 1938, 0)]:
        a, b = 60 + x1 * k, 60 + x2 * k
        y = 640
        marks += f'<path d="M{a + 3} {y}V{y + 12}H{b - 3}V{y}M{(a + b) / 2} {y + 12}V{y + (30 if up else 74)}"/>'
    text = ""
    for label, x1, x2, up in [("Surname", 62, 152, 1), ("Number, born, baptised", 154, 374, 0), ("Child", 376, 574, 1), ("Village, rank, father, mother, faith", 576, 1290, 0), ("Godparents, often relatives", 1292, 1690, 1), ("Who baptised", 1692, 1938, 0)]:
        c = 60 + (x1 + x2) / 2 * k
        text += f'<div style="position:absolute;left:{max(30, min(c - 230, 1200))}px;width:460px;top:{672 if up else 716}px;text-align:center;font-size:24px">{label}</div>' if 260 < c < 1430 else f'<div style="position:absolute;{"left:60px" if c < 260 else "right:60px"};top:{672 if up else 716}px;font-size:24px">{label}</div>'
    shot(f'<div style="position:relative;width:1680px;height:780px"><div style="position:absolute;left:60px;top:50px;width:1560px;height:580px;overflow:hidden"><img src="{page}" style="width:1560px"></div><svg style="position:absolute;inset:0" width="1680" height="780" fill="none" stroke="#1a1a1a" stroke-width="2">{marks}</svg>{text}</div>', IMAGES / "register-anatomy.png", 1680, 780)


def demo():
    subprocess.run([sys.executable, str(SKILL / "scripts/build_tree.py"), str(DEMO / "family.json"), str(DEMO / "tree.html")], check=True)
    html = (DEMO / "tree.html").read_text(encoding="utf-8")
    dark = html.replace('localStorage.getItem("theme") === "dark"', "true")
    shot(html, IMAGES / "demo-light.png", 1440, 900, raw="#ivan")
    shot(dark, IMAGES / "demo-dark.png", 1440, 900, raw="#ivan")
    shot(html, IMAGES / "demo-circle.png", 1440, 1000, raw="#circle-all")
    shot(dark, IMAGES / "demo-circle-dark.png", 1440, 1000, raw="#circle-all")
    shot(html, IMAGES / "demo-down.png", 1440, 900, raw="#down")
    shot(html, IMAGES / "demo-timeline.png", 1440, 1000, raw="#time-all")
    end = html.rindex("</script>")  # the whole family from afar: press the "whole" button
    shot(html[:end] + ';document.querySelectorAll(".zoom button")[2].click();' + html[end:], IMAGES / "demo-whole.png", 1440, 1000, raw="#side-all")
    shot(html, IMAGES / "demo-numbers.png", 1440, 1000, raw="#numbers")
    shot(html, IMAGES / "demo-questions.png", 1440, 1000, raw="#check")
    shot(html, IMAGES / "demo-places.png", 1440, 1300, raw="#places")


for job in sys.argv[1:] or ["records", "diagrams", "demo"]:
    {"records": records, "diagrams": diagrams, "demo": demo}[job]()
