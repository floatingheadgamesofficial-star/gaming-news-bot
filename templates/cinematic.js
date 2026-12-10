// Adds the cinematic finish over a scene. The light source is the art's element with id="light"
// (a circle or anything with a box), else the brightest-looking default near the top right.
window.addCinematic = function (host, opts) {
  opts = opts || {};
  const W = host.clientWidth, H = host.clientHeight;
  let lx = W * 0.72, ly = H * 0.22;
  const light = host.querySelector("#light");
  if (light) {
    const r = light.getBoundingClientRect(), h = host.getBoundingClientRect();
    lx = r.left - h.left + r.width / 2; ly = r.top - h.top + r.height / 2;
  }
  const c = document.createElement("div");
  c.className = "cine";
  c.style.setProperty("--lx", lx + "px"); c.style.setProperty("--ly", ly + "px");
  const rnd = (function (s) { return function () { s = (s * 16807) % 2147483647; return s / 2147483647; }; })(opts.seed || 42);
  let dust = "";
  for (let i = 0; i < (opts.dust || 46); i++) {
    const s = 1.5 + rnd() * 4.5, x = rnd() * W, y = H * 0.15 + rnd() * H * 0.8;
    const dx = (rnd() * 80 - 40) + "px", dy = -(40 + rnd() * 140) + "px", o = 0.25 + rnd() * 0.6, blur = rnd() > 0.7 ? 2 : 0;
    dust += `<i style="left:${x}px;top:${y}px;width:${s}px;height:${s}px;opacity:${o};filter:blur(${blur}px);--dx:${dx};--dy:${dy};animation:drift ${7 + rnd() * 5}s linear both"></i>`;
  }
  if (host.querySelector("image.photo")) { // a real screenshot: keep the colour grade, vignette and grain, skip fake light and dust
    c.innerHTML = `<div class="grade"></div><div class="vig"></div><div class="grain"></div>`; host.appendChild(c); return;
  }
  c.innerHTML = `<div class="bloom"></div><div class="glow"></div><div class="rays"></div><div class="haze"></div><div class="dust">${dust}</div><div class="grade"></div><div class="vig"></div><div class="grain"></div>`;
  host.appendChild(c);
};
