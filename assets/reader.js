/*
 * In-page PDF reader for rafid25git.github.io
 *
 * A button or cover with data-pdf="file.pdf" data-reader="reader-id" opens that PDF in the
 * <div class="reader" id="reader-id"> below it: pages are drawn large, one under another, and
 * scroll with the page. The bar at the top (sticky while reading) has the page number, zoom,
 * New tab, Download and Close. Pages are drawn by PDF.js (assets/pdfjs, Apache-2.0).
 *
 * If PDF.js cannot run (for example when the site is opened from a downloaded folder with
 * file://), the reader shows the browser's own PDF viewer at full size instead.
 */
(function () {
  'use strict';

  var BASE = document.currentScript && document.currentScript.src || location.href;
  var PDFJS_URL = new URL('pdfjs/pdf.min.mjs', BASE).href;
  var WORKER_URL = new URL('pdfjs/pdf.worker.min.mjs', BASE).href;
  var LOCAL = new URL('pdfjs/', BASE).href;
  var CDN = 'https://cdn.jsdelivr.net/npm/pdfjs-dist@6.5.438/';
  var MAX_PAGE_WIDTH = 1000;          // px, page width at "Fit width"
  var ZOOM_STEP = 1.2, ZOOM_MIN = 0.4, ZOOM_MAX = 3;

  var libPromise = null;
  function loadLib() {
    if (location.protocol === 'file:') return Promise.reject(new Error('file://'));
    if (!libPromise) {
      libPromise = import(PDFJS_URL).then(function (lib) {
        lib.GlobalWorkerOptions.workerSrc = WORKER_URL;
        return lib;
      });
    }
    return libPromise;
  }

  var current = null;   // { reader, pdfUrl, doc, pages, zoom, observer, ... }

  /* ---------- building the reader ---------- */

  function buildUI(reader) {
    reader.innerHTML =
      '<div class="reader-bar">' +
        '<div class="reader-name"><span class="reader-title"></span>' +
          '<span class="reader-count" aria-live="polite"></span></div>' +
        '<div class="reader-tools">' +
          '<span class="reader-zoom">' +
            '<button type="button" class="rb" data-act="out" aria-label="Zoom out" title="Zoom out">&minus;</button>' +
            '<button type="button" class="rb rb-fit" data-act="fit" title="Fit pages to the width">Fit width</button>' +
            '<button type="button" class="rb" data-act="in" aria-label="Zoom in" title="Zoom in">+</button>' +
          '</span>' +
          '<a class="rb" data-act="open" target="_blank" rel="noopener">New tab</a>' +
          '<a class="rb" data-act="download">Download</a>' +
          '<button type="button" class="rb rb-close" data-act="close">Close &times;</button>' +
        '</div>' +
      '</div>' +
      '<div class="reader-desk"></div>';

    reader.querySelector('[data-act="out"]').addEventListener('click', function () { zoomBy(1 / ZOOM_STEP); });
    reader.querySelector('[data-act="in"]').addEventListener('click', function () { zoomBy(ZOOM_STEP); });
    reader.querySelector('[data-act="fit"]').addEventListener('click', function () { setZoom(1); });
    reader.querySelector('[data-act="close"]').addEventListener('click', function () { close(true); });
  }

  function setButtons(pdfUrl) {
    document.querySelectorAll('.btn[data-pdf]').forEach(function (b) {
      var on = pdfUrl && b.dataset.pdf === pdfUrl;
      b.textContent = on ? 'Close' : 'Read here';
      b.setAttribute('aria-expanded', on ? 'true' : 'false');
      b.classList.toggle('is-open', !!on);
    });
  }

  /* ---------- open / close ---------- */

  function open(trigger) {
    var pdfUrl = trigger.dataset.pdf;
    var reader = document.getElementById(trigger.dataset.reader);
    if (!reader) return;
    if (current && current.pdfUrl === pdfUrl && current.reader === reader) {
      if (!trigger.classList.contains('thumb')) { close(true); return; }
      reader.scrollIntoView({ behavior: 'smooth', block: 'start' });
      return;
    }
    close(false);

    buildUI(reader);
    reader.hidden = false;
    reader.querySelector('.reader-title').textContent = trigger.dataset.title || '';
    var openLink = reader.querySelector('[data-act="open"]');
    var dl = reader.querySelector('[data-act="download"]');
    openLink.href = pdfUrl;
    dl.href = pdfUrl;
    dl.setAttribute('download', trigger.dataset.download || '');
    var desk = reader.querySelector('.reader-desk');
    desk.innerHTML = '<div class="reader-status">Opening&hellip;</div>';

    current = { reader: reader, pdfUrl: pdfUrl, desk: desk, zoom: 1, pages: [], doc: null, task: null };
    var mine = current;
    setButtons(pdfUrl);
    reader.scrollIntoView({ behavior: 'smooth', block: 'start' });

    loadLib().then(function (lib) {
      var task = lib.getDocument({
        url: pdfUrl,
        standardFontDataUrl: LOCAL + 'standard_fonts/',
        wasmUrl: LOCAL + 'wasm/',
        cMapUrl: CDN + 'cmaps/',      // only needed for PDFs with non-embedded CJK fonts
        cMapPacked: true
      });
      mine.task = task;
      return task.promise;
    }).then(function (doc) {
      if (current !== mine) return;   // closed or replaced while loading
      mine.doc = doc;
      return layoutPages(mine);
    }).catch(function (err) {
      if (current !== mine) return;
      if (window.console) console.warn('PDF reader: using the browser viewer instead.', err);
      fallback(mine);
    });
  }

  function close(scrollBack) {
    if (!current) return;
    var c = current;
    current = null;
    if (c.observer) c.observer.disconnect();
    if (c.task) c.task.destroy();
    c.reader.hidden = true;
    c.reader.innerHTML = '';
    setButtons(null);
    if (scrollBack) {
      var docs = c.reader.parentNode.querySelector('.docs');
      (docs || c.reader.parentNode).scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
  }

  /* Browser's own viewer, as large as the screen allows */
  function fallback(c) {
    c.reader.classList.add('is-native');
    c.desk.innerHTML = '<iframe class="reader-frame" title="PDF" src="' + c.pdfUrl +
      '#view=FitH&amp;navpanes=0&amp;pagemode=none"></iframe>';
    c.reader.querySelector('.reader-count').textContent = '';
  }

  /* ---------- pages ---------- */

  function fitWidth(c) {
    var style = getComputedStyle(c.desk);
    var inner = c.desk.clientWidth - parseFloat(style.paddingLeft) - parseFloat(style.paddingRight);
    return Math.min(MAX_PAGE_WIDTH, Math.max(240, inner));
  }

  function layoutPages(c) {
    var doc = c.doc, n = doc.numPages, jobs = [];
    for (var i = 1; i <= n; i++) jobs.push(doc.getPage(i));
    return Promise.all(jobs).then(function (pages) {
      if (current !== c) return;
      c.desk.innerHTML = '';
      c.pages = pages.map(function (page, k) {
        var vp = page.getViewport({ scale: 1 });
        var box = document.createElement('div');
        box.className = 'reader-page';
        box.dataset.n = String(k + 1);
        box.setAttribute('aria-label', 'Page ' + (k + 1) + ' of ' + n);
        c.desk.appendChild(box);
        return { page: page, w: vp.width, h: vp.height, box: box, canvas: null, drawnAt: 0, task: null };
      });
      sizePages(c);
      c.observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) draw(c, c.pages[+e.target.dataset.n - 1]);
        });
      }, { rootMargin: '1200px 0px' });
      c.pages.forEach(function (p) { c.observer.observe(p.box); });
      updateCount();
    });
  }

  function cssWidth(c) { return Math.round(fitWidth(c) * c.zoom); }

  function sizePages(c) {
    var w = cssWidth(c);
    c.pages.forEach(function (p) {
      p.box.style.width = w + 'px';
      p.box.style.height = Math.round(w * p.h / p.w) + 'px';
    });
    c.reader.querySelector('.rb-fit').classList.toggle('is-on', c.zoom === 1);
  }

  function draw(c, p) {
    if (!p || current !== c) return;
    var w = cssWidth(c);
    if (p.drawnAt === w) return;
    if (p.task) { p.task.cancel(); p.task = null; }
    var dpr = Math.min(window.devicePixelRatio || 1, 3);
    var scale = w / p.w;
    var vp = p.page.getViewport({ scale: scale * dpr });
    var canvas = document.createElement('canvas');
    canvas.width = Math.floor(vp.width);
    canvas.height = Math.floor(vp.height);
    var task = p.page.render({ canvas: canvas, viewport: vp });
    p.task = task;
    p.drawnAt = w;
    task.promise.then(function () {
      if (p.task !== task) return;
      p.task = null;
      if (p.canvas) p.canvas.remove();
      p.canvas = canvas;
      p.box.appendChild(canvas);
      p.box.classList.add('is-drawn');
    }).catch(function () { /* cancelled by a newer zoom */ });
  }

  function redrawVisible(c) {
    var vh = window.innerHeight;
    c.pages.forEach(function (p) {
      var r = p.box.getBoundingClientRect();
      if (r.bottom > -1200 && r.top < vh + 1200) draw(c, p);
    });
  }

  function setZoom(z) {
    var c = current;
    if (!c || !c.pages.length) return;
    // keep the page you are reading in place while zooming
    var anchor = pageAtCenter(c), before = anchor ? anchor.box.getBoundingClientRect().top : 0;
    var frac = anchor ? (window.innerHeight * 0.4 - before) / anchor.box.offsetHeight : 0;
    c.zoom = Math.max(ZOOM_MIN, Math.min(ZOOM_MAX, z));
    sizePages(c);
    if (anchor) {
      var after = anchor.box.getBoundingClientRect().top;
      var target = after + frac * anchor.box.offsetHeight - window.innerHeight * 0.4;
      window.scrollBy(0, target);
    }
    redrawVisible(c);
  }
  function zoomBy(f) { if (current) setZoom(Math.round(current.zoom * f * 100) / 100); }

  /* ---------- page counter ---------- */

  function pageAtCenter(c) {
    var line = window.innerHeight * 0.4, best = null;
    for (var i = 0; i < c.pages.length; i++) {
      var r = c.pages[i].box.getBoundingClientRect();
      if (r.top <= line) best = c.pages[i]; else break;
    }
    return best || c.pages[0];
  }

  function updateCount() {
    var c = current;
    if (!c || !c.pages.length) return;
    var p = pageAtCenter(c);
    c.reader.querySelector('.reader-count').textContent =
      'Page ' + p.box.dataset.n + ' of ' + c.pages.length;
  }

  var ticking = false;
  window.addEventListener('scroll', function () {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () { ticking = false; updateCount(); });
  }, { passive: true });

  var resizeTimer = null;
  window.addEventListener('resize', function () {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(function () {
      if (current && current.pages.length) { sizePages(current); redrawVisible(current); }
    }, 150);
  });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && current) close(true);
  });

  /* ---------- wire up the triggers ---------- */

  document.querySelectorAll('[data-pdf][data-reader]').forEach(function (el) {
    el.addEventListener('click', function (e) { e.preventDefault(); open(el); });
  });

  /* collapsing an entry (or a video's notes menu) closes its reader */
  document.querySelectorAll('details.note, details.video-notes').forEach(function (d) {
    d.addEventListener('toggle', function () {
      if (!d.open && current && d.contains(current.reader)) close(false);
      syncToggleAll();
    });
  });

  /* "Expand all" / "Collapse all" */
  var toggleAll = document.querySelector('[data-toggle-all]');
  function syncToggleAll() {
    if (!toggleAll) return;
    var notes = document.querySelectorAll('details.note');
    var allOpen = notes.length && Array.prototype.every.call(notes, function (d) { return d.open; });
    toggleAll.textContent = allOpen ? 'Collapse all' : 'Expand all';
  }
  if (toggleAll) {
    toggleAll.addEventListener('click', function () {
      var notes = document.querySelectorAll('details.note');
      var open = !Array.prototype.every.call(notes, function (d) { return d.open; });
      notes.forEach(function (d) { d.open = open; });
      syncToggleAll();
    });
    syncToggleAll();
  }

  /* a link such as left-to-the-reader.html#measure-and-volume-integral opens that entry */
  function hashTarget() {
    var id = decodeURIComponent(location.hash.slice(1));
    var d = id && document.getElementById(id);
    return d && d.tagName === 'DETAILS' ? d : null;
  }
  function openFromHash() {
    var d = hashTarget();
    if (!d) return;
    d.open = true;
    d.scrollIntoView({ block: 'start' });
    d.classList.add('is-target');
    setTimeout(function () { d.classList.remove('is-target'); }, 2600);
  }
  window.addEventListener('hashchange', openFromHash);
  openFromHash();
  // fonts and maths finish loading after this script runs; settle the position once they have
  window.addEventListener('load', function () {
    var d = hashTarget();
    if (d) d.scrollIntoView({ block: 'start' });
  });

  /* "Copy link" buttons */
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(text);
    return new Promise(function (resolve, reject) {
      var t = document.createElement('textarea');
      t.value = text; t.setAttribute('readonly', ''); t.style.position = 'fixed'; t.style.opacity = '0';
      document.body.appendChild(t); t.select();
      try { document.execCommand('copy') ? resolve() : reject(new Error('copy failed')); }
      catch (err) { reject(err); }
      t.remove();
    });
  }
  document.querySelectorAll('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      copyText(b.dataset.copy).then(function () {
        b.textContent = 'Copied'; b.classList.add('is-done');
      }, function () {
        b.textContent = 'Select the link to copy';
      }).then(function () {
        setTimeout(function () { b.textContent = 'Copy link'; b.classList.remove('is-done'); }, 1800);
      });
    });
  });
})();
