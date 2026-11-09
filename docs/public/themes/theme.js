// The colors of the site: light, dark, or a color theme of PlumeSQL that the
// visitor picked from an extension page. The front page, the pages under it
// and the documentation all load this file, and all have a <theme-menu>.
//
// Two things are kept, in this browser only:
//   vitepress-theme-appearance  light or dark, VitePress's own name for it.
//   plumesql-theme              { on, was, id, name, base, set }: the last theme
//                               picked, `set` being its --t- values, and `was`
//                               what the page had before it. One from Open VSX
//                               (vscode-themes.js) has `about`, its page there.
// While a theme is on, the first is the theme's own base, so VitePress agrees.
// A short script in every page's head does the same before anything is drawn.
//
// NpgsqlRest's documentation has a copy (its tools/sync_themes.mjs). What is
// different there is said by data- attributes on the script's tag.
(function () {
  'use strict';

  var root = document.documentElement;
  var here = (document.currentScript || {}).dataset || {};
  var FROM = here.from || '';
  var LIST = here.list || '/extensions/themes.json', FACE = here.face || '/assets/fonts/DepartureMono-Regular.woff2';
  var DARK = (here.dark || 'Dark,#08080a,#02a9ff').split(','), LIGHT = (here.light || 'Light,#ffffff,#2563eb').split(',');
  var LOOK = 'vitepress-theme-appearance', KEPT = 'plumesql-theme';
  var system = matchMedia('(prefers-color-scheme: dark)');
  var memory = {};
  function read(k) { try { return localStorage.getItem(k); } catch (e) { return memory[k] || null; } }
  function write(k, v) { memory[k] = v; try { localStorage.setItem(k, v); } catch (e) {} }

  var kept = null, wearing = [], all = null;
  function load() {
    try { kept = JSON.parse(read(KEPT)); } catch (e) { kept = null; }
    if (kept && !(kept.set && kept.name && kept.id)) kept = null;
  }
  function look() {
    if (kept && kept.on) return kept.base;
    var l = read(LOOK) || here.look || 'dark';
    return l === 'auto' ? (system.matches ? 'dark' : 'light') : l;
  }

  // The one face a theme can name that a computer does not have. It is
  // downloaded only when a page is drawn in it.
  var face = document.createElement('style');
  face.textContent = '@font-face { font-family: "Departure Mono"; src: url("' + FACE + '") format("woff2"); font-display: swap; }';
  document.head.appendChild(face);

  function apply() {
    var set = kept && kept.on ? kept.set : {};
    if (kept) wearing = wearing.concat(Object.keys(kept.set));
    wearing.forEach(function (k) { if (!(k in set)) root.style.removeProperty('--t-' + k); });
    wearing = Object.keys(set);
    wearing.forEach(function (k) { root.style.setProperty('--t-' + k, set[k]); });
    root.classList.toggle('dark', look() === 'dark');
    root.classList.toggle('themed', !!(kept && kept.on));
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.content = getComputedStyle(root).getPropertyValue('--t-bg').trim();
    document.querySelectorAll('theme-menu').forEach(function (m) { if (m.draw) m.draw(); });
    dispatchEvent(new CustomEvent('plume-theme'));
  }

  var api = window.plumeTheme = {
    look: look,
    // The last theme picked, and whether it is on.
    kept: function () { return kept; },
    plain: function (base) {
      if (kept) { kept.on = false; write(KEPT, JSON.stringify(kept)); }
      write(LOOK, base);
      apply();
    },
    // `tell` when a page's button picked it: site.js then says what it is.
    use: function (theme, tell) {
      var was = kept && kept.on ? kept.was : look();
      kept = { on: true, was: was, id: theme.id, name: theme.name, base: theme.base, set: theme.set, about: theme.about };
      write(KEPT, JSON.stringify(kept));
      write(LOOK, theme.base);
      apply();
      if (tell) dispatchEvent(new CustomEvent('plume-picked'));
    },
    undo: function () { api.plain((kept && kept.was) || 'dark'); }
  };

  // Another tab of the site may have changed it, or the computer's own setting.
  addEventListener('storage', function (e) { if (e.key === KEPT || e.key === LOOK) { load(); apply(); } });
  system.addEventListener('change', function () { setTimeout(apply); });

  var CSS = ':host { display: inline-block; position: relative; flex: none; font: 400 14px/1.4 var(--t-sans); white-space: nowrap; }'
    + 'button, a { font: inherit; color: inherit; background: none; border: 0; margin: 0; cursor: pointer; text-decoration: none; }'
    + '.open { display: flex; align-items: center; gap: 6px; height: 32px; padding: 0 8px; border: 1px solid var(--t-border); border-radius: 999px; background: var(--t-panel); color: var(--t-soft); }'
    + '.open:hover, .open[aria-expanded="true"] { border-color: var(--t-accent); }'
    + ':focus-visible { outline: 2px solid var(--t-accent); outline-offset: 2px; }'
    + '.dot { box-sizing: border-box; flex: none; width: 16px; height: 16px; border-radius: 50%; border: 1px solid var(--t-soft); }'
    + '.menu { position: absolute; z-index: 60; right: 0; top: calc(100% + 8px); width: 250px; padding: 6px; border: 1px solid var(--t-border); border-radius: 12px; background: var(--t-panel); color: var(--t-text); box-shadow: 0 12px 40px rgba(0, 0, 0, .35); }'
    + '.menu[hidden], [hidden] { display: none !important; }'
    + '.menu button, .menu a { box-sizing: border-box; display: flex; align-items: center; gap: 10px; width: 100%; min-height: 34px; padding: 0 10px; border-radius: 7px; text-align: left; }'
    + '.menu button:hover, .menu button:focus, .menu a:hover, .menu a:focus { background: color-mix(in srgb, var(--t-fill) 16%, transparent); }'
    + '.menu :focus-visible { outline-offset: -2px; }'
    + 'hr { height: 1px; margin: 6px 0; border: 0; background: var(--t-border); }'
    + 'input { box-sizing: border-box; width: 100%; height: 34px; margin: 0 0 4px; padding: 0 10px; border: 1px solid var(--t-border); border-radius: 7px; background: var(--t-bg); color: var(--t-text); font: inherit; }'
    + 'input::placeholder { color: var(--t-soft); opacity: 1; }'
    + '.list { max-height: min(340px, calc(100vh - 310px)); overflow-y: auto; overscroll-behavior: contain; scrollbar-width: thin; }'
    + '.none { margin: 8px 10px; color: var(--t-soft); }'
    + '.menu a { color: var(--t-accent); }'
    // A phone has no room beside the button, and zooms in on small type in a field.
    + '@media (max-width: 600px) { .menu { position: fixed; left: 12px; right: 12px; top: 60px; width: auto; } input { font-size: 16px; } .menu button, .menu a { min-height: 40px; } }'
    + '.tick { margin-left: auto; padding-left: 14px; color: var(--t-accent); }';
  var two = function (bg, fill) { return 'linear-gradient(135deg, ' + bg + ' 50%, ' + fill + ' 50%)'; };

  customElements.define('theme-menu', class extends HTMLElement {
    connectedCallback() {
      if (!this.shadowRoot) {
        var at = this.attachShadow({ mode: 'open' }), self = this;
        at.innerHTML = '<style>' + CSS + '</style><button class="open" type="button" aria-expanded="false"><span class="dot" style="background:' + two('var(--t-bg)', 'var(--t-fill)') + '"></span>'
          + '<svg width="10" height="6" viewBox="0 0 10 6" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><path d="M1 1l4 4 4-4"/></svg></button><div class="menu" hidden></div>';
        this.button = at.querySelector('.open');
        this.menu = at.querySelector('.menu');
        this.button.addEventListener('click', function () { self.show(self.menu.hidden); });
        at.addEventListener('keydown', function (e) {
          if (e.key === 'Escape' && !self.menu.hidden) { e.stopPropagation(); self.show(false); self.button.focus(); return; }
          if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
          e.preventDefault();
          if (self.menu.hidden) return self.show(true);
          var stops = [].filter.call(self.menu.querySelectorAll('button, input, a'), function (x) { return !x.hidden; }), i = stops.indexOf(at.activeElement);
          stops[(i + (e.key === 'ArrowDown' ? 1 : -1) + stops.length) % stops.length].focus();
        });
        this.addEventListener('focusout', function (e) { if (e.relatedTarget && !self.contains(e.relatedTarget)) self.show(false); });
      }
      var me = this;
      this.away = function (e) {
        if (me.menu.hidden || me.contains(e.target)) return;
        me.show(false);
        if (e.pointerType !== 'touch') return;
        // A finger that closes the menu does not also press what is under it.
        var eat = function (c) { c.preventDefault(); c.stopPropagation(); };
        document.addEventListener('click', eat, { capture: true, once: true });
        setTimeout(function () { document.removeEventListener('click', eat, true); }, 600);
      };
      // Not click: Safari on a phone has none for a tap on an empty part of a page.
      document.addEventListener('pointerdown', this.away);
      this.draw();
    }
    disconnectedCallback() { document.removeEventListener('pointerdown', this.away); }
    show(open) {
      if (open === !this.menu.hidden) return;
      this.menu.hidden = !open;
      this.button.setAttribute('aria-expanded', String(open));
      if (!open) return;
      this.fill();
      var self = this;
      if (!all) fetch(LIST).then(function (r) { return r.json(); }).then(function (list) {
        all = list;
        if (!self.menu.hidden) self.fill();
      }).catch(function () {});
      (this.shadowRoot.querySelector('[aria-pressed="true"]') || this.menu.firstChild).focus();
    }
    // The rows. A press puts the theme on and closes the menu.
    fill() {
      var self = this, menu = this.menu;
      var row = function (name, bg, fill, is, pick) {
        var b = document.createElement('button'), d = document.createElement('span'), t = document.createElement('span');
        b.type = 'button';
        d.className = 'dot';
        d.style.background = two(bg, fill);
        t.className = 'tick';
        t.setAttribute('aria-hidden', 'true');
        t.textContent = '✓';
        b.append(d, name, t);
        b.is = is;
        b.addEventListener('click', function () { pick(); self.show(false); self.button.focus({ preventScroll: true }); });
        return b;
      };
      var theme = function (t) {
        return row(t.name, t.set.bg, t.set.fill, function () { return kept && kept.on && kept.id === t.id && kept.name === t.name; }, function () { api.use(t); });
      };
      var plain = function (name, base, bg, fill) {
        return row(name, bg, fill, function () { return !(kept && kept.on) && look() === base; }, function () { api.plain(base); });
      };
      menu.textContent = '';
      menu.append(plain(DARK[0], 'dark', DARK[1], DARK[2]), plain(LIGHT[0], 'light', LIGHT[1], LIGHT[2]));
      if (kept) menu.append(theme(kept));
      menu.append(document.createElement('hr'));
      if (all) {
        var find = document.createElement('input'), list = document.createElement('div'), none = document.createElement('p');
        find.type = 'search';
        find.placeholder = 'Find in ' + all.length + ' themes';
        find.setAttribute('aria-label', 'Find a theme');
        find.autocomplete = 'off';
        find.spellcheck = false;
        list.className = 'list';
        none.className = 'none';
        none.textContent = 'No theme has that name.';
        none.hidden = true;
        var bare = function (s) { return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); };
        var rows = all.map(function (t) { var b = theme(t); b.words = bare(t.name + ' ' + t.id + ' ' + t.base); list.append(b); return b; });
        list.append(none);
        find.addEventListener('input', function () {
          var words = bare(find.value).split(/\s+/), left = 0;
          rows.forEach(function (b) { b.hidden = !words.every(function (w) { return b.words.indexOf(w) >= 0; }); left += !b.hidden; });
          none.hidden = left > 0;
        });
        menu.append(find, list, document.createElement('hr'));
      }
      this.about = document.createElement('a');
      menu.append(this.about);
      var code = document.createElement('a');
      code.href = FROM + '/extensions/category/themes/#vscode';
      code.textContent = FROM ? 'VS Code themes, on plumesql.com' : 'Find a VS Code theme';
      if (FROM) [this.about, code].forEach(function (a) { a.target = '_blank'; a.rel = 'noopener'; });
      code.addEventListener('click', function () { self.show(false); });
      menu.append(code);
      this.draw();
      var there = this.shadowRoot.querySelector('.list [aria-pressed="true"]');
      if (there) there.parentNode.scrollTop = there.offsetTop - there.parentNode.offsetTop - 100;
    }
    draw() {
      var on = kept && kept.on, now = on ? kept.name : look() === 'dark' ? DARK[0] : LIGHT[0];
      this.button.setAttribute('aria-label', 'Colors: ' + now);
      this.button.title = 'Colors: ' + now;
      if (!this.about) return;
      this.menu.querySelectorAll('button').forEach(function (b) {
        b.setAttribute('aria-pressed', String(!!b.is()));
        b.lastChild.hidden = !b.is();
      });
      this.about.href = on ? kept.about || FROM + '/extensions/' + kept.id + '/' : FROM + '/extensions/category/themes/';
      this.about.textContent = on ? 'About ' + kept.name + (kept.about ? '' : FROM ? ', by PlumeSQL' : ', a free theme') : 'These are free themes for PlumeSQL';
    }
  });

  load();
  apply();
})();
