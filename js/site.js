(function () {
  function trackLead(params) {
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push(Object.assign({ event: 'generate_lead' }, params));
    if (window.gtag) window.gtag('event', 'generate_lead', params);
  }

  function whatsappLinkUrl(href) {
    try {
      const url = new URL(href, location.href);
      url.searchParams.delete('text');
      return url.toString();
    } catch (_) {
      return href.split('?')[0];
    }
  }

  document.addEventListener('click', (e) => {
    const link = e.target.closest('a');
    if (!link) return;
    const href = link.getAttribute('href') || '';
    if (href.indexOf('wa.me') !== -1 || href.indexOf('api.whatsapp.com') !== -1) {
      trackLead({ method: 'whatsapp', link_url: whatsappLinkUrl(link.href || href) });
      return;
    }
    if (href.indexOf('tel:') === 0) {
      trackLead({ method: 'phone' });
    }
  });

  document.addEventListener('submit', (e) => {
    const form = e.target;
    if (!form || form.tagName !== 'FORM') return;
    trackLead({ method: 'form', form_id: form.id || '' });
  });

  const menu = document.getElementById('menu');
  let lastBurger = null;
  function setMenu(open) {
    if (!menu) return;
    menu.hidden = !open;
    document.body.style.overflow = open ? 'hidden' : '';
    document.querySelectorAll('.burger').forEach((b) => b.setAttribute('aria-expanded', open));
    if (open) menu.querySelector('.x').focus();
    else if (lastBurger) lastBurger.focus();
  }
  document.addEventListener('click', (e) => {
    const burger = e.target.closest('.burger');
    if (burger) {
      lastBurger = burger;
      setMenu(true);
      return;
    }
    if (e.target.closest('#menu .x') || e.target.closest('#menu a')) setMenu(false);
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && menu && !menu.hidden) setMenu(false);
  });

  const whoRoot = document.getElementById('who');
  if (whoRoot) {
    const stacked = () => document.getElementById('site').clientWidth <= 860;
    whoRoot.addEventListener('click', (e) => {
      const btn = e.target.closest('.opt-b');
      if (!btn) return;
      const current = btn.closest('.opt');
      const isOn = current.classList.contains('on');
      if (isOn && stacked()) {
        current.classList.remove('on');
        btn.setAttribute('aria-expanded', 'false');
        return;
      }
      whoRoot.querySelectorAll('.opt').forEach((opt) => {
        const on = opt === current;
        opt.classList.toggle('on', on);
        opt.querySelector('.opt-b').setAttribute('aria-expanded', on);
      });
      if (stacked()) {
        const r = current.getBoundingClientRect();
        const bar = 64;
        const free = innerHeight - bar;
        const top = r.height > free - 16 ? r.top - bar - 8 : r.top + r.height / 2 - (bar + free / 2);
        scrollBy({ top: top, behavior: 'smooth' });
      }
    });
  }

  const cmp = document.getElementById('cmp');
  const rng = document.getElementById('rng');
  function setCmp(v) {
    if (!cmp) return;
    v = Math.max(0, Math.min(100, v));
    document.getElementById('cmpA').style.clipPath = 'inset(0 0 0 ' + v + '%)';
    document.getElementById('cmpB').style.left = v + '%';
    if (rng) rng.value = v;
  }
  if (rng) rng.addEventListener('input', (e) => setCmp(+e.target.value));
  if (cmp) {
    let drag = false;
    const mv = (e) => {
      const r = cmp.getBoundingClientRect();
      setCmp(((e.clientX - r.left) / r.width) * 100);
    };
    cmp.addEventListener('pointerdown', (e) => {
      drag = true;
      cmp.setPointerCapture(e.pointerId);
      mv(e);
    });
    cmp.addEventListener('pointermove', (e) => {
      if (drag) mv(e);
    });
    cmp.addEventListener('pointerup', () => {
      drag = false;
    });
    cmp.addEventListener('pointercancel', () => {
      drag = false;
    });
  }

  const homeCases = document.getElementById('home-cases');
  if (homeCases) {
    const chips = [...homeCases.querySelectorAll('[data-case]')];
    function showHomeCase(id) {
      const chip = chips.find((c) => c.dataset.case === id) || chips[0];
      chips.forEach((c) => c.setAttribute('aria-pressed', c === chip));
      const imgB = document.getElementById('cmpImgB');
      const imgA = document.getElementById('cmpImgA');
      const srcB = '/img/' + chip.dataset.case + '-antes';
      const srcA = '/img/' + chip.dataset.case + '-despues';
      imgB.src = srcB + '.jpg';
      imgA.src = srcA + '.jpg';
      const picB = imgB.closest('picture');
      const picA = imgA.closest('picture');
      if (picB) picB.querySelector('source').srcset = srcB + '.webp';
      if (picA) picA.querySelector('source').srcset = srcA + '.webp';
      imgB.alt = chip.dataset.altAntes;
      imgA.alt = chip.dataset.altDespues;
      document.getElementById('hc-eye').textContent = chip.dataset.n;
      document.getElementById('hc-k1').textContent = chip.dataset.k1;
      document.getElementById('hc-v1').textContent = chip.dataset.v1;
      document.getElementById('hc-v2').textContent = chip.dataset.v2;
      document.getElementById('hc-v3').textContent = chip.dataset.v3;
      setCmp(50);
    }
    homeCases.addEventListener('click', (e) => {
      const chip = e.target.closest('[data-case]');
      if (chip) showHomeCase(chip.dataset.case);
    });
  }

  const filters = document.getElementById('filters');
  const cases = document.getElementById('cases');
  if (filters && cases) {
    function applyFilter(key) {
      filters.querySelectorAll('[data-filter]').forEach((b) => {
        b.setAttribute('aria-pressed', b.dataset.filter === key);
      });
      cases.querySelectorAll('.case').forEach((card) => {
        card.hidden = !(key === 'todos' || card.dataset.f === key);
      });
    }
    filters.addEventListener('click', (e) => {
      const btn = e.target.closest('[data-filter]');
      if (btn) applyFilter(btn.dataset.filter);
    });
    const params = new URLSearchParams(location.search);
    const initial = params.get('f');
    if (initial && filters.querySelector('[data-filter="' + initial + '"]')) applyFilter(initial);
  }

  const form = document.getElementById('form');
  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const nameInput = document.getElementById('f-nombre');
      const n = nameInput.value.trim();
      const err = document.getElementById('f-err');
      const ok = document.getElementById('f-ok');
      if (!n) {
        err.hidden = false;
        ok.hidden = true;
        nameInput.focus();
        return;
      }
      err.hidden = true;
      const val = (k) => {
        const r = document.querySelector('input[name=' + k + ']:checked');
        return r ? r.value : '';
      };
      const m = document.getElementById('f-msg').value.trim();
      const txt =
        'Hola, Dr. Padilla. Soy ' +
        n +
        ' y quiero agendar una valoración.\n\nMotivo: ' +
        val('motivo') +
        '\nModalidad: ' +
        val('modo') +
        (m ? '\n\n' + m : '');
      const url = 'https://wa.me/525574229095?text=' + encodeURIComponent(txt);
      document.getElementById('f-wa').href = url;
      document.getElementById('f-ok-t').textContent = 'Listo, ' + n.split(' ')[0] + '.';
      ok.hidden = false;
      try {
        const a = document.createElement('a');
        a.href = url;
        a.target = '_blank';
        a.rel = 'noopener';
        document.body.appendChild(a);
        a.click();
        a.remove();
      } catch (_) {}
    });
  }
})();
