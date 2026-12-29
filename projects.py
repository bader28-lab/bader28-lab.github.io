"""Build the project pages served by bader.page: slides, report pages and SQL queries, under one navigation bar.

Usage: python projects.py   (needs mistune and pygments; reads the public repositories cloned next to each project)
"""
import html
import re
from pathlib import Path

import mistune
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import SqlLexer

ROOT = Path(__file__).parent
REPOS = ROOT.parents[2]
GH = 'https://github.com/bader28-lab'
CSS = """
:root{--accent:#ff3300;--ink:#111;--line:#e4e4e4;--bar:52px;--side:300px}*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:calc(var(--bar) + 16px)}
body{margin:0;color:var(--ink);background:#fff;font:16px/1.6 Nunito,system-ui,sans-serif}h1,h2{font-family:Archivo,system-ui,sans-serif;font-weight:800;letter-spacing:-.025em}
.nb-bar{position:fixed;inset:0 0 auto 0;height:var(--bar);z-index:50;display:flex;align-items:center;gap:22px;padding:0 24px;background:#fff;border-bottom:1px solid var(--line);font:500 14px/1 -apple-system,"Segoe UI",Roboto,sans-serif;white-space:nowrap;overflow-x:auto}
.nb-bar a{color:var(--ink);text-decoration:none;padding:19px 0 16px;border-bottom:3px solid transparent}.nb-bar .nom{font-weight:800}.nb-bar a:hover,.nb-bar a.on{border-color:var(--accent)}
.nb-bar .avis{color:#666;font-weight:400}.nb-bar button{margin-left:auto;font:inherit;padding:8px 14px;border:1px solid var(--ink);background:#fff;color:var(--ink);cursor:pointer}.nb-bar button:hover{background:var(--ink);color:#fff}
"""
CSS_SLIDES = """
.slides{position:fixed;inset:var(--bar) 0 0 0;overflow-y:auto;scroll-snap-type:y mandatory;background:FOND;outline:0}.slides:fullscreen{inset:0}
.slides section{height:100%;scroll-snap-align:start;display:grid;place-items:center}.slides img{display:block;width:100%;height:100%;object-fit:contain}
.num{position:fixed;right:14px;bottom:12px;z-index:9;background:#fff;color:#111;border:1px solid var(--line);padding:4px 10px;font-size:13px}
.note{position:fixed;left:14px;bottom:12px;z-index:9;background:#fff;color:#111;border:1px solid var(--line);padding:4px 10px;font-size:13px;max-width:calc(100% - 110px)}
@media(max-width:700px) and (orientation:portrait){.slides{scroll-snap-type:none}.slides section{height:auto;margin-bottom:10px}.slides img{height:auto}}
"""
CSS_DECK = """
body{overflow:hidden}.cadre{position:fixed;inset:var(--bar) 0 0 0;width:100%;height:calc(100% - var(--bar));border:0;background:FOND}
"""
CSS_PAGES = """
.pages{position:fixed;inset:var(--bar) 0 auto 0;height:44px;z-index:40;display:flex;gap:4px;padding:0 20px;background:#fafafa;border-bottom:1px solid var(--line);overflow-x:auto;white-space:nowrap}
.pages button{font:500 13px/1 inherit;font-family:inherit;border:0;border-bottom:3px solid transparent;background:none;color:#444;padding:0 10px;cursor:pointer}.pages button:hover,.pages button.on{color:#111;border-color:var(--accent)}
.slides{inset:calc(var(--bar) + 44px) 0 0 0}
"""
CSS_SQL = """
.nb-toc{position:fixed;top:var(--bar);left:0;bottom:0;width:var(--side);overflow-y:auto;padding:20px 16px 40px 24px;border-right:1px solid var(--line);background:#fafafa;font-size:13px;line-height:1.4}
.nb-toc a{display:block;color:#444;text-decoration:none;padding:4px 8px;border-left:2px solid transparent}.nb-toc a:hover{border-color:var(--accent);background:#fff}.nb-toc b{display:block;margin:16px 0 4px;padding:0 8px}
main{margin-left:var(--side);padding:calc(var(--bar) + 28px) 32px 90px}main>*{max-width:1040px;margin-left:auto;margin-right:auto}
h1{font-size:2rem;line-height:1.2}h2{font-size:1.5rem;margin-top:64px;border-top:2px solid var(--ink);padding-top:18px}h3{font-size:1.1rem;line-height:1.4;margin-top:40px}
.highlight{background:#f5f5f5;border:1px solid var(--line);padding:14px 16px;overflow-x:auto;font-size:13.5px;line-height:1.5}.highlight pre{margin:0}.tab{overflow-x:auto}
table{border-collapse:collapse;font-size:14px;margin:12px 0;font-variant-numeric:tabular-nums}th,td{text-align:left;padding:6px 14px 6px 0;border-bottom:1px solid var(--line)}th{border-color:var(--ink)}.sans-code .highlight{display:none}
@media(max-width:1000px){.nb-toc{display:none}main{margin-left:0;padding:calc(var(--bar) + 16px) 16px 60px}}
"""
JS_SLIDES = """
const s=document.querySelector('.slides'),p=[...s.children],n=document.querySelector('.num'),b=document.querySelector('.nb-bar button');let i=0;
new IntersectionObserver(l=>l.forEach(e=>{if(e.isIntersecting){i=p.indexOf(e.target);n.textContent=(i+1)+' / '+p.length}}),{root:s,threshold:.55}).observe.call;
const o=new IntersectionObserver(l=>l.forEach(e=>{if(e.isIntersecting){i=p.indexOf(e.target);n.textContent=(i+1)+' / '+p.length}}),{root:s,threshold:.55});p.forEach(x=>o.observe(x));
addEventListener('keydown',e=>{const d={ArrowRight:1,ArrowDown:1,PageDown:1,' ':1,ArrowLeft:-1,ArrowUp:-1,PageUp:-1}[e.key];if(!d||e.target.closest('a,button'))return;e.preventDefault();const c=p[Math.max(0,Math.min(p.length-1,i+d))];c.scrollIntoView({behavior:'smooth'})});
b.hidden=!document.fullscreenEnabled;b.onclick=()=>{s.requestFullscreen();b.blur()};
"""
JS_SLIDES = '\n'.join(x for x in JS_SLIDES.split('\n') if 'observe.call' not in x)
JS_DECK = """
const f=document.querySelector('.cadre'),b=document.querySelector('.nb-bar button');f.onload=()=>f.focus();b.hidden=!document.fullscreenEnabled;b.onclick=()=>{f.requestFullscreen();f.focus()};
"""
JS_VIZ = JS_DECK + """
/* Tableau de bord de 1900 px de large : réduit pour tenir dans la fenêtre, jamais sous 45 % */
const v=()=>{const z=document.fullscreenElement?1:Math.max(.45,Math.min(1,innerWidth/1920));f.style.width=innerWidth/z+'px';f.style.height=(innerHeight-60)/z+'px';f.style.transform=`scale(${z})`;f.style.transformOrigin='0 0'};v();addEventListener('resize',v);document.addEventListener('fullscreenchange',v);
"""
JS_PAGES = """
const t=[...document.querySelectorAll('.pages button')];t.forEach((x,k)=>x.onclick=()=>{p[k].scrollIntoView({behavior:'smooth'});x.blur()});
const v=new IntersectionObserver(l=>l.forEach(e=>{if(e.isIntersecting)t.forEach((x,k)=>x.classList.toggle('on',p[k]===e.target))}),{root:s,threshold:.55});p.forEach(x=>v.observe(x));
"""
JS_SQL = """
const b=document.querySelector('.nb-bar button');b.onclick=()=>{b.textContent=document.body.classList.toggle('sans-code')?'Afficher le code':'Masquer le code'};
"""


def page(titre, projet, repo, onglets, actif, corps, css, js, bouton, lang='fr', description='', avis=''):
    """One page: navigation bar, content, script."""
    liens = ''.join(f'<a href="{u}"{" class=on aria-current=page" if u == actif else ""}>{t}</a>' for t, u in onglets)
    canon = f'https://bader.page/{repo}/' + ('' if actif == './' else actif)
    return f'''<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre} | {projet}</title><meta name="description" content="{html.escape(description)}"><link rel="canonical" href="{canon}"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><style>{CSS}{css}</style><link rel="stylesheet" href="/menu.css"><script src="/menu.js"></script></head>
<body><nav class="nb-bar" aria-label="Navigation"><a class="nom" href="/">Bader B.</a>{liens}<a href="{GH}/{repo}">GitHub</a>{avis}<button type="button">{bouton}</button></nav>
{corps}<script>{js}</script></body></html>
'''


def diapos(dossier, images, textes, fond, note=''):
    """Slides or report pages, one image per screen."""
    s = ''.join(f'<section><img src="{dossier}/{f}" alt="{html.escape(t)}"{"" if k < 2 else " loading=lazy"}></section>' for k, (f, t) in enumerate(zip(images, textes)))
    note = f'<p class="note" style="margin:0">{note}</p>' if note else ''
    return f'<div class="slides" tabindex="-1">{s}</div>{note}<p class="num" style="margin:0" aria-live="polite">1 / {len(images)}</p>', CSS_SLIDES.replace('FOND', fond)


def deck(source, titre, fond):
    """An HTML presentation or a live dashboard, shown under the navigation bar."""
    return f'<iframe class="cadre" src="{source}" title="{html.escape(titre)}" allowfullscreen></iframe>', CSS_DECK.replace('FOND', fond)


def requetes(projet_local, titre, intro):
    """SQL queries, each with its comment and its result."""
    base = REPOS / projet_local / 'repo_github'
    fmt = HtmlFormatter(style='default')
    md = mistune.create_markdown(plugins=['table'])
    corps, toc = f'<h1>{titre}</h1><p>{intro}</p>', ''
    for nom, partie in (('02_business_questions', 'Business questions'), ('03_data_quality_checks', 'Data quality checks'), ('04_going_further', 'Going further')):
        sql = (base / f'sql/{nom}.sql').read_text()
        res = (base / f'results/{nom}.md').read_text()
        code = {m[1]: (m[2], m[3].strip()) for m in re.finditer(r'/\* ((?:Q|DQ|GF)\d+)\. (.*?)\*/\s*(.*?)(?=/\* (?:Q|DQ|GF)\d+\.|\Z)', sql, re.S)}
        blocs = re.findall(r'^## ((?:Q|DQ|GF)\d+)\. (.*?)\n(.*?)(?=^## |\Z)', res, re.S | re.M)
        assert len(blocs) == len(code), (nom, len(blocs), len(code))
        corps += f'<h2>{partie}</h2>'
        toc += f'<b>{partie}</b>'
        for ident, question, resultat in blocs:
            commentaire, requete = code[ident]
            suite = ' '.join(x.strip() for x in commentaire.strip().split('\n')[1:])
            corps += (f'<h3 id="{ident}">{ident}. {html.escape(question)}</h3>' + (f'<p>{html.escape(suite)}</p>' if suite else '')
                      + highlight(requete, SqlLexer(), fmt) + f'<div class="tab">{md(resultat)}</div>')
            toc += f'<a href="#{ident}">{ident}. {html.escape(question)}</a>'
    return f'<nav class="nb-toc" aria-label="Sommaire">{toc}</nav><main>{corps}</main>', CSS_SQL + fmt.get_style_defs('.highlight')


def textes(dossier):
    return (ROOT / dossier / 'textes.txt').read_text(encoding='utf-8').strip().split('\n')


def ecrire(repo, projet, onglets, pages):
    for fichier, titre, (corps, css), bouton, js, lang, desc, *avis in pages:
        actif = './' if fichier == 'index.html' else fichier
        (ROOT / repo / fichier).write_text(page(titre, projet, repo, onglets, actif, corps, css, js, bouton, lang, desc, *avis), encoding='utf-8')
        print(repo, fichier)


def galerie(repo, prefixe, fond, note=''):
    f = sorted(x.name for x in (ROOT / repo / 'img').glob(prefixe + '-*.webp'))
    t = dict(x.split('\t', 1) for x in textes(repo))
    return diapos('img', f, [t[x] for x in f], fond, note)


if __name__ == '__main__':
    PLEIN, CACHE = 'Plein écran', 'Masquer le code'
    r = 'home-insurance-sql-analysis'
    o = [('Présentation', './'), ('Requêtes SQL', 'sql.html'), ('Schéma et tableau de bord Excel', 'excel.html')]
    ecrire(r, 'Portefeuille d’assurance habitation', o, [
        ('index.html', 'Présentation', galerie(r, 'slide', '#1e2761', 'Extrait des slides de soutenance. Les 12 requêtes : onglet Requêtes SQL.'), PLEIN, JS_SLIDES, 'fr', 'Présentation du projet : portefeuille d’assurance habitation en SQL.'),
        ('sql.html', 'Requêtes SQL', requetes('P3', 'Home insurance portfolio in SQL', f'Every query with its result. The original contracts are not published: results below come from <b>synthetic contracts</b> and only show that the queries run. The real figures are in the <a href="{GH}/{r}#key-results">key results</a>.'), CACHE, JS_SQL, 'en', 'SQL queries and results on a home insurance portfolio.'),
        ('excel.html', 'Schéma et tableau de bord Excel', galerie(r, 'page', '#fff'), PLEIN, JS_SLIDES, 'fr', 'Schéma de la base et tableau de bord Excel des ventes.')])
    AVIS = '<span class="avis">{}</span>'
    r = 'french-real-estate-sql-database'
    o = [('Présentation', './'), ('Requêtes SQL', 'sql.html')]
    ecrire(r, 'Ventes immobilières en France', o, [
        ('index.html', 'Présentation', deck('slides.html', 'Présentation', '#05060d'), PLEIN, JS_DECK, 'fr', 'Présentation du projet : base de données immobilière en SQL.', AVIS.format('Version de soutenance, requêtes revues depuis')),
        ('sql.html', 'Requêtes SQL', requetes('P5', 'French real estate sales in SQL', 'Every query with its result, on 34,169 sales from the first half of 2020 (DVF public data).'), CACHE, JS_SQL, 'en', 'SQL queries and results on French property sales.')])
    r = 'project-portfolio-powerbi-dashboard'
    corps, css = galerie(r, 'page', '#fff')
    noms = ''.join(f'<button type="button">{x.split(chr(9))[1]}</button>' for x in textes(r))
    ecrire(r, 'Pilotage de portefeuille projets', [('Rapport Power BI', './')], [('index.html', 'Rapport Power BI', (f'<div class="pages">{noms}</div>' + corps, css + CSS_PAGES), PLEIN, JS_SLIDES + JS_PAGES, 'fr', 'Les pages du rapport Power BI : portefeuille, régions, pays, finances et planning.')])
    r = 'student-demographics-dbt-pipeline'
    o = [('Présentation', './'), ('Pipeline et tests dbt', 'pipeline.html')]
    ecrire(r, 'Pipeline de données testé', o, [
        ('index.html', 'Présentation', deck('slides.html', 'Présentation', '#fbf9f4'), PLEIN, JS_DECK, 'fr', 'Présentation : évolution du profil des étudiants en data, de 2022 à 2025.'),
        ('pipeline.html', 'Pipeline et tests dbt', galerie(r, 'dbt', '#2b2a29'), PLEIN, JS_SLIDES, 'fr', 'Schéma du pipeline dbt et résultats des tests.')])
    r = 'drinking-water-access-tableau-dashboard'
    viz = 'https://public.tableau.com/views/P10_DWFA_FR/Home?:embed=y&amp;:showVizHome=no&amp;:toolbar=bottom'
    o = [('Présentation', './'), ('Tableau de bord en direct', 'dashboard.html'), ('Tableau Public', 'https://public.tableau.com/app/profile/bader.b./viz/P10_DWFA_FR/Home')]
    ecrire(r, 'Accès à l’eau potable', o, [
        ('index.html', 'Présentation', deck('slides.html', 'Présentation', '#fff'), PLEIN, JS_DECK, 'fr', 'Présentation du projet : où une ONG doit-elle investir pour l’eau potable ?'),
        ('dashboard.html', 'Tableau de bord en direct', deck(viz, 'Tableau de bord Tableau', '#fff'), PLEIN, JS_VIZ, 'fr', 'Le tableau de bord Tableau, interactif.')])
    # Le caviste a son propre site GitHub Pages : la page est écrite dans son dépôt
    r, depot = 'wine-shop-stock-sales-analysis', REPOS / 'P6/repo_github'
    corps, css = deck('web/slides.html', 'Présentation', '#003d33')
    (depot / 'index.html').write_text(page('Présentation', 'Stock et ventes d’un caviste', r, [('Présentation', './'), ('Notebook', 'web/notebook.html')], './', corps, css, JS_DECK, PLEIN, 'fr', 'Présentation : stock et ventes d’un caviste en ligne.', AVIS.format('Version de soutenance, chiffres revus dans le notebook')), encoding='utf-8')
    print(r, 'index.html')
