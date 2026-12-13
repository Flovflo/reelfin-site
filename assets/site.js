const header = document.querySelector(".site-header");
const menuButton = document.querySelector(".menu-toggle");
const menu = document.querySelector("#mobile-menu");

const closeMenu = () => {
  menuButton?.setAttribute("aria-expanded", "false");
  if (menu) menu.hidden = true;
};

menuButton?.addEventListener("click", () => {
  const isOpen = menuButton.getAttribute("aria-expanded") === "true";
  menuButton.setAttribute("aria-expanded", String(!isOpen));
  if (menu) menu.hidden = isOpen;
});
menu?.addEventListener("click", (event) => {
  if (event.target.closest("a")) closeMenu();
});
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && menuButton?.getAttribute("aria-expanded") === "true") {
    closeMenu();
    menuButton.focus();
  }
});
window.matchMedia("(min-width: 761px)").addEventListener("change", (event) => {
  if (event.matches) closeMenu();
});
if (menuButton && menu) document.documentElement.classList.add("has-menu");
const updateHeader = () => header?.classList.toggle("is-scrolled", window.scrollY > 12);
updateHeader();
window.addEventListener("scroll", updateHeader, { passive: true });

// All thumbnails are ordinary image links if a modal viewer is unavailable.
const viewer = document.querySelector(".viewer");
if (viewer?.showModal) {
  const tour = [...document.querySelectorAll(".scene")];
  const heading = viewer.querySelector("h2");
  const stage = viewer.querySelector(".stage");
  const nav = viewer.querySelector(".viewer-nav");
  let index;

  function display(link) {
    index = tour.indexOf(link);
    const image = new Image();
    image.alt = link.querySelector("img")?.alt || link.textContent.trim();
    image.src = link.href;
    heading.textContent = index < 0 ? image.alt : image.alt + " · " + link.dataset.device;
    nav.hidden = index < 0;
    nav.querySelector("p").textContent = link.dataset.caption || "";
    stage.replaceChildren(image);
  }

  function move(delta) {
    if (index >= 0) display(tour[(index + delta + tour.length) % tour.length]);
  }

  for (const link of document.querySelectorAll(".scene, .capture, [data-player]")) {
    link.addEventListener("click", event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      display(link.hasAttribute("data-player") ? tour[0] : link);
      // Pointer activation in WebKit can leave the document body focused.
      link.focus({ preventScroll: true });
      viewer.showModal();
    });
  }
  viewer.querySelector(".dismiss").addEventListener("click", () => viewer.close());
  viewer.addEventListener("click", event => {
    if (event.target === viewer) viewer.close();
  });
  viewer.querySelector(".previous").addEventListener("click", () => move(-1));
  viewer.querySelector(".next").addEventListener("click", () => move(1));
  viewer.addEventListener("keydown", event => {
    if (event.key === "ArrowRight") move(1);
    if (event.key === "ArrowLeft") move(-1);
  });
  let start;
  stage.addEventListener("touchstart", event => {
    start = event.touches.length === 1 ? event.touches[0] : null;
  }, {passive: true});
  stage.addEventListener("touchend", event => {
    if (!start || window.visualViewport?.scale > 1) return;
    const dx = event.changedTouches[0].clientX - start.clientX;
    const dy = event.changedTouches[0].clientY - start.clientY;
    if (Math.abs(dx) > Math.max(50, Math.abs(dy) * 2)) move(dx < 0 ? 1 : -1);
    start = null;
  }, {passive: true});
}
