"""Static Jellyfin download instructions shared by both releases."""

COPY = {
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


def render_offline(root, base, store, lang, prefix, header, footer, label):
    title, summary, requirements, steps, help_title, help_text, home = COPY[lang]
    folder = 'jellyfin-offline/'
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
    main a:last-child {{color:var(--accent);text-decoration:underline}}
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
  <h2>{help_title}</h2><p>{help_text}</p>
  <a href="../#overview">{home} →</a>
</main>
{footer}
</body>
</html>
''', encoding='utf-8')
