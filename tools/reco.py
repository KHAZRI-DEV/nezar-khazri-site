"""Accueil : recommandations LinkedIn. Citations lues telles quelles, jamais traduites ni corrigées."""
from vuarnet import t, raw, attr
A = 'assets'
# photo, nom, profil, poste, contexte, date ISO, date affichée, logo ou None, organisation, langue de la citation, extrait, texte complet
REC = [
 ('nicolas', 'Nicolas Guillemot', 'nguillemot', ('Fondateur et CEO de Dynvibe', 'Founder and CEO of Dynvibe'), ('Équipe marketing', 'Marketing team'), '2024-10-18', ('18 octobre 2024', '18 October 2024'), 'dynvibe', 'Dynvibe', 'fr',
  "Garde cette créativité et ta force de proposition qui t’épauleront dans tes futures expériences professionnelles.",
  "Merci Nezar ! C’était un réel plaisir de t’accueillir pendant ton stage au sein de l’équipe Marketing de Dynvibe. Avec ta belle énergie et ton attitude constamment positive, tu as su rapidement t’intégrer et a fait preuve d’autonomie et d’une grande capacité d’adaptation. Garde cette créativité et ta force de proposition qui t’épauleront dans tes futures expériences professionnelles. Good luck 😉"),
 ('el-khalil', 'El Khalil EL MOUNTASSIR, PhD', 'elkhalilelmountassir', ('Enseignant et chercheur en marketing digital', 'Digital marketing lecturer and researcher'), ('Mon professeur', 'My professor'), '2024-01-23', ('23 janvier 2024', '23 January 2024'), None, 'Mundiapolis', 'fr',
  "Profil sérieux et engagé avec un background très riche en marketing digital", None),
 ('taha', 'Taha Khazri', 'tahakhazri', ('Senior Manager Customer Experience EU/APAC · Amazon', 'Senior Manager Customer Experience EU/APAC · Amazon'), ('Mon frère et mentor', 'My brother and mentor'), '2023-05-26', ('26 mai 2023', '26 May 2023'), 'amazon', 'Amazon', 'en',
  "Nezar is a true resilient natural leader with fast learning abilities.",
  "Nezar is a true resilient natural leader with fast learning abilities.  As a brother I witnessed his continuous growth and can speak of his true abilities to roll up his sleeves and ship results.  Combined with his curiosity, Nezar has a great trajectory ahead of him and on a long successful trajectory!"),
]
X = 'target="_blank" rel="noopener noreferrer"'
def recos():
    c = ''
    for ph, n, u, job, ctx, iso, d, lo, org, lang, ex, full in REC:
        logo = f'<img class="x-rl" src="{A}/logos/{lo}.webp" alt="{org}" loading="lazy">' if lo else f'<span class="x-rl">{org}</span>'
        q = f'<p class="ex">{ex}</p><p class="full">{full}</p>' if full else f'<p>{ex}</p>'
        b = f'<button type="button" aria-expanded="false" aria-controls="rq-{ph}" data-a="{attr("Lire la suite", "Read more")}" data-b="{attr("Réduire", "Show less")}">{t("Lire la suite", "Read more")}</button>' if full else ''
        c += f'''<article class="x-rc rv"><header><span class="x-rp"><img src="{A}/recommendations/{ph}.jpg" alt="{attr("Portrait de " + n, "Portrait of " + n)}" width="152" height="152" loading="lazy"></span>
      <div><h3><a href="https://www.linkedin.com/in/{u}/" {X}>{n}</a></h3><p>{t(*job)}</p><small>{t(*ctx)}</small></div>{logo}</header>
    <div class="x-rq"><blockquote id="rq-{ph}" lang="{lang}">{q}</blockquote>{b}</div><time datetime="{iso}">{t(*d)}</time></article>'''
    return f'''<div class="head rv"><span class="kick">{t('Recommandations LinkedIn', 'LinkedIn recommendations')}</span><h2>{t('Mon travail,', 'What it’s like')} <em>{t('vu par eux.', 'to work with me.')}</em></h2></div>
  <div class="x-rec">{c}</div>
  <a class="more rv" href="https://www.linkedin.com/in/nezar-khazri/details/recommendations/" {X}>{t('Voir les recommandations sur LinkedIn', 'See the recommendations on LinkedIn')} ↗</a>'''
