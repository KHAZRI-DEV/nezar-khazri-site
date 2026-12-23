"""Expériences : blocs d'accueil + page Unitech. FR et EN depuis la même source (voir vuarnet.both)."""
import json
import vuarnet as V
from vuarnet import t, raw, attr, ul
A = 'assets'
U_SLUG = 'unitech-conseil-marketing-digital'
D_SLUG = 'consumer-insights-social-listening'
M_SLUG = 'marcom-edge-communication-360'

# ---------- ce qui est confirmé ----------
# Passer une mission à True quand la relation client est validée : le site affiche alors « Mission réalisée ».
CONFIRMED = dict(primor=False, typology=False, salomon=False, bluebottle=False, maisonsdumonde=False, prodentex=True)

def img(r, n, alt='', small=False, cls='', lazy=True):
    s = f'{r}{A}/xp/{n}'
    ss = f' srcset="{s}-s.webp 640w, {s}.webp 1600w" sizes="{"(max-width:760px) 92vw, 640px" if small else "(max-width:760px) 92vw, 1100px"}"'
    return f'<img src="{s}.webp"{ss} alt="{alt}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}{" loading=lazy" if lazy else ""}>'
def lg(r, n, alt='', cls=''): return f'<img src="{r}{A}/logos/{n}.webp" alt="{alt}" loading="lazy"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>'
TOOL = dict(ga=('tools/ga', 'Google Analytics 4', 1), hotjar=('tools/hotjar', 'Hotjar', 1), shopify=('tools/shopify', 'Shopify', 1), n8n=('tools/n8n', 'n8n', 1), meta=('tools/meta', 'Meta', 1), tiktok=('tools/tiktok', 'TikTok', 1), excel=('logos/excel', 'Excel', 1),
            gtm=('logos/gtm', 'Google Tag Manager', 0), looker=('logos/looker', 'Looker Studio', 0), powerbi=('logos/powerbi', 'Power BI', 0), semrush=('logos/semrush', 'Semrush', 0), ahrefs=('logos/ahrefs', 'Ahrefs', 0), screamingfrog=('logos/screamingfrog', 'Screaming Frog', 0), gtmetrix=('logos/gtmetrix', 'GTmetrix', 0),
            klaviyo=('logos/klaviyo', 'Klaviyo', 0), hubspot=('logos/hubspot', 'HubSpot', 0), claude=('logos/claude', 'Claude', 0), openai=('logos/openai', 'OpenAI', 0), perplexity=('logos/perplexity', 'Perplexity', 0), gemini=('logos/gemini', 'Gemini', 0), figma=('logos/figma', 'Figma', 0), notion=('logos/notion', 'Notion', 0), trello=('logos/trello', 'Trello', 0), slack=('logos/slack', 'Slack', 0),
            radarly=('logos/radarly', 'Radarly', 0), trajaan=('logos/trajaan', 'Trajaan', 0), googletrends=('logos/googletrends', 'Google Trends', 0), baidu=('logos/baidu', 'Baidu', 0), dynvibeinsight=('logos/dynvibeinsight', 'Dynvibe Insight', 0), linkedin=('logos/linkedin', 'LinkedIn', 0), instagram=('logos/instagram', 'Instagram', 0), facebook=('logos/facebook', 'Facebook', 0),
            reddit=('logos/reddit', 'Reddit', 0), trustpilot=('logos/trustpilot', 'Trustpilot', 0), amazon=('logos/amazon', 'Amazon', 0), dhl=('logos/dhl', 'DHL', 0), chronopost=('logos/chronopost', 'Chronopost', 0), weatherapi=('logos/weatherapi', 'WeatherAPI', 0))
def tool(k, r=''):
    if k not in TOOL: return f'<span class="tchip tx">{k}</span>'
    p, n, icon = TOOL[k]
    return f'<span class="tchip"><img src="{r}{A}/{p}.webp" alt="">{n}</span>' if icon else f'<span class="tchip wm t-{k}"><img src="{r}{A}/{p}.webp" alt="{n}"></span>'
def tools(ks, r='../'): return ''.join(tool(k, r) for k in ks)
def btns(items, cur=0, data='i'): return ''.join(f'<button type="button" data-{data}="{i}" aria-pressed="{"true" if i == cur else "false"}">{x}</button>' for i, x in enumerate(items))
def tag(fr='Démonstration, données illustratives', en='Demonstration, illustrative data'): return f'<span class="vtag">{t(fr, en)}</span>'

# =====================================================================  UNITECH : missions
MIS = [
 dict(id='primor', logo='primor', brand='Primor', im='primor', pos='50% 42%', sec=('Distribution beauté', 'Beauty retail'), short=('Rentabilité', 'Profitability'),
  h=('Comment développer les ventes tout en protégeant la marge ?', 'How do you grow sales while protecting margin?'),
  pb=("Le coût d'acquisition augmente et les ventes se concentrent sur des produits d'entrée de gamme, à faible marge. Plus de commandes ne veut pas dire plus de profit.", 'Acquisition costs keep rising and sales cluster around entry-level, low-margin products. More orders do not mean more profit.'),
  ins=("Une campagne se juge à la marge qu'elle laisse après publicité, pas au volume de commandes. Le panier est un levier au moins aussi puissant que le coût d'acquisition.", 'A campaign should be judged on the margin left after advertising, not on order volume. Basket size is at least as strong a lever as acquisition cost.'),
  me=("Relier trois sujets souvent traités séparément : le brief créatif, le merchandising et la rentabilité par produit.", 'Bringing together three topics that are often handled separately: the creative brief, merchandising and product profitability.'),
  act=[('Cadrage du brief, des cibles et des objectifs business', 'Framing the brief, audiences and business goals'), ('Concepts par étape : notoriété sur TikTok et Reels, puis comparaison produit', 'Concepts by stage: awareness on TikTok and Reels, then product comparison'), ('Alignement entre Google Shopping, publicités dynamiques et pages d\'arrivée', 'Aligning Google Shopping, dynamic ads and landing pages'), ('Analyse de la marge et construction de lots', 'Margin analysis and bundle design')],
  dl=[('Master brief 360°', '360° master brief'), ('Matrice de hooks créatifs', 'Creative hook matrix'), ('Calendrier promotionnel', 'Promotional calendar'), ('Cadre de suivi des marges', 'Margin monitoring framework')],
  kpi=('Marge après publicité, panier moyen, coût d\'acquisition', 'Margin after advertising, average order value, acquisition cost'), tl=['tiktok', 'meta', 'Google Shopping', 'looker', 'excel'], exp=('Stratégie marketing', 'Marketing strategy')),
 dict(id='typology', logo='typology', brand='Typology', im='typology', pos='50% 60%', sec=('Soin de la peau', 'Skincare'), short=('SEO et GEO', 'SEO and GEO'),
  h=("Comment transformer les questions des consommateurs en opportunités d'acquisition ?", 'How do you turn consumer questions into acquisition opportunities?'),
  pb=("L'acquisition payante coûte cher, alors que les questions posées dans les diagnostics de peau et au service client restent peu exploitées.", 'Paid acquisition is expensive, while the questions asked in skin diagnostics and customer support remain underused.'),
  ins=("Les consommateurs ne cherchent pas un ingrédient, ils décrivent une situation. Leur vocabulaire est un meilleur point de départ qu'une liste de mots-clés.", 'Consumers do not search for an ingredient, they describe a situation. Their vocabulary is a better starting point than a keyword list.'),
  me=("Construire l'architecture éditoriale à partir des questions réelles, pour les moteurs de recherche comme pour les réponses générées par l'IA.", 'Building the editorial architecture from real questions, for search engines as well as AI-generated answers.'),
  act=[('Analyse des questions clients et du support', 'Analysis of customer and support questions'), ('Cartographie des intentions de recherche', 'Search intent mapping'), ('Spécifications de données structurées', 'Structured data specifications'), ('Optimisation du parcours de diagnostic et des données déclarées', 'Optimising the diagnostic journey and declared data')],
  dl=[('Cartographie des intentions', 'Intent map'), ('Architecture éditoriale', 'Editorial architecture'), ('Structure du quiz client', 'Customer quiz structure'), ("Briefs pour l'équipe contenu", 'Content team briefs')],
  kpi=('Trafic hors marque, présence dans les réponses IA, passage du quiz au panier', 'Non-branded traffic, presence in AI answers, quiz-to-cart rate'), tl=['semrush', 'ahrefs', 'screamingfrog', 'perplexity', 'gemini', 'openai'], exp=('SEO et GEO', 'SEO and GEO')),
 dict(id='salomon', logo='salomon', brand='Salomon', im='salomon-trail', pos='52% 40%', sec=('Outdoor et sportstyle', 'Outdoor and sportstyle'), short=('Segmentation', 'Segmentation'),
  h=("Une même marque, deux motivations d'achat.", 'One brand, two reasons to buy.'),
  pb=("Un seul site e-commerce sert des traileurs et des amateurs de mode urbaine. Le même message pour tous ne parle vraiment à personne.", 'A single e-commerce site serves trail runners and urban fashion fans. One message for everyone speaks to no one.'),
  ins=("Le produit consulté ne suffit pas : c'est l'enchaînement des comportements qui révèle la motivation.", 'The product viewed is not enough: it is the sequence of behaviours that reveals the motivation.'),
  me=("Partir d'une mesure fiable, puis traduire les comportements en segments que le marketing peut activer.", 'Starting from reliable measurement, then turning behaviours into segments marketing can act on.'),
  act=[("Plan de marquage et taxonomie d'événements GA4", 'Tracking plan and GA4 event taxonomy'), ('Conventions UTM et contrôle qualité des données', 'UTM conventions and data quality checks'), ("Segmentation par affinité produit et fréquence d'achat", 'Segmentation by product affinity and purchase frequency'), ('Personnalisation créative et suivi de la rétention', 'Creative personalisation and retention monitoring')],
  dl=[('Plan de marquage', 'Tracking plan'), ('Grille de segmentation', 'Segmentation grid'), ('Scénarios CRM par audience', 'CRM scenarios by audience'), ("Reporting d'attribution", 'Attribution reporting')],
  kpi=('Fiabilité du tracking, engagement par segment, réachat', 'Tracking reliability, engagement by segment, repeat purchase'), tl=['ga', 'gtm', 'looker', 'powerbi'], exp=('Data marketing', 'Data marketing')),
 dict(id='bluebottle', logo='bluebottle', brand='Blue Bottle Coffee', im='blue-bottle', pos='55% 50%', sec=('Abonnement', 'Subscription commerce'), short=('Fidélisation', 'Retention'),
  h=('Comment éviter de perdre un abonné dès son deuxième mois ?', 'How do you avoid losing a subscriber in month two?'),
  pb=("Des abonnés résilient au deuxième mois. L'hypothèse : trop de café en stock à la maison et pas assez de variété.", 'Subscribers cancel in month two. The hypothesis: too much coffee left at home and not enough variety.'),
  ins=("La résiliation se joue avant l'envoi du colis suivant. Proposer une pause peut coûter une livraison et sauver un client.", 'Cancellation is decided before the next parcel ships. Offering a pause may cost a delivery and save a customer.'),
  me=("Relire l'abonnement comme une relation de 90 jours, avec les bons messages aux moments de doute.", 'Reading the subscription as a 90-day relationship, with the right messages at moments of doubt.'),
  act=[('Analyse de cohortes sur 90 jours', '90-day cohort analysis'), ('Identification des périodes de risque', 'Identifying risk windows'), ("Scénarios d'accueil, d'éducation produit et de reconquête", 'Welcome, product education and win-back scenarios'), ('Pause, changement de café et ajustement de la fréquence', 'Pause, coffee swap and frequency adjustment')],
  dl=[('Cartographie du cycle de vie', 'Lifecycle map'), ('Scénarios CRM', 'CRM scenarios'), ('Règles de déclenchement', 'Trigger rules'), ('Suivi de la rétention', 'Retention monitoring')],
  kpi=('Rétention par cohorte, usage de la pause, valeur client', 'Retention by cohort, pause usage, customer value'), tl=['klaviyo', 'shopify', 'looker'], exp=('CRM et fidélisation', 'CRM and retention')),
 dict(id='maisonsdumonde', logo='maisonsdumonde', brand='Maisons du Monde', im='maisons-du-monde', pos='50% 60%', sec=('Mobilier et décoration', 'Home furniture'), short=('Parcours produit', 'Product journey'),
  h=("Comment réduire les freins à l'achat de mobilier en ligne ?", 'How do you remove the barriers to buying furniture online?'),
  pb=("Un canapé ne s'achète pas sur un coup de tête. Dimensions, délai, disponibilité en magasin : chaque doute repousse la décision.", 'Nobody buys a sofa on a whim. Dimensions, delivery time, store availability: every doubt postpones the decision.'),
  ins=("Le magasin et le site ne s'opposent pas : prendre rendez-vous en showroom est une conversion, pas un abandon.", 'Store and site are not rivals: booking a showroom visit is a conversion, not a drop-off.'),
  me=("Transformer les freins clients en fonctionnalités, les prioriser, puis les tester.", 'Turning customer barriers into features, prioritising them, then testing them.'),
  act=[('Recueil des besoins et user stories', 'Requirements and user stories'), ('Priorisation du backlog avec la méthode RICE', 'Backlog prioritisation with the RICE method'), ('Délais de livraison, disponibilité et comparaison des dimensions', 'Delivery estimates, availability and dimension comparison'), ("Plan de tests A/B et mesure web-to-store", 'A/B testing plan and web-to-store measurement')],
  dl=[('Backlog priorisé', 'Prioritised backlog'), ('User stories', 'User stories'), ("Plan d'expérimentation", 'Experimentation plan'), ('Reporting omnicanal', 'Omnichannel reporting')],
  kpi=('Conversion, abandon au paiement, rendez-vous showroom', 'Conversion, checkout abandonment, showroom bookings'), tl=['figma', 'ga', 'hotjar', 'notion', 'trello'], exp=('E-commerce', 'E-commerce')),
 dict(id='prodentex', logo=None, brand='Prodentex', im=None, pos='', sec=('Opérations digitales', 'Digital operations'), short=('Opérations', 'Operations'),
  h=("Digitaliser le suivi d'une activité de plus de 180 cas par jour.", 'Digitising the tracking of 180+ cases a day.'),
  pb=("Un laboratoire de prothèses dentaires sert plus de 300 clients et traite plus de 180 cas par jour. Sans suivi partagé, chaque question sur une commande interrompt la production.", 'A dental prosthetics laboratory serves 300+ customers and handles 180+ cases a day. Without shared tracking, every question about an order interrupts production.'),
  ins=("Le frein n'était pas l'outil mais l'information : elle existait, sans être visible au bon moment par la bonne personne.", 'The barrier was not the tool but the information: it existed, but was not visible to the right person at the right time.'),
  me=("Trois mois d'immersion au plus près des équipes, puis le pilotage du projet, du cahier des charges à la formation des utilisateurs.", 'Three months working alongside the teams, then running the project from requirements to user training.'),
  act=[('Cartographie des processus et des points de blocage', 'Process and bottleneck mapping'), ('Cahier des charges fonctionnel et planning', 'Functional requirements and planning'), ("Coordination technique, dont les connexions DHL et Chronopost", 'Technical coordination, including DHL and Chronopost connections'), ('Recette, formation et reporting hebdomadaire', 'Acceptance testing, training and weekly reporting')],
  dl=[('Cartographie des processus', 'Process map'), ('Cahier des charges', 'Requirements document'), ('Prévision des stocks', 'Stock forecasting'), ('Segmentation CRM', 'CRM segmentation')],
  kpi=('Périmètre accompagné : 300+ clients, 180+ cas par jour', 'Scope covered: 300+ customers, 180+ cases a day'), tl=['dhl', 'chronopost'], exp=('Gestion de projet', 'Project management')),
]
def status(m):
    ok = CONFIRMED[m['id']]
    return f'<span class="x-st{" real" if ok else ""}">{t("Mission réalisée", "Completed assignment") if ok else t("Cas business illustratif", "Illustrative business case")}</span>'
def flowcard(r):
    s = [('Réception', 'Reception'), ('Production', 'Production'), ('Contrôle qualité', 'Quality control'), ('Expédition', 'Shipping'), ('Suivi', 'Tracking')]
    return f'<div class="x-flowc"><b>{t("Suivi de commande", "Order tracking")}</b><ol>{"".join(f"<li>{t(*x)}</li>" for x in s)}</ol><p>{lg(r, "dhl", "DHL")}{lg(r, "chronopost", "Chronopost")}</p></div>'

# ---------- accueil : Unitech ----------
def home_unitech():
    # Salomon a deux univers : les deux photos existent dans le parcours
    E = [(m, m['im'], m['sec'], m['pos']) for m in MIS]
    sal = MIS[2]; E = E[:2] + [(sal, 'salomon-trail', ('Sport outdoor', 'Outdoor sports'), '52% 40%'), (sal, 'salomon-urban', ('Mode urbaine', 'Urban fashion'), '50% 80%')] + E[3:]
    figs = ''.join(f'<figure data-k="{i}">{img("", im, attr(m["brand"] + ", illustration éditoriale", m["brand"] + ", editorial illustration"), True).replace("<img ", f"<img style={chr(34)}object-position:{pos}{chr(34)} ") if im else flowcard("")}</figure>' for i, (m, im, s, pos) in enumerate(E))
    tabs = ''.join(f'<button type="button" role="tab" id="uh{i}" aria-controls="uhp{i}" aria-selected="{"true" if not i else "false"}" tabindex="{0 if not i else -1}">{t(*s)}</button>' for i, (m, im, s, pos) in enumerate(E))
    def pan(i, m):
        res = t('300+ clients et 180+ cas par jour dans le périmètre du projet', '300+ customers and 180+ cases a day in the project scope') if m['id'] == 'prodentex' else t(*m['dl'][0]) + ', ' + t(*m['dl'][-1]).lower()
        return f'''<div class="x-pan" role="tabpanel" id="uhp{i}" aria-labelledby="uh{i}"{"" if not i else " hidden"}><div class="x-pan-h">{lg("", m["logo"], m["brand"]) if m["logo"] else f'<b class="x-wm">{m["brand"]}</b>'}{status(m)}</div>
      <h4>{t(*m['h'])}</h4><dl><div><dt>{t('Ma contribution', 'My contribution') if CONFIRMED[m['id']] else t('Démarche', 'Approach')}</dt><dd>{t(*m['me'])}</dd></div><div><dt>{t('Périmètre', 'Scope') if m['id'] == 'prodentex' else t('Livrables', 'Deliverables')}</dt><dd>{res}</dd></div></dl>
      <a class="more" href="cas/{U_SLUG}.html#{m['id']}">{t('Explorer ce cas', 'Explore this case')} →</a></div>'''
    pans = ''.join(pan(i, m) for i, (m, *_ ) in enumerate(E))
    return f'''<article class="feat x-uni rv" id="unitech">
    <div class="ftext"><img src="{A}/logos/unitech.webp" alt="Unitech" class="blogo"><span class="cat">{t('Chef de Projet Data Marketing', 'Data Marketing Project Manager')} · 2025–2026</span>
      <h3>{t('Du brief client au lancement, piloter des stratégies marketing et digitales orientées croissance.', 'From client brief to launch, running marketing and digital strategies built for growth.')}</h3></div>
    <div class="x-uni-t"><p>{t("Au sein d'un cabinet de conseil en marketing et technologie, j'ai accompagné des entreprises de différents secteurs sur leurs enjeux d'acquisition, de fidélisation, de performance e-commerce et de digitalisation.", 'In a marketing and technology consultancy, I supported companies from different sectors on acquisition, retention, e-commerce performance and digitisation.')}</p>
      <p>{t("Du cadrage au déploiement, j'intervenais sur l'analyse des problématiques business, la définition des stratégies, la coordination des équipes et le suivi des performances.", 'From scoping to rollout, I worked on business diagnosis, strategy, team coordination and performance tracking.')}</p>
      <a class="btn dark" href="cas/{U_SLUG}.html">{t('Explorer mes missions de conseil →', 'Explore my consulting work →')}</a></div>
    <div class="x-exp" id="uhome"><div class="x-tabs" role="tablist" aria-label="{attr('Enjeux par secteur', 'Challenges by sector')}">{tabs}</div>
      <div class="x-deck">{figs}</div><div class="x-pans">{pans}</div></div>
  </article>'''

# ---------- accueil : Vuarnet ----------
def home_vuarnet():
    return f'''<article class="feat x-vu rv" id="vuarnet">
    <div class="ftext"><img src="{A}/logos/vuarnet_black.webp" alt="Vuarnet" class="blogo"><span class="cat">{t('Chef de Projet Marketing et E-commerce', 'Marketing & E-commerce Project Manager')} · 2024–2025</span>
      <h3>{t("Optimiser chaque étape du parcours d'achat, de l'acquisition à la fidélisation.", 'Improving every step of the purchase journey, from acquisition to retention.')}</h3>
      <p>{t("Chez Vuarnet, j'ai piloté des projets marketing et e-commerce associant acquisition digitale, merchandising et personnalisation de l'expérience client, en exploitant les données comportementales pour identifier de nouvelles opportunités commerciales.", 'At Vuarnet, I ran marketing and e-commerce projects combining digital acquisition, merchandising and personalised customer experience, using behavioural data to spot new commercial opportunities.')}</p>
      {ul([('Acquisition digitale et performance publicitaire', 'Digital acquisition and advertising performance'), ('E-merchandising et optimisation de la conversion', 'E-merchandising and conversion optimisation'), ('CRM, fidélisation et clienteling omnicanal', 'CRM, retention and omnichannel clienteling'), ('Consumer intelligence et intelligence artificielle', 'Consumer intelligence and artificial intelligence')], 'vh-list')}
      <div class="x-res" data-morph><b class="vh-big">{raw('−76,7 %', '−76.7%')}</b><p>{t('Réduction relative du taux de retour sur le modèle étudié, après optimisation de la fiche produit et A/B testing.', 'Relative reduction in the return rate on the model studied, after product page optimisation and A/B testing.')}</p>
        <div class="vh-bar"><i class="was"></i><i class="now"></i></div><div class="vh-rate"><span>{t('Taux de retour', 'Return rate')}</span><strong data-from="22.7" data-to="5.3">{raw('5,3 %', '5.3%')}</strong><small>{raw('contre 22,7 % avant', 'vs 22.7% before')}</small></div></div>
      <a class="btn dark" href="cas/{V.SLUG}.html">{t("Lire l'étude de cas →", 'Read the case study →')}</a></div>
    <div class="x-portrait" data-portrait="{A}/xp/portrait"><img src="{A}/xp/portrait.webp" srcset="{A}/xp/portrait-s.webp 640w, {A}/xp/portrait.webp 1080w" sizes="(max-width:760px) 92vw, 460px" width="1080" height="1920" alt="{attr("Portrait éditorial : une femme porte des lunettes de soleil noires devant des montagnes enneigées", 'Editorial portrait: a woman wearing black sunglasses in front of snowy mountains')}" loading="lazy"><canvas aria-hidden="true"></canvas></div>
  </article>'''

# ---------- accueil : Dynvibe ----------
MK = [('FR', 'France', 'France'), ('US', 'États-Unis', 'United States'), ('BR', 'Brésil', 'Brazil'), ('CN', 'Chine', 'China'), ('KR', 'Corée du Sud', 'South Korea'), ('ID', 'Indonésie', 'Indonesia'), ('IN', 'Inde', 'India'), ('TH', 'Thaïlande', 'Thailand')]
def globe(r, sel='', label=('Globe interactif des marchés étudiés. Faites glisser pour tourner.', 'Interactive globe of the markets studied. Drag to rotate.')):
    nm = json.dumps({k: raw(a, b) for k, a, b in MK}, ensure_ascii=False).replace("'", '&#39;')
    return f'''<div class="x-globe" data-src="{r}{A}/xp/globe.js" data-sel="{sel}" data-n='{nm}'><canvas role="img" aria-label="{attr(*label)}"></canvas></div>'''
HS = [(('Beauté · Gen Z et coloration', 'Beauty · Gen Z and hair colour'), 'BR IN ID TH', ("Comment la Gen Z exprime‑t‑elle son identité à travers la coloration ?", 'How does Gen Z express its identity through hair colour?')),
      (('Beauté · Peau grasse', 'Beauty · Oily skin'), 'US BR CN ID', ('Que recherchent réellement les consommateurs à la peau grasse ?', 'What do consumers with oily skin really want?')),
      (('Boissons · Thé', 'Beverages · Tea'), 'FR', ('Comment rendre une marque de thé culturellement désirable ?', 'How do you make a tea brand culturally desirable?')),
      (('Beauté · Spicules', 'Beauty · Spicules'), 'CN KR', ('Tendance virale ou véritable opportunité de marché ?', 'Viral trend or real market opportunity?'))]
def home_dynvibe():
    bt = ''.join(f'<li><button type="button" data-c="{c}" aria-pressed="{"true" if not i else "false"}"><b>{t(*n)}</b><span>{t(*q)}</span></button></li>' for i, (n, c, q) in enumerate(HS))
    return f'''<article class="feat x-dyn rv" id="insights">
    <div class="ftext"><img src="{A}/logos/dynvibe.webp" alt="Dynvibe" class="blogo"><span class="cat">Consumer Intelligence · 2024</span>
      <h3>{t('Décrypter les comportements consommateurs pour orienter les stratégies des marques.', 'Reading consumer behaviour to guide brand strategy.')}</h3>
      <p>{t("Au sein de Dynvibe, cabinet spécialisé en Consumer Intelligence, j'ai contribué à des études internationales de social listening portant sur les comportements consommateurs, les tendances émergentes et les opportunités de marché.", 'At Dynvibe, a consumer intelligence agency, I contributed to international social listening studies on consumer behaviour, emerging trends and market opportunities.')}</p>
      <p>{t("En parallèle, j'ai participé au développement de Dynvibe à travers la refonte du site internet, la stratégie éditoriale LinkedIn et l'acquisition de prospects B2B.", "Alongside this, I took part in Dynvibe's own growth through the website redesign, the LinkedIn editorial strategy and B2B prospect acquisition.")}</p>
      <div class="mk"><div><b>4</b><span>{t('études', 'studies')}</span></div><div><b>8</b><span>{t('marchés', 'markets')}</span></div><div><b>{raw('+34 %', '+34%')}</b><span>{t('trafic du site', 'site traffic')}</span></div><div><b>{raw('+27 %', '+27%')}</b><span>{t('leads qualifiés', 'qualified leads')}</span></div></div>
      <div class="ctas left"><a class="btn dark" href="cas/{D_SLUG}.html">{t('Explorer les études consommateurs →', 'Explore the consumer studies →')}</a><a class="btn line" href="cas/{D_SLUG}.html#growth">{t('Découvrir la stratégie Growth', 'See the growth strategy')}</a></div></div>
    <div class="x-dyn-v" id="dhome">{globe('', 'BR IN ID TH')}<ul class="x-hs">{bt}</ul></div>
  </article>'''

# ---------- accueil : Marcom Edge ----------
def home_marcom(fan):
    d = [('Stratégie de marque', 'Brand strategy'), ('Social media', 'Social media'), ("Marketing d'influence", 'Influencer marketing'), ('Street marketing et événementiel', 'Street marketing and events'), ('Intelligence culturelle', 'Cultural intelligence')]
    return f'''<article class="feat posts-feat x-mar rv" id="content">
    <div class="ftext"><img src="{A}/logos/marcomedge.webp" alt="Marcom Edge" class="blogo"><span class="cat">{t('Assistant Chef de Projet Marketing & Communication', 'Assistant Marketing & Communication Project Manager')} · 2023</span>
      <h3>{t("Du brief à l'activation, donner vie aux marques.", 'From brief to activation, bringing brands to life.')}</h3>
      <p>{t("Au sein d'une agence de communication 360°, j'ai accompagné des marques internationales et marocaines dans la conception et le déploiement de campagnes associant stratégie digitale, création de contenu, influence, street marketing et événementiel.", 'In a 360° communication agency, I supported international and Moroccan brands in designing and rolling out campaigns combining digital strategy, content, influence, street marketing and events.')}</p>
      <p>{t("Mon rôle : traduire les briefs annonceurs en actions, coordonner les équipes et adapter les concepts créatifs aux audiences marocaines.", 'My role: turning advertiser briefs into actions, coordinating teams and adapting creative concepts to Moroccan audiences.')}</p>
      <p class="x-disc">{''.join(f'<span>{t(*x)}</span>' for x in d)}</p>
      <a class="btn dark" href="cas/{M_SLUG}.html">{t("Entrer dans l'agence →", 'Step inside the agency →')}</a></div>
    <div class="fvis fan">{fan}</div>
  </article>'''

# ---------- accueil : résultats ----------
def results():
    def bars(a, b): return f'<span class="x-pb" aria-hidden="true"><i style="--w:{a}%"></i><i class="on" style="--w:{b}%"></i></span>'
    dots = '<span class="x-pd" aria-hidden="true">' + '<i></i>' * 8 + '</span>'
    P, S = ('Performance mesurée', 'Measured performance'), ('Périmètre', 'Scope')
    vs, dn = f'cas/{V.SLUG}.html#impact', f'cas/{D_SLUG}.html'
    K = [('76.7', '−', ' %', '%', ('Réduction relative du taux de retour sur un modèle, de 22,7 % à 5,3 %.', 'Relative reduction in the return rate on one model, from 22.7% to 5.3%.'), 'Vuarnet', P, bars(100, 23.35), vs),
         ('34', '+', ' %', '%', ('Trafic après la refonte du site web.', 'Traffic after the website redesign.'), 'Dynvibe', P, bars(74.6, 100), dn + '#growth'),
         ('27', '+', ' %', '%', ('Leads qualifiés, avec la refonte et LinkedIn.', 'Qualified leads, with the redesign and LinkedIn.'), 'Dynvibe', P, bars(78.7, 100), dn + '#growth'),
         ('8', '', '', '', ('Marchés couverts par des études internationales de Consumer Intelligence.', 'Markets covered by international consumer intelligence studies.'), 'Dynvibe', S, dots, dn),
         ('300', '', '+', '+', ('Clients dans le périmètre du projet de digitalisation.', 'Customers in the scope of the digitisation project.'), 'Unitech', S, '', f'cas/{U_SLUG}.html#prodentex'),
         ('180', '', '+', '+', ("Cas par jour dans l'environnement opérationnel accompagné.", 'Cases a day in the operational environment supported.'), 'Unitech', S, '', f'cas/{U_SLUG}.html#prodentex')]
    out = ''
    for n, p, sf, se, l, src, k, viz, u in K:
        s = sf if V.LANG == 'fr' else se; v = n.replace('.', ',') if V.LANG == 'fr' else n
        out += f'<a class="kpi rv" href="{u}"><small class="x-k{" sc" if k is S else ""}">{t(*k)} · {src}</small><b data-count="{n}" data-pre="{p}" data-suf="{raw(s, s)}">{p}{v}{raw(s, s)}</b>{viz}<span>{t(*l)}</span><em class="x-go">{t("Voir l’étude", "See the case")} →</em></a>'
    return f'''<div class="head rv"><span class="kick">{t('Impact business', 'Business impact')}</span><h2>{t('Des résultats mesurés,', 'Measured results,')}<br><em>{t('des périmètres concrets.', 'real-world scope.')}</em></h2></div>
  <div class="kpis x-kpis">{out}</div>'''

# ---------- accueil : hero ----------
def hero():
    cv = V.CV[V.LANG]
    return f'''<section class="hero x-hero">
  <div class="pill"><span class="live"></span>{t('Disponible en CDI · France & international', 'Open to full-time roles · France & international')}</div>
  <h1>Marketing, Data<br><em>&amp; Digital.</em></h1>
  <p class="x-title">{t('Chef de Projet Marketing Digital & Data', 'Digital Marketing & Data Project Manager')}</p>
  <p class="sub">{t("J'accompagne les marques dans leur croissance, de la compréhension des consommateurs au déploiement de stratégies marketing et digitales.", 'I help brands grow by turning consumer understanding into marketing strategies and digital experiences.')}</p>
  <p class="sub s2">{t('Du brief au lancement, je combine créativité, data et technologie pour répondre à des enjeux commerciaux concrets.', 'From the initial brief to launch, I combine creativity, data and technology to address real business challenges.')}</p>
  <div class="ctas"><a class="btn dark" href="#work">{t('Voir les projets →', 'See the projects →')}</a><a class="btn line" href="cv/{cv}" download>{t('Télécharger mon CV ↓', 'Download my CV ↓')}</a><a class="btn line" href="#contact">Contact</a></div>
  <div class="x-stage" aria-hidden="true">
    <div class="xt a"><img src="{A}/xp/maisons-du-monde-s.webp" alt=""><u style="left:41%;top:52%"></u><u style="left:56%;top:69%"></u><u style="left:88%;top:62%"></u><span>{t('Conseil marketing', 'Marketing consulting')}</span></div>
    <div class="xt b">{globe('', 'FR US BR CN KR ID IN TH').replace('x-globe"', 'x-globe" data-deco')}<span>Consumer Intelligence</span></div>
    <div class="xt c"><img src="{A}/xp/portrait-s.webp" alt=""><span>E-commerce</span></div>
    <div class="xt d"><img src="{A}/posts/cocacola-aid.webp" alt=""><span>{t('Communication de marque', 'Brand communication')}</span></div>
    <div class="xt e"><b>{raw('−76,7 %', '−76.7%')}</b><span>{t('de retours sur un modèle Vuarnet', 'returns on one Vuarnet model')}</span><i></i><i></i></div>
  </div>
</section>'''

# ---------- accueil : expertises ----------
EXP = [  # titre, points, outils, liens (libellé, ancre)
 (('Stratégie marketing', 'Marketing strategy'), [('Études de marché', 'Market research'), ('Veille concurrentielle', 'Competitive intelligence'), ('Segmentation', 'Segmentation'), ('Positionnement de marque', 'Brand positioning'), ('Marketing intégré', 'Integrated marketing')], ['semrush', 'googletrends', 'excel'], [('Unitech', f'cas/{U_SLUG}.html'), ('Marcom Edge', f'cas/{M_SLUG}.html')]),
 (('Consumer Intelligence', 'Consumer intelligence'), [('Social listening', 'Social listening'), ('Études consommateurs', 'Consumer research'), ('Analyse de tendances', 'Trend analysis'), ('Analyse qualitative', 'Qualitative analysis')], ['radarly', 'trajaan', 'googletrends', 'baidu', 'reddit', 'trustpilot'], [('Dynvibe', f'cas/{D_SLUG}.html')]),
 (('Growth et acquisition', 'Growth and acquisition'), [('Paid Social', 'Paid social'), ('SEO', 'SEO'), ('GEO', 'GEO'), ('Acquisition B2B', 'B2B acquisition'), ('Mesure des campagnes', 'Campaign measurement')], ['meta', 'tiktok', 'linkedin', 'instagram', 'facebook', 'semrush', 'ahrefs', 'screamingfrog', 'gtmetrix'], [('Dynvibe', f'cas/{D_SLUG}.html#growth'), ('Vuarnet', f'cas/{V.SLUG}.html#attirer'), (('Audit SEO', 'SEO audit'), 'cas/audit-seo-plan-action.html')]),
 (('E-commerce', 'E-commerce'), [('Merchandising', 'Merchandising'), ('Optimisation de la conversion', 'Conversion optimisation'), ('A/B testing', 'A/B testing'), ('Expérience client', 'Customer experience')], ['shopify', 'hotjar', 'figma'], [('Vuarnet', f'cas/{V.SLUG}.html#convertir'), ('Unitech', f'cas/{U_SLUG}.html#maisonsdumonde')]),
 (('CRM et fidélisation', 'CRM and retention'), [('Cycle de vie client', 'Lifecycle marketing'), ('Segmentation client', 'Customer segmentation'), ('Personnalisation', 'Personalisation'), ('Valeur client', 'Customer lifetime value')], ['klaviyo', 'hubspot'], [('Vuarnet', f'cas/{V.SLUG}.html#fideliser'), ('Unitech', f'cas/{U_SLUG}.html#bluebottle')]),
 (('Data et analytics', 'Data and analytics'), [('Tracking', 'Tracking'), ('Reporting', 'Reporting'), ('Business intelligence', 'Business intelligence'), ('Visualisation', 'Data visualisation'), ('Attribution', 'Attribution')], ['ga', 'gtm', 'looker', 'powerbi', 'excel'], [('Unitech', f'cas/{U_SLUG}.html#salomon'), ('Vuarnet', f'cas/{V.SLUG}.html#attirer')]),
 (('IA et automatisation', 'AI and automation'), [('Intelligence artificielle', 'Artificial intelligence'), ('Automatisation', 'Workflow automation'), ('API', 'APIs'), ('Optimisation des processus', 'Process optimisation')], ['claude', 'openai', 'perplexity', 'gemini', 'n8n'], [('Vuarnet', f'cas/{V.SLUG}.html#ecosysteme')]),
 (('Gestion de projet', 'Project management'), [('Briefs clients', 'Client briefs'), ('Cahiers des charges', 'Functional specifications'), ('Planification', 'Project planning'), ("Coordination d'équipes", 'Team coordination'), ('Backlog produit', 'Product backlog'), ('Recette', 'Acceptance testing')], ['notion', 'trello', 'slack'], [('Unitech', f'cas/{U_SLUG}.html#prodentex'), ('Marcom Edge', f'cas/{M_SLUG}.html#projet')]),
]
USED = dict(  # affiché au survol / au clic : où l'outil a servi. Uniquement des usages déjà documentés sur le site.
 radarly=('Études de social listening chez Dynvibe', 'Social listening studies at Dynvibe'), trajaan=('Données de recherche chez Dynvibe', 'Search data at Dynvibe'), googletrends=('Signaux de recherche dans les études Dynvibe', 'Search signals in the Dynvibe studies'), baidu=('Signaux de recherche en Chine, chez Dynvibe', 'Search signals in China, at Dynvibe'),
 reddit=('Avis et discussions analysés chez Vuarnet', 'Reviews and discussions analysed at Vuarnet'), trustpilot=('Avis clients analysés chez Vuarnet', 'Customer reviews analysed at Vuarnet'), meta=('Pixel et mesure des campagnes chez Vuarnet', 'Pixel and campaign measurement at Vuarnet'), tiktok=('Pixel et mesure des campagnes chez Vuarnet', 'Pixel and campaign measurement at Vuarnet'), linkedin=('Stratégie éditoriale et leads B2B chez Dynvibe', 'Editorial strategy and B2B leads at Dynvibe'),
 semrush=("Benchmark et mots-clés de l'audit SEO Marcom Edge", 'Benchmark and keywords for the Marcom Edge SEO audit'), gtmetrix=("Vitesse du site, audit SEO Marcom Edge", 'Site speed, Marcom Edge SEO audit'), shopify=('Boutique en ligne de Vuarnet', "Vuarnet's online store"), hotjar=("Points de friction du parcours d'achat Vuarnet", 'Friction points in the Vuarnet purchase journey'), figma=('Prototype de la refonte du site Dynvibe', 'Prototype for the Dynvibe website redesign'),
 klaviyo=('Scénarios e-mail chez Vuarnet', 'E-mail scenarios at Vuarnet'), hubspot=('Qualification des prospects chez Dynvibe', 'Prospect qualification at Dynvibe'), ga=('Tunnel Vuarnet, diagnostic du site Dynvibe', 'Vuarnet funnel, Dynvibe website diagnosis'), claude=('Analyse des avis et des documents chez Vuarnet', 'Review and document analysis at Vuarnet'), n8n=('Scénarios marketing et CRM chez Vuarnet', 'Marketing and CRM scenarios at Vuarnet'), slack=('Alertes pour les conseillers chez Vuarnet', 'Advisor alerts at Vuarnet'))
def expertise():
    rows = ''
    for i, (n, pts, tl, lk) in enumerate(EXP):
        tb = ''
        for k in tl:
            p, nm, ic = TOOL[k]; inner = f'<img src="{A}/{p}.webp" alt="{"" if ic else nm}" loading="lazy">' + (f'<i>{nm}</i>' if ic else '')
            tb += f'<button type="button" class="lg{"" if ic else " wm"} t-{k}" data-u="{attr(*USED[k])}" aria-label="{nm} : {attr(*USED[k])}">{inner}</button>' if k in USED else f'<span class="lg{"" if ic else " wm"} t-{k}">{inner}</span>'
        ln = ''.join(f'<a href="{u}">{t(*x) if isinstance(x, tuple) else x} →</a>' for x, u in lk)
        rows += f'<div class="x-er rv"><div class="x-en"><small>0{i+1}</small><h3>{t(*n)}</h3></div><div class="x-em"><p>{" · ".join(t(*p) for p in pts)}</p><div class="x-lk">{ln}</div></div><div class="x-et"><div class="logos">{tb}</div><p class="x-use" aria-live="polite"></p></div></div>'
    return f'''<div class="head rv"><span class="kick">Expertises</span><h2>{t('Des compétences business,', 'Business skills first,')}<br><em>{t('des outils à leur service.', 'tools in support.')}</em></h2><p>{t('Survolez ou touchez un outil pour voir où il a servi.', 'Hover or tap a tool to see where it was used.')}</p></div>{rows}'''

# ---------- accueil : parcours ----------
def timeline():
    J = [('unitech', 'Unitech', ('Oct. 2025 → sept. 2026', 'Oct. 2025 → Sept. 2026'), 'Paris', ('Chef de Projet Data Marketing', 'Data Marketing Project Manager'), ("Conseil en marketing, data et digital : diagnostic, stratégie, coordination et suivi des performances.", 'Marketing, data and digital consulting: diagnosis, strategy, coordination and performance tracking.'), f'cas/{U_SLUG}.html'),
         ('vuarnet_black', 'Vuarnet', ('Oct. 2024 → sept. 2025', 'Oct. 2024 → Sept. 2025'), 'Paris', ('Chef de Projet Marketing et E-commerce', 'Marketing & E-commerce Project Manager'), ('Acquisition, merchandising, conversion, CRM et fidélisation. −76,7 % de retours sur un modèle.', 'Acquisition, merchandising, conversion, CRM and retention. −76.7% returns on one model.'), f'cas/{V.SLUG}.html'),
         ('dynvibe', 'Dynvibe', ('Avr. → sept. 2024', 'Apr. → Sept. 2024'), 'Bordeaux', ('Assistant Chef de Projet Marketing & Sales', 'Assistant Marketing & Sales Project Manager'), ('Consumer Intelligence et stratégie marketing : études internationales sur 8 marchés, puis croissance B2B.', 'Consumer intelligence and marketing strategy: international studies in 8 markets, then B2B growth.'), f'cas/{D_SLUG}.html'),
         ('marcomedge', 'Marcom Edge', ('Mars → août 2023 · freelance 2026', 'Mar. → Aug. 2023 · freelance 2026'), 'Casablanca', ('Assistant Chef de Projet Marketing & Communication', 'Assistant Marketing & Communication Project Manager'), ('Campagnes intégrées, social media, influence, street marketing et événementiel.', 'Integrated campaigns, social media, influence, street marketing and events.'), f'cas/{M_SLUG}.html')]
    return '<div class="tl x-tl">' + ''.join(f'<a class="rv" href="{u}"><time>{t(*d)}</time><img src="{A}/logos/{l}.webp" alt="{n}"><h3>{t(*j)}</h3><small>{c}</small><p>{t(*x)}</p><em class="x-go">{t("Voir l’étude", "See the case")} →</em></a>' for l, n, d, c, j, x, u in J) + '</div>'

# =====================================================================  PAGE UNITECH
def shell(r, cls, body, rail, data, scripts=''):
    return f'<main id="main" class="case vu xp {cls}">{body}</main>{rail}<script type="application/json" id="xpdata">{data}</script>{scripts}'
def rail(items):
    return f'''<nav class="vrail xrail" style="--n:'/{len(items)}'" aria-label="{attr('Chapitres', 'Chapters')}"><button type="button" data-d="-1" aria-label="{attr('Chapitre précédent', 'Previous chapter')}">←</button>{''.join(f'<a href="#{i}"><small>{k+1}</small><span>{t(*n)}</span></a>' for k, (i, n) in enumerate(items))}<button type="button" data-d="1" aria-label="{attr('Chapitre suivant', 'Next chapter')}">→</button></nav>'''
def outro(q, em, nxt):
    return f'''<section class="band vend"><div class="wrap"><span class="kick rv">{t('Ce que je retiens', 'What I take away')}</span><p class="vquote rv">{t(*q)} <em>{t(*em)}</em></p>
  <div class="ctas left rv"><a class="btn dark" href="../#contact">{t('Me contacter', 'Contact me')} ↗</a><a class="btn line" href="../#work">{t('Tous les projets', 'All projects')}</a></div></div></section>
<a class="next" href="{nxt[0]}.html"><span>{t('Projet suivant', 'Next project')} · {nxt[1]}</span><b>{t(*nxt[2])}</b><i aria-hidden="true">→</i></a>'''
METH = [(('Comprendre le brief', 'Understand the brief'), ('Ce que le client demande, et ce dont il a besoin.', 'What the client asks for, and what they need.'), ('Reformulation du besoin, objectifs, contraintes', 'Reframed need, goals, constraints')),
        (('Diagnostiquer', 'Diagnose'), ('Séparer la cause du symptôme, données à l\'appui.', 'Separate cause from symptom, with data.'), ('Diagnostic et hypothèses', 'Diagnosis and hypotheses')),
        (('Analyser le marché', 'Analyse the market'), ('Consommateurs, concurrents, usages.', 'Consumers, competitors, uses.'), ('Benchmark et enseignements clés', 'Benchmark and key insights')),
        (('Recommander', 'Recommend'), ('Choisir, et dire à quoi on renonce.', 'Choose, and say what we give up.'), ('Recommandation argumentée', 'Reasoned recommendation')),
        (('Planifier', 'Plan'), ('Qui fait quoi, quand, avec quels risques.', 'Who does what, when, with which risks.'), ('Planning, rôles, points de validation', 'Schedule, roles, approval points')),
        (('Coordonner', 'Coordinate'), ('Faire avancer marketing, création et technique ensemble.', 'Move marketing, creative and tech forward together.'), ("Suivi d'avancement et arbitrages", 'Progress tracking and trade-offs')),
        (('Mesurer', 'Measure'), ('Comparer au point de départ, puis ajuster.', 'Compare with the starting point, then adjust.'), ('Reporting et prochaines actions', 'Reporting and next actions'))]
def u_hero():
    ph = ''.join(f'<a href="#{m["id"]}" class="g{i}">{img("../", n, "", True, lazy=False).replace("<img ", f"<img style={chr(34)}object-position:{m["pos"]}{chr(34)} ")}<span>{t(*m["sec"])}</span></a>' for i, (m, n) in enumerate([(MIS[0], 'primor'), (MIS[2], 'salomon-trail'), (MIS[1], 'typology'), (MIS[4], 'maisons-du-monde'), (MIS[3], 'blue-bottle')]))
    return f'''<section class="x-uhero"><div class="wrap"><a class="back" href="../#work">← {t('Tous les projets', 'All projects')}</a>
  <div class="cmeta"><img src="../{A}/logos/unitech.webp" alt="Unitech" class="blogo"><span>{t('Chef de Projet Data Marketing', 'Data Marketing Project Manager')} · {t('Oct. 2025 → sept. 2026', 'Oct. 2025 → Sept. 2026')} · Paris</span></div>
  <h1>{t('Du brief au lancement :', 'From brief to launch:')} <em>{t('dans les coulisses du conseil marketing et digital.', 'inside marketing and digital consulting.')}</em></h1>
  <p class="sub">{t("Un cabinet qui réunit marketing et technologie. Des secteurs différents, une même question : quel problème business faut-il vraiment résoudre ?", 'A consultancy where marketing meets technology. Different sectors, one question: which business problem really needs solving?')}</p>
  <div class="x-mos">{ph}</div>
  <p class="vnote x-hon">{t("Comment lire cette page : Prodentex est une mission réalisée. Les cinq autres cas appliquent ma démarche à des problématiques de marques connues ; ils sont illustratifs et ne sont pas présentés comme des références clients. Photos : illustrations éditoriales.", 'How to read this page: Prodentex is a completed assignment. The other five cases apply my approach to challenges faced by well-known brands; they are illustrative and are not presented as client references. Photos: editorial illustrations.')}</p></div></section>'''
def u_method():
    li = ''.join(f'<li><button type="button" aria-pressed="{"true" if not i else "false"}"><i>{i+1}</i><b>{t(*a)}</b></button></li>' for i, (a, b, c) in enumerate(METH))
    return f'''<section class="dark band x-meth" id="methode"><div class="wrap"><div class="head rv"><span class="kick">{t('Méthode', 'Method')}</span><h2>{t('Sept étapes,', 'Seven steps,')}<br><em>{t('du brief à la mesure.', 'from brief to measurement.')}</em></h2></div>
  <div class="x-m rv" id="umeth"><ol>{li}</ol><div class="x-mp" aria-live="polite"><p data-f="b"></p><div><small>{t('Ce qui en sort', 'What comes out')}</small><b data-f="c"></b></div></div></div></div></section>'''
def mission(i, bg, demo, after=''):
    m = MIS[i]; ok = CONFIRMED[m['id']]
    return f'''<section class="vch {bg}" id="{m['id']}"><div class="wrap">
  <header class="vhead rv"><div class="x-mh">{lg('../', m['logo'], m['brand']) if m['logo'] else f'<b class="x-wm">{m["brand"]}</b>'}<span>{t(*m['sec'])}</span>{status(m)}</div><h2>{t(*m['h'])}</h2></header>
  <div class="vbrief rv"><div><h3>{t('Le problème', 'The problem')}</h3><p>{t(*m['pb'])}</p></div><div><h3>{t("L'idée clé", 'The key insight')}</h3><p>{t(*m['ins'])}</p></div></div>
  {demo}
  <div class="x-3 rv"><div><h3>{t('Ma contribution', 'My contribution') if ok else t('Démarche', 'Approach')}</h3><p>{t(*m['me'])}</p><details><summary>{t('Voir les actions', 'See the actions')}</summary>{ul(m['act'])}</details></div>
    <div><h3>{t('Livrables', 'Deliverables')}</h3>{ul(m['dl'])}</div>
    <div><h3>{t('Périmètre', 'Scope') if ok else t("Ce que l'on mesure", 'What we measure')}</h3><p>{t(*m['kpi'])}</p><p class="x-tl">{tools(m['tl'])}</p></div></div>{after}
</div></section>'''
def rng(id, lab, mn, mx, st, v): return f'<label class="x-r"><span>{t(*lab)}</span><output data-o="{id}"></output><input type="range" data-r="{id}" min="{mn}" max="{mx}" step="{st}" value="{v}"></label>'
def d_primor():
    return f'''<div class="x-d x-sim rv" id="sim"><figure>{img('../', 'primor', attr('Deux flacons de soin The Ordinary, illustration éditoriale', 'Two The Ordinary skincare bottles, editorial illustration'), True)}</figure>
  <div class="x-sim-c">{tag('Simulateur, données illustratives', 'Simulator, illustrative data')}<div class="vseg" role="group" aria-label="{attr('Contenu du panier', 'Basket content')}">{btns([t('1 produit', '1 product'), t('Duo, −10 %', 'Duo, −10%'), t('Routine, −15 %', 'Routine, −15%')])}</div>
    {rng('b', ('Budget publicitaire', 'Advertising budget'), 1000, 50000, 1000, 10000)}{rng('p', ('Prix du produit', 'Product price'), 8, 60, 1, 24)}{rng('c', ('Coût du produit', 'Product cost'), 2, 40, 1, 8)}{rng('a', ("Coût d'acquisition par commande", 'Acquisition cost per order'), 4, 40, 1, 14)}</div>
  <div class="x-sim-o" aria-live="polite"><small>{t('Marge après publicité, par commande', 'Margin after advertising, per order')}</small><b data-o="m"></b><p data-o="v"></p>
    <div class="x-stack" aria-hidden="true"><i class="k1"></i><i class="k2"></i><i class="k3"></i><i class="k4"></i></div><ul class="x-leg"><li class="k1">{t('Produits', 'Products')}</li><li class="k2">{t('Frais', 'Fees')}</li><li class="k3">{t('Publicité', 'Advertising')}</li><li class="k4">{t('Marge', 'Margin')}</li></ul>
    <dl><div><dt>{t('Panier moyen', 'Average order value')}</dt><dd data-o="aov"></dd></div><div><dt>{t('Commandes', 'Orders')}</dt><dd data-o="n"></dd></div><div><dt>ROAS</dt><dd data-o="roas"></dd></div><div><dt>{t('ROAS minimum pour être rentable', 'Break-even ROAS')}</dt><dd data-o="be"></dd></div><div><dt>{t('Résultat de la campagne', 'Campaign result')}</dt><dd data-o="t"></dd></div></dl></div>
  <p class="vnote">{t("Calcul : marge = panier − coût des produits − frais (6 € par commande) − coût d'acquisition. Commandes = budget ÷ coût d'acquisition. Hypothèses simplifiées, hors taxes ; ce ne sont pas des résultats de campagne.", 'Calculation: margin = basket − product cost − fees (€6 per order) − acquisition cost. Orders = budget ÷ acquisition cost. Simplified assumptions, excluding tax; these are not campaign results.')}</p></div>'''
Q2 = [dict(q=("Ma peau tiraille dès que je sors de la douche, c'est normal ?", 'My skin feels tight right after a shower, is that normal?'), kw=('crème hydratante', 'moisturiser'), i=("Comprendre une sensation avant de choisir un produit", 'Understand a sensation before choosing a product'), o=('Un guide « peau qui tiraille : les gestes simples »', 'A guide: “tight skin: simple habits”'), s=('Page pilier routine douceur, reliée aux textures', 'Gentle routine pillar page, linked to textures'), g=("Une réponse courte et sourcée en tête de page, facile à citer", 'A short, sourced answer at the top, easy to quote'), p=('Une crème riche, présentée par usage', 'A rich cream, presented by use'), c=('Quiz peau en 4 questions, puis routine', '4-question skin quiz, then a routine')),
      dict(q=("Je mets quoi en premier, le sérum ou la crème ?", 'What goes first, serum or cream?'), kw=('sérum visage', 'face serum'), i=("Savoir utiliser ce que l'on possède déjà", 'Know how to use what they already own'), o=("Un tutoriel sur l'ordre d'application", 'A tutorial on the order of application'), s=('Contenu « comment faire », avec étapes balisées', '“How to” content, with marked-up steps'), g=('Une liste numérotée claire, sans ambiguïté', 'A clear, unambiguous numbered list'), p=('Le produit qui manque à la routine', 'The product missing from the routine'), c=('Lot « routine complète » depuis le tutoriel', '“Full routine” bundle from the tutorial')),
      dict(q=("Pourquoi mon maquillage tourne à midi ?", 'Why does my make-up slide by noon?'), kw=('base matifiante', 'mattifying primer'), i=("Résoudre une gêne du quotidien", 'Solve an everyday annoyance'), o=('Un article sur la préparation de la peau', 'An article on skin preparation'), s=('Lien entre conseils maquillage et soins légers', 'Link between make-up tips and light skincare'), g=('Causes possibles et gestes, sans promesse', 'Possible causes and habits, no promises'), p=('Un soin léger avant le maquillage', 'A light product before make-up'), c=('Échantillon proposé avec la première commande', 'Sample offered with the first order')),
      dict(q=("C'est quoi la différence entre tous vos sérums ?", 'What is the difference between all your serums?'), kw=('meilleur sérum', 'best serum'), i=('Comparer avant de décider', 'Compare before deciding'), o=('Un comparateur par besoin, pas par ingrédient', 'A comparison by need, not by ingredient'), s=('Page comparaison reliée aux fiches produits', 'Comparison page linked to product pages'), g=('Un tableau structuré, lisible par une IA', 'A structured table an AI can read'), p=('Deux options maximum, avec la raison du choix', 'Two options at most, with the reason why'), c=('Ajout au panier depuis le comparateur', 'Add to cart from the comparison'))]
def d_typo():
    st = [('Intention', 'Intent', 'i'), ('Contenu', 'Content', 'o'), ('Architecture SEO', 'SEO architecture', 's'), ('Lecture par les IA', 'AI readability', 'g'), ('Produit', 'Product', 'p'), ('Conversion', 'Conversion', 'c')]
    return f'''<div class="x-d x-typo rv" id="typo"><figure>{img('../', 'typology', attr('Flacons Typology en verre ambré', 'Amber glass Typology bottles'), True)}</figure>
  <div class="x-ty"><div class="x-ty-h">{tag('Questions fictives', 'Fictional questions')}</div><div class="x-qs" role="group" aria-label="{attr('Question client', 'Customer question')}">{btns([f'«\u00a0{t(*q["q"])}\u00a0»' if V.LANG == 'fr' else f'“{t(*q["q"])}”' for q in Q2])}</div>
  <div class="x-cmp"><div><small>{t('Approche mots-clés', 'Keyword approach')}</small><b data-f="kw"></b><span>{t('Une requête, beaucoup de concurrence, peu de contexte.', 'One query, heavy competition, little context.')}</span></div><div class="on"><small>{t('Approche consommateur', 'Consumer approach')}</small><b data-f="i"></b><span>{t('Une situation, une réponse utile, un produit logique.', 'A situation, a useful answer, a logical product.')}</span></div></div>
  <ol class="x-chain">{''.join(f'<li><small>{t(a, b)}</small><b data-f="{k}"></b></li>' for a, b, k in st)}</ol></div>
  <p class="vnote">{t("Une bonne structure aide à être compris ; elle ne garantit ni une position dans Google, ni une citation par une IA.", 'Good structure helps you be understood; it guarantees neither a Google ranking nor an AI citation.')}</p></div>'''
AUD = [dict(n=('Performance Trail', 'Trail performance'), m=('Aller plus loin, en confiance sur terrain technique', 'Go further, with confidence on technical ground'), b=("Compare l'accroche, le poids, le dénivelé. Achète avant une course.", 'Compares grip, weight, elevation. Buys ahead of a race.'), c=('Prépare une sortie longue ce week-end', 'Preparing a long run this weekend'), p=('Chaussure de trail et gilet d\'hydratation', 'Trail shoe and hydration vest'), d=('Effort, relief, lumière naturelle', 'Effort, terrain, natural light'), s=('Prêt pour le prochain dénivelé.', 'Ready for the next climb.'), r=("Rappel d'usure après plusieurs mois d'usage", 'Wear reminder after several months of use')),
       dict(n=('Sportstyle Urbain', 'Urban sportstyle'), m=('Une silhouette, une référence culturelle', 'A silhouette, a cultural reference'), b=('Suit les sorties et les coloris. Achète vite, revient souvent.', 'Follows drops and colourways. Buys fast, comes back often.'), c=('Rentre du travail sous la pluie, en métro', 'Commuting home in the rain'), p=('Modèle iconique en coloris du moment', 'Iconic model in a current colourway'), d=('Ville, matière, cadrage serré', 'City, texture, tight framing'), s=('Née en montagne. Adoptée par la ville.', 'Born in the mountains. Adopted by the city.'), r=('Accès en avant-première aux nouveaux coloris', 'Early access to new colourways'))]
def d_salomon():
    f = [('m', 'Motivation', 'Motivation'), ('b', "Comportement d'achat", 'Purchase behaviour'), ('c', 'Contexte', 'Context'), ('p', 'Recommandation', 'Recommendation'), ('d', 'Direction créative', 'Creative direction'), ('r', 'Scénario CRM', 'CRM scenario')]
    return f'''<div class="x-d x-sal rv" id="sal"><div class="x-sp" style="--p:62%">{img('../', 'salomon-urban', attr('Chaussures Salomon sur des marches de métro sous la pluie', 'Salomon shoes on metro steps in the rain'))}<div class="x-sp-a">{img('../', 'salomon-trail', attr('Traileuse en montagne au lever du jour', 'Trail runner in the mountains at dawn'))}</div>
    <p class="x-slog" data-f="s"></p><span class="x-hnd" aria-hidden="true"><i>↔</i></span><input type="range" min="0" max="100" value="62" aria-label="{attr('Comparer trail et ville', 'Compare trail and city')}"></div>
  <div class="x-sal-b"><div class="vseg" role="group" aria-label="Audience">{btns([t(*a['n']) for a in AUD])}</div>{tag('Profils illustratifs', 'Illustrative profiles')}</div>
  <dl class="x-sal-d" aria-live="polite">{''.join(f'<div><dt>{t(a, b)}</dt><dd data-f="{k}"></dd></div>' for k, a, b in f)}</dl></div>'''
BB = [dict(n=('Jour 1', 'Day 1'), l=('Abonnement', 'Subscription'), x=("Camille s'abonne : un paquet par mois. Message d'accueil, avec la date du prochain envoi.", 'Camille subscribes: one bag a month. Welcome message, with the next delivery date.'), k=100),
      dict(n=('Jour 15', 'Day 15'), l=('Éducation produit', 'Product education'), x=("Une recette d'extraction adaptée à son matériel. L'objectif : que le café soit bu, pas rangé.", 'A brewing recipe suited to their equipment. The goal: coffee that gets drunk, not stored.'), k=78),
      dict(n=('Jour 30', 'Day 30'), l=('Point conso', 'Check-in'), x=("Une seule question : « Où en est votre paquet ? » Camille répond qu'il est encore plus qu'à moitié plein.", 'One question: “How is your bag doing?” Camille answers that it is still more than half full.'), k=58),
      dict(n=('Jours 38 à 50', 'Days 38 to 50'), l=('Période de risque', 'Risk window'), x=("Le deuxième paquet approche alors que le premier n'est pas terminé. C'est là que l'on résilie.", 'The second bag is coming while the first is not finished. This is when people cancel.'), k=46),
      dict(n=("Avant l'envoi", 'Before shipping'), l=('Le choix', 'The choice'), x=("Un message part avant le colis. À vous de choisir ce que fait Camille.", 'A message goes out before the parcel. You choose what Camille does.'), k=42),
      dict(n=('Jour 90', 'Day 90'), l=('Bilan', 'Review'), x=('', ''), k=0)]
BC = [(('Continuer', 'Continue'), ("Rien ne change : les paquets s'accumulent. Le risque de résiliation reste élevé.", 'Nothing changes: bags pile up. The risk of cancellation stays high.'), 96, ('Risque élevé', 'High risk')), (('Mettre en pause', 'Pause'), ("Une livraison décalée, un stock terminé, et Camille reprend quand le café manque.", 'One delivery postponed, stock finished, and Camille resumes when coffee runs out.'), 34, ('Relation préservée', 'Relationship kept')),
      (('Changer de café', 'Change coffee'), ("La variété relance l'envie, mais le stock reste un peu haut : à surveiller.", 'Variety renews interest, but stock is still a little high: one to watch.'), 62, ('À surveiller', 'To watch')), (('Ajuster la fréquence', 'Adjust frequency'), ("Un paquet toutes les six semaines : le rythme colle enfin à la consommation réelle.", 'One bag every six weeks: the pace finally matches real consumption.'), 40, ('Rythme adapté', 'Right pace'))]
def d_bb():
    return f'''<div class="x-d x-bb rv" id="bb"><figure>{img('../', 'blue-bottle', attr('Paquets de café Blue Bottle et préparation en filtre', 'Blue Bottle coffee bags and pour-over brewing'))}</figure>
  <div class="x-bb-b"><ol class="x-bl">{''.join(f'<li><button type="button" aria-pressed="false"><i></i><b>{t(*b["n"])}</b><span>{t(*b["l"])}</span></button></li>' for b in BB)}</ol>
  <div class="x-bb-c"><div aria-live="polite">{tag('Abonnée fictive', 'Fictional subscriber')}<p data-f="x"></p><div class="x-ch" role="group" aria-label="{attr('Choix de Camille', "Camille's choice")}">{btns([t(*c[0]) for c in BC], 1)}</div></div>
    <div class="x-bag" aria-hidden="true"><svg viewBox="0 0 120 170"><path d="M14 22h92l8 140H6z"/><clipPath id="bagc"><path d="M14 22h92l8 140H6z"/></clipPath><rect class="lv" x="0" y="0" width="120" height="170" clip-path="url(#bagc)"/><path class="tp" d="M14 22l6-14h80l6 14z"/></svg></div><p class="x-bag-t"><small>{t('Café restant à la maison', 'Coffee left at home')}</small><b data-f="k"></b><span data-f="r"></span></p></div></div></div>'''
HOT = [(41, 55, ('Canapé trois places', 'Three-seat sofa'), ('L 230 × P 98 × H 74 cm', 'W 230 × D 98 × H 74 cm'), ('Exposé dans 3 magasins proches', 'On display in 3 stores nearby'), ('Livré à l\'étage, sous 3 semaines', 'Delivered to your floor within 3 weeks'), ('Table basse, tapis tressé', 'Coffee table, woven rug')), (55, 69, ('Table basse', 'Coffee table'), ('L 120 × P 70 × H 36 cm', 'W 120 × D 70 × H 36 cm'), ('En stock, retrait demain', 'In stock, collect tomorrow'), ('Livraison en 5 jours', 'Delivery in 5 days'), ('Vase, coupe en pierre', 'Vase, stone bowl')), (88, 62, ('Fauteuil', 'Armchair'), ('L 74 × P 80 × H 72 cm', 'W 74 × D 80 × H 72 cm'), ('Exposé dans 1 magasin', 'On display in 1 store'), ('Livraison en 10 jours', 'Delivery in 10 days'), ('Lampe à poser, plaid', 'Table lamp, throw')), (56, 13, ('Suspension en papier', 'Paper pendant light'), ('Ø 60 cm, câble réglable', 'Ø 60 cm, adjustable cable'), ('En stock partout', 'In stock everywhere'), ('Livraison en 3 jours', 'Delivery in 3 days'), ('Ampoule, applique assortie', 'Bulb, matching wall light'))]
RICE = [(('« Est-ce que ça rentre chez moi ? »', '“Will it fit in my home?”'), ('Comparateur de dimensions', 'Dimension comparison'), 8, 3, 90, 4), (('« Quand serai-je livré ? »', '“When will I get it?”'), ('Estimation du délai', 'Delivery estimate'), 9, 2, 80, 3), (("« Je peux l'essayer ? »", '“Can I try it?”'), ('Disponibilité en magasin', 'Store availability'), 6, 3, 60, 5), (('« Avec quoi ça va ? »', '“What goes with it?”'), ('Produits complémentaires', 'Complementary products'), 7, 1, 70, 2)]
def d_mdm():
    F = [('d', 'Dimensions', 'Dimensions'), ('s', 'En magasin', 'In store'), ('l', 'Livraison', 'Delivery'), ('c', 'Va bien avec', 'Goes well with')]
    return f'''<div class="x-d x-mdm rv" id="mdm"><div class="x-room"><div class="x-ri">{img('../', 'maisons-du-monde', attr('Salon haussmannien avec canapé, table basse et fauteuil', 'Parisian living room with sofa, coffee table and armchair'))}{''.join(f'<button type="button" class="x-hot" style="left:{x}%;top:{y}%" aria-pressed="{"true" if not i else "false"}" aria-label="{attr(*n)}"><i></i></button>' for i, (x, y, n, *_ ) in enumerate(HOT))}</div>
    <div class="x-pp" aria-live="polite">{tag('Fiche illustrative', 'Illustrative product card')}<h4 data-f="n"></h4><dl>{''.join(f'<div><dt>{t(a, b)}</dt><dd data-f="{k}"></dd></div>' for k, a, b in F)}</dl><button type="button" class="btn dark sm" data-rdv>{t('Rendez-vous showroom', 'Showroom appointment')}</button><p class="x-ok" hidden>{t('Rendez-vous noté pour samedi, 11 h (démonstration).', 'Appointment noted for Saturday, 11 am (demonstration).')}</p></div></div>
  <div class="x-rice"><div><h3>{t('Quel frein traiter en premier ?', 'Which barrier comes first?')}</h3><p>{t("Changez l'effort estimé : la priorité se recalcule. Score = portée × impact × confiance ÷ effort.", 'Change the estimated effort: priority is recalculated. Score = reach × impact × confidence ÷ effort.')}</p></div><ol>{''.join(f'<li data-i="{i}"><b class="rk"></b><div><small>{t(*q)}</small><b>{t(*n)}</b></div><label><span>{t("Effort", "Effort")} <output></output></span><input type="range" min="1" max="8" value="{e}" aria-label="{attr("Effort : " + n[0], "Effort: " + n[1])}"></label><strong></strong></li>' for i, (q, n, a, b, c, e) in enumerate(RICE))}</ol></div>
  <p class="vnote">{t('Prix, stocks, délais et scores reconstitués pour la démonstration.', 'Stock, delivery times and scores reconstructed for the demonstration.')}</p></div>'''
PR = [(('Réception', 'Reception'), ('Bon papier, ressaisi à la main', 'Paper form, typed in again'), ('Commande enregistrée une seule fois', 'Order entered once')), (('Production', 'Production'), ("L'avancement se demande à l'atelier", 'Progress means asking the workshop'), ('Chaque étape est visible par tous', 'Every step is visible to all')), (('Contrôle qualité', 'Quality control'), ('Retours notés à part', 'Issues noted separately'), ('Contrôle rattaché à la commande', 'Check attached to the order')), (('Expédition', 'Shipping'), ('Étiquettes créées transporteur par transporteur', 'Labels created carrier by carrier'), ('DHL et Chronopost connectés', 'DHL and Chronopost connected')), (('Suivi de livraison', 'Delivery tracking'), ('Le client appelle pour savoir', 'The customer calls to find out'), ('Le client suit son colis', 'The customer tracks the parcel'))]
def d_pro():
    return f'''<div class="x-d x-pro rv" id="pro"><div class="x-pro-h"><div class="x-big"><b>300+</b><span>{t('clients servis', 'customers served')}</span></div><div class="x-big"><b>180+</b><span>{t('cas par jour', 'cases a day')}</span></div><div class="x-big"><b>3</b><span>{t("mois d'immersion", 'months of immersion')}</span></div>
    <div class="vseg" role="group" aria-label="{attr('Avant ou après', 'Before or after')}">{btns([t('Avant', 'Before'), t('Après', 'After')])}</div></div>
  <ol class="x-pf">{''.join(f'<li><button type="button" aria-pressed="false"><i></i><b>{t(*a)}</b><span class="av0">{t(*b)}</span><span class="ap0">{t(*c)}</span></button></li>' for a, b, c in PR)}</ol>
  <div class="x-ord"><div><small>{t('Commande fictive', 'Fictional order')}</small><b>CMD-0427</b></div><p data-f="x" aria-live="polite"></p><div class="x-car">{lg('../', 'dhl', 'DHL')}{lg('../', 'chronopost', 'Chronopost')}</div></div>
  <p class="vnote">{t("Reconstitution du parcours, sans donnée client ni patient. Les chiffres décrivent le périmètre de l'activité, pas un gain obtenu.", 'Reconstructed flow, with no customer or patient data. Figures describe the scope of the business, not a gain achieved.')}</p></div>'''
def u_data():
    d = lambda l, ks: [{k: raw(*x[k]) if isinstance(x[k], tuple) else x[k] for k in ks} for x in l]
    return json.dumps(dict(lang=V.LANG, meth=[dict(b=raw(*b), c=raw(*c)) for a, b, c in METH], typo=[dict(kw=('«\u00a0%s\u00a0»' if V.LANG == 'fr' else '“%s”') % raw(*q['kw']), **{k: raw(*q[k]) for k in 'iosgpc'}) for q in Q2],
      sal=d(AUD, 'mbcpdsr'), bb=[dict(x=raw(*b['x']), k=b['k']) for b in BB], bc=[dict(x=raw(*c[1]), k=c[2], r=raw(*c[3])) for c in BC], hot=[dict(n=raw(*h[2]), d=raw(*h[3]), s=raw(*h[4]), l=raw(*h[5]), c=raw(*h[6])) for h in HOT], rice=[r[2:6] for r in RICE],
      sim=dict(ok=raw("L'achat couvre la publicité : la campagne gagne de l'argent.", 'The purchase covers the advertising: the campaign makes money.'), ko=raw('Chaque commande fait perdre de l\'argent. Essayez un lot.', 'Every order loses money. Try a bundle.')),
      pro=[raw("Pour connaître l'état de la commande, il faut interrompre l'atelier.", 'To know the order status, someone has to interrupt the workshop.'), raw("L'état de la commande est visible à chaque étape, sans appel.", 'Order status is visible at every step, with no phone call.')]), ensure_ascii=False).replace('</', '<\\/')
def page_unitech(nxt):
    b = u_hero() + u_method() + mission(0, '', d_primor()) + mission(1, 'soft', d_typo()) + mission(2, 'dark', d_salomon()) + mission(3, '', d_bb()) + mission(4, 'soft', d_mdm()) + mission(5, '', d_pro())
    b += outro(("Comprendre un problème client,", 'Understanding a client problem,'), ("puis le traduire en projets marketing, data et digitaux.", 'then turning it into marketing, data and digital projects.'), nxt)
    return shell('../', 'p-uni', b, rail([(m['id'], (m['short'][0], m['short'][1])) for m in MIS]), u_data())
