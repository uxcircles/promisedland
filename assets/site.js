/* Promised Land Property UK concept: menu, stamp duty estimator, Messenger enquiry, lazy map. */
(() => {
  const lang = document.documentElement.lang.startsWith('zh') ? 'zh' : 'en';
  const T = {
    en: {
      menu: 'Menu', close: 'Close',
      extraHK: (x) => `Of which <strong>£${x}</strong> is the 5% for owning another home`,
      extraNR: (x) => `, and <strong>£${x}</strong> the 2% non-resident surcharge`,
      onlyNR: (x) => `Of which <strong>£${x}</strong> is the 2% non-resident surcharge`,
      none: 'No surcharges apply',
      ftbOver: 'First-time buyer relief does not apply above £500,000',
      over: 'over', copied: 'Copied. Paste it into Messenger.', copyFail: 'Opening Messenger. Type your details there.',
      name: 'Name', city: 'City', budget: 'Budget', where: 'Now in', msg: 'Notes', hello: 'Hello, I found you through your website.',
    },
    zh: {
      menu: '選單', close: '關閉',
      extraHK: (x) => `其中 <strong>£${x}</strong> 是因另有物業而多付的 5%`,
      extraNR: (x) => `，另有 <strong>£${x}</strong> 是 2% 非居民附加稅`,
      onlyNR: (x) => `其中 <strong>£${x}</strong> 是 2% 非居民附加稅`,
      none: '無須繳付附加稅',
      ftbOver: '樓價超過 £500,000，不適用首次置業寬減',
      over: '以上', copied: '已複製，請在 Messenger 貼上。', copyFail: '正在開啟 Messenger，請在那裏輸入資料。',
      name: '姓名', city: '城市', budget: '預算', where: '現居', msg: '補充', hello: '你好，我在網站上看到你們。',
    },
  };
  const t = T[lang];

  // menu
  const btn = document.querySelector('.menu-btn');
  const menu = document.getElementById('menu');
  if (btn && menu) {
    btn.addEventListener('click', () => {
      const open = btn.getAttribute('aria-expanded') !== 'true';
      btn.setAttribute('aria-expanded', open);
      menu.hidden = !open;
      btn.textContent = open ? t.close : t.menu;
      document.documentElement.classList.toggle('menu-open', open);
    });
    menu.addEventListener('click', (e) => { if (e.target.closest('a') && btn.getAttribute('aria-expanded') === 'true') btn.click(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !menu.hidden) { btn.click(); btn.focus(); } });
  }

  // ---------- stamp duty (England & NI, rates from 1 April 2025, GOV.UK) ----------
  const STD = [[125000, 0], [250000, 0.02], [925000, 0.05], [1500000, 0.10], [Infinity, 0.12]];
  const FTB = [[300000, 0], [500000, 0.05]];
  const money = (n) => Math.round(n).toLocaleString('en-GB');
  const bands = (price, table, add) => {
    let lo = 0; const out = [];
    for (const [hi, r] of table) {
      if (price <= lo) break;
      const part = Math.min(price, hi) - lo;
      out.push({ lo, hi: Math.min(price, hi), top: hi, rate: r + add, tax: part * (r + add), base: part * r });
      lo = hi;
    }
    return out;
  };
  const sdlt = ({ price, other, nonres, ftb }) => {
    const higher = other && price >= 40000;
    const useFtb = !other && ftb && price <= 500000;
    const table = useFtb ? FTB : STD;
    const hk = higher ? 0.05 : 0;
    const nr = nonres ? 0.02 : 0;
    const rows = bands(price, table, hk + nr);
    const base = rows.reduce((s, b) => s + b.base, 0);
    const total = rows.reduce((s, b) => s + b.tax, 0);
    return { rows, total, base, hkPart: rows.reduce((s, b) => s + (b.hi - b.lo) * hk, 0), nrPart: rows.reduce((s, b) => s + (b.hi - b.lo) * nr, 0), ftbOver: !other && ftb && price > 500000 };
  };
  window.plSdlt = sdlt; // for checks

  const form = document.getElementById('calc');
  if (form) {
    const price = form.querySelector('#c-price');
    const total = form.querySelector('#c-total');
    const extra = form.querySelector('#c-extra');
    const tbody = form.querySelector('#c-bands tbody');
    const ftbRow = form.querySelector('#ftb-row');
    const val = (n) => form.querySelector(`input[name=${n}]:checked`).value === '1';
    const run = () => {
      const p = Number(price.value.replace(/[^\d.]/g, '')) || 0;
      const other = val('other');
      ftbRow.classList.toggle('is-off', other);
      ftbRow.querySelectorAll('input').forEach((i) => { i.disabled = other; });
      const r = sdlt({ price: p, other, nonres: !val('res'), ftb: !other && val('ftb') });
      total.textContent = `£${money(r.total)}`;
      let msg = '';
      if (r.hkPart > 0) msg = t.extraHK(money(r.hkPart)) + (r.nrPart > 0 ? t.extraNR(money(r.nrPart)) : '');
      else if (r.nrPart > 0) msg = t.onlyNR(money(r.nrPart));
      else msg = r.ftbOver ? t.ftbOver : t.none;
      extra.innerHTML = msg;
      if (tbody) {
        tbody.innerHTML = r.rows.map((b) => `<tr><td>£${money(b.lo)} – ${b.top === Infinity ? `${t.over}` : `£${money(b.hi)}`}</td><td>${+(b.rate * 100).toFixed(0)}%</td><td>£${money(b.tax)}</td></tr>`).join('');
      }
    };
    price.addEventListener('input', run);
    price.addEventListener('blur', () => { const p = Number(price.value.replace(/[^\d.]/g, '')); if (p) price.value = money(p); });
    form.addEventListener('change', run);
    form.addEventListener('submit', (e) => e.preventDefault());
    run();
  }

  // ---------- enquiry -> clipboard + Messenger ----------
  const ask = document.getElementById('ask-form');
  if (ask) {
    ask.addEventListener('submit', async (e) => {
      e.preventDefault();
      const err = document.getElementById('f-err');
      const bad = !ask.name.value.trim();
      ask.name.setAttribute('aria-invalid', bad);
      err.hidden = !bad;
      if (bad) { ask.name.focus(); return; }
      const lines = [
        t.hello,
        `${t.name}: ${ask.name.value.trim()}`,
        `${t.city}: ${ask.city.value}`,
        ask.budget.value.trim() ? `${t.budget}: £${ask.budget.value.trim()}` : '',
        `${t.where}: ${ask.where.value}`,
        ask.msg.value.trim() ? `${t.msg}: ${ask.msg.value.trim()}` : '',
      ].filter(Boolean).join('\n');
      const done = document.getElementById('f-done');
      try { await navigator.clipboard.writeText(lines); done.textContent = t.copied; } catch (x) { done.textContent = t.copyFail; }
      window.open('https://m.me/plpcluk', '_blank', 'noopener');
    });
  }

  // ---------- map: load MapLibre only when it scrolls near ----------
  const box = document.querySelector('[data-map]');
  if (box && 'IntersectionObserver' in window) {
    const root = document.querySelector('link[rel=stylesheet][href*="assets/site.css"]').getAttribute('href').split('assets/')[0];
    const load = () => {
      const css = document.createElement('link'); css.rel = 'stylesheet'; css.href = root + 'assets/vendor/maplibre/maplibre-gl.css'; document.head.appendChild(css);
      const s1 = document.createElement('script'); s1.src = root + 'assets/vendor/maplibre/maplibre-gl.js';
      s1.onload = () => {
        const s2 = document.createElement('script'); s2.src = root + 'assets/map.js?v=2';
        s2.onload = () => { try { const map = window.plMap(box); map.on('load', () => { box.querySelector('.map-fallback').style.visibility = 'hidden'; }); } catch (x) { /* keep the sketch */ } };
        document.head.appendChild(s2);
      };
      document.head.appendChild(s1);
    };
    const io = new IntersectionObserver((es) => { if (es.some((en) => en.isIntersecting)) { io.disconnect(); load(); } }, { rootMargin: '400px' });
    io.observe(box);
  }
})();
