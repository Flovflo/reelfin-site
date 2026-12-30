#!/usr/bin/env python3
"""Render the static marketing pages and release history; no build service or dependencies needed."""
from pathlib import Path
from html import escape
import json
from build_guides import GUIDES, render_guide
from build_companion import render_companion
from build_updates import render_updates, LABELS

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://reelfin.flowly.ovh/'
STORE = 'https://apps.apple.com/app/reelfin/id6762079357'
DOWNLOAD = '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M24 6v25m-9-9 9 9 9-9M10 32v9h28v-9" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICONS = {
 'mobile': '<rect x="5" y="5" width="20" height="31" rx="3"/><path d="M12 31h6"/><rect x="27" y="13" width="12" height="25" rx="2"/>',
 'tv': '<rect x="3" y="6" width="36" height="24" rx="3"/><path d="M15 36h12m-6-6v6"/>',
 'mac': '<rect x="7" y="6" width="28" height="23" rx="2"/><path d="m7 29-4 7h36l-4-7M17 33h8"/>'
}
COPY = {
'en': {
 'skip':'Skip to content', 'nav':'Primary navigation', 'app':'The app', 'faq':'FAQ', 'menu':'Open navigation',
 'path':'index.html', 'prefix':'', 'title':'ReelFin – Free Jellyfin player for iPhone, iPad and Apple TV',
 'description':'Download movies and episodes from your Jellyfin server to watch offline on iPhone or iPad. Resume on Apple TV with ReelFin, a free Jellyfin client.',
 'tagline':'Free Jellyfin player',
 'intro':'Download an episode from your Jellyfin server. Watch offline on iPhone or iPad, then reconnect and finish it on Apple TV.',
 'download':'Download', 'downloadfull':'Download on the App Store', 'preview':'View player',
 'tour':'Inside ReelFin', 'credit':'Demo library · Content not included',
 'previous':'Previous screenshot', 'next':'Next screenshot', 'close':'Close', 'enlarge':'Enlarge',
 'scenes':[
  ('Player','iPhone','Tap the screen while watching to bring up the controls and skip ten seconds in either direction.'),
  ('Series','Apple TV','The Resume button on a series page shows which season and episode you were watching.'),
  ('Resume','iPhone','The film details show the position saved on your server.'),
  ('Episodes','iPad','Browse episodes by season just below the series synopsis.')
 ],
 'guide':'Install the plugin', 'guideText':'Run a Jellyfin server? Prepare resume points for compatible MP4 files with the optional Companion plugin.',
 'player':'The player', 'playerTitle':'Less waiting. More watching.',
 'playerBody':'Missed a line? Jump back ten seconds. ReelFin can replay a scene from its cache without fetching it again from your server.',
 'playerAlt':'ReelFin playback settings on iPhone 18 Pro Max', 'notes':'Explore version 1.0.6',
 'downloads':'Watch offline.',
 'downloadsbody':'Download compatible Jellyfin titles on iPhone or iPad. When you reconnect, ReelFin sends your progress back to Jellyfin.',
 'phonealt':'Home on iPhone 18 Pro Max with the Continue Watching row',
 'duotitle':'Open or closed.',
 'duobody':'Browse your library on the large inner display. Close your iPhone Duo and pick up the episode on the outer screen.',
 'duoalt':'A series page on the outer display of iPhone Duo',
 'tvtitle':'Jellyfin on Apple TV.',
 'tvbody':'ReelFin can start preparing your next scene as soon as you highlight a title on Apple TV. Compatible videos play directly without transcoding.',
 'tvalt':'ReelFin Home on Apple TV with films and shows to resume',
 'everywhere':'Compatibility', 'macAvailability':'macOS 26+ · Jellyfin', 'faqtitle':'Common questions',
 'closing':'Your library awaits.', 'closingbody':'The current release requires access to a Jellyfin server.',
 'questions':[
  ('How do I connect my Jellyfin library?', 'Enter the server address and sign in. On Apple TV you can also use Quick Connect if enabled on your server. You need an account on a Jellyfin server that you have permission to use.'),
  ('When can I use Plex?', 'Plex support is coming to iPhone, iPad and Apple TV. You will be able to link a Plex account with a code, choose a server with a direct HTTPS connection and switch between profiles in Settings. The current App Store version supports Jellyfin.'),
  ('What is ReelFin Companion?', 'An optional Jellyfin plugin that helps ReelFin locate resume points in supported MP4, M4V and MOV files. <a href="companion/">See the installation guide</a>.'),
  ('Does ReelFin include movies or shows?', 'No. You bring your library. The screenshots and poster artwork on this page use a fictional demonstration collection. No movies or shows are supplied with the app.'),
  ('Will every file Direct Play?', 'Direct Play depends on the file, codecs, subtitles and device. ReelFin uses native Apple playback, and Jellyfin can remux or transcode. The upcoming Plex integration will play compatible single-part originals with supported embedded tracks. Plex transcoding and external subtitles are outside this first release.'),
  ('Can I watch offline?', 'On iPhone and iPad, you can download compatible titles when your Jellyfin account allows downloads. File compatibility and available storage still apply. Downloads are unavailable for Plex and on Apple TV.'),
  ('How does ReelFin handle privacy?', 'Your session token is stored in Apple Keychain. ReelFin does not sell your personal data or use cross-app tracking. Optional crash diagnostics may be enabled in a production build. <a href="{prefix}privacy.html">Read the privacy policy</a>.'),
  ('Is ReelFin available on Mac?', 'The Mac version supports Jellyfin. Plex support is planned for iPhone, iPad and Apple TV.')
 ],
 'support':'Support', 'beta':'Join the beta', 'privacy':'Privacy', 'terms':'Terms',
 'applecredit':'Apple, Apple TV, iPhone, iPad, Mac, App Store and TestFlight are trademarks of Apple Inc., registered in the U.S. and other countries.',
 'footer':'An independent player for your libraries. ReelFin is unaffiliated with Jellyfin or Plex.',
 'platformlabel':'Supported platforms'
},
'fr': {
 'skip':'Aller au contenu', 'nav':'Navigation principale', 'app':'L’app', 'faq':'FAQ', 'menu':'Ouvrir la navigation',
 'path':'fr/index.html', 'prefix':'../', 'title':'ReelFin – Lecteur Jellyfin gratuit pour iPhone, iPad et Apple TV',
 'description':'Téléchargez vos films et séries Jellyfin sur iPhone ou iPad pour les regarder hors ligne. Reprenez sur Apple TV avec ReelFin, un lecteur gratuit.',
 'tagline':'Lecteur Jellyfin gratuit',
 'intro':'Téléchargez un épisode depuis votre serveur Jellyfin. Regardez-le hors ligne sur iPhone ou iPad, puis reconnectez-vous pour le finir sur Apple TV.',
 'download':'Télécharger', 'downloadfull':'Télécharger sur l’App Store', 'preview':'Voir le lecteur',
 'tour':'L’app en images', 'credit':'Médiathèque de démonstration · Contenus non inclus',
 'previous':'Capture précédente', 'next':'Capture suivante', 'close':'Fermer', 'enlarge':'Agrandir',
 'scenes':[
  ('Le lecteur','iPhone','Pendant la lecture, touchez l’écran pour afficher les commandes et avancer ou reculer de dix secondes.'),
  ('Les séries','Apple TV','Sur la fiche d’une série, le bouton Reprendre indique la saison et l’épisode en cours.'),
  ('La reprise','iPhone','La fiche du film affiche la position enregistrée sur votre serveur.'),
  ('Les épisodes','iPad','Parcourez les épisodes de chaque saison sous le résumé de la série.')
 ],
 'guide':'Installer l’extension', 'guideText':'Vous gérez un serveur Jellyfin ? Préparez les points de reprise des MP4 compatibles avec cette extension facultative.',
 'player':'Le lecteur', 'playerTitle':'Moins d’attente. Plus de cinéma.',
 'playerBody':'Une réplique vous échappe ? Revenez dix secondes en arrière. ReelFin réutilise les scènes en mémoire pour éviter de les charger à nouveau.',
 'playerAlt':'Menu des réglages dans le lecteur ReelFin sur iPhone 18 Pro Max',
 'notes':'Découvrir la version 1.0.6',
 'downloads':'Même hors connexion.',
 'downloadsbody':'Sur iPhone ou iPad, téléchargez les titres compatibles de votre serveur Jellyfin. À votre retour en ligne, ReelFin transmet votre progression à Jellyfin.',
 'phonealt':'Accueil de ReelFin sur iPhone 18 Pro Max avec la rangée À suivre',
 'duotitle':'Ouvert ou fermé.',
 'duobody':'Parcourez votre médiathèque sur le grand écran intérieur. Une fois l’iPhone Duo refermé, retrouvez votre épisode sur l’écran extérieur.',
 'duoalt':'Fiche de série sur l’écran extérieur de l’iPhone Duo',
 'tvtitle':'Jellyfin sur Apple TV.',
 'tvbody':'Dès que vous sélectionnez un titre sur Apple TV, ReelFin peut préparer la reprise. Sur les fichiers compatibles, la lecture démarre directement, sans conversion.',
 'tvalt':'Accueil de ReelFin sur Apple TV avec les films et séries à reprendre',
 'everywhere':'Compatibilité', 'macAvailability':'macOS 26+ · Jellyfin', 'faqtitle':'Questions fréquentes',
 'closing':'Votre médiathèque vous attend.', 'closingbody':'La version actuelle nécessite un accès à un serveur Jellyfin.',
 'questions':[
  ('Comment connecter ma médiathèque Jellyfin ?', 'Saisissez l’adresse du serveur, puis connectez-vous. Sur Apple TV, vous pouvez aussi utiliser Quick Connect si votre serveur le permet. Vous devez disposer d’un accès à un serveur Jellyfin.'),
  ('Quand pourrai-je utiliser Plex ?', 'Plex arrive sur iPhone, iPad et Apple TV. Vous pourrez associer un compte par code, choisir un serveur accessible en HTTPS direct et changer de profil dans les réglages. La version actuelle sur l’App Store fonctionne avec Jellyfin.'),
  ('À quoi sert ReelFin Companion ?', 'Cette extension facultative pour Jellyfin aide le lecteur à trouver plus vite le point de reprise des fichiers MP4, M4V et MOV compatibles. <a href="companion/">Voir le guide d’installation</a>.'),
  ('ReelFin fournit-il des films ou séries ?', 'Non. Vous apportez votre médiathèque. Les captures et les affiches présentées ici utilisent une collection de démonstration fictive. Aucun film ni aucune série ne sont fournis avec l’app.'),
  ('Tous les fichiers passent-ils en Direct Play ?', 'Direct Play dépend du fichier, des codecs, des sous-titres et de l’appareil. ReelFin utilise la lecture native Apple. Jellyfin peut adapter le conteneur ou transcoder. La première version pour Plex lira les originaux compatibles en un seul fichier, avec leurs pistes intégrées prises en charge. Elle ne proposera ni transcodage Plex ni sous-titres externes.'),
  ('Peut-on regarder hors ligne ?', 'Sur iPhone et iPad, vous pouvez télécharger des titres compatibles si votre compte Jellyfin autorise les téléchargements. La compatibilité et l’espace disponible restent nécessaires. Les téléchargements sont indisponibles sur Plex et sur Apple TV.'),
  ('Comment mes données sont-elles traitées ?', 'Votre jeton de session est conservé dans le trousseau Apple. ReelFin ne vend pas vos données et ne fait pas de suivi entre les apps. Des diagnostics de plantage facultatifs peuvent être activés dans une version de production. <a href="{prefix}privacy.html">Lire la politique de confidentialité (en anglais)</a>.'),
  ('ReelFin est-il disponible sur Mac ?', 'La version Mac prend en charge Jellyfin. La prise en charge de Plex est prévue sur l’iPhone, l’iPad et l’Apple TV.')
 ],
 'support':'Assistance', 'beta':'Rejoindre la bêta', 'privacy':'Confidentialité', 'terms':'Conditions',
 'applecredit':'Apple, Apple TV, iPhone, iPad, Mac, App Store et TestFlight sont des marques d’Apple Inc., déposées aux États-Unis et dans d’autres pays.',
 'footer':'Un lecteur indépendant pour vos médiathèques, sans affiliation avec Jellyfin ni Plex.',
 'platformlabel':'Plateformes compatibles'
}}


def chrome(lang, c, p, section=''):
 home='../' if section else ''
 path=section+'/' if section else ''
 updates=section=='updates'
 current=' aria-current="page"' if updates else ''
 updates_link=f'<a href="{home}updates/"{current}>{LABELS[lang]["nav"]}</a>'
 brand=f'<span class="brand__mark" aria-hidden="true"><img src="{p}assets/media/NEW/reelfin-mark.png" alt="" width="400" height="240"></span><span>ReelFin</span>'
 links=f'''<a href="{home}#story">{c['app']}</a><a href="{home}#duo">iPhone Duo</a><a href="{home}#tvos">Apple TV</a>{updates_link}<a href="{home}#faq">{c['faq']}</a>'''
 header=f'''  <a class="skip-link" href="#main-content">{c['skip']}</a>
  <header class="site-header site-header--marketing">
    <div class="site-header__inner">
      <a class="brand" href="{home}#top" aria-label="ReelFin">{brand}</a>
      <nav class="site-nav" aria-label="{c['nav']}">{links}</nav>
      <nav class="language-switch" aria-label="{'Language' if lang=='en' else 'Langue'}"><a href="{p}{path or './'}" lang="en" hreflang="en" {'aria-current="page"' if lang=='en' else ''}>EN</a><span aria-hidden="true">/</span><a href="{p}fr/{path}" lang="fr" hreflang="fr" {'aria-current="page"' if lang=='fr' else ''}>FR</a></nav>
      <a class="button button--primary site-header__cta" href="{STORE}">App Store <span class="arrow" aria-hidden="true">↗</span></a>
      <button class="menu-toggle" aria-expanded="false" aria-controls="mobile-menu" aria-label="{c['menu']}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M4 8h16M4 16h16"/></svg></button>
    </div>
    <nav class="mobile-menu" id="mobile-menu" aria-label="{c['nav']}" hidden>{links}<a href="{STORE}">{c['downloadfull']} ↗</a></nav>
  </header>'''
 footer=f'''  <footer class="site-footer" id="privacy"><div><a class="brand brand--footer" href="{home}#top">{brand}</a><p>{c['footer']}</p><p class="site-footer__credit">{c['applecredit']}</p></div><nav class="site-footer__links" aria-label="{'Footer' if lang=='en' else 'Pied de page'}">{updates_link}<a href="{home}companion/">ReelFin Companion</a><a href="{p}support.html">{c['support']}</a><a href="{p}privacy.html">{c['privacy']}</a><a href="{p}terms.html">{c['terms']}</a></nav></footer>'''
 return header,footer

def render(lang, c):
 p=c['prefix']
 header,footer=chrome(lang,c,p)
 media=f"{p}assets/media/home/"
 releases=f"{p}assets/media/releases/"
 cta=f'<a class="button button--primary" href="{STORE}" aria-label="{c["downloadfull"]}">{DOWNLOAD}{c["download"]}</a>'
 expand='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M7 7h10v10"/></svg>'
 scenes=[
  ('player','orbit',f'{releases}106-{lang}-transport.jpg'),
  ('series','ciao-luca',f'{media}series-{lang}.webp'),
  ('resume','parallax',f'{releases}105-{lang}-resume.jpg'),
  ('library','bal',f'{media}ipad-{lang}.webp'),
 ]
 previews=''
 for (key,art,image),(title,device,description) in zip(scenes,c["scenes"]):
  previews+=f'''<a class="scene scene--{key}" id="story-{key}" href="{image}" data-caption="{escape(description)}" data-device="{device}">
          <img src="{media}{art}.webp" alt="">
          <span>{title}{expand}</span>
        </a>'''
 def capture(image,alt,width,height,device=None):
  preview=image
  responsive=''
  if device:
   base=f"{media}{device}-{lang}"
   preview=f"{base}-{width}.webp"
   responsive=f' srcset="{preview} {width}w, {base}-{width*2}.webp {width*2}w" sizes="auto, {width}px"'
  return f'''<a class="capture" href="{image}" aria-label="{c['enlarge']} · {alt}"><img src="{preview}"{responsive} width="{width}" height="{height}" alt="{alt}" loading="lazy" decoding="async"></a>'''
 questions='\n'.join(f'<details><summary>{q}</summary><p>{a.format(prefix=p)}</p></details>' for q,a in c['questions'])
 page=f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{c['title']}</title>
  <meta name="description" content="{c['description']}">
  <meta name="theme-color" content="#101113">
  <meta name="apple-itunes-app" content="app-id=6762079357">
  <link rel="alternate" type="application/rss+xml" href="updates/feed.xml" title="ReelFin · {LABELS[lang]['nav']}">
  <link rel="canonical" href="{BASE}{'' if lang=='en' else 'fr/'}">
  <link rel="alternate" hreflang="en" href="{BASE}">
  <link rel="alternate" hreflang="fr" href="{BASE}fr/">
  <link rel="alternate" hreflang="x-default" href="{BASE}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="ReelFin">
  <script type="application/ld+json">{json.dumps({'@context':'https://schema.org','@type':'WebSite','url':BASE,'name':'ReelFin','inLanguage':['en','fr']})}</script>
  <meta property="og:title" content="{c['title']}">
  <meta property="og:description" content="{c['description']}">
  <meta property="og:url" content="{BASE}{'' if lang=='en' else 'fr/'}">
  <meta property="og:locale" content="{'en_US' if lang=='en' else 'fr_FR'}">
  <meta property="og:image" content="{BASE}assets/media/home/social-{lang}.jpg?v=5">
  <meta property="og:image:alt" content="{c['title']}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/png" href="{p}assets/media/NEW/reelfin-mark.png">
  <link rel="stylesheet" href="{p}assets/site.css?v=cinema-21">
  <link rel="stylesheet" href="{p}assets/home.css?v=5">
  <script defer src="{p}assets/emblem.js?v=2"></script>
  <script defer src="{p}assets/site.js?v=cinema-21"></script>
  <script defer src="{p}assets/analytics.js?v=1"></script>
  <script type="application/ld+json">{json.dumps({'@context':'https://schema.org','@type':'SoftwareApplication','offers':{'@type':'Offer','price':'0','priceCurrency':'USD'},'name':'ReelFin','operatingSystem':'iOS 26+, iPadOS 26+, tvOS 26+, macOS 26+','applicationCategory':'EntertainmentApplication','description':c['description'],'url':BASE+('fr/' if lang=='fr' else ''),'inLanguage':lang,'downloadUrl':STORE,'author':{'@type':'Person','name':'Florian Taffin'}},ensure_ascii=False)}</script>
</head>
<body class="home">
{header}
  <canvas class="dust" aria-hidden="true"></canvas>
  <main id="main-content">
    <section class="premiere" id="top" aria-labelledby="headline">
      <div class="container masthead">
        <div class="emblem-stage">
          <img class="emblem" src="{media}reelfin.webp" width="1024" height="1024" alt="" fetchpriority="high">
        </div>
        <div class="introduction">
        <h1 id="headline">ReelFin<em>{c['tagline']}</em></h1>
        <p>{c['intro']}</p>
        <div class="actions">{cta}<a class="button preview" href="{scenes[0][2]}" data-player><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 3q0-2 2-1l12 7q1.6 1 0 2L6 18q-2 1-2-1Z"/></svg>{c['preview']}</a></div>
        </div>
      </div>
    </section>
    <section class="container scenes" id="story" aria-labelledby="tour">
      <h2 id="tour">{c["tour"]}</h2>
      <div class="reel">{previews}</div>
      <p class="credit">{c['credit']}</p>
    </section>
    <section class="container feature-player" id="player">
      <div><p class="eyebrow">{c['player']} · 1.0.6</p>
        <h2>{c['playerTitle']}</h2><p>{c['playerBody']}</p>
        <a class="notes" href="updates/#v1-0-6">{c['notes']} {expand}</a>
      </div>
      {capture(f"{releases}106-{lang}-menu.jpg",c['playerAlt'],900,441,'player')}
    </section>
    <div class="container portable">
      <section id="overview">
        <p class="eyebrow">iPhone &amp; iPad</p><h2>{c['downloads']}</h2><p>{c['downloadsbody']}<br><a class="notes" href="jellyfin-offline/">{'How to download from Jellyfin' if lang=='en' else 'Télécharger depuis Jellyfin'} →</a></p>
        {capture(f"{media}phone-{lang}.webp",c['phonealt'],420,857,'pro-max')}
      </section>
      <section id="duo">
        <p class="eyebrow">iPhone Duo</p><h2>{c['duotitle']}</h2><p>{c['duobody']}</p>
        {capture(f"{media}duo-{lang}.webp",c['duoalt'],540,753,'duo-closed')}
      </section>
    </div>
    <section class="container tv-feature" id="tvos">
      <div><p class="eyebrow">Apple TV</p><h2>{c['tvtitle']}</h2><p>{c['tvbody']}</p><a class="notes" href="jellyfin-apple-tv/">{'Connect Jellyfin to Apple TV' if lang=='en' else 'Connecter Jellyfin à l’Apple TV'} →</a></div>
      {capture(f"{media}tv-{lang}.webp",c['tvalt'],1660,934)}
    </section>
    <dialog aria-labelledby="frame-title" class="viewer">
      <div class="viewer-bar"><h2 id="frame-title"></h2><button class="dismiss" aria-label="{c['close']}" autofocus>×</button></div>
      <div class="stage"></div>
      <div class="viewer-nav">
        <button class="previous" aria-label="{c['previous']}">←</button>
        <p aria-live="polite"></p>
        <button class="next" aria-label="{c['next']}">→</button>
      </div>
    </dialog>
    <section class="compatibility container" aria-label="{c['platformlabel']}">
      <h2>{c['everywhere']}</h2>
      <div class="platform"><svg viewBox="0 0 42 42" fill="none" stroke="currentColor" aria-hidden="true">{ICONS['mobile']}</svg><h3>iPhone &amp; iPad</h3><p>iOS / iPadOS 26+</p></div>
      <div class="platform"><svg viewBox="0 0 42 42" fill="none" stroke="currentColor" aria-hidden="true">{ICONS['tv']}</svg><h3>Apple TV</h3><p>tvOS 26+</p></div>
      <div class="platform"><svg viewBox="0 0 42 42" fill="none" stroke="currentColor" aria-hidden="true">{ICONS['mac']}</svg><h3>Mac</h3><p>{c['macAvailability']}</p></div>
    </section>
    <section class="container plugin-guide" aria-labelledby="plugin-title">
      <div><h2 id="plugin-title">ReelFin Companion</h2><p>{c['guideText']}</p></div>
      <a class="notes" href="companion/">{c['guide']} <span aria-hidden="true">→</span></a>
    </section>
    <section class="section container faq" id="faq" aria-labelledby="faq-title"><h2 id="faq-title">{c['faqtitle']}</h2><div>{questions}</div></section>
    <section class="final-cta container" id="support" aria-labelledby="download-title">
      <img class="closing-emblem" src="{media}reelfin.webp" width="1024" height="1024" alt="">
      <h2 id="download-title">{c['closing']}</h2>{cta}<p>{c['closingbody']}</p><div class="final-cta__support"><a href="{p}support.html">{c['support']} ↗</a><a href="https://testflight.apple.com/join/TkVVXmU2">{c['beta']} ↗</a></div></section>
  </main>
{footer}
</body>
</html>
'''
 target=ROOT/c['path']; target.parent.mkdir(parents=True,exist_ok=True); target.write_text(page)

if __name__=='__main__':
 releases=json.loads((ROOT/'scripts/updates.json').read_text(encoding='utf-8'))
 for lang,copy in COPY.items():
  render(lang,copy)
  prefix='../'+copy['prefix']
  render_updates(ROOT,BASE,lang,prefix,releases,*chrome(lang,copy,prefix,'updates'))
  for slug in GUIDES:
   render_guide(ROOT,BASE,STORE,lang,prefix,*chrome(lang,copy,prefix,slug),copy['downloadfull'],slug)
  render_companion(ROOT,BASE,lang,prefix,*chrome(lang,copy,prefix,'companion'))
 print('Rendered homepages, the Companion guide, release notes and RSS feeds in English and French')
