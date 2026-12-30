"""Render the Jellyfin guides with shared navigation and language links."""

OFFLINE = {
    'fr': (
        'Regarder Jellyfin hors ligne sur iPhone et iPad',
        'Téléchargez un film ou une saison avec ReelFin, vérifiez la lecture avant de partir et synchronisez votre progression au retour.',
        'ReelFin est gratuit. Il vous faut un iPhone ou un iPad sous iOS ou iPadOS 26 ou version ultérieure et un compte Jellyfin autorisé à télécharger.',
        [
            ('Connectez votre serveur', 'Ouvrez ReelFin sur le Wi-Fi de la maison. Saisissez l’adresse de votre serveur Jellyfin et connectez-vous avec votre compte habituel. Aucune extension à installer sur le serveur.'),
            ('Choisissez un film ou une saison', 'Sur la fiche du film, touchez la flèche vers le bas ou ouvrez le menu « … » et choisissez Télécharger. Pour une série, vérifiez la saison sélectionnée avant de lancer le téléchargement de la saison.'),
            ('Faites un essai avant le départ', 'Attendez la fin du transfert dans Téléchargements. Activez le mode avion, coupez le Wi-Fi et lancez la vidéo. Vérifiez la langue et les sous-titres que vous voulez utiliser.'),
            ('Reprenez sur Apple TV', 'Une fois le serveur à nouveau accessible, ouvrez ReelFin sur votre appareil mobile pour synchroniser la progression. Sur Apple TV, utilisez le même compte Jellyfin pour reprendre la lecture. Les fichiers restent sur votre iPhone ou iPad.'),
        ],
        'Le téléchargement ne démarre pas ?',
        'Si le bouton manque, vérifiez les droits de téléchargement avec la personne qui gère le serveur et essayez un autre titre compatible. Si le transfert reste en attente, vérifiez le Wi-Fi et l’espace disponible sur l’appareil.',
        'Découvrir ReelFin',
    ),
    'en': (
        'Watch Jellyfin offline on iPhone and iPad',
        'Download a movie or season with ReelFin, test playback before you travel and sync your progress when you get back.',
        'ReelFin is free. You need iOS or iPadOS 26 or later and a Jellyfin account with permission to download videos.',
        [
            ('Connect to your server', 'Open ReelFin on your home Wi-Fi. Enter your Jellyfin server address and sign in with your usual account. No server plugin is required.'),
            ('Pick a movie or season', 'On a movie page, tap the down arrow or open the “…” menu and choose Download. For a show, check which season is selected before choosing Download Season.'),
            ('Check playback before you leave', 'Wait for the transfer to finish in Downloads. Turn on airplane mode, switch off Wi-Fi and play the video. Check that the audio and subtitles you want are available.'),
            ('Continue on Apple TV', 'Once you can reach your server again, open ReelFin on your mobile device to sync progress. Sign in with the same Jellyfin account on Apple TV to resume. The files stay on your iPhone or iPad.'),
        ],
        'Download stuck?',
        'If the button is missing, ask your server administrator to check download permissions and try another compatible title. If the transfer is waiting, check Wi-Fi and free space on your device.',
        'Explore ReelFin',
    ),
}


TV = {
    'fr': (
        'Comment regarder Jellyfin sur Apple TV',
        'Connectez ReelFin à votre serveur avec Quick Connect. Votre téléphone suffit pour autoriser la connexion sans saisir de mot de passe à la télécommande.',
        'Installez ReelFin gratuitement sur une Apple TV sous tvOS 26 ou version ultérieure. Munissez-vous de l’adresse de votre serveur et ouvrez Jellyfin dans le navigateur de votre téléphone.',
        [
            ('Affichez le code sur le téléviseur', 'Dans ReelFin sur Apple TV, choisissez Quick Connect pour Jellyfin. Saisissez l’adresse de votre serveur si elle vous est demandée. Laissez le code à six caractères affiché.'),
            ('Autorisez votre Apple TV', 'Sur le téléphone, connectez-vous au même serveur avec le profil à utiliser sur la TV. Ouvrez les paramètres de Jellyfin, puis Quick Connect. Recopiez le code affiché par votre Apple TV et confirmez.'),
            ('Retrouvez votre épisode', 'Une fois la médiathèque affichée sur la TV, ouvrez la fiche de la série et choisissez la reprise. Si vous avez regardé un épisode hors ligne, reconnectez d’abord votre iPhone ou iPad au serveur avec ce même compte.'),
            ('Choisissez la langue du film', 'Pendant la lecture, ouvrez les commandes du lecteur et choisissez une piste audio ou des sous-titres parmi les pistes disponibles pour cette vidéo.'),
        ],
        'Le code ne fonctionne pas ?',
        'Si le code a expiré, relancez Quick Connect sur le téléviseur. Si cette fonction est désactivée sur votre serveur, utilisez votre identifiant et votre mot de passe Jellyfin. Si le serveur est introuvable, vérifiez que son adresse s’ouvre sur un appareil connecté au même réseau que la TV. <a href="https://jellyfin.org/docs/general/server/quick-connect/">Aide Quick Connect de Jellyfin</a>.',
        'Découvrir ReelFin sur Apple TV',
    ),
    'en': (
        'How to watch Jellyfin on Apple TV',
        'Use Quick Connect to sign in to ReelFin with your phone. You can leave the remote on the couch while you approve the sign-in.',
        'Install ReelFin for free on an Apple TV running tvOS 26 or later. Have your server address ready and open Jellyfin in a browser on your phone.',
        [
            ('Get a code on your TV', 'In ReelFin on Apple TV, choose Quick Connect for Jellyfin. Enter your server address if asked. Keep the six-character code on screen.'),
            ('Approve your Apple TV', 'On your phone, sign in to the same server with the account you want to use on the TV. Open Jellyfin settings and select Quick Connect. Enter the code shown on your own TV and confirm.'),
            ('Pick up your episode', 'When your library appears on the TV, open the series and choose Resume. If you watched offline, reconnect your iPhone or iPad to the server with the same account first.'),
            ('Choose audio and subtitles', 'During playback, open the player controls and choose an audio or subtitle track from the options available for that video.'),
        ],
        'Code not working?',
        'If it expired, restart Quick Connect on the TV. If your server has disabled Quick Connect, sign in with your Jellyfin username and password. If ReelFin cannot find your server, check that its address opens on a device on the same network as the TV. <a href="https://jellyfin.org/docs/general/server/quick-connect/">Jellyfin Quick Connect help</a>.',
        'Explore ReelFin on Apple TV',
    ),
}

GUIDES = {'jellyfin-offline': OFFLINE, 'jellyfin-apple-tv': TV}


def render_guide(root, base, store, lang, prefix, header, footer, label, slug):
    title, summary, requirements, steps, help_title, help_text, home = GUIDES[slug][lang]
    folder = slug + '/'
    tv = slug == 'jellyfin-apple-tv'
    other = 'jellyfin-offline' if tv else 'jellyfin-apple-tv'
    alt = 'Accueil ReelFin sur Apple TV' if lang == 'fr' else 'ReelFin Home on Apple TV'
    picture = f'<img src="{prefix}assets/media/home/tv-{lang}.webp" width="1660" height="934" style="width:100%;height:auto;border-radius:16px" loading="lazy" alt="{alt}">' if tv else ''
    path = ('fr/' if lang == 'fr' else '') + folder
    directory = root / path
    directory.mkdir(parents=True, exist_ok=True)
    items = ''.join(f'<li><h2>{heading}</h2><p>{body}</p></li>\n' for heading, body in steps)
    (directory / 'index.html').write_text(f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} · ReelFin</title>
  <meta name="description" content="{summary}">
  <meta name="apple-itunes-app" content="app-id=6762079357">
  <link rel="canonical" href="{base}{path}">
  <link rel="alternate" hreflang="en" href="{base}{folder}">
  <link rel="alternate" hreflang="fr" href="{base}fr/{folder}">
  <link rel="alternate" hreflang="x-default" href="{base}{folder}">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{summary}">
  <meta property="og:url" content="{base}{path}">
  <meta property="og:image" content="{base}assets/media/home/social-{lang}.jpg?v=5">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{prefix}assets/media/NEW/reelfin-mark.png">
  <link rel="stylesheet" href="{prefix}assets/site.css?v=cinema-21">
  <script defer src="{prefix}assets/site.js?v=cinema-21"></script>
  <script defer src="{prefix}assets/analytics.js?v=1"></script>
  <style>
    main {{max-width:760px;padding-block:clamp(44px,7vw,100px)}}
    h1 {{font-size:clamp(38px,6vw,72px);line-height:1.04;letter-spacing:-.05em;text-wrap:balance}}
    main p {{color:#c3c6cd;margin:12px 0 24px}}
    h1 + p {{font-size:clamp(19px,2vw,24px);color:#b7eceb}}
    ol {{padding:0;list-style-position:inside;margin-block:44px}}
    li {{padding-top:24px;border-top:1px solid var(--line)}}
    li::marker {{color:var(--accent);font-weight:bold}}
    li h2 {{display:inline}}
    h2 {{font-size:24px;line-height:1.25;letter-spacing:-.025em}}
    main img {{margin-bottom:28px}}
    main a:not(.button) {{color:var(--accent);text-decoration:underline}}
  </style>
</head>
<body id="top">
{header}
<main id="main-content" class="container">
  <h1>{title}</h1>
  <p>{summary}</p>
  <p>{requirements}</p>
  <a class="button button--primary" href="{store}">{label} ↗</a>
  <ol>{items}</ol>
{picture}
  <h2>{help_title}</h2><p>{help_text}</p>
  <p><a href="../{other}/">{GUIDES[other][lang][0]}</a></p>
  <a href="../#{'tvos' if tv else 'overview'}">{home} →</a>
</main>
{footer}
</body>
</html>
''', encoding='utf-8')
