"""Build bader.page: python build.py writes index.html (French), en/index.html (English), sitemap, robots and llms.txt."""
import html
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent
SITE = 'https://bader.page'
GH = 'https://github.com/bader28-lab'
LINKEDIN = 'https://www.linkedin.com/in/bader-b-2340a13b6/'
MAIL = 'contact@bader.page'
P11 = 'poultry-export-market-segmentation'

PRES, NB, CODE = ('Présentation', 'Presentation'), ('Notebook', 'Notebook'), ('Code et méthode', 'Code and method')
SQL = ('Requêtes SQL', 'SQL queries')


def web(repo, *pages):
    """Links to the pages of a project hosted on this site."""
    return [(nom, f'{SITE}/{repo}/{chemin}') for nom, chemin in pages]


# (image, repo, outils, liens, textes FR, textes EN) ; textes = titre, question, résultat, texte alternatif
PROJETS = [
    ('poulet', P11, 'Python · scikit-learn · Plotly', web(P11, (PRES, ''), (('Notebook 1', 'Notebook 1'), 'web/notebook-1.html'), (('Notebook 2', 'Notebook 2'), 'web/notebook-2.html')),
     ('Étude de marché à l’export', 'Dans quel pays exporter du poulet bio ?',
      '<b>164 pays ramenés à 5</b> avec deux méthodes de clustering. Le premier choix, les Émirats, tient avec 15 réglages de seuils différents.',
      'Nuage de points des pays selon leurs importations de volaille et leur PIB par habitant'),
     ('Export market study', 'Which country should an organic chicken company export to?',
      '<b>164 countries narrowed to 5</b> with two clustering methods. The first choice, the Emirates, holds across 15 threshold settings.',
      'Scatter plot of countries by poultry imports and GDP per capita')),
    ('powerbi', 'project-portfolio-powerbi-dashboard', 'Power BI · DAX · Power Query', web('project-portfolio-powerbi-dashboard', (('Rapport Power BI', 'Power BI report'), '')),
     ('Pilotage de portefeuille projets', 'Quels projets dérapent, et qui doit le savoir ?',
      '<b>Un dépassement de 5,9 M€</b> localisé sur le marketing et la fabrication, sur 104 projets. Chaque direction ne voit que son périmètre.',
      'Tableau de bord Power BI du portefeuille de projets'),
     ('Project portfolio dashboard', 'Which projects are drifting, and who needs to know?',
      '<b>A €5.9M overrun</b> traced to marketing and manufacturing, across 104 projects. Each director sees only their own scope.',
      'Power BI dashboard of the project portfolio')),
    ('dbt', 'student-demographics-dbt-pipeline', 'dbt · SQL · Snowflake · DuckDB', web('student-demographics-dbt-pipeline', (PRES, ''), (('Pipeline et tests', 'Pipeline and tests'), 'pipeline.html')),
     ('Pipeline de données testé', 'Comment évolue le profil des étudiants en data ?',
      '<b>Une erreur évitée avant livraison</b> : une déduplication trop large sous-comptait jusqu’à 25 % des inscriptions.',
      'Schéma du pipeline dbt, des sources à la table finale'),
     ('Tested data pipeline', 'How is the profile of data students changing?',
      '<b>An error caught before delivery</b>: an overly broad deduplication undercounted enrollments by up to 25%.',
      'dbt lineage from the sources to the final table')),
    ('musique', 'music-streaming-trends-forecasting', 'Python · SciPy · Prophet', web('music-streaming-trends-forecasting', (PRES, ''), (('Notebook 1', 'Notebook 1'), 'web/notebook-1.html'), (('Notebook 2', 'Notebook 2'), 'web/notebook-2.html')),
     ('Tendances du streaming musical', 'Qu’est-ce qui rend un titre populaire ?',
      '<b>Le genre explique 27 % de la popularité</b>, aucun critère sonore plus de 2 %. Étude sur 114 000 titres, avec une prévision sur 90 jours.',
      'Graphique comparant le poids du genre et des critères sonores dans la popularité'),
     ('Music streaming trends', 'What makes a track popular?',
      '<b>Genre explains 27% of popularity</b>, no audio feature more than 2%. A study of 114,000 tracks, with a 90 day forecast.',
      'Chart comparing genre and audio features as drivers of popularity')),
    ('eau', 'drinking-water-access-tableau-dashboard', 'Tableau · LOD · Python', web('drinking-water-access-tableau-dashboard', (PRES, ''), (('Tableau de bord', 'Live dashboard'), 'dashboard.html')),
     ('Accès à l’eau potable', 'Dans quel pays une ONG doit-elle agir ?',
      '<b>L’Éthiopie ou la Tanzanie</b>, selon le risque politique accepté : un curseur fait changer la recommandation. Chiffres recalculés en Python.',
      'Tableau de bord Tableau de l’accès à l’eau potable dans le monde'),
     ('Drinking water access', 'Where should an NGO invest?',
      '<b>Ethiopia or Tanzania</b>, depending on the political risk accepted: a slider changes the recommendation. Figures recomputed in Python.',
      'Tableau dashboard of drinking water access in the world')),
    ('immobilier', 'french-real-estate-sql-database', 'SQL · SQLite · Python', web('french-real-estate-sql-database', (PRES, ''), (SQL, 'sql.html')),
     ('Ventes immobilières en France', 'Jusqu’où peut-on se fier à un prix moyen ?',
      '<b>Un défaut de stockage faussait les prix moyens</b> : repéré et corrigé, dans une base de 34 169 ventes issues des données publiques.',
      'Schéma de la base de données des ventes immobilières'),
     ('French property sales', 'How far can an average price be trusted?',
      '<b>A storage flaw was biasing average prices</b>: found and fixed, in a database of 34,169 sales built from public records.',
      'Schema of the property sales database')),
    ('caviste', 'wine-shop-stock-sales-analysis', 'Python · pandas · Plotly', web('wine-shop-stock-sales-analysis', (PRES, ''), (NB, 'web/notebook.html')),
     ('Stock et ventes d’un caviste', 'Où dort l’argent d’une boutique en ligne ?',
      '<b>Le champagne pèse 41 % du stock</b> pour 9 % du chiffre d’affaires. Et 48 produits sont en vente alors qu’il n’y en a plus.',
      'Graphique comparant la part de chaque catégorie dans le stock et dans le chiffre d’affaires'),
     ('Wine shop stock and sales', 'Where does an online shop’s money sleep?',
      '<b>Champagne holds 41% of the stock value</b> for 9% of revenue. And 48 products are on sale with nothing left in stock.',
      'Chart comparing the share of each category in stock and in revenue')),
    ('nutrition', 'global-undernutrition-fao-analysis', 'Python · pandas · scikit-learn', web('global-undernutrition-fao-analysis', (PRES, ''), (NB, 'notebook.html')),
     ('Sous-nutrition dans le monde', 'Produit-on assez pour nourrir tout le monde ?',
      '<b>Oui, pour 110,9 % de la population</b>. Pourtant 535,7 millions de personnes étaient sous-alimentées en 2017 : le problème est l’accès, pas la production.',
      'Carte du monde de la part de population sous-alimentée'),
     ('Global undernutrition', 'Do we produce enough food for everyone?',
      '<b>Yes, for 110.9% of the population</b>. Yet 535.7 million people were undernourished in 2017: the problem is access, not production.',
      'World map of the share of undernourished people')),
    ('assurance', 'home-insurance-sql-analysis', 'SQL · SQLite · Excel', web('home-insurance-sql-analysis', (PRES, ''), (SQL, 'sql.html'), (('Excel', 'Excel'), 'excel.html')),
     ('Portefeuille d’assurance habitation', 'Où sont les contrats, et que coûtent-ils ?',
      '<b>À Paris, la prime au m² vaut 2,1 fois la moyenne nationale</b>. Base de 30 335 contrats, complétée par un tableau de bord Excel.',
      'Tableau de bord Excel des ventes'),
     ('Home insurance portfolio', 'Where are the contracts, and what do they cost?',
      '<b>In Paris, the premium per m² is 2.1 times the national average</b>. A database of 30,335 contracts, plus an Excel dashboard.',
      'Excel sales dashboard')),
]
FILTRES = ['Python', 'SQL', 'Power BI', 'Tableau', 'dbt', 'Excel']
T = {
    'fr': dict(
        url='/', autre='/en/', autre_nom='English', locale='fr_FR',
        titre='Bader B. | Data Analyst Python, SQL et Power BI en Haute-Savoie',
        desc='Bader B., Data Analyst à Annemasse (Haute-Savoie). Python, SQL, Power BI, Tableau et dbt : 9 projets publiés, avec leurs résultats, leur méthode et leur code.',
        nav=('Projets', 'Méthode', 'Parcours', 'Contact'), saut='Aller au contenu',
        h1='Data Analyst', accroche='Je pars de données brutes et j’arrive à une décision que l’on peut défendre.',
        infos='Python, SQL, Power BI, Tableau, dbt · Annemasse, Haute-Savoie · Disponible à partir de janvier 2027',
        ecrire='M’écrire', voir='Voir les projets',
        marches=('pays analysés', 'au profil importateur', 'vrais importateurs', 'marchés assez gros', 'pays recommandés'),
        legende='Un exemple : mon étude de marché à l’export, étape par étape.',
        projets='Projets', projets_sous='Études de cas de ma formation. Tout est public : résultats, méthode et code.', tous='Tous', filtre='Filtrer par outil', theme='Changer de thème, clair ou sombre',
        methode='Comment je travaille',
        principes=[('Je vérifie avant de conclure', 'Sur 30 335 contrats d’assurance, 9 disparaissaient des totaux à cause d’une jointure. Je les ai retrouvés, et le total correspond maintenant au fichier source.'),
                   ('Je teste mes propres choix', 'Pour l’étude à l’export, j’ai refait la sélection en changeant les seuils, puis en retirant chaque pays un par un.'),
                   ('Je dis ce que je ne sais pas', 'Ma prévision musicale se trompe de 24 % en moyenne. C’est écrit, avec la raison et l’usage que l’on peut en faire.')],
        parcours='Parcours',
        etapes=[('Depuis déc. 2025', 'Formation Data Analyst, OpenClassrooms', 'Titre RNCP de niveau 6 (Bac+3), en cours. Projets évalués en soutenance.'),
                ('2022 à 2025', 'Consultant SEA et SEO indépendant', 'Campagnes Google Ads et référencement pour une dizaine d’entreprises : indicateurs, budgets et reporting client.'),
                ('2020 à 2022', 'Fondateur de Maze.repair', 'Startup de services de réparation, menée jusqu’au premier produit. Lauréat French Tech Tremplin, soutenue par Bpifrance.')],
        outils='Outils',
        listes=[('Analyse', 'Python (pandas, NumPy, SciPy, scikit-learn, Prophet, Plotly), SQL, statistiques'), ('Tableaux de bord', 'Power BI (DAX, Power Query, RLS), Tableau, Excel'),
                ('Données', 'dbt, Snowflake, PostgreSQL, SQLite, DuckDB'), ('Web', 'GA4, Google Ads, Search Console'), ('Langues', 'Français, anglais professionnel (TOEIC 865)')],
        contact='Parlons de vos données', contact_sous='Une opportunité ou une question sur un projet : je réponds par mail.', pied='Site sans cookie ni traceur.'),
    'en': dict(
        url='/en/', autre='/', autre_nom='Français', locale='en_GB',
        titre='Bader B. | Data Analyst: Python, SQL and Power BI',
        desc='Bader B., Data Analyst based in Annemasse, France. Python, SQL, Power BI, Tableau and dbt: 9 published projects with their results, method and code.',
        nav=('Projects', 'Method', 'Background', 'Contact'), saut='Skip to content',
        h1='Data Analyst', accroche='I start from raw data and end with a decision you can defend.',
        infos='Python, SQL, Power BI, Tableau, dbt · Annemasse, France · Available from January 2027',
        ecrire='Email me', voir='See the projects',
        marches=('countries analysed', 'with an importer profile', 'true net importers', 'large enough markets', 'recommended countries'),
        legende='One example: my export market study, step by step.',
        projets='Projects', projets_sous='Case studies from my training. Everything is public: results, method and code. Presentations and notebooks are in French.', tous='All', filtre='Filter by tool', theme='Switch theme, light or dark',
        methode='How I work',
        principes=[('I check before I conclude', 'Out of 30,335 insurance contracts, 9 were dropped from the totals by a join. I found them, and the total now matches the source file.'),
                   ('I test my own choices', 'For the export study, I ran the selection again with other thresholds, then without each country in turn.'),
                   ('I say what I do not know', 'My music forecast is off by 24% on average. It is written down, with the reason and what the forecast can be used for.')],
        parcours='Background',
        etapes=[('Since Dec. 2025', 'Data Analyst program, OpenClassrooms', 'Bachelor level qualification (EQF 6), in progress. Every project is defended before an assessor.'),
                ('2022 to 2025', 'Freelance paid search and SEO consultant', 'Google Ads and SEO campaigns for about ten companies: KPIs, budgets and client reporting.'),
                ('2020 to 2022', 'Founder of Maze.repair', 'Repair services startup, taken to a first product. French Tech Tremplin winner, backed by Bpifrance.')],
        outils='Tools',
        listes=[('Analysis', 'Python (pandas, NumPy, SciPy, scikit-learn, Prophet, Plotly), SQL, statistics'), ('Dashboards', 'Power BI (DAX, Power Query, RLS), Tableau, Excel'),
                ('Data', 'dbt, Snowflake, PostgreSQL, SQLite, DuckDB'), ('Web', 'GA4, Google Ads, Search Console'), ('Languages', 'French (native), professional English (TOEIC 865)')],
        contact='Let’s talk about your data', contact_sous='An opportunity or a question about a project: I answer by email.', pied='No cookies, no trackers.'),
}

CSS = """
@font-face{font-family:Archivo;src:url(/fonts/archivo.woff2) format('woff2');font-weight:800;font-display:swap}
@font-face{font-family:Nunito;src:url(/fonts/nunito.woff2) format('woff2');font-weight:400 700;font-display:swap}
:root{color-scheme:light;--bg:#fff;--ink:#0b0b0b;--grey:#555;--line:#dcdcdc;--sec:#0b0b0b;--red:#ff3300;--pad:clamp(20px,5vw,72px)}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){SOMBRE}}
:root[data-theme=dark]{SOMBRE}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:80px}
body{margin:0;background:var(--bg);color:var(--ink);font:400 1.0625rem/1.6 Nunito,system-ui,sans-serif}
a{color:inherit;text-underline-offset:4px;text-decoration-thickness:1px}a:hover{text-decoration-color:var(--red);text-decoration-thickness:3px}
:focus-visible{outline:3px solid var(--red);outline-offset:3px}
h1,h2,h3{font-family:Archivo,system-ui,sans-serif;font-weight:800;letter-spacing:-.025em;line-height:1.05;margin:0;text-wrap:balance}
h2{font-size:clamp(2rem,4.2vw,3.25rem)}p{margin:0}
.saut{position:absolute;left:-999px}.saut:focus{left:12px;top:12px;background:var(--bg);padding:10px;z-index:9}
.haut{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);display:flex;gap:0 28px;align-items:center;padding:0 var(--pad);min-height:60px}
.haut nav{display:flex;gap:28px;margin-left:auto}.haut a{text-decoration:none;padding:16px 0 13px;border-bottom:3px solid transparent}.haut nav a:hover,.haut a.on{border-color:var(--red)}
.haut .nom{font-family:Archivo,sans-serif;font-weight:800}.haut .out{display:flex;gap:16px;align-items:center;padding-left:28px;border-left:1px solid var(--line)}
.haut button{display:grid;place-items:center;width:40px;height:40px;padding:0;border:1px solid var(--line);background:none;color:inherit;cursor:pointer}.haut button:hover{border-color:var(--red)}
.hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:clamp(24px,5vw,80px);padding:clamp(40px,7vh,88px) var(--pad) 0;border-bottom:1px solid var(--ink);min-height:min(calc(100vh - 60px),760px)}
.hero .txt{align-self:center;padding-bottom:clamp(40px,7vh,88px)}
.hero h1{font-size:clamp(3rem,7.4vw,6.5rem)}.hero h1 span{display:block}
.hero .acc{font-size:clamp(1.2rem,1.9vw,1.55rem);line-height:1.4;margin:24px 0 18px;max-width:28ch}
.hero .inf{color:var(--grey);max-width:46ch}
.act{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}
.btn{display:inline-block;padding:13px 22px;border:2px solid var(--ink);text-decoration:none;font-weight:700}.btn.p{background:var(--ink);color:var(--bg)}
.btn:hover{background:var(--red);border-color:var(--red);color:#0b0b0b}
.fig{margin:0;display:flex;flex-direction:column;justify-content:flex-end}
.fig figcaption{color:var(--grey);font-size:.95rem;margin-bottom:20px}
.esc{display:grid;grid-template-columns:repeat(5,1fr);align-items:end;--max:clamp(190px,40vh,400px);list-style:none;margin:0;padding:0}
.esc li{display:flex;flex-direction:column;justify-content:flex-end}
.esc li::after{content:"";height:calc(var(--n)/164*var(--max));background:var(--ink)}.esc li:last-child::after{background:var(--red)}
.esc b{font:800 clamp(1.6rem,3vw,2.7rem)/1 Archivo,sans-serif;letter-spacing:-.03em}.esc span{font-size:.86rem;line-height:1.25;padding:4px 8px 10px 0}.esc li:not(:first-child) :is(b,span){padding-left:10px}
section{padding:clamp(56px,9vw,120px) var(--pad)}
.tete{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:12px 40px;margin-bottom:clamp(28px,4vw,52px)}.tete p{color:var(--grey);max-width:44ch}
.fil{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 32px}.fil[hidden]{display:none}.fil button{font:inherit;padding:8px 16px;border:1px solid var(--line);background:none;color:inherit;cursor:pointer}.fil button:hover{border-color:var(--ink)}.fil [aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:var(--bg);font-weight:700}
.prj{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(40px,4vw,64px) clamp(24px,3vw,44px)}.prj article{display:flex;flex-direction:column}.prj article[hidden]{display:none}.prj .o{margin-bottom:0}.prj .l{margin-top:auto;padding-top:10px}
.prj img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;object-position:top;border:1px solid var(--line);display:block}
.prj h3{font-size:clamp(1.3rem,1.7vw,1.5rem);margin:20px 0 6px}.prj .q{color:var(--grey);margin-bottom:10px}.prj .o{font-size:.92rem;color:var(--grey);margin-top:12px}
.prj .l{display:flex;flex-wrap:wrap;gap:6px 22px;font-weight:700}
.met{background:var(--sec);color:#fff}.met ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(24px,4vw,56px)}
.met h2{margin-bottom:clamp(28px,4vw,52px)}.met h3{font-size:1.35rem;line-height:1.2;margin-bottom:12px}.met li p{color:#d2d2d2}
.duo{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:clamp(40px,7vw,110px)}.duo h2{margin-bottom:28px}
.duo ol,.duo dl{list-style:none;margin:0;padding:0}.duo li,.duo dl div{border-top:1px solid var(--line);padding:18px 0}
.duo time,.duo dd{color:var(--grey);margin:0}.duo h3{font-size:1.2rem;line-height:1.25;margin:2px 0 6px}.duo dt{font-weight:700}
.con{background:var(--red);color:#0b0b0b}.con h2{font-size:clamp(2.4rem,6vw,5rem)}.con p{margin:18px 0 28px;font-size:1.2rem}
.con .m{font:800 clamp(1.4rem,3.4vw,2.6rem)/1.2 Archivo,sans-serif;letter-spacing:-.02em}.con a:hover{text-decoration-color:#0b0b0b}.con .l{display:flex;gap:28px;margin-top:26px;font-weight:700}
footer{padding:22px var(--pad);display:flex;flex-wrap:wrap;gap:6px 28px;justify-content:space-between;color:var(--grey);font-size:.92rem}
@media(max-width:1100px){.prj{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:860px){html{scroll-padding-top:60px}.haut{flex-wrap:wrap;top:-56px;justify-content:space-between}.haut .nom{padding:14px 0}.haut .out{border:0;height:56px}.haut nav{order:3;width:100%;margin:0;gap:12px;justify-content:space-between}.haut nav a{padding:10px 0 8px}.hero,.prj,.duo,.met ul{grid-template-columns:minmax(0,1fr)}.hero{min-height:0}.hero .txt{padding-bottom:0}.esc{--max:200px}.esc span{font-size:.76rem;padding-right:2px}.esc li:not(:first-child) :is(b,span){padding-left:7px}}
@media(max-width:350px){.haut nav{gap:8px;font-size:.92rem}}
@media(prefers-reduced-motion:no-preference){.esc li::after{transform-origin:bottom;animation:m .7s cubic-bezier(.2,.8,.2,1) backwards;animation-delay:calc(var(--i)*90ms)}@keyframes m{from{transform:scaleY(0)}}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
@media(max-width:600px){.hero{padding-bottom:40px}.esc{display:block}.esc li{display:grid;grid-template-columns:4rem minmax(0,1fr);align-items:baseline;margin-bottom:14px}
.esc li:not(:first-child) :is(b,span),.esc span{padding:0}.esc span{font-size:1rem}
.esc li::after{grid-column:1/-1;height:14px;width:calc(var(--n)/164*100%);margin-top:4px;transform-origin:left;animation-name:mx}@keyframes mx{from{transform:scaleX(0)}}}
"""
CSS = CSS.replace('SOMBRE', 'color-scheme:dark;--bg:#111113;--ink:#f3f3f1;--grey:#a9a9ad;--line:#303034;--sec:#1c1c1f')
e = html.escape


THEME = "try{const t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t}catch(e){}"
JS = '''
const racine = document.documentElement;
document.getElementById('theme').onclick = () => {
  const sombre = racine.dataset.theme ? racine.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
  racine.dataset.theme = sombre ? 'light' : 'dark';
  try { localStorage.setItem('theme', racine.dataset.theme); } catch (e) {}
};
const filtres = document.querySelector('.fil'), projets = [...document.querySelectorAll('.prj article')];
filtres.hidden = false;
filtres.onclick = ev => {
  const b = ev.target.closest('button');
  if (!b) return;
  filtres.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
  projets.forEach(p => p.hidden = !p.dataset.outils.includes(b.dataset.f));
};
const liens = [...document.querySelectorAll('.haut nav a')];
const suivre = () => {
  const bas = innerHeight + scrollY >= racine.scrollHeight - 4;
  const vus = liens.filter(a => document.querySelector(a.hash).getBoundingClientRect().top < innerHeight * .4);
  const actif = bas ? liens.at(-1) : vus.at(-1);
  liens.forEach(a => a.classList.toggle('on', a === actif));
};
addEventListener('scroll', suivre, {passive: true}); suivre();
'''


def donnees(lang, t):
    """Structured data read by search engines."""
    perso = {'@type': 'Person', '@id': f'{SITE}/#bader', 'name': 'Bader B.', 'url': SITE + '/', 'jobTitle': 'Data Analyst', 'email': f'mailto:{MAIL}',
             'description': t['desc'], 'sameAs': [LINKEDIN, GH, 'https://public.tableau.com/app/profile/bader.b.'],
             'address': {'@type': 'PostalAddress', 'addressLocality': 'Annemasse', 'addressRegion': 'Haute-Savoie', 'addressCountry': 'FR'},
             'knowsAbout': ['Data analysis', 'Python', 'SQL', 'Power BI', 'Tableau', 'dbt', 'Snowflake', 'Statistics', 'Google Analytics 4'], 'knowsLanguage': ['fr', 'en']}
    i = 4 if lang == 'fr' else 5
    projets = [{'@type': 'ListItem', 'position': n, 'item': {'@type': 'SoftwareSourceCode', 'name': p[i][0], 'abstract': p[i][1], 'codeRepository': f'{GH}/{p[1]}',
                'author': {'@id': f'{SITE}/#bader'}}} for n, p in enumerate(PROJETS, 1)]
    return json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'ProfilePage', 'url': SITE + t['url'], 'name': t['titre'], 'inLanguage': lang, 'dateModified': date.today().isoformat(), 'mainEntity': {'@id': f'{SITE}/#bader'}},
        perso, {'@type': 'ItemList', 'name': t['projets'], 'itemListElement': projets}]}, ensure_ascii=False)


def page(lang):
    t, i = T[lang], 4 if lang == 'fr' else 5
    ids = ('projets', 'methode', 'parcours', 'contact')
    nav = ''.join(f'<a href="#{a}">{n}</a>' for a, n in zip(ids, t['nav']))
    # Hauteurs proportionnelles au nombre de pays
    marches = ''.join(f'<li style="--n:{n};--i:{k}"><b>{n}</b><span>{m}</span></li>' for k, (n, m) in enumerate(zip((164, 38, 29, 11, 5), t['marches'])))
    k = 0 if lang == 'fr' else 1
    cartes = ''
    for img, repo, outils, liens, *textes in PROJETS:
        titre, question, resultat, alt = textes[k]
        liens = [(nom[k], url) for nom, url in liens] + [(CODE[k], f'{GH}/{repo}')]
        cartes += (f'<article data-outils="{outils}"><a href="{liens[0][1]}" tabindex="-1" aria-hidden="true"><img src="/img/{img}.webp" width="1200" height="675" loading="lazy" alt="{e(alt)}"></a>'
                   f'<h3>{titre}</h3><p class="q">{question}</p><p>{resultat}</p><p class="o">{outils}</p>'
                   '<p class="l">' + ''.join(f'<a href="{u}" aria-label="{n} : {e(titre)}">{n}</a>' for n, u in liens) + '</p></article>')
    filtres = ''.join(f'<button type="button" data-f="{f}" aria-pressed="{"true" if not f else "false"}">{f or t["tous"]}</button>' for f in [''] + FILTRES)
    return f'''<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["titre"]}</title><meta name="description" content="{e(t["desc"])}">
<link rel="canonical" href="{SITE}{t["url"]}"><link rel="alternate" hreflang="fr" href="{SITE}/"><link rel="alternate" hreflang="en" href="{SITE}/en/"><link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:type" content="profile"><meta property="og:title" content="{t["titre"]}"><meta property="og:description" content="{e(t["desc"])}"><meta property="og:url" content="{SITE}{t["url"]}">
<meta property="og:image" content="{SITE}/img/partage.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{t["locale"]}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="preload" href="/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<script>{THEME}</script><style>{CSS}</style><script type="application/ld+json">{donnees(lang, t)}</script></head><body>
<a class="saut" href="#contenu">{t["saut"]}</a>
<header class="haut"><a class="nom" href="{t["url"]}">Bader B.</a><nav aria-label="{"Sections" if lang == "en" else "Rubriques"}">{nav}</nav><div class="out"><a href="{t["autre"]}" hreflang="{"en" if lang == "fr" else "fr"}" lang="{"en" if lang == "fr" else "fr"}">{t["autre_nom"]}</a><button id="theme" type="button" aria-label="{t["theme"]}" title="{t["theme"]}"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><circle cx="9" cy="9" r="7.5" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M9 1.5a7.5 7.5 0 0 1 0 15z" fill="currentColor"/></svg></button></div></header>
<main id="contenu"><div class="hero"><div class="txt"><h1><span>Bader B.</span> {t["h1"]}</h1><p class="acc">{t["accroche"]}</p><p class="inf">{t["infos"]}</p>
<p class="act"><a class="btn p" href="mailto:{MAIL}">{t["ecrire"]}</a><a class="btn" href="#projets">{t["voir"]}</a></p></div>
<figure class="fig"><figcaption>{t["legende"]}</figcaption><ol class="esc">{marches}</ol></figure></div>
<section id="projets"><div class="tete"><h2>{t["projets"]}</h2><p>{t["projets_sous"]}</p></div><div class="fil" role="group" aria-label="{t["filtre"]}" hidden>{filtres}</div><div class="prj">{cartes}</div></section>
<section id="methode" class="met"><h2>{t["methode"]}</h2><ul>{"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in t["principes"])}</ul></section>
<section id="parcours" class="duo"><div><h2>{t["parcours"]}</h2><ol>{"".join(f"<li><p><time>{a}</time></p><h3>{b}</h3><p>{c}</p></li>" for a, b, c in t["etapes"])}</ol></div>
<div><h2>{t["outils"]}</h2><dl>{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in t["listes"])}</dl></div></section>
<section id="contact" class="con"><h2>{t["contact"]}</h2><p>{t["contact_sous"]}</p><a class="m" href="mailto:{MAIL}">{MAIL}</a><div class="l"><a rel="me" href="{LINKEDIN}">LinkedIn</a><a rel="me" href="{GH}">GitHub</a></div></section></main>
<footer><span>Bader B., Data Analyst</span><span>{t["pied"]}</span></footer><script>{JS}</script></body></html>'''.replace('<time>', '<span class="d">').replace('</time>', '</span>').replace('.duo time', '.duo .d')


(ROOT / 'en').mkdir(exist_ok=True)
(ROOT / 'index.html').write_text(page('fr'), encoding='utf-8')
(ROOT / 'en/index.html').write_text(page('en'), encoding='utf-8')
(ROOT / 'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path fill="#fff" d="M0 0h32v32H0z"/><path fill="#0b0b0b" d="M3 4h8v25H3zM12 12h8v17h-8z"/><path fill="#f30" d="M21 20h8v9h-8z"/></svg>')
(ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
urls = ['/', '/en/', f'/{P11}/', f'/{P11}/web/notebook-1.html', f'/{P11}/web/notebook-2.html', '/global-undernutrition-fao-analysis/',
        '/global-undernutrition-fao-analysis/notebook.html', '/music-streaming-trends-forecasting/',
        '/music-streaming-trends-forecasting/web/notebook-1.html', '/music-streaming-trends-forecasting/web/notebook-2.html', '/wine-shop-stock-sales-analysis/', '/wine-shop-stock-sales-analysis/web/notebook.html',
        '/home-insurance-sql-analysis/', '/home-insurance-sql-analysis/sql.html', '/home-insurance-sql-analysis/excel.html',
        '/french-real-estate-sql-database/', '/french-real-estate-sql-database/sql.html', '/project-portfolio-powerbi-dashboard/',
        '/student-demographics-dbt-pipeline/', '/student-demographics-dbt-pipeline/pipeline.html', '/drinking-water-access-tableau-dashboard/', '/drinking-water-access-tableau-dashboard/dashboard.html']
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{SITE}{u}</loc></url>\n' for u in urls) + '</urlset>\n')
import re
net = lambda s: re.sub('<[^>]+>', '', s)
t = T['en']
(ROOT / 'llms.txt').write_text(f'# Bader B., Data Analyst\n\n> {t["desc"]} {t["infos"].split(" · ")[-1]}.\n\n## Projects\n\n' + ''.join(f'- [{p[5][0]}]({GH}/{p[1]}): {p[5][1]} {net(p[5][2])} Tools: {p[2]}.\n' for p in PROJETS) + f'\n## Contact\n\n- Email: {MAIL}\n- [LinkedIn]({LINKEDIN})\n- [GitHub]({GH})\n', encoding='utf-8')
(ROOT / '404.html').write_text('<!DOCTYPE html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><meta name="robots" content="noindex"><title>Page introuvable | Bader B.</title><body style="font:18px/1.5 system-ui;padding:12vh 8vw"><h1>Page introuvable</h1><p>Cette adresse n’existe pas, ou plus. <a href="/">Retour à l’accueil</a></p></body></html>', encoding='utf-8')
print('ok')
