(function () {
  var frames = [].slice.call(document.querySelectorAll('.frame'));
  var count = document.getElementById('count'), prog = document.getElementById('prog');
  var pilot = document.getElementById('pilot'), playbtn = document.getElementById('playbtn');
  var i = 0, scrolling = false;

  function fromHash() {
    var m = /^#s(\d+)$/.exec(location.hash || '');
    return m ? Math.min(frames.length, Math.max(1, +m[1])) - 1 : 0;
  }
  function media(active) {
    frames.forEach(function (f, j) {
      [].forEach.call(f.querySelectorAll('video'), function (v) {
        var here = scrolling ? true : j === active;
        if (v.hasAttribute('data-auto')) {
          if (here) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else { v.pause(); }
        } else if (!here && !v.paused) { v.pause(); }
      });
    });
    if (playbtn && pilot && pilot.paused) playbtn.classList.remove('playing');
  }
  function show(n, quiet) {
    i = Math.max(0, Math.min(frames.length - 1, n));
    frames.forEach(function (f, j) { f.classList.toggle('on', scrolling || j === i); });
    count.textContent = (i + 1) + ' / ' + frames.length;
    prog.style.width = ((i + 1) / frames.length * 100) + '%';
    media(i);
    if (!quiet) { try { history.replaceState(null, '', '#s' + (i + 1)); } catch (e) {} }
  }
  function fit() {
    var w = window.innerWidth, h = window.innerHeight;
    scrolling = w < 760 && h > w;
    document.body.classList.toggle('scroll', scrolling);
    document.documentElement.style.setProperty('--k', scrolling ? w / 1920 : Math.min(w / 1920, h / 1080));
    show(i, true);
  }
  function next() { show(i + 1); }
  function prev() { show(i - 1); }
  function togglePilot() {
    if (!pilot) return;
    if (pilot.paused) {
      if (pilot.ended || pilot.currentTime > pilot.duration - 0.3) pilot.currentTime = 0;
      pilot.muted = false;
      var p = pilot.play();
      if (p && p.catch) p.catch(function () { pilot.muted = true; pilot.play(); });
      playbtn.classList.add('playing');
    } else { pilot.pause(); playbtn.classList.remove('playing'); }
  }

  document.getElementById('next').addEventListener('click', next);
  document.getElementById('prev').addEventListener('click', prev);
  document.getElementById('full').addEventListener('click', function () {
    var el = document.documentElement;
    try {
      if (document.fullscreenElement) document.exitFullscreen();
      else if (el.requestFullscreen) { var p = el.requestFullscreen(); if (p && p.catch) p.catch(function () {}); }
    } catch (e) {}
  });
  if (playbtn) playbtn.addEventListener('click', togglePilot);
  if (pilot) pilot.addEventListener('ended', function () { playbtn.classList.remove('playing'); });

  document.addEventListener('keydown', function (e) {
    if (scrolling || e.altKey || e.ctrlKey || e.metaKey) return;
    var k = e.key;
    if (k === 'ArrowRight' || k === 'ArrowDown' || k === 'PageDown' || k === ' ' || k === 'Enter') { e.preventDefault(); next(); }
    else if (k === 'ArrowLeft' || k === 'ArrowUp' || k === 'PageUp' || k === 'Backspace') { e.preventDefault(); prev(); }
    else if (k === 'Home') show(0);
    else if (k === 'End') show(frames.length - 1);
    else if (k === 'p' || k === 'P' || k === 'פ') { if (frames[i].contains(pilot)) togglePilot(); }
  });
  var x0 = null;
  document.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  document.addEventListener('touchend', function (e) {
    if (scrolling || x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 60) { if (dx > 0) next(); else prev(); }
  }, { passive: true });
  var idle = null;
  function wake() {
    document.body.classList.remove('idle');
    clearTimeout(idle);
    idle = setTimeout(function () { document.body.classList.add('idle'); }, 2600);
  }
  ['mousemove', 'mousedown', 'touchstart', 'focusin'].forEach(function (ev) { document.addEventListener(ev, wake, { passive: true }); });
  wake();
  window.addEventListener('resize', fit);
  window.addEventListener('hashchange', function () { show(fromHash(), true); });
  i = fromHash();
  fit();
})();
