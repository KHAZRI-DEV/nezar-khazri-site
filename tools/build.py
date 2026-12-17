import os, json, html
OUT = '/home/user/nezar-site'
DOMAIN = 'https://nezar-khazri.vercel.app'  # remplacer par le domaine final
A = 'assets'
e = lambda s: html.escape(s, quote=True)

# ---------- DATA ----------
CASES = [
 dict(slug='dynvibe-refonte-site-linkedin', brand='dynvibe', cat='Web · Growth · LinkedIn', year='2024', img='dyn-hero',
  title="Refonte du site et stratégie LinkedIn : de l'expertise invisible à 4 nouveaux clients par mois",
  short="Un site qui n'expliquait pas l'offre. Audit, benchmark, refonte UX/UI sur Figma, puis une stratégie LinkedIn.",
  kpis=[('+34 %', 'de trafic sur le site'), ('127 K', 'impressions LinkedIn'), ('+27 %', 'de leads'), ('4', 'nouveaux clients / mois')],
  ctx="Dynvibe est une agence de social intelligence. En arrivant sur son site, on comprenait qu'il s'agissait d'une agence d'études, mais pas ce qu'elle fait exactement. Je l'ai repéré dès mon arrivée, dès le premier titre de la page d'accueil.",
  obs="Les clients arrivés par le site le confirmaient : à la première visite, ils ne comprenaient pas l'offre. Google Analytics montrait des sessions courtes (19 s en organic social, 50 s en organique), un faible engagement et un problème d'indexation de la page d'accueil.",
  steps=[('Diagnostic', "Google Analytics, enquête clients, benchmark (Spate, Semantiweb), diagramme d'Ishikawa."), ('Contenu', "Écrit avec les sales, le marketing et la direction générale, produit par produit."), ('Design', "Wireframes puis prototype UX/UI sur Figma, desktop et mobile, intégré avec l'équipe tech."), ('Acquisition', "Une stratégie LinkedIn pour amener des prospects qualifiés vers le nouveau site.")],
  res="Après la refonte et la stratégie LinkedIn : +34 % de trafic, 127 000 impressions LinkedIn, +27 % de leads et 4 nouveaux clients par mois.",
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
 dict(slug='vuarnet-reduction-retours-produit', brand='vuarnet_black', cat='E-commerce · CRO', year='2024–2025', img='vuarnet',
  title="Réduire les retours produit par une meilleure information avant l'achat",
  short="Une référence de lunettes à 22,7 % de retours. Diagnostic par la donnée, hypothèse, A/B test, mesure.",
  kpis=[('22,7 → 5,3 %', 'taux de retour'), ('75 → 83 %', 'satisfaction client')],
  ctx="Sur le marché des lunettes premium, la performance e-commerce dépend du parcours d'achat, de la compréhension des produits et de l'après-commande.",
  obs="Une référence affichait 22,7 % de retours. Ses verres étaient « non teintés », une caractéristique qui pouvait être mal comprise avant la commande.",
  steps=[('Signal', "Un taux de retour élevé sur une référence."), ('Investigation', "Caractéristiques produit, informations affichées, comportements (Google Analytics, Hotjar, Shopify)."), ('Hypothèse', "Un manque de clarté ou de visibilité de la mention « non teinté »."), ('Action', "Reformuler et rendre visible l'information sur la fiche produit, comparer des variantes en A/B test.")],
  res="Résultats observés après optimisation : un taux de retour ramené de 22,7 % à 5,3 %, et une satisfaction client passée de 75 % à 83 %.",
  gallery=[], tools=['ga', 'hotjar', 'shopify']),
 dict(slug='automatisation-parcours-client-n8n', brand='vuarnet_black', cat='Marketing automation', year='2024–2025', img=None,
  title="Automatiser le parcours client : confirmations, relances, retargeting",
  short="Shopify → n8n → API WhatsApp, avec une couche de mesure GA et pixels.",
  kpis=[('3', 'scénarios automatisés')],
  ctx="Certaines interactions clients dépendaient de tâches manuelles répétitives.",
  obs="Il fallait les rendre cohérentes et fiables, sans mobiliser l'équipe sur chaque commande.",
  steps=[('Shopify', "Source des données et des événements e-commerce."), ('n8n', "Orchestration des workflows."), ('API WhatsApp', "Canal client des scénarios automatisés."), ('Mesure', "Google Analytics, pixels Meta et TikTok.")],
  res="Trois scénarios en place : confirmation de commandes, relances clients, retargeting sur événements.",
  gallery=[], tools=['shopify', 'n8n', 'whatsapp', 'ga', 'meta', 'tiktok']),
 dict(slug='consumer-insights-social-listening', brand='dynvibe', cat='Data · Consumer insights', year='2024', img=None,
  title="Comprendre les consommateurs dans leur contexte culturel, sur 8 pays",
  short="Social listening et données de recherche pour 39+ marques, de L'Oréal à Ubisoft.",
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
TOOLS = {'ga': ('tools/ga', 'Google Analytics'), 'hotjar': ('tools/hotjar', 'Hotjar'), 'shopify': ('tools/shopify', 'Shopify'), 'n8n': ('tools/n8n', 'n8n'),
 'whatsapp': ('tools/whatsapp', 'API WhatsApp'), 'meta': ('tools/meta', 'Meta'), 'tiktok': ('tools/tiktok', 'TikTok'), 'figma': ('logos/figma', 'Figma'),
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
    ld = {"@context": "https://schema.org", "@type": "Person", "name": "Nezar Khazri", "jobTitle": "Marketing digital, data & e-commerce", "url": DOMAIN,
          "sameAs": ["https://www.linkedin.com/in/nezar-khazri/"], "alumniOf": ["ESCA École de Management", "INSEEC"],
          "knowsAbout": ["Marketing digital", "Data marketing", "E-commerce", "SEO", "Marketing automation", "Consumer insights"]}
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}"><link rel="alternate" hreflang="fr" href="{url}"><link rel="alternate" hreflang="en" href="{DOMAIN}/en{path}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{DOMAIN}/{A}/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}{A}/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}styles.css">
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
  <nav class="links" aria-label="Navigation principale"><a href="{h}#results">Résultats</a><a href="{h}#work">Projets</a><a href="{h}#lab">Lab</a><a href="{h}#stack">Stack</a><a href="{h}#certs">Certifications</a><a href="{h}#path">Parcours</a></nav>
  <div class="nav-r"><a class="lang" href="{alt}" hreflang="en" aria-label="English version"><b>FR</b><span>EN</span></a><a class="btn line sm" href="{r}cv/nezar-khazri-cv.pdf" download>CV ↓</a><a class="btn dark sm" href="{h}#contact">Contact ↗</a></div>
  <button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span></button>
</header>
'''

def footer(depth=0):
    r = '../' * depth
    return f'''<footer class="footer"><img src="{r}{A}/logos/nezart_white.webp" alt="Nezart" width="104" height="35"><span>© 2026 Nezar Khazri · Marketing digital, data &amp; e-commerce</span><a href="mailto:nezar.khazri8@gmail.com">nezar.khazri8@gmail.com</a></footer>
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

C = {c['slug'].split('-')[0]: c for c in CASES}

def index():
    kp = [('34', '+', ' %', 'de trafic sur le site', 'Refonte · Dynvibe'), ('127', '', ' K', 'impressions LinkedIn', 'Stratégie LinkedIn · Dynvibe'),
          ('27', '+', ' %', 'de leads', 'Refonte + LinkedIn · Dynvibe'), ('4', '', '', 'nouveaux clients par mois', 'Refonte + LinkedIn · Dynvibe'),
          ('39', '', '+', 'marques étudiées', 'Social intelligence · 8 pays'), ('100', '', '+', 'posts créés', 'Coca-Cola, Pringles, Cepsa…')]
    kh = ''.join(f'<div class="kpi rv"><b data-count="{n}" data-pre="{p}" data-suf="{s}">{p}{n}{s}</b><span>{l}</span><small>{src}</small></div>' for n, p, s, l, src in kp)
    lgs = ['vuarnet_black', 'loreal', 'cocacola', 'ubisoft', 'sanofi', 'laneige', 'bonduelle', 'twinings', 'totalenergies', 'gillette', 'cepsa', 'fitnesspark', 'nuxe', 'carrefour', 'dynvibe', 'marcomedge']
    lg = ''.join(f'<img src="{A}/logos/{l}.webp" alt="{l}">' for l in lgs)
    posts = ''.join(f'<figure class="post{" vid" if p == "VIDEO" else ""}" style="--i:{i}">' + (video() if p == 'VIDEO' else f'<img src="{A}/posts/{p}.webp" alt="Post {lab}">') + f'<figcaption>{lab}</figcaption></figure>'
                    for i, (p, lab) in enumerate([('cocacola-aid', 'Coca-Cola Maroc · Aïd'), ('pringles-cheese-onion', 'Pringles Maroc · Cheese & Onion'), ('pringles-passport', 'Pringles Maroc · Passport'), ('VIDEO', 'Coca-Cola Maroc · Ultimate'), ('cepsa-siege', 'Cepsa Maroc · Prévention'), ('wecasa-post', 'WeCasablanca')]))
    def stackrow(title, sub, keys):
        return f'<div class="srow rv"><div><h3>{title}</h3><p>{sub}</p></div><div class="logos">' + ''.join((f'<span class="lg wm"><img src="{A}/{TOOLS[k][0]}.webp" alt="{TOOLS[k][1]}"></span>' if TOOLS[k][0].startswith('logos/') else f'<span class="lg"><img src="{A}/{TOOLS[k][0]}.webp" alt=""><i>{TOOLS[k][1]}</i></span>') for k in keys) + '</div></div>'
    def cert(c, big):
        f, t, org, url, _ = c
        a = f'<a href="{url}" target="_blank" rel="noopener">Vérifier ↗</a>' if url else '<span class="nv">Certificat Anthropic</span>'
        return f'<article class="cert {"big" if big else ""} rv"><div class="cimg"><img src="{A}/certs/{f}.webp" alt="Certificat {e(t)}" loading="lazy"></div><div class="cinfo"><small>{org}</small><h3>{e(t)}</h3>{a}</div></article>'
    feat = ''.join(cert(c, True) for c in CERTS if c[4])
    rest = ''.join(cert(c, False) for c in CERTS if not c[4])
    p = head('Nezar Khazri · Marketing digital, data & e-commerce', "Nezar Khazri, marketing digital, data et e-commerce. +34 % de trafic, +27 % de leads, 127 K impressions LinkedIn, 100+ posts créés : projets, lab d'automatisation, certifications.", '/')
    p += nav(0, 'en/index.html')
    p += f'''<main id="main">
<section class="hero">
  <div class="pill"><span class="live"></span>Disponible en CDI · France &amp; international</div>
  <h1>Marketing digital,<br><em>data &amp; e-commerce.</em></h1>
  <p class="sub">Je transforme la donnée client en décisions qui font croître le business : des sites qui convertissent, des contenus qui génèrent des leads, des workflows qui tournent seuls.</p>
  <div class="ctas"><a class="btn dark" href="#work">Voir les projets →</a><a class="btn line" href="cv/nezar-khazri-cv.pdf" download>Télécharger le CV ↓</a></div>
  <div class="stage" aria-hidden="true">
    <div class="tile t1"><img src="{A}/img/zara-dashboard.webp" alt=""></div>
    <div class="tile t2"><img src="{A}/img/dyn-hero.webp" alt=""></div>
    <div class="tile t3"><img src="{A}/posts/cocacola-aid.webp" alt=""></div>
    <div class="tile t4"><img src="{A}/img/vuarnet.webp" alt=""></div>
    <div class="tile t5"><img src="{A}/img/zara-mobile-home.webp" alt=""></div>
  </div>
  <div class="fcard f1"><b>+34 %</b><span>de trafic après la refonte du site</span></div>
  <div class="fcard f2"><b>127 K</b><span>impressions LinkedIn</span></div>
  <div class="fcard f3"><b>+27 %</b><span>de leads · 4 clients / mois</span></div>
  <div class="fcard f4"><b>39+</b><span>marques analysées · 8 pays</span></div>
</section>

<section class="trust"><p>Marques et clients</p><div class="marquee"><div class="track">{lg}{lg}</div></div></section>

<section class="dark band" id="results"><div class="wrap">
  <div class="head rv"><span class="kick">Résultats</span><h2>Des chiffres réels,<br><em>et la méthode derrière.</em></h2></div>
  <div class="kpis">{kh}</div>
</div></section>

<section class="band" id="work"><div class="wrap">
  <div class="head rv"><span class="kick">Projets</span><h2>Des projets réels,<br><em>de l'insight au résultat.</em></h2></div>

  <article class="feat rv">
    <div class="ftext">{logo('dynvibe')}<span class="cat">Web · Growth · LinkedIn · 2024</span>
      <h3>Refonte du site et stratégie LinkedIn : de l'expertise invisible à 4 nouveaux clients par mois.</h3>
      <p>Le site n'expliquait pas l'offre. J'ai mené le projet de A à Z : Google Analytics, enquête clients, benchmark, refonte UX/UI sur Figma, puis une stratégie LinkedIn.</p>
      <div class="mk"><div><b>+34 %</b><span>trafic</span></div><div><b>127 K</b><span>impressions</span></div><div><b>+27 %</b><span>leads</span></div><div><b>4</b><span>clients / mois</span></div></div>
      <a class="btn dark" href="{link(C['dynvibe'])}">Lire l'étude de cas →</a></div>
    <div class="fvis tilt">{laptop(f'{A}/img/dyn-hero.webp')}<div class="chip c-a">Sessions 19 s → refonte</div><div class="chip c-b">+27 % leads</div></div>
  </article>

  <article class="feat dark-feat flipx rv" id="zara">
    <div class="ftext"><span class="zara-mark">ZARA · REWEAR</span><span class="cat">Concept produit · E-commerce circulaire</span>
      <h3>Une app et un dashboard pour donner une seconde vie aux vêtements.</h3>
      <p>Invendus et pièces défectueuses revendus en Click &amp; Collect. Côté client, une app mobile. Côté marque, un dashboard : ventes, entonnoir, stocks, qualité, CO₂ évité. Les deux sont en ligne.</p>
      <div class="ctas left"><a class="btn light" href="https://zara-rewear-mobile.vercel.app/home" target="_blank" rel="noopener">Ouvrir l'app ↗</a><a class="btn linel" href="https://zara-rewear-dashboard.vercel.app/" target="_blank" rel="noopener">Ouvrir le dashboard ↗</a></div>
      <a class="more" href="{link(C['zara'])}">Lire l'étude de cas →</a>
      <small class="disc">Projet conceptuel, non affilié à Zara. Données prototype.</small></div>
    <div class="fvis zara-vis">{laptop(f'{A}/img/zara-dashboard.webp', 'zl')}{phone(f'{A}/img/zara-mobile-home.webp', 'zp')}</div>
  </article>

  <article class="feat rv" id="vuarnet">
    <div class="ftext">{logo('vuarnet_black')}<span class="cat">E-commerce · CRO · 2024–2025</span>
      <h3>Une référence à 22,7 % de retours : trouver la cause, tester, mesurer.</h3>
      <p>Les verres « non teintés » étaient mal compris avant l'achat. Diagnostic (Google Analytics, Hotjar, Shopify), hypothèse, nouvelle information produit testée en A/B.</p>
      <a class="btn dark" href="{link(C['vuarnet'])}">Lire l'étude de cas →</a></div>
    <div class="fvis vu-vis">
      <div class="flip"><div class="face front"><span class="ab">Version A</span><div class="pimg"><img src="{A}/img/vuarnet.webp" alt=""></div><b>Lunettes · modèle</b><i class="ln"></i><i class="ln s"></i><small>verres non teintés</small></div>
        <div class="face back"><span class="ab hot">Version B</span><div class="pimg"><img src="{A}/img/vuarnet.webp" alt=""></div><b>Lunettes · modèle</b><span class="badge">ⓘ Verres non teintés</span><i class="ln"></i><i class="ln s"></i></div></div>
      <div class="vbars"><div class="vb"><span>Taux de retour</span><div class="bar"><i class="grey" style="--w:91%"></i><em>22,7 %</em></div><div class="bar"><i style="--w:21%"></i><em>5,3 %</em></div></div>
        <div class="vb"><span>Satisfaction</span><div class="bar"><i class="grey" style="--w:75%"></i><em>75 %</em></div><div class="bar"><i style="--w:83%"></i><em>83 %</em></div></div><span class="vlegend">Gris : avant · orange : après optimisation</span></div>
    </div>
  </article>

  <article class="feat flipx rv" id="insights">
    <div class="ftext">{logo('dynvibe')}<span class="cat">Data · Consumer insights · 2024</span>
      <h3>Comprendre les consommateurs dans leur contexte culturel : 39+ marques, 8 pays.</h3>
      <p>Social listening et données de recherche, décodés avec des analystes natifs, pour L'Oréal, Laneige, Sanofi, Ubisoft, Bonduelle et Twinings.</p>
      <p class="tl-chips">{chips(['radarly', 'trajaan', 'googletrends', 'baidu'])}</p>
      <a class="btn dark" href="{link(C['consumer'])}">Lire l'étude de cas →</a></div>
    <div class="fvis globe-vis"><canvas id="globe" width="560" height="560" data-markets='{json.dumps(MARKETS)}' data-label="8 pays analysés"></canvas>
      <div class="glogos"><img src="{A}/logos/loreal.webp" alt=""><img src="{A}/logos/sanofi.webp" alt=""><img src="{A}/logos/ubisoft.webp" alt=""><img src="{A}/logos/laneige.webp" alt=""></div></div>
  </article>

  <article class="feat posts-feat rv" id="content">
    <div class="ftext">{logo('marcomedge')}<span class="cat">Contenu · Social media</span>
      <h3>100+ posts créés pour Coca-Cola, Pringles, Cepsa et WeCasablanca.</h3>
      <p>Des concepts pensés pour un moment (l'Aïd, une édition limitée, la prévention routière), en darija et en français, pilotés par KPI.</p>
      <a class="btn dark" href="{link(C['creation'])}">Voir les posts →</a></div>
    <div class="fvis fan">{posts}</div>
  </article>

  <div class="duo">
    <a class="mini rv" href="{link(C['audit'])}"><div class="mimg"><img src="{A}/img/seo-audit.webp" alt="Audit SEO et plan d'action" loading="lazy"></div><div>{logo('marcomedge')}<h3>Audit SEO de 11 agences et plan d'action</h3><p>Semrush, maillage, balises, Open Graph, vitesse.</p><span class="go">Lire →</span></div></a>
    <a class="mini rv" href="{link(C['fitness'])}"><div class="mimg"><img src="{A}/img/fitnesspark-bw.webp" alt="Écran Fitness Park en club" loading="lazy"></div><div>{logo('fitnesspark')}<h3>Fitness Park Media Network</h3><p>50 écrans, une audience active, une activation mesurée.</p><span class="go">Lire →</span></div></a>
  </div>
</div></section>

<section class="dark band lab" id="lab"><div class="wrap">
  <div class="head rv"><span class="kick">Lab · automatisation</span><h2>Des workflows qui<br><em>tournent seuls.</em></h2>
    <p>Une commande arrive sur Shopify. n8n la récupère, applique les règles, et le client reçoit son message sur WhatsApp. La mesure suit chaque événement.</p></div>
  <div class="flow" id="flow">
    <div class="node" data-n="0"><img src="{A}/tools/shopify.webp" alt=""><b>Shopify</b><small>Nouvelle commande</small><code class="evt">order/create · #1042</code></div>
    <div class="pipe"><i class="dot"></i></div>
    <div class="node hot" data-n="1"><img src="{A}/tools/n8n.webp" alt=""><b>n8n</b><small>Workflow</small><ul class="wf"><li>Webhook reçu</li><li>Client identifié</li><li>Message préparé</li></ul></div>
    <div class="pipe"><i class="dot"></i></div>
    <div class="node" data-n="2"><img src="{A}/tools/whatsapp.webp" alt=""><b>WhatsApp</b><small>Message client</small><div class="bubble" data-msg="Merci pour votre commande #{{n}} ! Elle est confirmée et sera expédiée sous 48 h.">Merci pour votre commande #1042 ! Elle est confirmée et sera expédiée sous 48 h.</div></div>
  </div>
  <div class="measure"><span class="ml">Mesure</span><span class="m" data-m="0"><img src="{A}/tools/ga.webp" alt="">GA4 · purchase</span><span class="m" data-m="1"><img src="{A}/tools/meta.webp" alt="">Meta · Purchase</span><span class="m" data-m="2"><img src="{A}/tools/tiktok.webp" alt="">TikTok · CompletePayment</span></div>
  <div class="uses"><span>Confirmations de commande</span><span>Relances clients</span><span>Retargeting sur événements</span></div>
  <p class="labnote">Exemple animé, inspiré des workflows mis en place chez Vuarnet. <a href="{link(C['automatisation'])}">Lire l'étude de cas →</a></p>
</div></section>

<section class="band" id="method"><div class="wrap">
  <div class="head rv"><span class="kick">Méthode</span><h2>Pas des tâches.<br><em>Une démarche.</em></h2></div>
  <ol class="steps"><li class="rv"><b>Observer</b><span>Analytics, comportements, verbatims, recherches.</span></li><li class="rv"><b>Comprendre</b><span>Le parcours, le produit, le contexte du marché.</span></li><li class="rv"><b>Formuler</b><span>Une hypothèse : la cause, pas le symptôme.</span></li><li class="rv"><b>Tester</b><span>A/B tests, prototypes, variantes.</span></li><li class="rv hot"><b>Mesurer</b><span>Des KPIs fixés dès le départ.</span></li></ol>
</div></section>

<section class="band soft" id="stack"><div class="wrap">
  <div class="head rv"><span class="kick">Stack</span><h2>Les outils,<br><em>groupés par usage.</em></h2></div>
  {stackrow('Data &amp; analytics', 'Mesurer, croiser les sources, décider.', ['ga', 'looker', 'hotjar', 'radarly', 'trajaan', 'googletrends', 'baidu'])}
  {stackrow('E-commerce &amp; CRM', 'Parcours d\'achat, fiches produit, relation client.', ['shopify', 'hubspot'])}
  {stackrow('Automatisation &amp; tracking', 'Faire circuler la donnée, sans tâches manuelles.', ['n8n', 'whatsapp', 'meta', 'tiktok'])}
  {stackrow('SEO, web &amp; UX', 'Être trouvé, être compris.', ['semrush', 'screamingfrog', 'gtm', 'gtmetrix', 'figma'])}
</div></section>

<section class="band" id="certs"><div class="wrap">
  <div class="head rv"><span class="kick">Certifications</span><h2>IA, data, e-commerce<br><em>et marketing digital.</em></h2></div>
  <div class="certs">{feat}</div>
  <details class="allcerts"><summary class="btn line">Voir toutes les certifications ({len(CERTS)})</summary><div class="certs small">{rest}</div></details>
</div></section>

<section class="band soft" id="path"><div class="wrap">
  <div class="head rv"><span class="kick">Parcours</span><h2>Expériences<br><em>et formation.</em></h2></div>
  <div class="tl">
    <div class="rv"><time>Oct. 2024 → sept. 2025</time><img src="{A}/logos/vuarnet_black.webp" alt="Vuarnet"><h3>Assistant Chef de Projet E-commerce &amp; Growth</h3><p>Analyse e-commerce, optimisation UX et A/B testing, insights marché, marketing automation.</p></div>
    <div class="rv"><time>Avr. → sept. 2024</time><img src="{A}/logos/dynvibe.webp" alt="Dynvibe"><h3>Assistant Chef de Projet Marketing &amp; Sales</h3><p>Social intelligence pour 39+ marques dans 8 pays. Refonte du site et stratégie LinkedIn : +34 % de trafic, +27 % de leads.</p></div>
    <div class="rv"><time>Mars → août 2023 · freelance 2026</time><img src="{A}/logos/marcomedge.webp" alt="Marcom Edge"><h3>Marketing digital, contenu, SEO &amp; média</h3><p>100+ posts créés, audit et plan SEO, puis en freelance : media planning DOOH et pitchs de plateformes.</p></div>
  </div>
  <div class="edu">
    <div class="rv"><img src="{A}/edu/inseec.webp" alt="INSEEC"><div><h3>MSc Data Marketing</h3><p>INSEEC · Paris</p></div></div>
    <div class="rv"><img src="{A}/edu/esca.webp" alt="ESCA"><div><h3>Master Digital Marketing &amp; Communication</h3><p>ESCA École de Management</p></div></div>
  </div>
</div></section>

<section class="dark band contact" id="contact"><div class="wrap">
  <span class="kick">Contact</span><h2>Parlons de votre prochain<br><em>problème business.</em></h2>
  <p>Je cherche un CDI en marketing digital, data et e-commerce.</p>
  <div class="ctas left"><a class="btn light" href="mailto:nezar.khazri8@gmail.com">nezar.khazri8@gmail.com ↗</a><a class="btn linel" href="https://www.linkedin.com/in/nezar-khazri/" target="_blank" rel="noopener">LinkedIn ↗</a><a class="btn linel" href="tel:+33745248675">+33 7 45 24 86 75</a><a class="btn linel" href="cv/nezar-khazri-cv.pdf" download>CV ↓</a></div>
</div></section>
</main>
'''
    p += footer()
    open(f'{OUT}/index.html', 'w').write(p)

def case_page(c, i):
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
    nxt = CASES[(i + 1) % len(CASES)]
    p = head(f"{c['title']} · Nezar Khazri", c['short'], f"/cas/{c['slug']}", 1)
    p += nav(1, f'../en/cas/{c["slug"]}.html')
    p += f'''<main id="main" class="case">
<section class="chero"><a class="back" href="{r}#work">← Tous les projets</a>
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
<a class="next" href="{nxt['slug']}.html"><span>Projet suivant</span><b>{e(nxt['title'])}</b><i aria-hidden="true">→</i></a>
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
urls = ['/'] + [f'/cas/{c["slug"]}' for c in CASES]
urls += ['/en' + u for u in urls]
open(f'{OUT}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{DOMAIN}{u}</loc></url>\n' for u in urls) + '</urlset>\n')
open(f'{OUT}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
print('built', len(urls), 'pages')
