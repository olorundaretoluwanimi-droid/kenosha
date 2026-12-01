// ═══ Episode 7 · Kenosha — "One drive across town, then and now" ═══════════════════════════════════════════
// Motion graphics of this episode (the series look, type and foley stay as they are):
//  route    — the route card: Kenosha from the air in Sept 1986, a red route line grows west → east from stop to stop, a car marker drives it,
//             numbered pins, and a road-sign plate for each stop
//  thennow  — the same ground twice (aligned aerials or photos): a wipe line crosses from THEN to NOW, year chips, optional red outline
//             of what stood there, which stays on after the dissolve
//  lapse    — the same ground in many years, one after another, with a year counter (the engine plant coming down)
//  paper    — a page of Kenosha's own newspaper, the camera finds the article and a marker highlights the quoted lines, word for word
//  card     — a quote card (sourced words on paper, silent)
//  line     — the assembly line: car bodies roll along a conveyor; it slows and stops; the last one rolls off alone
//  jobs     — 5,500 dots, one per job, laid over the plant's footprint; they go dark
//  census   — the population of Kenosha 1980–2020 as a line that climbs, with the number counting up
//  wall     — photographs pinned to a chain-link fence (May 2009), one after another
//  page     — a catalogue or document page on paper, slight tilt, slow push
const STOPS = [   // pin positions on the route card (city view, 1920×1080), filled from film.json → FILM.route
];
function pin(X, Y, n, a = 1, lit = 0) {
  x.save(); x.globalAlpha *= a;
  if (lit > 0) { x.strokeStyle = `rgba(229,81,47,${.5 * (1 - (NOW * 1.2 % 1))})`; x.lineWidth = 3; x.beginPath(); x.arc(X, Y, 18 + 26 * (NOW * 1.2 % 1), 0, 7); x.stroke(); }
  x.fillStyle = lit ? C.red : '#3B3229'; x.strokeStyle = C.cream; x.lineWidth = 2.5; x.beginPath(); x.arc(X, Y, 17, 0, 7); x.fill(); x.stroke();
  txt(String(n), X, Y + 7, { s: 20, f: 'Mono', w: 600, c: C.cream, al: 'center' }); x.restore();
}
function carMark(X, Y, ang, a = 1) {   // top view of a small car
  x.save(); x.globalAlpha *= a; x.translate(X, Y); x.rotate(ang); x.shadowColor = 'rgba(0,0,0,.8)'; x.shadowBlur = 10;
  x.fillStyle = C.cream; rr(-17, -9, 34, 18, 6); x.fill(); x.shadowBlur = 0;
  x.fillStyle = '#3B3229'; rr(-6, -7, 12, 14, 3); x.fill(); x.fillStyle = C.red; x.fillRect(14, -7, 3, 4); x.fillRect(14, 3, 3, 4);
  x.restore();
}
function polyLen(P) { let L = 0; for (let i = 1; i < P.length; i++) L += Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); return L; }
function polyAt(P, d) {   // point and heading at distance d along a polyline
  for (let i = 1; i < P.length; i++) { const sl = Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]);
    if (d <= sl || i === P.length - 1) { const k = clamp(d / (sl || 1)); return [lerp(P[i - 1][0], P[i][0], k), lerp(P[i - 1][1], P[i][1], k), Math.atan2(P[i][1] - P[i - 1][1], P[i][0] - P[i - 1][0])]; }
    d -= sl; }
  return [...P[P.length - 1], 0];
}
function drawPoly(P, d, o = {}) {   // polyline up to distance d
  if (d <= 0) return; x.save(); x.strokeStyle = o.c || C.red; x.lineWidth = o.lw || 6; x.lineCap = 'round'; x.lineJoin = 'round';
  if (o.glow) { x.shadowColor = 'rgba(229,81,47,.9)'; x.shadowBlur = 16; }
  x.beginPath(); x.moveTo(P[0][0], P[0][1]); let left = d;
  for (let i = 1; i < P.length && left > 0; i++) { const sl = Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]), k = Math.min(1, left / sl);
    x.lineTo(lerp(P[i - 1][0], P[i][0], k), lerp(P[i - 1][1], P[i][1], k)); left -= sl; }
  x.stroke(); x.restore();
}
function roadSign(n, l1, l2, X, Y, k) {   // the stop plate: dark green-black plate, cream border, number disc
  if (k <= 0) return; const w = Math.max(measure(l1, { s: 46, w: 700 }), measure(l2 || '', { s: 30, w: 500 })) + 210, h = l2 ? 150 : 110;
  x.save(); x.globalAlpha *= clamp(k * 2); x.translate(X, Y + (1 - eo(k)) * 30);
  x.shadowColor = 'rgba(0,0,0,.7)'; x.shadowBlur = 30; x.fillStyle = '#1d2a22'; rr(0, 0, w, h, 14); x.fill(); x.shadowBlur = 0;
  x.strokeStyle = C.cream; x.lineWidth = 4; rr(8, 8, w - 16, h - 16, 9); x.stroke();
  x.fillStyle = C.red; x.beginPath(); x.arc(78, h / 2, 46, 0, 7); x.fill();
  txt('STOP', 78, h / 2 - 12, { s: 17, f: 'Mono', w: 600, c: C.cream, al: 'center', ls: 2 }); txt(String(n), 78, h / 2 + 32, { s: 46, f: 'Mono', w: 600, c: C.cream, al: 'center', id: 'rsn' });
  txt(l1, 150, l2 ? 68 : 72, { s: 46, w: 700, c: C.cream, id: 'rs1' }); if (l2) txt(l2, 150, 118, { s: 30, w: 500, c: '#cfd8c6', id: 'rs2' });
  x.restore();
}
function sRoute(t, s) {   // the route card
  const l = t - s.t0, R = FILM.route || {}, P = R.path || [], stops = R.stops || [], n = s.stop || 1;
  const cam = camAt(s, t);
  withCam(cam, () => {
    cover(IM[s.img || 'aer_city_1986'], 0, 0, W, H, { grade: 'b', still: 1 });
    shade(0, 0, W, H, .35);
    const total = polyLen(P), d0 = s.all ? 0 : (stops[n - 2]?.d ?? 0) * total, d1 = s.all ? total : (stops[n - 1]?.d ?? 0) * total;
    const k = eio(seg(l, .5, (s.drive || 3.2) + .5)), d = lerp(d0, d1, k);
    drawPoly(P, total, { c: 'rgba(241,231,211,.18)', lw: 5 });      // the whole route, faint
    drawPoly(P, d, { glow: 1 });                                    // driven so far
    const pos = stops.map(p => polyAt(P, p.d * total));
    stops.forEach((p, i) => { const [px, py] = pos[i];
      const vis = s.all ? stops.length : n; if (s.all ? pos.some((q, j) => j < i && Math.hypot(q[0] - px, q[1] - py) < 30) : pos.some((q, j) => j > i && j < vis && Math.hypot(q[0] - px, q[1] - py) < 30)) return;
      if (s.all) { const kp = d >= p.d * total - 2 ? 1 : 0; if (kp) pin(px, py, i + 1, 1, 0); return; }
      pin(px, py, i + 1, i < n - 1 || (i === n - 1 && k >= 1) ? 1 : .55, i === n - 1 && k >= 1 ? 1 : 0); });
    const [cx, cy, ang] = polyAt(P, d); carMark(cx, cy, ang, 1 - seg(l, s.t1 - s.t0 - .6, s.t1 - s.t0));
    (R.labels || []).forEach(lb => txt(lb[0], lb[1], lb[2], { s: 22, f: 'Mono', w: 600, ls: 3, c: C.cream, a: .8, sh: 'rgba(0,0,0,.95)', al: lb[3] || 'left' }));
  });
  const sg = stops[n - 1] || {}, sa = s.all ? 1.2 : Math.max(.4, (s.drive || 0) * .55);
  if (s.all) { const k2 = seg(l, sa, sa + .5); if (k2 > 0) { x.save(); x.globalAlpha = clamp(k2 * 2); txt(s.l1, 120, 860, { s: 60, w: 700, c: C.cream, sh: 'rgba(0,0,0,.95)', id: 'ra1' }); txt(s.l2, 120, 915, { s: 34, w: 500, c: C.cream, sh: 'rgba(0,0,0,.95)', id: 'ra2' }); x.restore(); } }
  else roadSign(n, s.l1 || sg.l1 || '', s.l2 || sg.l2 || '', 120, 760, seg(l, sa, sa + .5));
  srcTag(s.tag || 'KENOSHA FROM THE AIR · 5 SEPTEMBER 1986 · USGS NHAP (PUBLIC DOMAIN)', 60, 50, .85);
  items(t, s, s.items);
}
function yearChip(y, X, Y, a = 1, al = 'left', label) {
  x.save(); x.globalAlpha *= a; const s = String(y), w = measure(s, { s: 44, f: 'Mono', w: 600 }) + 36, X0 = al === 'right' ? X - w : X;
  shade(X0, Y - 50, w, 64, .82); x.fillStyle = C.red; x.fillRect(X0, Y - 50, 5, 64); txt(s, X0 + 20, Y, { s: 44, f: 'Mono', w: 600, c: C.cream, id: 'yc' + s });
  if (label) txt(label, al === 'right' ? X0 + w : X0, Y + 34, { s: 18, f: 'Mono', w: 600, ls: 2, c: C.cream, al, sh: 'rgba(0,0,0,.95)' });
  x.restore();
}
function outline(poly, k, o = {}) {   // a dashed red outline of what stood here
  if (!poly || k <= 0) return; x.save(); x.globalAlpha *= o.a ?? 1; x.strokeStyle = C.red; x.lineWidth = o.lw || 4; x.setLineDash([16, 10]); x.lineDashOffset = -NOW * 20;
  x.shadowColor = 'rgba(0,0,0,.9)'; x.shadowBlur = 8; const P = poly.concat([poly[0]]), L = polyLen(P);
  x.beginPath(); x.moveTo(P[0][0], P[0][1]); let left = L * k;
  for (let i = 1; i < P.length && left > 0; i++) { const sl = Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]), kk = Math.min(1, left / sl); x.lineTo(lerp(P[i - 1][0], P[i][0], kk), lerp(P[i - 1][1], P[i][1], kk)); left -= sl; }
  x.stroke(); x.restore();
  if (o.label && k >= 1) { const cx = poly.reduce((a, p) => a + p[0], 0) / poly.length, top = Math.min(...poly.map(p => p[1]));
    txt(o.label, cx, top - 18, { s: 24, f: 'Mono', w: 600, ls: 3, c: C.cream, al: 'center', sh: 'rgba(0,0,0,.95)', a: o.la ?? 1, id: 'ol' }); }
}
function sThenNow(t, s) {   // THEN → NOW, same ground; wipe from left to right, then hold on NOW
  const l = t - s.t0, D = s.t1 - s.t0, A = s.a, B = s.b, cam = camAt(s, t);
  const w0 = AT(s, s.wipe ?? -.35) - s.t0, wd = s.wipeDur || 2.6, k = eio(seg(l, w0, w0 + wd)), wx = k * W;
  withCam(cam, () => {
    cover(IM[A.img], 0, 0, W, H, { grade: A.grade || 'b', still: 1, fx: A.fx, fy: A.fy, z: A.z });
    if (s.lines) s.lines.forEach(L => outline(L.poly, seg(l, AT(s, L.at) - s.t0, AT(s, L.at) - s.t0 + 1.4), L));
    if (k > 0) { x.save(); x.beginPath(); x.rect(0, 0, wx, H); x.clip(); cover(IM[B.img], 0, 0, W, H, { grade: B.grade || 'm', still: 1, fx: B.fx, fy: B.fy, z: B.z });
      if (s.lines) s.lines.forEach(L => L.keep && outline(L.poly, 1, L)); x.restore(); }
  });
  if (k > 0 && k < 1) { x.save(); x.shadowColor = 'rgba(0,0,0,.9)'; x.shadowBlur = 14; hair(wx, 0, wx, H, C.cream, 4); x.restore(); }
  yearChip(A.year, 60, 150, 1 - seg(k, .85, 1), 'left', A.label); if (k > 0) yearChip(B.year, W - 60, 150, seg(k, .05, .3), 'right', B.label);
  srcTag(k < .5 ? A.tag : B.tag, 60, 50, .85);
  items(t, s, s.items);
}
function sLapse(t, s) {   // many years of the same ground, one after another, with a ticking year
  const l = t - s.t0, F = s.frames, cam = camAt(s, t), per = s.per || 1.3, st = AT(s, s.start ?? .3) - s.t0;
  const pos = clamp((l - st) / per, 0, F.length - 1), i = Math.floor(pos), f = pos - i, hold = s.fade ?? .35, kk = clamp((f - (1 - hold)) / hold);
  withCam(cam, () => {
    cover(IM[F[i].img], 0, 0, W, H, { grade: F[i].grade || (F[i].year < 2004 ? 'b' : 'm'), still: 1 });
    if (kk > 0 && F[i + 1]) { x.save(); x.globalAlpha = kk; cover(IM[F[i + 1].img], 0, 0, W, H, { grade: F[i + 1].grade || (F[i + 1].year < 2004 ? 'b' : 'm'), still: 1 }); x.restore(); }
    if (s.poly) outline(s.poly, seg(l, .4, 1.8), { label: s.polyLabel, a: .9 });
  });
  const cur = kk > .5 && F[i + 1] ? F[i + 1] : F[i];
  yearChip(cur.year, 60, 150, 1, 'left', cur.note);
  // a strip of all the years along the bottom, the current one lit
  const n = F.length, sw = Math.min(140, 1500 / n), x0 = W / 2 - n * sw / 2;
  F.forEach((q, j) => { const on = q === cur; txt(String(q.year), x0 + j * sw + sw / 2, 940, { s: on ? 26 : 20, f: 'Mono', w: 600, c: on ? C.red : C.dim, al: 'center', sh: 'rgba(0,0,0,.95)' }); });
  srcTag(s.tag, 60, 50, .8); items(t, s, s.items);
}
function sPaper(t, s) {   // a page of the Telegraph-Courier: find the article, highlight the quoted lines; quote card beside
  const l = t - s.t0, P = (FILM.papers || {})[s.paper]; if (!P) return ground();
  const im = IM[s.paper]; const sc = Math.min(1500 / P.w, 860 / P.h);   // the whole page fits above the caption at the start
  const bx = (s.hl || []).flatMap(h => P.boxes[h] || []), fb = s.card && s.hl?.length ? (P.boxes[s.hl[s.hl.length - 1]] || bx) : bx;   // with a card: frame the quote itself
  const foc = fb.length ? fb.reduce((a, b) => [Math.min(a[0], b[0]), Math.min(a[1], b[1]), Math.max(a[2], b[2]), Math.max(a[3], b[3])]) : [0, 0, P.w, P.h];
  const fcx = (foc[0] + foc[2]) / 2, fcy = (foc[1] + foc[3]) / 2, zEnd = Math.min(9, (s.card ? 820 : 1400) / ((foc[2] - foc[0]) * sc + 80), (s.card ? 700 : 760) / ((foc[3] - foc[1]) * sc + 60));
  const kz = eio(seg(l, s.zAt ?? .6, (s.zAt ?? .6) + (s.zDur ?? 2.6))), pageX = s.card ? lerp(W / 2, 520, kz) : W / 2, pageY = lerp(500, 470, kz);
  x.save(); x.translate(pageX, pageY); x.scale(lerp(1, zEnd, kz), lerp(1, zEnd, kz)); x.translate(-lerp(P.w / 2, fcx, kz) * sc, -lerp(P.h / 2, fcy, kz) * sc);
  x.shadowColor = 'rgba(0,0,0,.8)'; x.shadowBlur = 40; x.fillStyle = '#d9ccb0'; x.fillRect(0, 0, P.w * sc, P.h * sc); x.shadowBlur = 0;
  if (im) { x.filter = 'sepia(.45) contrast(1.1) brightness(1.02)'; x.drawImage(im, 0, 0, P.w * sc, P.h * sc); x.filter = 'none'; }
  // the marker: one stroke per text line, in reading order
  const h0 = AT(s, s.hlAt ?? 2.6) - s.t0, per = s.hlPer ?? .55;
  bx.forEach((b, i) => { const k = eo(seg(l, h0 + i * per, h0 + (i + 1) * per)); if (k <= 0) return; const hh = (b[3] - b[1]) * sc;
    x.save(); x.globalCompositeOperation = 'multiply'; x.fillStyle = 'rgba(229,81,47,.42)'; x.fillRect(b[0] * sc - 4, b[1] * sc + hh * .05, ((b[2] - b[0]) * sc + 8) * k, hh * 1.05); x.restore(); });
  x.restore();
  const gb = x.createLinearGradient(0, 930, 0, H); gb.addColorStop(0, 'rgba(21,17,13,0)'); gb.addColorStop(.45, 'rgba(21,17,13,.85)'); gb.addColorStop(1, 'rgba(21,17,13,.95)'); x.fillStyle = gb; x.fillRect(0, 930, W, 150);
  shade(0, 0, W, 90, .88); srcTag(s.src || ('THE TELEGRAPH-COURIER · KENOSHA · ' + s.date + ' · LIBRARY OF CONGRESS, CHRONICLING AMERICA (PUBLIC DOMAIN)'), 60, 58, .9);
  if (s.card) { const k = seg(l, AT(s, s.cardAt ?? 3.4) - s.t0, AT(s, s.cardAt ?? 3.4) - s.t0 + .6);
    const cw = Math.max(700, ...s.card.q.map(q => measure(q, { s: s.card.fs || 50, it: 1 }))) + 110;
    if (k > 0) quoteCard(s.card, W - cw - 50, 230, cw, k, t); }
  items(t, s, s.items);
}
function quoteCard(c, X, Y, w, k, t) {   // paper card, Source Serif italic quote, mono source
  const lines = c.q, fs = c.fs || 50, lh = fs * 1.32, h = 120 + lines.length * lh + (c.who ? 120 : 60);
  x.save(); x.globalAlpha *= clamp(k * 1.5); x.translate(0, (1 - eo(k)) * 24);
  x.shadowColor = 'rgba(0,0,0,.6)'; x.shadowBlur = 30; paperCard(X, Y, w, h, t); x.shadowBlur = 0;
  if (c.head) txt(c.head.toUpperCase(), X + 50, Y + 64, { s: 20, f: 'Mono', w: 600, ls: 2, c: C.ink2 });
  lines.forEach((ln, i) => txt(ln, X + 50, Y + 120 + i * lh + (c.head ? 20 : 0), { s: fs, it: 1, c: C.ink, id: 'q' + i }));
  if (c.who) { const yy = Y + 120 + lines.length * lh + (c.head ? 20 : 0); hair(X + 50, yy, X + 130, yy, C.red, 3);
    txt(c.who, X + 50, yy + 46, { s: 28, w: 700, c: C.ink, id: 'qw' }); if (c.role) txt(c.role, X + 50, yy + 80, { s: 17, f: 'Mono', w: 600, ls: 1, c: C.ink2 }); }
  x.restore();
}
function sCard(t, s) {   // a quote card held in silence; a dim picture behind
  const l = t - s.t0;
  if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.06, 1.12, LK(t, s)), grade: s.grade || 'b', fx: s.fx, fy: s.fy }); shade(0, 0, W, H, .72); }
  const lines = s.q, fs = 56, lh = 74, w = Math.max(...lines.map(q => measure(q, { s: fs, it: 1 }))) + 160, h = 150 + lines.length * lh + 130, X = (W - w) / 2, Y = (H - h) / 2 - 20;
  quoteCard({ q: lines, fs, who: s.who, role: s.role, head: s.head }, X, Y, w, seg(l, .2, .9), t);
  srcTag(s.src, X, Y + h + 40, seg(l, .8, 1.3));
}
// the assembly line: a side view, car bodies on a conveyor; it slows and stops; the last car drives off alone
function carSide(X, Y, sc, o = {}) {   // a small hatchback, side view (Omni-like proportions), cream outline
  x.save(); x.translate(X, Y); x.scale(sc, sc); x.globalAlpha *= o.a ?? 1; x.lineWidth = 3 / sc * sc; x.strokeStyle = o.c || C.cream; x.fillStyle = o.fill || 'rgba(234,223,198,.08)';
  x.beginPath(); x.moveTo(-95, 0); x.lineTo(-98, -22); x.lineTo(-70, -30); x.lineTo(-40, -58); x.lineTo(40, -60); x.lineTo(78, -32); x.lineTo(98, -26); x.lineTo(100, 0); x.closePath(); x.fill(); x.stroke();
  x.beginPath(); x.moveTo(-34, -52); x.lineTo(36, -54); x.lineTo(62, -32); x.lineTo(-60, -30); x.closePath(); x.stroke();
  hair(0, -54, 0, -30, o.c || C.cream, 3);
  for (const wx of [-58, 62]) { x.fillStyle = '#15110D'; x.beginPath(); x.arc(wx, 0, 17, 0, 7); x.fill(); x.stroke(); x.beginPath(); x.arc(wx, 0, 6, 0, 7); x.stroke(); }
  x.restore();
}
function sLine(t, s) {
  const l = t - s.t0, D = s.t1 - s.t0, stop = AT(s, s.stopAt ?? -.55) - s.t0, gap = 330, Y = 640;
  // conveyor speed: steady, then easing to a stop at 'stop'
  const v = 140, ts = 1.8; const pos = l < stop - ts ? v * l : v * (stop - ts) + v * ts * eo(clamp((l - stop + ts) / ts)) * .5;
  if (s.img) { cover(IM[s.img], 0, 0, W, H, { grade: 'b', z: 1.1 }); shade(0, 0, W, H, .82); }
  // rails and rollers
  hair(0, Y + 34, W, Y + 34, '#5a4b3a', 6); hair(0, Y + 60, W, Y + 60, '#3B3229', 3);
  for (let i = -1; i < 26; i++) { const rx = ((i * 80 + pos) % (26 * 80)) - 40; x.fillStyle = '#3B3229'; x.beginPath(); x.arc(rx, Y + 47, 9, 0, 7); x.fill(); }
  const nC = 8, lastI = s.lastIndex ?? 3;
  for (let i = 0; i < nC; i++) {
    let cx = -260 + i * gap + pos; const isLast = i === lastI;
    if (cx > W + 200 || cx < -260) continue;
    let a = 1; if (!isLast && l > stop) a = 1 - seg(l, stop, stop + 1.2) * .7;   // the others fade into the dark
    if (isLast && l > stop + .6) cx += 380 * ei(clamp((l - stop - .6) / 3.2));    // the last car rolls off on its own
    carSide(cx, Y, 1.25, { a, c: isLast && l > stop ? C.cream : '#b9a98c' });
  }
  // overhead lights dim one by one after the stop
  for (let i = 0; i < 6; i++) { const lx = 200 + i * 300, on = 1 - seg(l, stop + .4 + i * .35, stop + .7 + i * .35);
    x.save(); x.globalAlpha = .25 + .75 * on; x.fillStyle = on > .5 ? '#f3d9a0' : '#5a4b3a'; x.fillRect(lx - 40, 200, 80, 10); x.restore();
    if (on > .02) { const g = x.createLinearGradient(0, 210, 0, Y); g.addColorStop(0, `rgba(243,217,160,${.16 * on})`); g.addColorStop(1, 'rgba(243,217,160,0)'); x.fillStyle = g; x.beginPath(); x.moveTo(lx - 30, 210); x.lineTo(lx + 30, 210); x.lineTo(lx + 160, Y); x.lineTo(lx - 160, Y); x.fill(); } }
  srcTag(s.tag, 60, 60, .7); items(t, s, s.items);
}
function sJobs(t, s) {   // 5,500 dots, one per job, over the plant's footprint (aligned aerial); then they go dark
  const l = t - s.t0, cam = camAt(s, t), N = s.n || 5500, poly = s.poly, R = rnd(7);
  withCam(cam, () => {
    cover(IM[s.img], 0, 0, W, H, { grade: 'b', still: 1 }); shade(0, 0, W, H, .45);
    const xs = poly.map(p => p[0]), ys = poly.map(p => p[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
    const inside = (px, py) => { let c = false; for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const [a, b] = poly[i], [c2, d] = poly[j]; if ((b > py) !== (d > py) && px < (c2 - a) * (py - b) / (d - b) + a) c = !c; } return c; };
    const on = seg(l, .2, 1.6), off = s.dark != null ? seg(l, AT(s, s.dark) - s.t0, AT(s, s.dark) - s.t0 + 2.2) : 0;
    let n = 0, tries = 0; x.save();
    while (n < N && tries < N * 6) { tries++; const px = x0 + R() * (x1 - x0), py = y0 + R() * (y1 - y0); if (!inside(px, py)) continue; n++;
      const u = R(); if (u > on) continue; const dark = u < off; x.fillStyle = dark ? 'rgba(90,75,58,.7)' : 'rgba(241,231,211,.92)'; x.fillRect(px - 1.5, py - 1.5, 3, 3); }
    x.restore();
  });
  items(t, s, s.items); srcTag(s.tag, 60, 50, .8);
}
function sCensus(t, s) {   // Kenosha's population, 1980 → 2020 (and the county, optional)
  const l = t - s.t0, P = s.pts, X0 = 260, X1 = 1660, Y0 = 820, Y1 = 260, vmin = s.vmin ?? 70000, vmax = s.vmax ?? 105000;
  if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.05, 1.12, LK(t, s)), grade: s.grade || 'm' }); shade(0, 0, W, H, .8); }
  const px = y => lerp(X0, X1, (y - P[0][0]) / (P[P.length - 1][0] - P[0][0])), py = v => lerp(Y0, Y1, (v - vmin) / (vmax - vmin));
  hair(X0, Y0 + 20, X1, Y0 + 20, C.line, 2);
  P.forEach(p => txt(String(p[0]), px(p[0]), Y0 + 64, { s: 26, f: 'Mono', w: 600, c: C.dim, al: 'center' }));
  const a0 = AT(s, s.at ?? .3) - s.t0, k = seg(l, a0, a0 + (s.draw ?? 3.0)), Q = P.map(p => [px(p[0]), py(p[1])]), L = polyLen(Q);
  drawPoly(Q, L * eio(k), { glow: 1, lw: 7 });
  Q.forEach((q, i) => { const kk = seg(eio(k), i / (Q.length - 1) - .02, i / (Q.length - 1) + .02); if (kk <= 0) return;
    x.save(); x.globalAlpha = kk; x.fillStyle = C.red; x.beginPath(); x.arc(q[0], q[1], 10, 0, 7); x.fill(); x.restore();
    txt(num(P[i][1]), q[0], q[1] - 26, { s: 30, f: 'Mono', w: 600, c: i === Q.length - 1 || i === 0 ? C.cream : C.dim, al: 'center', a: kk, sh: 'rgba(0,0,0,.9)', id: 'cp' + i }); });
  const v = lerp(P[0][1], P[P.length - 1][1], eio(k)); txt(num(v), W / 2, 190, { s: 110, f: 'Mono', w: 600, c: C.red, al: 'center', sh: 'rgba(0,0,0,.9)', id: 'cbig' });
  txt(s.title || 'PEOPLE IN THE CITY OF KENOSHA', W / 2, 236, { s: 24, f: 'Mono', w: 600, ls: 4, c: C.cream, al: 'center', a: seg(l, .2, .8) });
  srcTag(s.tag || 'U.S. CENSUS · CITY OF KENOSHA (SEWRPC CENSUS TABLES)', 60, 60, .8); items(t, s, s.items);
}
function sWall(t, s) {   // photographs pinned to a chain-link fence, one after another, then a push to the last one
  const l = t - s.t0, ph = s.photos;
  // chain-link
  if (!s.nofence) { x.save(); x.strokeStyle = 'rgba(150,140,120,.22)'; x.lineWidth = 2; for (let i = -20; i < 50; i++) { hair(i * 60, 0, i * 60 + 1080, H, 'rgba(150,140,120,.18)', 2); hair(i * 60, 0, i * 60 - 1080, H, 'rgba(150,140,120,.18)', 2); } x.restore(); }
  const cam = camAt(s, t);
  withCam(cam, () => ph.forEach((p, i) => { const a0 = AT(s, p.at) - s.t0, k = seg(l, a0, a0 + .35); if (k <= 0) return;
    x.save(); x.translate(p.x, p.y + (1 - eo(k)) * 40); x.rotate((p.r || 0) * Math.PI / 180); x.globalAlpha = k;
    x.shadowColor = 'rgba(0,0,0,.75)'; x.shadowBlur = 24; x.fillStyle = '#efe6d2'; x.fillRect(-p.w / 2 - 14, -p.h / 2 - 14, p.w + 28, p.h + 60); x.shadowBlur = 0;
    cover(IM[p.img], -p.w / 2, -p.h / 2, p.w, p.h, { grade: 's', still: 1, fx: p.fx, fy: p.fy });
    const f = 1 - seg(l, a0, a0 + .12); if (f > 0) { x.globalAlpha = f * .8; x.fillStyle = '#fff'; x.fillRect(-p.w / 2, -p.h / 2, p.w, p.h); x.globalAlpha = k; }
    if (p.cap) txt(p.cap, -p.w / 2, p.h / 2 + 36, { s: 18, f: 'Mono', w: 600, ls: 1, c: C.ink2 });
    x.fillStyle = C.red; x.beginPath(); x.arc(0, -p.h / 2 - 2, 7, 0, 7); x.fill(); x.restore(); }));
  srcTag(s.tag, 60, 60, .85); items(t, s, s.items);
}
function capBand() { const gb = x.createLinearGradient(0, 930, 0, H); gb.addColorStop(0, 'rgba(21,17,13,0)'); gb.addColorStop(.45, 'rgba(21,17,13,.85)'); gb.addColorStop(1, 'rgba(21,17,13,.95)'); x.fillStyle = gb; x.fillRect(0, 930, W, 150); }
function sPage(t, s) {   // a catalogue page / document on paper, tilted, slow push
  const im = IM[s.img]; if (!im) return; const l = t - s.t0, cam = camAt(s, t), sc = Math.min(1500 / im.width, 960 / im.height) * (s.sc || 1);
  if (s.bg) { cover(IM[s.bg], 0, 0, W, H, { grade: 'b', z: 1.15 }); shade(0, 0, W, H, .8); }
  withCam(cam, () => { x.save(); x.translate(W / 2, 540); x.rotate((s.rot ?? -1.2) * Math.PI / 180); x.shadowColor = 'rgba(0,0,0,.8)'; x.shadowBlur = 40;
    x.fillStyle = '#e9dfc8'; x.fillRect(-im.width * sc / 2, -im.height * sc / 2, im.width * sc, im.height * sc); x.shadowBlur = 0;
    x.filter = 'sepia(.35) contrast(1.05)'; x.drawImage(im, -im.width * sc / 2, -im.height * sc / 2, im.width * sc, im.height * sc); x.filter = 'none'; x.restore(); });
  capBand(); srcTag(s.tag, 60, 60, .85); items(t, s, s.items);
}

function portrait(img, X, Y, w, k, name, life) {   // a small framed portrait with a name plate
  const im = IM[img]; if (!im || k <= 0) return; const h = w * im.height / im.width;
  x.save(); x.globalAlpha *= clamp(k * 2); x.translate(0, (1 - eo(k)) * 20); x.shadowColor = 'rgba(0,0,0,.8)'; x.shadowBlur = 26;
  x.fillStyle = '#efe6d2'; x.fillRect(X - w / 2 - 14, Y - h / 2 - 14, w + 28, h + 92); x.shadowBlur = 0;
  x.filter = 'grayscale(1) sepia(.5) contrast(1.05)'; x.drawImage(im, X - w / 2, Y - h / 2, w, h); x.filter = 'none';
  txt(name, X, Y + h / 2 + 40, { s: 22, f: 'Mono', w: 600, ls: 1, c: C.ink, al: 'center', id: 'pn' }); if (life) txt(life, X, Y + h / 2 + 68, { s: 20, f: 'Mono', w: 400, c: C.ink2, al: 'center' });
  x.restore();
}
function items(t, s, list) {
  for (const it of list || []) {
    const a0 = AT(s, it.at), k = seg(t, a0, a0 + (it.dur || .5));
    if (t < a0) continue;
    switch (it.k) {
      case 'drop': drop(it.text, it.x, it.y, t, a0, { s: it.s || 80, al: it.al || 'left', c: it.c, sh: 'rgba(0,0,0,.9)', id: it.id || 'dr' }); break;
      case 'stamp': stamp(it.text, it.x, it.y, t, a0, { s: it.s || 90, rot: it.rot ?? -4, seed: it.seed || 1, id: it.id || 'st' }); break;
      case 'typed': typed(it.text, it.x, it.y, t, a0, it.dur || .8, { s: it.s || 40, c: it.c, al: it.al, id: it.id || 'ty' }); break;
      case 'txt': txt(it.text, it.x, it.y, { s: it.s || 40, w: it.w || 500, it: it.it, f: it.f, c: it.c || C.cream, al: it.al, a: k, sh: 'rgba(0,0,0,.85)', id: it.id || 'tx' }); break;
      case 'tag': srcTag(it.text, it.x, it.y, k, it.id || 'tg'); break;
      case 'count': { const v = lerp(it.from || 0, it.to, eo(seg(t, a0, a0 + (it.dur || 1.6)))); txt((it.pre || '') + num(v, it.d || 0) + (it.post || ''), it.x, it.y, { s: it.s || 140, f: 'Mono', w: 600, c: it.c || C.red, al: it.al || 'center', sh: 'rgba(0,0,0,.9)', id: it.id || 'ct' });
        if (it.label) txt(it.label, it.x, it.y + 56, { s: 30, w: 500, al: it.al || 'center', a: seg(t, a0 + .3, a0 + .7), sh: 'rgba(0,0,0,.95)', id: (it.id || 'ct') + 'l' }); break; }
      case 'cap': capPill(it.text, it.x, it.y, k); break;
      case 'outline': { const ko = seg(t, a0, a0 + 1.4); const cam = s.cam ? camAt(s, t) : null; if (cam && !it.screen) withCam(cam, () => outline(it.poly, eio(ko), it)); else outline(it.poly, eio(ko), it); break; }
      case 'portrait': portrait(it.img, it.x, it.y, it.w || 300, seg(t, a0, a0 + .6), it.name, it.life); break;
      case 'hold': { const kh = seg(t, a0, a0 + .5), p = .5 + .5 * Math.sin(NOW * 5); x.save(); x.globalAlpha = kh * (.6 + .4 * p); x.strokeStyle = C.red; x.lineWidth = 6;
        for (const [cx, cy, dx, dy] of [[40, 40, 1, 1], [1880, 40, -1, 1], [40, 1040, 1, -1], [1880, 1040, -1, -1]]) { x.beginPath(); x.moveTo(cx, cy + dy * 70); x.lineTo(cx, cy); x.lineTo(cx + dx * 70, cy); x.stroke(); }
        txt('HOLD THIS PICTURE', 1880, 92, { s: 22, f: 'Mono', w: 600, ls: 3, c: C.cream, al: 'right', a: kh, sh: 'rgba(0,0,0,.95)', id: 'hold' }); x.restore(); break; }
    }
  }
}
// the black opening: the engine idles, then cuts out (sound only)
function sBlack(t, s) { ground(); }
function sTitle(t, s) { ground(); }   // the Mill Town title clip is spliced over this at the finish
function sEnd(t, s) {
  const l = t - s.t0; cover(IM[s.img || 'harbor26'], 0, 0, W, H, { z: lerp(1, 1.05, LK(t, s)), grade: 'm' }); shade(0, 0, W, H, lerp(.35, .9, seg(l, 3, 5)));
  const L = FILM.credits || []; L.forEach((c, i) => txt(c, W / 2, 200 + i * 48, { s: i === 0 ? 42 : 22, f: i === 0 ? 'Sans' : 'Mono', w: i === 0 ? 700 : 600, c: i === 0 ? C.cream : C.dim, al: 'center', a: seg(l, 3.5 + i * .15, 4.2 + i * .15), id: 'cr' + i }));
}
function sType(t, s) {   // big type on the ground with an optional dim picture behind
  if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.08, 1.16, LK(t, s)), fx: s.fx, fy: s.fy, grade: s.grade }); shade(0, 0, W, H, s.dim ?? .78); }
  const n = s.lines.length, y0 = 540 - (n - 1) * 70, b0 = AT(s, s.at ?? .1);
  s.lines.forEach((ln, i) => drop(ln, W / 2, y0 + i * 140, t, b0 + i * (s.step ?? .5), { s: s.s || 120, al: 'center', id: 'ty' + i, c: i === s.redLine ? C.red : C.cream }));
  if (s.sub) txt(s.sub, W / 2, y0 + n * 140 - 20, { s: 38, it: 1, c: C.dim, al: 'center', a: seg(t, b0 + n * .5, b0 + n * .5 + .4), id: 'tys' });
  srcTag(s.tag, 60, 60, .8); items(t, s, s.items);
}
function sAer(t, s) {   // an aligned aerial, full frame; the camera moves the picture and any outline together
  const cam = camAt(s, t); withCam(cam, () => cover(IM[s.img], 0, 0, W, H, { grade: s.era || (/_(19|200[0-4])/.test(s.img) ? 'b' : 'm'), still: 1 }));
  if (s.cap) capPill(s.cap, 60, 1000); srcTag(s.tag, 60, 50, .85); items(t, s, s.items);
}
const SCN = { aer: sAer, hero: sHero, pair: sPair, route: sRoute, thennow: sThenNow, lapse: sLapse, paper: sPaper, card: sCard, line: sLine, jobs: sJobs,
  census: sCensus, wall: sWall, page: sPage, black: sBlack, title: sTitle, end: sEnd, type: sType };

// ── frame ───────────────────────────────────────────────────────────────────────────────────────────────
function stopMark(s) {   // a quiet line in the bottom-right corner during the drive
  if (s.stopN == null || ['route', 'black', 'title', 'end'].includes(s.type)) return;
  txt(s.stopN === 0 ? 'KENOSHA, WISCONSIN' : 'STOP ' + s.stopN + ' · ' + (FILM.route?.stops?.[s.stopN - 1]?.short || ''), W - 40, 1068, { s: 16, f: 'Mono', w: 600, ls: 2, c: C.faint, al: 'right' });
}
function drawScene(s, t) { ERA = s.era || 'm'; ground(); (SCN[s.type] || ground)(t, s); }
function render(t) {
  NOW = t; x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.filter = 'none'; ground();
  const i = FILM.scenes.findIndex(s => t >= s.t0 && t < s.t1), s = FILM.scenes[i] || FILM.scenes[FILM.scenes.length - 1]; if (!s) return;
  const p = FILM.scenes[i - 1];
  if (p && s.xf && t < s.t0 + s.xf) { drawScene(p, t); const k = seg(t, s.t0, s.t0 + s.xf); x.save(); x.globalAlpha = k; drawScene(s, t); x.restore(); }
  else drawScene(s, t);
  stopMark(s);
  // dim into each route card (the car sound carries the cut)
  const nx = FILM.scenes[i + 1]; if (nx && nx.type === 'route' && t > s.t1 - .9) { const k = eio(seg(t, s.t1 - .9, s.t1)); x.save(); x.globalAlpha = k * .9; x.fillStyle = C.bg; x.fillRect(0, 0, W, H); x.restore(); }
  if (s.fadeIn) { const k = 1 - seg(t, s.t0, s.t0 + s.fadeIn); if (k > 0) { x.save(); x.globalAlpha = k; x.fillStyle = '#000'; x.fillRect(0, 0, W, H); x.restore(); } }
  subs(t);
}
window.render = render;
window.TEXTS = t => { REC = []; render(t); const r = REC; REC = null; return r; };
(async () => {
  await Promise.all(['400 40px Sans', '500 40px Sans', '700 40px Sans', '400 40px Mono', '600 40px Mono', 'italic 400 40px SerifI'].map(f => document.fonts.load(f)));
  try { FILM = await (await fetch('film.json')).json(); } catch (e) { console.warn('no film.json'); }
  SIZES = await (await fetch('assets/sizes.json')).json();
  SPECK = makeSpeck(); makeGrain();
  const names = new Set(['harbor26', 'aer_city_1986']); JSON.stringify(FILM, (k, v) => { if (typeof v === 'string' && /^[a-z0-9_]+$/.test(v) && v.length > 2) names.add(v); return v; });
  const L = []; for (const n of names) { if (SIZES[n]) L.push(load(`assets/${n}.jpg`).then(im => { if (im) { im._n = n; IM[n] = im; } })); }
  await Promise.all(L);
  window.DUR = FILM.dur; window.READY = true; render(0);
})();
</script></body></html>
