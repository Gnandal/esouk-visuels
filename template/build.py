"""Render e-souk social visuals (9 -> 31 Dec 2026) with the e-souk template."""
import os, sys
from icons import icon

ASSETS = os.path.abspath(os.path.join(os.path.dirname(__file__), "assets"))
OUT = sys.argv[1] if (__name__ == "__main__" and len(sys.argv) > 1) else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "visuels")

BG = {"light": "#F8FAFC", "blue": "#2563EB", "dark": "#0F172A"}

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:'Poppins';-webkit-font-smoothing:antialiased}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;padding:0 96px}
.light{background:#F8FAFC;color:#0F172A}.blue{background:#2563EB;color:#fff}.dark{background:#0F172A;color:#fff}
.logo{position:absolute;left:92px;top:146px;height:72px}
.count{position:absolute;right:96px;top:156px;font-size:34px;font-weight:400;color:#334155}
.blue .count,.dark .count{color:rgba(255,255,255,.85)}
.pill{display:inline-flex;align-items:center;height:74px;padding:0 30px;border-radius:37px;font-size:31px;font-weight:500;white-space:nowrap}
.lime{background:#A3E635;color:#0F172A}.pblue{background:#2563EB;color:#fff}.pwhite{background:#fff;color:#2563EB}.plb{background:#DBEAFE;color:#1D4ED8}
h1{font-weight:700;letter-spacing:-2px;line-height:1.06}
.sub{font-weight:300;font-size:42px;line-height:1.3;color:#334155}
.blue .sub{color:#fff}.dark .sub{color:#CBD5E1}
.foot{position:absolute;left:96px;right:96px;top:1128px;display:flex;justify-content:space-between;align-items:center}
.dots{display:flex;gap:14px;align-items:center}.dots i{display:block;width:14px;height:14px;border-radius:7px;background:#CBD5E1}
.dots i.on{width:48px;background:#2563EB}
.blue .dots i{background:rgba(255,255,255,.45)}.blue .dots i.on{background:#fff}
.dark .dots i{background:#475569}.dark .dots i.on{background:#A3E635}
.swipe{font-size:34px;font-weight:500;color:#2563EB;display:flex;align-items:center;gap:18px}
.blue .swipe,.dark .swipe{color:#fff}
.scallop{position:absolute;left:0;right:0;height:110px;display:flex;justify-content:center}
.scallop i{flex:0 0 135px;height:135px;border-radius:50%;background:rgba(255,255,255,.09)}
.top{top:-28px}.bot{bottom:-28px;align-items:flex-end}
.circle{width:200px;height:200px;border-radius:50%;background:#2563EB;display:flex;align-items:center;justify-content:center}
"""

ARROW = '<svg width="34" height="28" viewBox="0 0 34 28"><path d="M2 14h28M18 2l12 12-12 12" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def logo(theme, style=""):
    return f'<img class="logo" style="{style}" src="file://{ASSETS}/logo-{theme}.png">'


def count(i, n):
    return f'<div class="count">{i} / {n}</div>'


def foot(i, n, swipe=True):
    dots = "".join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, n + 1))
    sw = f'<div class="swipe">Glissez {ARROW}</div>' if swipe else ""
    return f'<div class="foot"><div class="dots">{dots}</div>{sw}</div>'


def scallop(pos):
    return f'<div class="scallop {pos}">' + "<i></i>" * 8 + "</div>"


def page(theme, body):
    return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="s {theme}">{body}</div></body></html>'


SLIDES = {}  # filename -> html


def add(name, theme, body):
    SLIDES[name] = page(theme, body)


def price(n):
    return f"{n:,}".replace(",", " ")


# ---------- product grid (bons plans) ----------
def grid(name, title, tag, products, footer_text):
    cards = ""
    for p in products:
        cards += f'''<div style="background:#fff;border:2px solid #E2E8F0;border-radius:30px;padding:20px;display:flex;flex-direction:column">
  <div style="position:relative;height:196px;border-radius:20px;background:#EFF6FF;display:flex;align-items:center;justify-content:center">{icon(p["icon"],130)}
    <span class="pill lime" style="position:absolute;top:14px;right:14px;height:56px;padding:0 20px;font-size:28px;font-weight:700">-{p["pct"]} %</span></div>
  <div style="font-size:30px;font-weight:700;margin-top:14px;line-height:1.15;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{p["name"]}</div>
  <div style="font-size:22px;color:#64748B;margin-top:2px">{p["shop"]}</div>
  <div style="margin-top:4px;display:flex;align-items:baseline;gap:14px"><span style="font-size:38px;font-weight:700;color:#2563EB">{price(p["now"])} F</span>
  <span style="font-size:27px;color:#64748B;text-decoration:line-through">{price(p["was"])} F</span></div></div>'''
    body = f'''{logo("light")}<span class="pill lime" style="position:absolute;right:96px;top:144px">{tag}</span>
<h1 style="position:absolute;left:96px;top:250px;font-size:72px">{title}</h1>
<div style="position:absolute;left:96px;right:96px;top:360px;display:grid;grid-template-columns:1fr 1fr;gap:24px">{cards}</div>
<div style="position:absolute;left:96px;right:96px;top:1218px;display:flex;justify-content:space-between;align-items:center">
<span style="font-size:31px;font-weight:300;color:#334155">{footer_text}</span><span class="pill pblue" style="font-weight:700">esouk.shop</span></div>'''
    add(name, "light", body)


grid("2026-12-11_45-visuel", "Bons plans du week-end", "Week-end", [
    dict(icon="jar", name="Crème de Batana", shop="Ngarnaye Shop", now=11000, was=16000, pct=31),
    dict(icon="headphones", name="Écouteurs", shop="EST CONNECT GROUP", now=3000, was=5000, pct=40),
    dict(icon="shoe", name="Chaussures", shop="DINGS SHOPPING", now=15000, was=18000, pct=17),
    dict(icon="bag", name="Sac féminin", shop="Vêtements", now=21000, was=25000, pct=16),
], "Paiement à la livraison.")

grid("2026-12-18_50-visuel", "Bons plans des fêtes", "Fêtes", [
    dict(icon="bottle", name="Huile de Batana", shop="Ngarnaye Shop", now=10000, was=13500, pct=26),
    dict(icon="pouch", name="Pochette femme", shop="EST CONNECT GROUP", now=3000, was=5000, pct=40),
    dict(icon="charger", name="Chargeur original", shop="EST CONNECT GROUP", now=8000, was=10000, pct=20),
    dict(icon="cable", name="Câble iPhone", shop="EST CONNECT GROUP", now=5000, was=8000, pct=38),
], "Paiement à la livraison.")

grid("2026-12-26_56-visuel", "Bons plans du week-end", "Week-end", [
    dict(icon="tube", name="Crème dépilatoire", shop="Ngarnaye Shop", now=6000, was=11000, pct=45),
    dict(icon="phone", name="Souk souk téléphone", shop="EST CONNECT GROUP", now=2000, was=3500, pct=43),
    dict(icon="charger", name="Tête de chargeur", shop="EST CONNECT GROUP", now=3000, was=4000, pct=25),
    dict(icon="earbuds", name="Écouteurs à câble", shop="EST CONNECT GROUP", now=2000, was=3000, pct=33),
], "Paiement à la livraison.")


# ---------- 9 Dec: video cover, order in 30 s ----------
steps = [("1", "Cherchez", "un produit ou une boutique"), ("2", "Choisissez", "et indiquez où livrer"), ("3", "Payez", "en espèces à la réception")]
rows = "".join(f'''<div style="display:flex;align-items:center;gap:30px;background:rgba(255,255,255,.12);border-radius:28px;padding:26px 30px">
<div style="flex:0 0 76px;height:76px;border-radius:38px;background:#A3E635;color:#0F172A;font-size:40px;font-weight:700;display:flex;align-items:center;justify-content:center">{n}</div>
<div><div style="font-size:42px;font-weight:700;line-height:1.1">{t}</div><div style="font-size:31px;font-weight:300;opacity:.9">{d}</div></div></div>''' for n, t, d in steps)
add("2026-12-09_44-visuel", "blue", f'''{scallop("top")}{logo("blue")}<span class="pill lime" style="position:absolute;right:96px;top:144px">Vidéo</span>
<h1 style="position:absolute;left:96px;top:300px;font-size:96px">Commander<br>en 30 secondes</h1>
<div style="position:absolute;left:96px;right:96px;top:590px;display:flex;flex-direction:column;gap:22px">{rows}</div>
<div style="position:absolute;left:96px;right:96px;top:1190px;display:flex;justify-content:space-between;align-items:center">
<span style="font-size:34px;font-weight:500">Essayez sur esouk.shop</span>{icon("play",96)}</div>''')

# ---------- 13 Dec: delivery ----------
add("2026-12-13_46-visuel", "light", f'''{logo("light")}
<h1 style="position:absolute;left:96px;top:262px;font-size:84px">Livré chez vous,<br>payé à la réception</h1>
<p class="sub" style="position:absolute;left:96px;right:96px;top:466px;font-size:38px">Dans N'Djamena et ses environs, chez vous ou à la position que vous avez partagée.</p>
<img src="file://{ASSETS}/map.png" style="position:absolute;left:96px;top:640px;width:888px">
<div style="position:absolute;left:96px;top:1066px;display:flex;gap:20px"><span class="pill pblue" style="font-weight:700;height:86px;border-radius:43px;font-size:34px">Livraison 1 000 F CFA</span>
<span class="pill lime" style="font-weight:700;height:86px;border-radius:43px;font-size:34px">Paiement en espèces</span></div>
<div style="position:absolute;left:96px;top:1196px;font-size:31px;color:#2563EB;font-weight:500">Frais affichés avant de valider · esouk.shop</div>''')

# ---------- 14 Dec: open your shop ----------
pts = ["Ouverte en quelques minutes, avec votre numéro", "Sans frais d'inscription ni commission", "Vos clients paient à la livraison"]
lst = "".join(f'<div style="display:flex;gap:26px;align-items:center">{icon("check",64)}<span style="font-size:38px;font-weight:400;line-height:1.25">{t}</span></div>' for t in pts)
add("2026-12-14_47-visuel", "blue", f'''{scallop("top")}{logo("blue")}<span class="pill lime" style="position:absolute;right:96px;top:144px">Commerçants</span>
<h1 style="position:absolute;left:96px;top:300px;font-size:96px">Votre boutique<br>en ligne, gratuite</h1>
<div style="position:absolute;left:96px;right:96px;top:600px;display:flex;flex-direction:column;gap:40px">{lst}</div>
<div style="position:absolute;left:96px;top:1010px;font-size:31px;font-weight:300">Votre adresse : <b style="font-weight:700">votre-boutique.esouk.shop</b></div>
<span class="pill lime" style="position:absolute;left:96px;top:1120px;font-weight:700;height:90px;border-radius:45px;font-size:36px">esouk.shop/fr/ouvrir-boutique</span>''')

# ---------- 16 Dec: shop portrait video cover ----------
ic = "".join(f'<div style="width:170px;height:170px;border-radius:40px;background:#1E293B;display:flex;align-items:center;justify-content:center">{icon(n,110)}</div>' for n in ["charger", "cable", "headphones", "pouch"])
add("2026-12-16_49-visuel", "dark", f'''{logo("dark")}<span class="pill lime" style="position:absolute;right:96px;top:144px">Vidéo</span>
<span class="pill pblue" style="position:absolute;left:96px;top:330px">Portrait de boutique</span>
<h1 style="position:absolute;left:96px;top:440px;font-size:100px">Chez EST<br>CONNECT GROUP</h1>
<p class="sub" style="position:absolute;left:96px;right:96px;top:690px">Chargeurs, câbles, écouteurs et pochettes, dès 1 000 F.</p>
<div style="position:absolute;left:96px;right:96px;top:880px;display:flex;justify-content:space-between">{ic}</div>
<div style="position:absolute;left:96px;right:96px;top:1150px;display:flex;justify-content:space-between;align-items:center">
<span style="font-size:34px;font-weight:500">Leurs produits sur esouk.shop</span>{icon("play",96)}</div>''')

# ---------- 19 Dec: 3 shops carousel ----------
add("2026-12-19_51-carrousel-1", "blue", f'''{scallop("top")}{logo("blue")}{count(1,4)}
<span class="pill lime" style="position:absolute;left:96px;top:326px">Boutiques à la une</span>
<div style="position:absolute;left:96px;top:420px;font-size:300px;font-weight:700;line-height:1">3</div>
<h1 style="position:absolute;left:96px;top:720px;font-size:104px">boutiques à<br>découvrir</h1>
<p class="sub" style="position:absolute;left:96px;top:960px">Notre sélection de la semaine.</p>{foot(1,4)}''')
shops = [("Ngarnaye Shop", "NS", "Beauté & soins", "jar", "Crème de Batana", "11 000 F au lieu de 16 000 F"),
         ("ETS SALEH", "ES", "Maison & cuisine", "pot", "Lot de 3 plats isothermes", "25 000 F"),
         ("DINGS SHOPPING", "DS", "Mode", "shoe", "Chaussures", "15 000 F au lieu de 18 000 F")]
for k, (nm, ini, spec, ico, prod, pr) in enumerate(shops, start=2):
    add(f"2026-12-19_51-carrousel-{k}", "light", f'''{logo("light")}{count(k,4)}
<div style="position:absolute;left:96px;right:96px;top:290px;height:430px;border-radius:36px;background:#DBEAFE;display:flex;align-items:center;justify-content:center">{icon(ico,260)}</div>
<div style="position:absolute;left:150px;top:640px;width:170px;height:170px;border-radius:85px;background:#fff;border:8px solid #F8FAFC;display:flex;align-items:center;justify-content:center;font-size:56px;font-weight:700;color:#2563EB;box-shadow:0 2px 0 #E2E8F0">{ini}</div>
<h1 style="position:absolute;left:96px;right:96px;top:850px;font-size:84px;text-transform:uppercase;white-space:nowrap">{nm}</h1>
<span class="pill plb" style="position:absolute;left:96px;top:962px">{spec}</span>
<div style="position:absolute;left:96px;right:96px;top:1062px;font-size:31px;color:#334155"><b style="font-weight:700;color:#0F172A">{prod}</b> · <span style="color:#2563EB;font-weight:700">{pr}</span></div>
{foot(k,4, swipe=k<4)}''')

# ---------- 21 Dec: product photo tips carousel ----------
N = 7
add("2026-12-21_52-carrousel-1", "dark", f'''{logo("dark")}{count(1,N)}
<div class="circle" style="position:absolute;left:96px;top:300px">{icon("camera",120)}</div>
<span class="pill lime" style="position:absolute;left:96px;top:560px">Conseils commerçants</span>
<h1 style="position:absolute;left:96px;top:660px;font-size:100px">5 conseils pour<br>vos photos produit</h1>
<p class="sub" style="position:absolute;left:96px;right:96px;top:910px">Une bonne photo fait vendre.</p>{foot(1,N)}''')
tips = [("sun", "Lumière du jour", "Photographiez en journée, près d'une fenêtre, sans flash."),
        ("backdrop", "Fond uni", "Un drap, un mur ou une table claire derrière le produit."),
        ("zoom", "Entier, puis un détail", "Montrez le produit en entier, puis de près."),
        ("stack", "3 à 5 photos", "Plusieurs angles par fiche donnent confiance."),
        ("sparkle", "Produit propre", "Nettoyez le produit avant la photo.")]
for k, (ico, t, d) in enumerate(tips, start=2):
    add(f"2026-12-21_52-carrousel-{k}", "light", f'''{logo("light")}{count(k,N)}
<div style="position:absolute;left:96px;right:96px;top:290px;height:470px;border-radius:36px;background:#DBEAFE;display:flex;align-items:center;justify-content:center">{icon(ico,280)}</div>
<div style="position:absolute;left:96px;top:830px;display:flex;align-items:center;gap:28px">
<div style="width:84px;height:84px;border-radius:42px;background:#2563EB;color:#fff;font-size:44px;font-weight:700;display:flex;align-items:center;justify-content:center">{k-1}</div>
<h1 style="font-size:80px;white-space:nowrap">{t}</h1></div>
<p class="sub" style="position:absolute;left:96px;right:96px;top:950px">{d}</p>{foot(k,N)}''')
add("2026-12-21_52-carrousel-7", "blue", f'''{logo("blue")}{count(7,N)}
<div class="circle" style="position:absolute;left:440px;top:300px;background:#fff">{icon("stack",130)}</div>
<h1 style="position:absolute;left:96px;right:96px;top:560px;font-size:96px;text-align:center">À vous de jouer !</h1>
<p class="sub" style="position:absolute;left:96px;right:96px;top:700px;text-align:center">Avec l'offre Pro, la fiche produit se rédige à partir de votre photo.</p>
<div style="position:absolute;left:0;right:0;top:900px;display:flex;justify-content:center"><span class="pill lime" style="font-weight:700;height:96px;border-radius:48px;font-size:38px;padding:0 44px">Ajouter mes produits</span></div>
<div style="position:absolute;left:0;right:0;top:1050px;text-align:center;font-size:34px;font-weight:500">esouk.shop/fr/ouvrir-boutique</div>{scallop("bot")}''')

# ---------- 22 Dec: buy with peace of mind ----------
N = 6
add("2026-12-22_53-carrousel-1", "dark", f'''{logo("dark")}{count(1,N)}
<div style="position:absolute;left:96px;top:340px">{icon("shield",200)}</div>
<h1 style="position:absolute;left:96px;top:600px;font-size:108px">Acheter<br>tranquille</h1>
<p class="sub" style="position:absolute;left:96px;right:96px;top:860px">Quatre bonnes raisons de commander sur e-souk.</p>{foot(1,N)}''')
reasons = [("cash", "Rien à payer en ligne", "Vous réglez en espèces, quand le colis est entre vos mains."),
           ("receipt", "Frais connus d'avance", "La livraison, 1 000 F, s'affiche avant que vous validiez."),
           ("return", "Retour sous 7 jours", "Produit non conforme ou défectueux ? Retournez-le dans son emballage d'origine."),
           ("chatlock", "Échanges sur <span style=\"white-space:nowrap\">e-souk</span>", "La messagerie vous relie à la boutique, et la commande reste suivie.")]
for k, (ico, t, d) in enumerate(reasons, start=2):
    add(f"2026-12-22_53-carrousel-{k}", "light", f'''{logo("light")}{count(k,N)}
<div class="circle" style="position:absolute;left:96px;top:320px;width:220px;height:220px;border-radius:110px">{icon(ico,130)}</div>
<div style="position:absolute;left:96px;right:96px;top:600px"><h1 style="font-size:88px">{t}</h1>
<p class="sub" style="margin-top:28px">{d}</p></div>{foot(k,N)}''')
add("2026-12-22_53-carrousel-6", "blue", f'''{logo("blue")}{count(6,N)}
<div style="position:absolute;left:0;right:0;top:300px;display:flex;justify-content:center"><svg width="190" height="190" viewBox="0 0 120 120"><path d="M60 8l44 16v30c0 30-20 50-44 60C36 104 16 84 16 54V24z" fill="#fff"/><path d="M40 58l14 14 28-30" fill="none" stroke="#2563EB" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
<h1 style="position:absolute;left:96px;right:96px;top:560px;font-size:100px;text-align:center">Achetez<br>tranquille.</h1>
<p class="sub" style="position:absolute;left:96px;right:96px;top:800px;text-align:center">Toutes les réponses dans la FAQ.</p>
<div style="position:absolute;left:0;right:0;top:920px;display:flex;justify-content:center"><span class="pill lime" style="font-weight:700;height:96px;border-radius:48px;font-size:38px;padding:0 44px">En savoir plus</span></div>
<div style="position:absolute;left:0;right:0;top:1070px;text-align:center;font-size:34px;font-weight:500">esouk.shop/fr/faq</div>{scallop("bot")}''')

# ---------- 23 Dec: gift ideas video cover ----------
gifts = [("pouch", "Pochette femme", "3 000 F"), ("earbuds", "Écouteurs", "3 000 F"), ("jar", "Crème de Batana", "11 000 F"),
         ("bag", "Sac féminin", "21 000 F"), ("pot", "Lot de 3 plats isothermes", "25 000 F")]
gl = "".join(f'''<div style="display:flex;align-items:center;gap:26px;background:#fff;border:2px solid #E2E8F0;border-radius:24px;padding:10px 26px 10px 10px">
<div style="flex:0 0 84px;height:84px;border-radius:18px;background:#EFF6FF;display:flex;align-items:center;justify-content:center">{icon(i,64)}</div>
<span style="flex:1;font-size:34px;font-weight:500">{n}</span><span style="font-size:38px;font-weight:700;color:#2563EB">{p}</span></div>''' for i, n, p in gifts)
add("2026-12-23_54-visuel", "light", f'''{logo("light")}<span class="pill lime" style="position:absolute;right:96px;top:144px">Vidéo</span>
<div style="position:absolute;left:96px;top:262px;display:flex;align-items:center;gap:30px">{icon("gift",110)}<h1 style="font-size:84px">Idées cadeaux</h1></div>
<p class="sub" style="position:absolute;left:96px;top:392px;font-weight:500;color:#2563EB">jusqu'à 25 000 F</p>
<div style="position:absolute;left:96px;right:96px;top:490px;display:flex;flex-direction:column;gap:16px">{gl}</div>
<div style="position:absolute;left:96px;right:96px;top:1200px;display:flex;justify-content:space-between;align-items:center">
<span style="font-size:31px;font-weight:300;color:#334155">Payés à la réception, dans N'Djamena.</span><span class="pill pblue" style="font-weight:700">esouk.shop</span></div>''')

# ---------- prices re-checked on 13 Dec: ETS SALEH's 3 insulated dishes now 17 000 F ----------
# 19 Dec v2 (51b): same carousel, ETS SALEH slide updated
SLIDES["2026-12-19_51b-carrousel-1"] = SLIDES["2026-12-19_51-carrousel-1"]
SLIDES["2026-12-19_51b-carrousel-2"] = SLIDES["2026-12-19_51-carrousel-2"]
SLIDES["2026-12-19_51b-carrousel-4"] = SLIDES["2026-12-19_51-carrousel-4"]
nm, ini, spec, ico, prod, pr = ("ETS SALEH", "ES", "Maison & cuisine", "pot", "Lot de 3 plats isothermes", "17 000 F")
add("2026-12-19_51b-carrousel-3", "light", f'''{logo("light")}{count(3,4)}
<div style="position:absolute;left:96px;right:96px;top:290px;height:430px;border-radius:36px;background:#DBEAFE;display:flex;align-items:center;justify-content:center">{icon(ico,260)}</div>
<div style="position:absolute;left:150px;top:640px;width:170px;height:170px;border-radius:85px;background:#fff;border:8px solid #F8FAFC;display:flex;align-items:center;justify-content:center;font-size:56px;font-weight:700;color:#2563EB;box-shadow:0 2px 0 #E2E8F0">{ini}</div>
<h1 style="position:absolute;left:96px;right:96px;top:850px;font-size:84px;text-transform:uppercase;white-space:nowrap">{nm}</h1>
<span class="pill plb" style="position:absolute;left:96px;top:962px">{spec}</span>
<div style="position:absolute;left:96px;right:96px;top:1062px;font-size:31px;color:#334155"><b style="font-weight:700;color:#0F172A">{prod}</b> · <span style="color:#2563EB;font-weight:700">{pr}</span></div>
{foot(3,4)}''')

# 23 Dec v2 (54b): gift ideas, dishes at 17 000 F, sorted by price
gifts_b = [("pouch", "Pochette femme", "3 000 F"), ("earbuds", "Écouteurs", "3 000 F"), ("jar", "Crème de Batana", "11 000 F"),
           ("pot", "Lot de 3 plats isothermes", "17 000 F"), ("bag", "Sac féminin", "21 000 F")]
gl_b = "".join(f'''<div style="display:flex;align-items:center;gap:26px;background:#fff;border:2px solid #E2E8F0;border-radius:24px;padding:10px 26px 10px 10px">
<div style="flex:0 0 84px;height:84px;border-radius:18px;background:#EFF6FF;display:flex;align-items:center;justify-content:center">{icon(i,64)}</div>
<span style="flex:1;font-size:34px;font-weight:500">{n}</span><span style="font-size:38px;font-weight:700;color:#2563EB">{p}</span></div>''' for i, n, p in gifts_b)
add("2026-12-23_54b-visuel", "light", f'''{logo("light")}<span class="pill lime" style="position:absolute;right:96px;top:144px">Vidéo</span>
<div style="position:absolute;left:96px;top:262px;display:flex;align-items:center;gap:30px">{icon("gift",110)}<h1 style="font-size:84px">Idées cadeaux</h1></div>
<p class="sub" style="position:absolute;left:96px;top:392px;font-weight:500;color:#2563EB">jusqu'à 25 000 F</p>
<div style="position:absolute;left:96px;right:96px;top:490px;display:flex;flex-direction:column;gap:16px">{gl_b}</div>
<div style="position:absolute;left:96px;right:96px;top:1200px;display:flex;justify-content:space-between;align-items:center">
<span style="font-size:31px;font-weight:300;color:#334155">Payés à la réception, dans N'Djamena.</span><span class="pill pblue" style="font-weight:700">esouk.shop</span></div>''')

# ---------- 25 Dec: Christmas ----------
tree = '''<svg width="300" height="330" viewBox="0 0 300 330"><path d="M150 40l70 90h-36l66 86h-40l70 84H10l70-84H40l66-86H80z" fill="#2563EB"/><rect x="128" y="300" width="44" height="30" rx="6" fill="#0F172A"/>
<path d="M150 0l11 24 26 3-19 17 5 26-23-13-23 13 5-26-19-17 26-3z" fill="#A3E635"/>
<circle cx="120" cy="170" r="11" fill="#A3E635"/><circle cx="190" cy="240" r="11" fill="#A3E635"/><circle cx="100" cy="270" r="11" fill="#fff"/><circle cx="175" cy="125" r="9" fill="#fff"/><circle cx="215" cy="285" r="9" fill="#fff"/></svg>'''
add("2026-12-25_55-visuel", "light", f'''<div style="position:absolute;left:96px;right:96px;top:170px;height:14px;border-radius:7px;background:linear-gradient(90deg,#2563EB 0 50%,#A3E635 50% 100%)"></div>
<div style="position:absolute;left:0;right:0;top:290px;display:flex;justify-content:center">{tree}</div>
<div style="position:absolute;left:0;right:0;top:680px;text-align:center;font-size:44px;font-weight:300;color:#475569">25 décembre</div>
<h1 style="position:absolute;left:0;right:0;top:750px;text-align:center;font-size:132px">Joyeux Noël</h1>
<div style="position:absolute;left:0;right:0;top:920px;text-align:center;font-size:44px;font-weight:300;color:#334155">à toutes et à tous !</div>
{logo("light", "left:406px;top:1120px")}''')

# ---------- 31 Dec: New Year ----------
conf = "".join(f'<i style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:{c}"></i>' for x, y, s, c in
               [(120, 330, 22, "#A3E635"), (900, 300, 30, "#fff"), (820, 470, 18, "#A3E635"), (210, 520, 16, "#fff"), (960, 1040, 22, "#A3E635"),
                (110, 1080, 26, "#fff"), (700, 250, 14, "#fff"), (300, 1250, 14, "#A3E635")])
add("2026-12-31_57-visuel", "blue", f'''{scallop("top")}{conf}
<div style="position:absolute;left:0;right:0;top:380px;text-align:center;font-size:44px;font-weight:300">31 décembre</div>
<h1 style="position:absolute;left:0;right:0;top:450px;text-align:center;font-size:124px">Bonne année</h1>
<div style="position:absolute;left:0;right:0;top:590px;text-align:center;font-size:250px;font-weight:700;color:#A3E635;line-height:1;letter-spacing:-6px">2027</div>
<div style="position:absolute;left:120px;right:120px;top:880px;text-align:center;font-size:42px;font-weight:300;line-height:1.3">Merci pour 2026 et pour votre confiance.</div>
{logo("blue", "left:406px;top:1120px")}''')


# ================= Weekly review of 23 Dec 2026 =================
# 23 Dec v3 (54c): Crème de Batana now 10 000 F
gifts_c = [("pouch", "Pochette femme", "3 000 F"), ("earbuds", "Écouteurs", "3 000 F"), ("jar", "Crème de Batana", "10 000 F"),
           ("pot", "Lot de 3 plats isothermes", "17 000 F"), ("bag", "Sac féminin", "21 000 F")]
gl_c = "".join(f'''<div style="display:flex;align-items:center;gap:26px;background:#fff;border:2px solid #E2E8F0;border-radius:24px;padding:10px 26px 10px 10px">
<div style="flex:0 0 84px;height:84px;border-radius:18px;background:#EFF6FF;display:flex;align-items:center;justify-content:center">{icon(i,64)}</div>
<span style="flex:1;font-size:34px;font-weight:500">{n}</span><span style="font-size:38px;font-weight:700;color:#2563EB">{p}</span></div>''' for i, n, p in gifts_c)
add("2026-12-23_54c-visuel", "light", f'''{logo("light")}<span class="pill lime" style="position:absolute;right:96px;top:144px">Vidéo</span>
<div style="position:absolute;left:96px;top:262px;display:flex;align-items:center;gap:30px">{icon("gift",110)}<h1 style="font-size:84px">Idées cadeaux</h1></div>
<p class="sub" style="position:absolute;left:96px;top:392px;font-weight:500;color:#2563EB">jusqu'à 25 000 F</p>
<div style="position:absolute;left:96px;right:96px;top:490px;display:flex;flex-direction:column;gap:16px">{gl_c}</div>
<div style="position:absolute;left:96px;right:96px;top:1200px;display:flex;justify-content:space-between;align-items:center">
<span style="font-size:31px;font-weight:300;color:#334155">Payés à la réception, dans N'Djamena.</span><span class="pill pblue" style="font-weight:700">esouk.shop</span></div>''')

# 26 Dec: weekend deals
grid("2026-12-26_58-visuel", "Bons plans du week-end", "Week-end", [
    dict(icon="jar", name="Crème de Batana", shop="Ngarnaye Shop", now=10000, was=16000, pct=38),
    dict(icon="tube", name="Crème dépilatoire", shop="Ngarnaye Shop", now=6000, was=11000, pct=45),
    dict(icon="headphones", name="Écouteurs", shop="EST CONNECT GROUP", now=3000, was=5000, pct=40),
    dict(icon="shoe", name="Chaussures", shop="DINGS SHOPPING", now=15000, was=18000, pct=17),
], "Paiement à la livraison.")

# 28 Dec: sellers, start 2027 online
pts2 = ["Ouverte en quelques minutes, avec votre numéro", "Ouverture gratuite", "Vos clients paient à la livraison"]
lst2 = "".join(f'<div style="display:flex;gap:26px;align-items:center">{icon("check",64)}<span style="font-size:38px;font-weight:400;line-height:1.25">{t}</span></div>' for t in pts2)
add("2026-12-28_59-visuel", "blue", f'''{scallop("top")}{logo("blue")}<span class="pill lime" style="position:absolute;right:96px;top:144px">Commerçants</span>
<h1 style="position:absolute;left:96px;top:300px;font-size:100px">En 2027,<br>vendez en ligne</h1>
<div style="position:absolute;left:96px;right:96px;top:600px;display:flex;flex-direction:column;gap:40px">{lst2}</div>
<div style="position:absolute;left:96px;top:1010px;font-size:31px;font-weight:300">Votre adresse : <b style="font-weight:700">votre-boutique.esouk.shop</b></div>
<span class="pill lime" style="position:absolute;left:96px;top:1120px;font-weight:700;height:90px;border-radius:45px;font-size:36px">esouk.shop/fr/ouvrir-boutique</span>''')


def price_list(items):
    return "".join(f'''<div style="display:flex;align-items:center;gap:26px;background:#fff;border:2px solid #E2E8F0;border-radius:24px;padding:10px 26px 10px 10px">
<div style="flex:0 0 84px;height:84px;border-radius:18px;background:#EFF6FF;display:flex;align-items:center;justify-content:center">{icon(i,64)}</div>
<span style="flex:1;font-size:34px;font-weight:500">{n}</span><span style="font-size:38px;font-weight:700;color:#2563EB">{p}</span></div>''' for i, n, p in items)


# 30 Dec: keep dishes hot for the party (ETS SALEH), sorted by price
hot = [("bottle", "Bouteille isotherme 1 L", "5 000 F"), ("pot", "3 marmites isothermes", "10 000 F"),
       ("pot", "Lunch box inox, set de 3", "15 000 F"), ("pot", "3 plats isothermes", "17 000 F"),
       ("pot", "3 marmites noires", "20 000 F")]
add("2026-12-30_60-visuel", "light", f'''{logo("light")}<span class="pill lime" style="position:absolute;right:96px;top:144px">Maison</span>
<h1 style="position:absolute;left:96px;top:262px;font-size:84px">Au chaud pour la fête</h1>
<p class="sub" style="position:absolute;left:96px;top:372px;font-weight:500;color:#2563EB">Chez ETS SALEH, dès 5 000 F</p>
<div style="position:absolute;left:96px;right:96px;top:480px;display:flex;flex-direction:column;gap:16px">{price_list(hot)}</div>
<div style="position:absolute;left:96px;right:96px;top:1200px;display:flex;justify-content:space-between;align-items:center">
<span style="font-size:31px;font-weight:300;color:#334155">Payés à la réception, dans N'Djamena.</span><span class="pill pblue" style="font-weight:700">esouk.shop</span></div>''')

# 2 Jan: phone accessories from 1 000 F
grid("2027-01-02_61-visuel", "Accessoires dès 1 000 F", "Petits prix", [
    dict(icon="charger", name="Chargeur rapide", shop="EST CONNECT GROUP", now=1000, was=1500, pct=33),
    dict(icon="cable", name="Câble iPhone ou type C", shop="EST CONNECT GROUP", now=2000, was=3000, pct=33),
    dict(icon="phone", name="Pochette téléphone", shop="EST CONNECT GROUP", now=2500, was=3500, pct=29),
    dict(icon="charger", name="Tête de chargeur", shop="EST CONNECT GROUP", now=3000, was=4000, pct=25),
], "Paiement à la livraison.")

# 4 Jan: how delivery works
steps3 = [("1", "Vous commandez", "la boutique confirme"), ("2", "La boutique livre", "chez vous, dans N'Djamena"), ("3", "Vous payez", "en espèces, à la réception")]
rows3 = "".join(f'''<div style="display:flex;align-items:center;gap:30px;background:#fff;border:2px solid #E2E8F0;border-radius:28px;padding:26px 30px">
<div style="flex:0 0 76px;height:76px;border-radius:38px;background:#2563EB;color:#fff;font-size:40px;font-weight:700;display:flex;align-items:center;justify-content:center">{n}</div>
<div><div style="font-size:42px;font-weight:700;line-height:1.1">{t}</div><div style="font-size:31px;font-weight:300;color:#334155">{d}</div></div></div>''' for n, t, d in steps3)
add("2027-01-04_62-visuel", "light", f'''{logo("light")}<span class="pill lime" style="position:absolute;right:96px;top:144px">Livraison</span>
<h1 style="position:absolute;left:96px;top:270px;font-size:88px">Comment se passe<br>la livraison ?</h1>
<div style="position:absolute;left:96px;right:96px;top:520px;display:flex;flex-direction:column;gap:22px">{rows3}</div>
<span class="pill pblue" style="position:absolute;left:96px;top:1080px;font-weight:700;height:86px;border-radius:43px;font-size:34px">Livraison 1 000 F</span>
<div style="position:absolute;left:96px;top:1196px;font-size:31px;color:#2563EB;font-weight:500">Frais affichés avant de valider · esouk.shop</div>''')

# 6 Jan: sellers, 3 steps to start well
steps4 = [("store", "Ouvrez votre boutique", "Avec votre numéro, en quelques minutes."), ("camera", "Ajoutez vos produits", "3 à 5 photos claires par fiche."),
          ("phone", "Partagez votre lien", "votre-boutique.esouk.shop")]
rows4 = "".join(f'''<div style="display:flex;align-items:center;gap:30px;background:#1E293B;border-radius:28px;padding:24px 30px">
<div style="flex:0 0 110px;height:110px;border-radius:24px;background:#0F172A;display:flex;align-items:center;justify-content:center">{icon(i,80)}</div>
<div><div style="font-size:42px;font-weight:700;line-height:1.1">{t}</div><div style="font-size:31px;font-weight:300;color:#CBD5E1">{d}</div></div></div>''' for i, t, d in steps4)
add("2027-01-06_63-visuel", "dark", f'''{logo("dark")}<span class="pill lime" style="position:absolute;right:96px;top:144px">Commerçants</span>
<h1 style="position:absolute;left:96px;top:280px;font-size:92px">Bien démarrer<br>en 3 étapes</h1>
<div style="position:absolute;left:96px;right:96px;top:540px;display:flex;flex-direction:column;gap:22px">{rows4}</div>
<span class="pill lime" style="position:absolute;left:96px;top:1120px;font-weight:700;height:90px;border-radius:45px;font-size:36px">esouk.shop/fr/ouvrir-boutique</span>''')


# ================= Weekly review of 27 Dec 2026 =================
# 30 Dec v2 (60b): ETS SALEH's kitchen items are no longer online -> current deals for New Year's Eve
grid("2026-12-30_60b-visuel", "Pour le réveillon", "Réveillon", [
    dict(icon="shoe", name="Chaussures", shop="DINGS SHOPPING", now=15000, was=18000, pct=17),
    dict(icon="bag", name="Sac féminin", shop="Vêtements", now=21000, was=25000, pct=16),
    dict(icon="pouch", name="Pochette femme", shop="EST CONNECT GROUP", now=3000, was=5000, pct=40),
    dict(icon="jar", name="Crème de Batana", shop="Ngarnaye Shop", now=10000, was=16000, pct=38),
], "Paiement à la livraison.")

# 8 Jan: buyers, ordering is simple
steps5 = [("1", "Choisissez", "un produit dans une boutique"), ("2", "Commandez", "avec votre numéro de téléphone"), ("3", "Payez", "en espèces, à la réception")]
rows5 = "".join(f'''<div style="display:flex;align-items:center;gap:30px;background:rgba(255,255,255,.12);border-radius:28px;padding:26px 30px">
<div style="flex:0 0 76px;height:76px;border-radius:38px;background:#A3E635;color:#0F172A;font-size:40px;font-weight:700;display:flex;align-items:center;justify-content:center">{n}</div>
<div><div style="font-size:42px;font-weight:700;line-height:1.1">{t}</div><div style="font-size:31px;font-weight:300;opacity:.9">{d}</div></div></div>''' for n, t, d in steps5)
add("2027-01-08_64-visuel", "blue", f'''{scallop("top")}{logo("blue")}<span class="pill lime" style="position:absolute;right:96px;top:144px">Acheteurs</span>
<h1 style="position:absolute;left:96px;top:280px;font-size:96px">Commander,<br>c'est simple</h1>
<div style="position:absolute;left:96px;right:96px;top:540px;display:flex;flex-direction:column;gap:22px">{rows5}</div>
<div style="position:absolute;left:96px;top:1080px;font-size:31px;font-weight:300">Livraison 1 000 F, affichée avant de valider.</div>
<span class="pill lime" style="position:absolute;left:96px;top:1160px;font-weight:700;height:90px;border-radius:45px;font-size:36px">esouk.shop</span>''')

# 10 Jan: weekend deals
grid("2027-01-10_65-visuel", "Bons plans du week-end", "Week-end", [
    dict(icon="bottle", name="Huile de Batana", shop="Ngarnaye Shop", now=10000, was=13500, pct=26),
    dict(icon="tube", name="Crème dépilatoire", shop="Ngarnaye Shop", now=6000, was=11000, pct=45),
    dict(icon="headphones", name="Écouteurs", shop="EST CONNECT GROUP", now=3000, was=5000, pct=40),
    dict(icon="cable", name="Câble iPhone", shop="EST CONNECT GROUP", now=5000, was=8000, pct=38),
], "Paiement à la livraison.")


# ---------- render ----------
def render_png(out, only=()):
    from playwright.sync_api import sync_playwright
    only = set(only)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = br.new_page(viewport={"width": 1080, "height": 1350})
        tmp = "/tmp/esouk_slide.html"
        for name, html in SLIDES.items():
            if only and name not in only:
                continue
            open(tmp, "w").write(html)
            pg.goto("file://" + tmp)
            pg.wait_for_timeout(150)
            pg.screenshot(path=os.path.join(out, name + ".png"))
            print("ok", name)
        br.close()


if __name__ == "__main__":
    render_png(OUT, sys.argv[2:])
