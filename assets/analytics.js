// Only the public GA4 web measurement ID belongs here.
(() => {
  const id = "G-FXBK0Y712B";
  if (!/^G-[A-Z0-9]{6,}$/.test(id) || location.hostname !== "reelfin.flowly.ovh") return;

  const key = "reelfin.analytics.v1";
  const lifetime = 180 * 86400;
  const fr = document.documentElement.lang === "fr";
  const text = fr ? {
    title: "Mesure d’audience", accept: "Accepter", refuse: "Refuser",
    body: "Avec votre accord, Google Analytics utilise des cookies pour mesurer les visites du site et les clics vers l’App Store. Vous pouvez changer d’avis en bas de page.",
    more: "Confidentialité"
  } : {
    title: "Website analytics", accept: "Accept", refuse: "Decline",
    body: "With your permission, Google Analytics uses cookies to count site visits and clicks to the App Store. You can change your choice in the footer.",
    more: "Privacy"
  };

  function choice() {
    try {
      const value = JSON.parse(localStorage.getItem(key));
      if (value?.until > Date.now() && typeof value.allow === "boolean") return value.allow;
    } catch { /* Storage may be disabled. Keep tracking off by default. */ }
    return null;
  }

  const settings = document.createElement("button");
  settings.className = "rf-settings";
  settings.textContent = text.title;
  document.querySelector(".site-footer__links")?.append(settings);
  const panel = document.createElement("section");
  panel.className = "rf-consent";
  panel.setAttribute("aria-label", text.title);
  panel.innerHTML = `<p>${text.body} <a href="/privacy.html#website-analytics">${text.more}</a></p>
    <div><button type="button">${text.refuse}</button><button type="button">${text.accept}</button></div>`;
  const [decline, accept] = panel.querySelectorAll("button");
  const style = document.createElement("style");
  style.textContent = `
    .rf-consent {position:fixed;z-index:90;bottom:max(12px,env(safe-area-inset-bottom));left:50%;transform:translateX(-50%);width:min(760px,94vw);max-height:58vh;overflow:auto;background:#181b20;color:#f7f7f5;border:1px solid #494d51;border-radius:20px;padding:16px 20px;box-shadow:0 6px 30px #0006;font-size:14px;line-height:1.45}
    .rf-consent p {margin:0;font:inherit;color:inherit}
    .rf-consent a {text-decoration:underline;color:#b7eceb}
    .rf-consent div {display:flex;gap:12px;margin-top:12px}
    .rf-consent button,.rf-settings {background:transparent;color:inherit;font:inherit;border:0;padding:0;cursor:pointer}
    .rf-consent button {border:1px solid #82878e;border-radius:24px;min-height:44px;flex:1}
    .rf-settings:hover,.rf-consent button:hover {color:#b7eceb}`;
  document.head.append(style);
  document.body.append(panel);
  settings.onclick = () => { panel.hidden = false; decline.focus(); };

  let active = false;
  function tag() { window.dataLayer.push(arguments); }
  function enable() {
    if (active) return;
    active = true;
    window.dataLayer = window.dataLayer || [];
    window["ga-disable-" + id] = false;
    tag("consent", "default", {
      analytics_storage: "granted", ad_storage: "denied",
      ad_user_data: "denied", ad_personalization: "denied"
    });
    const options = {
      cookie_prefix: "rf",
      allow_google_signals: false, allow_ad_personalization_signals: false,
      cookie_domain: "none", cookie_expires: lifetime, cookie_update: false,
      page_location: location.origin + location.pathname,
      page_referrer: document.referrer ? new URL(document.referrer).origin : ""
    };
    tag("set", options);
    tag("js", new Date());
    tag("config", id, options);
    const loader = document.createElement("script");
    loader.async = true;
    loader.referrerPolicy = "origin";
    loader.src = "https://www.googletagmanager.com/gtag/js?id=" + id;
    document.head.append(loader);
  }

  function disable() {
    window["ga-disable-" + id] = true;
    for (const name of ["rf_ga", "rf_ga_" + id.slice(2)]) {
      document.cookie = name + "=; Max-Age=0; Path=/; Secure; SameSite=Lax";
    }
  }

  function save(allow) {
    try {
      localStorage.setItem(key, JSON.stringify({allow, until: Date.now() + lifetime * 1000}));
    } catch { /* Apply the choice for this page only. */ }
    panel.hidden = true;
    if (allow) enable();
    else {
      disable();
      if (active) location.reload();
    }
  }
  accept.onclick = () => save(true);
  decline.onclick = () => save(false);
  window.addEventListener("storage", event => {
    if (event.key === key || event.key === null) {
      if (active && choice() !== true) disable();
      location.reload();
    }
  });
  window.addEventListener("pageshow", event => {
    if (event.persisted && active && choice() !== true) {
      disable();
      location.reload();
    }
  });
  document.addEventListener("click", event => {
    const link = event.target.closest("a");
    if (!active || !link || link.hostname !== "apps.apple.com" || !link.pathname.endsWith("/id6762079357")) return;
    tag("event", "app_store_click", {
      page_language: fr ? "fr" : "en",
      placement: link.closest("header") ? "header" : link.closest(".final-cta") ? "closing" : "main"
    });
  }, true);
  const allowed = choice();
  panel.hidden = allowed !== null;
  if (allowed) enable();
})();
