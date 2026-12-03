// podbag.dev home page: moves the scenes (see scenes.css). A scene's CSS animations last one
// second in all; this file sets that second's time, and the counters, from where the reader is.
// Wide windows: the scene stays on screen and the scroll position is the time, both ways.
// Narrow windows: the scene plays once, in PLAY ms, when it comes into view.
// Reduced motion, or no script: nothing moves and each scene shows its last frame.
(() => {
  const scenes = [...document.querySelectorAll("[data-scene]")];
  if (!scenes.length || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  if (!document.documentElement.getAnimations) return; // else the parts would stay at frame 0
  const root = document.documentElement;
  root.classList.add("scenes-on");

  const PLAY = 3500;
  const GROUP = root.dataset.group || ",";
  const DECIMAL = root.dataset.decimal || ".";
  const pinned = matchMedia("(min-width: 901px) and (min-height: 620px)");
  const clamp = (value) => Math.min(1, Math.max(0, value));
  const ease = (t) => 1 - (1 - t) ** 3;
  const format = (value, decimals) => {
    const [whole, part] = value.toFixed(decimals).split(".");
    return whole.replace(/\B(?=(\d{3})+(?!\d))/g, GROUP) + (part ? DECIMAL + part : "");
  };

  const counters = new Map(scenes.map((scene) => [scene, [...scene.querySelectorAll("[data-to]")].map((el) => ({
    el, to: +el.dataset.to, at: +el.dataset.at, span: +el.dataset.for,
    decimals: +(el.dataset.dec || 0), linear: "linear" in el.dataset,
  }))]));
  const where = new Map();
  const played = new Set();

  // Puts SCENE at P, from 0 (its start) to 1 (its end).
  function seek(scene, p) {
    if (where.get(scene) === p) return;
    where.set(scene, p);
    for (const animation of scene.getAnimations({ subtree: true })) {
      animation.pause();
      animation.currentTime = p * 1000;
    }
    for (const c of counters.get(scene)) {
      const t = clamp((p - c.at) / c.span);
      c.el.textContent = format(c.to * (c.linear ? t : ease(t)), c.decimals);
    }
  }

  let queued = false;
  function follow() {
    queued = false;
    if (!pinned.matches) return;
    for (const scene of scenes) {
      const box = scene.getBoundingClientRect();
      if (box.bottom < 0 || box.top > innerHeight) continue;
      const stage = scene.firstElementChild;
      const top = parseFloat(getComputedStyle(stage).top) || 0;
      seek(scene, clamp((top - box.top) / (box.height - stage.offsetHeight)));
    }
  }
  const queue = () => {
    if (!queued) requestAnimationFrame(follow);
    queued = true;
  };

  function play(scene) {
    played.add(scene);
    const start = performance.now();
    const step = (now) => {
      if (pinned.matches) return;
      const p = clamp((now - start) / PLAY);
      seek(scene, p);
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }
  const seen = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting || pinned.matches) continue;
      seen.unobserve(entry.target);
      play(entry.target);
    }
  }, { threshold: 0.3 });

  function setup() {
    for (const scene of scenes) {
      seen.unobserve(scene);
      if (pinned.matches) continue;
      if (played.has(scene)) {
        seek(scene, 1);
      } else {
        seek(scene, 0);
        seen.observe(scene);
      }
    }
    queue();
  }
  pinned.addEventListener("change", setup);
  addEventListener("scroll", queue, { passive: true });
  addEventListener("resize", queue);
  setup();
})();
