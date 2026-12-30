"""Generate bilingual release notes and RSS from one version history."""
from html import escape
import xml.etree.ElementTree as ET
from release_visuals import buffer_diagram, icon, illustration

LABELS = {
    "fr": {
        "nav": "Nouveautés", "title": "Nouveautés", "feed": "Flux RSS",
        "description": "Retrouvez les nouveautés et les correctifs de chaque version de ReelFin sur iPhone, iPad et Apple TV.",
    },
    "en": {
        "nav": "Updates", "title": "What’s new", "feed": "RSS feed",
        "description": "Explore new features and fixes in each version of ReelFin for iPhone, iPad and Apple TV.",
    },
}


def render_updates(root, base, lang, prefix, releases, header, footer):
    labels = LABELS[lang]
    path = "fr/updates/" if lang == "fr" else "updates/"
    url = base + path
    title = f"{labels['title']} · ReelFin"
    destination = root / path
    destination.mkdir(parents=True, exist_ok=True)

    rss = ET.Element("rss", version="2.0")
    channel = ET.SubElement(rss, "channel")
    for key, value in (("title", title), ("link", url), ("language", lang),
                       ("description", labels["description"])):
        ET.SubElement(channel, key).text = value
    ET.register_namespace("atom", "http://www.w3.org/2005/Atom")
    ET.SubElement(channel, "{http://www.w3.org/2005/Atom}link",
                  href=url + "feed.xml", rel="self", type="application/rss+xml")

    links, articles = [], []
    for release in releases:
        version = release["version"]
        anchor = "v" + version.replace(".", "-")
        note = release[lang]
        status = escape(note.get("status", ""))
        links.append(f'<a href="#{anchor}">{version}</a>')
        lead = f'<p class="lead">{escape(note["intro"])}</p>'
        content = lead + illustration(version, prefix, lang)
        feed_body = lead
        for index, (heading, paragraphs) in enumerate(note["sections"]):
            key = release["icons"][index] if "icons" in release else None
            symbol = icon(key) if key else ""
            text = "".join(f'<p>{escape(t)}</p>\n' for t in paragraphs)
            feed_body += f'<h3>{escape(heading)}</h3>{text}'
            content += f'<section><h3>{symbol}{escape(heading)}</h3>{text}'
            if key == "buffer":
                content += buffer_diagram(lang)
            content += "</section>"
        articles.append(f'''<article id="{anchor}">
          <div class="release-meta"><a href="#{anchor}">Version {version}</a>{status}</div>
          <h2>{escape(note["title"])}</h2>
          {content}</article>''')
        item = ET.SubElement(channel, "item")
        ET.SubElement(item, "title").text = f'ReelFin {version} · {note["title"]}'
        ET.SubElement(item, "link").text = url + "#" + anchor
        ET.SubElement(item, "guid").text = url + "#" + anchor
        ET.SubElement(item, "description").text = (f"<p>{status}</p>" if status else "") + feed_body

    page = f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{labels['description']}">
  <meta name="theme-color" content="#101113">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en" href="{base}updates/">
  <link rel="alternate" hreflang="fr" href="{base}fr/updates/">
  <link rel="alternate" hreflang="x-default" href="{base}updates/">
  <link rel="alternate" type="application/rss+xml" href="feed.xml" title="{title}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{labels['description']}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{base}assets/media/home/social-{lang}.jpg?v=3">
  <link rel="icon" type="image/png" href="{prefix}assets/media/NEW/reelfin-mark.png">
  <link rel="stylesheet" href="{prefix}assets/site.css?v=cinema-20">
  <link rel="stylesheet" href="{prefix}assets/updates.css?v=2">
  <script defer src="{prefix}assets/site.js?v=cinema-19"></script>
  <script defer src="{prefix}assets/analytics.js?v=1"></script>
</head>
<body>
{header}
  <main id="main-content" class="updates container">
    <div class="updates-hero">
      <div><h1>{labels['title']}</h1><p>iPhone · iPad · Apple TV</p></div>
      <a class="feed" href="feed.xml"><svg width="16" height="16" viewBox="0 0 20 20" fill="none" aria-hidden="true"><circle cx="4" cy="16" r="2" fill="currentColor"/><path d="M3 9a8 8 0 0 1 8 8M3 3a14 14 0 0 1 14 14" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>{labels['feed']}</a>
    </div>
    <div class="history">
      <nav class="versions" aria-label="Versions">
        <span>Versions</span>
        {''.join(links)}
      </nav>
      <div>{''.join(articles)}</div>
    </div>
  </main>
{footer}
</body>
</html>
'''
    (destination / "index.html").write_text(page, encoding="utf-8")
    ET.indent(rss)
    ET.ElementTree(rss).write(destination / "feed.xml", encoding="utf-8", xml_declaration=True)
