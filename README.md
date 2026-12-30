# ReelFin Site

Static public marketing, support, privacy and terms pages for ReelFin.

## Local preview

```bash
python3 scripts/build_homepages.py
python3 -m http.server 8136 --bind 127.0.0.1
```

- English: `http://127.0.0.1:8136/`
- Français: `http://127.0.0.1:8136/fr/`

`index.html` and `fr/index.html` are checked-in static output. Edit the copy or
shared markup in `scripts/build_homepages.py`, then rerun it. Python's standard
library is sufficient; the static pages work without JavaScript or external fonts.

On the production hostname only, assets/analytics.js loads Google Analytics
after opt-in. The footer reopens the choice. The GA4 web stream has enhanced
measurement off. A page view and app_store_click are the primary metrics.
The click measures a referral, never an install. Keep ad features disabled.
When changing the script, bump its query version in the page generators and
the manually maintained support, privacy and terms files.

The shared CSS also styles the existing support, privacy and terms pages. Their
policy and support wording is maintained directly in those HTML files.

## Jellyfin server guide

Edit `scripts/build_companion.py` and run the same homepage build to regenerate
`/companion/` and `/fr/companion/`. Verify the public plugin manifest and the
server versions it supports before changing the instructions. Check direct
copying, manual selection if clipboard access is unavailable, the language
switch, and the guide with JavaScript disabled.

## Release notes

Add the newest version first in `scripts/updates.json`. Provide both languages,
including the title, introduction and sections. Use the optional status line
for a verified milestone. Check availability for both platforms before announcing
a release. App Store Connect does not update the site automatically.

Run `python3 scripts/build_homepages.py` and preview `/updates/` and
`/fr/updates/` locally. Check the version links and each page’s `feed.xml`.
Commit the JSON file and the regenerated HTML and XML together. Keep version
numbers stable because their anchors are also RSS item identifiers.

## Product media

The homepages use the fictional library supplied with the ReelFin demo.
`assets/media/home/` holds the transparent ReelFin emblem, four gallery covers,
localised app captures and two 1200 × 630 social previews. Keep the gallery
covers uncropped. The layout in `assets/home.css` sets their focal points.
`assets/emblem.js` samples the app icon to animate its two rings. The static
logo remains visible without JavaScript and with reduced motion enabled.

Each gallery cover links to a real application screenshot. The optional dialog
adds captions, arrow keys and swipe navigation. The player screenshots come
from the 1.0.6 simulator build in `assets/media/releases/`. Keep the FR and EN
files in sync, and use only the demo library for public screenshots.

Run `node scripts/export_social.cjs` after rebuilding the pages to refresh both
social cards from the rendered masthead. The optional exporter uses
`playwright-core` and Google Chrome. The HTML build still requires only Python.

## Checks

```bash
python3 scripts/build_homepages.py
node --check assets/site.js
node --check assets/emblem.js
git diff --check
```

Preview the English and French pages, navigation, FAQ disclosures, support and
legal pages at mobile, tablet and desktop sizes. Respect reduced-motion settings
and keep all local asset and App Store links working.

## Deployment

GitHub Pages uses `.github/workflows/deploy-site.yml`. A push to `main` deploys the
site. Creating a local preview does not publish anything.

- Marketing: `https://reelfin.flowly.ovh/`
- French: `https://reelfin.flowly.ovh/fr/`
- Privacy: `https://reelfin.flowly.ovh/privacy.html`
- Support: `https://reelfin.flowly.ovh/support.html`
- Terms: `https://reelfin.flowly.ovh/terms.html`

### Homepage devices

The player, phone and Duo previews show native ReelFin demo captures in the
licensed iPhone 18 Pro Max (Silver) and iPhone Duo (Star White, outer display)
artwork. Each preview opens the original screenshot. The 1× and 2× WebP files
are checked in. Only the optional export needs Node with sharp 0.35.6.

With both licensed Apple Design Resources volumes mounted, run
`node scripts/export_home_devices.cjs "<iPhone 18 volume>" "<iPhone Duo volume>" "<app .artifacts>"`.
The exporter checks the native dimensions after applying the screenshot's
orientation. Keep source PNGs and disk images outside the public site.
