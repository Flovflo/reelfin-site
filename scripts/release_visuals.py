"""Small, self-contained illustrations for the release archive."""
from html import escape

ICONS = {
    "mobile": '<rect x="5.5" y="2" width="13" height="20" rx="3"/><path d="M10 19h4"/>',
    "tv": '<rect x="2" y="4" width="20" height="14" rx="2.5"/><path d="M8 21h8"/>',
    "buffer": '<path d="M2 12h3m14 0h3M8 7v10m4-14v18m4-15v12"/>',
    "cloud": '<path d="M7 18a5 5 0 0 1-1-9.9A6.5 6.5 0 0 1 18.5 9a4.5 4.5 0 1 1-.2 9H7Z"/>',
    "guide": '<circle cx="12" cy="12" r="10"/><path d="m16 8-2.5 5.5L8 16l2.5-5.5L16 8Z"/>',
    "film": '<rect x="2" y="4" width="20" height="16" rx="3"/><path d="m10 9 5 3-5 3Z"/>',
    "sliders": '<path d="M3 7h3m5 0h10M3 17h10m5 0h3"/><circle cx="8.5" cy="7" r="2.5"/><circle cx="15.5" cy="17" r="2.5"/>',
    "download": '<path d="M12 2v13m-5-5 5 5 5-5M3 15v4a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-4"/>',
    "sync": '<path d="M3 11a9 9 0 0 1 15-6l2 2m0-5v5h-5m6 6a9 9 0 0 1-15 6l-2-2m0 5v-5h5"/>',
    "expand": '<path d="M9 4H4v5m11-5h5v5M9 20H4v-5m11 5h5v-5"/>',
}


def icon(key):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[key]}</svg>'


def gallery(prefix, lang):
    fr = lang == "fr"
    title = "Captures du lecteur" if fr else "Player screenshots"
    expand = "Agrandir" if fr else "Enlarge"
    credit = "Médiathèque de démonstration · Contenu non inclus" if fr else "Demo library · Content not included"
    shots = [
        ("transport", "Lecture" if fr else "Playback", "Commandes du lecteur sur iPhone" if fr else "Player controls on iPhone"),
        ("menu", "Réglages" if fr else "Settings", "Réglages de lecture sur iPhone" if fr else "Playback settings on iPhone"),
        ("speed", "Vitesse" if fr else "Speed", "Choix de la vitesse sur iPhone" if fr else "Playback speed on iPhone"),
        ("tvmenu", "Apple TV", "Menu Options sur Apple TV" if fr else "Options on Apple TV"),
    ]
    selectors, photos = [], []
    for key, name, alt in shots:
        image = f"{prefix}assets/media/releases/106-{lang}-{key}.jpg"
        selectors.append(f'<label><input type="radio" name="player-view" value="{key}" {"checked" if key == "menu" else ""}><span>{name}</span></label>')
        photos.append(f'''<a href="{image}" class="photo photo-{key}" aria-label="{expand} · {alt}">
          <img src="{image}" alt="{alt}">{icon("expand")}</a>''')
    return f'''<figure class="player-shots">
      <div class="switcher" role="group" aria-label="{title}">{''.join(selectors)}</div>
      <div class="photos">{''.join(photos)}</div>
      <figcaption>{credit}</figcaption>
    </figure>'''


def buffer_diagram(lang):
    fr = lang == "fr"
    captions = ("Lu", "En mémoire", "À charger") if fr else ("Played", "Buffered", "Not loaded")
    label = "Simuler un retour de 20 s" if fr else "Skip back 20 seconds"
    reset = "Revenir à 0:35" if fr else "Return to 0:35"
    demo = "Exemple · 1 min" if fr else "Example · 1 min"
    return f'''<figure class="buffer-diagram">
      <figcaption>{demo}</figcaption>
      <label><input type="checkbox"><span>{label}</span><span>{reset}</span></label>
      <div class="bar" aria-hidden="true"><i></i><i></i><i></i></div>
      <div class="bar-times"><span>0:35</span><span>0:15</span><span>1:00</span></div>
      <div class="key">{''.join(f'<span>{text}</span>' for text in captions)}</div>
    </figure>'''


def offline_steps(lang):
    labels = (("Télécharger", "Lire hors ligne", "Synchroniser") if lang == "fr"
              else ("Download", "Play offline", "Sync progress"))
    steps = "".join(f'<li>{icon(key)}{label}</li>' for key, label in zip(("download","film","sync"), labels))
    return f'<ol class="offline-steps">{steps}</ol>'


def illustration(version, prefix, lang):
    if version == "1.0.6":
        return gallery(prefix, lang)
    if version == "1.0.5":
        caption = ("Ici, « Reprendre » relance le film à 20 secondes."
                   if lang == "fr" else "Here, Resume picks up the film at 20 seconds.")
        return f'''<figure class="resume-example">
          <img loading="lazy" src="{prefix}assets/media/releases/105-{lang}-resume.jpg" alt="Parallax · 0:20">
          <figcaption>{escape(caption)}</figcaption></figure>'''
    if version == "1.0.4":
        return offline_steps(lang)
    return ""
