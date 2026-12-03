// podbag.dev home page: plays the scenes (see scenes.css). A scene's CSS animations last one
// second in all; this file runs that second over the scene's data-play ms each time the
// scene's picture comes into view, and counts its numbers up on the way. A picture that leaves
// the window goes back to its first frame, out of sight, ready to play again.
// Reduced motion, or no script: nothing moves and each scene shows its last frame.
(() => {
  const scenes = [...document.querySelectorAll("[data-scene]")];
  if (!scenes.length || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  if (!document.documentElement.getAnimations) return; // else the parts would stay at frame 0
  const root = document.documentElement;
  root.classList.add("scenes-on");

  const GROUP = root.dataset.group || ",";
  const DECIMAL = root.dataset.decimal || ".";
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

  // Puts SCENE at P, from 0 (its start) to 1 (its end).
  function seek(scene, p) {
    for (const animation of scene.getAnimations({ subtree: true })) {
      animation.pause();
      animation.currentTime = p * 1000;
    }
    for (const c of counters.get(scene)) {
      const t = clamp((p - c.at) / c.span);
      c.el.textContent = format(c.to * (c.linear ? t : ease(t)), c.decimals);
    }
  }

  const frames = new Map();
  function stop(scene) {
    cancelAnimationFrame(frames.get(scene));
    frames.delete(scene);
  }
  function play(scene) {
    stop(scene);
    const length = +scene.dataset.play || 4000;
    const start = performance.now();
    const step = (now) => {
      const p = clamp((now - start) / length);
      seek(scene, p);
      if (p < 1) frames.set(scene, requestAnimationFrame(step));
      else frames.delete(scene);
    };
    frames.set(scene, requestAnimationFrame(step));
  }

  // The picture, not the whole scene: on phones the text comes first. 40% of a picture fits in
  // the window even on a phone held sideways.
  const ready = new Set(scenes);
  const seen = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      const scene = entry.target.closest("[data-scene]");
      if (!entry.isIntersecting) {
        stop(scene);
        seek(scene, 0);
        ready.add(scene);
      } else if (entry.intersectionRatio >= 0.39 && ready.has(scene)) {
        ready.delete(scene);
        play(scene);
      }
    }
  }, { threshold: [0, 0.4] });
  for (const scene of scenes) {
    seek(scene, 0);
    seen.observe(scene.querySelector(".scene-art"));
  }
})();
