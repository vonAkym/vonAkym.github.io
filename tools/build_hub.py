#!/usr/bin/env python3
"""Hub home page v4: dark cosmic look inspired by the reference site the user pointed to
(near-black navy, violet glow, glossy orbs, wide display type, numbered sections, timeline rows).
Original copy and shapes; no assets or text taken from the reference."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # repo root (the folder that GitHub Pages serves)

def svg(path, size=20, sw=1.8):
    return (f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>')
ARROW = '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>'
DOWN = '<path d="M12 5v14"/><path d="m6 13 6 6 6-6"/>'
GH = '<path d="M9 19c-4.3 1.4-4.3-2.5-6-3m12 5v-3.5c0-1 .1-1.4-.5-2 2.8-.3 5.5-1.4 5.5-6a4.6 4.6 0 0 0-1.3-3.2 4.2 4.2 0 0 0-.1-3.2s-1.1-.3-3.5 1.3a12.3 12.3 0 0 0-6.2 0C6.5 2.8 5.4 3.1 5.4 3.1a4.2 4.2 0 0 0-.1 3.2A4.6 4.6 0 0 0 4 9.5c0 4.6 2.700 5.700 5.500 6-.6.6-.6 1.200-.5 2V21"/>'

subjects = [
 dict(n='0001', code='CMT322', title='Web Engineering and Technologies', hue='#3cc4c6', ready=True, href='cmt322/',
      text='Seven weeks told as one story: from chaotic projects to a usable design, then protocols, servers and sessions.'),
 dict(n='0002', code='CPC357', title='IoT Architecture and Smart Applications', hue='#f0b429', ready=True, href='cpc357/',
      text='Eight topics told as one story: from the IoT system map to sensors, circuits, networks, protocols, the cloud, analytics and security. With quick checks, mock tests and progress tracking.'),
 dict(n='0003', code='CST435', title='Parallel and cloud computing', hue='#ff7a6e', ready=True, href='cst435/',
      text='Eleven topics told as one story: from why one core stalled to threads, MPI, GPUs, OpenMP and the virtual machines under the cloud. With quick checks, mock tests and progress tracking.'),
 dict(n='0004', code='CAT402', title='Professional and Technopreneurship Development', hue='#8da2ff', ready=True, href='cat402/',
      text='Eight topics told as one story: from the course map to running, selling and marketing an e-business, then future tech, building a tech company and ethics. With quick checks, mock tests and progress tracking.'),
 dict(n='0005', code='CAT405', title='Final year project', hue='#e08ada', ready=True, href='cat405/',
      text='Six topics told as one story: the MyMakanRoute project, from the idea and the data to hidden gems, the route planner, the proof and the app.'),
 dict(n='0006', code='CMT323', title='Information System Theory and Management', hue='#7fd6a0', ready=True, href='cmt323/',
      text='Three weeks told as one story: from why firms buy IT to how it wins them an edge.'),
 dict(n='0007', code='CSE341', title='Software Architecture and Design', hue='#b6e35a', ready=True, href='cse341/',
      text='Six topics, one per lecture, told as one story: from what architecture is to how views and styles describe it. Plus a supplement of example views.'),
 dict(n='0008', code='CSE342', title='Dependable Software Systems Engineering', hue='#ff8f3c', ready=True, href='cse342/',
      text='Three topics told as one story: from the four ways to deal with faults to Byzantine agreement and the redundancy that keeps systems running. With quick checks, mock tests and progress tracking.'),
 dict(n='0009', code='CSE441', title='Software Processes and Quality Assurance', hue='#5ab8ff', ready=True, href='cse441/',
      text='Topic 5 (Weeks 9 and 10) in five parts, told as one story: from judging a process model to improving it, managing quality and measuring maturity with CMMI and SPICE. With quick checks, mock tests and progress tracking.'),
]
def card(s):
    state = '<span class="state on"><i></i>Ready</span>' if s['ready'] else '<span class="state"><i></i>Coming soon</span>'
    art = (f'<div class="art" style="--h:{s["hue"]}"><img class="ico" src="assets/subjects/{s["code"].lower()}.svg" width="512" height="512" alt="" loading="lazy" decoding="async"></div>')
    body = (f'<div class="row"><span class="num" data-scramble>{s["n"]}</span>{state}</div>{art}'
            f'<h3>{s["title"]}</h3><p>{s["text"]}</p>')
    if s['ready']:
        return f'<li data-loop><a class="proj ready" href="{s["href"]}">{body}<span class="more">Open notes {svg(ARROW, 18, 2.2)}</span></a></li>'
    return f'<li data-loop><div class="proj soon">{body}</div></li>'
# Semester groups, in the order the owner's folders are laid out (owner's request, 16 Dec 2026):
# the IMAN folder's subjects are Year 3 Semester 1 (Software Engineering), the rest are Year 4 Semester 1.
# The DARWISH folder's subjects are Year 4 Semester 1, Software Engineering.
SEM = {'CMT323': 'y3s1-se', 'CSE341': 'y3s1-se', 'CSE342': 'y3s1-se', 'CSE441': 'y4s1-se'}
groups = [('y4s1', 'Y4S1', 'Year 4, Semester 1'),
          ('y4s1-se', 'Y4S1 (SE)', 'Year 4, Semester 1 · Software Engineering'),
          ('y3s1-se', 'Y3S1 (SE)', 'Year 3, Semester 1 · Software Engineering')]
def group_html(gid, label, long):
    items = [s for s in subjects if SEM.get(s['code'], 'y4s1') == gid]
    if not items:
        return ''
    n = len(items)
    return (f'<div class="sem" id="sem-{gid}" data-sem="{gid}" role="tabpanel" aria-labelledby="tab-{gid}"><h3 class="semh"><span class="semt">{label}</span>'
            f'<span class="semd">{long} · {n} subject{"s" if n != 1 else ""}</span></h3>'
            f'<ul class="projects">{"".join(card(s) for s in items)}</ul></div>')
cards = ''.join(group_html(*g) for g in groups)
# Semester tabs (owner's request, 16 Dec 2026): tapping a semester shows only that semester's cards and topic lists.
# Without JavaScript every group stays visible and the tabs work as jump links.
sem_nav = ''.join(f'<a role="tab" id="tab-{g}" href="#sem-{g}" data-sem="{g}" aria-controls="sem-{g}" aria-selected="false">{l}'
                  f'<span class="semn">{sum(1 for s in subjects if SEM.get(s["code"], "y4s1") == g)}</span></a>'
                  for g, l, _ in groups if any(SEM.get(s['code'], 'y4s1') == g for s in subjects))

weeks = [('01', 'Why Web Engineering exists', 'Chaos meets discipline'), ('02', 'Requirements Engineering', 'Agree on the right thing'),
         ('03', 'Managing Risks', 'Find what could go wrong'), ('04', 'Modelling Web Applications', 'Replace words with pictures'),
         ('05', 'Web Application Design', 'Make it usable'), ('09', 'Technologies for Web Applications I', 'Protocols, HTTP and markup'),
         ('10', 'Technologies for Web Applications II', 'Server side, MVC and sessions')]
topics = [('01', 'Parallel and distributed computing', 'Why one core stalled'), ('02', 'Cloud computing', 'Rent computing like electricity'),
          ('03', 'Parallel architecture', 'What is inside a parallel machine'), ('04', 'Parallel software', 'The burden moves to the programmer'),
          ('05', 'Communication', 'How processes talk'), ('06', 'Shared memory model', 'Threads share one memory'),
          ('07', 'Pthreads', 'Real thread code, kept correct'), ('08', 'MPI in depth', 'Messages across a cluster'),
          ('09', 'GPU and GPGPU', 'Thousands of small cores'), ('10', 'OpenMP', 'Parallelise with a pragma'),
          ('11', 'Virtualization, Docker and Kubernetes', 'Sharing the machines')]
rows2 = ''.join(f'<li><a href="cst435/#week-{int(n)}"><span class="wn">Topic {n}</span><span class="wt">{t}</span><span class="wd">{d}</span>'
                f'<span class="wa">{svg(ARROW, 20, 2)}</span></a></li>' for n, t, d in topics)
weeks3 = [('01', 'Information systems in global business', 'Technology alone does not pay'),
          ('02', 'Global e-business and collaboration', 'Link the firm and its people'),
          ('03', 'Information systems, organizations and strategy', 'From systems to strategy')]
rows3 = ''.join(f'<li><a href="cmt323/#week-{int(n)}"><span class="wn">Week {n}</span><span class="wt">{t}</span><span class="wd">{d}</span>'
                f'<span class="wa">{svg(ARROW, 20, 2)}</span></a></li>' for n, t, d in weeks3)
topics5 = [('01', 'What is software architecture?', 'Structures and views'), ('02', 'Why it matters, how to document it', 'Quality and the 4+1 views'),
           ('03', 'Architectural styles', 'Reusable shapes of systems'), ('04', 'Module views and four styles', 'Decomposition, uses, generalization, layered'),
           ('05', 'Aspects and data model', 'The last two module styles'),
           ('06', 'Runtime and allocation styles', 'Behaviour, hardware and teams'),
           ('07', 'Design fundamentals', 'From architecture to classes'), ('08', 'More design principles', 'Decompose, separate, SOLID'),
           ('09', 'Other design issues', 'Concurrency, events, errors, data'), ('10', 'Quality and evaluation', 'Reviews, analysis, prototypes'),
           ('11', 'Humanising interfaces', 'Social cues, culture, care'), ('12', 'Design measures', 'Function points and complexity'),
           ('13', 'Static notations', 'Class, component, CRC, ERD'), ('14', 'Dynamic notations', 'Activity, sequence, DFD, decisions')]
rows5 = ''.join(f'<li><a href="cse341/#week-{int(n)}"><span class="wn">Topic {n}</span><span class="wt">{t}</span><span class="wd">{d}</span>'
                f'<span class="wa">{svg(ARROW, 20, 2)}</span></a></li>' for n, t, d in topics5)
topics6 = [('01', 'Course overview', 'Coursework and the map'), ('02', 'The Augmented Marketer', 'Stay valuable with GenAI'),
           ('03', 'Operating your e-business', 'Strategy, tactics, operations'), ('04', 'Selling on the web', 'Revenue models and channels'),
           ('05', 'Marketing on the web', 'Get found and get trusted'), ('06', 'Digital transformation', 'What comes after the smartphone'),
           ('07', 'Building a tech company', 'Costs, pricing, readiness, funding'), ('08', 'Ethics in tech start-ups', 'Build it responsibly')]
rows6 = ''.join(f'<li><a href="cat402/#week-{int(n)}"><span class="wn">Topic {n}</span><span class="wt">{t}</span><span class="wd">{d}</span>'
                f'<span class="wa">{svg(ARROW, 20, 2)}</span></a></li>' for n, t, d in topics6)
topics7 = [('01', 'The IoT system', 'Features, ecosystem, enablers'), ('02', 'Sensors and actuators', 'Sense and act'),
           ('03', 'Circuit and embedded systems', 'Power and a brain'), ('04', 'IoT networks', 'From RFID to LoRaWAN and NB-IoT'),
           ('05', 'IoT protocols', '6LoWPAN, CoAP and MQTT'), ('06', 'Cloud technology', 'Service models, pipeline, sizing'),
           ('07', 'Data and analytics', 'Clean it, store it, learn from it'),
           ('08', 'Security, trust and privacy', 'Attacks, crypto, trust and PDPA')]
topics8 = [('01', 'The idea and the plan', 'Modules, phases, way of working'), ('02', 'The data', 'OSM, sample places, database, road graph'),
           ('03', 'Hidden gems and search', 'The rule, filters and ranking'), ('04', 'The route planner', 'Dijkstra and Ant Colony Optimisation'),
           ('05', 'The proof', 'Feasibility results and honest limits'), ('06', 'The application', 'API, web app, security and tests')]
rows8 = ''.join(f'<li><a href="cat405/#week-{int(n)}"><span class="wn">Topic {n}</span><span class="wt">{t}</span><span class="wd">{d}</span>'
                f'<span class="wa">{svg(ARROW, 20, 2)}</span></a></li>' for n, t, d in topics8)
topics9 = [('01', 'Dealing with faults', 'Avoid, eliminate, tolerate, forecast'), ('02', 'Byzantine faults', 'When a part lies two ways'),
           ('03', 'Degradation faults and software', 'Redundancy that keeps service')]
rows9 = ''.join(f'<li><a href="cse342/#week-{int(n)}"><span class="wn">Topic {n}</span><span class="wt">{t}</span><span class="wd">{d}</span>'
                f'<span class="wa">{svg(ARROW, 20, 2)}</span></a></li>' for n, t, d in topics9)
parts10 = [('01', 'Week 9', 'Quality of processes and models', 'SIQ: syntactic, semantic, pragmatic'),
           ('02', 'Week 9', 'Guidelines for good process models', 'Guidelines of modelling and 7PMG'),
           ('03', 'Week 9', 'Software process improvement', 'Goals, culture, cycle, Manifesto'),
           ('04', 'Week 10', 'Quality management', 'PDCA, QA, certification, TQM'),
           ('05', 'Week 10', 'Maturity models, CMMI and SPICE', 'SCAMPI A, B, C and SPICE')]
rows10 = ''.join(f'<li><a href="cse441/#week-{int(n)}"><span class="wn">{w} · Part {n}</span><span class="wt">{t}</span><span class="wd">{d}</span>'
                 f'<span class="wa">{svg(ARROW, 20, 2)}</span></a></li>' for n, w, t, d in parts10)
rows7 = ''.join(f'<li><a href="cpc357/#week-{int(n)}"><span class="wn">Topic {n}</span><span class="wt">{t}</span><span class="wd">{d}</span>'
                f'<span class="wa">{svg(ARROW, 20, 2)}</span></a></li>' for n, t, d in topics7)
rows = ''.join(f'<li><a href="cmt322/#week-{w[3] if len(w) > 3 else int(w[0])}"><span class="wn">Week {w[0]}</span><span class="wt">{w[1]}</span><span class="wd">{w[2]}</span>'
               f'<span class="wa">{svg(ARROW, 20, 2)}</span></a></li>' for w in weeks)

pillars = [('0001', 'Problem', 'Every topic starts with something that hurts: a failure, a gap, a question nobody could answer.', 'sphere'),
           ('0002', 'Fix', 'A concept arrives to solve it. You learn the idea together with the reason it exists.', 'pill'),
           ('0003', 'New problem', 'Every fix leaves a limit. That limit is the doorway to the next week.', 'ring'),
           ('0004', 'Boss fight', 'Test-style questions with model answers lock the chain in place.', 'sphere2')]
pill_html = ''.join(
    f'<li data-loop><span class="num" data-scramble>{n}</span><span class="shape {k}" aria-hidden="true"></span><h3>{t}</h3><p>{d}</p></li>'
    for n, t, d, k in pillars)

CSS = '''
/* Look: dark cosmic. Near-black navy, off-white lavender text, one violet accent, glossy orbs,
   wide display type, numbered sections. Single dark theme by choice. */
:root {
  color-scheme: dark;
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1); --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1); --h: #9777EE; --bg: #060510; --bg2: #0D0B20; --ink: #F5F1FE; --muted: #ADA8C4; --violet: #9777EE; --violet-soft: #B7A2F5;
  --line: rgba(245, 241, 254, .16); --card: rgba(255, 255, 255, .035);
  --display: "Unbounded", "Arial Black", system-ui, sans-serif;
  --body: "Figtree", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; background: var(--bg); overflow-x: clip; -webkit-tap-highlight-color: transparent; }
a, button { touch-action: manipulation; }
body { margin: 0; color: var(--ink); font: 400 1.05rem/1.6 var(--body); background: var(--bg); overflow-x: hidden; }
.stars.a { position: fixed; top: 0; left: 0; right: 0; height: calc(100% + 600px); z-index: -1; opacity: .7; pointer-events: none;
  background-image:
   radial-gradient(1.2px 1.2px at 8% 14%, #fff 50%, transparent 52%), radial-gradient(1px 1px at 22% 62%, #cfc6ff 50%, transparent 52%),
   radial-gradient(1.4px 1.4px at 37% 33%, #fff 50%, transparent 52%), radial-gradient(1px 1px at 51% 81%, #fff 50%, transparent 52%),
   radial-gradient(1.2px 1.2px at 66% 22%, #cfc6ff 50%, transparent 52%), radial-gradient(1px 1px at 79% 57%, #fff 50%, transparent 52%),
   radial-gradient(1.4px 1.4px at 91% 12%, #fff 50%, transparent 52%), radial-gradient(1px 1px at 94% 88%, #cfc6ff 50%, transparent 52%),
   radial-gradient(1px 1px at 14% 92%, #fff 50%, transparent 52%), radial-gradient(1.2px 1.2px at 58% 6%, #fff 50%, transparent 52%);
  background-size: 640px 640px; }
a { color: inherit; }
:focus-visible { outline: 3px solid var(--violet-soft); outline-offset: 4px; border-radius: 10px; }
.wrap { max-width: 1240px; margin-inline: auto; padding-left: max(24px, env(safe-area-inset-left, 0px)); padding-right: max(24px, env(safe-area-inset-right, 0px)); }
.ic { flex: none; }

/* top bar */
.bar { position: fixed; z-index: 20; inset: 0 0 auto 0; padding-top: env(safe-area-inset-top, 0px); backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); background: linear-gradient(180deg, rgba(6,5,16,.85), rgba(6,5,16,.35)); }
.bar .wrap { display: flex; align-items: center; justify-content: space-between; min-height: 68px; }
.logo { font: 500 1.3rem var(--display); text-decoration: none; letter-spacing: -.02em; }
.logo { display: inline-flex; align-items: center; gap: 10px; min-height: 44px; }
.logo img { display: block; border-radius: 11px; }
@media (max-width: 480px) { .logo span { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; } }
.logo b { color: var(--violet); font-weight: 500; }
.bar nav { display: flex; align-items: center; gap: 8px; }
.bar nav a { display: inline-flex; align-items: center; justify-content: center; min-height: 44px; min-width: 44px; padding: 0 14px; border-radius: 999px; text-decoration: none; font-size: .95rem; color: var(--muted); transition: color .2s, background-color .2s, scale .12s var(--ease-out); }
.bar nav a.icon { border: 1px solid var(--line); padding: 0; }

/* orbs and shapes */
.orb { position: relative; display: block; width: var(--s, 320px); aspect-ratio: 1; border-radius: 50%;
  background: radial-gradient(circle at 31% 25%, rgba(255,255,255,.95) 0, rgba(255,255,255,0) 13%),
              radial-gradient(circle at 50% 50%, color-mix(in srgb, var(--h) 55%, #fff) 0, var(--h) 36%, color-mix(in srgb, var(--h) 32%, #000) 72%, #04030c 100%);
  box-shadow: 0 0 110px -10px color-mix(in srgb, var(--h) 65%, transparent), inset -22px -30px 60px rgba(0,0,0,.6), inset 12px 12px 34px rgba(255,255,255,.2); }
.orb::after { content: ""; position: absolute; inset: 0; border-radius: 50%; mix-blend-mode: screen; filter: blur(7px);
  background: conic-gradient(from 205deg, transparent 0 18%, rgba(255,255,255,.4) 27%, transparent 38% 62%, color-mix(in srgb, var(--h) 60%, #fff) 72%, transparent 82%); }
.orb.big { --s: min(78vw, 440px); animation: float 9s ease-in-out infinite; }
.orb.sm { --s: 104px; animation: float 7s ease-in-out infinite; }
.halo { position: relative; display: grid; place-items: center; }
.halo::before { content: ""; position: absolute; width: 150%; height: 40%; border: 1.5px solid rgba(151,119,238,.5); border-radius: 50%; transform: rotate(-18deg); box-shadow: 0 0 40px rgba(151,119,238,.25); }
@keyframes float { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-14px); } }

/* hero */
.hero { position: relative; padding: 130px 0 70px; overflow-x: clip; }
.hero::before { content: ""; position: absolute; inset: -10% -10% auto 30%; height: 90%; z-index: -1; background: radial-gradient(50% 50% at 60% 40%, rgba(120,80,230,.35), transparent 70%); }
.hero .wrap { display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr); align-items: center; gap: 24px; }
.eyebrow { margin: 0 0 20px; font-size: .78rem; letter-spacing: .16em; text-transform: uppercase; color: var(--violet-soft); }
h1 { margin: 0; font: 400 clamp(2.3rem, 6.4vw, 5.2rem)/1.04 var(--display); letter-spacing: -.035em; text-wrap: balance; }
h1 em { font-style: normal; color: var(--violet); }
.lead { max-width: 46ch; margin: 24px 0 32px; font-size: 1.2rem; color: var(--muted); }
.btns { display: flex; flex-wrap: wrap; gap: 12px; }
.btn { display: inline-flex; align-items: center; gap: 10px; min-height: 48px; padding: 0 22px; border: 1px solid var(--ink); border-radius: 999px; text-decoration: none; font-weight: 700; font-size: .85rem; letter-spacing: .1em; text-transform: uppercase; cursor: pointer; transition: background-color .2s, color .2s, border-color .2s, scale .12s var(--ease-out); }
.btn.solid { background: var(--violet); border-color: var(--violet); color: #0A0716; }
.scroll { display: inline-flex; align-items: center; gap: 10px; margin-top: 52px; color: var(--muted); font-size: .85rem; letter-spacing: .12em; text-transform: uppercase; }
.scroll .ic { animation: bob 2.4s ease-in-out infinite; }
@keyframes bob { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(5px); } }
.stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 0; margin-top: 70px; border-top: 1px solid var(--line); }
.stats div { padding: 20px 0 0; }
.stats b { display: block; font: 400 clamp(1.8rem, 4vw, 3rem)/1 var(--display); letter-spacing: -.03em; }
.stats span { color: var(--muted); font-size: .9rem; }

/* sections */
section.s { padding: 90px 0 30px; }
.kicker { display: flex; align-items: center; gap: 16px; margin: 0 0 26px; font-size: .78rem; letter-spacing: .16em; text-transform: uppercase; color: var(--violet-soft); }
.kicker::after { content: ""; flex: 1; height: 1px; background: var(--line); }
h2 { margin: 0 0 14px; font: 400 clamp(1.9rem, 4.6vw, 3.6rem)/1.08 var(--display); letter-spacing: -.03em; text-wrap: balance; }
.sub { max-width: 54ch; margin: 0 0 44px; color: var(--muted); }
.num { font: 500 .8rem var(--display); letter-spacing: .08em; color: var(--violet-soft); }

/* method */
.pillars { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(4, 1fr); gap: 22px; }
.pillars li { position: relative; padding: 22px 20px 26px; border: 1px solid var(--line); border-radius: 22px; background: var(--card); }
.pillars h3 { margin: 22px 0 8px; font: 400 1.35rem/1.15 var(--display); letter-spacing: -.02em; }
.pillars p { margin: 0; color: var(--muted); font-size: .98rem; }
.shape { display: block; height: 96px; margin-top: 18px; position: relative; }
.shape::before { content: ""; position: absolute; left: 0; top: 50%; transform: translateY(-50%); border-radius: 50%; width: 84px; height: 84px; --h: var(--violet);
  background: radial-gradient(circle at 31% 25%, rgba(255,255,255,.9) 0, rgba(255,255,255,0) 14%), radial-gradient(circle, color-mix(in srgb, var(--h) 55%, #fff) 0, var(--h) 38%, #1c1048 80%, #05040f 100%);
  box-shadow: 0 0 50px -6px rgba(151,119,238,.7), inset -10px -14px 26px rgba(0,0,0,.55); }
.shape.pill::before { width: 46px; height: 92px; border-radius: 999px; transform: translateY(-50%) rotate(24deg); left: 18px; }
.shape.ring::before { background: transparent; border: 14px solid var(--violet); box-shadow: 0 0 40px -4px rgba(151,119,238,.7), inset 0 0 20px rgba(151,119,238,.6); }
.shape.sphere2::before { --h: #3cc4c6; box-shadow: 0 0 50px -6px rgba(60,196,198,.7), inset -10px -14px 26px rgba(0,0,0,.55); }

/* subjects */
.projects { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
.proj { display: flex; flex-direction: column; height: 100%; gap: 12px; padding: 18px; border: 1px solid var(--line); border-radius: 26px; background: var(--card); text-decoration: none; transition: border-color .2s, transform .15s var(--ease-out), translate .2s var(--ease-out), background-color .2s, scale .12s var(--ease-out); }
.proj.ready { cursor: pointer; border-color: rgba(151,119,238,.55); }
.proj.soon { border-style: dashed; cursor: not-allowed; }
.proj .row { display: flex; align-items: center; justify-content: space-between; }
.state { display: inline-flex; align-items: center; gap: 8px; font-size: .78rem; letter-spacing: .1em; text-transform: uppercase; color: var(--muted); }
.state i { width: 8px; height: 8px; border-radius: 50%; background: #6D6890; }
.state.on { color: #CBB9FA; } .state.on i { background: #7CF2B6; box-shadow: 0 0 10px #7CF2B6; }
.art { position: relative; display: grid; place-items: center; aspect-ratio: 16/10; overflow: hidden; border-radius: 18px;
  background: radial-gradient(80% 90% at 68% 30%, color-mix(in srgb, var(--h) 30%, #0b0a1e), #07061a 72%); }
.art .ico { position: absolute; left: 50%; top: 50%; translate: -50% -50%; display: block; height: 94%; width: auto; aspect-ratio: 1; max-width: 100%; }
.proj.soon .art .ico { filter: grayscale(.45) brightness(.85); }
.art .tag { position: absolute; left: 14px; bottom: 12px; font: 500 .72rem var(--display); letter-spacing: .1em; color: rgba(245,241,254,.85); }
.proj h3 { margin: 6px 0 0; font: 400 1.25rem/1.2 var(--display); letter-spacing: -.02em; }
.proj p { margin: 0; color: var(--muted); font-size: .98rem; }
.more { display: inline-flex; align-items: center; gap: 8px; margin-top: auto; padding-top: 6px; font-weight: 700; font-size: .82rem; letter-spacing: .1em; text-transform: uppercase; color: var(--violet-soft); }

/* semester groups */
.semnav { display: flex; flex-wrap: wrap; gap: 10px; margin: -20px 0 40px; }
.semnav a { display: inline-flex; align-items: center; gap: 10px; min-height: 44px; padding: 0 18px; border: 1px solid var(--line); border-radius: 999px; color: var(--ink); text-decoration: none; font: 500 .8rem var(--display); letter-spacing: .06em; transition: border-color .2s, background-color .2s; }
.sem { scroll-margin-top: 90px; }
.sem + .sem { margin-top: 64px; }
.semn { display: inline-grid; place-items: center; min-width: 24px; height: 24px; padding: 0 6px; border-radius: 999px; background: rgba(245,241,254,.1); font: 500 .72rem var(--display); color: var(--muted); }
.semnav a[aria-selected="true"] { background: var(--violet); border-color: var(--violet); color: #0b0820; }
.semnav a[aria-selected="true"] .semn { background: rgba(11,8,32,.22); color: #0b0820; }
.tabs-on .sem + .sem { margin-top: 0; }
.tabs-on [data-sem][hidden] { display: none !important; }
.semh { display: flex; flex-wrap: wrap; align-items: baseline; gap: 6px 16px; margin: 0 0 24px; padding-bottom: 14px; border-bottom: 1px solid var(--line); font-weight: 400; }
.semt { font: 400 clamp(1.3rem, 3vw, 1.9rem)/1.1 var(--display); letter-spacing: -.02em; color: var(--violet-soft); }
.semd { color: var(--muted); font-size: .92rem; }
@media (hover: hover) and (pointer: fine) { .semnav a:not([aria-selected="true"]):hover { border-color: var(--violet); background: rgba(151,119,238,.09); } }

/* weeks timeline */
.weeks { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--line); }
.weeks a { display: grid; grid-template-columns: 110px minmax(0, 1.4fr) minmax(0, 1fr) 44px; align-items: center; gap: 16px; min-height: 76px; padding: 14px 8px; border-bottom: 1px solid var(--line); text-decoration: none; transition: background-color .2s, scale .12s var(--ease-out); }
.wn { font: 500 .8rem var(--display); letter-spacing: .08em; color: var(--violet-soft); }
.wt { font: 400 clamp(1.05rem, 2.2vw, 1.6rem)/1.2 var(--display); letter-spacing: -.02em; }
.wd { color: var(--muted); }
.wa { display: grid; place-items: center; width: 40px; height: 40px; border: 1px solid var(--line); border-radius: 50%; }

/* closing */
.end { padding: 100px 0 40px; text-align: center; }
.end h2 { margin-inline: auto; max-width: 16ch; }
.end .btns { justify-content: center; }
.foot { padding: 40px 0 56px; margin-top: 60px; border-top: 1px solid var(--line); color: var(--muted); font-size: .92rem; }
.foot .wrap { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 12px; }
.foot a { color: var(--violet-soft); }


/* ---- motion ---- */
.stars.b { position: fixed; top: 0; left: 0; right: 0; height: calc(100% + 600px); z-index: -1; pointer-events: none; background-size: 520px 520px; animation: twinkle 4.5s ease-in-out infinite alternate;
  background-image: radial-gradient(1.6px 1.6px at 18% 40%, #fff 50%, transparent 52%), radial-gradient(1.4px 1.4px at 44% 12%, #cfc6ff 50%, transparent 52%),
    radial-gradient(1.8px 1.8px at 73% 70%, #fff 50%, transparent 52%), radial-gradient(1.4px 1.4px at 88% 36%, #cfc6ff 50%, transparent 52%), radial-gradient(1.6px 1.6px at 30% 84%, #fff 50%, transparent 52%); }
@keyframes twinkle { from { opacity: .12; } to { opacity: .95; } }
.hero::before { animation: drift 14s ease-in-out infinite; }
@keyframes drift { 0%, 100% { transform: translate(0, 0) scale(1); } 50% { transform: translate(-40px, 30px) scale(1.12); } }
.cursor-glow { position: fixed; z-index: -1; top: 0; left: 0; width: 400px; height: 400px; border-radius: 50%; pointer-events: none; opacity: 0; transition: opacity .4s;
  background: radial-gradient(circle, rgba(151,119,238,.2), transparent 65%); }

/* satellites orbiting the hero orb */
.orbit { position: absolute; left: -25%; top: 30%; width: 150%; height: 40%; transform: rotate(-18deg); pointer-events: none; }
.sx, .sy { position: absolute; inset: 0; }
.sx { animation: ox 7s ease-in-out infinite alternate; }
.sy { animation: oy 7s ease-in-out infinite alternate; animation-delay: -3.5s; }
.orbit.two .sx { animation-duration: 11s; animation-delay: -4s; }
.orbit.two .sy { animation-duration: 11s; animation-delay: -9.5s; }
.dot { position: absolute; left: 50%; top: 50%; width: 16px; height: 16px; margin: -8px; border-radius: 50%;
  background: radial-gradient(circle at 30% 28%, #fff, #cbb8ff 40%, #6d4bd8); box-shadow: 0 0 22px 4px rgba(151,119,238,.8); }
.orbit.two .dot { width: 10px; height: 10px; margin: -5px; background: radial-gradient(circle at 30% 28%, #fff, #8ff0e6 40%, #1a9fa6); box-shadow: 0 0 18px 3px rgba(60,196,198,.8); }
@keyframes ox { from { transform: translateX(-50%); } to { transform: translateX(50%); } }
@keyframes oy { from { transform: translateY(-50%); } to { transform: translateY(50%); } }

/* hero entrance and headline shimmer */
@keyframes up { from { transform: translateY(22px); opacity: .2; } to { transform: none; opacity: 1; } }
.hero .eyebrow { animation: up .6s var(--ease-out) 0s both; }
.hero h1 { animation: up .6s var(--ease-out) .07s both; }
.hero .lead { animation: up .6s var(--ease-out) .14s both; }
.hero .btns { animation: up .6s var(--ease-out) .21s both; }
@supports ((-webkit-background-clip: text) or (background-clip: text)) {
  h1 em { background: linear-gradient(100deg, #7d56e8 0%, #c9b6ff 30%, #ffffff 50%, #c9b6ff 70%, #7d56e8 100%); background-size: 250% 100%; background-position: 0% 0;
    -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent; animation: shine 2.4s var(--ease-in-out) .7s 1 both; }
}
@keyframes shine { from { background-position: 100% 0; } to { background-position: 0% 0; } }


/* method shapes and card orbs */
.shape.sphere::before, .shape.sphere2::before { animation: sbob 5s ease-in-out infinite; }
.shape.pill::before { animation: wob 6s ease-in-out infinite; }
.shape.ring::before { animation: ringp 4.5s ease-in-out infinite; }
@keyframes sbob { 0%, 100% { transform: translateY(-50%); } 50% { transform: translateY(calc(-50% - 10px)); } }
@keyframes wob { 0%, 100% { transform: translateY(-50%) rotate(24deg); } 50% { transform: translateY(-50%) rotate(-14deg); } }
@keyframes ringp { 0%, 100% { transform: translateY(-50%) scale(1); } 50% { transform: translateY(-50%) scale(1.12); } }
.projects li:nth-child(2) .orb { animation-delay: -1.5s; } .projects li:nth-child(3) .orb { animation-delay: -3s; }
.projects li:nth-child(4) .orb { animation-delay: -4.5s; } .projects li:nth-child(5) .orb { animation-delay: -6s; }
.wa { transition: transform .2s var(--ease-out), background-color .2s, border-color .2s; }
.wt, .wn { transition: translate .2s var(--ease-out); }

/* loops stop while off-screen */
[data-loop].off .orb, [data-loop].off .sx, [data-loop].off .sy, [data-loop].off .shape::before { animation-play-state: paused; }
/* user switch: stop all motion */
html[data-motion="off"] *, html[data-motion="off"] *::before, html[data-motion="off"] *::after { animation: none !important; }
html[data-motion="off"] .cursor-glow { display: none; }
.bar nav button.icon { display: inline-grid; place-items: center; width: 44px; height: 44px; padding: 0; border: 1px solid var(--line); border-radius: 50%; background: transparent; color: var(--muted); cursor: pointer; transition: color .2s, background-color .2s; }
.motion-btn .play { display: none; } .motion-btn[aria-pressed="true"] .play { display: block; } .motion-btn[aria-pressed="true"] .pause { display: none; }
.btn:active, .proj.ready:active, .weeks a:active, .bar nav a:active { scale: .97; }
@media (hover: hover) and (pointer: fine) {
  .bar nav a:hover, .bar nav button.icon:hover { color: var(--ink); background: rgba(255,255,255,.07); }
  .btn:hover { background: var(--ink); color: var(--bg); }
  .btn.solid:hover { background: var(--violet-soft); border-color: var(--violet-soft); }
  .proj.ready:hover { translate: 0 -4px; background: rgba(151,119,238,.09); border-color: var(--violet); }
  .weeks a:hover { background: rgba(151,119,238,.09); }
  .weeks a:hover .wt, .weeks a:hover .wn { translate: 10px 0; }
  .weeks a:hover .wa { background: var(--violet); border-color: var(--violet); color: #0A0716; transform: translateX(6px); }
}
/* long or unbreakable text must wrap, never push the page wider */
.proj h3, .proj p, .wt, .wd, .pillars h3, .pillars p { overflow-wrap: anywhere; }
.weeks a > * { min-width: 0; }
.stats b { font-variant-numeric: tabular-nums; }

/* rise in as they scroll into view; they start faded, never invisible */
@keyframes rise { from { opacity: .25; transform: translateY(46px); } to { opacity: 1; transform: none; } }
@supports (animation-timeline: view()) {
  .pillars li, .projects li, .weeks li, section.s h2, section.s .sub, .end h2, .stats > div { animation: rise linear both; animation-timeline: view(); animation-range: entry 0% entry 45%; }
}

@media (max-width: 1000px) {
  .pillars { grid-template-columns: repeat(2, 1fr); }
  .projects { grid-template-columns: repeat(2, 1fr); }
}
@media (max-width: 820px) {
  .hero { padding-top: 104px; }
  .hero .wrap { grid-template-columns: 1fr; }
  .halo { order: -1; margin-bottom: 20px; }
  .weeks a { grid-template-columns: 82px minmax(0, 1fr) 40px; }
  .wd { display: none; }
}
@media (max-width: 620px) {
  .wrap { padding-left: max(18px, env(safe-area-inset-left, 0px)); padding-right: max(18px, env(safe-area-inset-right, 0px)); }
  .pillars, .projects { grid-template-columns: 1fr; }
  .stats { margin-top: 44px; }
}
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } *, *::before, *::after { animation: none !important; } .proj, .btn, .weeks a, .bar nav a { scale: none !important; } .proj.ready, .proj.ready:hover { transform: none !important; translate: none !important; } .weeks a:hover .wt, .weeks a:hover .wn { translate: none; } .weeks a:hover .wa { transform: none; } .cursor-glow, .bar nav button.motion-btn { display: none; } }
'''

JS = '''
(function () {
  /* semester tabs: show only the chosen semester's cards and topic lists */
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.semnav [role="tab"]'));
  if (!tabs.length) return;
  document.documentElement.classList.add('tabs-on');
  var KEY = 'storymode-hub-sem';
  function show(id, focus) {
    tabs.forEach(function (t) {
      var on = t.getAttribute('data-sem') === id;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
      if (on && focus) t.focus();
    });
    document.querySelectorAll('main [data-sem]:not([role="tab"])').forEach(function (el) {
      el.hidden = el.getAttribute('data-sem') !== id;
    });
    try { localStorage.setItem(KEY, id); } catch (e) {}
  }
  var ids = tabs.map(function (t) { return t.getAttribute('data-sem'); });
  var start = ids[0];
  var m = location.hash.match(/^#sem-(.+)$/);
  try { var saved = localStorage.getItem(KEY); if (ids.indexOf(saved) >= 0) start = saved; } catch (e) {}
  if (m && ids.indexOf(m[1]) >= 0) start = m[1];
  show(start, false);
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function (e) { e.preventDefault(); show(t.getAttribute('data-sem'), false); });
    t.addEventListener('keydown', function (e) {
      var k = e.key, j = -1;
      if (k === 'ArrowRight') j = (i + 1) % tabs.length;
      else if (k === 'ArrowLeft') j = (i - 1 + tabs.length) % tabs.length;
      else if (k === 'Home') j = 0;
      else if (k === 'End') j = tabs.length - 1;
      if (j >= 0) { e.preventDefault(); show(tabs[j].getAttribute('data-sem'), true); }
    });
  });
})();
(function () {
  var root = document.documentElement;
  try {
    var btn = document.querySelector('.motion-btn');
    function setOff(off) {
      if (off) { root.setAttribute('data-motion', 'off'); } else { root.removeAttribute('data-motion'); }
      if (off) { var o = document.querySelector('.orb.big'); if (o) { o.style.translate = ''; } var c = document.querySelector('.proj.ready'); if (c) { c.style.transform = ''; } }
      if (btn) { btn.setAttribute('aria-pressed', off ? 'true' : 'false'); btn.setAttribute('aria-label', off ? 'Play animations' : 'Pause animations'); }
    }
    var saved = null; try { saved = localStorage.getItem('hub-motion'); } catch (e) {}
    if (saved === 'off') { setOff(true); }
    if (btn) { btn.addEventListener('click', function () { var off = root.getAttribute('data-motion') !== 'off'; setOff(off); try { localStorage.setItem('hub-motion', off ? 'off' : 'on'); } catch (e) {} }); }
  } catch (e) {}
  try {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { return; }
    var chars = '0123456789#%&';
    [].forEach.call(document.querySelectorAll('[data-scramble]'), function (el) {
      var final = el.textContent, t0 = null, dur = 700;
      function step(t) {
        if (t0 === null) { t0 = t; }
        var p = Math.min(1, (t - t0) / dur), out = '';
        for (var i = 0; i < final.length; i++) { out += (i < Math.floor(p * final.length)) ? final[i] : chars[Math.floor(Math.random() * chars.length)]; }
        el.textContent = out;
        if (p < 1) { requestAnimationFrame(step); } else { el.textContent = final; }
      }
      requestAnimationFrame(step);
    });
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) { en.target.classList.toggle('off', !en.isIntersecting); });
      }, { rootMargin: '120px' });
      [].forEach.call(document.querySelectorAll('[data-loop]'), function (el) { io.observe(el); });
    }
    var a = document.querySelector('.stars.a'), b = document.querySelector('.stars.b'), ticking = false;
    window.addEventListener('scroll', function () {
      if (ticking) { return; }
      ticking = true;
      requestAnimationFrame(function () {
        var y = window.scrollY;
        if (root.getAttribute('data-motion') !== 'off') {
          a.style.transform = 'translate3d(0,' + (-y * 0.05) + 'px,0)'; b.style.transform = 'translate3d(0,' + (-y * 0.1) + 'px,0)';
        }
        ticking = false;
      });
    }, { passive: true });
    if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
      var orb = document.querySelector('.orb.big'), glow = document.querySelector('.cursor-glow');
      var tx = 0, ty = 0, cx = 0, cy = 0, tgx = -400, tgy = -400, gx = -400, gy = -400, raf = 0;
      function loop() {
        if (root.getAttribute('data-motion') === 'off') { raf = 0; return; }
        cx += (tx - cx) * 0.12; cy += (ty - cy) * 0.12; gx += (tgx - gx) * 0.18; gy += (tgy - gy) * 0.18;
        if (orb) { orb.style.translate = (cx * 22) + 'px ' + (cy * 16) + 'px'; }
        if (glow) { glow.style.transform = 'translate(' + (gx - 200) + 'px,' + (gy - 200) + 'px)'; }
        var moving = Math.abs(tx - cx) > 0.001 || Math.abs(ty - cy) > 0.001 || Math.abs(tgx - gx) > 0.5 || Math.abs(tgy - gy) > 0.5;
        raf = moving ? requestAnimationFrame(loop) : 0;
      }
      window.addEventListener('pointermove', function (e) {
        if (root.getAttribute('data-motion') === 'off') { return; }
        tgx = e.clientX; tgy = e.clientY; tx = (e.clientX / window.innerWidth - 0.5) * 2; ty = (e.clientY / window.innerHeight - 0.5) * 2;
        if (glow) { glow.style.opacity = '1'; }
        if (!raf) { raf = requestAnimationFrame(loop); }
      }, { passive: true });
      [].forEach.call(document.querySelectorAll('.proj.ready'), function (c) {
        c.addEventListener('pointermove', function (e) {
          if (root.getAttribute('data-motion') === 'off') { return; }
          var r = c.getBoundingClientRect(), px = (e.clientX - r.left) / r.width - 0.5, py = (e.clientY - r.top) / r.height - 0.5;
          c.style.transform = 'perspective(900px) rotateX(' + (-py * 10) + 'deg) rotateY(' + (px * 10) + 'deg)';
        });
        c.addEventListener('pointerleave', function () { c.style.transform = ''; });
      });
    }
  } catch (e) {}
})();
'''

PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#060510">
<title>StoryMode: Y4S1 notes told as one story</title>
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;700&family=Unbounded:wght@300;400;500&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<div class="stars a" aria-hidden="true"></div><div class="stars b" aria-hidden="true"></div>
<header class="bar"><div class="wrap">
  <a class="logo" href="./" aria-label="StoryMode, home"><img src="favicon.svg" width="38" height="38" alt=""><span><b>Story</b>Mode</span></a>
  <nav aria-label="Main"><a href="#subjects">Subjects</a><a href="#method">Method</a>
  <button class="icon motion-btn" type="button" aria-pressed="false" aria-label="Pause animations"><svg class="ic pause" width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg><svg class="ic play" width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 5v14l12-7z"/></svg></button>
  <a class="icon" href="https://github.com/vonAkym" aria-label="GitHub profile">{svg(GH, 20)}</a></nav>
</div></header>
<main>
<section class="hero"><div class="wrap">
  <div>
    <p class="eyebrow">StoryMode · Y4S1 · USM · 2026</p>
    <h1>Learn every subject as <em>one story.</em></h1>
    <p class="lead">Problem, fix, new problem. Nine subjects in one hub, each told so the next idea always explains itself.</p>
    <div class="btns"><a class="btn solid" href="#subjects">See subjects</a><a class="btn" href="cmt322/">Open CMT322 {svg(ARROW, 18, 2.2)}</a></div>
    <a class="scroll" href="#method">{svg(DOWN, 18, 2)} Scroll down</a>
  </div>
  <div class="halo" data-loop><span class="orb big" aria-hidden="true"></span><span class="orbit" aria-hidden="true"><span class="sx"><span class="sy"><i class="dot"></i></span></span></span><span class="orbit two" aria-hidden="true"><span class="sx"><span class="sy"><i class="dot"></i></span></span></span></div>
</div>
<div class="wrap"><div class="stats">
  <div><b>09</b><span>Subjects</span></div><div><b>09</b><span>Ready now</span></div><div><b>352</b><span>Flashcards</span></div>
</div></div></section>

<section class="s" id="method"><div class="wrap">
  <p class="kicker">The method</p>
  <h2>Nothing is learned alone.</h2>
  <p class="sub">Each page follows the same chain, so a new concept always arrives as the answer to a problem you already met.</p>
  <ul class="pillars">{pill_html}</ul>
</div></section>

<section class="s" id="subjects"><div class="wrap">
  <p class="kicker">Subjects</p>
  <h2>Pick a subject.</h2>
  <p class="sub">Pick a semester to see its subjects. Every subject here is ready.</p>
  <div class="semnav" role="tablist" aria-label="Semesters">{sem_nav}</div>
  {cards}
</div></section>

<section class="s" id="weeks" data-sem="y4s1"><div class="wrap">
  <p class="kicker">CMT322 · Web Engineering</p>
  <h2>Seven weeks, one chain.</h2>
  <p class="sub">Jump straight to a week. Each one starts from the problem the week before left behind.</p>
  <ul class="weeks">{rows}</ul>
</div></section>

<section class="s" id="topics-cst435" data-sem="y4s1"><div class="wrap">
  <p class="kicker">CST435 · Parallel and cloud computing</p>
  <h2>Eleven topics, one chain.</h2>
  <p class="sub">Each topic starts from the gap the last one left behind. Jump straight in.</p>
  <ul class="weeks">{rows2}</ul>
</div></section>

<section class="s" id="topics-cmt323" data-sem="y3s1-se"><div class="wrap">
  <p class="kicker">CMT323 · Information System Theory and Management</p>
  <h2>Three weeks, one chain.</h2>
  <p class="sub">Each week starts from the gap the last one left behind. Jump straight in.</p>
  <ul class="weeks">{rows3}</ul>
</div></section>

<section class="s" id="topics-cse341" data-sem="y3s1-se"><div class="wrap">
  <p class="kicker">CSE341 · Software Architecture and Design</p>
  <h2>Fourteen topics, one chain.</h2>
  <p class="sub">Each topic starts from the gap the last one left behind, with quick checks and a mock test at the end. Jump straight in. The <a href="cse341/#supplement">supplement of example views</a> has its own section.</p>
  <ul class="weeks">{rows5}</ul>
</div></section>

<section class="s" id="topics-cat402" data-sem="y4s1"><div class="wrap">
  <p class="kicker">CAT402 · Professional and Technopreneurship Development</p>
  <h2>Eight topics, one chain.</h2>
  <p class="sub">Each topic starts from the gap the last one left behind, with quick checks and a mock test at the end. Jump straight in.</p>
  <ul class="weeks">{rows6}</ul>
</div></section>

<section class="s" id="topics-cpc357" data-sem="y4s1"><div class="wrap">
  <p class="kicker">CPC357 · IoT Architecture and Smart Applications</p>
  <h2>Eight topics, one chain.</h2>
  <p class="sub">Each topic starts from the gap the last one left behind, with quick checks and a mock test at the end. Jump straight in.</p>
  <ul class="weeks">{rows7}</ul>
</div></section>

<section class="s" id="topics-cat405" data-sem="y4s1"><div class="wrap">
  <p class="kicker">CAT405 · Final Year Project</p>
  <h2>Six topics, one chain.</h2>
  <p class="sub">Notes on the MyMakanRoute project. Each topic starts from the gap the last one left behind. Plus a <a href="cat405/#status">status and risks</a> section and a <a href="cat405/#meeting">supervisor meeting</a> guide.</p>
  <ul class="weeks">{rows8}</ul>
</div></section>

<section class="s" id="topics-cse342" data-sem="y3s1-se"><div class="wrap">
  <p class="kicker">CSE342 · Dependable Software Systems Engineering</p>
  <h2>Three topics, one chain.</h2>
  <p class="sub">Each topic starts from the gap the last one left behind. Jump straight in.</p>
  <ul class="weeks">{rows9}</ul>
</div></section>

<section class="s" id="topics-cse441" data-sem="y4s1-se"><div class="wrap">
  <p class="kicker">CSE441 · Software Processes and Quality Assurance</p>
  <h2>Five parts, one chain.</h2>
  <p class="sub">Topic 5, Software Process Assessment and Improvement, from the Week 9 and Week 10 decks. Each part starts from the gap the last one left behind, with quick checks and a mock test at the end.</p>
  <ul class="weeks">{rows10}</ul>
</div></section>

<section class="end"><div class="wrap">
  <h2>Ready when you are.</h2>
  <div class="btns"><a class="btn solid" href="cmt322/">Open CMT322 notes {svg(ARROW, 18, 2.2)}</a></div>
</div></section>
</main>
<footer class="foot"><div class="wrap"><span>Personal study site. Pictures are cropped from lecture slides, which belong to the lecturers.</span><a href="https://github.com/vonAkym">github.com/vonAkym</a></div></footer>
<div class="cursor-glow" aria-hidden="true"></div>
<script>{JS}</script>
</body>
</html>'''
open(os.path.join(ROOT, 'index.html'), 'w').write(PAGE)
print('hub v4 ok', len(PAGE))
