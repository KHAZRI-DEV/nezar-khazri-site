"""Vuarnet experience: homepage block + full case study, FR and EN from the same source."""
import json, html, os
HERE = os.path.dirname(os.path.abspath(__file__))
MAP = json.load(open(f'{HERE}/vu_map.json'))
A = 'assets'
SLUG = 'vuarnet-reduction-retours-produit'
LANG = 'fr'
import re
def nb(s): return re.sub(r' (?=[:;?!%€»])', '\u00a0', s).replace('« ', '«\u00a0') if LANG == 'fr' else s
def t(fr, en): return html.escape(nb(fr) if LANG == 'fr' else en, quote=False)
def raw(fr, en): return nb(fr) if LANG == 'fr' else en
def attr(fr, en): return html.escape(fr if LANG == 'fr' else en, quote=True)
def ul(items, cls=''): return f'<ul class="{cls}">' + ''.join(f'<li>{t(*i)}</li>' for i in items) + '</ul>'
ICON = {k: f'tools/{k}' for k in ('shopify', 'n8n', 'ga', 'hotjar', 'meta', 'tiktok', 'claude', 'slack', 'trustpilot', 'reddit', 'weatherapi')}
ICON['klaviyo'] = 'logos/klaviyo'
NAME = dict(shopify='Shopify', n8n='n8n', ga='Google Analytics', hotjar='Hotjar', meta='Meta', tiktok='TikTok', claude='Claude', slack='Slack', trustpilot='Trustpilot', reddit='Reddit', weatherapi='WeatherAPI', klaviyo='Klaviyo')
def ico(k, alt=''): return f'<img src="../{A}/{ICON[k]}.webp" alt="{alt}" class="i-{k}" loading="lazy">'
def wm(k): return f'<img src="../{A}/logos/{k}.webp" alt="{NAME[k]}" class="i-{k}" loading="lazy">'
def chip(k):
    if k in ('klaviyo', 'slack', 'trustpilot', 'reddit', 'weatherapi', 'claude'): return f'<span class="tchip wm">{wm(k)}</span>'
    if k in NAME: return f'<span class="tchip">{ico(k)}{NAME[k]}</span>'
    return f'<span class="tchip tx">{k}</span>'
def stage3d(cls, name, label, poster='eyewear-grey', extra=''):
    return f'<div class="v3d {cls}" data-3d="{name}"><img class="v3d-fb" src="../{A}/img/{poster}.webp" alt="" loading="lazy"><canvas role="img" aria-label="{label}"></canvas>{extra}</div>'

CH = [  # id, FR verb, EN verb, FR label, EN label
 ('attirer', 'Attirer', 'Attract', 'Acquisition digitale et Paid Social', 'Digital acquisition and paid social'),
 ('personnaliser', 'Personnaliser', 'Personalise', 'Merchandising contextuel et recommandations produits', 'Contextual merchandising and product recommendations'),
 ('convertir', 'Convertir', 'Convert', 'Optimisation des fiches produits et A/B testing', 'Product page optimisation and A/B testing'),
 ('accompagner', 'Accompagner', 'Support', 'Gestion intelligente des commandes de lunettes correctrices', 'Smart handling of prescription eyewear orders'),
 ('fideliser', 'Fidéliser', 'Retain', 'CRM et marketing relationnel post-achat', 'CRM and post-purchase relationship marketing'),
 ('developper', 'Développer', 'Grow', 'Clienteling VIP et expérience omnicanale', 'VIP clienteling and omnichannel experience'),
 ('comprendre', 'Comprendre', 'Understand', 'Intelligence consommateur et analyse des avis', 'Consumer intelligence and review analysis')]

def chapter(n, bg, title, em, sub, pb, mine, det, demo, value, tools, note=None):
    c = CH[n - 1]
    return f'''<section class="vch {bg}" id="{c[0]}" data-ch="{n}"><div class="wrap">
  <header class="vhead rv"><span class="kick">0{n} · {t(c[1], c[2])}</span><h2>{t(*title)}<br><em>{t(*em)}</em></h2><p class="vsub">{t(*sub)}</p></header>
  <div class="vbrief rv"><div><h3>{t('Le problème', 'The problem')}</h3>{''.join(f'<p>{t(*p)}</p>' for p in pb)}</div>
    <div><h3>{t('Ma contribution', 'My contribution')}</h3>{''.join(f'<p>{t(*p)}</p>' for p in mine)}
      <details><summary>{t(*det[0])}</summary>{ul(det[1])}</details></div></div>
  {demo}
  <div class="vval rv"><div><h3>{t('Ce que ça apporte', 'What it brings')}</h3>{ul(value)}</div><div class="vtools"><h3>{t('Technologies', 'Technologies')}</h3><p>{''.join(chip(x) for x in tools)}</p></div></div>
  {f'<p class="vnote">{t(*note)}</p>' if note else ''}
</div></section>'''

RECON = ('Reconstitution interactive', 'Interactive reconstruction')
def tag(fr=None, en=None): return f'<span class="vtag">{t(fr, en) if fr else t(*RECON)}</span>'

# ---------- homepage ----------
def home():
    return f'''<article class="feat vu-home rv" id="vuarnet">
    <div class="ftext"><img src="{A}/logos/vuarnet_black.webp" alt="Vuarnet" class="blogo"><span class="cat">{t('Chef de Projet Marketing et E-commerce', 'Marketing & E-commerce Project Manager')} · 2024–2025</span>
      <h3>{t("De l'acquisition à la fidélisation : repenser l'expérience e-commerce chez Vuarnet.", 'From acquisition to retention: rethinking the e-commerce experience at Vuarnet.')}</h3>
      <p>{t("J'ai piloté des projets marketing et e-commerce couvrant l'acquisition digitale, le merchandising, l'optimisation du parcours d'achat et la fidélisation client. Analyse des comportements, expérimentation, personnalisation et IA, au service de l'expérience client et de la performance commerciale du site.", 'I ran marketing and e-commerce projects covering digital acquisition, merchandising, purchase journey optimisation and customer retention. Behaviour analysis, experimentation, personalisation and AI, serving customer experience and the commercial performance of the site.')}</p>
      {ul([("Optimisation du parcours d'achat et du merchandising digital", 'Purchase journey and digital merchandising optimisation'), ('Acquisition digitale et mesure des performances publicitaires', 'Digital acquisition and advertising performance measurement'), ('Personnalisation des campagnes CRM et fidélisation', 'CRM campaign personalisation and retention'), ('Exploitation des données clients et intelligence artificielle', 'Customer data and artificial intelligence')], 'vh-list')}
      <a class="btn dark" href="cas/{SLUG}.html">{t("Lire l'étude de cas →", 'Read the case study →')}</a></div>
    <div class="fvis vh-vis"><div class="v3d" data-3d="home"><img class="v3d-fb" src="{A}/img/eyewear-grey.webp" alt="" loading="lazy"><canvas role="img" aria-label="{attr('Lunettes en 3D, modèle illustratif. Faites glisser pour tourner.', '3D eyewear, illustrative model. Drag to rotate.')}"></canvas></div>
      <div class="vh-res" data-morph><b class="vh-big">{raw('−76,7 %', '−76.7%')}</b><span>{t('de retours sur un modèle de lunettes, après optimisation de la fiche produit et A/B test', 'returns on one eyewear model, after product page optimisation and an A/B test')}</span>
        <div class="vh-bar"><i class="was"></i><i class="now"></i></div><div class="vh-rate"><span>{t('Taux de retour', 'Return rate')}</span><strong data-from="22.7" data-to="5.3">{raw('5,3 %', '5.3%')}</strong><small>{raw('contre 22,7 % avant', 'vs 22.7% before')}</small></div></div></div>
  </article>'''

# ---------- hero ----------
SCOPE = [('Marketing digital', 'Digital marketing', 1), ('Acquisition et Paid Social', 'Acquisition and paid social', 1), ('E-commerce et merchandising', 'E-commerce and merchandising', 2), ('Optimisation de la conversion', 'Conversion optimisation', 3), ('Expérience client', 'Customer experience', 4), ('CRM et fidélisation', 'CRM and retention', 5), ('Intelligence artificielle', 'Artificial intelligence', 7), ('Automatisation des processus', 'Process automation', 0)]
def hero():
    sc = ''.join(f'<a href="#{CH[n-1][0] if n else "ecosysteme"}" data-pose="{i}">{t(a, b)}</a>' for i, (a, b, n) in enumerate(SCOPE))
    return f'''<section class="vhero"><div class="wrap">
  <a class="back" href="../#work">← {t('Tous les projets', 'All projects')}</a>
  <div class="cmeta"><img src="../{A}/logos/vuarnet_black.webp" alt="Vuarnet" class="blogo"><span>{t('Chef de Projet Marketing et E-commerce', 'Marketing & E-commerce Project Manager')} · {t('Oct. 2024 → sept. 2025', 'Oct. 2024 → Sept. 2025')}</span></div>
  <h1>{t("De l'acquisition à la fidélisation :", 'From acquisition to retention:')} <em>{t("repenser l'expérience e-commerce chez Vuarnet.", 'rethinking the e-commerce experience at Vuarnet.')}</em></h1>
</div>
<div class="vstage">{stage3d('', 'hero', attr('Lunettes en 3D, modèle illustratif. Faites glisser ou utilisez les flèches pour tourner.', '3D eyewear, illustrative model. Drag or use the arrow keys to rotate.'))}
  <nav class="vscope" aria-label="{attr('Périmètre', 'Scope')}">{sc}</nav><a class="vstat" href="#impact"><b>{raw('−76,7 %', '−76.7%')}</b><span>{t('de retours sur un modèle, après A/B test', 'returns on one model, after an A/B test')}</span></a><span class="vhint">{t('Faites glisser pour tourner · modèle illustratif', 'Drag to rotate · illustrative model')}</span></div>
<div class="wrap vintro"><p class="lead">{t("Vuarnet est une maison française de lunetterie spécialisée dans les verres minéraux techniques, à la croisée du luxe, du sport et de la performance optique.", 'Vuarnet is a French eyewear house specialising in technical mineral lenses, where luxury, sport and optical performance meet.')}</p>
  <div><p>{t("Chef de Projet Marketing et E-commerce, j'ai travaillé sur chaque étape du parcours client, de l'acquisition digitale à la relation post-achat.", 'As Marketing & E-commerce Project Manager, I worked on every stage of the customer journey, from digital acquisition to the post-purchase relationship.')}</p>
  <p>{t("Mon approche : identifier les freins à l'achat, comprendre les attentes des consommateurs, puis transformer ces observations en actions marketing, commerciales et technologiques.", 'My approach: identify what holds back a purchase, understand what consumers expect, then turn those observations into marketing, commercial and technology actions.')}</p></div></div>
</section>'''

# ---------- impact ----------
def impact():
    return f'''<section class="dark band vimpact" id="impact"><div class="wrap">
  <div class="vimp-l rv"><span class="kick">{t('Résultat mesuré', 'Measured result')}</span>
    <h2 class="vbig"><span data-dec="76.7">{raw('−76,7 %', '−76.7%')}</span></h2>
    <p class="vimp-s">{t('Réduction relative du taux de retour sur le modèle étudié.', 'Relative reduction in the return rate on the model studied.')}</p>
    <p>{t("En analysant les motifs de retour, j'ai identifié un décalage entre les attentes des clients et les caractéristiques réelles des verres non teintés. L'optimisation de la fiche produit, validée par un test A/B, a nettement réduit les retours sur ce modèle.", 'By analysing return reasons, I identified a gap between what customers expected and what the untinted lenses actually were. Optimising the product page, checked with an A/B test, clearly reduced returns on this model.')}</p>
    <a class="more" href="#convertir">{t("Voir comment, chapitre 03 →", 'See how, chapter 03 →')}</a></div>
  <div class="vimp-r rv" id="vimpact">
    <div class="vseg" role="group" aria-label="{attr('Période', 'Period')}"><button type="button" data-s="0" aria-pressed="false">{t('Avant', 'Before')}</button><button type="button" data-s="1" aria-pressed="true">{t('Après', 'After')}</button></div>
    <canvas id="vdots" role="img" aria-label="{attr('1 000 points représentant le taux de retour : 227 colorés avant, 53 après.', '1,000 dots showing the return rate: 227 coloured before, 53 after.')}"></canvas>
    <div class="vbar2"><div><span>{t('Avant optimisation', 'Before optimisation')}</span><i style="--w:100%"></i><b>{raw('22,7 %', '22.7%')}</b></div><div class="on"><span>{t('Après optimisation', 'After optimisation')}</span><i style="--w:23.35%"></i><b>{raw('5,3 %', '5.3%')}</b></div></div>
    <p class="vnote">{t("Taux de retour ramené à 1 000 points pour la lisibilité : ce n'est pas un volume de commandes. Résultat propre au modèle étudié, pas à l'ensemble du catalogue.", 'Return rate shown on 1,000 dots for readability: this is not an order volume. The result applies to the model studied, not to the whole catalogue.')}</p>
  </div></div></section>'''

# ---------- journey ----------
JP = [('Du trafic payé qui ne se transforme pas toujours en achats.', 'Paid traffic that does not always turn into purchases.'), ('Une même communication pour des climats et des usages différents.', 'One message for very different climates and uses.'), ('Un modèle à 22,7 % de retours, faute d\'une information visible.', 'A model with a 22.7% return rate, for lack of visible information.'), ('Des ordonnances incomplètes qui ralentissent les commandes.', 'Incomplete prescriptions slowing orders down.'), ('Un produit durable, donc peu d\'occasions de revenir.', 'A long-lasting product, so few reasons to come back.'), ('Une connaissance client éclatée entre le site et la boutique.', 'Customer knowledge split between site and store.'), ('Des avis utiles, dispersés sur plusieurs plateformes.', 'Useful reviews, scattered over several platforms.')]
JM = [("Mesure des performances publicitaires et du tunnel d'achat.", 'Measuring advertising performance and the purchase funnel.'), ('Des recommandations déclenchées par la météo locale.', 'Recommendations triggered by local weather.'), ('Diagnostic, nouvelle fiche produit, test A/B.', 'Diagnosis, new product page, A/B test.'), ('Un parcours automatisé, avec validation humaine.', 'An automated flow, with human approval.'), ('Des scénarios CRM à 12 et 24 mois.', 'CRM scenarios at 12 and 24 months.'), ('Un brief client unique pour les conseillers.', 'A single customer brief for advisors.'), ("Des avis triés par l'IA, une alerte, une action.", 'Reviews sorted by AI, an alert, an action.')]
def journey():
    it = ''.join(f'<li><a href="#{c[0]}"><small>0{i+1}</small><b>{t(c[1], c[2])}</b><span>{t(c[3], c[4])}</span><p><i>{t(*JP[i])}</i> {t(*JM[i])}</p></a></li>' for i, c in enumerate(CH))
    return f'''<section class="band vjour" id="parcours"><div class="wrap"><div class="head rv"><span class="kick">{t('Parcours client', 'Customer journey')}</span><h2>{t('Une approche à 360°', 'A 360° approach')}<br><em>{t('du parcours client.', 'to the customer journey.')}</em></h2>
  <p>{t("Sept étapes, sept problèmes business. Ouvrez celle qui vous intéresse.", 'Seven stages, seven business problems. Open the one you care about.')}</p></div>
  <ol class="vjl rv">{it}</ol></div></section>'''

# ---------- 01 ----------
STEPS1 = [
 dict(n=('Impression', 'Impression'), a=("Le visiteur voit la publicité dans son fil.", 'The visitor sees the ad in their feed.'), ev=((('Aucun : mesuré par la plateforme', 'None: measured by the platform'),) * 2, ('Pas encore sur le site', 'Not on the site yet')), k=('Impressions · Reach', 'Impressions · Reach'), b=("La publicité touche-t-elle la bonne audience ?", 'Does the ad reach the right audience?')),
 dict(n=('Clic et landing page', 'Click and landing page'), a=("Il clique et arrive sur le site.", 'They click and land on the site.'), ev=(('PageView', 'Pageview'), 'page_view'), k=('CTR · CPC', 'CTR · CPC'), b=("La promesse de l'annonce se retrouve-t-elle sur la page ?", 'Does the page deliver what the ad promised?')),
 dict(n=('Fiche produit', 'Product page'), a=("Il consulte un modèle et ses verres.", 'They look at a model and its lenses.'), ev=(('ViewContent', 'ViewContent'), 'view_item'), k=('Vues produit', 'Product views'), b=("L'information aide-t-elle vraiment à choisir ?", 'Does the information really help them choose?')),
 dict(n=('Ajout au panier', 'Add to cart'), a=("Il ajoute la paire au panier.", 'They add the pair to the cart.'), ev=(('AddToCart', 'AddToCart'), 'add_to_cart'), k=("Taux d'ajout au panier", 'Add-to-cart rate'), b=("Qu'est-ce qui retient ceux qui n'ajoutent pas ?", 'What stops those who do not add?')),
 dict(n=('Paiement', 'Checkout'), a=("Il saisit ses informations de livraison.", 'They enter their shipping details.'), ev=(('InitiateCheckout', 'InitiateCheckout'), 'begin_checkout'), k=('Passage au paiement', 'Checkout initiation'), b=("À quel champ, à quelle étape abandonne-t-on ?", 'At which field, at which step do people leave?')),
 dict(n=('Achat', 'Purchase'), a=("La commande est enregistrée dans Shopify.", 'The order is recorded in Shopify.'), ev=(('Purchase', 'CompletePayment'), 'purchase'), k=('Taux de conversion · CPA · ROAS', 'Conversion rate · CPA · ROAS'), b=("Quelle campagne génère des achats, pas seulement des clics ?", 'Which campaign drives purchases, not just clicks?')),
]
def ch1():
    ph = f'''<div class="phone vph"><div class="notch"></div><div class="vscr" data-step="0">
      <div class="s0"><header><span class="av">V</span><div><b>vuarnet</b><small>{t('Sponsorisé', 'Sponsored')}</small></div></header><img src="../{A}/img/vuarnet.webp" alt="{attr('Visuel produit Vuarnet', 'Vuarnet product visual')}" loading="lazy"><footer><b>{t('Verres minéraux, faits pour la lumière.', 'Mineral lenses, made for the light.')}</b><span>{t('Découvrir', 'Discover')} →</span></footer></div>
      <div class="s1"><img class="lg" src="../{A}/logos/vuarnet_black.webp" alt="Vuarnet"><img src="../{A}/img/vuarnet.webp" alt="" loading="lazy"><b>{t('La sélection solaire', 'The sun selection')}</b><i></i><i></i></div>
      <div class="s2"><img class="lg" src="../{A}/logos/vuarnet_black.webp" alt=""><img class="gl" src="../{A}/img/eyewear-grey.webp" alt="" loading="lazy"><b>{t('Lunettes de soleil', 'Sunglasses')}</b><small>{t('Verres minéraux', 'Mineral lenses')}</small><i></i><i></i><u>{t('Ajouter au panier', 'Add to cart')}</u></div>
      <div class="s3"><b>{t('Votre panier', 'Your cart')} · 1</b><div class="it"><img src="../{A}/img/eyewear-grey.webp" alt="" loading="lazy"><span>{t('Lunettes de soleil', 'Sunglasses')}</span></div><u>{t('Commander', 'Check out')}</u></div>
      <div class="s4"><b>{t('Livraison', 'Shipping')}</b><i class="f"></i><i class="f"></i><i class="f"></i><b>{t('Paiement', 'Payment')}</b><i class="f"></i><u>{t('Payer', 'Pay')}</u></div>
      <div class="s5"><span class="ok">✓</span><b>{t('Commande confirmée', 'Order confirmed')}</b><small>{t('Merci pour votre achat.', 'Thank you for your purchase.')}</small></div></div></div>'''
    rail = ''.join(f'<li><button type="button" data-i="{i}"{" aria-current=step" if not i else ""}><i></i>{t(*s["n"])}</button></li>' for i, s in enumerate(STEPS1))
    demo = f'''<div class="vd1 rv" id="d1"><div class="d1-top">{tag()}<div class="vseg" role="group" aria-label="{attr('Canal publicitaire', 'Ad channel')}"><button type="button" data-p="0" aria-pressed="true">{ico('meta')}Meta</button><button type="button" data-p="1" aria-pressed="false">{ico('tiktok')}TikTok</button></div></div>
  <ol class="d1-rail">{rail}</ol>{ph}
  <div class="d1-info" aria-live="polite"><small>{t('Action du client', 'Customer action')}</small><h4 data-f="a"></h4>
    <dl><div><dt>{t('Événement pixel', 'Pixel event')}</dt><dd><code data-f="ev"></code></dd></div><div><dt>{t('Événement Analytics', 'Analytics event')}</dt><dd><code data-f="ga"></code></dd></div><div><dt>{t('Indicateur suivi', 'Metric tracked')}</dt><dd data-f="k"></dd></div></dl>
    <p class="q" data-f="b"></p>
    <div class="ctas left"><button type="button" class="btn dark sm" data-next>{t('Étape suivante →', 'Next step →')}</button><button type="button" class="btn line sm" data-re>{t('Rejouer', 'Replay')} ↺</button></div></div>
  <div class="d1-sys"><span data-y="ad"><b class="ad0">{ico('meta')}</b><b class="ad1">{ico('tiktok')}</b><em>{t('Publicité', 'Ad platform')}</em></span><i></i><span data-y="shop"><b>{ico('shopify')}</b><em>Shopify</em></span><i></i><span data-y="ga"><b>{ico('ga')}</b><em>Google Analytics</em></span></div></div>'''
    return chapter(1, '', ('De la publicité', 'From the ad'), ("à l'achat.", 'to the purchase.'), ('Comprendre et mesurer le parcours des visiteurs issus des campagnes digitales.', 'Understanding and measuring what visitors from digital campaigns do next.'),
      [("Une campagne peut générer du trafic sans générer d'achats. Il fallait comprendre ce que font les visiteurs après la publicité, et à quelle étape la conversion se perd.", 'A campaign can bring traffic without bringing purchases. We needed to understand what visitors do after the ad, and at which step conversion is lost.')],
      [("J'ai contribué à la mesure de l'acquisition : tracking publicitaire, analyse du parcours utilisateur et suivi des événements de conversion sur le site.", 'I contributed to acquisition measurement: ad tracking, user journey analysis and conversion event tracking on the site.')],
      (('Détail de mon intervention', 'What I did in detail'), [('Intégration du Meta Pixel et du TikTok Pixel', 'Meta Pixel and TikTok Pixel integration'), ('Suivi des événements de conversion', 'Conversion event tracking'), ("Analyse du comportement des visiteurs et du tunnel d'achat", 'Visitor behaviour and purchase funnel analysis'), ('Identification des points de friction', 'Identification of friction points'), ('Exploitation de Google Analytics et Hotjar', 'Use of Google Analytics and Hotjar'), ("Contribution aux recommandations d'optimisation marketing", 'Contribution to marketing optimisation recommendations')]),
      demo, [('Savoir quelle campagne mène à un achat', 'Knowing which campaign leads to a purchase'), ("Repérer l'étape où les visiteurs partent", 'Spotting the step where visitors leave'), ('Appuyer les choix marketing sur des faits', 'Basing marketing choices on facts')], ['meta', 'tiktok', 'ga', 'hotjar', 'shopify'],
      ("Démonstration locale : aucun événement publicitaire réel n'est envoyé.", 'Local demonstration: no real advertising event is sent.'))

# ---------- 02 ----------
CITY = [
 dict(id='chamonix', n=('Chamonix', 'Chamonix'), w=('Soleil et réflexion sur la neige', 'Sun and glare off the snow'), uv=8, tc=-2, p=('Skilynx', 'Skilynx'), l=('Verre minéral Skilynx', 'Skilynx mineral lens'), tint='brown', env='mountain', sky='snow', s=('La neige renvoie la lumière. Vos yeux le savent.', 'Snow throws light back. Your eyes know it.'), o=('Équiper les skieurs au moment où ils préparent leur sortie.', 'Equip skiers while they plan their day out.')),
 dict(id='nice', n=('Nice', 'Nice'), w=('Forte luminosité en bord de mer', 'Strong light by the sea'), uv=7, tc=24, p=('Blue Polarlynx', 'Blue Polarlynx'), l=('Verre minéral Blue Polarlynx', 'Blue Polarlynx mineral lens'), tint='blue', env='sea', sky='sea', s=("Grand soleil sur la baie : l'éblouissement en moins.", 'Bright sun on the bay, minus the glare.'), o=('Mettre en avant la bonne technologie de verre avant le week-end.', 'Highlight the right lens technology before the weekend.')),
 dict(id='paris', n=('Paris', 'Paris'), w=('Week-end ensoleillé', 'Sunny weekend'), uv=5, tc=19, p=('Sélection lifestyle et urbaine', 'Urban lifestyle selection'), l=('Verres minéraux', 'Mineral lenses'), tint='grey', env='city', sky='sun', s=('Terrasses au soleil ce week-end.', 'Terraces in the sun this weekend.'), o=("Parler style plutôt que technique, au moment où l'envie naît.", 'Talk style rather than specs, right when the mood strikes.')),
 dict(id='zermatt', n=('Zermatt', 'Zermatt'), w=('Activités en haute montagne', 'High mountain activities'), uv=9, tc=-5, p=('Collection Glacier', 'Glacier collection'), l=('Verres minéraux pour la montagne', 'Mineral lenses for the mountains'), tint='amber', env='glacier', sky='snow', s=('En altitude, la lumière change de catégorie.', 'At altitude, light is another matter.'), o=("Relier un usage exigeant à la collection emblématique.", 'Link a demanding use to the iconic collection.')),
 dict(id='milan', n=('Milan', 'Milan'), w=('Épisode de forte chaleur', 'Heatwave'), uv=8, tc=34, p=('Sélection estivale', 'Summer selection'), l=('Verres minéraux solaires', 'Mineral sun lenses'), tint='green', env='heat', sky='heat', s=("L'été s'installe. Vos lunettes aussi.", 'Summer is settling in. So are your sunglasses.'), o=('Activer la saison plus tôt, là où elle commence vraiment.', 'Start the season earlier, where it has really begun.')),
]
def ch2():
    lab = dict(paris=(0, -16, 'middle'), chamonix=(-12, 4, 'end'), zermatt=(6, -14, 'start'), milan=(13, 5, 'start'), nice=(0, 26, 'middle'))
    pins = ''.join(f'<g class="pin" data-c="{i}" transform="translate({MAP["c"][c["id"]][0]} {MAP["c"][c["id"]][1]})"><circle class="hal" r="15"/><circle r="6"/><circle class="hit" r="15"/><text x="{lab[c["id"]][0]}" y="{lab[c["id"]][1]}" text-anchor="{lab[c["id"]][2]}">{t(*c["n"])}</text></g>' for i, c in enumerate(CITY))
    tabs = ''.join(f'<button type="button" role="tab" aria-selected="{"true" if not i else "false"}" data-c="{i}">{t(*c["n"])}</button>' for i, c in enumerate(CITY))
    fl = [('weatherapi', 'WeatherAPI', 'WeatherAPI'), (None, 'Conditions', 'Conditions'), (None, 'Règles métier', 'Business rules'), ('n8n', 'n8n', 'n8n'), ('klaviyo', 'Segment', 'Segment'), (None, 'Campagne', 'Campaign'), ('shopify', 'Produit', 'Product')]
    flow = '<ol class="vflow" id="f2">' + ''.join(f'<li>{f"<b>{ico(k)}</b>" if k else "<b class=dotb></b>"}<span>{t(a, b)}</span></li>' for k, a, b in fl) + '</ol>'
    demo = f'''<div class="vd2 rv" id="d2"><div class="d2-bar">{tag("Données météo d'illustration", 'Illustrative weather data')}<div class="vseg" role="tablist" aria-label="{attr('Ville', 'City')}">{tabs}</div></div>
  <div class="d2-map"><svg viewBox="20 0 560 {MAP['h']}" role="img" aria-label="{attr("Carte de l'Europe de l'Ouest avec cinq villes", 'Map of Western Europe with five cities')}"><path d="{MAP['d']}"/>{pins}</svg>
    <dl class="d2-cond" aria-live="polite"><div><dt data-f="n"></dt><dd data-f="w"></dd></div><div><dt>UV</dt><dd class="uv"><b data-f="uv"></b><i></i></dd></div><div><dt>{t('Temp.', 'Temp.')}</dt><dd><b data-f="tc"></b></dd></div></dl></div>
  <div class="d2-prod">{stage3d('', 'weather', attr('Lunettes en 3D dont la teinte et les reflets suivent la météo', '3D eyewear whose tint and reflections follow the weather'))}<canvas class="sky" aria-hidden="true"></canvas><div class="cap"><small>{t('Produit recommandé', 'Recommended product')}</small><b data-f="p"></b><span data-f="l"></span></div></div>
  <div class="d2-mail"><header>{wm('klaviyo')}<small>{t('Segment', 'Segment')} · <span data-f="n"></span></small></header><b data-f="s"></b><p>{t('Notre recommandation du moment :', 'Our pick right now:')} <span data-f="p"></span>.</p><u>{t('Voir la sélection', 'See the selection')}</u><p class="opp"><small>{t('Opportunité commerciale', 'Commercial opportunity')}</small><span data-f="o"></span></p></div>
  <div class="d2-flow">{flow}<div class="d2-ctl"><button type="button" class="btn linel sm" data-pause>{t('Pause', 'Pause')}</button><button type="button" class="btn linel sm" data-re>{t('Rejouer', 'Replay')} ↺</button></div></div></div>'''
    return chapter(2, 'dark', ('Et si la météo déclenchait', 'What if the weather triggered'), ('une campagne marketing ?', 'a marketing campaign?'), ('Transformer les conditions du jour en occasions de personnaliser.', "Turning the day's conditions into reasons to personalise."),
      [("Le besoin en lunettes techniques change avec le lieu, la météo, l'indice UV et l'activité. Une communication identique pour tous les marchés passe à côté de ces différences.", 'The need for technical eyewear changes with place, weather, UV index and activity. One message for every market misses those differences.')],
      [("J'ai développé et déployé un dispositif de marketing contextuel qui adapte les recommandations produits et les messages CRM à la météo de plusieurs marchés européens.", 'I developed and deployed a contextual marketing system that adapts product recommendations and CRM messages to the weather in several European markets.')],
      (('La logique mise en place', 'The logic I set up'), [('Collecte quotidienne des données météo et des indices UV', 'Daily collection of weather data and UV indexes'), ('Segmentation géographique', 'Geographic segmentation'), ('Détection des conditions pertinentes', 'Detection of relevant conditions'), ('Correspondance entre usages et technologies de verres', 'Matching uses with lens technologies'), ('Personnalisation du contenu des campagnes', 'Campaign content personalisation'), ('Activation de scénarios marketing localisés', 'Activation of localised marketing scenarios')]),
      demo, [('Des recommandations produits plus pertinentes', 'More relevant product recommendations'), ('Une expérience personnalisée, marché par marché', 'A personalised experience, market by market'), ('Des opportunités commerciales saisies au bon moment', 'Commercial opportunities seized at the right time')], ['weatherapi', 'n8n', 'klaviyo', 'shopify'],
      ('Teintes et reflets illustratifs : ce ne sont pas des simulations optiques.', 'Tints and reflections are illustrative, not optical simulations.'))

# ---------- 03 ----------
def pdp(b):
    info = f'<div class="pi hot"><b>{t("Verres non teintés", "Untinted lenses")}</b><span>{t("Ce modèle est livré avec des verres transparents.", "This model comes with clear lenses.")}</span></div>' if b else ''
    tiny = '' if b else f'<small class="tiny">{t("Caractéristiques : acétate, verres non teintés, étui inclus", "Details: acetate, untinted lenses, case included")}</small>'
    return f'''<div class="pdp {'pb' if b else 'pa'}" aria-hidden="true"><div class="pbar"><img src="../{A}/logos/vuarnet_black.webp" alt=""><span></span><span></span><span></span></div>
      <div class="pg"><img src="../{A}/img/eyewear-clear.webp" alt=""></div><div class="pt"><strong>{t('Lunettes · modèle étudié', 'Eyewear · model studied')}</strong><i></i><i class="s"></i>{info}<u>{t('Ajouter au panier', 'Add to cart')}</u>{tiny}<i class="l"></i><i class="l s"></i></div></div>'''
def ch3():
    path = [('Signal', 'Signal', '22,7 % de retours sur un modèle', '22.7% returns on one model'), ('Motifs', 'Reasons', 'Les clients attendaient des verres teintés', 'Customers expected tinted lenses'), ('Cause', 'Cause', "L'information décisive était peu visible", 'The deciding information was hard to see'), ('Test', 'Test', 'Deux fiches produit comparées en A/B', 'Two product pages compared in an A/B test'), ('Résultat', 'Result', '5,3 % de retours', '5.3% returns')]
    demo = f'''<ol class="vpath rv">{''.join(f'<li><b>{t(a, b)}</b><span>{t(c, d)}</span></li>' for a, b, c, d in path)}</ol>
  <div class="vd3 rv" id="d3"><div class="d3-top">{tag()}<div class="vseg" role="group" aria-label="{attr('Version de la fiche produit', 'Product page version')}"><button type="button" data-v="0" aria-pressed="false">{t('Version A', 'Version A')}</button><button type="button" data-v="1" aria-pressed="true">{t('Version B', 'Version B')}</button></div></div>
    <div class="cmp" style="--p:50%">{pdp(1)}{pdp(0)}<span class="lb a">{t("A · l'information se perd", 'A · the information gets lost')}</span><span class="lb b">{t("B · l'information se voit", 'B · the information stands out')}</span><div class="hnd"><i>↔</i></div>
      <input type="range" min="0" max="100" value="50" aria-label="{attr('Comparer la version A et la version B', 'Compare version A and version B')}"></div>
    <div class="d3-rate" aria-live="polite"><div class="r"><span data-f="lab"></span><b data-f="rate"></b></div><div class="g"><i></i></div><p data-f="txt"></p></div></div>
  <div class="vd3b rv"><div><h3>{t('Teinté ou non teinté : voyez la différence.', 'Tinted or untinted: see the difference.')}</h3><p>{t("Le même modèle, deux verres. C'est cette différence que la fiche produit devait rendre évidente avant l'achat.", 'Same model, two lenses. This is the difference the product page had to make obvious before purchase.')}</p>
      <label class="vrange"><span>{t('Teinté', 'Tinted')}</span><input id="d3tint" type="range" min="0" max="100" value="50" aria-label="{attr('Part de verre teinté', 'Share of tinted lens')}"><span>{t('Non teinté', 'Untinted')}</span></label><small class="vnote">{t("Simulation pédagogique, distincte du test A/B réel.", 'Educational simulation, separate from the actual A/B test.')}</small></div>{stage3d('', 'split', attr('Comparaison 3D entre verres teintés et non teintés', '3D comparison between tinted and untinted lenses'), 'eyewear-clear')}</div>'''
    return chapter(3, 'soft', ("Comment j'ai réduit le taux de retour", 'How I cut the return rate'), (raw("d'un modèle de lunettes de 76,7 %.", 'x'), 'of an eyewear model by 76.7%.'), ("Mieux informer avant l'achat pour réduire les retours.", 'Better information before purchase means fewer returns.'),
      [("Un modèle affichait 22,7 % de retours. Les motifs montraient une même incompréhension : certains clients attendaient des verres teintés, alors que ce modèle a des verres non teintés.", 'One model had a 22.7% return rate. The reasons showed the same misunderstanding: some customers expected tinted lenses, while this model has untinted ones.')],
      [("J'ai analysé les motifs de retour et le parcours, formulé une hypothèse, rendu l'information visible au moment de la décision, puis vérifié avec un test A/B.", 'I analysed return reasons and the journey, formed a hypothesis, made the information visible at decision time, then checked it with an A/B test.')],
      (('Détail de mon intervention', 'What I did in detail'), [('Analyse des motifs de retour', 'Return reason analysis'), ('Identification des incompréhensions récurrentes', 'Identification of recurring misunderstandings'), ('Analyse du parcours utilisateur', 'User journey analysis'), ("Formulation d'une hypothèse d'optimisation", 'Optimisation hypothesis'), ('Amélioration de la présentation des caractéristiques', 'Better presentation of product features'), ("Mise en place d'un test A/B", 'A/B test set-up'), ('Suivi du taux de retour après optimisation', 'Return rate monitoring after optimisation')]),
      demo, [('Un produit mieux compris avant la commande', 'A product better understood before ordering'), ('Moins de retours, moins de frictions après achat', 'Fewer returns, less friction after purchase'), ('Une contribution à la préservation des ventes nettes', 'A contribution to protecting net sales')], ['shopify', 'ga', 'hotjar'],
      ("Fiches produit reconstituées pour l'explication. Les taux de 22,7 % et 5,3 % sont les résultats réels.", 'Product pages rebuilt to explain the project. The 22.7% and 5.3% rates are the actual results.'))

# ---------- 04 ----------
R4 = [('Commande repérée', 'Order identified', 'shopify'), ('Document présent ?', 'Document present?', 'n8n'), ('Lisible ? (IA)', 'Readable? (AI)', 'claude'), ('Données extraites', 'Data extracted', 'n8n'), ('Validation par un professionnel', 'Professional approval', None), ('Transmission au laboratoire', 'Sent to the lab', None)]
O4 = [dict(n=('Ordonnance complète', 'Complete prescription'), st=('Au laboratoire', 'At the lab'), path='oooooo', d='ok', x=('Tout est lisible. Un professionnel habilité valide, puis les données partent au laboratoire dans un format structuré.', 'Everything is readable. A qualified professional approves, then the data goes to the lab in a structured format.')),
 dict(n=('Ordonnance manquante', 'Missing prescription'), st=('En attente du client', 'Waiting for the customer'), path='ox----', d='none', x=("Aucun document joint. La commande est mise en attente et le client reçoit un e-mail personnalisé pour l'ajouter.", 'No document attached. The order is put on hold and the customer gets a personalised email asking for it.')),
 dict(n=('Document illisible', 'Unreadable document'), st=('Nouvelle photo demandée', 'New photo requested'), path='oox---', d='blur', x=("L'IA signale un document trop flou. La commande attend, et le client est invité à renvoyer une photo nette.", 'The AI flags a document that is too blurry. The order waits, and the customer is asked for a sharp photo.'))]
def ch4():
    rows = ''.join(f'<button type="button" data-o="{i}" aria-pressed="{"true" if not i else "false"}"><b>{t("Commande", "Order")} {"ABC"[i]}</b><span>{t(*o["n"])}</span><em class="{o["d"]}">{t(*o["st"])}</em></button>' for i, o in enumerate(O4))
    route = ''.join(f'<li><i></i>{ico(k) if k else ""}<span>{t(a, b)}</span></li>' for a, b, k in R4)
    demo = f'''<div class="vd4 rv" id="d4"><div class="d4-ord"><header>{ico('shopify')}<b>{t('Commandes correctrices', 'Prescription orders')}</b></header>{rows}{tag()}</div>
  <div class="d4-doc" data-d="ok"><div class="sheet"><header><b>{t('Ordonnance', 'Prescription')}</b><small>{t('Document fictif', 'Fictional document')}</small></header>
      <div class="ln2"></div><div class="ln2 s"></div><table aria-hidden="true"><tr><th></th><th>{t('Sphère', 'Sphere')}</th><th>{t('Cylindre', 'Cylinder')}</th><th>{t('Axe', 'Axis')}</th></tr><tr><th>{t('OD', 'R')}</th><td>••</td><td>••</td><td>••</td></tr><tr><th>{t('OG', 'L')}</th><td>••</td><td>••</td><td>••</td></tr></table><div class="ln2 s"></div><i class="scan"></i></div>
    <div class="empty"><b>?</b><span>{t('Aucun document joint', 'No document attached')}</span></div><p class="vd" aria-live="polite" data-f="x"></p></div>
  <div class="d4-route"><ol>{route}</ol><div class="back2"><b>{t('Relance client par e-mail', 'Email reminder to the customer')}</b><span>{t('Reprise dès réception du document', 'Resumes as soon as the document arrives')}</span></div><button type="button" class="btn line sm" data-re>{t('Rejouer', 'Replay')} ↺</button></div></div>'''
    return chapter(4, '', ("Simplifier l'achat", 'Simplifying the purchase'), ('de lunettes correctrices en ligne.', 'of prescription glasses online.'), ("Collecter, vérifier et transmettre les bonnes informations, sans allers-retours inutiles.", 'Collect, check and pass on the right information, without needless back and forth.'),
      [("Une commande correctrice demande une ordonnance, une vérification et une coordination avec la production. Un fichier manquant ou illisible ralentit tout et multiplie les échanges avec le service client.", 'A prescription order needs a document, a check and coordination with production. A missing or unreadable file slows everything down and multiplies customer service exchanges.')],
      [("J'ai déployé un parcours automatisé qui collecte le document, fait une première vérification et prépare les données du laboratoire optique. La décision finale revient à un professionnel habilité.", 'I deployed an automated flow that collects the document, runs a first check and prepares the data for the optical lab. The final decision stays with a qualified professional.')],
      (('Le parcours mis en place', 'The flow I set up'), [('Identification des commandes correctrices sur Shopify', 'Identification of prescription orders in Shopify'), ('Vérification de la présence du document', 'Check that the document is there'), ('Contrôle préliminaire de lisibilité par IA', 'Preliminary AI readability check'), ('Extraction structurée et repérage des données manquantes', 'Structured extraction and detection of missing data'), ('Mise en attente et relance personnalisée par e-mail', 'Hold and personalised email reminder'), ('Validation par un professionnel habilité', 'Approval by a qualified professional'), ('Transmission des données structurées au laboratoire', 'Structured data sent to the lab')]),
      demo, [("Un parcours d'achat plus simple", 'A simpler purchase journey'), ('Moins de tâches administratives répétitives', 'Fewer repetitive admin tasks'), ('Une meilleure coordination avec le laboratoire', 'Better coordination with the lab')], ['shopify', 'n8n', 'claude', 'Webhooks', 'REST API', 'JSON'],
      ("Commandes et document fictifs. Aucune donnée personnelle ou médicale, aucun envoi de fichier.", 'Fictional orders and document. No personal or medical data, no file upload.'))

# ---------- 05 ----------
T5 = [dict(m=('Achat initial', 'First purchase'), own=('Jour 0', 'Day 0'), tr=('Commande enregistrée', 'Order recorded'), s=('Bienvenue dans la maison Vuarnet', 'Welcome to the house of Vuarnet'), b=("Votre paire Glacier est à vous. Voici comment en prendre soin.", 'Your Glacier pair is yours. Here is how to look after it.'), r=('Conseils de prise en main', 'Getting started tips'), g=('Poser les bases de la relation.', 'Lay the ground for the relationship.')),
 dict(m=('12 mois', '12 months'), own=('1 an avec sa paire', '1 year with the pair'), tr=("12 mois après l'achat", '12 months after purchase'), s=('Un an déjà avec vos Glacier', 'One year with your Glacier'), b=("Un entretien, un étui, un cordon : de quoi les garder comme au premier jour.", 'A clean, a case, a cord: enough to keep them like new.'), r=('Entretien et accessoires', 'Care and accessories'), g=('Réactiver la relation, proposer des accessoires.', 'Reactivate the relationship, suggest accessories.')),
 dict(m=('24 mois', '24 months'), own=('2 ans avec sa paire', '2 years with the pair'), tr=("24 mois après l'achat", '24 months after purchase'), s=('Vos Glacier méritent un nouveau regard', 'Your Glacier deserve a fresh look'), b=("Gardez la monture, changez les verres. Et pourquoi pas une nouvelle teinte ?", 'Keep the frame, change the lenses. Why not a new tint?'), r=('Remplacement de verres, nouvelles teintes', 'Lens replacement, new tints'), g=('Remplacement, upgrade, vente complémentaire.', 'Replacement, upgrade, cross-sell.'))]
def ch5():
    stops = ''.join(f'<button type="button" data-t="{i}" aria-pressed="{"true" if not i else "false"}"><i></i><b>{t(*x["m"])}</b></button>' for i, x in enumerate(T5))
    demo = f'''<div class="vd5 rv" id="d5"><div class="d5-3d">{tag()}{stage3d('', 'explode', attr('Lunettes en 3D : les verres se détachent de la monture à 24 mois', '3D eyewear: lenses separate from the frame at 24 months'), 'eyewear-night')}
      <ul class="acc" aria-hidden="true"><li>{t('Étui', 'Case')}</li><li>{t('Cordon', 'Cord')}</li><li>{t('Entretien', 'Care')}</li></ul><ul class="tin" role="group" aria-label="{attr('Nouvelle teinte', 'New tint')}"><li><button type="button" data-tint="brown" style="--c:#6b3517"><span>{t('Brun', 'Brown')}</span></button></li><li><button type="button" data-tint="blue" style="--c:#12406f"><span>{t('Bleu', 'Blue')}</span></button></li><li><button type="button" data-tint="green" style="--c:#2c4c33"><span>{t('Vert', 'Green')}</span></button></li><li><button type="button" data-tint="grey" style="--c:#2a2d31"><span>{t('Gris', 'Grey')}</span></button></li></ul></div>
  <div class="d5-line">{stops}<span class="fil"><i></i></span></div>
  <div class="d5-c"><div class="who"><small>{t('Client fictif', 'Fictional customer')}</small><b>{t('Propriétaire de lunettes Glacier', 'Glacier sunglasses owner')}</b><dl><div><dt>{t('Ancienneté', 'Ownership')}</dt><dd data-f="own"></dd></div><div><dt>{t('Déclencheur CRM', 'CRM trigger')}</dt><dd data-f="tr"></dd></div><div><dt>{t('Recommandation', 'Recommendation')}</dt><dd data-f="r"></dd></div></dl></div>
    <div class="mail"><header>{wm('klaviyo')}</header><b data-f="s"></b><p data-f="b"></p></div>
    <div class="goal" aria-live="polite"><small>{t('Objectif commercial', 'Commercial goal')}</small><p data-f="g"></p></div></div></div>'''
    return chapter(5, 'soft', ('Prolonger la relation client', 'Keeping the relationship alive'), ("au-delà du premier achat.", 'beyond the first purchase.'), ("Une paire premium dure des années. La relation aussi.", 'A premium pair lasts for years. So can the relationship.'),
      [("Les lunettes premium sont faites pour durer. Il faut donc créer de nouvelles occasions de contact, tout au long de la vie du produit.", 'Premium eyewear is made to last. So you need to create new reasons to talk, all through the life of the product.')],
      [("J'ai mis en place des parcours CRM personnalisés à partir de l'historique d'achat, de la date de commande et du modèle possédé, pour proposer entretien, réengagement et ventes complémentaires.", 'I set up personalised CRM journeys based on purchase history, order date and model owned, to offer care, re-engagement and cross-sell.')],
      (('Les deux rendez-vous', 'The two touchpoints'), [("À 12 mois : message personnalisé, conseils d'entretien, accessoires compatibles", 'At 12 months: personalised message, care advice, compatible accessories'), ('À 24 mois : remplacement de verres, nouvelles teintes, upgrade', 'At 24 months: lens replacement, new tints, upgrade'), ('Cross-selling et upselling selon le modèle possédé', 'Cross-selling and upselling based on the model owned')]),
      demo, [('Plus d\'occasions de réachat', 'More opportunities to buy again'), ('Une relation personnalisée, qui fidélise', 'A personalised relationship that builds loyalty'), ('Un potentiel de Customer Lifetime Value à développer', 'Customer lifetime value potential to develop')], ['shopify', 'klaviyo', 'n8n'],
      ('Client, messages et visuels de démonstration. Accessoires et teintes cités à titre d\'exemple.', 'Demonstration customer, messages and visuals. Accessories and tints are examples.'))

# ---------- 06 ----------
def ch6():
    fr = [('Achats en ligne', 'Online purchases', '3 commandes', '3 orders', 'shopify'), ('Visites en boutique', 'Store visits', 'Essayage en mars', 'Fitting in March', None), ('Formes préférées', 'Preferred shapes', 'Montures larges', 'Wide frames', None), ('Verres préférés', 'Preferred lenses', 'Skilynx', 'Skilynx', None), ('Sélections passées', 'Past selections', 'Collection Glacier', 'Glacier collection', None)]
    fx = ''.join(f'<li style="--i:{i}">{ico(k) if k else ""}<small>{t(a, b)}</small><b>{t(c, d)}</b></li>' for i, (a, b, c, d, k) in enumerate(fr))
    demo = f'''<div class="vd6 rv" id="d6"><div class="d6-f"><ul>{fx}</ul><div class="uni"><header><span class="seg">VIP</span><div><b>{t('Profil client unifié', 'Unified customer profile')}</b><small>{t('Données fictives', 'Fictional data')}</small></div></header>
        <dl><div><dt>{t('Historique', 'History')}</dt><dd>{t('3 achats en ligne, 1 essayage en boutique', '3 online purchases, 1 store fitting')}</dd></div><div><dt>{t('Goûts', 'Tastes')}</dt><dd>{t('Montures larges, verres Skilynx', 'Wide frames, Skilynx lenses')}</dd></div></dl></div>
      <button type="button" class="btn light" data-go data-a="{attr('Réunir les données', 'Bring the data together')}" data-b="{attr('Séparer à nouveau', 'Split again')} ↺">{t('Réunir les données', 'Bring the data together')}</button></div>
    <div class="d6-r"><h3>{t('Qui est client VIP ?', 'Who is a VIP customer?')}</h3><p>{t("Exemple de règle : plus de 1 000 € d'achats, ou une pièce de collection.", 'Example rule: more than €1,000 in purchases, or a collector piece.')}</p>
      <label class="vrange"><span class="sr">{t('Achats cumulés', 'Total purchases')}</span><input type="range" min="0" max="2000" step="50" value="1200" data-eur aria-label="{attr('Achats cumulés en euros', 'Total purchases in euros')}"><output data-out></output></label>
      <label class="vchk"><input type="checkbox" data-col><i></i>{t('Pièce de collection achetée', 'Collector piece purchased')}</label>
      <div class="slack" data-on="0"><header>{wm('slack')}<small>#{t('boutique', 'store')}</small></header><div class="off">{t("Pas d'alerte : le client suit le parcours CRM classique.", 'No alert: the customer follows the standard CRM journey.')}</div>
        <div class="msg"><b>{t('Brief client VIP', 'VIP customer brief')}</b><p>{t("Segment VIP. Aime les montures larges et les verres Skilynx. A déjà une paire Glacier.", 'VIP segment. Likes wide frames and Skilynx lenses. Already owns a Glacier pair.')}</p><p><em>{t('À proposer', 'To suggest')}</em> {t('Les nouveautés montagne, un entretien de sa paire actuelle.', 'New mountain styles, a service for the current pair.')}</p></div></div></div></div>'''
    return chapter(6, 'dark', ('Une expérience client continue', 'One customer experience'), ('entre le digital et la boutique.', 'from digital to store.'), ('Donner au conseiller ce que le site sait déjà.', 'Giving the advisor what the site already knows.'),
      [("Quand les informations sont éparpillées entre le site, les boutiques et la relation client, le conseil perd en justesse.", 'When information is scattered between the site, the stores and customer service, advice becomes less accurate.')],
      [("J'ai développé un dispositif de clienteling qui repère les clients à forte valeur et réunit, pour le conseiller en boutique, les informations utiles dans un seul brief.", 'I developed a clienteling system that spots high-value customers and gathers the useful information into one brief for the store advisor.')],
      (('Détail de mon intervention', 'What I did in detail'), [('Analyse de la valeur client', 'Customer value analysis'), ('Identification des achats à forte valeur et des éditions limitées', 'Identification of high-value purchases and limited editions'), ("Consolidation de l'historique transactionnel", 'Consolidation of transaction history'), ('Identification des préférences', 'Identification of preferences'), ('Génération de briefs clients personnalisés', 'Personalised customer briefs'), ('Notifications internes aux équipes concernées', 'Internal notifications to the teams involved')]),
      demo, [('Une meilleure connaissance client', 'Better customer knowledge'), ('Un conseil personnalisé en boutique', 'Personalised advice in store'), ('Une continuité entre les canaux de vente', 'Continuity between sales channels')], ['shopify', 'CRM', 'n8n', 'slack'])

# ---------- 07 ----------
REV = [('trustpilot', "Les verres sont excellents, mais la monture devient inconfortable au niveau du nez après plusieurs heures.", 'The lenses are excellent, but the frame gets uncomfortable on the nose after several hours.', 1, 1), ('reddit', "Very clear lenses, no complaint on that side.", 'Very clear lenses, no complaint on that side.', 0, 1), ('reddit', "Ça marque le nez en fin de journée, dommage.", 'It leaves marks on my nose by the end of the day, a shame.', 1, 0), ('support', "Bonjour, le pont me serre un peu, avez-vous un guide des tailles ?", 'Hello, the bridge feels a bit tight, do you have a size guide?', 1, 0), ('trustpilot', "Belle qualité, charnières solides.", 'Great quality, solid hinges.', 0, 1)]
S7 = [('Avis bruts', 'Raw feedback'), ('Nettoyage', 'Cleaning'), ('Produit identifié', 'Product identified'), ('Sentiment', 'Sentiment'), ('Thème', 'Topic'), ('Problème récurrent', 'Recurring issue'), ('Alerte interne', 'Internal alert'), ('Recommandation', 'Recommendation')]
def ch7():
    rv = ''
    for k, a, b, nose, pos in REV:
        if a.startswith('Very'): a = "Verres très nets, rien à redire là-dessus."
        src = ico(k) if k != 'support' else '<span class="sup">SAV</span>' if LANG == 'fr' else '<span class="sup">CS</span>'
        sent = ('Mixte', 'Mixed') if nose and pos else ('Négatif', 'Negative') if nose else ('Positif', 'Positive')
        top = ('Ajustement et confort', 'Fit and comfort') if nose else ('Clarté des verres', 'Lens clarity') if k == 'reddit' else ('Charnières', 'Hinges')
        rv += f'<li class="{"nose" if nose else ""}">{src}<p>{t(a, b)}</p><div><span class="se {"mix" if nose and pos else "neg" if nose else "pos"}">{t(*sent)}</span><span class="to">{t(*top)}</span></div></li>'
    demo = f'''<div class="vd7 rv" id="d7" data-s="0"><div class="d7-l"><div class="d7-top">{tag('Avis fictifs', 'Fictional reviews')}<button type="button" class="btn dark sm" data-go data-a="{attr("Lancer l'analyse", 'Run the analysis')}" data-b="{attr('Rejouer', 'Replay')} ↺">{t("Lancer l'analyse", 'Run the analysis')}</button></div><ul class="revs">{rv}</ul></div>
  <ol class="d7-s">{''.join(f'<li><button type="button" data-i="{i}"><i></i>{t(a, b)}</button></li>' for i, (a, b) in enumerate(S7))}</ol>
  <div class="d7-r">{stage3d('', 'nose', attr('Lunettes en 3D, zoom sur le pont nasal', '3D eyewear, zoom on the nose bridge'), 'eyewear-grey', f'<span class="spot"><i></i><b>{t("Pont nasal", "Nose bridge")}</b></span>')}
    <div class="cnt"><b><span data-f="n">0</span>/3</b><span>{t('mentions du même problème en 7 jours', 'mentions of the same issue in 7 days')}</span><i></i><i></i><i></i></div>
    <div class="alert"><b>{t('Alerte : inconfort au niveau du nez', 'Alert: discomfort on the nose')}</b><span>{t('3 mentions indépendantes, thème « Ajustement et confort »', '3 independent mentions, topic “Fit and comfort”')}</span></div>
    <div class="fit"><h4>{t('Action : clarifier le guide des tailles', 'Action: clarify the size guide')}</h4><div class="vseg" role="group" aria-label="{attr('Guide des tailles', 'Size guide')}"><button type="button" data-g="0" aria-pressed="false">{t('Avant', 'Before')}</button><button type="button" data-g="1" aria-pressed="true">{t('Proposé', 'Proposed')}</button></div>
      <p class="g0">{t('Taille : M', 'Size: M')}</p><ul class="g1"><li>{t('Largeur du pont indiquée sur la fiche', 'Bridge width shown on the page')}</li><li>{t('Conseil selon la forme du nez', 'Advice based on nose shape')}</li><li>{t('Vérifier les dimensions avec le produit', 'Check dimensions with the product team')}</li></ul></div></div></div>'''
    return chapter(7, '', ('Transformer les avis consommateurs', 'Turning consumer reviews'), ('en décisions e-commerce.', 'into e-commerce decisions.'), ('Repérer tôt ce qui gêne, et savoir quoi corriger.', 'Spot what bothers people early, and know what to fix.'),
      [("Avis, commentaires et demandes au service client disent ce qui freine l'achat. Dispersés sur plusieurs plateformes, ils sont difficiles à lire ensemble.", 'Reviews, comments and customer service requests tell you what holds people back. Scattered over several platforms, they are hard to read together.')],
      [("J'ai développé un dispositif qui collecte, trie et analyse ces retours avec l'IA, repère les irritants récurrents et propose des pistes aux équipes produit et e-commerce.", 'I developed a system that collects, sorts and analyses this feedback with AI, spots recurring irritants and suggests improvements to the product and e-commerce teams.')],
      (('Sources, thèmes et règle d\'alerte', 'Sources, topics and alert rule'), [('Sources : Trustpilot, Reddit, communautés lunettes en ligne, tickets du service client', 'Sources: Trustpilot, Reddit, online eyewear communities, customer support tickets'), ('Thèmes : ajustement et confort, poids, charnières, clarté des verres, perception du produit, sentiment', 'Topics: fit and comfort, weight, hinges, lens clarity, product perception, sentiment'), ('Alerte : au moins trois mentions indépendantes du même problème en sept jours', 'Alert: at least three independent mentions of the same issue within seven days')]),
      demo, [('Les problèmes récurrents repérés plus tôt', 'Recurring issues spotted earlier'), ('Des fiches produit et guides améliorés à partir de faits', 'Product pages and guides improved from facts'), ('Une voix du client partagée entre équipes', 'A customer voice shared across teams')], ['trustpilot', 'reddit', 'n8n', 'claude'])

# ---------- ecosystem ----------
ECO = [(('Données', 'Data'), [
  ('shop', 'Shopify', 'Shopify', ['shopify'], 'Commandes, produits et clients : le point de départ de la plupart des scénarios.', 'Orders, products and customers: the starting point of most scenarios.'),
  ('hist', "Historique d'achat", 'Purchase history', [], 'Date, modèle, montant : ce qui permet de parler à la bonne personne au bon moment.', 'Date, model, amount: what lets you talk to the right person at the right time.'),
  ('ads', 'Plateformes publicitaires', 'Ad platforms', ['meta', 'tiktok'], 'Les événements de conversion mesurés par les pixels.', 'Conversion events measured by the pixels.'),
  ('wx', 'WeatherAPI', 'WeatherAPI', ['weatherapi'], 'Prévisions locales et indice UV, chaque jour.', 'Local forecasts and UV index, every day.'),
  ('rev', 'Avis clients', 'Customer reviews', ['trustpilot', 'reddit'], 'Ce que les clients disent, avec leurs mots.', 'What customers say, in their own words.'),
  ('sup', 'Service client', 'Customer support', [], 'Les demandes qui révèlent un manque d\'information.', 'Requests that reveal missing information.')]),
 (('Intelligence business', 'Business intelligence'), [
  ('segm', 'Segmentation client', 'Customer segmentation', [], 'Regrouper les clients par lieu, valeur ou produit possédé.', 'Grouping customers by place, value or product owned.'),
  ('envi', 'Analyse météo', 'Environmental analysis', [], 'Repérer les conditions qui changent le besoin.', 'Spotting the conditions that change the need.'),
  ('rule', 'Règles métier', 'Business rules', [], 'Traduire une décision marketing en conditions simples.', 'Turning a marketing decision into simple conditions.'),
  ('ai', 'Analyse assistée par IA', 'AI-assisted analysis', ['claude'], 'Lire, classer, signaler. La décision reste humaine.', 'Read, sort, flag. The decision stays human.'),
  ('reco', 'Recommandation produit', 'Product recommendation', [], 'Associer un usage à une technologie de verre.', 'Matching a use with a lens technology.'),
  ('beh', 'Analyse des comportements', 'Behaviour analysis', ['ga', 'hotjar'], 'Voir où les visiteurs hésitent et partent.', 'Seeing where visitors hesitate and leave.')]),
 (('Orchestration', 'Orchestration'), [
  ('n8n', 'n8n', 'n8n', ['n8n'], 'Relie les outils et enchaîne les étapes.', 'Connects the tools and chains the steps.'),
  ('hook', 'Webhooks', 'Webhooks', [], "Déclenchent le scénario dès qu'un événement arrive.", 'Start the scenario as soon as an event comes in.'),
  ('rest', 'REST API', 'REST API', [], 'Le langage commun entre les outils.', 'The common language between tools.'),
  ('json', 'JSON', 'JSON', [], 'Un format structuré, lisible par le laboratoire comme par le CRM.', 'A structured format, readable by the lab and the CRM alike.'),
  ('cond', 'Conditions', 'Conditional workflows', [], 'Si, alors : chaque cas suit sa route.', 'If, then: each case follows its route.'),
  ('cron', 'Déclencheurs planifiés', 'Scheduled triggers', [], 'Chaque jour, à 12 mois, à 24 mois.', 'Every day, at 12 months, at 24 months.')]),
 (('Activation', 'Activation'), [
  ('klav', 'Klaviyo', 'Klaviyo', ['klaviyo'], 'Segments et e-mails personnalisés.', 'Segments and personalised emails.'),
  ('camp', 'Campagnes personnalisées', 'Personalised campaigns', [], 'Le bon message pour la bonne situation.', 'The right message for the right situation.'),
  ('merc', 'Merchandising Shopify', 'Shopify merchandising', ['shopify'], 'Produits mis en avant et fiches améliorées.', 'Featured products and better product pages.'),
  ('crm', 'CRM', 'CRM', [], "L'historique de la relation, à jour.", 'The relationship history, up to date.'),
  ('bout', 'Alertes internes', 'Internal alerts', ['slack'], "La boutique ou l'équipe concernée, prévenue sur Slack.", 'The store or team involved, notified on Slack.'),
  ('serv', 'Actions service client', 'Customer service actions', [], 'Relances et réponses, sans oubli.', 'Reminders and replies, nothing forgotten.')])]
USE = [(('Marketing contextuel', 'Contextual marketing'), 'wx shop|envi rule reco|cron rest n8n|klav camp merc', ('La météo du jour choisit le produit et le message.', "The day's weather picks the product and the message.")),
 (('Commandes correctrices', 'Prescription orders'), 'shop|ai rule|hook n8n cond json|serv', ("L'ordonnance est vérifiée, validée, puis transmise.", 'The prescription is checked, approved, then sent.')),
 (('Fidélisation', 'Retention'), 'shop hist|segm reco|cron n8n|klav camp crm', ("La date d'achat déclenche le bon rendez-vous.", 'The purchase date triggers the right touchpoint.')),
 (('Clienteling VIP', 'VIP clienteling'), 'shop hist|segm rule|hook n8n cond|crm bout', ('Un client à forte valeur, un brief pour la boutique.', 'A high-value customer, a brief for the store.')),
 (('Analyse des avis', 'Review analysis'), 'rev sup|ai rule|cron n8n cond|bout merc', ('Trois signaux identiques, une alerte, une fiche corrigée.', 'Three matching signals, one alert, one improved page.'))]
def eco():
    cols = ''
    for (a, b), ns in ECO:
        cols += f'<div class="lay"><h3>{t(a, b)}</h3>' + ''.join(f'<button type="button" id="e-{k}" data-x="{attr(x, y)}" aria-pressed="false">{"".join(ico(i) for i in ic)}<span>{t(n, m)}</span></button>' for k, n, m, ic, x, y in ns) + '</div>'
    tabs = ''.join(f'<button type="button" data-u="{i}" data-path="{p}" data-x="{attr(*x)}" aria-pressed="{"true" if not i else "false"}">{t(*n)}</button>' for i, (n, p, x) in enumerate(USE))
    return f'''<section class="dark band veco" id="ecosysteme"><div class="wrap"><div class="head rv"><span class="kick">{t('Écosystème', 'Ecosystem')}</span><h2>{t('Les technologies au service', 'Technology in the service')}<br><em>{t('de la performance e-commerce.', 'of e-commerce performance.')}</em></h2><p>{t("L'outil vient après le besoin. Choisissez un cas d'usage pour voir les données circuler, ou un élément pour comprendre son rôle.", 'The tool comes after the need. Pick a use case to watch the data flow, or an item to see what it does.')}</p></div>
  <div class="eco rv" id="eco"><div class="eco-t"><div class="vseg" role="group" aria-label="{attr("Cas d'usage", 'Use case')}">{tabs}</div><button type="button" class="btn linel sm" data-re>{t('Rejouer', 'Replay')} ↺</button></div>
  <div class="eco-g"><svg aria-hidden="true"></svg>{cols}</div><p class="eco-x" aria-live="polite"></p></div></div></section>'''

def outro(nxt):
    return f'''<section class="band vend"><div class="wrap"><span class="kick rv">{t('Ce que je retiens', 'What I take away')}</span>
  <p class="vquote rv">{t("Traduire une problématique métier en actions concrètes,", 'Turning a business problem into concrete actions,')} <em>{t("de l'identification du besoin au déploiement.", 'from spotting the need to deploying the solution.')}</em></p>
  <div class="vend-c rv"><p>{t("Chez Vuarnet, je suis intervenu sur l'ensemble du parcours e-commerce, de l'acquisition digitale à la fidélisation.", 'At Vuarnet, I worked across the whole e-commerce journey, from digital acquisition to retention.')}</p><p>{t("J'y ai développé une approche qui associe enjeux commerciaux, analyse des comportements clients, expérimentation et mise en œuvre de solutions digitales.", 'There I built an approach that combines commercial stakes, customer behaviour analysis, experimentation and the delivery of digital solutions.')}</p></div>
  <div class="ctas left rv"><a class="btn dark" href="../#contact">{t('Me contacter', 'Contact me')} ↗</a><a class="btn line" href="../#work">{t('Tous les projets', 'All projects')}</a></div></div></section>
<a class="next" href="{nxt['slug']}.html"><span>{t('Projet suivant', 'Next project')}</span><b>{{NEXT}}</b><i aria-hidden="true">→</i></a>'''

def data():
    f = lambda d, ks: {k: raw(*d[k]) if isinstance(d[k], tuple) else d[k] for k in ks}
    return json.dumps(dict(lang=LANG,
        d1=[dict(a=raw(*s['a']), ev=[raw(*x) if isinstance(x, tuple) else x for x in s['ev'][0]], ga=raw(*s['ev'][1]) if isinstance(s['ev'][1], tuple) else s['ev'][1], k=raw(*s['k']), b=raw(*s['b'])) for s in STEPS1],
        d2=[f(c, ('n', 'w', 'uv', 'tc', 'p', 'l', 'tint', 'env', 'sky', 's', 'o')) for c in CITY],
        d3=[dict(lab=raw('Version A · avant optimisation', 'Version A · before optimisation'), r=22.7, txt=raw("La mention « non teintés » existe, mais loin du bouton d'achat.", 'The “untinted” mention exists, but far from the buy button.')), dict(lab=raw('Version B · après optimisation', 'Version B · after optimisation'), r=5.3, txt=raw("L'information est dans la zone de décision : −76,7 % de retours en relatif.", 'The information sits in the decision area: −76.7% returns in relative terms.'))],
        d4=[f(o, ('path', 'd', 'x')) for o in O4], d5=[f(x, ('own', 'tr', 's', 'b', 'r', 'g')) for x in T5],
        ui=dict(pause=raw('Pause', 'Pause'), play=raw('Lecture', 'Play'))), ensure_ascii=False).replace('</', '<\\/')

def rail():
    return f'''<nav class="vrail" aria-label="{attr('Chapitres', 'Chapters')}"><button type="button" data-d="-1" aria-label="{attr('Chapitre précédent', 'Previous chapter')}">←</button>{''.join(f'<a href="#{c[0]}"><small>{i+1}</small><span>{t(c[1], c[2])}</span></a>' for i, c in enumerate(CH))}<button type="button" data-d="1" aria-label="{attr('Chapitre suivant', 'Next chapter')}">→</button></nav>'''

def case(nxt, nxt_title):
    return f'''<main id="main" class="case vu">
{hero()}{impact()}{journey()}{ch1()}{ch2()}{ch3()}{ch4()}{ch5()}{ch6()}{ch7()}{eco()}{outro(nxt).replace('{NEXT}', html.escape(raw(*nxt_title), quote=False))}
</main>{rail()}
<script type="application/json" id="vudata">{data()}</script>
'''
def both(fn, *a):
    """(fr, en) html"""
    global LANG
    out = []
    for LANG in ('fr', 'en'): out.append(fn(*a))
    LANG = 'fr'; return out
