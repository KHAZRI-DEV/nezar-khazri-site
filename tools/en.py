"""Generate the English site in /en from the French pages (text-node translation)."""
import re, os, glob, html, sys, json
OUT = '/home/user/nezar-site'
DOMAIN = 'https://nezar-khazri.vercel.app'

T = {
'Nezar Khazri · Chef de Projet Marketing Digital & Data': 'Nezar Khazri · Digital Marketing & Data Project Manager',
'Marketing, data et digital : conseil, e-commerce, Consumer Intelligence et communication de marque. Études de cas interactives, résultats mesurés, disponible en CDI.': 'Marketing, data and digital: consulting, e-commerce, consumer intelligence and brand communication. Interactive case studies, measured results, open to full-time roles.',
'Expertises': 'Expertise',
'Télécharger mon CV ↓': 'Download my CV ↓',
'Marques et références': 'Brands and references',
'Quatre expériences,': 'Four experiences,',
'et un concept.': 'and one concept.',
'Lab · marketing contextuel': 'Lab · contextual marketing',
'Le bon message,': 'The right message,',
'au bon moment.': 'at the right time.',
'Chef de Projet Marketing Digital & Data, disponible en CDI.': 'Digital Marketing & Data Project Manager, open to full-time roles.',
'© 2026 Nezar Khazri · Marketing, data & digital': '© 2026 Nezar Khazri · Marketing, data & digital',
'Refonte du site et stratégie LinkedIn : rendre une expertise visible': 'Website redesign and LinkedIn strategy: making expertise visible',
'Refonte du site et stratégie LinkedIn : rendre une expertise visible · Nezar Khazri': 'Website redesign and LinkedIn strategy: making expertise visible · Nezar Khazri',
'≈ 4': '≈ 4',
'nouveaux clients B2B / mois, avec les commerciaux': 'new B2B clients / month, with the sales team',
'impressions au plus haut, sur une publication': 'peak impressions, on one post',
'de leads qualifiés': 'qualified leads',
"Après la refonte et la stratégie LinkedIn : +34 % de trafic, un pic à 127 000 impressions sur une publication LinkedIn, +27 % de leads qualifiés et une contribution à environ 4 nouveaux clients B2B par mois, aux côtés de l'équipe commerciale.": 'After the redesign and the LinkedIn strategy: +34% traffic, a peak of 127,000 impressions on one LinkedIn post, +27% qualified leads and a contribution to around 4 new B2B clients a month, alongside the sales team.',
'Unitech : conseil en marketing, data et digital · Nezar Khazri': 'Unitech: marketing, data and digital consulting · Nezar Khazri',
'Chef de Projet Data Marketing : méthode de conseil, six problématiques business et leurs démonstrations interactives.': 'Data Marketing Project Manager: consulting method, six business challenges and their interactive demonstrations.',
'Marcom Edge : stratégie de marque et communication intégrée · Nezar Khazri': 'Marcom Edge: brand strategy and integrated communication · Nezar Khazri',
"Du brief à l'activation : gestion de projet 360°, social media, influence, street marketing et intelligence culturelle.": 'From brief to activation: 360° project management, social media, influence, street marketing and cultural intelligence.',
'Dynvibe : Consumer Intelligence et stratégie marketing · Nezar Khazri': 'Dynvibe: consumer intelligence and marketing strategy · Nezar Khazri',
'Quatre études internationales de social listening sur huit marchés, et la croissance B2B de Dynvibe.': "Four international social listening studies across eight markets, and Dynvibe's B2B growth.",
'Marcom Edge · Stratégie de marque et communication intégrée': 'Marcom Edge · Brand strategy and integrated communication',
'Unitech · Conseil marketing, data et digital': 'Unitech · Marketing, data and digital consulting',
'Zara Rewear · Innovation produit, projet conceptuel': 'Zara Rewear · Product innovation, concept project',
'← Dynvibe': '← Dynvibe',
'← Marcom Edge': '← Marcom Edge',
'Assistant Chef de Projet Marketing & Communication': 'Assistant Marketing & Communication Project Manager',
# head / nav
"Nezar Khazri · Marketing digital, data & e-commerce": "Nezar Khazri · Digital marketing, data & e-commerce",
"Nezar Khazri, marketing digital, data et e-commerce. +34 % de trafic, +27 % de leads, 127 K impressions LinkedIn, 100+ posts créés : projets, lab d'automatisation, certifications.":
 "Nezar Khazri, digital marketing, data and e-commerce. +34% site traffic, +27% leads, 127K LinkedIn impressions, 100+ posts created: projects, automation lab, certifications.",
"Aller au contenu": "Skip to content", "Accueil": "Home", "Navigation principale": "Main navigation",
"Résultats": "Results", "Projets": "Projects", "Parcours": "Experience", "English version": "Version française",
"Contact ↗": "Contact ↗",
# hero
"Disponible en CDI · France & international": "Open to full-time roles · France & international",
"Marketing digital,": "Digital marketing,",
"Je transforme la donnée client en décisions qui font croître le business : des sites qui convertissent, des contenus qui génèrent des leads, des workflows qui tournent seuls.":
 "I turn customer data into decisions that grow the business: websites that convert, content that generates leads, workflows that run on their own.",
"Voir les projets →": "See the projects →", "Télécharger le CV ↓": "Download my CV ↓",
"de trafic après la refonte du site": "site traffic after the redesign",
"impressions LinkedIn": "LinkedIn impressions",
"de leads · 4 clients / mois": "leads · 4 clients / month",
"marques analysées · 8 pays": "brands analysed · 8 countries",
"Marques et clients": "Brands and clients",
# results
"Des chiffres réels,": "Real numbers,", "et la méthode derrière.": "and the method behind them.",
"de trafic sur le site": "site traffic", "Refonte · Dynvibe": "Redesign · Dynvibe",
"Stratégie LinkedIn · Dynvibe": "LinkedIn strategy · Dynvibe", "de leads": "leads",
"Refonte + LinkedIn · Dynvibe": "Redesign + LinkedIn · Dynvibe",
"nouveaux clients par mois": "new clients per month", "marques étudiées": "brands studied",
"Social intelligence · 8 pays": "Social intelligence · 8 countries", "posts créés": "posts created",
# projects
"Des projets réels,": "Real projects,", "de l'insight au résultat.": "from insight to results.",
"Refonte du site et stratégie LinkedIn : de l'expertise invisible à 4 nouveaux clients par mois.":
 "Website redesign and LinkedIn strategy: from invisible expertise to 4 new clients a month.",
"Le site n'expliquait pas l'offre. J'ai mené le projet de A à Z : Google Analytics, enquête clients, benchmark, refonte UX/UI sur Figma, puis une stratégie LinkedIn.":
 "The website didn't explain the offer. I led the project end to end: Google Analytics, customer survey, benchmark, UX/UI redesign in Figma, then a LinkedIn strategy.",
"trafic": "traffic", "clients / mois": "clients / month", "Lire l'étude de cas →": "Read the case study →",
"Sessions 19 s → refonte": "19 s sessions → redesign",
"Concept produit · E-commerce circulaire": "Product concept · Circular e-commerce",
"Une app et un dashboard pour donner une seconde vie aux vêtements.": "An app and a dashboard to give clothes a second life.",
"Invendus et pièces défectueuses revendus en Click & Collect. Côté client, une app mobile. Côté marque, un dashboard : ventes, entonnoir, stocks, qualité, CO₂ évité. Les deux sont en ligne.":
 "Unsold and defective items resold through Click & Collect. For customers, a mobile app. For the brand, a dashboard: sales, funnel, stock, quality, CO₂ avoided. Both are live.",
"Ouvrir l'app ↗": "Open the app ↗", "Ouvrir le dashboard ↗": "Open the dashboard ↗",
"Projet conceptuel, non affilié à Zara. Données prototype.": "Concept project, not affiliated with Zara. Prototype data.",
"Une référence à 22,7 % de retours : trouver la cause, tester, mesurer.": "One product with a 22.7% return rate: find the cause, test, measure.",
"Les verres « non teintés » étaient mal compris avant l'achat. Diagnostic (Google Analytics, Hotjar, Shopify), hypothèse, nouvelle information produit testée en A/B.":
 "“Untinted” lenses were misunderstood before purchase. Diagnosis (Google Analytics, Hotjar, Shopify), hypothesis, new product information A/B tested.",
"Lunettes · modèle": "Sunglasses · model", "verres non teintés": "untinted lenses", "ⓘ Verres non teintés": "ⓘ Untinted lenses",
"Taux de retour": "Return rate", "Gris : avant · orange : après optimisation": "Grey: before · orange: after optimisation",
"22,7 %": "22.7%", "5,3 %": "5.3%", "75 %": "75%", "83 %": "83%",
"Comprendre les consommateurs dans leur contexte culturel : 39+ marques, 8 pays.": "Understanding consumers in their cultural context: 39+ brands, 8 countries.",
"Social listening et données de recherche, décodés avec des analystes natifs, pour L'Oréal, Laneige, Sanofi, Ubisoft, Bonduelle et Twinings.":
 "Social listening and search data, decoded with native analysts, for L'Oréal, Laneige, Sanofi, Ubisoft, Bonduelle and Twinings.",
"8 pays analysés": "8 countries analysed",
"Contenu · Social media": "Content · Social media",
"100+ posts créés pour Coca-Cola, Pringles, Cepsa et WeCasablanca.": "100+ posts created for Coca-Cola, Pringles, Cepsa and WeCasablanca.",
"Des concepts pensés pour un moment (l'Aïd, une édition limitée, la prévention routière), en darija et en français, pilotés par KPI.":
 "Concepts built for a moment (Eid, a limited edition, road safety), in Darija and French, driven by KPIs.",
"Voir les posts →": "See the posts →",
"Post Coca-Cola Maroc · Aïd": "Coca-Cola Morocco post · Eid", "Coca-Cola Maroc · Aïd": "Coca-Cola Morocco · Eid",
"Post Pringles Maroc · Cheese & Onion": "Pringles Morocco post · Cheese & Onion", "Pringles Maroc · Cheese & Onion": "Pringles Morocco · Cheese & Onion",
"Post Pringles Maroc · Passport": "Pringles Morocco post · Passport", "Pringles Maroc · Passport": "Pringles Morocco · Passport",
"Vidéo Coca-Cola Maroc Ultimate": "Coca-Cola Morocco Ultimate video", "Coca-Cola Maroc · Ultimate": "Coca-Cola Morocco · Ultimate",
"Post Cepsa Maroc · Prévention": "Cepsa Morocco post · Road safety", "Cepsa Maroc · Prévention": "Cepsa Morocco · Road safety",
"Post WeCasablanca": "WeCasablanca post",
"Audit SEO et plan d'action": "SEO audit and action plan",
"Audit SEO de 11 agences et plan d'action": "SEO audit of 11 agencies and action plan",
"Semrush, maillage, balises, Open Graph, vitesse.": "Semrush, internal linking, tags, Open Graph, speed.",
"Lire →": "Read →", "Écran Fitness Park en club": "Fitness Park screen in a club",
"50 écrans, une audience active, une activation mesurée.": "50 screens, an active audience, a measured activation.",
# lab
"Lab · automatisation": "Lab · automation", "Des workflows qui": "Workflows that", "tournent seuls.": "run on their own.",
"Nouvelle commande": "New order", "Webhook reçu": "Webhook received", "Client identifié": "Customer identified", "Message préparé": "Message prepared",
"Message client": "Customer message",
"Merci pour votre commande #{n} ! Elle est confirmée et sera expédiée sous 48 h.": "Thanks for your order #{n}! It's confirmed and will ship within 48 h.",
"Merci pour votre commande #1042 ! Elle est confirmée et sera expédiée sous 48 h.": "Thanks for your order #1042! It's confirmed and will ship within 48 h.",
"Mesure": "Tracking", "Confirmations de commande": "Order confirmations", "Relances clients": "Customer follow-ups",
"Retargeting sur événements": "Event-based retargeting",
"Exemple animé, inspiré des workflows mis en place chez Vuarnet.": "Animated example, inspired by the workflows set up at Vuarnet.",
# method
"Méthode": "Method", "Pas des tâches.": "Not tasks.", "Une démarche.": "A method.",
"Observer": "Observe", "Analytics, comportements, verbatims, recherches.": "Analytics, behaviour, verbatims, searches.",
"Comprendre": "Understand", "Le parcours, le produit, le contexte du marché.": "The journey, the product, the market context.",
"Formuler": "Hypothesise", "Une hypothèse : la cause, pas le symptôme.": "A hypothesis: the cause, not the symptom.",
"Tester": "Test", "A/B tests, prototypes, variantes.": "A/B tests, prototypes, variants.",
"Mesurer": "Measure", "Des KPIs fixés dès le départ.": "KPIs set from day one.",
# stack
"Les outils,": "The tools,", "groupés par usage.": "grouped by use.",
"Mesurer, croiser les sources, décider.": "Measure, cross sources, decide.",
"Parcours d'achat, fiches produit, relation client.": "Purchase journey, product pages, customer relationship.",
"Automatisation & tracking": "Automation & tracking",
"Faire circuler la donnée, sans tâches manuelles.": "Move data around, without manual tasks.",
"Être trouvé, être compris.": "Be found, be understood.",
# certs
"IA, data, e-commerce": "AI, data, e-commerce", "et marketing digital.": "and digital marketing.",
"Certificat Anthropic": "Anthropic certificate", "Vérifier ↗": "Verify ↗",
"Voir toutes les certifications (10)": "See all certifications (10)",
"IBM Data Analyst · Professional Certificate (9 cours)": "IBM Data Analyst · Professional Certificate (9 courses)",
"Certificat IBM Data Analyst · Professional Certificate (9 cours)": "IBM Data Analyst · Professional Certificate (9 courses)",
# path
"Expériences": "Experience", "et formation.": "and education.",
"Oct. 2024 → sept. 2025": "Oct. 2024 → Sept. 2025", "Avr. → sept. 2024": "Apr. → Sept. 2024",
"Mars → août 2023 · freelance 2026": "Mar. → Aug. 2023 · freelance 2026",
"Assistant Chef de Projet E-commerce & Growth": "Assistant Project Manager, E-commerce & Growth",
"Analyse e-commerce, optimisation UX et A/B testing, insights marché, marketing automation.": "E-commerce analysis, UX optimisation and A/B testing, market insights, marketing automation.",
"Assistant Chef de Projet Marketing & Sales": "Assistant Project Manager, Marketing & Sales",
"Social intelligence pour 39+ marques dans 8 pays. Refonte du site et stratégie LinkedIn : +34 % de trafic, +27 % de leads.":
 "Social intelligence for 39+ brands in 8 countries. Website redesign and LinkedIn strategy: +34% traffic, +27% leads.",
"Marketing digital, contenu, SEO & média": "Digital marketing, content, SEO & media",
"100+ posts créés, audit et plan SEO, puis en freelance : media planning DOOH et pitchs de plateformes.":
 "100+ posts created, SEO audit and plan, then freelance: DOOH media planning and platform pitches.",
"ESCA École de Management": "ESCA School of Management",
# contact
"Parlons de votre prochain": "Let's talk about your next", "problème business.": "business problem.",
"Je cherche un CDI en marketing digital, data et e-commerce.": "I'm looking for a full-time role in digital marketing, data and e-commerce.",
"© 2026 Nezar Khazri · Marketing digital, data & e-commerce": "© 2026 Nezar Khazri · Digital marketing, data & e-commerce",
# case template
"← Tous les projets": "← All projects", "Contexte": "Context", "Le problème": "The problem",
"Ce que j'ai fait": "What I did", "Résultat": "Result", "Projet suivant": "Next project",
"Exemple présenté sans données confidentielles client.": "Example shown without confidential client data.",
# case: SEO
"Audit SEO concurrentiel et plan d'action pour le site d'une agence": "Competitive SEO audit and action plan for an agency website",
"Audit SEO concurrentiel et plan d'action pour le site d'une agence · Nezar Khazri": "Competitive SEO audit and action plan for an agency website · Nezar Khazri",
"11 agences benchmarkées en UX et mots-clés, puis un plan d'action technique et éditorial.": "11 agencies benchmarked on UX and keywords, then a technical and editorial action plan.",
"agences auditées": "agencies audited", "réseaux internationaux": "international networks",
"Marcom Edge préparait un nouveau site et voulait remonter sur « agence marketing digital Casablanca ».":
 "Marcom Edge was preparing a new website and wanted to rank higher for “digital marketing agency Casablanca”.",
"Les concurrents les mieux classés reliaient leurs projets entre eux et soignaient titres, méta-descriptions et mots-clés.":
 "The best-ranked competitors linked their projects together and took care of titles, meta descriptions and keywords.",
"Structure, première interface, maillage interne de 11 agences.": "Structure, first screen, internal linking of 11 agencies.",
"Mots-clés": "Keywords", "Mots-clés positionnés et trafic par pays (Semrush).": "Ranked keywords and traffic by country (Semrush).",
"Architecture de 7 réseaux internationaux.": "Architecture of 7 international networks.",
"Plan d'action": "Action plan",
"Template testée (GTmetrix), bilingue, maillage, backlinks, sitemap, Search Console, balises, Open Graph, WebP.":
 "Tested template (GTmetrix), bilingual, internal linking, backlinks, sitemap, Search Console, tags, Open Graph, WebP.",
"Un plan d'action priorisé, de la technique aux propositions de conversion (CTA, chatbot, blog longue traîne).":
 "A prioritised action plan, from technical fixes to conversion ideas (CTAs, chatbot, long-tail blog).",
# case: insights
"Comprendre les consommateurs dans leur contexte culturel, sur 8 pays": "Understanding consumers in their cultural context, across 8 countries",
"Comprendre les consommateurs dans leur contexte culturel, sur 8 pays · Nezar Khazri": "Understanding consumers in their cultural context, across 8 countries · Nezar Khazri",
"Social listening et données de recherche pour 39+ marques, de L'Oréal à Ubisoft.": "Social listening and search data for 39+ brands, from L'Oréal to Ubisoft.",
"marques": "brands", "pays": "countries", "secteurs": "sectors",
"Dynvibe aide les équipes marketing à comprendre comment les consommateurs parlent d'une marque, d'un produit ou d'un usage.":
 "Dynvibe helps marketing teams understand how consumers talk about a brand, a product or a use.",
"Une mention seule ne dit rien : il faut comprendre dans quelle situation elle apparaît, et si une tendance est partagée ou locale.":
 "A mention alone says nothing: you need to understand the situation it appears in, and whether a trend is shared or local.",
"Partir de la décision que l'étude doit éclairer.": "Start from the decision the study must inform.",
"Données": "Data", "Croiser social listening (Radarly) et données de recherche (Trajaan, Google Trends, Baidu).": "Cross social listening (Radarly) with search data (Trajaan, Google Trends, Baidu).",
"Sens": "Meaning", "Revenir aux verbatims, confronter l'analyse aux analystes natifs.": "Go back to verbatims, challenge the analysis with native analysts.",
"Recommandation": "Recommendation", "Positionnement, innovation produit, activation de marque.": "Positioning, product innovation, brand activation.",
"Des études pour L'Oréal, Laneige, Sanofi, Ubisoft, Bonduelle et Twinings.": "Studies for L'Oréal, Laneige, Sanofi, Ubisoft, Bonduelle and Twinings.",
# case: content
"100+ posts créés pour Coca-Cola, Pringles, Cepsa et WeCasablanca": "100+ posts created for Coca-Cola, Pringles, Cepsa and WeCasablanca",
"100+ posts créés pour Coca-Cola, Pringles, Cepsa et WeCasablanca · Nezar Khazri": "100+ posts created for Coca-Cola, Pringles, Cepsa and WeCasablanca · Nezar Khazri",
"Lignes éditoriales, plannings bilingues et visuels pour des marques au Maroc.": "Editorial lines, bilingual calendars and visuals for brands in Morocco.",
"langues : darija et français": "languages: Darija and French",
"Des marques qui publient régulièrement, en darija et en français, avec un objectif mesurable.": "Brands that post regularly, in Darija and French, with a measurable goal.",
"Chaque post devait servir un objectif : notoriété, interactions ou conversion, au bon moment (Aïd, lancements, éditions limitées).":
 "Every post had to serve a goal: awareness, engagement or conversion, at the right moment (Eid, launches, limited editions).",
"Ligne éditoriale": "Editorial line", "Axes de contenu, ton, rythme de publication.": "Content pillars, tone, posting rhythm.",
"Plannings mensuels bilingues, validés avec le client.": "Monthly bilingual calendars, approved with the client.",
"Création": "Creation", "Concepts, visuels, légendes, hashtags.": "Concepts, visuals, captions, hashtags.",
"Pilotage": "Steering", "Framework KPI : notoriété → interactions → conversions.": "KPI framework: awareness → engagement → conversions.",
"Plus de 100 posts créés pour des marques comme Coca-Cola Maroc, Pringles Maroc, Cepsa Maroc et WeCasablanca.":
 "More than 100 posts created for brands such as Coca-Cola Morocco, Pringles Morocco, Cepsa Morocco and WeCasablanca.",
# case: dynvibe
"Refonte du site et stratégie LinkedIn : de l'expertise invisible à 4 nouveaux clients par mois · Nezar Khazri":
 "Website redesign and LinkedIn strategy: from invisible expertise to 4 new clients a month · Nezar Khazri",
"Refonte du site et stratégie LinkedIn : de l'expertise invisible à 4 nouveaux clients par mois":
 "Website redesign and LinkedIn strategy: from invisible expertise to 4 new clients a month",
"Un site qui n'expliquait pas l'offre. Audit, benchmark, refonte UX/UI sur Figma, puis une stratégie LinkedIn.":
 "A website that didn't explain the offer. Audit, benchmark, UX/UI redesign in Figma, then a LinkedIn strategy.",
"de trafic sur le site": "site traffic", "nouveaux clients / mois": "new clients / month",
"Dynvibe est une agence de social intelligence. En arrivant sur son site, on comprenait qu'il s'agissait d'une agence d'études, mais pas ce qu'elle fait exactement. Je l'ai repéré dès mon arrivée, dès le premier titre de la page d'accueil.":
 "Dynvibe is a social intelligence agency. Landing on its website, you understood it was a research agency, but not what it actually does. I spotted it as soon as I joined, from the very first headline on the homepage.",
"Les clients arrivés par le site le confirmaient : à la première visite, ils ne comprenaient pas l'offre. Google Analytics montrait des sessions courtes (19 s en organic social, 50 s en organique), un faible engagement et un problème d'indexation de la page d'accueil.":
 "Clients who came through the website confirmed it: on their first visit, they didn't understand the offer. Google Analytics showed short sessions (19 s from organic social, 50 s from organic search), low engagement and a homepage indexing issue.",
"Google Analytics, enquête clients, benchmark (Spate, Semantiweb), diagramme d'Ishikawa.": "Google Analytics, customer survey, benchmark (Spate, Semantiweb), Ishikawa diagram.",
"Contenu": "Content", "Écrit avec les sales, le marketing et la direction générale, produit par produit.": "Written with sales, marketing and senior management, product by product.",
"Wireframes puis prototype UX/UI sur Figma, desktop et mobile, intégré avec l'équipe tech.": "Wireframes then a UX/UI prototype in Figma, desktop and mobile, built with the tech team.",
"Une stratégie LinkedIn pour amener des prospects qualifiés vers le nouveau site.": "A LinkedIn strategy to bring qualified prospects to the new website.",
"Après la refonte et la stratégie LinkedIn : +34 % de trafic, 127 000 impressions LinkedIn, +27 % de leads et 4 nouveaux clients par mois.":
 "After the redesign and the LinkedIn strategy: +34% traffic, 127,000 LinkedIn impressions, +27% leads and 4 new clients a month.",
# case: fitness
"Fitness Park Media Network : vendre une audience active aux marques": "Fitness Park Media Network: selling an active audience to brands",
"Fitness Park Media Network : vendre une audience active aux marques · Nezar Khazri": "Fitness Park Media Network: selling an active audience to brands · Nezar Khazri",
"50 écrans, 2 marques maximum par boucle, une expérience de marque mesurée.": "50 screens, 2 brands max per loop, a measured brand experience.",
"Média · DOOH": "Media · DOOH", "écrans": "screens", "visites par mois": "visits per month",
"Un réseau de salles de sport avec une audience jeune et captive, à proposer aux annonceurs.": "A gym network with a young, captive audience, to offer to advertisers.",
"Il fallait rendre l'offre concrète : audience, format, exclusivité, mesure.": "The offer had to be made concrete: audience, format, exclusivity, measurement.",
"8 clubs, 35 000+ membres actifs, 76 % de 18-34 ans.": "8 clubs, 35,000+ active members, 76% aged 18-34.",
"Spot de 15 s, boucle de 45 s, 2 marques maximum.": "15 s spot, 45 s loop, 2 brands max.",
"Expérience": "Experience", "Sampling, défis, récompenses, QR codes.": "Sampling, challenges, rewards, QR codes.",
"Preuve de diffusion, check-ins par âge, genre, heures de pointe.": "Proof of play, check-ins by age, gender, peak hours.",
"Une proposition commerciale complète, du DOOH à l'activation en club.": "A complete commercial proposal, from DOOH to in-club activation.",
# case: vuarnet (body comes from vuarnet.py)
"De l'acquisition à la fidélisation : repenser l'expérience e-commerce chez Vuarnet": "From acquisition to retention: rethinking the e-commerce experience at Vuarnet",
"De l'acquisition à la fidélisation : repenser l'expérience e-commerce chez Vuarnet · Nezar Khazri": "From acquisition to retention: rethinking the e-commerce experience at Vuarnet · Nezar Khazri",
"Chef de Projet Marketing et E-commerce chez Vuarnet : acquisition, merchandising, conversion, CRM et IA. −76,7 % de retours sur un modèle de lunettes.":
 "Marketing & E-commerce Project Manager at Vuarnet: acquisition, merchandising, conversion, CRM and AI. −76.7% returns on one eyewear model.",
"Chef de Projet Marketing et E-commerce": "Marketing & E-commerce Project Manager",
"Acquisition digitale, merchandising, optimisation de la conversion, CRM et fidélisation. −76,7 % de retours sur un modèle.": "Digital acquisition, merchandising, conversion optimisation, CRM and retention. −76.7% returns on one model.",
"La météo change à Chamonix. n8n récupère la prévision, applique les règles, et Klaviyo envoie la bonne recommandation au bon segment. La mesure suit chaque événement.":
 "The weather changes in Chamonix. n8n picks up the forecast, applies the rules, and Klaviyo sends the right recommendation to the right segment. Tracking follows every event.",
"Prévision du jour": "Today's forecast", "Prévision reçue": "Forecast received", "Segment identifié": "Segment identified", "Contenu préparé": "Content prepared", "E-mail personnalisé": "Personalised email",
"La neige renvoie la lumière. Nos verres Skilynx sont faits pour ça.": "Snow throws light back. Our Skilynx lenses are made for it.",
"Grand soleil sur la baie : l'éblouissement en moins avec Blue Polarlynx.": "Bright sun on the bay, minus the glare, with Blue Polarlynx.",
"En altitude, la lumière change de catégorie. Découvrez la collection Glacier.": "At altitude, light is another matter. Discover the Glacier collection.",
"Marketing contextuel": "Contextual marketing", "Commandes correctrices": "Prescription orders", "Fidélisation CRM": "CRM retention", "Clienteling VIP": "VIP clienteling", "Analyse des avis": "Review analysis",
# case: zara
"Zara Rewear : une app et un dashboard pour donner une seconde vie aux vêtements": "Zara Rewear: an app and a dashboard to give clothes a second life",
"Zara Rewear : une app et un dashboard pour donner une seconde vie aux vêtements · Nezar Khazri": "Zara Rewear: an app and a dashboard to give clothes a second life · Nezar Khazri",
"Un concept de commerce circulaire : une app mobile en Click & Collect et un dashboard de pilotage, prototypés et mis en ligne.":
 "A circular commerce concept: a Click & Collect mobile app and a management dashboard, prototyped and published online.",
"produits en ligne : app + dashboard": "live products: app + dashboard",
"Voir l'app mobile ↗": "See the mobile app ↗", "Voir le dashboard ↗": "See the dashboard ↗",
"Les invendus et les pièces légèrement défectueuses finissent souvent hors du circuit de vente. Le concept : les revendre via un parcours dédié, sous la marque.":
 "Unsold and slightly defective items often end up outside the sales channel. The concept: resell them through a dedicated journey, under the brand.",
"Il fallait penser les deux côtés : l'expérience client (trouver, réserver, retirer en magasin) et le pilotage (ventes, stocks, qualité, impact environnemental).":
 "Both sides had to be designed: the customer experience (find, reserve, pick up in store) and management (sales, stock, quality, environmental impact).",
"App mobile": "Mobile app",
"Collections Homme et Femme, badges « défectueux » ou « invendu », description du défaut, favoris, magasins, retrait en Click & Collect.":
 "Men and Women collections, “defective” or “unsold” badges, defect description, favourites, stores, Click & Collect pick-up.",
"Performance commerciale, entonnoir d'acquisition, revenus, stocks, qualité et défauts, impact environnemental.": "Sales performance, acquisition funnel, revenue, stock, quality and defects, environmental impact.",
"Le CO₂ évité et les déchets textiles évités, affichés côté client comme côté pilotage.": "CO₂ and textile waste avoided, shown to customers and in the dashboard.",
"Mise en ligne": "Launch", "Les deux prototypes sont déployés sur Vercel et navigables.": "Both prototypes are deployed on Vercel and can be browsed.",
"Un concept complet et navigable, de l'expérience client aux KPIs de pilotage. Projet conceptuel, non affilié à Zara : les données du dashboard sont des données prototype.":
 "A complete, browsable concept, from customer experience to management KPIs. Concept project, not affiliated with Zara: the dashboard data is prototype data.",
}
KEEP = {'2023','2024','2026','2024–2025','DOOH','SEO','Audit & roadmap','Marketing automation','Data','Consumer insights','Social media','E-commerce','CRO','Web','Growth','LinkedIn'}
T['Média'] = 'Media'
T.update({'Diagnostic': 'Diagnosis', 'Planning': 'Calendar', 'Benchmark UX': 'UX benchmark'})
# KPI numbers with French spacing
NUM = [("+34 %", "+34%"), ("+27 %", "+27%"), ("100 %", "100%"), ("127 K", "127K"), ("300 K+", "300K+")]
ATTRS = ('alt', 'content', 'aria-label', 'title', 'data-0', 'data-1', 'data-2', 'data-label', 'data-suf')
missing = set()

def tr(s):
    k = html.unescape(s).strip()
    if not k: return s
    if k.startswith('Certificat ') and k not in T: k = k[11:] + ' certificate'
    if k in T: v = T[k]
    elif ' · ' in k and all(x in T or not re.search(r'[a-zA-Z]', x) or x in KEEP for x in k.split(' · ')):
        v = ' · '.join(T.get(x, x) for x in k.split(' · '))
    else:
        v = k
        for a, b in NUM: v = v.replace(a, b)
        if v == k and re.search(r'[éèàçù]|\b(de|des|le|la|les|et|pour|une|un)\b', k): missing.add(k)
    lead = s[:len(s) - len(s.lstrip())]; trail = s[len(s.rstrip()):]
    return lead + html.escape(v, quote=False) + trail

BI = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bi_en.json')))
def translate(doc, fr_path, en_path, depth):
    out = []
    doc = re.sub(r'<!--BI:(\w+)-->.*?<!--/BI-->', r'<!--SLOT:\1-->', doc, flags=re.S)
    for part in re.split(r'(<script.*?</script>|<style.*?</style>|<[^>]+>)', doc, flags=re.S):
        if part.startswith('<script') or part.startswith('<style'): out.append(part); continue
        if part.startswith('<'):
            part = re.sub(r'\b(%s)="([^"]*)"' % '|'.join(ATTRS),
                          lambda m: f'{m.group(1)}="{html.escape(html.unescape(tr(m.group(2))), quote=True)}"' if m.group(1) != 'data-suf' else m.group(0).replace(' %', '%').replace(' K', 'K'), part)
            out.append(part)
        else:
            out.append(tr(part))
    d = re.sub(r'<!--SLOT:(\w+)-->', lambda m: BI[m.group(1)], ''.join(out))
    d = d.replace('<html lang="fr">', '<html lang="en">')
    d = d.replace('"jobTitle": "Chef de Projet Marketing Digital & Data"', '"jobTitle": "Digital Marketing & Data Project Manager"')
    # assets go one level up
    d = re.sub(r'(src|href|poster|data-portrait|data-src)="((?:\.\./)*)(assets/|styles\.css|main\.js|vuarnet\.css|vuarnet\.js|xp\.css|xp\.js|cv/)', lambda m: f'{m.group(1)}="../{m.group(2)}{m.group(3)}', d)
    d = re.sub(r'srcset="([^"]*)"', lambda m: 'srcset="' + re.sub(r'((?:\.\./)*)assets/', r'../\1assets/', m.group(1)) + '"', d)
    d = d.replace('/assets/og.png', '/assets/og-en.png').replace('cv/Nezar-Khazri-CV-FR.pdf', 'cv/Nezar-Khazri-CV-EN.pdf')  # English CV
    # canonical / og url
    d = d.replace(f'<link rel="canonical" href="{DOMAIN}{fr_path}">', f'<link rel="canonical" href="{DOMAIN}/en{fr_path}">')
    d = d.replace(f'<meta property="og:url" content="{DOMAIN}{fr_path}">', f'<meta property="og:url" content="{DOMAIN}/en{fr_path}"><meta property="og:locale" content="en_GB">')
    # language switch: EN active, link back to FR page
    back = '../' * (depth + 1) + ('index.html' if fr_path == '/' else fr_path.lstrip('/') + '.html')
    d = re.sub(r'<a class="lang" href="[^"]*" hreflang="en"[^>]*><b>FR</b><span>EN</span></a>',
               f'<a class="lang" href="{back}" hreflang="fr" aria-label="Version française"><span>FR</span><b>EN</b></a>', d)
    os.makedirs(os.path.dirname(en_path), exist_ok=True)
    open(en_path, 'w').write(d)

translate(open(f'{OUT}/index.html').read(), '/', f'{OUT}/en/index.html', 0)
for f in sorted(glob.glob(f'{OUT}/cas/*.html')):
    slug = os.path.basename(f)[:-5]
    translate(open(f).read(), f'/cas/{slug}', f'{OUT}/en/cas/{slug}.html', 1)
if missing:
    print('UNTRANSLATED:'); [print(' -', m) for m in sorted(missing)]
print('en built')
