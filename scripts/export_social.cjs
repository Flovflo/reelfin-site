// Optional screenshot export of the built site. Requires playwright-core and Google Chrome.
// Run node scripts/export_social.cjs after rendering the homepages.
const { chromium } = require("playwright-core");
const { resolve } = require("node:path");
const { pathToFileURL } = require("node:url");
const root = resolve(__dirname, "..");

async function exportSocial() {
  const browser = await chromium.launch({ channel: "chrome" });
  try {
    const page = await browser.newPage({
      viewport: { width: 1200, height: 630 },
      reducedMotion: "reduce",
    });
    for (const [lang, file] of [["en", "index.html"], ["fr", "fr/index.html"]]) {
      await page.goto(pathToFileURL(resolve(root, file)).href);
      await page.addStyleTag({ content: `
        .site-header, .actions, .skip-link { display: none; }
        .masthead { width: 1060px; height: 630px; padding: 0; grid-template-columns: 55% 45%; }
        .introduction p { max-width: 482px; font-size: 22px; }
        .emblem { width: 444px; }
      ` });
      await page.locator(".emblem").evaluate(image => image.decode(), undefined, {timeout: 5000});
      await page.locator(".premiere").screenshot({
        path: resolve(root, "assets/media/home/social-" + lang + ".jpg"),
        quality: 94,
      });
    }
  } finally {
    await browser.close();
  }
}
exportSocial().catch(error => { console.error(error); process.exitCode = 1; });
