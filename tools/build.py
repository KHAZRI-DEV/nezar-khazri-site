import os, sys, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vuarnet as V
# CV : remplacer simplement les deux PDF dans /cv, sous ces noms
V.CV = {'fr': 'Nezar-Khazri-CV-FR.pdf', 'en': 'Nezar-Khazri-CV-EN.pdf'}
import xp as X, xp2 as X2
import reco as RC
OUT = '/home/user/nezar-site'
DOMAIN = 'https://nezar-khazri.vercel.app'  # remplacer par le domaine final
A = 'assets'
e = lambda s: html.escape(s, quote=True)

# ---------- DATA ----------
CASES = [
 dict(slug='dynvibe-refonte-site-linkedin', brand='dynvibe', cat='Web · Growth · LinkedIn', year='2024', img='dyn-hero',
  title="Refonte du site et stratégie LinkedIn : rendre une expertise visible",
  short="Un site qui n'expliquait pas l'offre. Audit, benchmark, refonte UX/UI sur Figma, puis une stratégie LinkedIn.",
  kpis=[('+34 %', 'de trafic sur le site'), ('127 K', 'impressions au plus haut, sur une publication'), ('+27 %', 'de leads qualifiés'), ('≈ 4', 'nouveaux clients B2B / mois, avec les commerciaux')],
  ctx="Dynvibe est une agence de social intelligence. En arrivant sur son site, on comprenait qu'il s'agissait d'une agence d'études, mais pas ce qu'elle fait exactement. Je l'ai repéré dès mon arrivée, dès le premier titre de la page d'accueil.",
  obs="Les clients arrivés par le site le confirmaient : à la première visite, ils ne comprenaient pas l'offre. Google Analytics montrait des sessions courtes (19 s en organic social, 50 s en organique), un faible engagement et un problème d'indexation de la page d'accueil.",
  steps=[('Diagnostic', "Google Analytics, enquête clients, benchmark (Spate, Semantiweb), diagramme d'Ishikawa."), ('Contenu', "Écrit avec les sales, le marketing et la direction générale, produit par produit."), ('Design', "Wireframes puis prototype UX/UI sur Figma, desktop et mobile, intégré avec l'équipe tech."), ('Acquisition', "Une stratégie LinkedIn pour amener des prospects qualifiés vers le nouveau site.")],
  res="Après la refonte et la stratégie LinkedIn : +34 % de trafic, un pic à 127 000 impressions sur une publication LinkedIn, +27 % de leads qualifiés et une contribution à environ 4 nouveaux clients B2B par mois, aux côtés de l'équipe commerciale.",
  gallery=['dyn-newold', 'dyn-ga', 'dyn-ishikawa', 'dyn-proto'], tools=['ga', 'figma', 'semrush']),
 dict(slug='zara-rewear-commerce-circulaire', brand=None, cat='Concept produit · E-commerce circulaire', year='', img='zara-dashboard',
  title="Zara Rewear : une app et un dashboard pour donner une seconde vie aux vêtements",
  short="Un concept de commerce circulaire : une app mobile en Click & Collect et un dashboard de pilotage, prototypés et mis en ligne.",
  kpis=[('2', 'produits en ligne : app + dashboard'), ('100 %', 'Click & Collect')],
  ctx="Les invendus et les pièces légèrement défectueuses finissent souvent hors du circuit de vente. Le concept : les revendre via un parcours dédié, sous la marque.",
  obs="Il fallait penser les deux côtés : l'expérience client (trouver, réserver, retirer en magasin) et le pilotage (ventes, stocks, qualité, impact environnemental).",
  steps=[('App mobile', "Collections Homme et Femme, badges « défectueux » ou « invendu », description du défaut, favoris, magasins, retrait en Click & Collect."), ('Dashboard', "Performance commerciale, entonnoir d'acquisition, revenus, stocks, qualité et défauts, impact environnemental."), ('Impact', "Le CO₂ évité et les déchets textiles évités, affichés côté client comme côté pilotage."), ('Mise en ligne', "Les deux prototypes sont déployés sur Vercel et navigables.")],
  res="Un concept complet et navigable, de l'expérience client aux KPIs de pilotage. Projet conceptuel, non affilié à Zara : les données du dashboard sont des données prototype.",
  gallery=['zara-mobile-home', 'zara-mobile-2'], tools=[],
  links=[('Voir l\'app mobile', 'https://zara-rewear-mobile.vercel.app/home'), ('Voir le dashboard', 'https://zara-rewear-dashboard.vercel.app/')]),
 dict(slug='vuarnet-reduction-retours-produit', brand='vuarnet_black', custom=True,
  title="De l'acquisition à la fidélisation : repenser l'expérience e-commerce chez Vuarnet",
  short="Chef de Projet Marketing et E-commerce chez Vuarnet : acquisition, merchandising, conversion, CRM et IA. −76,7 % de retours sur un modèle de lunettes."),
 dict(slug='consumer-insights-social-listening', page='dyn', brand='dynvibe', cat='Data · Consumer insights', year='2024', img=None,
  title="Dynvibe : Consumer Intelligence et stratégie marketing",
  short="Quatre études internationales de social listening sur huit marchés, et la croissance B2B de Dynvibe.",
  kpis=[('39+', 'marques'), ('8', 'pays'), ('7', 'secteurs')],
  ctx="Dynvibe aide les équipes marketing à comprendre comment les consommateurs parlent d'une marque, d'un produit ou d'un usage.",
  obs="Une mention seule ne dit rien : il faut comprendre dans quelle situation elle apparaît, et si une tendance est partagée ou locale.",
  steps=[('Question', "Partir de la décision que l'étude doit éclairer."), ('Données', "Croiser social listening (Radarly) et données de recherche (Trajaan, Google Trends, Baidu)."), ('Sens', "Revenir aux verbatims, confronter l'analyse aux analystes natifs."), ('Recommandation', "Positionnement, innovation produit, activation de marque.")],
  res="Des études pour L'Oréal, Laneige, Sanofi, Ubisoft, Bonduelle et Twinings.",
  gallery=[], tools=['radarly', 'trajaan', 'googletrends', 'baidu']),
 dict(slug='creation-contenu-reseaux-sociaux', brand='marcomedge', cat='Contenu · Social media', year='2023', img=None,
  title="100+ posts créés pour Coca-Cola, Pringles, Cepsa et WeCasablanca",
  short="Lignes éditoriales, plannings bilingues et visuels pour des marques au Maroc.",
  kpis=[('100+', 'posts créés'), ('2', 'langues : darija et français')],
  ctx="Des marques qui publient régulièrement, en darija et en français, avec un objectif mesurable.",
  obs="Chaque post devait servir un objectif : notoriété, interactions ou conversion, au bon moment (Aïd, lancements, éditions limitées).",
  steps=[('Ligne éditoriale', "Axes de contenu, ton, rythme de publication."), ('Planning', "Plannings mensuels bilingues, validés avec le client."), ('Création', "Concepts, visuels, légendes, hashtags."), ('Pilotage', "Framework KPI : notoriété → interactions → conversions.")],
  res="Plus de 100 posts créés pour des marques comme Coca-Cola Maroc, Pringles Maroc, Cepsa Maroc et WeCasablanca.",
  gallery=[], posts=['VIDEO', 'cocacola-aid', 'pringles-cheese-onion', 'pringles-passport', 'cepsa-co2', 'cepsa-siege', 'wecasa-post'], tools=['meta']),
 dict(slug='audit-seo-plan-action', brand='marcomedge', cat='SEO · Audit & roadmap', year='2023', img='seo-audit',
  title="Audit SEO concurrentiel et plan d'action pour le site d'une agence",
  short="11 agences benchmarkées en UX et mots-clés, puis un plan d'action technique et éditorial.",
  kpis=[('11', 'agences auditées'), ('7', 'réseaux internationaux')],
  ctx="Marcom Edge préparait un nouveau site et voulait remonter sur « agence marketing digital Casablanca ».",
  obs="Les concurrents les mieux classés reliaient leurs projets entre eux et soignaient titres, méta-descriptions et mots-clés.",
  steps=[('Benchmark UX', "Structure, première interface, maillage interne de 11 agences."), ('Mots-clés', "Mots-clés positionnés et trafic par pays (Semrush)."), ('Structure', "Architecture de 7 réseaux internationaux."), ('Plan d\'action', "Template testée (GTmetrix), bilingue, maillage, backlinks, sitemap, Search Console, balises, Open Graph, WebP.")],
  res="Un plan d'action priorisé, de la technique aux propositions de conversion (CTA, chatbot, blog longue traîne).",
  gallery=['seo-kw', 'seo-ux'], tools=['semrush', 'gtmetrix', 'ga']),
 dict(slug='fitness-park-media-network', brand='fitnesspark', cat='Média · DOOH', year='2026', img='fitnesspark-bw',
  title="Fitness Park Media Network : vendre une audience active aux marques",
  short="50 écrans, 2 marques maximum par boucle, une expérience de marque mesurée.",
  kpis=[('50', 'écrans'), ('300 K+', 'visites par mois')],
  ctx="Un réseau de salles de sport avec une audience jeune et captive, à proposer aux annonceurs.",
  obs="Il fallait rendre l'offre concrète : audience, format, exclusivité, mesure.",
  steps=[('Audience', "8 clubs, 35 000+ membres actifs, 76 % de 18-34 ans."), ('Format', "Spot de 15 s, boucle de 45 s, 2 marques maximum."), ('Expérience', "Sampling, défis, récompenses, QR codes."), ('Mesure', "Preuve de diffusion, check-ins par âge, genre, heures de pointe.")],
  res="Une proposition commerciale complète, du DOOH à l'activation en club.",
  gallery=['fitnesspark', 'fitnesspark-50'], tools=[]),
]
CASES = [dict(slug=X.U_SLUG, page='uni', brand='unitech', title="Unitech : conseil en marketing, data et digital", short="Chef de Projet Data Marketing : méthode de conseil, six problématiques business et leurs démonstrations interactives.")] + CASES + [
 dict(slug=X.M_SLUG, page='mar', brand='marcomedge', title="Marcom Edge : stratégie de marque et communication intégrée", short="Du brief à l'activation : gestion de projet 360°, social media, influence, street marketing et intelligence culturelle.")]
# ordre obligatoire des expériences, puis les études détaillées rattachées
MAIN = [X.U_SLUG, V.SLUG, X.D_SLUG, X.M_SLUG, 'zara-rewear-commerce-circulaire']
NAMES = dict(zip(MAIN, [('Unitech', ('Conseil marketing, data et digital', 'Marketing, data and digital consulting')), ('Vuarnet', ("E-commerce et expérience client", 'E-commerce and customer experience')), ('Dynvibe', ('Consumer Intelligence et stratégie marketing', 'Consumer intelligence and marketing strategy')), ('Marcom Edge', ('Stratégie de marque et communication intégrée', 'Brand strategy and integrated communication')), ('Zara Rewear', ('Innovation produit, projet conceptuel', 'Product innovation, concept project'))]))
NEXT = {a: b for a, b in zip(MAIN, MAIN[1:] + MAIN[:1])}
SUB = {'dynvibe-refonte-site-linkedin': (X.D_SLUG, 'Dynvibe', X.M_SLUG), 'creation-contenu-reseaux-sociaux': (X.M_SLUG, 'Marcom Edge', 'audit-seo-plan-action'), 'audit-seo-plan-action': (X.M_SLUG, 'Marcom Edge', 'fitness-park-media-network'), 'fitness-park-media-network': (X.M_SLUG, 'Marcom Edge', 'zara-rewear-commerce-circulaire')}
TOOLS = {'ga': ('tools/ga', 'Google Analytics'), 'hotjar': ('tools/hotjar', 'Hotjar'), 'shopify': ('tools/shopify', 'Shopify'), 'n8n': ('tools/n8n', 'n8n'),
 'klaviyo': ('logos/klaviyo', 'Klaviyo'), 'claude': ('logos/claude', 'Claude'), 'slack': ('logos/slack', 'Slack'), 'meta': ('tools/meta', 'Meta'), 'tiktok': ('tools/tiktok', 'TikTok'), 'figma': ('logos/figma', 'Figma'),
 'semrush': ('logos/semrush', 'Semrush'), 'gtmetrix': ('logos/gtmetrix', 'GTmetrix'), 'radarly': ('logos/radarly', 'Radarly'), 'trajaan': ('logos/trajaan', 'Trajaan'),
 'googletrends': ('logos/googletrends', 'Google Trends'), 'baidu': ('logos/baidu', 'Baidu'), 'looker': ('logos/looker', 'Looker Studio'), 'hubspot': ('logos/hubspot', 'HubSpot'), 'gtm': ('logos/gtm', 'Google Tag Manager'), 'screamingfrog': ('logos/screamingfrog', 'Screaming Frog')}
CERTS = [  # featured first
 ('anthropic-ai-fluency', 'AI Fluency: Framework & Foundations', 'Anthropic', None, True),
 ('anthropic-claude-101', 'Claude 101', 'Anthropic', None, True),
 ('ibm-data-analyst', 'IBM Data Analyst · Professional Certificate (9 cours)', 'IBM · Coursera', 'https://coursera.org/verify/professional-cert/Z58HRSAJL9NB', True),
 ('dmi-ecommerce', 'Digital Channel Planning & E-Commerce Strategy', 'Digital Marketing Institute · Coursera', 'https://coursera.org/verify/29DUSRWW2NG5', True),
 ('google-marketing-analytics', 'Marketing Analytics and Measurement', 'Google · Coursera', 'https://coursera.org/verify/QD8KHU8F9M4V', False),
 ('dmi-digital-strategy', 'Digital Strategy and Business Opportunity', 'Digital Marketing Institute · Coursera', 'https://coursera.org/verify/KWRLCQSC9GZ8', False),
 ('uva-ai-marketing', 'Artificial Intelligence in Marketing', 'University of Virginia · Coursera', 'https://coursera.org/verify/LGGNKHF9QTQQ', False),
 ('ucdavis-bigdata-ai', 'Big Data, Artificial Intelligence, and Ethics', 'UC Davis · Coursera', 'https://coursera.org/verify/GZD9BS75YMV3', False),
 ('ie-market-research', 'Market Research and Consumer Behavior', 'IE Business School · Coursera', 'https://coursera.org/verify/YZUF98VPZM28', False),
 ('google-ads', 'Create a Google Ads Search Campaign', 'Coursera Project Network', 'https://coursera.org/verify/QX8XCKYHSSVH', False),
]
MARKETS = [(48.9, 2.35), (39.9, 116.4), (37.6, 127.0), (40.7, -74.0), (-23.5, -46.6), (-6.2, 106.8), (28.6, 77.2), (13.7, 100.5)]

# ---------- PARTS ----------
def head(title, desc, path, depth=0):
    r = '../' * depth; url = DOMAIN + path
    ld = {"@context": "https://schema.org", "@type": "Person", "name": "Nezar Khazri", "jobTitle": "Chef de Projet Marketing Digital & Data", "url": DOMAIN,
          "sameAs": ["https://www.linkedin.com/in/nezar-khazri/"], "alumniOf": ["ESCA École de Management", "INSEEC"],
          "knowsAbout": ["Marketing digital", "Data marketing", "E-commerce", "Consumer intelligence", "CRM", "SEO"]}
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}"><link rel="alternate" hreflang="fr" href="{url}"><link rel="alternate" hreflang="en" href="{DOMAIN}/en{path}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{DOMAIN}/{A}/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}{A}/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}styles.css"><link rel="stylesheet" href="{r}vuarnet.css"><link rel="stylesheet" href="{r}xp.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#main">Aller au contenu</a>
'''

def nav(depth=0, alt=''):
    r = '../' * depth; h = r
    return f'''<header class="nav">
  <a class="logo" href="{r or './'}" aria-label="Accueil"><img src="{r}{A}/logos/nezart_black.webp" alt="Nezart" width="104" height="35"></a>
  <nav class="links" aria-label="Navigation principale"><a href="{h}#results">Résultats</a><a href="{h}#work">Projets</a><a href="{h}#stack">Expertises</a><a href="{h}#lab">Lab</a><a href="{h}#certs">Certifications</a><a href="{h}#path">Parcours</a><a class="mcv" href="{r}cv/{V.CV["fr"]}" download>Télécharger mon CV ↓</a></nav>
  <div class="nav-r"><a class="lang" href="{alt}" hreflang="en" aria-label="English version"><b>FR</b><span>EN</span></a><a class="btn line sm" href="{r}cv/{V.CV["fr"]}" download>CV ↓</a><a class="btn dark sm" href="{h}#contact">Contact ↗</a></div>
  <button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span></button>
</header>
'''

def footer(depth=0):
    r = '../' * depth
    return f'''<footer class="footer"><img src="{r}{A}/logos/nezart_white.webp" alt="Nezart" width="104" height="35"><span>© 2026 Nezar Khazri · Marketing, data &amp; digital</span><a href="{r}cv/{V.CV["fr"]}" download>CV ↓</a><a href="mailto:nezar.khazri8@gmail.com">nezar.khazri8@gmail.com</a></footer>
<script src="{r}main.js" defer></script>
</body></html>
'''

def chips(keys, r=''):
    return ''.join((f'<span class="tchip wm"><img src="{r}{A}/{TOOLS[k][0]}.webp" alt="{TOOLS[k][1]}"></span>' if TOOLS[k][0].startswith('logos/') else f'<span class="tchip"><img src="{r}{A}/{TOOLS[k][0]}.webp" alt="">{TOOLS[k][1]}</span>') for k in keys)

def logo(brand, r='', cls='blogo'):
    return f'<img src="{r}{A}/logos/{brand}.webp" alt="" class="{cls}">' if brand else '<span class="zara-mark">ZARA · REWEAR</span>'

def phone(src, cls=''):
    return f'<div class="phone {cls}"><div class="notch"></div><img src="{src}" alt="" loading="lazy"></div>'

def laptop(src, cls=''):
    return f'<div class="laptop {cls}"><div class="screen"><img src="{src}" alt="" loading="lazy"></div><div class="base"></div></div>'

def video(r=''):
    return f'<video src="{r}{A}/video/cocacola-ultimate.mp4" poster="{r}{A}/video/cocacola-ultimate.webp" autoplay muted loop playsinline preload="metadata" aria-label="Vidéo Coca-Cola Maroc Ultimate"></video>'

def link(c):
    return f'cas/{c["slug"]}.html'

BI = {}
def bi(key, fn, *a):
    fr, en = V.both(fn, *a); BI[key] = en
    return f'<!--BI:{key}-->{fr}<!--/BI-->'

C = {c['slug'].split('-')[0]: c for c in CASES}

def index():
    lgs = ['vuarnet_black', 'loreal', 'cocacola', 'ubisoft', 'sanofi', 'laneige', 'bonduelle', 'twinings', 'totalenergies', 'gillette', 'cepsa', 'fitnesspark', 'nuxe', 'carrefour', 'danone', 'nespresso', 'royalairmaroc', 'decathlon', 'cashplus', 'nestle', 'pampers']
    lgn = dict(vuarnet_black='Vuarnet', loreal="L'Oréal", cocacola='Coca-Cola', totalenergies='TotalEnergies', fitnesspark='Fitness Park', royalairmaroc='Royal Air Maroc', cashplus='Cash Plus', nestle='Nestlé')
    lg = ''.join(f'<img src="{A}/logos/{l}.webp" alt="{lgn.get(l, l.capitalize())}" class="r-{l}">' for l in lgs)
    posts = ''.join(f'<figure class="post{" vid" if p == "VIDEO" else ""}" style="--i:{i}">' + (video() if p == 'VIDEO' else f'<img src="{A}/posts/{p}.webp" alt="Post {lab}">') + f'<figcaption>{lab}</figcaption></figure>'
                    for i, (p, lab) in enumerate([('cocacola-aid', 'Coca-Cola Maroc · Aïd'), ('pringles-cheese-onion', 'Pringles Maroc · Cheese & Onion'), ('pringles-passport', 'Pringles Maroc · Passport'), ('VIDEO', 'Coca-Cola Maroc · Ultimate'), ('cepsa-siege', 'Cepsa Maroc · Prévention'), ('wecasa-post', 'WeCasablanca')]))
    def cert(c, big):
        f, t, org, url, _ = c
        a = f'<a href="{url}" target="_blank" rel="noopener">Vérifier ↗</a>' if url else '<span class="nv">Certificat Anthropic</span>'
        return f'<article class="cert {"big" if big else ""} rv"><div class="cimg"><img src="{A}/certs/{f}.webp" alt="Certificat {e(t)}" loading="lazy"></div><div class="cinfo"><small>{org}</small><h3>{e(t)}</h3>{a}</div></article>'
    feat = ''.join(cert(c, True) for c in CERTS if c[4])
    rest = ''.join(cert(c, False) for c in CERTS if not c[4])
    p = head('Nezar Khazri · Chef de Projet Marketing Digital & Data', "Marketing, data et digital : conseil, e-commerce, Consumer Intelligence et communication de marque. Études de cas interactives, résultats mesurés, disponible en CDI.", '/')
    p += nav(0, 'en/index.html')
    p += f'''<main id="main">
{bi('hero', X.hero)}

<section class="trust"><p>Marques et références</p><div class="marquee"><div class="track">{lg}{lg}</div></div></section>

<section class="dark band" id="results"><div class="wrap">
  {bi('results', X.results)}
</div></section>

<section class="band" id="work"><div class="wrap">
  <div class="head rv"><span class="kick">Projets</span><h2>Quatre expériences,<br><em>et un concept.</em></h2></div>

  {bi('huni', X.home_unitech)}

  {bi('hvu', X.home_vuarnet)}

  {bi('hdyn', X.home_dynvibe)}

  {bi('hmar', X.home_marcom, '@@FAN@@').replace('@@FAN@@', posts)}

  <article class="feat dark-feat flipx rv" id="zara">
    <div class="ftext"><span class="zara-mark">ZARA · REWEAR</span><span class="cat">Concept produit · E-commerce circulaire</span>
      <h3>Une app et un dashboard pour donner une seconde vie aux vêtements.</h3>
      <p>Invendus et pièces défectueuses revendus en Click &amp; Collect. Côté client, une app mobile. Côté marque, un dashboard : ventes, entonnoir, stocks, qualité, CO₂ évité. Les deux sont en ligne.</p>
      <div class="ctas left"><a class="btn light" href="https://zara-rewear-mobile.vercel.app/home" target="_blank" rel="noopener">Ouvrir l'app ↗</a><a class="btn linel" href="https://zara-rewear-dashboard.vercel.app/" target="_blank" rel="noopener">Ouvrir le dashboard ↗</a></div>
      <a class="more" href="{link(C['zara'])}">Lire l'étude de cas →</a>
      <small class="disc">Projet conceptuel, non affilié à Zara. Données prototype.</small></div>
    <div class="fvis zara-vis">{laptop(f'{A}/img/zara-dashboard.webp', 'zl')}{phone(f'{A}/img/zara-mobile-home.webp', 'zp')}</div>
  </article>
</div></section>

<section class="band" id="recommendations"><div class="wrap">
  {bi('reco', RC.recos)}
</div></section>

<section class="band" id="method"><div class="wrap">
  <div class="head rv"><span class="kick">Méthode</span><h2>Pas des tâches.<br><em>Une démarche.</em></h2></div>
  <ol class="steps"><li class="rv"><b>Observer</b><span>Analytics, comportements, verbatims, recherches.</span></li><li class="rv"><b>Comprendre</b><span>Le parcours, le produit, le contexte du marché.</span></li><li class="rv"><b>Formuler</b><span>Une hypothèse : la cause, pas le symptôme.</span></li><li class="rv"><b>Tester</b><span>A/B tests, prototypes, variantes.</span></li><li class="rv hot"><b>Mesurer</b><span>Des KPIs fixés dès le départ.</span></li></ol>
</div></section>

<section class="band soft" id="stack"><div class="wrap">
  {bi('exp', X.expertise)}
</div></section>

<section class="dark band lab" id="lab"><div class="wrap">
  <div class="head rv"><span class="kick">Lab · marketing contextuel</span><h2>Le bon message,<br><em>au bon moment.</em></h2>
    <p>La météo change à Chamonix. n8n récupère la prévision, applique les règles, et Klaviyo envoie la bonne recommandation au bon segment. La mesure suit chaque événement.</p></div>
  <div class="flow" id="flow">
    <div class="node" data-n="0"><img src="{A}/tools/weatherapi.webp" alt=""><b>WeatherAPI</b><small>Prévision du jour</small><code class="evt">forecast · Chamonix · UV 8</code></div>
    <div class="pipe"><i class="dot"></i></div>
    <div class="node hot" data-n="1"><img src="{A}/tools/n8n.webp" alt=""><b>n8n</b><small>Workflow</small><ul class="wf"><li>Prévision reçue</li><li>Segment identifié</li><li>Contenu préparé</li></ul></div>
    <div class="pipe"><i class="dot"></i></div>
    <div class="node" data-n="2"><img src="{A}/logos/klaviyo.webp" alt="" class="wide"><b>Klaviyo</b><small>E-mail personnalisé</small><div class="bubble mailb" data-0="La neige renvoie la lumière. Nos verres Skilynx sont faits pour ça." data-1="Grand soleil sur la baie : l'éblouissement en moins avec Blue Polarlynx." data-2="En altitude, la lumière change de catégorie. Découvrez la collection Glacier.">La neige renvoie la lumière. Nos verres Skilynx sont faits pour ça.</div></div>
  </div>
  <div class="measure"><span class="ml">Mesure</span><span class="m" data-m="0"><img src="{A}/tools/ga.webp" alt="">GA4 · purchase</span><span class="m" data-m="1"><img src="{A}/tools/meta.webp" alt="">Meta · Purchase</span><span class="m" data-m="2"><img src="{A}/tools/tiktok.webp" alt="">TikTok · CompletePayment</span></div>
  <p class="labnote">Exemple animé, inspiré des workflows mis en place chez Vuarnet. <a href="{link(C['vuarnet'])}#ecosysteme">Lire l'étude de cas →</a></p>
</div></section>

<section class="band" id="certs"><div class="wrap">
  <div class="head rv"><span class="kick">Certifications</span><h2>IA, data, e-commerce<br><em>et marketing digital.</em></h2></div>
  <div class="certs">{feat}</div>
  <details class="allcerts"><summary class="btn line">Voir toutes les certifications ({len(CERTS)})</summary><div class="certs small">{rest}</div></details>
</div></section>

<section class="band soft" id="path"><div class="wrap">
  <div class="head rv"><span class="kick">Parcours</span><h2>Expériences<br><em>et formation.</em></h2></div>
  {bi('tl', X.timeline)}
  <div class="edu">
    <div class="rv"><img src="{A}/edu/inseec.webp" alt="INSEEC"><div><h3>MSc Data Marketing</h3><p>INSEEC · Paris</p></div></div>
    <div class="rv"><img src="{A}/edu/esca.webp" alt="ESCA"><div><h3>Master Digital Marketing &amp; Communication</h3><p>ESCA École de Management</p></div></div>
  </div>
</div></section>

<section class="dark band contact" id="contact"><div class="wrap">
  <span class="kick">Contact</span><h2>Parlons de votre prochain<br><em>problème business.</em></h2>
  <p>Chef de Projet Marketing Digital &amp; Data, disponible en CDI.</p>
  <div class="ctas left"><a class="btn light" href="mailto:nezar.khazri8@gmail.com">nezar.khazri8@gmail.com ↗</a><a class="btn linel" href="https://www.linkedin.com/in/nezar-khazri/" target="_blank" rel="noopener">LinkedIn ↗</a><a class="btn linel" href="tel:+33745248675">+33 7 45 24 86 75</a><a class="btn linel" href="cv/{V.CV["fr"]}" download>CV ↓</a></div>
</div></section>
</main>
'''
    p += footer().replace('</body>', '<script src="xp.js" defer></script>\n</body>')
    open(f'{OUT}/index.html', 'w').write(p)

def vu_page(c, i):
    n = NEXT[c['slug']]; nxt = dict(slug=n)
    p = head(f"{c['title']} · Nezar Khazri", c['short'], f"/cas/{c['slug']}", 1)
    p += nav(1, f'../en/cas/{c["slug"]}.html') + bi('vucase', V.case, nxt, tuple(f'{NAMES[n][0]} · {x}' for x in NAMES[n][1]))
    p += footer(1).replace('</body>', '<script src="../vuarnet.js" defer></script>\n</body>')
    open(f'{OUT}/cas/{c["slug"]}.html', 'w').write(p)

def xp_page(c):
    n = NEXT[c['slug']]; fn = dict(uni=X2.page_unitech, dyn=X2.page_dynvibe, mar=X2.page_marcom)[c['page']]
    p = head(f"{c['title']} · Nezar Khazri", c['short'], f"/cas/{c['slug']}", 1) + nav(1, f'../en/cas/{c["slug"]}.html') + bi('x' + c['page'], fn, (n, *NAMES[n]))
    p += footer(1).replace('</body>', '<script src="../xp.js" defer></script>\n</body>')
    open(f'{OUT}/cas/{c["slug"]}.html', 'w').write(p)

def case_page(c, i):
    if c.get('page'): return xp_page(c)
    if c.get('custom'): return vu_page(c, i)
    r = '../'
    kp = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in c['kpis'])
    st = ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in c['steps'])
    hero = ''
    if c['slug'].startswith('zara'):
        hero = f'<div class="cvis zara-vis">{laptop(f"{r}{A}/img/zara-dashboard.webp", "zl")}{phone(f"{r}{A}/img/zara-mobile-home.webp", "zp")}</div>'
    elif c['img']:
        hero = f'<div class="cvis"><img class="cimg-h" src="{r}{A}/img/{c["img"]}.webp" alt=""></div>'
    gal = ''.join((phone(f'{r}{A}/img/{g}.webp') if g.startswith('zara-mobile') else f'<img src="{r}{A}/img/{g}.webp" alt="" loading="lazy">') for g in c['gallery'])
    posts = ''.join((f'<div class="cvid">{video(r)}</div>' if p == 'VIDEO' else f'<img src="{r}{A}/posts/{p}.webp" alt="" loading="lazy">') for p in c.get('posts', []))
    links = ''.join(f'<a class="btn dark" href="{u}" target="_blank" rel="noopener">{e(t)} ↗</a>' for t, u in c.get('links', []))
    sub = SUB.get(c['slug']); n = sub[2] if sub else NEXT[c['slug']]; nxt = next(x for x in CASES if x['slug'] == n)
    ntit = f'{NAMES[n][0]} · {NAMES[n][1][0]}' if n in NAMES else nxt['title']
    back = f'<a class="back" href="{sub[0]}.html">← {sub[1]}</a>' if sub else f'<a class="back" href="{r}#work">← Tous les projets</a>'
    p = head(f"{c['title']} · Nezar Khazri", c['short'], f"/cas/{c['slug']}", 1)
    p += nav(1, f'../en/cas/{c["slug"]}.html')
    p += f'''<main id="main" class="case">
<section class="chero">{back}
  <div class="cmeta">{logo(c['brand'], r)}<span>{c['cat']}{' · ' + c['year'] if c['year'] else ''}</span></div>
  <h1>{e(c['title'])}</h1><p class="sub">{e(c['short'])}</p>
  <div class="ckpis">{kp}</div>{f'<div class="ctas left">{links}</div>' if links else ''}</section>
{hero}
<section class="cbody">
  <div class="cgrid"><div><h2>Contexte</h2><p>{e(c['ctx'])}</p></div><div><h2>Le problème</h2><p>{e(c['obs'])}</p></div></div>
  <h2>Ce que j'ai fait</h2><ol class="csteps">{st}</ol>
  <div class="cres"><h2>Résultat</h2><p>{e(c['res'])}</p></div>
  {f'<div class="cgal">{gal}</div>' if gal else ''}{f'<div class="cposts">{posts}</div>' if posts else ''}
  {f'<p class="ctools">{chips(c["tools"], r)}</p>' if c['tools'] else ''}
  <p class="note">Exemple présenté sans données confidentielles client.</p>
</section>
<a class="next" href="{nxt['slug']}.html"><span>Projet suivant</span><b>{e(ntit)}</b><i aria-hidden="true">→</i></a>
</main>
'''
    p += footer(1)
    os.makedirs(f'{OUT}/cas', exist_ok=True)
    open(f'{OUT}/cas/{c["slug"]}.html', 'w').write(p)

index()
for f in os.listdir(f'{OUT}/cas') if os.path.isdir(f'{OUT}/cas') else []:
    os.remove(f'{OUT}/cas/{f}')
for i, c in enumerate(CASES):
    case_page(c, i)
json.dump(BI, open(f'{V.HERE}/bi_en.json', 'w'), ensure_ascii=False)
ORD = MAIN + list(SUB)
urls = ['/'] + [f'/cas/{x}' for x in ORD]
urls += ['/en' + u for u in urls]
open(f'{OUT}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{DOMAIN}{u}</loc></url>\n' for u in urls) + '</urlset>\n')
open(f'{OUT}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
print('built', len(urls), 'pages')
