/* Engagement (CMT322, CST435): quick checks, scenarios, mock tests, "mark as done" and the progress bar.
   Everything is saved in localStorage under one key, so it stays in this browser only. */
(function () {
  var progEl = document.getElementById('prog');
  var KEY = (progEl && progEl.dataset.key) || 'storymode-cmt322-v1';
  var st;
  try { st = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { st = {}; }
  ['quiz', 'scen', 'mock', 'weeks', 'cards'].forEach(function (k) { if (!st[k] || typeof st[k] !== 'object') { st[k] = {}; } });
  function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
  function all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  /* ---------- quick check ---------- */
  function showQuestion(q, pick) {
    var ans = +q.dataset.answer;
    all('.opt', q).forEach(function (b) {
      var i = +b.dataset.i;
      b.disabled = true;
      if (i === ans) { b.classList.add('right'); }
      if (i === pick && i !== ans) { b.classList.add('wrong'); }
      if (i === pick) { b.setAttribute('aria-pressed', 'true'); }
    });
    q.classList.add('answered', pick === ans ? 'ok' : 'no');
    q.querySelector('.why').hidden = false;
  }
  function quizScore(box) {
    var qs = all('.qq', box), done = 0, ok = 0;
    qs.forEach(function (q) { if (q.classList.contains('answered')) { done++; } if (q.classList.contains('ok')) { ok++; } });
    var out = box.querySelector('.qscore');
    out.textContent = done < qs.length ? done + ' of ' + qs.length + ' answered, ' + ok + ' right'
      : 'Done: ' + ok + ' of ' + qs.length + ' right' + (ok === qs.length ? '. Perfect!' : '. Read the reasons, then try the mock test.');
    if (done === qs.length && !box.querySelector('.qagain')) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'qagain'; b.textContent = 'Try again';
      b.addEventListener('click', function () {
        all('.qq', box).forEach(function (q) {
          delete st.quiz[q.dataset.id];
          q.classList.remove('answered', 'ok', 'no');
          q.querySelector('.why').hidden = true;
          all('.opt', q).forEach(function (o) { o.disabled = false; o.classList.remove('right', 'wrong'); o.removeAttribute('aria-pressed'); });
        });
        b.remove(); save(); quizScore(box); update();
      });
      box.appendChild(b);
    }
  }
  all('.quiz').forEach(function (box) {
    all('.qq', box).forEach(function (q) {
      var saved = st.quiz[q.dataset.id];
      if (typeof saved === 'number') { showQuestion(q, saved); }
      all('.opt', q).forEach(function (b) {
        b.addEventListener('click', function () {
          if (q.classList.contains('answered')) { return; }
          st.quiz[q.dataset.id] = +b.dataset.i;
          showQuestion(q, +b.dataset.i); save(); quizScore(box); update();
        });
      });
    });
    quizScore(box);
  });

  /* ---------- scenarios ---------- */
  all('.scen').forEach(function (sc) {
    var id = sc.dataset.scen, steps = all('.step', sc), end = sc.querySelector('.end');
    function clear(k, quiet) {
      var step = steps[k];
      all('.opt', step).forEach(function (b) { b.disabled = true; if (b.dataset.ok === '1') { b.classList.add('right'); } });
      if (quiet) { step.querySelector('.fb').textContent = step.querySelector('.opt[data-ok="1"]').dataset.fb; }
      if (steps[k + 1]) { steps[k + 1].hidden = false; } else { end.hidden = false; }
    }
    var reached = st.scen[id] || 0;
    for (var k = 0; k < Math.min(reached, steps.length); k++) { clear(k, true); }
    steps.forEach(function (step, k) {
      all('.opt', step).forEach(function (b) {
        b.addEventListener('click', function () {
          var fb = step.querySelector('.fb');
          fb.textContent = b.dataset.fb;
          if (b.dataset.ok === '1') {
            clear(k, false);
            st.scen[id] = Math.max(st.scen[id] || 0, k + 1); save(); update();
          } else {
            b.classList.add('wrong'); b.disabled = true;
          }
        });
      });
    });
  });

  /* ---------- mock tests ---------- */
  all('.mock').forEach(function (m) {
    var id = m.dataset.mock, items = all('.mqi', m), res = m.querySelector('.mres');
    var submit = m.querySelector('.msubmit'), retry = m.querySelector('.mretry');
    function best() { return st.mock[id] ? 'Best so far: ' + st.mock[id] + ' of ' + items.length + '.' : ''; }
    res.textContent = best();
    submit.addEventListener('click', function () {
      var blank = items.filter(function (it) { return !it.querySelector('input:checked'); }).length;
      if (blank) { res.textContent = blank + ' question' + (blank > 1 ? 's' : '') + ' still blank. Answer every question, then submit.'; return; }
      var ok = 0;
      items.forEach(function (it) {
        var ans = +it.dataset.answer, pick = +it.querySelector('input:checked').value;
        all('label.mo', it).forEach(function (l) {
          var v = +l.querySelector('input').value;
          if (v === ans) { l.classList.add('right'); }
          if (v === pick && v !== ans) { l.classList.add('wrong'); }
        });
        all('input', it).forEach(function (i) { i.disabled = true; });
        it.classList.add(pick === ans ? 'ok' : 'no');
        it.querySelector('.why').hidden = false;
        if (pick === ans) { ok++; }
      });
      st.mock[id] = Math.max(st.mock[id] || 0, ok); save(); update();
      var pct = Math.round(100 * ok / items.length);
      res.textContent = 'You scored ' + ok + ' of ' + items.length + ' (' + pct + '%). ' + best();
      submit.hidden = true; retry.hidden = false; retry.focus();
    });
    retry.addEventListener('click', function () {
      items.forEach(function (it) {
        it.classList.remove('ok', 'no');
        it.querySelector('.why').hidden = true;
        all('label.mo', it).forEach(function (l) { l.classList.remove('right', 'wrong'); });
        all('input', it).forEach(function (i) { i.disabled = false; i.checked = false; });
      });
      submit.hidden = false; retry.hidden = true; res.textContent = best();
      var first = m.querySelector('input'); if (first) { first.focus(); }
    });
  });

  /* ---------- mark week done ---------- */
  all('.done').forEach(function (b) {
    function paint() {
      var on = !!st.weeks[b.dataset.week];
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.querySelector('.t').textContent = (on ? 'Done: ' : 'Mark ') + b.dataset.label + (on ? ' (tap to undo)' : ' as done');
    }
    b.addEventListener('click', function () {
      if (st.weeks[b.dataset.week]) { delete st.weeks[b.dataset.week]; } else { st.weeks[b.dataset.week] = 1; }
      save(); paint(); update();
    });
    paint();
  });

  /* ---------- flashcards: "I know this" ---------- */
  all('.known').forEach(function (b) {
    function paint() {
      var on = !!st.cards[b.dataset.card];
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.textContent = on ? 'Known' : 'I know this';
    }
    b.addEventListener('click', function () {
      if (st.cards[b.dataset.card]) { delete st.cards[b.dataset.card]; } else { st.cards[b.dataset.card] = 1; }
      save(); paint(); update();
    });
    paint();
  });

  /* ---------- progress bar ---------- */
  var prog = document.getElementById('prog');
  function count(o) { return Object.keys(o).length; }
  function update() {
    if (!prog) { return; }
    var qs = all('.qq'), qOk = qs.filter(function (q) { return q.classList.contains('ok'); }).length;
    var scen = all('.scen'), sDone = scen.filter(function (s) { return (st.scen[s.dataset.scen] || 0) >= all('.step', s).length; }).length;
    var mocks = all('.mock'), mTot = 0, mBest = 0;
    mocks.forEach(function (m) { mTot += all('.mqi', m).length; mBest += st.mock[m.dataset.mock] || 0; });
    var weeks = all('.done').length, wDone = all('.done').filter(function (b) { return st.weeks[b.dataset.week]; }).length;
    var cards = all('.known').length, cDone = all('.known').filter(function (b) { return st.cards[b.dataset.card]; }).length;
    var set = function (k, v) { var el = prog.querySelector('[data-k="' + k + '"]'); if (el) { el.textContent = v; } };
    set('weeks', wDone + '/' + weeks); set('quiz', qOk + '/' + qs.length); set('scen', sDone + '/' + scen.length);
    set('mock', mBest + '/' + mTot); set('cards', cDone + '/' + cards);
    var total = weeks + qs.length + scen.length + mTot + cards;
    var got = wDone + qOk + sDone + mBest + cDone;
    var f = total ? got / total : 0;
    prog.querySelector('.bar i').style.transform = 'scaleX(' + f.toFixed(3) + ')';
    prog.querySelector('.pct').textContent = Math.round(f * 100) + '%';
  }
  if (prog) {
    prog.querySelector('.reset').addEventListener('click', function () {
      if (prog.dataset.confirm !== '1') {
        prog.dataset.confirm = '1'; this.textContent = 'Tap again to clear all';
        var self = this; setTimeout(function () { prog.dataset.confirm = ''; self.textContent = 'Reset'; }, 4000);
        return;
      }
      try { localStorage.removeItem(KEY); } catch (e) {}
      location.reload();
    });
  }
  update();
})();
