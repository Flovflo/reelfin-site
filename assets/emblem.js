// Map each white speck to a real pixel of the mark. The same specks form
// the second mark at the bottom, so scrolling backwards retraces the motion.
(() => {
  const logo = document.querySelector(".emblem");
  const closing = document.querySelector(".closing-emblem");
  const canvas = document.querySelector(".dust");
  const ctx = canvas?.getContext("2d");
  if (!ctx || !logo || !closing) return;

  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const smooth = value => {
    const t = Math.max(0, Math.min(1, value));
    return t * t * (3 - 2 * t);
  };

  function sample() {
    const grid = document.createElement("canvas");
    const n = innerWidth < 700 ? 76 : 110;
    grid.width = grid.height = n;
    const c = grid.getContext("2d");
    c.drawImage(logo, 0, 0, n, n);
    const pixels = c.getImageData(0, 0, n, n).data;
    const points = [];
    for (let i = 0; i < n * n; i++) {
      if (pixels[4 * i + 3] < 128) continue;
      const angle = Math.random() * Math.PI * 2;
      points.push({
        u: (i % n + .5) / n - .5, v: (Math.floor(i / n) + .5) / n - .5,
        x: Math.random(), y: Math.random(),
        sx: Math.cos(angle), sy: Math.sin(angle),
        delay: Math.random() * .28,
        light: .3 + pixels[4 * i + 1] / 370,
        size: .75 + Math.random() * 1.15
      });
    }
    return points;
  }

  let points;
  let width, height, first, last;
  let frame = 0, previous = 0, position = scrollY;
  let arrival = 0;

  function center(element) {
    const rect = element.getBoundingClientRect();
    return { x: rect.left + rect.width / 2, y: rect.top + scrollY + rect.height / 2, size: rect.width };
  }

  function measure() {
    if (reduced.matches) return;
    width = canvas.clientWidth;
    height = canvas.clientHeight;
    const scale = Math.min(devicePixelRatio, 2);
    canvas.width = Math.round(width * scale);
    canvas.height = Math.round(height * scale);
    ctx.setTransform(scale, 0, 0, scale, 0, 0);
    ctx.fillStyle = "#fff";
    first = center(logo);
    last = center(closing);
    schedule();
  }

  function draw(now) {
    frame = 0;
    const elapsed = previous ? Math.min(60, now - previous) : 16;
    previous = now;
    position += (scrollY - position) * (1 - Math.exp(-elapsed / 70));
    if (Math.abs(position - scrollY) < .25) position = scrollY;

    const intro = arrival ? 1 - smooth((now - arrival) / 1400) : 0;
    const leaving = Math.max(intro, smooth(position / (first.y + first.size * .25)));
    const entering = smooth((position + height - last.y) / Math.min(320, height * .44));
    const mark = entering > 0 ? last : first;
    const loose = entering > 0 ? 1 - entering : leaving;
    const dust = smooth(loose / .19);
    logo.style.opacity = String(1 - smooth(leaving / .19));
    closing.style.opacity = String(1 - smooth((1 - entering) / .19));
    ctx.clearRect(0, 0, width, height);

    if (dust > 0) {
      const cy = mark.y - position;
      const spread = Math.max(0, (loose - .09) / .91);
      const visibility = dust * (1 - .63 * smooth((spread - .5) * 2));
      const drift = position * .00012;
      for (const p of points) {
        const t = smooth((spread - p.delay) / (1 - p.delay));
        const arc = 4 * t * (1 - t) * mark.size * .36;
        const x = (1 - t) * (mark.x + p.u * mark.size) + t * p.x * width + p.sx * arc;
        const y = (1 - t) * (cy + p.v * mark.size) + p.sy * arc
          + t * (((p.y - drift * p.size) % 1 + 1) % 1) * height;
        const size = p.size * (1.1 - .28 * t);
        ctx.globalAlpha = visibility * p.light;
        ctx.fillRect(x, y, size, size);
      }
    }
    if (intro > 0 || position !== scrollY) schedule();
    else previous = 0;
  }

  function schedule() {
    if (!frame && points && first && !reduced.matches && !document.hidden)
      frame = requestAnimationFrame(draw);
  }

  function reset() {
    cancelAnimationFrame(frame);
    frame = previous = arrival = 0;
    position = scrollY;
    logo.style.removeProperty("opacity");
    closing.style.removeProperty("opacity");
    if (reduced.matches) {
      canvas.width = canvas.height = 0;
      return;
    }
    measure();
  }

  logo.decode().then(() => {
    points = sample();
    reset();
    if (!reduced.matches && scrollY === 0 && !location.hash) arrival = performance.now();
    const observer = new ResizeObserver(measure);
    observer.observe(document.body);
    observer.observe(canvas);
    window.addEventListener("scroll", schedule, { passive: true });
    reduced.addEventListener("change", reset);
    document.addEventListener("visibilitychange", reset);
  }).catch(() => {
    // When pixel access is unavailable, keep both original images visible.
    logo.style.removeProperty("opacity");
    closing.style.removeProperty("opacity");
  });
})();
