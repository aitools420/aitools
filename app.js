'use strict';
(function () {
    var LIVE = 'https://raw.githubusercontent.com/aitools420/aitools/live-data/';
    var $ = function (s, r) { return (r || document).querySelector(s); };
    var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
    var still = matchMedia('(prefers-reduced-motion: reduce)');
    function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }
    function getJSON(file) { return fetch(LIVE + file, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw Error(r.status); return r.json(); }); }
    function ago(ms) {
        var m = Math.max(0, (Date.now() - ms) / 6e4), n, u;
        if (m < 60) return 'just now';
        if (m < 1440) { n = m / 60; u = 'hour'; } else if (m < 86400) { n = m / 1440; u = 'day'; } else { n = m / 43800; u = 'month'; }
        n = Math.max(1, Math.floor(n)); return n + ' ' + u + (n > 1 ? 's' : '') + ' ago';
    }
    function copier(btn, text) {
        var was = btn.textContent;
        btn.addEventListener('click', function () {
            (navigator.clipboard ? navigator.clipboard.writeText(text) : Promise.reject()).then(
                function () { btn.textContent = 'Copied'; }, function () { btn.textContent = 'Select and copy it'; }
            ).then(function () { setTimeout(function () { btn.textContent = was; }, 1800); });
        });
    }
    if ($('#copy')) copier($('#copy'), $('#addr').textContent.trim());
    $$('.step pre').forEach(function (p) {
        var w = el('div', 'pre'), b = el('button', 'copy', 'Copy'); b.type = 'button';
        p.parentNode.insertBefore(w, p); w.appendChild(p); w.appendChild(b); copier(b, p.textContent.trim());
    });

    /* ---------- tool lists ---------- */
    var cards = $$('.tool-box, .own');
    if (cards.length) {
        var secs = $$('.category'), q = $('#q'), chips = $$('.filters button'), links = $$('.cats a');
        cards.forEach(function (c) { c.words = (c.textContent + ' ' + c.closest('section').querySelector('h2').textContent).toLowerCase(); });
        var apply = function () {
            var words = q.value.toLowerCase().split(/\s+/).filter(Boolean);
            var on = chips.filter(function (b) { return b.getAttribute('aria-pressed') === 'true'; }).map(function (b) { return b.dataset.f; });
            var n = 0;
            secs.forEach(function (s, i) {
                var k = 0;
                $$('.tool-box, .own', s).forEach(function (c) {
                    var ok = words.every(function (w) { return c.words.indexOf(w) > -1; }) && on.every(function (f) { return c.dataset[f] === '1'; });
                    c.hidden = !ok; if (ok) k++;
                });
                s.hidden = links[i].hidden = !k; n += k;
            });
            var active = words.length || on.length;
            $('#count').textContent = active && n ? 'Showing ' + n + ' of ' + cards.length : '';
            $('#none').hidden = n > 0;
            $('.cats').hidden = !n;
            var u = new URLSearchParams(); if (q.value.trim()) u.set('q', q.value.trim()); if (on.length) u.set('show', on.join(','));
            history.replaceState(null, '', location.pathname + (u.toString() ? '?' + u : '') + location.hash);
        };
        var p0 = new URLSearchParams(location.search), show = (p0.get('show') || '').split(',');
        q.value = (p0.get('q') || '').slice(0, 80);
        chips.forEach(function (b) {
            if (show.indexOf(b.dataset.f) > -1) b.setAttribute('aria-pressed', 'true');
            b.addEventListener('click', function () { b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true'); apply(); });
        });
        q.addEventListener('input', apply);
        var clear = function () { q.value = ''; chips.forEach(function (b) { b.setAttribute('aria-pressed', 'false'); }); apply(); };
        $('#clear').addEventListener('click', function () { clear(); q.focus(); });
        document.addEventListener('keydown', function (e) {
            if (e.key === '/' && !e.ctrlKey && !e.metaKey && !/^(INPUT|TEXTAREA)$/.test(document.activeElement.tagName)) { e.preventDefault(); q.focus(); }
            if (e.key === 'Escape' && document.activeElement === q) clear();
        });
        apply();

        var strip = $('.cats'), cur, tick = false;
        var spy = function () {
            tick = false; var hit = -1;
            secs.forEach(function (s, i) { if (!s.hidden && s.getBoundingClientRect().top < innerHeight * .4) hit = i; });
            if (hit === cur) return;
            if (links[cur]) { links[cur].classList.remove('on'); links[cur].removeAttribute('aria-current'); }
            cur = hit; if (hit < 0) return;
            var a = links[hit]; a.classList.add('on'); a.setAttribute('aria-current', 'true');
            strip.scrollTo({ left: a.offsetLeft - (strip.clientWidth - a.offsetWidth) / 2, behavior: still.matches ? 'auto' : 'smooth' });
        };
        addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(spy); } }, { passive: true }); spy();

        if (matchMedia('(hover: hover)').matches) document.addEventListener('pointermove', function (e) {
            var c = e.target.closest && e.target.closest('.tool-box'); if (!c) return;
            var r = c.getBoundingClientRect(); c.style.setProperty('--mx', e.clientX - r.left + 'px'); c.style.setProperty('--my', e.clientY - r.top + 'px');
        }, { passive: true });

        getJSON('status.json').then(function (s) {
            if (Date.now() - Date.parse(s.updated) > 7 * 864e5) return; // the updater has stalled: keep the hand-checked date
            cards.forEach(function (c) {
                var d = c.dataset.gh && s.repos[c.dataset.gh], f = $('.fresh', c); if (!d) return;
                var t = Date.parse(d.date), old = Date.now() - t > 180 * 864e5;
                f.className = 'fresh ' + (d.archived || old ? 'old' : 'live');
                f.textContent = d.archived ? 'Project archived' : old ? 'Last update ' + ago(t) : 'Updated ' + ago(t);
                f.title = 'Newest code on GitHub: ' + new Date(t).toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' });
            });
        }).catch(function () { /* the hand-checked date stays */ });
    }

    /* ---------- the spiral: one arm per category, best pick nearest the middle ---------- */
    var cv = $('#globe');
    if (cv && cards.length) galaxy(cv);
    function galaxy(cv) {
        var g = cv.getContext('2d'), W = 0, H = 0, R = 0, spin = -.5, vel = 0, over = null, raf = 0, seen = true, last = 0, drag = null, light = {};
        var secs = $$('.category').filter(function (s) { return $('.tool-box', s); }), arms = [], groups = [];
        secs.forEach(function (s) { // a category with more than three tools gets a second arm
            var c = $$('.tool-box', s), per = c.length === 4 ? 2 : 3;
            for (var i = 0; i < c.length; i += per) { groups.push(c.slice(i, i + per)); arms.push(getComputedStyle(s).getPropertyValue('--c').trim()); }
        });
        var core = getComputedStyle(cv).getPropertyValue('--c').trim() || '#00d4ff';
        var pts = [], dust = [], N = groups.length, seed = 7;
        function rnd() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
        function arm(i, r) { return i / N * Math.PI * 2 + r * 2.1; } // angle grows with radius: a spiral
        groups.forEach(function (list, i) {
            list.forEach(function (c, k) {
                var im = new Image(), o = { card: c, arm: i, r: .43 + k * .27, name: $('h3', c).textContent, tile: null };
                o.a = arm(i, o.r);
                im.onload = function () {
                    var t = document.createElement('canvas'), x = t.getContext('2d'); t.width = t.height = 96;
                    x.beginPath(); if (x.roundRect) x.roundRect(0, 0, 96, 96, 24); else x.rect(0, 0, 96, 96);
                    x.fillStyle = '#14142f'; x.fill(); x.clip(); x.drawImage(im, 0, 0, 96, 96); o.tile = t; if (still.matches) draw();
                };
                im.src = $('img', c).src; pts.push(o);
            });
            for (var k = 0; k < 34; k++) { var r = .14 + rnd() * .96; dust.push({ arm: i, r: r, a: arm(i, r) + (rnd() - .5) * .42, y: (rnd() - .5) * .1, s: .5 + rnd() * 1.5, o: .25 + rnd() * .65 }); }
        });
        function size() {
            var d = Math.min(devicePixelRatio || 1, 2), b = cv.getBoundingClientRect(); W = b.width; H = b.height;
            cv.width = W * d; cv.height = H * d; g.setTransform(d, 0, 0, d, 0, 0); R = Math.min(W * .435, H * .62); draw();
        }
        function place(p) { // tilted disc with a little perspective
            var a = p.a + spin, x = Math.cos(a) * p.r, z = Math.sin(a) * p.r, k = 1 / (1.55 - z * .45) * 1.5;
            return { x: W / 2 + x * R * k, y: H * .4 + z * R * .6 * k + (p.y || 0) * R, k: k, z: z };
        }
        function draw() {
            g.clearRect(0, 0, W, H);
            var c = g.createRadialGradient(W / 2, H * .4, 0, W / 2, H * .4, R * .42);
            c.addColorStop(0, '#fff'); c.addColorStop(.07, core); c.addColorStop(.3, core + '44'); c.addColorStop(1, core + '00');
            g.save(); g.translate(0, H * .4 * .32); g.scale(1, .68); g.fillStyle = c; g.fillRect(0, 0, W, H); g.restore();
            g.globalCompositeOperation = 'lighter';
            for (var i = 0; i < N; i++) {
                var hot = over && over.arm === i; light[i] = (light[i] || 0) + ((hot ? 1 : 0) - (light[i] || 0)) * (still.matches ? 1 : .14);
                g.beginPath(); for (var r = .12; r <= .98; r += .06) { var q0 = place({ r: r, a: arm(i, r) }); if (r === .12) g.moveTo(q0.x, q0.y); else g.lineTo(q0.x, q0.y); }
                g.strokeStyle = arms[i]; g.globalAlpha = .2 + light[i] * .7; g.lineWidth = 1.3 + light[i] * 2; g.stroke();
            }
            dust.forEach(function (d) { var q = place(d); g.globalAlpha = d.o * (.55 + light[d.arm] * .45) * Math.min(1, q.k); g.fillStyle = arms[d.arm]; g.beginPath(); g.arc(q.x, q.y, d.s * q.k * (1 + light[d.arm] * .5), 0, 7); g.fill(); });
            g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1;
            pts.forEach(function (p) { p.at = place(p); p.w = R * .17 * p.at.k * (p === over ? 1.3 : 1); });
            pts.slice().sort(function (a, b) { return (a === over) - (b === over) || a.at.z - b.at.z; }).forEach(function (p) {
                var w = p.w, x = p.at.x - w / 2, y = p.at.y - w / 2;
                g.globalAlpha = p.card.hidden ? .18 : 1;
                g.shadowColor = arms[p.arm]; g.shadowBlur = p === over ? 30 : 11 * p.at.k;
                if (p.tile) g.drawImage(p.tile, x, y, w, w);
                g.shadowBlur = 0; g.strokeStyle = arms[p.arm]; g.lineWidth = p === over ? 2.5 : 1.2;
                g.beginPath(); if (g.roundRect) g.roundRect(x, y, w, w, w / 4); else g.rect(x, y, w, w); g.stroke();
            });
            g.globalAlpha = 1;
            if (over) {
                g.font = '700 15px Orbitron, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
                var tw = g.measureText(over.name).width + 24, tx = Math.max(tw / 2 + 2, Math.min(W - tw / 2 - 2, over.at.x)), ty = over.at.y + over.w / 2 + 22; if (ty > H - 16) ty = over.at.y - over.w / 2 - 22;
                g.fillStyle = '#08081a'; g.strokeStyle = arms[over.arm]; g.lineWidth = 1; g.beginPath(); if (g.roundRect) g.roundRect(tx - tw / 2, ty - 15, tw, 30, 8); else g.rect(tx - tw / 2, ty - 15, tw, 30); g.fill(); g.stroke();
                g.fillStyle = '#fff'; g.fillText(over.name, tx, ty + 1);
            }
        }
        function frame(t) {
            raf = 0; var dt = Math.min(50, t - last || 16); last = t;
            if (!drag) { spin += (over ? 0 : .00011) * dt + vel; vel *= .94; }
            draw(); run();
        }
        function run() { if (!raf && seen && !document.hidden && !still.matches) raf = requestAnimationFrame(frame); }
        function find(e) {
            var b = cv.getBoundingClientRect(), x = e.clientX - b.left, y = e.clientY - b.top, best = null;
            pts.forEach(function (p) { var h = Math.max(p.w / 2, e.pointerType === 'touch' ? 20 : 0); if (p.at && Math.abs(x - p.at.x) < h && Math.abs(y - p.at.y) < h && (!best || p.at.z > best.at.z)) best = p; });
            return best;
        }
        cv.addEventListener('pointerdown', function (e) { drag = { x: e.clientX, y: e.clientY, spin: spin, far: 0, lx: e.clientX }; });
        cv.addEventListener('pointermove', function (e) {
            if (drag) {
                var dx = e.clientX - drag.x; drag.far = Math.max(drag.far, Math.hypot(dx, e.clientY - drag.y));
                if (drag.far > 6) { if (!cv.hasPointerCapture(e.pointerId)) cv.setPointerCapture(e.pointerId); over = null; spin = drag.spin - dx / R * .9; vel = -(e.clientX - drag.lx) / R * .3; drag.lx = e.clientX; }
            } else over = find(e);
            cv.style.cursor = drag && drag.far > 6 ? 'grabbing' : over ? 'pointer' : 'grab';
            if (still.matches) draw();
        });
        cv.addEventListener('pointerup', function (e) {
            var hit = drag && drag.far <= 6 && find(e); drag = null; if (!hit || hit.card.hidden) return;
            hit.card.scrollIntoView({ block: 'center', behavior: still.matches ? 'auto' : 'smooth' });
            hit.card.classList.remove('hit'); void hit.card.offsetWidth; hit.card.classList.add('hit');
        });
        cv.addEventListener('pointercancel', function () { drag = null; });
        cv.addEventListener('pointerleave', function () { over = null; if (still.matches) draw(); });
        new ResizeObserver(size).observe(cv); size();
        new IntersectionObserver(function (en) { seen = en[0].isIntersecting; run(); }).observe(cv);
        document.addEventListener('visibilitychange', run); still.addEventListener('change', run); run();
    }

    /* ---------- news ---------- */
    var box = $('#news');
    if (box) {
        var all = [], limit = 30, nb = $$('.filters button'), nq = $('#q');
        var render = function () {
            var agents = nb[0].getAttribute('aria-pressed') === 'true', words = nq.value.toLowerCase().split(/\s+/).filter(Boolean), day = '';
            var list = all.filter(function (a) { return (!agents || a.agent) && words.every(function (w) { return (a.title + ' ' + a.text + ' ' + a.source).toLowerCase().indexOf(w) > -1; }); });
            box.textContent = '';
            if (!list.length) box.appendChild(el('p', 'news-msg', words.length ? 'No stories match that search.' : 'No stories about AI agents right now. Try All AI news.'));
            list.slice(0, limit).forEach(function (a) {
                var d = new Date(a.date), label = d.toLocaleDateString(undefined, { weekday: 'long', day: 'numeric', month: 'long' });
                if (label !== day) { day = label; box.appendChild(el('h2', '', d.toDateString() === new Date().toDateString() ? 'Today' : label)); }
                var art = el('article'), h = el('h3'), l = el('a', '', a.title);
                l.href = a.url; l.target = '_blank'; l.rel = 'noopener noreferrer'; h.appendChild(l);
                art.appendChild(el('p', 'src', a.source + ', ' + ago(d.getTime()))); art.appendChild(h); if (a.text) art.appendChild(el('p', '', a.text));
                box.appendChild(art);
            });
            if (list.length > limit) { var m = el('button', 'guide-link more', 'Show more stories'); m.type = 'button'; m.addEventListener('click', function () { limit += 30; render(); }); box.appendChild(m); }
        };
        nb.forEach(function (b) { b.addEventListener('click', function () { nb.forEach(function (o) { o.setAttribute('aria-pressed', o === b); }); limit = 30; render(); }); });
        nq.addEventListener('input', function () { limit = 30; render(); });
        getJSON('news.json').then(function (n) {
            all = n.items.filter(function (a) { return /^https?:\/\//i.test(a.url) && !isNaN(Date.parse(a.date)); });
            if (!all.length) throw Error('empty');
            $('#count').textContent = 'Last refreshed ' + ago(Date.parse(n.updated)) + ' from ' + n.sources.length + ' sources' + (n.failed.length ? '. Could not reach ' + n.failed.join(', ') : '') + '.';
            render();
        }).catch(function () {
            box.textContent = ''; box.appendChild(el('p', 'news-msg', 'The news feed did not load. Reload the page, or go straight to one of the sources listed below.'));
        });
    }
})();
