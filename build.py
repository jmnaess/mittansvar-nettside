import markdown, pathlib, sys
src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2]); out.mkdir(exist_ok=True)
CSS = """
:root{--bg:#FFFDF7;--surface:#FFFFFF;--surface-muted:#FAF6EF;--text:#2B2118;--muted:#6B5E52;--border:#F1EBE1;--border-strong:#E4DCCF;--primary:#0E6E6E;--primary-pressed:#0A5252;--on-primary:#FFFFFF;--primary-soft:#E3F3F1;--sun-soft:#FFF4D1;--shadow:0 2px 10px rgba(43,33,24,.07)}
@media (prefers-color-scheme:dark){:root{--bg:#1C1712;--surface:#28211A;--surface-muted:#322A21;--text:#F5EDE1;--muted:#BFB1A0;--border:#3A3128;--border-strong:#4D4236;--primary:#5CBDB6;--primary-pressed:#4AA59F;--on-primary:#14201F;--primary-soft:#173230;--sun-soft:#3A2F14;--shadow:0 2px 10px rgba(0,0,0,.35)}}
@font-face{font-family:Fredoka;font-weight:600;font-display:swap;src:url(fonts/fredoka-600.woff2) format("woff2")}
@font-face{font-family:Nunito;font-weight:400;font-display:swap;src:url(fonts/nunito-400.woff2) format("woff2")}
@font-face{font-family:Nunito;font-weight:600;font-display:swap;src:url(fonts/nunito-600.woff2) format("woff2")}
@font-face{font-family:Nunito;font-weight:700;font-display:swap;src:url(fonts/nunito-700.woff2) format("woff2")}
@font-face{font-family:Nunito;font-weight:800;font-display:swap;src:url(fonts/nunito-800.woff2) format("woff2")}
:root{--font-heading:Fredoka,Nunito,system-ui,sans-serif;--font-body:Nunito,system-ui,-apple-system,"Segoe UI",sans-serif}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:17px/1.6 var(--font-body)}
.wrap{max-width:720px;margin:0 auto;padding:24px 20px 48px}
header{display:flex;align-items:center;gap:12px;padding:8px 0 24px}
header a.brand{display:flex;align-items:center;gap:10px;color:var(--text);text-decoration:none;font-family:var(--font-heading);font-weight:600;font-size:20px}
header img{width:40px;height:40px;border-radius:10px}
nav{margin-left:auto;display:flex;gap:16px;font-size:15px}
a{color:var(--muted);text-decoration:underline;text-underline-offset:2px}
a:hover{color:var(--text)}
h1,h2,h3{font-family:var(--font-heading);font-weight:600}
h1{font-size:34px;line-height:1.2;margin:8px 0 12px}
h2{font-size:22px;margin:36px 0 8px}
.lead{font-size:20px;color:var(--muted)}
.card{background:var(--surface);border:1px solid var(--border);border-radius:20px;padding:20px;margin:20px 0;box-shadow:var(--shadow)}
table{width:100%;border-collapse:collapse;font-size:15px;margin:12px 0;display:block;overflow-x:auto}
th,td{text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid var(--border)}
th{color:var(--muted);font-weight:700}
.meta{color:var(--muted);font-size:15px}
footer{margin-top:48px;padding-top:16px;border-top:1px solid var(--border);color:var(--muted);font-size:14px}
ul.features{padding-left:0;list-style:none}
ul.features li{background:var(--surface);border:1px solid var(--border);border-radius:14px;padding:14px 16px;margin:10px 0}
ul.features b{display:block}
"""
def page(title, body, desc, wide=False):
    return f"""<!doctype html>
<html lang="nb">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:site_name" content="MittAnsvar">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://mittansvar.app/delingsbilde.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="fonts/fredoka-600.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
</head>
<body>
<div class="wrap{' wide' if wide else ''}">
<header><a class="brand" href="./"><img src="icon.png" alt="">MittAnsvar</a>
<nav><a href="personvern.html">Personvern</a><a href="support.html">Support</a></nav></header>
<main>
{body}
</main>
<footer>MittAnsvar er laget av John Martin Næss, som en privat app. Den er ikke tilknyttet noen offentlig etat.<br>
<a href="mailto:hei@mittansvar.app">hei@mittansvar.app</a> · <a href="personvern.html">Personvern</a> · <a href="vilkar.html">Vilkår</a> · <a href="slett-konto.html">Slett konto</a> · <a href="support.html">Support</a></footer>
</div>
</body>
</html>
"""
md = (src/"personvern.md").read_text()
body = markdown.markdown(md, extensions=["tables","toc"])
body = body.replace("<p>Sist oppdatert:", '<p class="meta">Sist oppdatert:',1)
(out/"personvern.html").write_text(page("Personvern – MittAnsvar", body, "Hvordan MittAnsvar behandler opplysninger om familien din."))

for name, title, desc in [
    ("vilkar", "Brukervilkår – MittAnsvar", "Vilkårene for å bruke MittAnsvar."),
    ("slett-konto", "Slett konto – MittAnsvar", "Slik sletter du kontoen og opplysningene dine i MittAnsvar."),
]:
    b = markdown.markdown((src/f"{name}.md").read_text(), extensions=["tables","toc"])
    b = b.replace("<p>Sist oppdatert:", '<p class="meta">Sist oppdatert:',1)
    (out/f"{name}.html").write_text(page(title, b, desc))

# Forsiden (index.html) redigeres direkte som egen fil – den bygges ikke her.

support = """<h1>Support</h1>
<p class="lead">Trenger du hjelp, har du funnet en feil, eller har du et forslag? Skriv til <a href="mailto:hei@mittansvar.app">hei@mittansvar.app</a>. Vi svarer så fort vi kan, vanligvis innen et par dager.</p>
<h2>Vanlige spørsmål</h2>
<div class="card"><b>Hvordan sletter jeg kontoen min?</b><br>Åpne appen og gå til «Innstillinger» → «Slett konto». Er du den siste voksne i husstanden, slettes hele husstanden. Du kan også be om sletting uten appen på <a href="slett-konto.html">siden for sletting av konto</a>. Les mer i <a href="personvern.html#hvor-lenge-vi-lagrer-og-sletting">personvernerklæringen</a>.</div>
<div class="card"><b>Hvordan kommer barna inn i appen?</b><br>Barna trenger ikke e-post. En voksen legger inn barnet og kobler barnets enhet med en QR-kode eller en kode på 8 tegn.</div>
<div class="card"><b>Hvordan viser jeg familieskjermen i en nettleser?</b><br>Åpne <a href="https://skjerm.mittansvar.app">skjerm.mittansvar.app</a> i nettleseren på PC-en, nettbrettet eller skjermen, og velg «Sett opp familieskjerm». Du trenger en kode fra en voksen: «Husstand» → «Legg til familieskjerm» i appen. Adressen viser bare familieskjermen. Alt annet gjør du i appen.</div>
<div class="card"><b>Fikk du ikke innloggingskoden?</b><br>Sjekk søppelposten. Koden kommer fra noreply@mittansvar.app.</div>
<div class="card"><b>Personvern</b><br>Spørsmål om personvern sender du til <a href="mailto:personvern@mittansvar.app">personvern@mittansvar.app</a>.</div>
"""
(out/"support.html").write_text(page("Support – MittAnsvar", support, "Hjelp og kontakt for MittAnsvar."))
(out/"CNAME").write_text("mittansvar.app\n")
(out/".nojekyll").write_text("")
