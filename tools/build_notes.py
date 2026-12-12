#!/usr/bin/env python3
"""Builds the CMT322 study notes page (Weeks 1-5, 9 and 10) (index.html) with inline SVG mind maps."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # repo root (the folder that GitHub Pages serves)
import html, json, sys
sys.path.insert(0, HERE)
from cmt322_engage import quiz, scenario, mock, done_button, progress_bar

E = html.escape

# ---------------------------------------------------------------- mind map
def mindmap(center, left, right, label):
    VBW = 1160
    CX = VBW / 2
    LEAF_H, GAP, PAD = 27, 16, 34
    BR_OFF, DOT_OFF, TXT_OFF = 222, 342, 354

    def side_height(branches):
        return sum(len(l) * LEAF_H for _, l in branches) + GAP * (len(branches) - 1)

    H = max(side_height(left), side_height(right)) + 2 * PAD
    CY = H / 2
    parts = []

    def draw_side(branches, sign):
        sh = side_height(branches)
        y = (H - sh) / 2
        for blabel, leaves in branches:
            ys = [y + i * LEAF_H + LEAF_H / 2 for i in range(len(leaves))]
            by = sum(ys) / len(ys)
            bw = min(214, len(blabel) * 7.5 + 28)
            bx = CX + sign * BR_OFF
            inner = bx - sign * bw / 2
            outer = bx + sign * bw / 2
            cstart = CX + sign * 86
            mid = (cstart + inner) / 2
            parts.append(
                f'<path class="mm-link" d="M{cstart:.1f} {CY:.1f} C{mid:.1f} {CY:.1f} {mid:.1f} {by:.1f} {inner:.1f} {by:.1f}"/>')
            parts.append(
                f'<rect class="mm-branch" x="{bx - bw / 2:.1f}" y="{by - 16:.1f}" width="{bw:.1f}" height="32" rx="16"/>')
            parts.append(
                f'<text class="mm-btxt" x="{bx:.1f}" y="{by + 4.6:.1f}" text-anchor="middle">{E(blabel)}</text>')
            dx = CX + sign * DOT_OFF
            tx = CX + sign * TXT_OFF
            for ly, leaf in zip(ys, leaves):
                m = (outer + dx) / 2
                parts.append(
                    f'<path class="mm-link thin" d="M{outer:.1f} {by:.1f} C{m:.1f} {by:.1f} {m:.1f} {ly:.1f} {dx:.1f} {ly:.1f}"/>')
                parts.append(f'<circle class="mm-dot" cx="{dx:.1f}" cy="{ly:.1f}" r="4.2"/>')
                anchor = 'start' if sign > 0 else 'end'
                parts.append(
                    f'<text class="mm-leaf" x="{tx:.1f}" y="{ly + 4.4:.1f}" text-anchor="{anchor}">{E(leaf)}</text>')
            y += len(leaves) * LEAF_H + GAP

    draw_side(left, -1)
    draw_side(right, 1)
    parts.append(
        f'<rect class="mm-center" x="{CX - 86:.1f}" y="{CY - 32:.1f}" width="172" height="64" rx="22"/>')
    words = center.split(' ')
    if len(center) > 16 and len(words) > 1:
        half = len(words) // 2 or 1
        l1, l2 = ' '.join(words[:half]), ' '.join(words[half:])
        parts.append(f'<text class="mm-ctxt" x="{CX:.1f}" y="{CY - 4:.1f}" text-anchor="middle">{E(l1)}</text>')
        parts.append(f'<text class="mm-ctxt" x="{CX:.1f}" y="{CY + 16:.1f}" text-anchor="middle">{E(l2)}</text>')
    else:
        parts.append(f'<text class="mm-ctxt" x="{CX:.1f}" y="{CY + 5:.1f}" text-anchor="middle">{E(center)}</text>')
    svg = (f'<svg class="mm" viewBox="0 0 {VBW} {H:.0f}" role="img" aria-label="{E(label)}" '
           f'xmlns="http://www.w3.org/2000/svg">' + ''.join(parts) + '</svg>')
    return svg


MAPS = {
    1: mindmap('Web Engineering',
        [('Why it exists', ['Ad-hoc builds kept failing', '84% missed business goals', '79% late, 63% over budget', '53% lacked functionality']),
         ('The fix: 4 solutions', ['Clear goals and objectives', 'Systematic, phased development', 'Careful planning', 'Iterative, continuous auditing']),
         ('Definition (Murugesan)', ['Scientific principles', 'Engineering principles', 'Management principles', '+ systematic approaches'])],
        [('Web app vs software', ['Uses internet connections', 'W3C standards', 'Delivered via a browser', 'Stored on a remote server']),
         ('Key areas', ['Front-end: UI and interaction', 'Back-end: logic, DB, security', 'Software Eng + Hypermedia', 'Network Eng + Info Systems']),
         ('Web vs desktop: 8 traits', ['Network intensiveness', 'Concurrency, performance', 'Availability, security', 'Content, aesthetics, data-driven']),
         ('How the web grew', ['First web page: 1991', 'Doc-centric to Agentic AI', 'Web 1.0, 2.0, 3.0, 4.0'])],
        'Mind map of Week 1: why Web Engineering exists, its fix, its definition and what web apps are'),
    2: mindmap('Requirements Engineering',
        [('If it fails', ['Budget overruns', 'Delay in production', '"That\'s not what I asked for"']),
         ('What a requirement is', ['1 Solves a user\'s problem', '2 Satisfies a formal agreement', '3 Documented representation']),
         ('Web app requirements', ['Hardware: server, PCs', 'Network: cloud, protocol, security', 'Design: simple to high-end', 'Functionality: AI, transactional']),
         ('Stakeholders', ['Direct or indirect influence', 'Managers, customers, owners', 'Government, HR, advisors'])],
        [('4 core activities', ['1 Elucidation (elicit + negotiate)', '2 Documentation', '3 Validation + Verification', '4 Management']),
         ('Validate vs verify', ['Validation: the RIGHT thing?', 'Verification: done CORRECTLY?']),
         ('Why web is special', ['Requirements change constantly', 'Connectivity matters', 'Browser compatibility', 'Scalability']),
         ('Agile RE', ['Customer satisfaction', 'Early incremental delivery', 'Small, motivated teams', 'Delivery over analysis/design', 'Constant customer contact'])],
        'Mind map of Week 2: requirements, stakeholders, the four activities and Agile'),
    3: mindmap('Risk Management',
        [('What is a risk?', ['Possible negative event', 'Internal or external cause', 'Blocks the project goal', 'Can be mitigated']),
         ('Protects 3 things', ['Timeline', 'Budget', 'Application quality']),
         ('3 types of risk', ['Operational / Management', 'Technical', 'Project Scope'])],
        [('4-step process', ['1 Identification', '2 Analysis (score it)', '3 Planning', '4 Monitoring and control']),
         ('Risk score', ['Score = Probability x Impact', 'Each rated 1 to 5', 'Maximum score = 25']),
         ('Priority levels', ['1-4 Low: monitor', '5-9 Medium: plan, review', '10-16 High: act quickly', '17-25 Critical: escalate']),
         ('Response strategies', ['Avoid: eliminate it', 'Mitigate: reduce it', 'Transfer: share it', 'Accept: monitor it'])],
        'Mind map of Week 3: risks, the four-step process, scoring and response strategies'),
    4: mindmap('Modelling',
        [('Why model?', ['Requirements are all words', 'Words are ambiguous', 'Model = conceptual picture']),
         ('Process model', ['Communication, Planning', 'Modelling (Analysis + Design)', 'Construction, Deployment', 'Each increment delivered']),
         ('What to model', ['Users', 'Content', 'Interaction + Functionality', 'Configuration (Week 6)'])],
        [('User diagram', ['Who uses the app', 'Roles and access rights']),
         ('Class diagram', ['Static structure', 'Classes become DB tables', 'Attributes become columns', 'Relations become keys']),
         ('Use case diagram', ['What users can do', 'Actors + main functions']),
         ('Sequence diagram', ['Objects interact over time', 'One scenario, step by step']),
         ('Prototype', ['Rough UI + navigation links', 'Links inactive, will change'])],
        'Mind map of Week 4: why we model, what to model and the main diagrams'),
    5: mindmap('Web App Design',
        [('Design covers', ['Content, aesthetics', 'Architecture', 'Interface, navigation']),
         ('7 design goals', ['Simplicity, consistency', 'Identity, compatibility', 'Robustness, navigability', 'Visual appeal']),
         ('5 quality attributes', ['Usability, functionality', 'Reliability, efficiency', 'Maintainability']),
         ('Layout parts', ['Header, navigation menu', 'Content area, sidebar', 'Footer'])],
        [('Content design', ['Interaction design', 'Information design', 'Functional design']),
         ('3 questions', ['Where am I?', 'What can I do now?', 'Where have I been / going?']),
         ('13 principles', ['Guide: anticipation, track state', 'Talk: communication, readability', 'Easy: consistency, learnability', 'Fast: efficiency, latency']),
         ('Interface workflow', ['7 steps, each feeds the next', 'Starts from the analysis model', 'Ends with interaction procedure'])],
        'Mind map of Week 5: design goals, quality attributes, interaction design and interface workflow'),
}

# ---------------------------------------------------------------- helpers
def fig(src, alt, cap):
    return (f'<figure class="shot"><button class="zoom" type="button" aria-label="Enlarge: {E(alt)}">'
            f'<img src="img/{src}" alt="{E(alt)}" loading="lazy"></button>'
            f'<figcaption>{cap}</figcaption></figure>')

def terms(items):
    out = ['<dl class="terms">']
    for t, d in items:
        out.append(f'<div><dt>{t}</dt><dd>{d}</dd></div>')
    out.append('</dl>')
    return ''.join(out)

def psn(problem, solution, newp):
    return ('<div class="psn">'
            f'<div class="p"><b>Problem</b><p>{problem}</p></div><span class="arr" aria-hidden="true">&rarr;</span>'
            f'<div class="s"><b>Solution</b><p>{solution}</p></div><span class="arr" aria-hidden="true">&rarr;</span>'
            f'<div class="n"><b>New problem</b><p>{newp}</p></div></div>')

def qa(q, a, n):
    return (f'<details class="qa"><summary><span class="qn">{n}</span>{q}</summary>'
            f'<div class="ans">{a}</div></details>')

# week key -> (label, accent class). Weeks 6 to 8 are not in the owner's lecture folder.
META = {1: ('Week 1', 'w1'), 2: ('Week 2', 'w2'), 3: ('Week 3', 'w3'), 4: ('Week 4', 'w4'), 5: ('Week 5', 'w5'),
        9: ('Week 9', 'w6'), 10: ('Week 10', 'w7')}

def week(n, title, accent_cls, blurb, psn_html, visuals, terms_html, boss):
    return f'''
<section id="week-{n}" class="week {accent_cls}">
  <div class="week-head"><span class="wk">{META[n][0]}</span><h2>{title}</h2><p class="blurb">{blurb}</p></div>
  {psn_html}
  <h3>Mind map</h3>
  <div class="mm-wrap" tabindex="0" role="group" aria-label="Scrollable mind map"><p class="hint">Swipe sideways to see the whole map</p>{MAPS[n]}</div>
  {visuals}
  <h3>Terms to know</h3>
  {terms_html}
  {quiz(n)}
  {scenario(n)}
  <h3>Boss fight</h3>
  <p class="small">Tap a question to reveal the model answer. Try it in your head first.</p>
  {boss}
  {mock(n, META[n][0])}
  {done_button(n, META[n][0])}
</section>'''

# ---------------------------------------------------------------- week 1
cats = [('Doc-centric', 'static page, company page, web radio'), ('Interactive', 'travel planning, news site'),
        ('Transactional', 'online banking, shopping, booking'), ('Workflow-based', 'e-government'),
        ('Portal-oriented', 'community or business portal'), ('Collaborative', 'e-learning, chatroom, Wikipedia'),
        ('Social Web', 'Netflix, weblogs, Facebook'), ('Ubiquitous', 'location-aware, FoodPanda'),
        ('Semantic Web', 'knowledge management, recommender'), ('Agentic AI', 'multitask, many APIs, autonomous workflow')]
ladder = '<ol class="ladder" aria-label="Categories of web applications from simplest to most complex">' + ''.join(
    f'<li style="--i:{i};--j:{i % 5}"><span class="n">{i + 1}</span><b>{a}</b><small>{b}</small></li>' for i, (a, b) in enumerate(cats)) + '</ol>'

gens = '''<div class="tbl-wrap"><table class="gen"><thead><tr><th></th><th>Web 1.0 <small>1990s</small></th><th>Web 2.0 <small>2000s</small></th><th>Web 3.0 <small>2010s to now</small></th><th>Web 4.0 <small>emerging</small></th></tr></thead><tbody>
<tr><th>Content</th><td>Static, read-only</td><td>Dynamic, user-generated</td><td>Contextual, personalised, semantic</td><td>Symbiotic: human-AI collaboration</td></tr>
<tr><th>Tech</th><td>HTML, CSS, CGI scripts</td><td>JavaScript, AJAX, CMS, APIs</td><td>Blockchain, AI, WebAssembly, GraphQL</td><td>AI agents acting on our behalf</td></tr>
<tr><th>Who controls data</th><td>Website owner</td><td>Big platforms (Facebook, Google)</td><td>Users, via decentralised systems</td><td>-</td></tr>
<tr><th>Main use</th><td>Information sharing</td><td>Social interaction, collaboration</td><td>Decentralisation, AI</td><td>-</td></tr></tbody></table></div>'''

w1_visual = f'''
  <h3>Pictures from your slides</h3>
  <div class="shots">
    {fig('w1-key-areas.jpg', 'Four fields feeding Web Engineering', 'Four fields feed Web Engineering: Software Engineering, Hypermedia, Network Engineering, Information System.')}
    {fig('w1-categories.jpg', 'Categories of web applications by complexity and year', 'Categories grow in complexity from 1991 to 2026, ending in Agentic AI.')}
    {fig('w1-generations.jpg', 'Web 1.0 to Web 4.0', 'Web 1.0 to 4.0: static, social, smart and decentralised, symbiotic.')}
  </div>
  <h3>The complexity staircase</h3>
  <p class="small">Read left to right, top to bottom: each step is a more complex kind of web app. <span class="note">Test tip: be able to place an example on the right step.</span></p>
  {ladder}
  <h3>Web 1.0 to 4.0 at a glance</h3>
  {gens}'''

w1_terms = terms([
    ('Software', 'Tells the computer what to do. Two types: <b>system software</b> and <b>application software</b>.'),
    ('Web application', 'Software that uses the internet, follows <b>W3C</b> standards, is delivered through a <b>browser</b> and usually lives on a <b>remote server</b>.'),
    ('Web Engineering', 'Extends Software Engineering to developing web apps (Software Development Life Cycle).'),
    ('Murugesan et al., 1999', 'Uses <b>scientific, engineering and management principles</b> and <b>systematic approaches</b> to develop, deploy and maintain high-quality web systems.'),
    ('Why it exists', 'Bring web development under control, <b>minimise risks</b>, and improve <b>quality, maintainability and scalability</b>.'),
    ('Before Web Engineering', '<b>Informality</b> (do your own thing), <b>urgency</b> (rapid decisions), <b>intuition</b> (feel your way), <b>art</b> (looks good).'),
    ('Cutter, 2000', '84% failed business objectives, 79% schedule delays, 63% budget overrun, 53% lacked functionality.'),
    ('Front-end', 'Interaction design, creating UI design, interface programming.'),
    ('Back-end', 'Logic programming, accessing the database, implementing security.'),
    ('Web vs desktop: 8 traits', 'Network intensiveness, concurrency, performance, availability, content, aesthetics, security, data-driven.'),
    ('First web page', 'Tim Berners-Lee, 6 August 1991.'),
])

w1_boss = qa('Pick two of informality, urgency, intuition, art. Why does each feel helpful, why does it cause failure, and which of the four solutions fixes it?',
 '''<div class="tbl-wrap"><table><thead><tr><th>Habit</th><th>Feels helpful</th><th>Causes failure</th><th>Fixed by</th></tr></thead><tbody>
<tr><td><b>Informality</b></td><td>Easy, "do your own thing"</td><td>No shared goals, so business objectives are missed (84%)</td><td>Clearly defined goals and objectives</td></tr>
<tr><td><b>Intuition</b></td><td>"Feel" your way through complexity</td><td>Gut decisions can't be scheduled or checked: delays, overruns</td><td>Careful planning + iterative auditing</td></tr>
<tr><td><b>Urgency</b></td><td>Fast decisions</td><td>Acting before thinking, steps skipped</td><td>Systematic, phased development</td></tr>
<tr><td><b>Art</b></td><td>Pleasing look</td><td>Looks good, but features missing (53%)</td><td>Clearly defined goals</td></tr></tbody></table></div>''', 1) + \
 qa('A team builds an online hotel-booking site "as fast as possible" with no plan. It is late, over budget and missing features. Which Cutter pitfalls, which category, and which two web-vs-desktop traits?',
 '''<ul><li><b>Pitfalls:</b> schedule delays (79%), budget overrun (63%), lack of functionality (53%), and probably failing business objectives (84%).</li>
<li><b>Category:</b> Transactional (a booking system).</li>
<li><b>Traits:</b> Security (payments, personal details) and Concurrency (many people booking the same room at once). Availability and data-driven also work.</li></ul>''', 2)

# ---------------------------------------------------------------- week 2
pipeline = '''<ol class="pipe" aria-label="The four core activities of Requirements Engineering">
<li style="--s:1"><b>Elucidation</b><span>Elicit and negotiate. Stakeholders talk and reach <b>consensus</b>.</span></li>
<li style="--s:2"><b>Documentation</b><span>Write the consensus in detail in a <b>requirement document</b>.</span></li>
<li style="--s:3"><b>Validation + Verification</b><span><b>Right thing?</b> (validation) and <b>done correctly?</b> (verification)</span></li>
<li style="--s:4"><b>Management</b><span>Requirements keep changing. Use methods and tools to absorb change.</span></li></ol>'''

w2_visual = f'''
  <h3>The four activities, in order</h3>
  {pipeline}
  <div class="callout trap"><b>Exam trap.</b> Week 1 blamed <i>informality</i>, yet Agile lists <i>informal methods</i>. The difference: Agile informality is held in check by constant customer communication and small, early deliveries. It is not "do your own thing".</div>
  <h3>Pictures from your slides</h3>
  <div class="shots">
    {fig('w2-tree-swing.jpg', 'Tree swing cartoon: every role understands the request differently', 'The tree-swing cartoon: customer, leader, analyst and programmer each hear a different request. What was really needed is a simple tire swing.')}
    {fig('w2-web-vs-desktop.jpg', 'Requirements for web app versus desktop app', 'Same goal, different focus. Web: connectivity, browser compatibility, scalability. Desktop: OS compatibility, local performance, installation.')}
  </div>'''

w2_terms = terms([
    ('Requirement (IEEE 610.12)', '(1) a condition or capability needed to <b>solve a user\'s problem</b>; (2) must be met to satisfy a <b>formal agreement</b>; (3) a <b>documented representation</b> of 1 and 2.'),
    ('Stakeholder', 'A person or organisation with <b>direct or indirect influence</b> on the requirements: managers, customers, HR, government, owners, financial advisors.'),
    ('Requirements Engineering', '<b>Eliciting, understanding, specifying and validating</b> customers\' and users\' requirements (Escalona, 2004). Systematic and disciplined.'),
    ('Elucidation', 'Elicitation and negotiation: a learning and consensus-building process through communication.'),
    ('Documentation', 'Turn the agreed consensus into a detailed requirement document.'),
    ('Validation', '"Did we specify the <b>right thing</b>?"'),
    ('Verification', '"Did we specify things <b>correctly</b>?"'),
    ('Requirements Management', 'Change is normal in web projects, so you need methods and tools to integrate new requirements and changes.'),
    ('Agile Web Engineering', 'Customer satisfaction, early incremental delivery, small motivated teams, informal methods, minimal work products, simplicity. <b>Delivery over analysis and design</b>, plus continuous communication.'),
    ('Why Agile', 'Business rules change fast, management wants instant results, and stakeholders keep changing their minds.'),
])

w2_boss = qa('Why do we need both validation and verification?',
 '''<p>They catch different mistakes. <b>Validation</b> checks you are building the <b>right thing</b> (matches real needs). <b>Verification</b> checks it is specified <b>correctly</b> (clear, consistent). A document can be perfectly written yet wanted by nobody, or wanted by everybody yet so vague it is misread. Either gap ends in "That's not what I asked for."</p>
<p class="hook">Verification = built the thing right. Validation = built the right thing.</p>''', 1) + \
 qa('A neat, unambiguous requirement document describes a social feed, but students only wanted timetable and assignment reminders. Which question passed? Which failed? Which activity should have caught it? Name two stakeholders.',
 '''<ul><li><b>Passed:</b> verification (clear and correct on paper).</li><li><b>Failed:</b> validation (wrong thing).</li>
<li><b>Activity:</b> Validation and Verification. Also Elucidation, since the real need was never properly elicited.</li>
<li><b>Stakeholders:</b> students/customers (want reminders), owners or management (may want engagement), university or government (rules, privacy), managers (budget, schedule).</li></ul>''', 2)

# ---------------------------------------------------------------- week 3
def heatmap():
    rows = []
    def lvl(s):
        return 'low' if s <= 4 else 'med' if s <= 9 else 'high' if s <= 16 else 'crit'
    names = {5: 'Very High', 4: 'High', 3: 'Medium', 2: 'Low', 1: 'Very Low'}
    out = ['<div class="heat-wrap"><div class="tbl-wrap"><table class="heat" aria-label="Risk score matrix, probability by impact"><thead><tr><th class="corner">P \\ I</th>']
    for i in range(1, 6):
        out.append(f'<th scope="col">Impact {i}</th>')
    out.append('</tr></thead><tbody>')
    for p in range(5, 0, -1):
        out.append(f'<tr><th scope="row">P {p} <small>{names[p]}</small></th>')
        for i in range(1, 6):
            s = p * i
            mark = ' key' if (p, i) == (4, 5) else ''
            extra = '<small>key developer leaves</small>' if (p, i) == (4, 5) else ''
            out.append(f'<td class="{lvl(s)}{mark}"><b>{s}</b>{extra}</td>')
        out.append('</tr>')
    out.append('</tbody></table></div>')
    out.append('''<ul class="legend"><li><i class="sw low"></i><span><b>1-4 Low</b> monitor, minimal action</span></li>
<li><i class="sw med"></i><span><b>5-9 Medium</b> plan mitigation, review regularly</span></li>
<li><i class="sw high"></i><span><b>10-16 High</b> act quickly, assign ownership</span></li>
<li><i class="sw crit"></i><span><b>17-25 Critical</b> immediate response, escalate to project manager</span></li></ul></div>''')
    return ''.join(out)

flow5 = '''<ol class="flow5" aria-label="Risk planning, from risk to action">
<li><b>Prioritise</b><span>Use the score. High and Critical first.</span></li>
<li><b>Define response</b><span>Avoid, Mitigate, Transfer or Accept.</span></li>
<li><b>Plan actions</b><span>Specific steps, owner, target date, resources.</span></li>
<li><b>Implement</b><span>Fit into schedule, budget and resources.</span></li>
<li><b>Monitor + review</b><span>Check it worked, update the score, act again.</span></li></ol>'''

types3 = '''<div class="cards3">
<div class="c"><h4>Operational or Management</h4><p>Planning, coordination, people, resources, decisions.</p><p class="eg">Manpower shortage, poor team communication, delayed approvals</p><p class="imp">Hits timeline, budget, team productivity</p></div>
<div class="c"><h4>Technical</h4><p>Technology, dev tools, integration, system performance.</p><p class="eg">Bugs, tool or platform incompatibility, server failure, security holes</p><p class="imp">Hits quality, reliability, security</p></div>
<div class="c"><h4>Project Scope</h4><p>Requirements or deliverables unclear or constantly changing.</p><p class="eg">Changing user requirements, unclear objectives, extra features</p><p class="imp">Hits scope, schedule, cost, client expectations</p></div></div>
<p class="small"><b>Why classify?</b> Shows the source of the risk, makes planning easier, improves monitoring.</p>'''

w3_visual = f'''
  <h3>The risk score board</h3>
  <p class="small"><b>Risk score = Probability x Impact</b>, each rated 1 to 5. Find the cell, read the level.</p>
  {heatmap()}
  <h3>From risk to action</h3>
  {flow5}
  <div class="strat">
    <div><b>Avoid</b><span>eliminate the risk</span></div><div><b>Mitigate</b><span>reduce likelihood or impact</span></div>
    <div><b>Transfer</b><span>share the risk</span></div><div><b>Accept</b><span>monitor the risk</span></div></div>
  <div class="callout trap"><b>Exam traps.</b> Probability means <i>how likely</i>, not <i>when</i>. And <b>Transfer</b> (share it, e.g. a vendor or insurance) is not <b>Accept</b> (do nothing but watch).</div>
  <h3>Three types of risk</h3>
  {types3}
  <h3>Pictures from your slides</h3>
  <div class="shots">
    {fig('w3-risk-process.jpg', 'Risk score priority levels and the five-step planning flow', 'The slide version of the score table and the risk planning flow.')}
    {fig('w3-risk-types.jpg', 'Operational, Technical and Project Scope risks', 'The slide version of the three risk types.')}
  </div>'''

w3_terms = terms([
    ('Risk', 'Possibility of any negative occurrence from <b>external or internal</b> factors that can prevent the project goal. All projects have risks. Can be mitigated by preventive action.'),
    ('Risk management', 'Minimise risks and prevent failure, keeping <b>timeline, budget and application quality</b> safe.'),
    ('1 Risk identification', 'Find the likely or high-impact risks (e.g. manpower shortage, delay in modelling, extra storage).'),
    ('2 Risk analysis', 'Judge severity by assigning an <b>impact factor</b>; the project manager prioritises.'),
    ('3 Risk planning', 'Plan actions, starting with the highest-impact risk.'),
    ('4 Monitoring and control', 'Run the project, keep assessing risks, foresee new ones.'),
    ('Risk score', 'Probability x Impact. Example: key developer leaves, 4 x 5 = 20, <b>Critical</b>.'),
    ('Avoid / Mitigate / Transfer / Accept', 'Eliminate / reduce / share / monitor.'),
])

w3_boss = qa('Why does the score multiply probability by impact instead of using impact alone?',
 '''<p>Impact alone ranks a rare disaster (say, Malaysia going to war) above likely everyday problems and wastes planning effort. Probability asks <b>how likely</b> (not when), impact asks <b>how bad</b>. Together they show where effort pays off: a 1 x 5 risk scores 5 (Medium), far below a 5 x 3 risk at 15 (High).</p>''', 1) + \
 qa('Score, level and type: A) client keeps adding features (P5, I3). B) server crashes at launch (P2, I5). C) manager slow to approve the design (P2, I2). Then pick a strategy for A.',
 '''<div class="tbl-wrap"><table><thead><tr><th>Risk</th><th>Score</th><th>Level</th><th>Type</th></tr></thead><tbody>
<tr><td>A client adds features</td><td>5 x 3 = <b>15</b></td><td>High</td><td>Project Scope</td></tr>
<tr><td>B server crash</td><td>2 x 5 = <b>10</b></td><td>High</td><td>Technical</td></tr>
<tr><td>C slow approval</td><td>2 x 2 = <b>4</b></td><td>Low</td><td>Operational / Management</td></tr></tbody></table></div>
<p><b>Strategy for A: Mitigate.</b> Sign off requirements, treat new features as change requests, deliver in small increments, name an owner and a date.</p>''', 2)

# ---------------------------------------------------------------- week 4
which = '''<div class="tbl-wrap"><table class="which"><thead><tr><th>Question</th><th>Diagram</th><th>One-line job</th></tr></thead><tbody>
<tr><td>Who uses it?</td><td><b>User diagram</b></td><td>Identify users, roles and access rights</td></tr>
<tr><td>What is it made of?</td><td><b>Class diagram</b></td><td>Static structure: classes, attributes, operations, relationships</td></tr>
<tr><td>What can users do?</td><td><b>Use case diagram</b></td><td>Actors and the main functions</td></tr>
<tr><td>What happens, in what order?</td><td><b>Sequence diagram</b></td><td>How objects interact over time in one scenario</td></tr>
<tr><td>What will it look like?</td><td><b>Prototype</b></td><td>Rough interface: major links and screen layout</td></tr></tbody></table></div>'''

dbmap = '''<div class="dbmap" aria-label="Class diagram to database mapping">
<div><b>Class</b><span>Order</span></div><i aria-hidden="true">&rarr;</i><div><b>Table</b><span>orders</span></div>
<div><b>Attribute</b><span>orderDate</span></div><i aria-hidden="true">&rarr;</i><div><b>Column</b><span>order_date</span></div>
<div><b>Relationship</b><span>Order refers to User</span></div><i aria-hidden="true">&rarr;</i><div><b>Key</b><span>primary key + foreign key</span></div></div>'''

uc = '''<p class="small">The bookstore use case slide also shows <b>&laquo;include&raquo;</b> (checkout always includes place order and payment) and <b>&laquo;extend&raquo;</b> (optional add-ons such as writing a review). Standard meaning, not spelled out on the slide.</p>'''

w4_visual = f'''
  <h3>Which diagram answers which question</h3>
  {which}
  <h3>Class diagram to database</h3>
  {dbmap}
  <h3>Pictures from your slides (tap to enlarge)</h3>
  <div class="shots">
    {fig('w4-process-model.jpg', 'Web Engineering process model', 'The process model: Communication, Planning, Modelling (Analysis and Design), Construction, Deployment. Each increment starts at the beginning and is delivered at Deployment.')}
    {fig('w4-class-diagram.jpg', 'Online bookstore class diagram', 'Class diagram (bookstore): class name, attributes, operations, relations, composition, derived attribute, invariant.')}
    {fig('w4-use-case.jpg', 'Online bookstore use case diagram', 'Use case diagram: Visitor, Customer, Administrator and Payment Gateway, with include and extend links.')}
    {fig('w4-sequence.jpg', 'Place order sequence diagram', 'Sequence diagram: Place Order, with an alt box for payment successful versus payment failed.')}
  </div>
  {uc}'''

w4_terms = terms([
    ('Modelling', 'A <b>conceptual illustration</b> of the web app using diagrams, graphics, text and flowcharts to show content, function, architecture, components, interfaces, navigation and aesthetics.'),
    ('Why model', 'Requirements and proposals are written in <b>words</b>, and words are <b>ambiguous</b> (the watering-can example).'),
    ('Web Engineering process model', 'Communication, Planning, Modelling (Analysis + Design), Construction, Deployment, repeated per increment.'),
    ('What to model (U-C-I-F-C)', '<b>U</b>sers, <b>C</b>ontent, <b>I</b>nteraction, <b>F</b>unctionality, <b>C</b>onfiguration.'),
    ('Modelling interaction', 'The "conversation" between user and app. Tools: use cases, sequence diagrams, state diagrams, UI prototypes, navigation model.'),
    ('Modelling content', 'Text, graphics, images, video and audio.'),
    ('Prototype', 'Shows UI, content, interaction and aesthetic. Links are not active but show how it works, and it changes before the final interface. Users get what they want <b>sooner</b>.'),
    ('Configuration', 'Server, hardware, OS, where the web server lives (<b>cloud or intranet</b>), server-database interoperability, client browsers (iOS, Windows, Android). Only a think-tank now; <b>Week 6</b>.'),
])

w4_boss = qa('"We have a use case diagram, so a sequence diagram is a waste." Respond.',
 '''<p>A <b>use case diagram</b> says <i>what</i> each user can do (actors and functions), with no order or timing. A <b>sequence diagram</b> shows <i>how</i> one process happens step by step over time, including branches like payment success or failure. A use case says "the customer can place an order"; only the sequence diagram shows what the system does to make it happen.</p>''', 1) + \
 qa('Food-ordering app (customers, restaurant owners, admin). Which diagram for roles? Database design, and how does it map? Payment flow over time? Which thing to model waits until Week 6?',
 '''<ul><li><b>Roles:</b> user diagram.</li><li><b>Database:</b> class diagram. Classes become tables, attributes become columns, relationships become primary and foreign keys.</li>
<li><b>Payment flow:</b> sequence diagram.</li><li><b>Week 6:</b> Configuration.</li></ul>''', 2)

# ---------------------------------------------------------------- week 5
goals = [('Simplicity', 'All things in moderation. Avoid feature-bloat.'), ('Consistency', 'Same look, templates and navigation behaviour everywhere.'),
         ('Identity', 'Aesthetic, interface and navigation suit the application domain.'), ('Robustness', 'Relevant content and functions the user can rely on.'),
         ('Navigability', 'Users can move around without hunting for links or instructions.'), ('Visual Appeal', 'Look and feel, layout, colour, balance of text and media.'),
         ('Compatibility', 'Works across hardware, connections, operating systems and browsers.')]
goals_html = '<ul class="goals">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in goals) + '</ul>'

quality = [('Usability', 'site understandability, feedback and help, interface and aesthetics'), ('Functionality', 'searching, navigation, domain features'),
           ('Reliability', 'correct link processing, error recovery, input validation'), ('Efficiency', 'response time, page and graphics speed'),
           ('Maintainability', 'ease of correction, adaptability, extensibility')]
quality_html = '<ul class="quality">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in quality) + '</ul>'

groups = [('Guide the user', [('Anticipation', 'anticipate the next move'), ('Controlled Autonomy', 'free movement, but follow navigation conventions'),
                              ('Visible Navigation', 'the illusion of staying in one place'), ('Track State', 'log off and resume where you left')]),
          ('Talk to the user', [('Communication', 'show the status of what they started'), ('Readability', 'readable by young and old'),
                                ('Metaphor', 'familiar analogy, if appropriate')]),
          ('Keep it easy', [('Consistency', 'same controls, icons, colours, layout'), ('Learnability', 'little to learn, little to relearn'),
                            ('Focus', 'stay on the current task'), ('Flexibility', 'direct paths and free exploring')]),
          ('Save time', [('Efficiency', 'optimise the USER\'s work, not the developer\'s'), ('Latency Reduction', 'multitask so users need not wait')])]
principles = '<div class="groups">' + ''.join(
    f'<div class="g"><h4>{g}</h4><ul>' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in items) + '</ul></div>' for g, items in groups) + '</div>'

wf = ['Review user characteristics, tasks and use cases from the analysis model; refine.', 'Make a rough design prototype of the interface layout.',
      'Define the user tasks tied to each action.', 'Make screen images for each interface action.', 'Refine layout and screens using aesthetic design input.',
      'Identify the user interface objects needed.', 'Write a procedural representation of the user\'s interaction.']
workflow = '<ol class="steps7">' + ''.join(f'<li>{s}</li>' for s in wf) + '</ol>'

w5_visual = f'''
  <h3>7 design goals</h3>
  {goals_html}
  <h3>5 quality attributes</h3>
  {quality_html}
  <h3>Interaction design: 3 questions, 13 principles</h3>
  <ol class="three"><li><b>Where am I?</b><span>Show which part of the app and where in the content hierarchy.</span></li>
  <li><b>What can I do now?</b><span>Show available functions, live links, relevant content.</span></li>
  <li><b>Where have I been, and where am I going?</b><span>Give a "map" of past and possible paths.</span></li></ol>
  <p class="small">The slide lists 13 distinct principles (Communication appears twice). The four groups below are a memory aid, not slide wording.</p>
  {principles}
  <div class="callout trap"><b>Exam trap.</b> The Efficiency principle is about the <b>user's</b> efficiency, not the web engineer's or the client-server environment's.</div>
  <h3>Interface design workflow</h3>
  <p class="small">Each step uses the result of the one before. Step 1 reuses Week 4's models, step 2 reuses the prototype idea.</p>
  {workflow}
  <h3>Pictures from your slides</h3>
  <div class="shots">
    {fig('w5-quality.jpg', 'Web application quality attributes', 'Quality attributes and what each covers.')}
    {fig('w5-three-questions.jpg', 'Three interaction design questions', 'The three questions interaction design must answer.')}
    {fig('w5-campushub-layout.jpg', 'CampusHub interface layout', 'Sample layout: header, navigation menu, content area, sidebar and footer.')}
  </div>'''

w5_terms = terms([
    ('Web app design covers', 'Content, aesthetics, architecture, interface, navigation.'),
    ('Content design', 'Interaction design, information design, functional design.'),
    ('Interface layout parts', '<b>Header</b> (name, logo, search, profile), <b>navigation menu</b>, <b>content area</b>, <b>sidebar</b> (secondary content), <b>footer</b> (secondary links, contact).'),
    ('Next up', 'Configuration: where the app runs (Week 6, not in your slides).'),
])

w5_boss = qa('Interaction design must answer three questions. What goes wrong for the user if each is not answered?',
 '''<ul><li><b>Where am I?</b> Users feel lost and can't tell which part of the app they are in.</li>
<li><b>What can I do now?</b> They don't know which functions or links are available, so they stall or guess.</li>
<li><b>Where have I been / where am I going?</b> They can't retrace steps or plan a path, so navigation feels random.</li></ul>''', 1) + \
 qa('Student portal: (a) a big upload freezes the page with no message, (b) logging out loses half-filled form data, (c) menu icons differ on every page. Name the principle and a fix for each.',
 '''<div class="tbl-wrap"><table><thead><tr><th>Problem</th><th>Principle</th><th>Fix</th></tr></thead><tbody>
<tr><td>(a) Freeze, no message</td><td><b>Latency Reduction</b> and <b>Communication</b></td><td>Let the user keep working while it uploads; show progress and status</td></tr>
<tr><td>(b) Lost form data</td><td><b>Track State</b></td><td>Save the interaction state so they can return and resume</td></tr>
<tr><td>(c) Icons differ</td><td><b>Consistency</b></td><td>Use the same controls, icons, colour and layout on every page</td></tr></tbody></table></div>''', 2)

# ---------------------------------------------------------------- week 9
MAPS[9] = mindmap('Web Technologies I',
    [('Protocol = 3 elements', ['Syntax: names and formats', 'Semantics: messages, actions', 'Timing: order of events']),
     ('8 key protocols', ['TCP/IP: packets and routing', 'HTTP/HTTPS: web pages', 'DNS: names to IP addresses', 'FTP, SMTP, IMAP/POP3', 'DHCP: hands out IP addresses', 'ICMP: ping and errors']),
     ('TCP/IP: 4 layers', ['Application: HTTP, DNS, FTP', 'Transport: TCP, UDP (port)', 'Internet: IP, ICMP (logical)', 'Network Access (physical)'])],
    [('TCP vs UDP', ['TCP: 3-way handshake first', 'TCP: reliable, ordered, slower', 'UDP: no handshake, faster', 'UDP: streaming, gaming, VoIP']),
     ('HTTP', ['Made to move hypermedia', 'Any file type', 'Connect, request, send, close', 'Static vs dynamic sites']),
     ('HTTPS', ['Encrypted; port 443 (HTTP 80)', 'Needs a CA-signed SSL cert', 'Needs domain validation']),
     ('Markup languages', ['HTML: structure, static', 'DHTML: HTML+CSS+DOM+JS', 'XHTML: HTML with XML rules', 'XML: own tags, carries data'])],
    'Mind map of Week 9: protocols, the TCP/IP layers, TCP and UDP, HTTP and HTTPS, and markup languages')

MAPS[10] = mindmap('Server-side tech',
    [('What the server does', ['Process user requests', 'Manage databases', 'Generate responses']),
     ('Client vs server', ['Client: browser, UI', 'HTML, CSS, JavaScript', 'Server: logic, data, login', 'PHP, Python, Java, Node.js']),
     ('Request cycle', ['1 Browser sends a request', '2 Server runs business logic', '3 Server queries the DB', '4 Server sends HTML or JSON'])],
    [('Framework', ['Pre-written code and tools', 'The app\'s "skeleton"', 'Faster, structured, safer', 'Steeper learning curve']),
     ('MVC', ['Model: data, DB access', 'View: what the user sees', 'Controller: the bridge', 'Used in Laravel, Django']),
     ('Routing', ['Match a URL to a controller', '/user/{id} gets /user/123']),
     ('Architecture', ['Monolith: one unit (PHP)', 'Microservices: small services', 'Amazon, Netflix, Uber']),
     ('Middleware', ['Gatekeeper before controller', 'Authentication, logging', 'Data validation'])],
    'Mind map of Week 10 Part 1: server-side technology, frameworks, MVC, routing, architectures and middleware')

MAP10_SESSION = mindmap('Session management',
    [('Why sessions?', ['HTTP is connectionless', 'HTTP is stateless: no memory', 'E-commerce needs memory']),
     ('3 functions', ['Store preferences', 'Maintain virtual lists (cart)', 'Track pages and their order']),
     ('Session object', ['Stored on the server', 'Key-value pairs per user', 'ASP.NET Session["Name"]', 'PHP $_SESSION, serialize()'])],
    [('URL rewriting', ['Session data in the URL', 'index.jsp;jsessionid=xyc', 'Friendly URLs, but messy']),
     ('Hidden form fields', ['Invisible input in a form', 'Sent as a request parameter']),
     ('Cookies', ['Name-value text file', 'Sent in HTTP response header', 'Browser sends it back', 'Yahoo: 32 million accounts']),
     ('Token-based auth', ['Login, server issues token', 'JWT (signed) or opaque', 'Header: Bearer <token>', 'Middleware verifies each call'])],
    'Mind map of Week 10 Part 2: why sessions are needed, their functions and the five techniques')

def tbl(head, rows, cls=''):
    c = f' class="{cls}"' if cls else ''
    return ('<div class="tbl-wrap"><table' + c + '><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join((f'<th>{x}</th>' if i == 0 else f'<td>{x}</td>') for i, x in enumerate(r)) + '</tr>' for r in rows)
            + '</tbody></table></div>')

def pipe(items, label):
    return (f'<ol class="pipe" aria-label="{E(label)}">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in items) + '</ol>')

def boxes(items, cls='goals'):
    return f'<ul class="{cls}">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in items) + '</ul>'

def three(items):
    return '<ol class="three">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in items) + '</ol>'

w9_protocols = tbl(['Protocol', 'Its one job', 'TCP/IP layer'], [
    ['TCP/IP', 'The foundation of the internet. <b>IP</b> addresses and routes packets; <b>TCP</b> makes delivery reliable (order, error checking).', 'Transport (TCP), Internet (IP)'],
    ['HTTP / HTTPS', 'Transfers web pages and resources. HTTPS is the encrypted version.', 'Application'],
    ['DNS', 'Turns a domain name (www.example.com) into an IP address. The "phonebook of the internet".', 'Application'],
    ['FTP', 'Uploads and downloads files between a client and a server.', 'Application'],
    ['SMTP', 'Sends email from a client to a server, or between mail servers.', 'Application'],
    ['IMAP / POP3', 'Email clients use them to fetch mail. IMAP: manage mail across many devices. POP3: usually downloads to one device.', 'Application'],
    ['DHCP', 'Automatically gives devices an IP address so they can talk.', 'Application'],
    ['ICMP', 'Diagnostics and error reports, e.g. the <code>ping</code> command.', 'Internet'],
])

w9_stack = tbl(['Layer (top to bottom)', 'Protocols', 'Address it uses', 'Posting a letter (slide analogy)'], [
    ['Application', 'HTTP/HTTPS, DNS, FTP, SMTP, IMAP, POP3, DHCP', '-', 'Writing the letter'],
    ['Transport', 'TCP, UDP', '<b>Port</b> address', 'Making sure it reaches the recipient'],
    ['Internet', 'IP, ICMP', '<b>Logical</b> address (IP)', 'Deciding the delivery route'],
    ['Network Access (Link)', 'Ethernet or 802.11 (not one of the 8 protocols)', '<b>Physical</b> address', 'The vehicle that carries the letter'],
])

w9_osi = tbl(['Aspect', 'OSI model', 'TCP/IP model'], [
    ['Layers', '7 distinct layers', '4 combined layers'],
    ['Made by', 'ISO (International Organization for Standardization)', 'US Department of Defense (DoD), now the IETF'],
    ['Focus', 'Conceptual framework', 'Practical implementation'],
    ['Session and Presentation', 'Their own layers', 'Folded into the Application layer'],
    ['Used for', 'Reference and teaching', 'The foundation of the modern internet'],
])

w9_tcpudp = tbl(['', 'TCP (connection-oriented)', 'UDP (connectionless)'], [
    ['Set-up', '<b>Three-way handshake</b> first', 'None. Just sends datagrams to the address'],
    ['State', 'Keeps a connection state', 'No state; every message stands alone'],
    ['Reliability', 'Acknowledges, resends lost packets, full error checking', 'Lost packets are not resent; minimal error checking'],
    ['Order', 'Guaranteed in order', 'May arrive out of order'],
    ['Speed', 'Slower (more overhead), but reliable', 'Faster (low overhead)'],
    ['Use it for', 'Web, email, file transfer, financial records', 'Streaming, online gaming, VoIP, live stock prices'],
    ['Slide example (HQ and a branch office)', 'HQ confirms the branch is ready before sending financial records', 'HQ broadcasts stock prices with no confirmation'],
])

w9_encap = tbl(['Layer', 'What it adds', 'Name of the bundle'], [
    ['Application', 'The HTTP data: the web page itself (kilobytes)', 'User data'],
    ['Transport', 'Cuts the data into pieces and puts a <b>TCP header (20 bytes)</b> on each', 'TCP segment'],
    ['Internet', 'Puts an <b>IP header (20 bytes)</b> in front of each segment', 'IP datagram (46 to 1500 bytes)'],
    ['Network Access', 'Wraps it in an <b>Ethernet header (14 bytes)</b> and <b>trailer (4 bytes)</b>', 'Ethernet frame'],
])

w9_https = tbl(['', 'HTTP', 'HTTPS'], [
    ['URL starts with', '<code>http://</code>', '<code>https://</code>'],
    ['Security', 'Unsecured', 'Secured: data is <b>encrypted before sending</b>'],
    ['Port', '<b>80</b>', '<b>443</b>'],
    ['SSL certificate', 'Not needed', 'Needed, and it must be <b>signed by a CA</b> (certificate authority)'],
    ['Validation', 'None', 'At least <b>domain validation</b>; some certificates also need legal documents'],
])

w9_markup = tbl(['', 'HTML', 'DHTML', 'XHTML'], [
    ['What it is', 'The main structure of a website: tables, divisions, headings, text', '<b>Not</b> a language. A name for making pages dynamic and interactive', 'HTML that follows the strict rules of XML'],
    ['Built from', 'Predefined tags', 'HTML + CSS + DOM + JavaScript (Microsoft, IE 4, 1997)', 'XML rules: case-sensitive, everything closed and quoted'],
    ['Pages', 'Static; no server-side script; no database', 'Dynamic; needs a database', 'Strict, well-structured documents'],
    ['File', '.html or .htm', '.dhtm', '-'],
])

xhtml_rules = boxes([
    ('Mandatory', '<code>&lt;!DOCTYPE&gt;</code>, the <code>xmlns</code> attribute on <code>&lt;html&gt;</code>, and <code>&lt;html&gt;</code>, <code>&lt;head&gt;</code>, <code>&lt;title&gt;</code>, <code>&lt;body&gt;</code>.'),
    ('Closed and nested', 'Every element must be closed and properly nested.'),
    ('Lowercase', 'Element names and attribute names in lowercase.'),
    ('Quoted', 'Attribute values always in quotes.'),
    ('No minimising', 'Attribute minimisation is forbidden (write the value out in full).'),
])

xml_traits = boxes([
    ('Customisable tags', 'You invent your own tags, so XML fits any domain.'),
    ('Structured data', 'A tree: elements nested inside elements.'),
    ('Human-readable', 'Plain text files.'),
    ('Self-descriptive', 'The tags say what the data inside them is.'),
    ('Platform independent', 'Works across platforms and languages, so it is good for data exchange.'),
], 'quality')

w9_static = tbl(['', 'Static web site', 'Dynamic web site'], [['Made of', 'Documents stored on a server (plain text or HTML, images, ...)', 'Pages created at runtime from the user\'s request'], ['Functionality', 'Lower', 'Higher: e.g. online ordering, which involves many tasks'], ['Example (my own; the slide leaves "Example?" blank)', 'This StoryMode site: plain HTML files on GitHub Pages', 'An online shop checkout such as Shopee']])

w9_visual = f'''
  <h3>A protocol has three elements</h3>
  {three([('Syntax', 'What the objects or variables are called: the format of the data.'), ('Semantics', 'The control messages to send, the actions to take and the responses to return.'), ('Timing', 'The order in which events happen.')])}
  <p class="small">Memory hook from the slide: <b>SST</b>. A network protocol is the set of rules for exchanging data between computers. It answers three questions: how to <b>find</b> a computer (DNS, IP address), how to <b>send data</b> back and forth (TCP/UDP), and how to send <b>formatted messages</b> for one application (HTTP for the web, e.g. GET and POST).</p>
  <h3>The 8 key protocols, one job each</h3>
  {w9_protocols}
  <h3>The TCP/IP stack: four layers, three addresses</h3>
  <p class="small">The slide's question: <i>which layer generates which type of address?</i> The slide's own diagram gives the answer in the third column.</p>
  {w9_stack}
  <div class="callout trap"><b>Slide typo.</b> Two slides write UDP as "User <i>Diagram</i> Protocol". The right name is <b>User Datagram Protocol</b> (another slide spells it correctly).</div>
  <h3>OSI vs TCP/IP</h3>
  {w9_osi}
  <h3>TCP shakes hands first, UDP just sends</h3>
  {pipe([('SYN', 'The client sends a synchronisation request to the server.'), ('SYN-ACK', 'The server acknowledges the request.'), ('ACK', 'The client confirms the acknowledgement. Now data can flow.')], 'TCP three-way handshake')}
  {w9_tcpudp}
  <h3>How one web page travels down the layers</h3>
  <p class="small">Each layer wraps what it gets from the layer above in its own header. Redrawn from the slide's layered-protocol figure; the byte sizes are the ones on that figure.</p>
  {w9_encap}
  <h3>HTTP: four facts</h3>
  {boxes([('Purpose', 'Rules first designed to transmit hypermedia.'), ('Any file', 'Supports sending any file type.'), ('Scope', 'Covers all possibilities for transferring hypermedia.'), ('One transaction', 'A simple exchange between two computers, in four steps (below).')])}
  {pipe([('Connect', 'Establish a connection.'), ('Request', 'Ask for the document to be sent.'), ('Send', 'The server sends the document.'), ('Close', 'Close the connection.')], 'An HTTP transaction in four steps')}
  {w9_static}
  <h3>HTTP vs HTTPS</h3>
  {w9_https}
  <h3>Getting HTTPS</h3>
  <p class="small">The slides show two routes. <b>Free hosting</b> (Heroku, GitHub Pages, Hostinger, Netlify, Wix, Firebase) gives you HTTPS already: "solved". On <b>your own dedicated server</b> you set it up yourself:</p>
  <ol class="steps7">
    <li><b>Select a certificate and domain</b> (a 90-day or a 1-year certificate).</li>
    <li><b>Generate a CSR and validate</b> the domain (CSR = certificate signing request).</li>
    <li><b>Certificate issued.</b> You download a ZIP with <code>certificate.crt</code>, <code>ca_bundle.crt</code> and <code>private.key</code>.</li>
    <li><b>Upload</b> the certificate files to the server, typically <code>/etc/ssl/</code>, and the key to <code>/etc/ssl/private/</code>.</li>
    <li><b>Find the Apache config.</b> On CentOS: <code>/etc/httpd/conf/httpd.conf</code> (every <code>*.conf</code> file is read) and <code>/etc/httpd/conf.d/ssl.conf</code>. Back up the file first.</li>
    <li><b>Configure the virtual host:</b> <code>SSLEngine on</code>, <code>SSLCertificateFile</code>, <code>SSLCertificateKeyFile</code>, <code>SSLCertificateChainFile</code>.</li>
    <li><b>Save, restart and check:</b> <code>apachectl restart</code>, then open the site with <code>https://</code>.</li>
  </ol>
  <h3>HTML, DHTML, XHTML</h3>
  {w9_markup}
  <h3>XHTML's strict rules</h3>
  {xhtml_rules}
  <h3>XML: the five traits</h3>
  <p class="small">XML (eXtensible Markup Language) stores and carries data between systems in a structured, human-readable way.</p>
  {xml_traits}
  <div class="callout"><b>Why learn old tech?</b> XHTML is rarely used for new projects, but banking, healthcare and government systems still run on it, and its rules teach clean, standards-compliant code. JSON is now more common for APIs, but XML is still used for back-end systems, RSS feeds, configuration files and enterprise data exchange.</div>'''

w9_terms = terms([
    ('Protocol', 'Rules for exchanging data between computers. Three elements: <b>syntax, semantics, timing</b>.'),
    ('Packet', 'A small piece of a message sent over the network (Ethernet or 802.11).'),
    ('IP', 'Addresses and routes packets (Internet layer, logical address).'),
    ('TCP', 'Reliable, ordered, error-checked delivery after a <b>three-way handshake</b> (Transport layer).'),
    ('UDP', 'User Datagram Protocol: no handshake, no resend, fast (Transport layer).'),
    ('DNS', 'Turns domain names into IP addresses.'),
    ('DHCP / ICMP', 'DHCP hands out IP addresses automatically. ICMP reports errors and runs <code>ping</code>.'),
    ('OSI model', 'A 7-layer conceptual model from ISO, used for reference and teaching.'),
    ('HTTP', 'The protocol for moving hypermedia; one transaction = connect, request, send, close. Port 80.'),
    ('HTTPS', 'HTTP with encryption, a CA-signed SSL certificate and domain validation. Port 443.'),
    ('CA', 'Certificate authority: the body that signs SSL certificates.'),
    ('Static vs dynamic site', 'Static: stored documents. Dynamic: built at runtime from the user\'s request.'),
    ('DHTML', 'Not a language: HTML + CSS + DOM + JavaScript to make pages dynamic.'),
    ('XHTML', 'HTML written under XML\'s strict rules.'),
    ('XML', 'A markup language with your own tags, for storing and carrying data.'),
])

w9_boss = qa('The slide asks: which TCP/IP layer generates which type of address? Also give the letter analogy for each layer.',
 tbl(['Layer', 'Address', 'Analogy'], [['Application', 'none of the three', 'Writing the letter'], ['Transport', 'Port address', 'Making sure it reaches the recipient'], ['Internet', 'Logical address (IP)', 'Deciding the delivery route'], ['Network Access', 'Physical address', 'The vehicle delivering the letter']]) +
 '<p class="hook">Port = Transport. Logical = Internet. Physical = Network Access.</p>', 1) + \
 qa('TCP or UDP? (a) a bank sending transaction records, (b) a live stock-price ticker, (c) voice chat in an online game, (d) sending an email. Justify each.',
 '''<ul><li><b>(a) TCP.</b> Records must not be lost and must arrive in order; TCP acknowledges and resends.</li>
<li><b>(b) UDP.</b> Prices change every second. Speed matters more than a missing update (the slide's HQ example).</li>
<li><b>(c) UDP.</b> Real-time; a resent old packet is useless, low overhead keeps the delay down (gaming and VoIP are the slide's UDP uses).</li>
<li><b>(d) TCP.</b> Email is a slide example of TCP use: the message must arrive whole.</li></ul>''', 2) + \
 qa('A student types <code>http://shop.example.com</code> and pays for an order. Name the protocols involved in order, and say why the shop should use HTTPS.',
 '''<p class="small">My own walk-through, built from the protocols on the slides.</p>
<ol><li><b>DHCP</b> already gave the laptop its IP address.</li><li><b>DNS</b> turns shop.example.com into the server's IP address.</li>
<li><b>TCP</b> opens a connection with the three-way handshake (SYN, SYN-ACK, ACK); <b>IP</b> routes the packets.</li>
<li><b>HTTP</b> sends the request (GET for the page, POST for the payment form) and gets the page back.</li></ol>
<p><b>Why HTTPS:</b> plain HTTP on port 80 sends the card details unencrypted. HTTPS encrypts data before sending (port 443) and proves the domain with a CA-signed certificate.</p>''', 3) + \
 qa('Find the XHTML rule each part breaks: <code>&lt;HTML&gt;&lt;body&gt;&lt;p class=intro&gt;Hello&lt;br&gt;&lt;/body&gt;&lt;/HTML&gt;</code>',
 '''<ul><li>No <code>&lt;!DOCTYPE&gt;</code> and no <code>xmlns</code> on <code>&lt;html&gt;</code>: both mandatory.</li>
<li><code>&lt;head&gt;</code> and <code>&lt;title&gt;</code> are missing: mandatory.</li>
<li><code>HTML</code> in capitals: elements must be lowercase.</li>
<li><code>class=intro</code>: attribute values must be quoted.</li>
<li><code>&lt;p&gt;</code> and <code>&lt;br&gt;</code> are never closed: every element must be closed (<code>&lt;br /&gt;</code>).</li></ul>
<p class="small">The example snippet is my own; the rules are the slide's.</p>''', 4)

# ---------------------------------------------------------------- week 10 monday
w10_cs = tbl(['', 'Client-side', 'Server-side'], [
    ['Runs', 'In the user\'s browser', 'On a remote server'],
    ['Purpose', 'User interface, display, interactivity', 'Requests, business logic, database work'],
    ['Typical tasks', 'Rendering pages, form validation, animations', 'Logging users in, storing and fetching data, building dynamic content'],
    ['Languages', 'HTML, CSS, JavaScript', 'PHP, Python, Java, Ruby, Node.js'],
    ['Output', 'Static or dynamic content for the user', 'Processed data sent to the client (JSON, HTML)'],
])

w10_fw = tbl(['', 'Framework', 'Raw development'], [
    ['Speed', 'Faster: pre-built components', 'Slower: everything from scratch'],
    ['Structure', 'Standard structure (e.g. MVC)', 'None set; can get messy'],
    ['Security', 'Tools to handle vulnerabilities', 'You write security features by hand'],
    ['Learning curve', 'Steeper, but worth it for large projects', 'Easier to start, harder to maintain'],
])

w10_arch = '''<div class="cards3">
<div class="c"><h4>Monolithic</h4><p>A single-tier application: user interface, business logic and data-access layer sit in <b>one unit</b> over one database.</p><p class="eg">Traditional PHP websites</p></div>
<div class="c"><h4>Microservices</h4><p>The application is split into <b>small services that are deployed on their own</b>. The user interface calls each one; each has its own database.</p><p class="eg">Amazon, Netflix, Uber. Amazon's web of services is nicknamed "the Death Star".</p></div></div>'''

w10_cm = tbl(['', 'Controller', 'Middleware'], [
    ['Main role', 'Business logic; coordinates the Model and the View', 'Pre- or post-processing of requests and responses'],
    ['Place in the flow', 'After the middleware', 'Before (or after) the controller'],
    ['Examples', 'Validating a login form, fetching user data, choosing which view to show', 'Checking the user is logged in, logging request details, validating API tokens'],
    ['Scope', 'One feature or module (e.g. LoginController)', 'Cross-cutting: the whole app (e.g. authentication)'],
])

w10_visual = f'''
  <h3 class="part">Part 1 · Server-side technologies <small>(Monday lecture)</small></h3>
  <h3>What server-side technology does</h3>
  {three([('Process requests', 'Take what the user sent, e.g. a login form.'), ('Manage databases', 'Query and update the stored data.'), ('Generate responses', 'Send back a page or data for the client.')])}
  <h3>Client-side vs server-side</h3>
  {w10_cs}
  <h3>How one request works</h3>
  {pipe([('Request', 'The browser (front end) sends a request, e.g. a login form.'), ('Logic', 'The server (back end) runs the business logic.'), ('Database', 'The server queries or updates the database.'), ('Response', 'The server sends back a dynamic page or JSON.')], 'Request and response between front end and back end')}
  <h3>Frameworks: a skeleton you fill in</h3>
  <p class="small">A framework is pre-written code, tools and libraries that give the app a structure. It defines the "skeleton"; you fill in your own logic.</p>
  {w10_fw}
  <h3>MVC: three parts, one job each</h3>
  {three([('Model', 'Data and business logic. Talks to the database. E.g. a Laravel "User" model fetches and stores user records.'), ('View', 'The presentation: builds the HTML, CSS or JSON the browser gets. E.g. a "User Profile View".'), ('Controller', 'The bridge: takes the request, picks the model and the view. E.g. a "User Controller" for login.')])}
  {pipe([('Visit', 'User opens example.com/profile.'), ('Controller', 'Receives the request and asks the Model for the user\'s data.'), ('Model', 'Fetches the data from the database.'), ('View', 'Shows the data as a web page.')], 'MVC example workflow')}
  <h3>Routing</h3>
  <p class="small">Routing matches a URL to a function or controller. It keeps the URL-to-code mapping simple and allows friendly URLs. <b>Dynamic routing</b> uses placeholders: <code>/user/{{id}}</code> matches <code>/user/123</code> and passes <code>123</code> to the controller.</p>
  <h3>Monolith or microservices?</h3>
  {w10_arch}
  <h3>Middleware: the checkpoint at the door</h3>
  <p class="small">Middleware sits between the request and the response and does repeated jobs in one place: <b>authentication</b> (is the user logged in?), <b>logging</b> (track requests for analytics) and <b>data validation</b> (check inputs before processing). Redrawn from the slide's server diagram:</p>
  {pipe([('Request', 'The browser sends an HTTP request.'), ('Middleware', 'Functions that run before the router.'), ('Router', 'Sends the request to the right controller.'), ('Controller', 'Runs the app logic; gets data from the Model (which uses an ORM to reach the database) and from Services (email, third-party APIs).'), ('View', 'The controller loads the data into a view and sends the page back.')], 'Request flow through middleware, router, controller and view')}
  <div class="callout"><b>Slide analogy.</b> Middleware is the <b>security checkpoint</b> at a building's entrance: only valid requests get in. The controller is the <b>receptionist</b> who handles the visitor and sends them to the right department (Model or View).</div>
  {w10_cm}
  <div class="callout trap"><b>Watch the wording.</b> The MVC slide puts business logic in the <b>Model</b>, but the slide's ride-hailing answer says "business logic in the <b>Controller</b>", and the comparison table says the controller "handles business logic". Also, "data validation" is listed under middleware while "validating a login form" is listed under the controller. My reading: middleware does the generic check for every request; the controller does the checks that belong to one feature.</div>'''

w10_terms = terms([
    ('Server-side technology', 'The back end: processes requests, manages databases, generates responses.'),
    ('Framework', 'Pre-written code, tools and libraries that give an app its skeleton.'),
    ('MVC', 'Model-View-Controller: a design pattern that splits an app into data (Model), presentation (View) and the bridge (Controller).'),
    ('Routing', 'Matching a URL to a function or controller. Dynamic routes have placeholders like <code>/user/{id}</code>.'),
    ('Monolithic architecture', 'One single-tier unit holding all the logic. E.g. traditional PHP sites.'),
    ('Microservices', 'Small services, each deployed and scaled on its own. E.g. Amazon, Netflix, Uber.'),
    ('Middleware', 'A gatekeeper between request and response for cross-cutting jobs: authentication, logging, validation.'),
    ('ORM', 'The layer the Model uses to fetch data from the database (shown on the slide diagram).'),
])

w10_boss = qa('(Slide question, 5 + 5 marks) A startup is building a ride-hailing platform like Uber for millions of users: user management, ride booking, location tracking, payments and notifications. It cares about scalability, maintainability and team work. Propose an architecture and justify it.',
 '''<p class="small">This is the model answer given on the slide.</p>
<ul><li><b>Microservices:</b> split into independent services (User Management, Ride Booking, Location Tracking, Payments, Notifications). Each is deployed, scaled and maintained on its own.</li>
<li><b>MVC inside each service:</b> e.g. User Management uses MVC internally. Separating data (Model), logic (Controller) and responses (View) keeps it maintainable.</li>
<li><b>Team collaboration:</b> one team per service, fewer code conflicts, faster work. The Notifications team can add features without touching Ride Booking.</li>
<li><b>Future expansion:</b> new services (e.g. loyalty rewards) are added as new microservices without disrupting the others, thanks to loose coupling.</li></ul>''', 1) + \
 qa('Trace a request to <code>example.com/user/123</code> through the server. Name each part and what it does.',
 '''<p class="small">My own trace, joining the routing, middleware and MVC slides.</p>
<ol><li><b>Middleware</b> checks the user is logged in, logs the request and validates the input.</li>
<li><b>Router</b> matches <code>/user/{id}</code> and passes <code>123</code> to the UserController.</li>
<li><b>Controller</b> asks the Model for user 123.</li><li><b>Model</b> fetches the row from the database.</li>
<li><b>View</b> formats the profile, and the controller sends it back as HTML (or JSON).</li></ol>''', 2) + \
 qa('Controller or middleware? (a) check the user is logged in, (b) log every request, (c) fetch a user\'s order history, (d) validate an API token, (e) decide which page to show after login.',
 '''<ul><li><b>(a) Middleware</b>: authentication is cross-cutting.</li><li><b>(b) Middleware</b>: logging.</li>
<li><b>(c) Controller</b>: feature-specific, coordinates with the Model.</li><li><b>(d) Middleware</b>: the slide's own example.</li>
<li><b>(e) Controller</b>: "deciding which view to display" is a controller job.</li></ul>''', 3) + \
 qa('Your team of six must build a large student portal in eight weeks. Framework or raw code? Use the slide\'s four aspects.',
 '''<p><b>Framework.</b> Speed: pre-built parts save time. Structure: MVC keeps six people's code consistent. Security: built-in tools against common vulnerabilities. Learning curve: steeper, but the slide says it is worth it for large projects; raw code is easy to start but hard to maintain.</p>''', 4)

# ---------------------------------------------------------------- week 10 tuesday
w10t_tech = tbl(['Technique', 'Where the data lives', 'Good', 'Bad or when to avoid'], [
    ['<b>Session object</b>', 'Server. Key-value pairs for one user', 'Server keeps control; simple (ASP.NET, PHP); good for traditional apps, intranets, small to medium sites, prototypes, learning', 'Cloud-native apps, microservices and APIs that need to be stateless; high scalability. Use Redis or a database as a shared store, or JWT'],
    ['<b>URL rewriting</b>', 'In the URL itself', 'Friendly URLs; stops unwanted inline linking; hides how the site works; URLs survive a change of technology', 'Messy with lots of data; URL length limits; ambiguous (which is the month?); every link must be generated per session (the major drawback)'],
    ['<b>Hidden form fields</b>', 'An invisible input inside a form', 'Sent with the request as a parameter on Submit; read by server code', 'The slides list no pros or cons'],
    ['<b>Cookies</b>', 'A small name-value text file on the client', 'Exchange session IDs easily; little effort (only the ID is sent); track visits in server logs; trace the same client-browser pair', 'Users can switch cookies off; stored data is a target for hackers'],
    ['<b>Token-based authentication</b>', 'The client stores a token', 'Secure and stateless; used by web apps, REST APIs and microservices', 'Choose the storage with care (see below)'],
])

w10t_jwt = tbl(['', 'JWT (JSON Web Token)', 'Opaque token'], [['What it is', 'A JSON token sent with a <b>digital signature</b> (e.g. header <code>{"alg": "RS256", "typ": "JWT"}</code>, then encoded)', 'A random, unique string from the authorisation server'], ['Carries user info?', 'Yes: it can carry information between parties', '<b>No.</b> So the resource server cannot make an authorisation decision from the token alone']])

w10t_visual = f'''
  <h3>The problem: HTTP forgets you</h3>
  <p class="small">HTTP is <b>connectionless</b> (no dedicated connection) and <b>stateless</b> (no memory of earlier requests). Many clients hit one server, and it cannot tell one request from the next. An e-commerce site (the slide shows Malaysia's top five: Shopee, Lazada, PGMall, Zalora, TikTok Shop) needs to pass a lot of data back and forth many times, so it needs <b>session management</b>: keeping the session's data intact so it can be reused, while the user is logged in.</p>
  <h3>Three things a session does</h3>
  {three([('Store preferences', 'Remember settings the user chose.'), ('Maintain virtual lists', 'A shopping cart that survives page changes.'), ('Track pages and their order', 'Know where the user has been.')])}
  <h3>Five techniques</h3>
  {w10t_tech}
  <h3>Session object in code (from the slides)</h3>
  <p class="small"><b>ASP.NET</b> stores the name typed in a textbox, writes it back on the page, then hides the form controls:</p>
  <pre class="code"><code>Session["Name"] = txtName.Text;      // store
Response.Write(Session["Name"]);     // retrieve</code></pre>
  <p class="small"><b>PHP</b> serialises an object before storing it and unserialises it when reading it back:</p>
  <pre class="code"><code>session_start();
$_SESSION['sample'] = serialize($object);       // store
$object = unserialize($_SESSION['sample']);     // retrieve</code></pre>
  <h3>URL rewriting examples</h3>
  <ul class="small"><li>Java adds a session ID when cookies are not supported: <code>index.jsp</code> becomes <code>index.jsp;jsessionid=xyc</code>.</li>
  <li>Friendlier URLs: <code>/Blogs/Posts.php?Year=2006&amp;Month=12&amp;Day=10</code> becomes <code>/Blogs/2006/12/10/</code>, and <code>/wiki/index.php?title=Page_title</code> becomes <code>/Page_title</code>.</li></ul>
  <h3>Cookies: three examples from the slide</h3>
  {boxes([('Name cookie', 'First visit: type your name. Next visit: "Welcome Ahmad!"'), ('Password cookie', 'First visit: type a password. Next visit: it is read from the cookie.'), ('Date cookie', 'Next visit: "Your last visit was on Tuesday August 11, 2024!"')])}
  <p class="small">Cookies are made by the web server, sent in the <b>HTTP response header</b>, stored by the browser, and sent back to that server with every request. They can be "permanent". <span class="note">My own caution: the password cookie is exactly the kind of stored data the "attack point" disadvantage warns about.</span></p>
  <div class="callout trap"><b>Famous case.</b> In 2017 Yahoo! reported that <b>32 million accounts</b> were accessed through a cookie-based attack during 2015 and 2016.</div>
  <h3>Token-based authentication: the five steps</h3>
  {pipe([('Login', 'The client sends username and password to a login endpoint.'), ('Issue', 'If valid, the server returns a token: a JWT or an opaque token.'), ('Store', 'The client keeps it: localStorage, sessionStorage, an HTTP-only cookie (server-managed), or in memory (short-lived tokens only).'), ('Send', 'For protected routes the client sends <code>Authorization: Bearer &lt;token&gt;</code>.'), ('Verify', '<b>Middleware</b> checks the token on every request and allows or denies access.')], 'Token-based authentication workflow')}
  {w10t_jwt}
  <h3>So which one to choose? Or a combination?</h3>
  <p class="small">The slides end on this question and give no answer. <span class="note">My own answer, from the slides' "when to use" notes:</span></p>
  <ul class="small"><li><b>Small, traditional server-rendered site</b> (blog, internal tool, small shop): a session object, with a cookie carrying only the session ID.</li>
  <li><b>APIs, single-page apps, microservices, load-balanced cloud apps:</b> stateless tokens (JWT) checked by middleware, or a shared session store such as Redis.</li>
  <li><b>Cookies switched off:</b> URL rewriting (<code>jsessionid</code>) as the fallback.</li>
  <li><b>A multi-step form:</b> hidden form fields carry earlier steps' values to the next request.</li>
  <li>So in practice: a <b>combination</b>.</li></ul>'''

W10_PART2 = f'''
  <h3 class="part">Part 2 · Session management <small>(Tuesday lecture)</small></h3>
  <div class="mm-wrap" tabindex="0" role="group" aria-label="Scrollable mind map"><p class="hint">Swipe sideways to see the whole map</p>{MAP10_SESSION}</div>
  {w10t_visual}'''

w10t_terms = terms([
    ('Connectionless', 'HTTP keeps no dedicated connection between requests.'),
    ('Stateless', 'HTTP has no memory: each request is new to the server.'),
    ('Session management (session tracking)', 'Keeping a session\'s data intact so it can be reused while the user is logged in.'),
    ('Session object', 'Server-side store of key-value pairs for one user.'),
    ('URL rewriting', 'Putting session data as parameters in the URL.'),
    ('Hidden form field', 'An invisible form input whose value goes to the server as a request parameter.'),
    ('Inline linking', 'Showing a resource (e.g. an image) hosted on another server, via an absolute URL.'),
    ('Cookie', 'Small name-value text file on the client, set in the HTTP response header and sent back with each request.'),
    ('Token-based authentication', 'Stateless way to check who is calling: login, issue, store, send (Bearer), verify.'),
    ('JWT', 'JSON Web Token: signed JSON that carries information.'),
    ('Opaque token', 'Random string with no user information in it.'),
])

w10t_boss = qa('Why can\'t a shopping cart on Shopee work with plain HTTP alone? Name the two properties and the three session functions that fix it.',
 '''<p>HTTP is <b>connectionless</b> and <b>stateless</b>: after each request the server forgets the user, so the cart would be empty on the next page. A session fixes it by <b>storing preferences</b>, <b>maintaining virtual lists</b> (the cart) and <b>tracking the pages visited and their order</b>.</p>''', 5) + \
 qa('Pick a technique: (a) the Uber-style microservices app from Part 1, (b) a small PHP blog\'s admin login, (c) a Java site where the user has switched cookies off, (d) a three-page sign-up form.',
 '''<p class="small">My reasoning, using the slides' "when to use" and "when to avoid" lists.</p>
<ul><li><b>(a) Token-based (JWT).</b> Microservices need statelessness; middleware in each service verifies the token.</li>
<li><b>(b) PHP session object.</b> Small project, simplicity matters.</li>
<li><b>(c) URL rewriting.</b> Java adds <code>;jsessionid=...</code> when cookies are not supported.</li>
<li><b>(d) Hidden form fields</b> carry page 1 and 2 values to page 3 (or a session object).</li></ul>''', 6) + \
 qa('Give two advantages and two disadvantages of cookies, and the famous attack.',
 '''<ul><li><b>Advantages:</b> easy session tracking by exchanging a session ID; little effort since only the ID is sent; track visits in server logs; trace the same client-browser pair.</li>
<li><b>Disadvantages:</b> users can switch cookies off; stored data is a target for hackers.</li>
<li><b>Case:</b> Yahoo! (reported 2017): 32 million accounts accessed with a cookie-based attack in 2015 and 2016.</li></ul>''', 7) + \
 qa('Why can\'t a resource server make an authorisation decision from an opaque token, when it can from a JWT?',
 '''<p>An opaque token is just a random unique string: it carries <b>no identifiable user information</b>. A JWT is signed JSON that <b>carries</b> information, so the server can check the signature and read it.</p>''', 8)

# ---------------------------------------------------------------- story cards, cheat sheet, flashcards
story = [
 (1, 'Why Web Engineering exists', 'Web apps were built by informality, urgency, intuition and art, and most projects failed.',
  'Web Engineering: systematic, phased, planned, audited development.', 'It says how to work, not what to build.'),
 (2, 'Know what to build', 'The wrong thing gets built: "That\'s not what I asked for."',
  'Requirements Engineering: elicit, document, validate and verify, manage.', 'Right requirements can still be derailed by events.'),
 (3, 'Protect the plan', 'Staff leave, tech fails, scope creeps.',
  'Risk management: identify, analyse (P x I), plan, monitor.', 'Everything is still written in words, and words are ambiguous.'),
 (4, 'Draw it so nobody misreads it', 'Words are ambiguous (the watering can).',
  'Models: user, class, use case, sequence, prototype.', 'Models show structure, not how it feels to use.'),
 (5, 'Make it usable', 'A correct model can still be a confusing website.',
  'Design goals, quality attributes, interaction principles, interface workflow.', 'It has to reach users over a network. (Weeks 6 to 8 are not in your files.)'),
 (9, 'Get it across the network', 'A design is useless until it travels between very different computers.',
  'Protocols: TCP/IP layers, TCP vs UDP, HTTP and HTTPS, and markup languages (HTML, XHTML, XML).', 'HTTP only moves documents. Dynamic sites need code on the server.'),
 (10, 'Put logic on the server, then make it remember', 'Static pages cannot do online ordering, and HTTP forgets you after every request.',
  'Server-side tech (frameworks, MVC, routing, middleware), then session management (session object, URL rewriting, hidden fields, cookies, tokens).', 'Which session technique, or which combination? The slides leave it open.'),
]
story_html = '<ol class="story">' + ''.join(
    f'<li class="{META[n][1]}"><a href="#week-{n}"><span class="wk">{META[n][0]}</span><h3>{t}</h3>'
    f'<p><b>Problem</b>{p}</p><p><b>Fix</b>{s}</p><p class="but"><b>But then</b>{b}</p></a></li>' for n, t, p, s, b in story) + '</ol>'

numbers = [('84 · 79 · 63 · 53', 'Cutter: missed objectives, delays, overrun, missing features (%)'), ('4', 'solutions of Web Engineering'), ('3', 'parts of IEEE 610.12 requirement'),
           ('4', 'RE activities: elucidate, document, validate and verify, manage'), ('1-4 · 5-9 · 10-16 · 17-25', 'Low · Medium · High · Critical'), ('4', 'risk process steps'),
           ('4', 'strategies: avoid, mitigate, transfer, accept'), ('5', 'things to model: U-C-I-F-C'), ('7', 'design goals'), ('5', 'quality attributes'),
           ('3', 'interaction design questions'), ('7', 'interface workflow steps'),
           ('3', 'protocol elements: syntax, semantics, timing (SST)'), ('8', 'key protocols'), ('4 · 7', 'layers: TCP/IP · OSI'),
           ('3', 'address levels: port, logical, physical'), ('80 · 443', 'ports: HTTP · HTTPS'), ('14 · 20 · 20 · 4', 'bytes: Ethernet header, IP header, TCP header, Ethernet trailer'),
           ('46-1500', 'bytes of IP datagram inside one Ethernet frame'), ('3', 'steps of the TCP handshake: SYN, SYN-ACK, ACK'), ('4', 'steps of an HTTP transaction'),
           ('3', 'MVC parts'), ('3', 'session functions'), ('5', 'session techniques'), ('5', 'token workflow steps'), ('32 million', 'Yahoo! accounts hit by a cookie attack')]
numbers_html = '<ul class="nums">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in numbers) + '</ul>'

traps = [
 '<b>Agile "informal methods"</b> vs Week 1 "informality": Agile is controlled by constant customer contact and small increments.',
 '<b>Validation</b> = right thing. <b>Verification</b> = done correctly.',
 '<b>Probability</b> is how likely, not when.',
 '<b>Transfer</b> = share the risk. <b>Accept</b> = monitor it.',
 '<b>Use case</b> = what users can do. <b>Sequence</b> = what happens, in order. <b>Class</b> = what it is made of.',
 '<b>Configuration</b> is only a think-tank in Week 4; the detail is Week 6.',
 '<b>Efficiency</b> principle = the user\'s efficiency.',
 'The principles slide shows <b>Communication</b> twice; count 13 distinct principles.',
 '<b>UDP</b> = User <b>Datagram</b> Protocol (two slides say "Diagram").',
 '<b>Port</b> address = Transport. <b>Logical</b> = Internet. <b>Physical</b> = Network Access.',
 'HTTPS needs a <b>CA-signed</b> SSL certificate and at least <b>domain validation</b>; HTTP needs neither.',
 '<b>DHTML</b> is not a markup or programming language.',
 'XHTML: attribute minimisation is <b>forbidden</b>; DOCTYPE, xmlns, html, head, title, body are <b>mandatory</b>.',
 'Business logic: the MVC slide says <b>Model</b>, the Uber answer says <b>Controller</b>. Know both.',
 'Middleware comes <b>before</b> the controller and is <b>cross-cutting</b>; the controller is feature-specific.',
 'An <b>opaque token</b> carries no user information; a <b>JWT</b> does, with a signature.',
]
traps_html = '<ul class="traps">' + ''.join(f'<li>{t}</li>' for t in traps) + '</ul>'

cards = [
 ('Cutter (2000) failure numbers', '84% failed business objectives<br>79% schedule delays<br>63% budget overrun<br>53% lack of functionality'),
 ('Web Engineering solves failure with...', 'Clearly defined goals and objectives. Systematic, phased development. Careful planning. Iterative and continuous auditing.'),
 ('Murugesan 1999 definition', 'Scientific, engineering and management principles plus systematic approaches to develop, deploy and maintain high-quality web systems.'),
 ('IEEE 610.12: a requirement is...', '1) a condition or capability that solves a user\'s problem; 2) must be met for a formal agreement; 3) a documented representation of both.'),
 ('4 core activities of RE', 'Elucidation, Documentation, Validation and Verification, Management.'),
 ('Validation vs verification', 'Validation: the RIGHT thing? Verification: done CORRECTLY?'),
 ('Risk score and levels', 'Score = Probability x Impact (1-5 each). 1-4 Low, 5-9 Medium, 10-16 High, 17-25 Critical.'),
 ('4 risk response strategies', 'Avoid (eliminate), Mitigate (reduce), Transfer (share), Accept (monitor).'),
 ('3 types of risk', 'Operational or Management, Technical, Project Scope.'),
 ('4 steps of risk management', 'Identification, Analysis, Planning, Monitoring and Control.'),
 ('5 things to model', 'Users, Content, Interaction, Functionality, Configuration (U-C-I-F-C).'),
 ('Class diagram to database', 'Classes become tables, attributes become columns, relationships become primary and foreign keys.'),
 ('7 design goals', 'Simplicity, Consistency, Identity, Robustness, Navigability, Visual Appeal, Compatibility.'),
 ('5 quality attributes', 'Usability, Functionality, Reliability, Efficiency, Maintainability.'),
 ('3 interaction design questions', 'Where am I? What can I do now? Where have I been / where am I going?'),
 ('3 elements of a protocol', 'Syntax (names, formats), Semantics (messages, actions, responses), Timing (order of events).'),
 ('8 key protocols', 'TCP/IP, HTTP/HTTPS, DNS, FTP, SMTP, IMAP/POP3, DHCP, ICMP.'),
 ('TCP/IP layers and addresses', 'Application. Transport (port). Internet (logical). Network Access (physical).'),
 ('TCP three-way handshake', 'SYN (client asks), SYN-ACK (server acknowledges), ACK (client confirms).'),
 ('TCP vs UDP', 'TCP: connection, reliable, ordered, slower (web, email, files). UDP: no connection, fast, may lose or reorder (streaming, gaming, VoIP).'),
 ('HTTP vs HTTPS', 'HTTPS: encrypted, port 443 (HTTP 80), needs a CA-signed SSL certificate and domain validation.'),
 ('HTML vs DHTML vs XHTML', 'HTML: structure, static. DHTML: HTML+CSS+DOM+JS, dynamic, not a language. XHTML: HTML under XML rules.'),
 ('5 traits of XML', 'Customisable tags, structured data, human-readable, self-descriptive, platform independent.'),
 ('MVC', 'Model: data and DB. View: what the user sees. Controller: takes the request, picks model and view.'),
 ('Monolith vs microservices', 'Monolith: one unit (traditional PHP). Microservices: small, independently deployable services (Amazon, Netflix, Uber).'),
 ('Middleware does...', 'Authentication, logging, data validation, before the controller.'),
 ('Why sessions?', 'HTTP is connectionless and stateless. Sessions store preferences, maintain virtual lists, track pages and order.'),
 ('5 session techniques', 'Session object, URL rewriting, hidden form fields, cookies, token-based authentication.'),
 ('Token workflow', 'Login, server issues token (JWT or opaque), client stores it, sends Bearer token, middleware verifies.'),
]
cards_html = '<div class="cards" id="cards">' + ''.join(
    f'<div class="fc"><button class="card" type="button" aria-pressed="false"><span class="front">{q}</span><span class="back">{a}</span></button>'
    f'<button class="known" type="button" data-card="c{i + 1}" aria-pressed="false">I know this</button></div>' for i, (q, a) in enumerate(cards)) + '</div>'

# ---------------------------------------------------------------- page
CSS = open(os.path.join(HERE, 'style.css')).read() + open(os.path.join(HERE, 'bigp.css')).read() + open(os.path.join(HERE, 'engage.css')).read()
JS = open(os.path.join(HERE, 'script.js')).read() + open(os.path.join(HERE, 'engage.js')).read()

weeks_html = ''.join([
    week(1, 'Why Web Engineering exists', 'w1', 'Chaos meets discipline.',
         psn('Ad-hoc, intuition-driven web projects fail: 84% miss business goals.', 'Web Engineering: scientific, engineering and management principles with systematic, phased, audited development.', 'A discipline is not a plan. What exactly should we build?'),
         w1_visual, w1_terms, w1_boss),
    week(2, 'Requirements Engineering', 'w2', 'Agree on the right thing before building it.',
         psn('The wrong thing gets built: "That\'s not what I asked for."', 'Elicit and negotiate, document, validate and verify, manage change. Use Agile because change is constant.', 'Even right requirements can be derailed by people, technology and scope.'),
         w2_visual, w2_terms, w2_boss),
    week(3, 'Managing Risks', 'w3', 'Find what could go wrong, rank it, prepare.',
         psn('Staff leave, tech fails, scope creeps. Plans get derailed.', 'Identify, analyse (Probability x Impact), plan a response, monitor.', 'It is all still in words, and words are ambiguous.'),
         w3_visual, w3_terms, w3_boss),
    week(4, 'Modelling Web Applications', 'w4', 'Replace ambiguous words with shared pictures.',
         psn('A watering can "that fills 1 litre and has sprinkles" can be drawn a hundred ways.', 'Model users, content, interaction, functionality, configuration with user, class, use case, sequence diagrams and a prototype.', 'Models show what the system is and does, not how it feels to use.'),
         w4_visual, w4_terms, w4_boss),
    week(5, 'Web Application Design', 'w5', 'Turn a correct model into something people can use.',
         psn('A correct model can still be a confusing, inconsistent website.', 'Design goals, quality attributes, interaction principles and an interface design workflow.', 'It still needs somewhere to run: configuration (Week 6).'),
         w5_visual, w5_terms, w5_boss),
    week(9, 'Technologies for Web Applications I', 'w6', 'How the app reaches the user: protocols, HTTP and markup.',
         psn('A designed app must travel between very different computers. How do they agree on how to talk?', 'Protocols: the TCP/IP layers, TCP or UDP, HTTP and HTTPS, and markup languages for the pages and data.', 'HTTP only moves documents. A dynamic site like online ordering needs code running on the server.'),
         w9_visual, w9_terms, w9_boss),
    week(10, 'Technologies for Web Applications II', 'w7', 'Put the logic on the server, then make it remember the user.',
         psn('Static pages cannot handle logins or orders, and HTTP forgets the user after every request.', 'Part 1: server-side technology with frameworks, MVC, routing and middleware. Part 2: session management with session objects, URL rewriting, hidden fields, cookies and tokens.', 'Which session technique, or which combination? And cookies can be attacked.'),
         w10_visual + W10_PART2, w10_terms + w10t_terms, w10_boss + w10t_boss),
])

nav = '<a class="wx" href="#big-picture">Big picture</a>' + ''.join(f'<a class="{c}" href="#week-{n}">{l}</a>' for n, (l, c) in META.items()) + '<a class="wx" href="#cheat-sheet">Cheat sheet</a><a class="wx" href="#drill">Flashcards</a>'

PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CMT322 Web Engineering Notes</title>
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="icon" href="../favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=Caveat:wght@600&family=IBM+Plex+Mono:wght@500&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
</head>
<body>
<header class="hero">
  <a class="back" href="../">&larr; All subjects</a>
  <img class="subj" src="../assets/subjects/cmt322.svg" width="96" height="96" alt="">
  <p class="eyebrow">Web Engineering and Technologies · Test notes</p>
  <h1>Weeks 1 to 5, 9 and 10, as one story</h1>
  <p class="lead">Every week exists because the week before it wasn't enough. Read it as <b>problem, solution, new problem</b>, and the facts hang together. Every week ends with a <b>quick check</b>, a <b>"You're the engineer"</b> scenario, boss-fight questions and a <b>mock test</b>; your progress is saved in this browser.</p>
  <nav class="jump" aria-label="Jump to a section">{nav}</nav>
</header>
{progress_bar()}
<main>

<section id="big-picture" class="bigp wx">
  <h2 class="sec">Big picture: read this first</h2>
  <p class="headsup"><b>One question runs through the whole subject:</b> how do you build a web application so that it does not fail? Week 1 shows why web projects fail and what Web Engineering promises. Weeks 2 and 3 decide what to build and protect the plan. Weeks 4 and 5 turn the plan into models and then into a design people can use. Weeks 9 and 10 build it: protocols carry it across the network, the server runs its logic, and sessions make it remember the user. (Weeks 6 to 8 are not in your lecture folder.)</p>
  <h3>The chain: each week fixes a gap the last one left</h3>
  <ol class="chain c7">
    <li class="w1"><span class="tn">Week 1</span><b>Why Web Engineering exists</b><span class="kw">Ad-hoc builds fail; the four solutions; web vs desktop; front-end and back-end</span><span class="bridge">But a discipline does not say what to build &hellip;</span></li>
    <li class="w2"><span class="tn">Week 2</span><b>Requirements Engineering</b><span class="kw">Stakeholders; elicit, document, validate and verify, manage; Agile</span><span class="bridge">But even right requirements can be derailed &hellip;</span></li>
    <li class="w3"><span class="tn">Week 3</span><b>Managing Risks</b><span class="kw">Identify, analyse (P x I), plan, monitor; avoid, mitigate, transfer, accept</span><span class="bridge">But it is all still written in words &hellip;</span></li>
    <li class="w4"><span class="tn">Week 4</span><b>Modelling</b><span class="kw">User, class, use case and sequence diagrams; prototype; process model</span><span class="bridge">But models do not show how it feels to use &hellip;</span></li>
    <li class="w5"><span class="tn">Week 5</span><b>Web application design</b><span class="kw">Design goals, quality attributes, interaction design, interface workflow</span><span class="bridge">But it still has to reach users over a network &hellip; <small>(Weeks 6 to 8 not in your files)</small></span></li>
    <li class="w6"><span class="tn">Week 9</span><b>Technologies I</b><span class="kw">Protocols (SST); TCP/IP layers; TCP vs UDP; HTTP vs HTTPS; HTML, XHTML, XML</span><span class="bridge">But HTTP only moves documents &hellip;</span></li>
    <li class="w7"><span class="tn">Week 10</span><b>Server side and sessions</b><span class="kw">Frameworks; MVC; routing; microservices; middleware; session object, URL rewriting, hidden fields, cookies, tokens</span><span class="bridge">Open question: which session technique, or a combination?</span></li>
  </ol>

  <h3>How Week 1 connects to Week 10</h3>
  <p class="small">Week 1 promised to fix four failures (84% missed business objectives, 79% late, 63% over budget, 53% missing features) and named the front-end skills: <b>interaction design, UI design and interface programming</b>. It also compared web apps with desktop apps on traits such as content, aesthetics, security and performance. Week 5 is where those front-end skills become concrete rules: <b>design goals</b>, <b>quality attributes</b> (including maintainability, which Week 1 named as an aim), <b>interaction design</b> and a seven-step <b>interface workflow</b> that starts from Week 4's models. Week 1 also named the back-end skills: <b>logic programming, accessing the database and implementing security</b>. Weeks 9 and 10 deliver those: protocols and HTTPS, server-side logic with MVC and a database, and middleware, sessions and tokens for security. <span class="note">These links are my own summary.</span></p>
  <div class="promise tbl-wrap"><table><thead><tr><th>Week 1 raised &hellip;</th><th>Answered in &hellip;</th></tr></thead><tbody>
    <tr><td>Failure to meet business objectives (84%)</td><td><b>Week 2</b>: agree the requirements with stakeholders and validate them.</td></tr>
    <tr><td>Schedule delays (79%) and budget overrun (63%)</td><td><b>Week 3</b>: risk management protects timeline, budget and quality.</td></tr>
    <tr><td>Lack of functionality (53%)</td><td><b>Week 2</b> (functional requirements), <b>Week 4</b> (model the functionality), <b>Week 5</b> (the functionality quality attribute).</td></tr>
    <tr><td>Systematic, phased development</td><td><b>Week 4</b>: the Web Engineering process model, one increment at a time.</td></tr>
    <tr><td>Careful planning</td><td><b>Week 3</b>: risk planning, from risk to action.</td></tr>
    <tr><td>Iterative and continuous auditing</td><td><b>Week 2</b> (requirements management, Agile), <b>Week 4</b> (increments, prototype), <b>Week 5</b> (refine layout and screens).</td></tr>
    <tr><td>Front-end skills: interaction design, UI design</td><td><b>Week 5</b>: interaction design principles and the interface design workflow.</td></tr>
    <tr><td>Quality, maintainability, scalability</td><td><b>Week 5</b> (quality attributes), <b>Week 3</b> (protect the quality of the application), <b>Week 10</b> (MVC keeps code maintainable; microservices scale).</td></tr>
    <tr><td>Back-end skills: logic programming, accessing the database</td><td><b>Week 10</b>: server-side technology, the request cycle, MVC's Model talking to the database.</td></tr>
    <tr><td>Back-end skill: implementing security; the security trait</td><td><b>Week 9</b> (HTTPS), <b>Week 10</b> (authentication middleware, sessions, cookies, tokens).</td></tr>
    <tr><td>Network intensiveness trait</td><td><b>Week 9</b>: protocols and the TCP/IP layers.</td></tr>
    <tr><td>Web 1.0 static pages vs Web 2.0 dynamic content</td><td><b>Week 9</b>: static vs dynamic sites, HTML vs DHTML.</td></tr></tbody></table></div>

  <h3>Where the weeks sit in the process model</h3>
  <p class="small">Week 4 shows the Web Engineering process model. My mapping of the weeks onto it (the slides do not draw this link): requirements work belongs to communication, risk work to planning, models and design to modelling, protocols and server code to construction.</p>
  <ol class="pm">
    <li class="w2"><b>Communication</b><span class="wk2">Week 2</span></li>
    <li class="w3"><b>Planning</b><span class="wk2">Week 3</span></li>
    <li class="w4"><b>Modelling</b> (analysis + design)<br><span class="wk2">Weeks 4 and 5</span></li>
    <li class="w7"><b>Construction</b><span class="wk2">Weeks 9 and 10</span></li>
    <li class="later"><b>Deployment</b>configuration was Week 6 (not in your files); Week 9's HTTPS set-up touches it</li>
  </ol>

  <h3>Five threads that run through every week</h3>
  <p class="small">These links are my own summary of the slides, to show how the weeks connect. They are not slide text.</p>
  <div class="tbl-wrap"><table><thead><tr><th>Thread</th><th class="t1">Week 1</th><th class="t2">Week 2</th><th class="t3">Week 3</th><th class="t4">Week 4</th><th class="t5">Week 5</th><th class="t6">Week 9</th><th class="t7">Week 10</th></tr></thead><tbody>
    <tr><th>Process instead of improvisation</th><td>Informality, urgency and intuition replaced by systematic, phased work</td><td>Elicit, document, validate, manage</td><td>Identify, analyse, plan, monitor</td><td>Communication, planning, modelling, construction, deployment</td><td>A seven-step interface design workflow</td><td>Protocols are agreed rules: syntax, semantics, timing</td><td>Frameworks give a standard structure (MVC); tokens follow a fixed workflow: login, issue, store, send, verify</td></tr>
    <tr><th>Expect change</th><td>Iterative, continuous auditing</td><td>Requirements keep changing; Agile</td><td>Changing requirements are a project-scope risk</td><td>The prototype changes before the final interface</td><td>Refine layout and screens using aesthetic input</td><td>Old standards (XHTML, XML) still have to be maintained</td><td>New microservices can be added without disrupting others; pick the session technique that fits the architecture</td></tr>
    <tr><th>Keep the user in view</th><td>Front-end work: user flows, UI, features designed around user needs</td><td>Stakeholders; "That's not what I asked for"</td><td>Client expectations are hit by scope risks</td><td>User diagram: roles and access rights</td><td>User tasks; efficiency means the user's efficiency</td><td>Dynamic sites respond to the user's request at runtime</td><td>The client side handles the UI; sessions remember preferences, the cart and the pages visited</td></tr>
    <tr><th>Catch problems early</th><td>Minimise risks</td><td>Validation and verification</td><td>Prioritise by risk score, High and Critical first</td><td>Models and a prototype show it before it is built</td><td>Start from a rough prototype</td><td>TCP error-checks and resends lost packets</td><td>Middleware validates inputs and verifies the token on every request</td></tr>
    <tr><th>Quality as the goal</th><td>Aim: quality, maintainability, scalability</td><td>Low user acceptance if requirements fail</td><td>Protect timeline, budget and application quality</td><td>Models make the intended quality explicit first (the class diagram guides the database)</td><td>Quality attributes and design goals</td><td>HTTPS encrypts data</td><td>MVC is maintainable and microservices scale, but cookies are an attack point (Yahoo!)</td></tr></tbody></table></div>

  <h3>If you remember only seven sentences</h3>
  <ol class="five">
    <li><b>Week 1:</b> ad-hoc web projects fail (84% miss their objectives), so Web Engineering adds scientific, engineering and management discipline.</li>
    <li><b>Week 2:</b> agree what to build: elicit, document, validate and verify, manage change, and use Agile because change is constant.</li>
    <li><b>Week 3:</b> protect the plan: identify, analyse (probability x impact), plan and monitor risks, and respond by avoiding, mitigating, transferring or accepting.</li>
    <li><b>Week 4:</b> replace ambiguous words with models: user, class, use case, sequence diagrams and a prototype.</li>
    <li><b>Week 5:</b> turn the models into a usable design: goals, quality attributes, three interaction questions and an interface workflow.</li>
    <li><b>Week 9:</b> protocols carry it across the network: four TCP/IP layers, TCP (reliable) or UDP (fast), and HTTP or encrypted HTTPS carrying HTML, XHTML or XML.</li>
    <li><b>Week 10:</b> the server runs the logic (frameworks with MVC, routing and middleware, as a monolith or microservices), and because HTTP is stateless, sessions remember the user: session object, URL rewriting, hidden fields, cookies or tokens.</li>
  </ol>
</section>

<section id="story" class="band">
  <h2 class="sec">Previously on Web Engineering</h2>
  <p class="small">Tap a card to jump to that week. Read the "But then" line, then the next card's "Problem": they are the same sentence.</p>
  {story_html}
</section>
{weeks_html}
<section id="cheat-sheet" class="band wx">
  <h2 class="sec">Cheat sheet</h2>
  <h3>Numbers to remember</h3>
  {numbers_html}
  <h3>Exam traps</h3>
  {traps_html}
</section>
<section id="drill" class="band wx">
  <h2 class="sec">Flashcards</h2>
  <p class="small">Tap a card to flip it. Say the answer out loud before you flip. Press <b>I know this</b> when you have it, and it counts on the progress bar.</p>
  {cards_html}
</section>
</main>
<footer class="foot"><p>Built from your Week 1 to 5, Week 9 and Week 10 (Monday and Tuesday lectures, shown as one week) slides. Pictures in Weeks 1 to 5 are cropped from those slides; Weeks 9 and 10 use redrawn diagrams only. Weeks 6 to 8 are not in your lecture folder, so they are not covered.</p></footer>
<dialog id="lightbox" aria-label="Enlarged picture"><button type="button" class="close" aria-label="Close">Close</button><img alt=""></dialog>
<script>
{JS}
</script>
</body>
</html>'''

open(os.path.join(ROOT, 'cmt322', 'index.html'), 'w').write(PAGE)
print('ok', len(PAGE))
