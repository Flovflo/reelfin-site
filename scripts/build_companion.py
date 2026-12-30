"""Generate the optional Jellyfin server plugin guide in both site languages."""
from html import escape
import json

REPOSITORY = 'https://github.com/Flovflo/reelfin-jellyfin'
MANIFEST = 'https://raw.githubusercontent.com/Flovflo/reelfin-jellyfin/main/manifest.json'
GUIDE = {
    'fr': dict(
        title='Installer ReelFin Companion sur Jellyfin',
        intro="Reprenez un film au bon endroit. Avec l’extension, Jellyfin peut indiquer au lecteur où commencer à charger la vidéo pendant qu’il en lit les métadonnées.",
        audience="L’extension est facultative. Elle s’installe une seule fois sur le serveur Jellyfin. Si quelqu’un d’autre gère le serveur, envoyez-lui ce guide. L’intégration Plex à venir ne nécessitera aucune extension.",
        prerequisites="Accès administrateur · Jellyfin 12.1 à 12.4",
        version="Version de test 1.0.1.0 · Vérifiée sur Mac avec puce Apple",
        first="Avant de commencer", jump="Aller à l’installation", heading="Installation sur le serveur",
        timeline="Exemple de reprise", keyframe="Image clé", resume="Reprise",
        label="Adresse du manifeste", copy="Copier", copied="Adresse copiée", manual="Adresse sélectionnée. Utilisez la commande Copier de votre appareil.",
        steps=[
            ("Ajouter le dépôt", "Connectez-vous à Jellyfin dans un navigateur. Dans <strong>Tableau de bord → Extensions → Dépôts</strong>, choisissez <strong>+</strong>. Nommez le dépôt <strong>ReelFin Companion</strong>, collez l’adresse ci-dessous et enregistrez. Gardez les autres dépôts."),
            ("Installer et redémarrer", "Dans <strong>Extensions → Catalogue</strong> ou <strong>Toutes</strong>, cherchez <strong>ReelFin Companion</strong> et choisissez <strong>Installer</strong>. Attendez la fin des lectures en cours, puis redémarrez Jellyfin. Vérifiez que l’extension est active."),
            ("Indexer la vidéothèque", "Dans <strong>Tâches planifiées</strong>, lancez <strong lang=\"en\">Index ReelFin resume points</strong>. Attendez la fin du premier passage. Il peut réveiller les disques réseau. Par défaut, la tâche repasse chaque jour à 4 h, heure du serveur, et ignore les fichiers inchangés."),
            ("Essayer la reprise", "Dans ReelFin, activez le cache vidéo si nécessaire. Fermez puis rouvrez l’app. Sur la fiche d’un film MP4 déjà commencé, choisissez <strong>Reprendre</strong>. Le gain dépend du fichier, du réseau et du cache."),
        ],
        more="Vérification et dépannage",
        faq=[
            ("Comment vérifier l’indexation ?", "Recherchez <code>ReelFin scanned</code> dans les journaux Jellyfin. Le nombre après <code>wrote</code> indique combien de nouveaux index utilisables ont été créés. Il peut être nul au deuxième passage. Après une mise à jour, vérifiez l’activation et relancez la tâche si le cache du serveur a été vidé."),
            ("Quels fichiers sont concernés ?", "Les fichiers locaux MP4, M4V et MOV non fragmentés dotés d’une table d’images clés exploitable. Les MKV, les flux HLS et les transcodages gardent leur fonctionnement habituel."),
            ("Mes vidéos ou ma progression changent-elles ?", "L’extension conserve ses index dans le dossier <code>reelfin-index</code> du cache du serveur. Elle laisse les vidéos et la progression intactes. L’accès à un point de reprise exige une session Jellyfin et le droit de lire le titre."),
            ("Comment retirer l’extension ?", "Désinstallez-la dans le tableau de bord. Quand les lectures sont terminées, redémarrez Jellyfin. Vous pouvez aussi retirer le dépôt. ReelFin continuera à fonctionner."),
        ],
        project="Dépôt de l’extension", docs="Documentation Jellyfin",
    ),
    'en': dict(
        title='Install ReelFin Companion on Jellyfin',
        intro="Pick up where you left off. With Companion, Jellyfin can tell the player where to start loading your video while it reads the file’s metadata.",
        audience="Companion is optional. Install it once on the Jellyfin server. If someone else manages the server, share this guide with them. The upcoming Plex integration will work without a plugin.",
        prerequisites="Administrator access · Jellyfin 12.1 to 12.4",
        version="Test build 1.0.1.0 · Verified on Apple silicon Macs",
        first="Before you start", jump="Go to installation", heading="Server installation",
        timeline="Resume example", keyframe="Keyframe", resume="Resume",
        label="Manifest URL", copy="Copy", copied="Address copied", manual="Address selected. Use your device’s Copy command.",
        steps=[
            ("Add the repository", "Sign in to Jellyfin in a browser. Go to <strong>Dashboard → Plugins → Repositories</strong> and select <strong>+</strong>. Name it <strong>ReelFin Companion</strong>, paste the address below and save. Keep your existing repositories."),
            ("Install and restart", "Open <strong>Plugins → Catalog</strong> or <strong>All</strong>. Find <strong>ReelFin Companion</strong> and select <strong>Install</strong>. Wait until everyone has finished watching, then restart Jellyfin. Check that the plugin is active."),
            ("Index your library", "Open <strong>Scheduled Tasks</strong>. Run <strong>Index ReelFin resume points</strong> and let it finish. The first run may wake network drives. By default, the task runs daily at 4 am server time and skips files that haven’t changed."),
            ("Try resuming a movie", "Enable the video cache in ReelFin if needed. Quit and reopen the app. Open a partially watched MP4 and select <strong>Resume</strong>. Results depend on the file, your connection and the cache."),
        ],
        more="Checks and troubleshooting",
        faq=[
            ("How can I check the index?", "Find <code>ReelFin scanned</code> in the Jellyfin logs. The number after <code>wrote</code> counts new usable indexes. Zero is normal on a repeat run. After an upgrade, check the plugin is active and rerun the task if you cleared the server cache."),
            ("Which files benefit?", "Local, non-fragmented MP4, M4V and MOV files with a usable keyframe table. MKV files, HLS streams and transcoded playback work as usual."),
            ("Does it change my files or progress?", "Companion stores indexes under <code>reelfin-index</code> in the server cache. It leaves files and watch progress intact. Each lookup requires an active Jellyfin session and permission to play the title."),
            ("How do I remove it?", "Uninstall the plugin from the dashboard. Restart Jellyfin once playback sessions have ended. You can also remove the repository. ReelFin will keep working."),
        ],
        project="Plugin repository", docs="Jellyfin documentation",
    ),
}


def render_companion(root, base, lang, prefix, header, footer):
    c = GUIDE[lang]
    path = ('fr/' if lang == 'fr' else '') + 'companion/'
    url = base + path
    field = f'''<div class="manifest">
        <label for="manifest">{c['label']}</label>
        <div class="copy-field">
          <textarea id="manifest" readonly spellcheck="false" rows="2" lang="en" wrap="soft">{MANIFEST}</textarea>
          <button type="button" class="button" hidden data-copy data-done="{c['copied']}" data-manual="{c['manual']}">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
              <rect x="8" y="8" width="13" height="13" rx="3"/><path d="M15 5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2" stroke-linecap="round"/>
            </svg>{c['copy']}
          </button>
        </div>
        <p role="status" aria-live="polite"></p>
    </div>'''
    steps = '\n'.join(f'<li><h3>{name}</h3><p>{text}</p>{field if i == 0 else ""}</li>'
                      for i, (name, text) in enumerate(c['steps']))
    answers = '\n'.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in c['faq'])
    schema = json.dumps({
        '@context': 'https://schema.org', '@type': 'TechArticle', 'url': url,
        'headline': c['title'], 'inLanguage': lang, 'description': c['intro'],
        'about': {'@type': 'SoftwareApplication', 'name': 'ReelFin Companion', 'url': REPOSITORY},
    }, ensure_ascii=False)
    page = f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{c['title']}</title>
  <meta name="description" content="{escape(c['intro'])}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en" href="{base}companion/">
  <link rel="alternate" hreflang="fr" href="{base}fr/companion/">
  <link rel="alternate" hreflang="x-default" href="{base}companion/">
  <meta property="og:title" content="{c['title']}">
  <meta property="og:type" content="article">
  <meta property="og:url" content="{url}">
  <meta property="og:description" content="{escape(c['intro'])}">
  <meta property="og:image" content="{base}assets/media/home/social-{lang}.jpg?v=3">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/png" href="{prefix}assets/media/NEW/reelfin-mark.png">
  <link rel="stylesheet" href="{prefix}assets/site.css?v=cinema-20">
  <link rel="stylesheet" href="{prefix}assets/companion.css?v=1">
  <script type="application/ld+json">{schema}</script>
  <script defer src="{prefix}assets/site.js?v=cinema-19"></script>
  <script defer src="{prefix}assets/analytics.js?v=1"></script>
  <script defer src="{prefix}assets/companion.js?v=1"></script>
</head>
<body id="top" class="guide">
{header}
  <main class="container" id="main-content">
    <div class="guide-intro">
      <div>
        <p class="guide-label">Jellyfin · {c['heading']}</p>
        <h1>{c['title']}</h1>
        <p class="guide-lead">{c['intro']}</p>
        <a href="#install" class="guide-jump">{c['jump']} <span aria-hidden="true">↓</span></a>
      </div>
      <figure class="timeline" aria-label="{c['timeline']}">
        <img src="{prefix}assets/media/home/orbit.webp" width="760" height="428" alt="">
        <div class="ticks" aria-hidden="true"><i></i></div>
        <figcaption><span>{c['keyframe']} <b>12:31</b></span><span>{c['resume']} <b>12:34</b></span></figcaption>
      </figure>
    </div>
    <div id="install" class="walkthrough">
      <aside>
        <h2>{c['first']}</h2>
        <p class="guide-requirements">{c['prerequisites']}</p>
        <p>{c['audience']}</p>
        <p>{c['version']}</p>
      </aside>
      <div>
        <section>
          <h2>{c['heading']}</h2>
          <ol>{steps}</ol>
        </section>
        <section class="guide-help">
          <h2>{c['more']}</h2>
          {answers}
          <div class="guide-links">
            <a href="{REPOSITORY}">{c['project']} ↗</a>
            <a href="https://jellyfin.org/docs/general/server/plugins/">{c['docs']} ↗</a>
          </div>
        </section>
      </div>
    </div>
  </main>
{footer}
</body>
</html>
'''
    output = root / path / 'index.html'
    output.parent.mkdir(exist_ok=True, parents=True)
    output.write_text(page, encoding='utf-8')
