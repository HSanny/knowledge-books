/* Shared behaviour for the handbook: theme, sidebar filter, mobile menu, graph.
   No storage APIs and no network fetches, so every page also works from file://. */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------------------------------------------------------------- theme */
  var mq = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)");
  function setTheme(t) {
    document.documentElement.dataset.theme = t;
    var b = $("#themeb");
    if (b) b.textContent = t === "dark" ? "Light" : "Dark";
    if (window.__graphDraw) window.__graphDraw();
  }
  setTheme(mq && mq.matches ? "dark" : "light");
  if (mq && mq.addEventListener) {
    mq.addEventListener("change", function (e) { setTheme(e.matches ? "dark" : "light"); });
  }
  document.addEventListener("click", function (e) {
    if (e.target.id === "themeb") {
      setTheme(document.documentElement.dataset.theme === "dark" ? "light" : "dark");
    }
    if (e.target.id === "menub") $("#sidebar").classList.toggle("open");
    if (e.target.closest("#tree a") && window.innerWidth <= 900) {
      $("#sidebar").classList.remove("open");
    }
  });

  /* ------------------------------------------------- sidebar filter (no fetch) */
  var search = $("#search");
  if (search) {
    search.addEventListener("input", function () {
      var q = search.value.trim().toLowerCase();
      var total = 0;
      $$(".chap").forEach(function (ch) {
        var shown = 0;
        $$("li", ch).forEach(function (li) {
          var a = $("a", li);
          var hit = !q ||
            (a.dataset.t || "").indexOf(q) >= 0 ||
            (a.dataset.s || "").indexOf(q) >= 0;
          li.style.display = hit ? "" : "none";
          if (hit) shown++;
        });
        ch.style.display = shown ? "" : "none";
        var cnt = $(".cnt", ch);
        if (cnt) cnt.textContent = shown;
        if (q) ch.open = true;
        total += shown;
      });
      var none = $("#nores");
      if (none) none.style.display = total ? "none" : "block";
    });
    /* "/" focuses search, like most doc sites */
    document.addEventListener("keydown", function (e) {
      if (e.key === "/" && document.activeElement !== search) {
        e.preventDefault(); search.focus();
      }
      if (e.key === "Escape" && document.activeElement === search) {
        search.value = ""; search.dispatchEvent(new Event("input")); search.blur();
      }
    });
  }

  /* Keep the active sidebar entry in view -- by scrolling the tree container only.
     scrollIntoView() would also scroll the window and push the article under the toolbar. */
  var active = $("#tree a.on"), tree = $("#tree");
  if (active && tree) {
    tree.scrollTop = active.offsetTop - tree.clientHeight / 2 + active.offsetHeight / 2;
  }

  /* ---------------------------------------------------------------- graph */
  var cv = $("#gcanvas");
  if (!cv) return;
  var DB = JSON.parse($("#gdata").textContent);
  var base = cv.dataset.base || "";
  var cx = cv.getContext("2d");
  var adj = {};
  DB.nodes.forEach(function (n) { adj[n.id] = []; });
  DB.edges.forEach(function (e) { adj[e.f].push(e.t); adj[e.t].push(e.f); });

  var active_types = {};
  Object.keys(DB.types).forEach(function (k) { active_types[k] = true; });
  var sim = { alpha: 1, tx: 0, ty: 0, scale: 0.78, hover: null, w: 0, h: 0 };

  var R = 320;
  sim.nodes = DB.nodes.map(function (n, i) {
    var a = (i / DB.nodes.length) * Math.PI * 2;
    return { id: n.id, t: n.type, title: n.title, sum: n.summary, deg: n.deg,
             x: Math.cos(a) * R, y: Math.sin(a) * R, vx: 0, vy: 0 };
  });
  var idx = {};
  sim.nodes.forEach(function (n, i) { idx[n.id] = i; });
  sim.links = DB.edges.map(function (e) { return { s: idx[e.f], t: idx[e.t] }; });
  var degs = sim.nodes.map(function (n) { return n.deg; }).sort(function (a, b) { return b - a; });
  sim.hubDeg = degs[Math.floor(degs.length * 0.15)] || 6;

  function vis(n) { return active_types[n.t]; }
  function radius(n) { return 3.5 + Math.min(9, Math.sqrt(n.deg || 1) * 2.1); }

  function step() {
    var N = sim.nodes, a = sim.alpha, i, j;
    for (i = 0; i < N.length; i++) {
      var p = N[i]; if (!vis(p)) continue;
      for (j = i + 1; j < N.length; j++) {
        var q = N[j]; if (!vis(q)) continue;
        var dx = q.x - p.x, dy = q.y - p.y, d2 = dx * dx + dy * dy;
        if (d2 < 1) { d2 = 1; dx = 0.5; dy = -0.5; }
        if (d2 > 250000) continue;
        var f = 2100 / d2, d = Math.sqrt(d2);
        p.vx -= dx / d * f; p.vy -= dy / d * f;
        q.vx += dx / d * f; q.vy += dy / d * f;
      }
    }
    sim.links.forEach(function (l) {
      var p = N[l.s], q = N[l.t];
      if (!vis(p) || !vis(q)) return;
      var dx = q.x - p.x, dy = q.y - p.y, d = Math.max(1, Math.sqrt(dx * dx + dy * dy));
      var f = (d - 140) * 0.010;
      p.vx += dx / d * f; p.vy += dy / d * f;
      q.vx -= dx / d * f; q.vy -= dy / d * f;
    });
    N.forEach(function (n) {
      if (!vis(n)) return;
      n.vx -= n.x * 0.0012; n.vy -= n.y * 0.0012;
      n.vx *= 0.86; n.vy *= 0.86;
      n.x += n.vx * a; n.y += n.vy * a;
    });
    sim.alpha *= 0.996;
  }

  function size() {
    var r = cv.getBoundingClientRect(), dpr = window.devicePixelRatio || 1;
    cv.width = r.width * dpr; cv.height = r.height * dpr;
    cx.setTransform(dpr, 0, 0, dpr, 0, 0);
    sim.w = r.width; sim.h = r.height;
  }
  function css(v) {
    return getComputedStyle(document.documentElement).getPropertyValue(v).trim();
  }

  function draw() {
    var W = sim.w, H = sim.h;
    cx.clearRect(0, 0, W, H);
    cx.save();
    cx.translate(W / 2 + sim.tx, H / 2 + sim.ty);
    cx.scale(sim.scale, sim.scale);
    var hov = sim.hover, near = {};
    if (hov) { near[hov.id] = 1; (adj[hov.id] || []).forEach(function (i) { near[i] = 1; }); }

    cx.lineWidth = 1 / sim.scale;
    sim.links.forEach(function (l) {
      var p = sim.nodes[l.s], q = sim.nodes[l.t];
      if (!vis(p) || !vis(q)) return;
      var lit = hov && near[p.id] && near[q.id];
      cx.strokeStyle = lit ? css("--accent") : css("--line");
      cx.globalAlpha = hov ? (lit ? 0.9 : 0.12) : 0.5;
      cx.beginPath(); cx.moveTo(p.x, p.y); cx.lineTo(q.x, q.y); cx.stroke();
    });
    cx.globalAlpha = 1;

    sim.nodes.forEach(function (n) {
      if (!vis(n)) return;
      var dim = hov && !near[n.id];
      cx.globalAlpha = dim ? 0.18 : 1;
      cx.beginPath(); cx.arc(n.x, n.y, radius(n), 0, Math.PI * 2);
      cx.fillStyle = (DB.types[n.t] || {}).color || "#888";
      cx.fill();
      if (hov && n.id === hov.id) {
        cx.lineWidth = 2 / sim.scale; cx.strokeStyle = css("--ink"); cx.stroke();
      }
      var labelled = hov ? near[n.id]
        : (sim.scale > 1.25 || (sim.scale > 0.6 && n.deg >= sim.hubDeg));
      if (labelled) {
        cx.globalAlpha = dim ? 0.18 : 0.85;
        cx.fillStyle = css("--ink");
        cx.font = (11 / sim.scale) + "px ui-sans-serif,system-ui,sans-serif";
        cx.textAlign = "center";
        cx.fillText(n.title.length > 26 ? n.title.slice(0, 25) + "…" : n.title,
                    n.x, n.y - radius(n) - 4 / sim.scale);
      }
    });
    cx.globalAlpha = 1;
    cx.restore();
  }
  window.__graphDraw = draw;

  function world(ev) {
    var r = cv.getBoundingClientRect();
    return { x: (ev.clientX - r.left - sim.w / 2 - sim.tx) / sim.scale,
             y: (ev.clientY - r.top - sim.h / 2 - sim.ty) / sim.scale };
  }
  function pick(ev) {
    var p = world(ev), best = null, bd = 16 / sim.scale;
    sim.nodes.forEach(function (n) {
      if (!vis(n)) return;
      var d = Math.sqrt((n.x - p.x) * (n.x - p.x) + (n.y - p.y) * (n.y - p.y));
      if (d < Math.max(bd, radius(n) + 4) && (!best || d < bd)) { best = n; bd = d; }
    });
    return best;
  }

  var drag = null;
  cv.addEventListener("mousedown", function (ev) {
    drag = { x: ev.clientX, y: ev.clientY, tx: sim.tx, ty: sim.ty, moved: false };
  });
  window.addEventListener("mouseup", function () { setTimeout(function () { drag = null; }, 0); });
  cv.addEventListener("mousemove", function (ev) {
    var tip = $("#gtip");
    if (drag) {
      sim.tx = drag.tx + (ev.clientX - drag.x);
      sim.ty = drag.ty + (ev.clientY - drag.y);
      if (Math.abs(ev.clientX - drag.x) + Math.abs(ev.clientY - drag.y) > 4) drag.moved = true;
      tip.style.display = "none"; return;
    }
    var n = pick(ev); sim.hover = n;
    if (n) {
      var r = cv.getBoundingClientRect();
      tip.style.display = "block";
      tip.innerHTML = "<b></b><span></span>";
      tip.firstChild.textContent = n.title;
      tip.lastChild.textContent = n.sum;
      tip.style.left = Math.min(ev.clientX - r.left + 14, r.width - 300) + "px";
      tip.style.top = (ev.clientY - r.top + 14) + "px";
    } else tip.style.display = "none";
  });
  cv.addEventListener("click", function (ev) {
    if (drag && drag.moved) return;
    var n = pick(ev);
    if (n) location.href = base + n.id + "/";
  });
  cv.addEventListener("wheel", function (ev) {
    ev.preventDefault();
    sim.scale = Math.max(0.22, Math.min(4, sim.scale * (ev.deltaY < 0 ? 1.11 : 0.9)));
  }, { passive: false });
  window.addEventListener("resize", function () { size(); draw(); });

  var box = $("#legendbody");
  Object.keys(DB.types).forEach(function (k) {
    var v = DB.types[k];
    var count = DB.nodes.filter(function (n) { return n.type === k; }).length;
    var lab = document.createElement("label");
    lab.innerHTML = '<input type="checkbox" checked><span class="dot" style="background:' +
      v.color + '"></span>' + v.label + '<span class="lg-cnt">' + count + "</span>";
    lab.querySelector("input").onchange = function (e) {
      active_types[k] = e.target.checked;
      sim.alpha = Math.max(sim.alpha, 0.4); draw();
    };
    box.appendChild(lab);
  });

  size();
  (function loop() {
    if (sim.alpha > 0.02) step();
    draw();
    requestAnimationFrame(loop);
  })();
})();
