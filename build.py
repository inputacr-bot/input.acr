import json, os, shutil
from html import escape as e
# ---- Edit your content here ----
NAME, TAG = "InputACR", "Learn. Create. Share. Innovate."
LOGO, EMAIL = "brand/InputACR__logo_.png", "input.acr@gmail.com"
SITE = os.getenv("SITE_URL", "").rstrip("/")  # your live domain
LINKS = {"Developer platforms": [("GitHub","https://github.com/inputacr-bot"),("GitLab","https://gitlab.com/input.acr")],
 "Social and media": [("YouTube","https://www.youtube.com/@InputACR"),("Spotify","https://open.spotify.com/user/31njr2rz4mgxpkgdnblkmdpycbc4"),("Threads","https://www.threads.com/@input.acr"),("Facebook","https://www.facebook.com/profile.php?id=61597328855969"),("X","https://x.com/InputACR"),("Pinterest","https://pin.it/7GyLOXkLc")],
 "Identity and contact": [("Gravatar","https://gravatar.com/inputacr"),("Email","mailto:"+EMAIL)]}
# Add items as {"title":..,"text":..,"category":..,"url":..,"meta":"version, size, license, checksum"}
PROJECTS, DOWNLOADS, RESOURCES = [], [], []
CATS = {"projects":["Web Development","Software","Android","Cybersecurity Education","Open Source","Creative Tools"],
 "downloads":["Android APKs","Windows software","Linux tools","Developer tools","Scripts","Templates","Video presets","Design assets","Project files","Other"],
 "resources":["Technology","Cybersecurity","Ethical Hacking Education","Programming","Web Development","Software Development","Android Development","Video Editing","Graphic Design","Digital Tools","Open Source"]}
# --------------------------------
NAV = ["about","projects","downloads","resources","community","links","contact"]
def a(label,url,cls=""):
    ext = ' target="_blank" rel="noopener noreferrer"' if url.startswith("http") else ""
    return f'<a class="{cls}" href="{e(url)}"{ext}>{e(label)}</a>'
ICONS=json.load(open("icons.json"))
def links(group=None):
    return '<div class="social">'+"".join(f'<a class="chip" href="{e(u)}"'+(' target="_blank" rel="noopener noreferrer"' if u.startswith("http") else "")+f'><i>{ICONS.get(l,"")}</i><span>{l}</span><b aria-hidden="true">↗</b></a>' for g,v in LINKS.items() if group in (None,g) for l,u in v)+'</div>'
def sec(h,body): return f"<section><h2>{h}</h2>{body}</section>"
def p(t): return f"<p>{t}</p>"
def library(kind,items):
    opts="".join(f"<option>{c}</option>" for c in CATS[kind])
    cards="".join(f'<article data-c="{e(i["category"])}"><h2>{e(i["title"])}</h2><p>{e(i["text"])}</p><small>{e(i["category"])}. {e(i.get("meta",""))}</small><p>{a("Open "+i["title"],i["url"])}</p></article>' for i in items)
    return f'<div class="row"><input id="q" type="search" aria-label="Search {kind}" placeholder="Search {kind}"><select id="c" aria-label="Category"><option value="">All categories</option>{opts}</select></div><div class="grid">{cards}</div><p id="none" role="status" hidden>Nothing here matches yet. Try another category, or {a("follow InputACR","links.html")} for new releases.</p>'
topics = [("Technology","Modern tools, tutorials and emerging ideas."),("Cybersecurity","Defensive, legal and authorized learning only."),("Development","Web, software, APIs and Android."),("Creative technology","Video editing, design and content creation."),("Open source","Public code, contribution and collaboration.")]
areas = '<div class="bento">'+"".join(f"<article><h3>{t}</h3><p>{d}</p></article>" for t,d in topics)+'</div>'
KEY=os.getenv("TURNSTILE_SITE_KEY","")
TS=f'<div class="cf-turnstile" data-sitekey="{e(KEY)}"></div><script src="https://challenges.cloudflare.com/turnstile/v0/api.js" defer></script>' if KEY else ""
CONTACT=f"""<section class="contact" id="contact-us"><div><div class="orbit" aria-hidden="true"></div><h2>Let's Connect &amp; Build Something Great.</h2><p>Have a question, a business inquiry, a project idea, or need assistance? We're always here to help.</p><p>Whether you want to discuss a collaboration, explore business opportunities, request support, or simply get in touch, feel free to contact us.</p><p>We're always ready to listen, help, and build something meaningful together. Don't hesitate to reach out!</p></div>
<form id="mail"><label>To<input value="{EMAIL}" readonly></label><label>From<input name="from" type="email" required maxlength="254" autocomplete="email" placeholder="you@example.com"></label><label>Subject<input name="subject" required maxlength="150"></label><label>Message<textarea name="message" rows="6" required minlength="10" maxlength="5000"></textarea></label><input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">{TS}<button class="main">Send message</button><p role="status"></p><noscript>Email {EMAIL} directly.</noscript></form></section>"""
PAGES = {
"index":("Home", f'<div class="hero"><h1>Explore technology. Build ideas. Create the future.</h1><p><b>{TAG}</b></p><p>InputACR is a technology-focused digital platform where learning, development, creativity, open-source projects and community collaboration come together.</p><div class="row">{a("Explore projects","projects.html","chip main")}{a("Browse resources","resources.html","chip")}{a("Join the community","community.html","chip")}</div></div>'+sec("What we explore",areas)+sec("Find InputACR",links())),
"about":("About", p("InputACR is an independent technology and digital innovation brand. Technology without boundaries.")+sec("Vision",p("A connected ecosystem where people discover technology, learn skills, explore projects and collaborate."))+sec("Mission",p("Make technology more accessible through learning, creativity, development and sharing."))+sec("Values",p("Openness, responsibility, curiosity and respect. We learn by building, share what we learn, and welcome contributions."))+sec("Focus",areas)),
"projects":("Projects",library("projects",PROJECTS)),
"downloads":("Downloads",p("Verify the source and any published checksum before running a file. Files are not virus-scanned by InputACR.")+library("downloads",DOWNLOADS)),
"resources":("Resources",library("resources",RESOURCES)),
"community":("Community",p("For learners, developers, designers and creators.")+sec("Contribute",p("Pick a public repository, read its README, open an issue to discuss your idea, then send a focused pull or merge request."))+sec("Guidelines",p("Be respectful. Credit others. Share only what you have the right to share. Test security only where you have permission."))+sec("Code",links("Developer platforms"))),
"links":("Links","".join(sec(g,links(g)) for g in LINKS)),
"contact":("Contact",p("For collaboration, project inquiries and general questions, email us.")+p(a(EMAIL,"mailto:"+EMAIL,"chip main"))+p(a("Write a message","#contact-us","chip"))),
"privacy":("Privacy Policy",p("This site has no accounts or analytics of its own. The contact form sends your email address, subject and message through Cloudflare and Resend to our inbox. Your theme choice is stored in your browser. The hosting provider and Google Fonts may receive technical data such as your IP address. Email you send is used to reply to you.")),
"terms":("Terms of Use",p("Content is provided for general and educational purposes, without warranty. Use it lawfully. Security material is for authorized use only. Third-party sites have their own terms.")),
"disclaimer":("Download Disclaimer",p("Download at your own risk. Check each item’s source, license and checksum. InputACR does not claim files are virus-scanned and does not permit unauthorized copyrighted material.")),
}
CSS = """:root{--bg:#080B12;--card:#141D2B;--text:#F8FAFC;--mute:#94A3B8;--acc:#6366F1;--cy:#06B6D4}
[data-theme=light]{--bg:#fff;--card:#eef1f8;--text:#101622;--mute:#475569;--cy:#0e7490}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:17px/1.6 'Space Grotesk',system-ui,sans-serif}
a{color:var(--cy)}:focus-visible{outline:3px solid var(--cy);outline-offset:2px}
header,main,footer{max-width:1100px;margin:auto;padding:16px 20px}header{display:flex;flex-wrap:wrap;align-items:center;gap:12px}
.brand{display:flex;align-items:center;gap:10px;margin-right:auto;color:var(--text);font-weight:700;font-size:22px;text-decoration:none}.brand img{width:46px;height:46px;object-fit:contain;background:#fff;border-radius:10px}
nav{display:flex;gap:16px}nav a{color:var(--mute);text-decoration:none}nav a[aria-current]{color:var(--text);text-decoration:underline}
button,input,select,.chip{font:inherit;color:var(--text);background:var(--card);border:1px solid #64748b66;border-radius:8px;padding:9px 14px;text-decoration:none}.main{background:#4f46e5;color:#fff}
#menu{display:none}.row{display:flex;flex-wrap:wrap;gap:10px}
h1{font-size:clamp(2rem,6vw,4rem);line-height:1.08;max-width:16ch}p,dd{max-width:68ch}.hero{padding:32px 0}section{margin:44px 0}
dl{display:grid;grid-template-columns:minmax(120px,240px) 1fr;gap:14px}dt{font-weight:700;border-left:6px solid var(--acc);border-radius:3px;padding-left:12px}dd{margin:0;color:var(--mute)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px;margin-top:20px}article{background:var(--card);border-radius:12px;padding:18px}footer{color:var(--mute);margin-top:40px}
@media(max-width:850px){#menu{display:block}nav{display:none;width:100%;flex-direction:column}nav.open{display:flex}}"""
JS = """const $=s=>document.querySelector(s),r=document.documentElement;
try{r.dataset.theme=localStorage.theme||''}catch(x){}
$('#theme').onclick=()=>{const t=r.dataset.theme=='light'?'dark':'light';r.dataset.theme=t;try{localStorage.theme=t}catch(x){}};
$('#menu').onclick=e=>e.target.setAttribute('aria-expanded',$('nav').classList.toggle('open'));
if($('#q')){const f=()=>{let n=0;document.querySelectorAll('article').forEach(a=>{const ok=a.textContent.toLowerCase().includes($('#q').value.toLowerCase())&&(!$('#c').value||a.dataset.c==$('#c').value);a.hidden=!ok;n+=ok});$('#none').hidden=n>0};
$('#q').value=new URLSearchParams(location.search).get('q')||'';$('#q').oninput=$('#c').onchange=f;f()}"""
# Site-wide search over every page and library item
index="".join(f'<article data-c=""><h2>{a(t,k+".html")}</h2><p>{e(" ".join(CATS.get(k,[])))}</p><div hidden>{b}</div></article>' for k,(t,b) in PAGES.items() if k not in CATS)
index+="".join(f'<article data-c=""><h2>{a(k.title(),k+".html")}</h2><p>{", ".join(v)}</p></article>' for k,v in CATS.items())
index+="".join(f'<article data-c=""><h2>{a(i["title"],i["url"])}</h2><p>{e(i["text"]+" "+i["category"])}</p></article>' for i in PROJECTS+DOWNLOADS+RESOURCES)
index=index.replace('id="q"','').replace('id="c"','').replace('id="none"','')
PAGES["search"]=("Search",f'<input id="q" type="search" aria-label="Search the site" placeholder="Search InputACR"><select id="c" hidden><option value=""></option></select><div class="grid">{index}</div><p id="none" role="status" hidden>No results. Try a shorter word.</p>')
shutil.rmtree("dist",ignore_errors=True); shutil.copytree("public","dist")
for k,(t,body) in PAGES.items():
    nav="".join(f'<a href="{n}.html"{" aria-current=page" if n==k else ""}>{n.title()}</a>' for n in ["index"]+NAV+["search"]).replace(">Index<",">Home<")
    brand=f'<a class="brand" href="index.html"><img src="{LOGO}" alt="" width="46" height="46">{NAME}</a>'
    d=e(f"{t} at {NAME}. {TAG}"); title=f"{t} | {NAME}"
    can=f'<link rel="canonical" href="{SITE}/{k}.html"><meta property="og:image" content="{SITE}/{LOGO}">' if SITE else ""
    h="" if k=="index" else f"<h1>{t}</h1>"
    open(f"dist/{k}.html","w").write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{d}"><meta property="og:title" content="{title}"><meta property="og:description" content="{d}"><meta name="twitter:card" content="summary">{can}<link rel="icon" href="{LOGO}"><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;700&display=swap" rel="stylesheet"><style>{CSS}</style><link rel="stylesheet" href="fx.css"></head><body><header>{brand}<button id="menu" aria-expanded="false">Menu</button><nav aria-label="Main">{nav}</nav><button id="theme">Theme</button></header><main>{h}{body}</main>{CONTACT}<footer>{brand}<p>{TAG}</p><p class="row">{"".join(a(n.title(),n+".html") for n in NAV)}</p>{links()}<p>{a("Privacy","privacy.html")} {a("Terms","terms.html")} {a("Download disclaimer","disclaimer.html")}</p></footer><script>{JS}</script><script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script><script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script><script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script><script src="fx.js"></script></body></html>')
robots="User-agent: *\nAllow: /\n"
if SITE:
    robots+=f"Sitemap: {SITE}/sitemap.xml\n"
    open("dist/sitemap.xml","w").write('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{SITE}/{k}.html</loc></url>" for k in PAGES)+"</urlset>")
open("dist/robots.txt","w").write(robots)
