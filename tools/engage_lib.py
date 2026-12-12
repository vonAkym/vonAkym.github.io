"""Shared markup for the engagement features (quick checks, "You're the engineer" scenarios, mock tests,
"Mark as done" buttons, flashcard "I know this" buttons and the sticky progress bar).

Each subject keeps its own content (CMT322: cmt322_engage.py, CST435: cst435_engage.py) and passes it in here.
The behaviour is in engage.js and the look in engage.css; both are shared."""
import html, random
E = html.escape


def shuffled(opts, ans, seed):
    """Shuffle options the same way on every build, so the right answer is not always in one spot."""
    order = list(range(len(opts)))
    random.Random(seed).shuffle(order)
    return [opts[i] for i in order], order.index(ans)


def quiz(n, items):
    """items: list of (question, [options], index of the right option, why)."""
    if not items:
        return ''
    out = [f'<h3>Quick check</h3><p class="small">Tap an answer. You get the reason straight away, and your score is saved in this browser.</p>'
           f'<div class="quiz" data-quiz="w{n}">']
    for k, (q, opts, ans, why) in enumerate(items):
        qid = f'w{n}-q{k + 1}'
        opts, ans = shuffled(opts, ans, qid)
        out.append(f'<div class="qq" data-id="{qid}" data-answer="{ans}" role="group" aria-labelledby="{qid}-t">'
                   f'<p class="qt" id="{qid}-t"><span class="qn">{k + 1}</span>{q}</p><div class="opts">')
        out.extend(f'<button type="button" class="opt" data-i="{i}">{o}</button>' for i, o in enumerate(opts))
        out.append(f'</div><p class="why" hidden>{why}</p></div>')
    out.append(f'<p class="qscore" aria-live="polite">0 of {len(items)} answered</p></div>')
    return ''.join(out)


def scenario(n, sc):
    """sc: (setup, [(prompt, [(choice, is_best, feedback)])], ending)."""
    if not sc:
        return ''
    setup, steps, ending = sc
    out = [f'<h3>You\'re the engineer</h3><div class="scen" data-scen="w{n}">'
           f'<p class="setup"><b>Scenario.</b> {setup}</p>']
    for k, (prompt, choices) in enumerate(steps):
        hid = '' if k == 0 else ' hidden'
        choices = [choices[i] for i in shuffled(list(range(len(choices))), 0, f's{n}-{k}')[0]]
        out.append(f'<div class="step" data-step="{k}"{hid}><p class="prompt"><span class="qn">{k + 1}</span>{prompt}</p><div class="opts">')
        out.extend(f'<button type="button" class="opt" data-ok="{1 if ok else 0}" data-fb="{E(fb)}">{c}</button>' for c, ok, fb in choices)
        out.append('</div><p class="fb" aria-live="polite"></p></div>')
    out.append(f'<p class="end" hidden><b>Cleared.</b> {ending}</p>'
               f'<p class="small note-own">My own practice story, built on the slide facts.</p></div>')
    return ''.join(out)


def done_button(n, label):
    return (f'<div class="done-row"><button type="button" class="done" data-week="w{n}" data-label="{E(label)}" aria-pressed="false">'
            f'<span class="box" aria-hidden="true"></span><span class="t">Mark {E(label)} as done</span></button></div>')


def progress_bar(key, unit='Weeks'):
    """key: the localStorage key for this page. unit: what a section is called ('Weeks' or 'Topics')."""
    return (f'<div class="prog" id="prog" data-key="{E(key)}" role="region" aria-label="Your progress">'
            '<div class="row"><b class="pct">0%</b><div class="bar" aria-hidden="true"><i></i></div>'
            '<button type="button" class="reset">Reset</button></div>'
            f'<p class="stats" aria-live="polite">{E(unit)} done <span data-k="weeks">0</span>'
            ' · Quick checks <span data-k="quiz">0</span>'
            ' · Scenarios <span data-k="scen">0</span>'
            ' · Mock tests <span data-k="mock">0</span>'
            ' · Flashcards known <span data-k="cards">0</span></p></div>')


def mock(n, items, label):
    """items: list of (question, [options], index of the right option, why). Answers stay hidden until Submit."""
    if not items:
        return ''
    out = [f'<h3>Mock test</h3><div class="mock" data-mock="w{n}">'
           f'<p class="small">{len(items)} exam-style questions on {label}. Pick an answer for each, then press <b>Submit</b>. Answers and reasons appear only after you submit. Your best score is saved in this browser.</p><ol class="mq">']
    for k, (q, opts, ans, why) in enumerate(items):
        name = f'm{n}-{k + 1}'
        opts, ans = shuffled(opts, ans, name)
        out.append(f'<li class="mqi" data-answer="{ans}"><fieldset><legend><span class="qn">{k + 1}</span>{q}</legend>')
        out.extend(f'<label class="mo"><input type="radio" name="{name}" value="{i}"><span>{o}</span></label>' for i, o in enumerate(opts))
        out.append(f'</fieldset><p class="why" hidden>{why}</p></li>')
    out.append('</ol><div class="mbar"><button type="button" class="msubmit">Submit</button>'
               '<button type="button" class="mretry" hidden>Try again</button>'
               '<p class="mres" aria-live="polite"></p></div></div>')
    return ''.join(out)


def flashcards(cards):
    """cards: list of (front, back). Each card gets an "I know this" button that counts on the progress bar."""
    return '<div class="cards" id="cards">' + ''.join(
        f'<div class="fc"><button class="card" type="button" aria-pressed="false"><span class="front">{q}</span><span class="back">{a}</span></button>'
        f'<button class="known" type="button" data-card="c{i + 1}" aria-pressed="false">I know this</button></div>' for i, (q, a) in enumerate(cards)) + '</div>'
