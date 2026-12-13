// The image is the resting state. Only the short burst needs animation frames.
(() => {
  const button = document.querySelector(".emblem");
  if (!button) return;
  const logo = button.querySelector("img");
  const canvas = button.nextElementSibling;
  const ctx = canvas.getContext("2d");
  if (!ctx) return;

  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const turn = Math.PI * 2;
  const ease = value => {
    const t = Math.min(1, Math.max(0, value));
    return t * t * (3 - 2 * t);
  };

  // Cache the rim, reflected light and caustic once per colour.
  function glass(tint) {
    const sprite = document.createElement("canvas");
    sprite.width = sprite.height = 96;
    const c = sprite.getContext("2d");
    c.translate(48, 48);
    const fill = c.createRadialGradient(0, 0, 4, 0, 0, 44);
    fill.addColorStop(0, "#10203222");
    fill.addColorStop(.58, "#111b2b48");
    fill.addColorStop(.82, tint + "48");
    fill.addColorStop(.91, "#11182295");
    fill.addColorStop(.975, tint + "cd");
    fill.addColorStop(1, "#ffffff30");
    c.fillStyle = fill;
    c.beginPath();
    c.arc(0, 0, 44, 0, turn);
    c.fill();
    c.lineCap = "round";
    for (const [radius, start, end, width, colour] of [
      [39, 3.42, 4.77, 3, "#ffffffbf"], [33, 3.76, 4.27, 6, "#ffffffef"],
      [35, .63, 1.65, 6, tint + "a8"], [41, .18, 1.14, 2, "#ffffffbc"]
    ]) {
      c.beginPath();
      c.arc(0, 0, radius, start, end);
      c.strokeStyle = colour;
      c.lineWidth = width;
      c.stroke();
    }
    const glint = c.createRadialGradient(-22, -24, 1, -22, -24, 18);
    glint.addColorStop(0, "#ffffffdf");
    glint.addColorStop(1, "#ffffff00");
    c.fillStyle = glint;
    c.fillRect(-42, -44, 40, 40);
    return sprite;
  }

  function prepare() {
    // Sample only the opaque parts of the actual ReelFin icon.
    const sampler = document.createElement("canvas");
    const n = 64;
    sampler.width = sampler.height = n;
    const pixels = sampler.getContext("2d");
    pixels.drawImage(logo, 0, 0, n, n);
    const rgba = pixels.getImageData(0, 0, n, n).data;
    const colours = [glass("#a9eaff"), glass("#c5bfff"), glass("#f4fffe")];
    const drops = [];
    let seed = 39;
    const random = () => (seed = seed * 16807 % 2147483647) / 2147483647;

    for (let i = 0; i < n * n; i++) {
      if (rgba[4 * i + 3] < 100) continue;
      const x = (i % n + random()) / n - .5;
      const y = (Math.floor(i / n) + random()) / n - .5;
      const angle = Math.atan2(y, x) + (random() - .5) * 3.2;
      const distance = .04 + .94 * random();
      const depth = random();
      drops.push({
        x, y, dx: Math.cos(angle) * distance, dy: Math.sin(angle) * distance,
        bend: (random() - .5) * .55, delay: random() * .23,
        light: .3 + rgba[4 * i + 1] / 370,
        radius: .003 + .013 * depth + .038 * depth ** 24,
        sprite: colours[i % colours.length]
      });
    }
    drops.sort((a, b) => a.radius - b.radius);

    // A few satellites remain around the emblem when the burst settles.
    const satellites = Array.from({length: 66}, (_, i) => {
      const angle = i * 2.4;
      const distance = .61 + random() * .36;
      return {
        x: Math.cos(angle) * distance, y: Math.sin(angle) * distance,
        r: i % 9 === 0 ? .032 + random() * .032 : .002 + random() ** 3 * .018,
        opacity: .24 + random() * .63, sprite: colours[i % colours.length]
      };
    });

    let width, height, size, orbitX, orbitY;
    let frame = 0;
    let start = 0;
    let visible = false;
    let originX = 0, originY = 0;

    function paint(time) {
      ctx.clearRect(-width / 2, -height / 2, width, height);
      const pulse = ease(time / .65) * (1 - ease((time - .8) / 1.4));
      for (const dot of satellites) {
        const r = dot.r * size;
        const x = dot.x * orbitX * (1 + pulse * .16);
        const y = dot.y * orbitY * (1 + pulse * .12);
        ctx.globalAlpha = dot.opacity * (1 - .5 * pulse);
        ctx.drawImage(dot.sprite, x - r, y - r, 2 * r, 2 * r);
      }

      const dissolve = ease((time - .08) / .23) * (1 - ease((time - 1.88) / .34));
      logo.style.opacity = String(1 - dissolve);
      if (!dissolve) return;
      for (const d of drops) {
        const t = time - d.delay;
        const launch = 1 - (1 - Math.min(1, Math.max(0, t / .84))) ** 3;
        const spread = launch * (1 - ease((t - .76) / 1.22));
        const curve = d.bend * spread * Math.sin(t * 3);
        const x = d.x * size * (1 - .5 * spread) + orbitX * ((d.dx - originX) * spread - d.dy * curve);
        const y = d.y * size * (1 - .5 * spread) + orbitY * ((d.dy - originY - .085 * t) * spread + d.dx * curve);
        const r = size * (.011 + (d.radius - .011) * spread);
        const edge = (1 - (2 * x / width) ** 2 - (2 * y / height) ** 2) * size * .32;
        ctx.globalAlpha = dissolve * d.light * ease((edge - r) / (size * .14));
        ctx.drawImage(d.sprite, x - r, y - r, 2 * r, 2 * r);
      }
    }

    function rest() {
      cancelAnimationFrame(frame);
      frame = 0;
      start = 0;
      logo.style.removeProperty("opacity");
      logo.style.removeProperty("transform");
      paint(0);
    }

    function draw(now) {
      if (!start) start = now;
      const t = (now - start) / 1000;
      if (t >= 2.32 || !visible || document.hidden || button.disabled) {
        rest();
        return;
      }
      const scale = 1 - .065 * Math.sin(Math.min(1, t / .22) * Math.PI)
        + .025 * Math.sin(ease((t - 1.87) / .45) * Math.PI);
      logo.style.transform = "scale(" + scale + ")";
      paint(t);
      frame = requestAnimationFrame(draw);
    }

    function burst(event) {
      if (frame || !visible || button.disabled || document.hidden) return;
      const rect = button.getBoundingClientRect();
      const pointed = event && event.detail !== 0;
      originX = pointed ? (event.clientX - rect.left - size / 2) / size * .5 : 0;
      originY = pointed ? (event.clientY - rect.top - size / 2) / size * .5 : 0;
      frame = requestAnimationFrame(draw);
    }

    function resize() {
      width = canvas.clientWidth;
      height = canvas.clientHeight;
      size = button.getBoundingClientRect().width;
      const scale = Math.min(2, window.devicePixelRatio || 1);
      canvas.width = Math.round(width * scale);
      canvas.height = Math.round(height * scale);
      ctx.setTransform(scale, 0, 0, scale, canvas.width / 2, canvas.height / 2);
      orbitX = Math.min(width * .43, size * .91);
      orbitY = Math.min(height * .43, size * .68);
      if (!frame) paint(0);
    }

    resize();
    const observer = new ResizeObserver(resize);
    observer.observe(canvas);
    observer.observe(button);
    const updateMotion = event => {
      button.disabled = event.matches;
      if (event.matches) rest();
    };
    updateMotion(reduced);
    reduced.addEventListener("change", updateMotion);
    document.addEventListener("visibilitychange", () => { if (document.hidden) rest(); });
    button.addEventListener("click", burst);
    button.addEventListener("pointerenter", event => {
      if (event.pointerType === "mouse") burst();
    });
    let arrival;
    new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting && entry.intersectionRatio >= .55;
      clearTimeout(arrival);
      if (visible) arrival = setTimeout(burst, 520);
      else rest();
    }, { threshold: .55 }).observe(button);
  }

  // With a blocked image or a local file URL the original static mark still works.
  logo.decode().then(prepare).catch(() => { button.disabled = true; });
})();
