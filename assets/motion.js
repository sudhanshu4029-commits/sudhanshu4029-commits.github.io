/* Motion layer: a living background (chosen by <body data-bg>) plus page motion.
   Everything stops under prefers-reduced-motion and pauses when the tab is hidden. */
(function () {
  "use strict";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var root = document.documentElement;
  function css(v) { return getComputedStyle(root).getPropertyValue(v).trim() || "#1F6B4E"; }
  function rgba(hex, a) {
    hex = hex.replace("#", "");
    if (hex.length === 3) hex = hex.split("").map(function (c) { return c + c; }).join("");
    var n = parseInt(hex, 16);
    return "rgba(" + (n >> 16 & 255) + "," + (n >> 8 & 255) + "," + (n & 255) + "," + a + ")";
  }

  /* ---------------------------------------------------------- background canvas */
  var mode = document.body.getAttribute("data-bg");
  var cv, ctx, W = 0, H = 0, dpr = 1, mouse = { x: -1, y: -1, tx: -1, ty: -1 }, t0 = performance.now(), running = true;
  if (mode) {
    cv = document.createElement("canvas");
    cv.className = "bgcanvas";
    cv.setAttribute("aria-hidden", "true");
    document.body.prepend(cv);
    ctx = cv.getContext("2d");
    var size = function () {
      dpr = Math.min(window.devicePixelRatio || 1, mode === "aurora" ? 1 : 2);
      W = window.innerWidth; H = window.innerHeight;
      var s = mode === "aurora" ? 0.25 : 1; // aurora draws at quarter size, CSS blurs it up
      cv.width = Math.round(W * dpr * s); cv.height = Math.round(H * dpr * s);
      ctx.setTransform(dpr * s, 0, 0, dpr * s, 0, 0);
      if (init[mode]) init[mode]();
    };
    window.addEventListener("resize", size);
    window.addEventListener("pointermove", function (e) { mouse.tx = e.clientX; mouse.ty = e.clientY; if (mouse.x < 0) { mouse.x = e.clientX; mouse.y = e.clientY; } });
    document.addEventListener("visibilitychange", function () { running = !document.hidden; if (running) requestAnimationFrame(loop); });
  }

  var G = {}, init = {}, draw = {};
  function rnd(a, b) { return a + Math.random() * (b - a); }
  function gauss() { var u = 0, v = 0; while (!u) u = Math.random(); while (!v) v = Math.random(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); }

  /* 1. Price paths: a Monte Carlo fan of simulated paths that keeps drawing itself */
  init.paths = function () {
    G.paths = [];
    var n = W < 700 ? 14 : 26;
    for (var i = 0; i < n; i++) {
      var p = newPath(-20), stop = rnd(0.1, 1.0) * W;
      while (p.x < stop) stepPath(p, 16);
      G.paths.push(p);
    }
  };
  function stepPath(p, dt) {
    for (var s = 0; s < 2; s++) {
      p.x += p.speed * dt * 0.06;
      p.y += -p.drift * dt * 0.06 + gauss() * p.vol * 0.9;
      if (mouse.x > 0) { var dx = p.x - mouse.x, dy = p.y - mouse.y, d2 = dx * dx + dy * dy; if (d2 < 22000) p.y += dy / Math.sqrt(d2 + 1) * 1.4; }
      p.pts.push(p.x, p.y);
    }
    if (p.pts.length > 900) p.pts.splice(0, 4);
  }
  function newPath(x0) {
    var r = Math.random();
    return { x: x0 === undefined ? -20 : x0, y: H * rnd(0.35, 0.8), pts: [], drift: rnd(-0.06, 0.16), vol: rnd(1.1, 2.6), speed: rnd(0.7, 1.5),
             col: r < 0.12 ? "ox" : r < 0.3 ? "brass" : "green" };
  }
  draw.paths = function (dt) {
    ctx.clearRect(0, 0, W, H);
    var cols = { green: css("--green"), brass: css("--brass"), ox: css("--ox") };
    G.paths.forEach(function (p, k) {
      stepPath(p, dt);
      ctx.beginPath();
      for (var i = 0; i < p.pts.length; i += 2) { if (i) ctx.lineTo(p.pts[i], p.pts[i + 1]); else ctx.moveTo(p.pts[i], p.pts[i + 1]); }
      ctx.strokeStyle = rgba(cols[p.col], p.col === "green" ? 0.22 : 0.3);
      ctx.lineWidth = 1.1;
      ctx.stroke();
      ctx.beginPath(); ctx.arc(p.x, p.y, 2.2, 0, 6.3); ctx.fillStyle = rgba(cols[p.col], 0.55); ctx.fill();
      if (p.x > W + 40 || p.y < -80 || p.y > H + 80) G.paths[k] = newPath();
    });
  };

  /* 2. Filing stream: thousands of filings flow in, a few are flagged material and glow */
  init.stream = function () {
    G.parts = []; G.count = 0;
    var n = W < 700 ? 140 : 320;
    for (var i = 0; i < n; i++) G.parts.push(newPart(true));
  };
  function newPart(scatter) {
    var material = Math.random() < 0.012;
    return { x: scatter ? rnd(0, W) : rnd(-60, 0), y: rnd(0, H), v: rnd(0.4, 1.3), r: material ? 3.4 : rnd(1.1, 2.2), m: material, ph: rnd(0, 6.3) };
  }
  draw.stream = function (dt, t) {
    ctx.clearRect(0, 0, W, H);
    var g = css("--green"), b = css("--brass"), cx = W * 0.82, cy = H * 0.5;
    G.parts.forEach(function (p, k) {
      var pull = Math.max(0, (p.x / W) - 0.35) * 0.045;
      p.x += p.v * dt * 0.06;
      p.y += (cy - p.y) * pull * dt * 0.06 + Math.sin(t * 0.001 + p.ph) * 0.25;
      if (mouse.x > 0) { var dx = p.x - mouse.x, dy = p.y - mouse.y, d2 = dx * dx + dy * dy; if (d2 < 9000) { p.x += dx / 30; p.y += dy / 30; } }
      ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.3);
      if (p.m) {
        ctx.fillStyle = rgba(b, 0.95); ctx.shadowColor = rgba(b, 0.9); ctx.shadowBlur = 14; ctx.fill(); ctx.shadowBlur = 0;
      } else { ctx.fillStyle = rgba(g, 0.42); ctx.fill(); }
      if (p.x > cx + 40) { G.count++; G.parts[k] = newPart(false); }
    });
    var cnt = document.getElementById("streamcount");
    if (cnt) cnt.textContent = (4869 + G.count).toLocaleString("en-IN");
  };

  /* 3. Living guilloche: security-print rosette whose lines breathe and turn */
  init.guilloche = function () { G.R = Math.min(W, H) * (W < 700 ? 0.55 : 0.48); };
  draw.guilloche = function (dt, t) {
    ctx.clearRect(0, 0, W, H);
    var cx = W < 700 ? W * 0.5 : W * 0.78, cy = H * 0.52, g = css("--green"), b = css("--brass");
    var mx = mouse.x > 0 ? (mouse.x / W - 0.5) : 0, my = mouse.y > 0 ? (mouse.y / H - 0.5) : 0;
    for (var ring = 0; ring < 7; ring++) {
      var R = G.R * (1 - ring * 0.11), f = 18 + ring * 6, amp = G.R * (0.03 + 0.012 * Math.sin(t * 0.0006 + ring));
      ctx.beginPath();
      for (var i = 0; i <= 720; i++) {
        var a = i / 720 * Math.PI * 2;
        var r = R + amp * Math.sin(a * f + t * 0.0008 * (ring % 2 ? 1 : -1) + mx * 3) + amp * 0.5 * Math.cos(a * 7 - t * 0.0005 + my * 3);
        var x = cx + r * Math.cos(a + t * 0.00004), y = cy + r * Math.sin(a + t * 0.00004);
        if (i) ctx.lineTo(x, y); else ctx.moveTo(x, y);
      }
      ctx.strokeStyle = rgba(ring % 2 ? b : g, 0.42);
      ctx.lineWidth = 0.8;
      ctx.stroke();
    }
  };

  /* 4. Aurora: soft colour fields that drift, with one that follows the cursor */
  init.aurora = function () {
    G.blobs = [["--green", 0.12, 0.2, 0.42], ["--brass", 0.85, 0.15, 0.40], ["--ox", 0.75, 0.9, 0.24], ["#5A8CC8", 0.2, 0.9, 0.2]];
  };
  draw.aurora = function (dt, t) {
    ctx.clearRect(0, 0, W, H);
    G.blobs.forEach(function (bl, i) {
      var col = bl[0].charAt(0) === "#" ? bl[0] : css(bl[0]);
      var x = W * (bl[1] + 0.08 * Math.sin(t * 0.00011 * (i + 1) + i)), y = H * (bl[2] + 0.1 * Math.cos(t * 0.00009 * (i + 2) + i));
      var r = Math.max(W, H) * 0.42;
      var gr = ctx.createRadialGradient(x, y, 0, x, y, r);
      gr.addColorStop(0, rgba(col, bl[3])); gr.addColorStop(1, rgba(col, 0));
      ctx.fillStyle = gr; ctx.fillRect(0, 0, W, H);
    });
    if (mouse.x > 0) {
      var gr2 = ctx.createRadialGradient(mouse.x, mouse.y, 0, mouse.x, mouse.y, 260);
      gr2.addColorStop(0, rgba(css("--green"), 0.35)); gr2.addColorStop(1, rgba(css("--green"), 0));
      ctx.fillStyle = gr2; ctx.fillRect(0, 0, W, H);
    }
  };

  /* 5. ECG (KMCH, a hospital): monitor traces that sweep across, fading behind the head */
  init.ecg = function () {
    G.tr = [{ y: 0.22, c: "--green", sp: 0.11, P: 300, A: 46 }, { y: 0.58, c: "--ox", sp: 0.085, P: 380, A: 34 }, { y: 0.86, c: "--brass", sp: 0.07, P: 340, A: 28 }];
  };
  function ecgWave(u) {
    function g(c, w, a) { return a * Math.exp(-Math.pow((u - c) / w, 2)); }
    return g(0.16, 0.035, 0.12) - g(0.29, 0.008, 0.18) + g(0.31, 0.009, 1) - g(0.335, 0.01, 0.3) + g(0.52, 0.05, 0.22);
  }
  draw.ecg = function (dt, t) {
    ctx.clearRect(0, 0, W, H);
    G.tr.forEach(function (tr) {
      var head = (t * tr.sp) % (W + 80), col = css(tr.c), y0 = H * tr.y, step = 4;
      for (var x = 0; x < W; x += step) {
        var behind = (head - x + W + 80) % (W + 80), a = Math.max(0, 1 - behind / (W * 0.7));
        if (a <= 0.01) continue;
        var y1 = y0 - tr.A * ecgWave((x % tr.P) / tr.P), y2 = y0 - tr.A * ecgWave(((x + step) % tr.P) / tr.P);
        ctx.beginPath(); ctx.moveTo(x, y1); ctx.lineTo(x + step, y2);
        ctx.strokeStyle = rgba(col, 0.55 * a); ctx.lineWidth = 1.5; ctx.stroke();
      }
      var hy = y0 - tr.A * ecgWave((head % tr.P) / tr.P);
      ctx.beginPath(); ctx.arc(head, hy, 3, 0, 6.3); ctx.fillStyle = rgba(col, 0.9); ctx.shadowColor = rgba(col, 0.8); ctx.shadowBlur = 12; ctx.fill(); ctx.shadowBlur = 0;
    });
  };

  /* 6. Golden thread: many grey threads drift; one gold thread weaves through them */
  init.thread = function () {
    G.th = [];
    for (var i = 0; i < 22; i++) G.th.push({ y: rnd(0.08, 0.95), a1: rnd(14, 40), f1: rnd(0.002, 0.006), p: rnd(0, 6.3), s: rnd(0.0002, 0.0006) });
  };
  draw.thread = function (dt, t) {
    ctx.clearRect(0, 0, W, H);
    var mu = css("--muted"), gold = css("--brass");
    G.th.forEach(function (l) {
      ctx.beginPath();
      for (var x = 0; x <= W; x += 8) {
        var y = H * l.y + l.a1 * Math.sin(x * l.f1 + l.p + t * l.s) + 8 * Math.sin(x * 0.013 + t * 0.0007);
        if (x) ctx.lineTo(x, y); else ctx.moveTo(x, y);
      }
      ctx.strokeStyle = rgba(mu, 0.16); ctx.lineWidth = 1; ctx.stroke();
    });
    ctx.beginPath();
    for (var x = 0; x <= W; x += 6) {
      var y = H * 0.5 + H * 0.32 * Math.sin(x * 0.0035 + t * 0.0004) * Math.cos(x * 0.0011 - t * 0.00025);
      if (mouse.x > 0) y += (mouse.y - y) * Math.exp(-Math.pow((x - mouse.x) / 120, 2)) * 0.35;
      if (x) ctx.lineTo(x, y); else ctx.moveTo(x, y);
    }
    ctx.strokeStyle = rgba(gold, 0.85); ctx.lineWidth = 2.4; ctx.shadowColor = rgba(gold, 0.6); ctx.shadowBlur = 10; ctx.stroke(); ctx.shadowBlur = 0;
  };

  /* 7. Network (Indian IT services): drifting nodes, links and data packets */
  init.network = function () {
    G.nodes = []; G.pk = [];
    var n = W < 700 ? 28 : 56;
    for (var i = 0; i < n; i++) G.nodes.push({ x: rnd(0, W), y: rnd(0, H), vx: rnd(-0.15, 0.15), vy: rnd(-0.15, 0.15) });
  };
  draw.network = function (dt) {
    ctx.clearRect(0, 0, W, H);
    var g = css("--green"), b = css("--brass"), N = G.nodes, L = 150;
    N.forEach(function (n) {
      n.x += n.vx * dt * 0.06; n.y += n.vy * dt * 0.06;
      if (n.x < 0 || n.x > W) n.vx *= -1; if (n.y < 0 || n.y > H) n.vy *= -1;
      if (mouse.x > 0) { var dx = mouse.x - n.x, dy = mouse.y - n.y, d = Math.hypot(dx, dy); if (d < 180) { n.x += dx * 0.004; n.y += dy * 0.004; } }
    });
    for (var i = 0; i < N.length; i++) for (var j = i + 1; j < N.length; j++) {
      var d = Math.hypot(N[i].x - N[j].x, N[i].y - N[j].y);
      if (d < L) {
        ctx.beginPath(); ctx.moveTo(N[i].x, N[i].y); ctx.lineTo(N[j].x, N[j].y);
        ctx.strokeStyle = rgba(g, 0.22 * (1 - d / L)); ctx.lineWidth = 1; ctx.stroke();
        if (Math.random() < 0.0009 && G.pk.length < 30) G.pk.push({ a: N[i], b: N[j], k: 0 });
      }
    }
    N.forEach(function (n) { ctx.beginPath(); ctx.arc(n.x, n.y, 2.4, 0, 6.3); ctx.fillStyle = rgba(g, 0.55); ctx.fill(); });
    G.pk = G.pk.filter(function (p) {
      p.k += dt * 0.0015; if (p.k > 1) return false;
      var x = p.a.x + (p.b.x - p.a.x) * p.k, y = p.a.y + (p.b.y - p.a.y) * p.k;
      ctx.beginPath(); ctx.arc(x, y, 2.6, 0, 6.3); ctx.fillStyle = rgba(b, 0.95); ctx.shadowColor = rgba(b, 0.9); ctx.shadowBlur = 10; ctx.fill(); ctx.shadowBlur = 0;
      return true;
    });
  };

  /* 8. Leaves (Dabur, an Ayurveda and FMCG company): leaves drift up and turn */
  init.leaves = function () {
    G.lv = [];
    var n = W < 700 ? 14 : 28;
    for (var i = 0; i < n; i++) G.lv.push(newLeaf(true));
  };
  function newLeaf(sc) { return { x: rnd(0, W), y: sc ? rnd(0, H) : H + 30, s: rnd(8, 18), v: rnd(0.15, 0.4), r: rnd(0, 6.3), vr: rnd(-0.01, 0.01), ph: rnd(0, 6.3), c: Math.random() < 0.2 ? "--brass" : "--green" }; }
  draw.leaves = function (dt, t) {
    ctx.clearRect(0, 0, W, H);
    G.lv.forEach(function (l, k) {
      l.y -= l.v * dt * 0.06; l.x += Math.sin(t * 0.0006 + l.ph) * 0.35; l.r += l.vr * dt * 0.06;
      if (mouse.x > 0) { var dx = l.x - mouse.x, dy = l.y - mouse.y, d2 = dx * dx + dy * dy; if (d2 < 12000) { l.x += dx / 40; l.vr += 0.0005; } }
      var col = css(l.c);
      ctx.save(); ctx.translate(l.x, l.y); ctx.rotate(l.r);
      ctx.beginPath(); ctx.moveTo(0, -l.s); ctx.quadraticCurveTo(l.s * 0.75, 0, 0, l.s); ctx.quadraticCurveTo(-l.s * 0.75, 0, 0, -l.s);
      ctx.fillStyle = rgba(col, 0.22); ctx.fill(); ctx.strokeStyle = rgba(col, 0.45); ctx.lineWidth = 0.8; ctx.stroke();
      ctx.beginPath(); ctx.moveTo(0, -l.s * 0.9); ctx.lineTo(0, l.s * 0.9); ctx.stroke();
      ctx.restore();
      if (l.y < -40) G.lv[k] = newLeaf(false);
    });
  };

  /* 9. Race (Formula 1): speed streaks in lanes, with the odd car and its trail */
  init.race = function () {
    G.st = [];
    var n = W < 700 ? 22 : 46;
    for (var i = 0; i < n; i++) G.st.push(newStreak(true));
  };
  function newStreak(sc) { var car = Math.random() < 0.12; return { x: sc ? rnd(-W, W) : rnd(-600, -100), y: rnd(0, H), len: car ? rnd(220, 380) : rnd(40, 160), v: car ? rnd(9, 14) : rnd(3, 8), car: car }; }
  draw.race = function (dt) {
    ctx.clearRect(0, 0, W, H);
    var ox = css("--ox"), mu = css("--muted");
    G.st.forEach(function (s, k) {
      s.x += s.v * dt * 0.06;
      var gr = ctx.createLinearGradient(s.x - s.len, 0, s.x, 0), col = s.car ? ox : mu;
      gr.addColorStop(0, rgba(col, 0)); gr.addColorStop(1, rgba(col, s.car ? 0.7 : 0.22));
      ctx.beginPath(); ctx.moveTo(s.x - s.len, s.y); ctx.lineTo(s.x, s.y);
      ctx.strokeStyle = gr; ctx.lineWidth = s.car ? 2.2 : 1; ctx.stroke();
      if (s.car) { ctx.beginPath(); ctx.arc(s.x, s.y, 2.6, 0, 6.3); ctx.fillStyle = rgba(ox, 0.95); ctx.fill(); }
      if (s.x - s.len > W) G.st[k] = newStreak(false);
    });
  };

  var last = performance.now();
  function loop(now) {
    if (!running) return;
    var dt = Math.min(now - last, 50); last = now;
    mouse.x += (mouse.tx - mouse.x) * 0.12; mouse.y += (mouse.ty - mouse.y) * 0.12;
    draw[mode](dt, now - t0);
    if (!reduce) requestAnimationFrame(loop);
  }
  if (mode && draw[mode]) {
    size();
    if (reduce) { for (var w = 0; w < 240; w++) draw[mode](16, w * 16); } else requestAnimationFrame(loop);
  }

  /* ---------------------------------------------------------- page motion */
  // reveal on scroll, and charts grow in when they come into view
  var targets = document.querySelectorAll(".proof, .sec, .index li, .exhibit, .panel, .body section, .factsheet, .flow");
  targets.forEach(function (el) { el.classList.add("rv"); });
  if (reduce || !("IntersectionObserver" in window)) {
    targets.forEach(function (el) { el.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); countIn(e.target); } });
    }, { threshold: 0.12 });
    targets.forEach(function (el) { io.observe(el); });
  }

  // numbers count up from zero, keeping their own format
  function countIn(scope) {
    if (reduce) return;
    scope.querySelectorAll(".proof b, .index .k b, .figs dt").forEach(function (el) {
      if (el.dataset.done) return; el.dataset.done = 1;
      var txt = el.textContent; if (/FY|year/i.test(txt)) return; var m = txt.match(/^([^\d]*)([\d,]+(?:\.\d+)?)(.*)$/);
      if (!m) return;
      var end = parseFloat(m[2].replace(/,/g, "")), dec = (m[2].split(".")[1] || "").length, comma = m[2].indexOf(",") > -1, st = performance.now();
      function fmt(v) { var s = v.toFixed(dec); if (comma) s = Number(s).toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec }); return m[1] + s + m[3]; }
      (function step(now) { var k = Math.min((now - st) / 1100, 1), e = 1 - Math.pow(1 - k, 3); el.textContent = fmt(end * e); if (k < 1) requestAnimationFrame(step); else el.textContent = txt; })(st);
    });
  }

  // cards and rows light up where the cursor is
  document.querySelectorAll(".panel, .exhibit, .factsheet, .index a, .proof div").forEach(function (el) {
    el.classList.add("spot");
    el.addEventListener("pointermove", function (e) {
      var r = el.getBoundingClientRect();
      el.style.setProperty("--mx", (e.clientX - r.left) + "px"); el.style.setProperty("--my", (e.clientY - r.top) + "px");
    });
  });
})();
