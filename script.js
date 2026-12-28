// הדגמת ההמרה: כתב יד הופך לטקסט באותו מקום
const sel = document.getElementById('sel'), conv = document.getElementById('convert');
conv.addEventListener('click', () => {
  const done = sel.classList.toggle('done');
  conv.querySelector('span').textContent = done ? 'חזרה לכתב יד' : 'המרה לטקסט';
  document.getElementById('said').textContent = done ? 'הכתב הומר לטקסט מוקלד.' : 'חזרה לכתב יד.';
  sel.querySelectorAll('.hand').forEach(e => e.setAttribute('aria-hidden', done));
  sel.querySelectorAll('.typed').forEach(e => e.setAttribute('aria-hidden', !done));
});

// הדף שאפשר לכתוב עליו
const desk = document.getElementById('desk'), cv = document.getElementById('cv'), cx = cv.getContext('2d');
let tool = 'pen', color = '#17171b', strokes = [], cur = null;
function draw(s) {
  const p = s.pts;
  cx.globalCompositeOperation = s.tool === 'eraser' ? 'destination-out' : 'source-over';
  cx.strokeStyle = s.color; cx.lineCap = cx.lineJoin = 'round';
  cx.globalAlpha = s.tool === 'marker' ? .38 : 1;
  if (s.tool === 'pen') {
    for (let i = 1; i < p.length; i++) {
      cx.lineWidth = 1.6 + 3.4 * p[i][2];
      const a = p[i - 2] || p[i - 1], b = p[i - 1], c = p[i];
      cx.beginPath(); cx.moveTo((a[0] + b[0]) / 2, (a[1] + b[1]) / 2);
      cx.quadraticCurveTo(b[0], b[1], (b[0] + c[0]) / 2, (b[1] + c[1]) / 2); cx.stroke();
    }
    if (p.length === 1) { cx.lineWidth = 4; cx.beginPath(); cx.moveTo(p[0][0], p[0][1]); cx.lineTo(p[0][0] + .1, p[0][1]); cx.stroke(); }
  } else {
    cx.lineWidth = s.tool === 'marker' ? 22 : 34;
    cx.beginPath(); cx.moveTo(p[0][0], p[0][1]);
    p.forEach(q => cx.lineTo(q[0] + .1, q[1])); cx.stroke();
  }
  cx.globalAlpha = 1;
}
function paint() {
  const d = Math.min(devicePixelRatio || 1, 2);
  cx.setTransform(d, 0, 0, d, 0, 0);
  cx.clearRect(0, 0, cv.width, cv.height);
  strokes.forEach(draw); if (cur) draw(cur);
}
new ResizeObserver(() => {
  const d = Math.min(devicePixelRatio || 1, 2);
  cv.width = cv.clientWidth * d; cv.height = cv.clientHeight * d; paint();
}).observe(cv);
const at = e => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top, e.pointerType === 'pen' ? e.pressure : .45]; };
let queued = false;
cv.addEventListener('pointerdown', e => {
  if (e.button || cur) return;
  cv.setPointerCapture(e.pointerId); cur = { tool, color, id: e.pointerId, pts: [at(e)] }; paint();
});
cv.addEventListener('pointermove', e => {
  if (!cur || cur.id !== e.pointerId) return;
  const all = e.getCoalescedEvents ? e.getCoalescedEvents() : [];
  (all.length ? all : [e]).forEach(k => cur.pts.push(at(k)));
  if (!queued) { queued = true; requestAnimationFrame(() => { queued = false; paint(); }); }
});
const up = e => { if (cur && cur.id === e.pointerId) { strokes.push(cur); cur = null; paint(); sync(); } };
cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
const undo = document.getElementById('undo'), wipe = document.getElementById('wipe');
function sync() { undo.disabled = wipe.disabled = !strokes.length; }
undo.onclick = () => { strokes.pop(); paint(); sync(); };
wipe.onclick = () => { strokes = []; paint(); sync(); };
sync();
const press = (set, b) => set.forEach(x => x.setAttribute('aria-pressed', x === b));
const toolB = [...desk.querySelectorAll('[data-tool]')], inkB = [...desk.querySelectorAll('[data-ink]')];
toolB.forEach(b => b.onclick = () => { tool = b.dataset.tool; press(toolB, b); });
inkB.forEach(b => b.onclick = () => { color = b.dataset.ink; press(inkB, b); });
const start = document.getElementById('start');
start.onclick = () => { start.textContent = desk.classList.toggle('live') ? 'סיימתי, חזרה לגלילה' : 'להמשיך לכתוב'; };

// חוצצים
const tabs = [...document.querySelectorAll('[role=tab]')];
function pick(t) {
  tabs.forEach(x => {
    const on = x === t;
    x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1;
    document.getElementById(x.getAttribute('aria-controls')).hidden = !on;
  });
}
tabs.forEach((t, i) => {
  t.onclick = () => pick(t);
  t.onkeydown = e => {
    const n = { ArrowDown: i + 1, ArrowUp: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
    if (n === undefined) return;
    e.preventDefault(); const k = tabs[(n + tabs.length) % tabs.length]; pick(k); k.focus();
  };
});

// פלאנר 2027
const M = ['ינואר', 'פברואר', 'מרץ', 'אפריל', 'מאי', 'יוני', 'יולי', 'אוגוסט', 'ספטמבר', 'אוקטובר', 'נובמבר', 'דצמבר'];
const D = ['ראשון', 'שני', 'שלישי', 'רביעי', 'חמישי', 'שישי', 'שבת'];
const months = document.getElementById('months'), days = document.getElementById('days'), line = document.getElementById('dayline');
const mk = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
function month(m) {
  [...months.children].forEach((b, i) => b.setAttribute('aria-pressed', i === m));
  document.getElementById('mname').textContent = M[m];
  days.replaceChildren(...['א׳', 'ב׳', 'ג׳', 'ד׳', 'ה׳', 'ו׳', 'ש׳'].map(t => mk('div', 'd', t)));
  for (let i = new Date(2027, m, 1).getDay(); i > 0; i--) days.append(mk('div', 'e'));
  for (let d = 1, n = new Date(2027, m + 1, 0).getDate(); d <= n; d++) {
    const b = mk('button', '', d), w = D[new Date(2027, m, d).getDay()];
    b.type = 'button'; b.setAttribute('aria-label', `${w}, ${d} ב${M[m]}`); b.setAttribute('aria-pressed', false);
    b.onclick = () => {
      days.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
      line.textContent = `${w === 'שבת' ? 'שבת' : 'יום ' + w}, ${d} ב${M[m]}. מה מתכננים?`;
    };
    days.append(b);
  }
  line.textContent = '';
}
M.forEach((t, i) => { const b = mk('button', '', t); b.type = 'button'; b.onclick = () => month(i); months.append(b); });
month(0);
