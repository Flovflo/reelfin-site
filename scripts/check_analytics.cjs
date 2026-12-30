// Run with NODE_PATH pointing to playwright-core and a local copy of the public
// gtag.js as the first argument. Intercept every request, including collection.
const { chromium } = require("playwright-core");
const fs = require("node:fs");
const assert = require("node:assert/strict");
const origin = "https://reelfin.flowly.ovh";
const library = fs.readFileSync(process.argv[2]);

async function check(browser) {
  const context = await browser.newContext({
    viewport: { width: 390, height: 844 }, reducedMotion: "reduce",
  });
  const page = await context.newPage();
  const events = [];
  let tags = 0;
  page.setDefaultTimeout(12000);
  await context.route("**/*", route => {
    const request = route.request();
    if (request.resourceType() === "image") return route.abort();
    const url = new URL(request.url());
    if (url.origin === origin) {
      const file = "." + url.pathname + (url.pathname.endsWith("/") ? "index.html" : "");
      if (fs.existsSync(file)) return route.fulfill({ path: file });
    }
    if (url.hostname === "www.googletagmanager.com" && url.pathname === "/gtag/js") {
      tags++;
      return route.fulfill({ body: library, contentType: "application/javascript" });
    }
    if (url.pathname.endsWith("/collect")) {
      events.push(decodeURIComponent(url.search + "&" + (request.postData() || "")));
      return route.fulfill({ status: 204 });
    }
    return route.abort();
  });

  for (const [, url] of fs.readFileSync("sitemap.xml", "utf8").matchAll(/<loc>(.*?)<\/loc>/g)) {
    await page.goto(url, { waitUntil: "domcontentloaded" });
    assert.equal(await page.locator(".rf-consent:visible").count(), 1, url);
    assert.equal(await page.locator(".rf-settings").count(), 1, url);
  }

  await page.goto(origin + "/fr/?test=private");
  const decline = page.getByText("Refuser", { exact: true });
  await decline.click();
  await page.reload();
  assert.equal(tags, 0);
  assert.equal(events.length, 0);
  assert.equal(await page.locator(".rf-consent:visible").count(), 0);
  await page.locator(".rf-settings").click();
  await page.getByText("Accepter", { exact: true }).click();
  await page.waitForFunction(() => window.google_tag_manager);
  await page.evaluate(() => document.addEventListener("click", e => e.preventDefault(), { once: true }));
  await Promise.all([
    page.waitForResponse(res => (res.url() + res.request().postData()).includes("en=app_store_click")),
    page.locator(".actions a").first().click(),
  ]);
  assert.equal(tags, 1);
  for (const name of ["page_view", "app_store_click"]) {
    assert.equal(events.filter(event => event.includes("en=" + name)).length, 1);
  }
  assert.ok(events.every(event => !event.includes("test=private")));
  const cookies = await context.cookies();
  assert.ok(cookies.length && cookies.every(c => c.domain === "reelfin.flowly.ovh"));
  await page.locator(".rf-settings").click();
  await Promise.all([page.waitForEvent("load"), decline.click()]);
  assert.equal(tags, 1);
  assert.equal((await context.cookies()).length, 0);
  console.log("Consent, GA4 page view, App Store click and withdrawal verified.");
}

(async () => {
  const browser = await chromium.launch({ channel: "chrome" });
  try { await check(browser); } finally { await browser.close(); }
})();
