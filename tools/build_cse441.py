#!/usr/bin/env python3
"""CSE441 Software Processes and Quality Assurance notes page, built from the three Topic 5 lecture decks in the
DARWISH folder on the owner's computer (Y4S1/s1/DARWISH/CSE441). Content rules: only what is in the decks; anything that
is my own summary, answer or link between ideas is labelled on the page. Diagrams are redrawn as inline SVG, plus a
few cropped lecture-slide pictures (same format as CSE341 and CSE342, captions say "Lecture slide").

All three decks are Topic 5 (Software Process Assessment and Improvement). The page follows the decks' own outline,
one section per outline heading, each labelled with its week:
  Part 1 = Week 9, 1st session: 5.1 quality of software processes and process models (SIQ framework)
  Part 2 = Week 9, 2nd session (first half): guidelines of modelling, 7PMG, process performance in BPM
  Part 3 = Week 9, 2nd session (second half): 5.2 software process improvement (SPI)
  Part 4 = Week 10: quality management (PDCA, QA responsibility, certification, TQM)
  Part 5 = Week 10: (capability) maturity models (CMMI, SCAMPI, SPICE) and improvement in agile and lean"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # repo root (the folder that GitHub Pages serves)
from notes_lib import mindmap, terms, psn, qa, week, E
from cse441_engage import quiz, scenario, mock, done_button, progress_bar
from engage_lib import flashcards

OUT = os.path.join(ROOT, 'cse441')
os.makedirs(OUT, exist_ok=True)
WEEK_OF = {1: 'Week 9', 2: 'Week 9', 3: 'Week 9', 4: 'Week 10', 5: 'Week 10'}


# ====================================================================== tiny SVG helpers (same as build_cse342.py)
def svg(w, h, inner, label, uid):
    return (f'<div class="dgw" tabindex="0" role="group" aria-label="Scrollable diagram">'
            f'<svg class="dg" viewBox="0 0 {w} {h}" role="img" aria-label="{E(label)}" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><marker id="ah{uid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path class="ah" d="M0 0L10 5L0 10z"/></marker>'
            f'<marker id="af{uid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path class="ah fb" d="M0 0L10 5L0 10z"/></marker></defs>'
            f'{inner}</svg></div>')


def box(x, y, w, h, lines, cls='bx', bold=True, small_rest=False):
    on = ' ton' if cls == 'bxs' else ''
    out = f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/>'
    n, lh = len(lines), 19
    y0 = y + h / 2 - (n - 1) * lh / 2 + 5
    for i, line in enumerate(lines):
        c = 'tb' if (bold and i == 0) else ('ts' if small_rest else '')
        out += f'<text class="{c}{on}" x="{x + w / 2}" y="{y0 + i * lh:.1f}" text-anchor="middle">{E(line)}</text>'
    return out


def txt(x, y, s, cls='', anchor='middle'):
    return f'<text class="{cls}" x="{x}" y="{y}" text-anchor="{anchor}">{E(s)}</text>'


def arr(x1, y1, x2, y2, uid, dash=False, fb=False):
    cls = 'ln' + (' dash' if dash else '') + (' fb' if fb else '')
    m = 'af' if fb else 'ah'
    return f'<line class="{cls}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#{m}{uid})"/>'


def shot(src, alt, cap, narrow=False):
    """A cropped lecture-slide picture. Tap to enlarge. narrow=True caps a tall picture's width."""
    st = ' style="max-width: 300px"' if narrow else ''
    return (f'<figure class="shot"{st}><button class="zoom" type="button" aria-label="Enlarge: {E(alt)}">'
            f'<img src="img/{src}" alt="{E(alt)}" loading="lazy"></button><figcaption>{cap} <i>(Lecture slide.)</i></figcaption></figure>')


def shots(*figs):
    return '<div class="shots">' + ''.join(figs) + '</div>'


def tbl(head, rows, cls=''):
    h = ''.join(f'<th>{c}</th>' for c in head)
    b = ''.join('<tr>' + ''.join((f'<th>{c}</th>' if i == 0 else f'<td>{c}</td>') for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<div class="tbl-wrap{(" " + cls) if cls else ""}"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def cycle(uid, names, label, center=''):
    """A ring of boxes joined by arrows, clockwise from the top (PDCA, SPI steps)."""
    import math
    n = len(names)
    cx, cy, rx, ry, bw, bh = 380, 190, 260, 130, 170, 52
    pts = [(cx + rx * math.sin(2 * math.pi * i / n), cy - ry * math.cos(2 * math.pi * i / n)) for i in range(n)]
    inner = ''
    for i in range(n):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % n]
        dx, dy = x2 - x1, y2 - y1
        hw, hh = bw / 2 + 8, bh / 2 + 8  # leave the box edge plus a small gap
        t = min(hw / abs(dx) if dx else 9, hh / abs(dy) if dy else 9)
        sx, sy = x1 + dx * t, y1 + dy * t
        ex, ey = x2 - dx * t, y2 - dy * t
        inner += arr(round(sx), round(sy), round(ex), round(ey), uid)
    for i, (x, y) in enumerate(pts):
        inner += box(round(x - bw / 2), round(y - bh / 2), bw, bh, [names[i]], 'bx2' if i % 2 else 'bx')
    if center:
        inner += txt(cx, cy + 5, center, 'tb')
    return svg(760, 380, inner, label, uid)


# ====================================================================== mind maps
MAPS = {
 1: mindmap('Quality of processes',
   [('Why assess?', ['Environment keeps changing', 'Parts turn out less than ideal', 'No guarantee, only probability']),
    ('A process is', ['Process model (what is defined)', 'Performed process (what happens)', 'Ideally they conform']),
    ('Process models', ['Tasks, order, conditions, who', 'Specify, design, validate, evolve', 'Waterfall, V, spiral, agile ...'])],
   [('SIQ framework', ['Syntactic: follows the notation', 'Semantic: right and complete', 'Pragmatic: people understand it']),
    ('Scoring example', ['40 + 40 + 20 = 100 points', 'Threshold 80 points', 'Below 80: send back for review']),
    ('Two walls', ['Wall of checking (analytical)', 'Wall of ensuring (constructive)', 'Check afterwards vs by design'])],
   'Mind map of Part 1: quality of software processes and process models'),
 2: mindmap('Good process models',
   [('Guidelines of modelling', ['Six guidelines, from BPM', 'Basic: correct, relevant, economic', 'Optional: clear, comparable, systematic']),
    ('7PMG G1 to G4', ['G1 few elements', 'G2 few routing paths per element', 'G3 one start, one end event', 'G4 as structured as possible']),
    ('7PMG G5 to G7', ['G5 avoid OR routing', 'G6 verb-object labels', 'G7 split above 50 elements'])],
   [('Priority order', ['G4, G7, G1, G6, G2, G3, G5', 'Interactions are intricate']),
    ('Limits of 7PMG', ['Form only, not content', 'Priority list too coarse']),
    ('Process performance', ['Time, cost, quality or scope', 'External vs internal quality', 'Flexibility as a fourth'])],
   'Mind map of Part 2: guidelines for good process models'),
 3: mindmap('Software process improvement',
   [('Why improve?', ['Perfect processes do not stay so', 'Perfection is never achieved', 'Improve continually']),
    ('What SPI is', ['Tasks, tools and techniques', 'Faster, better quality, cheaper', 'Re-engineering of the SDLC']),
    ('Two foundations', ['Start from goals and strategy', 'Quality and improvement culture'])],
   [('Cyclic steps', ['Collection, handling, analysis', 'Assessments, appraisals, audits', 'Feedback button in tools']),
    ('SPI Manifesto', ['EuroSPI 2009, published 2010', 'People, business, change', 'Values and principles']),
    ('SPI lifecycle', ['Assess current practice', 'Plan improvement actions', 'Create, pilot, implement', 'Evaluate results'])],
   'Mind map of Part 3: software process improvement'),
 4: mindmap('Quality management',
   [('Foundations', ['ISO 9000:2005 definition', '1930s: statistical, end product', '1980s: focus on processes']),
    ('Two goals', ['Certification for customers', 'Improve the processes', 'Wrong practice: chase the cert']),
    ('PDCA cycle', ['Plan, Do, Check, Act', 'Shewhart or Deming cycle', 'Trap: incomplete check step'])],
   [('Who owns quality?', ['Those who produce the results', 'QA makes quality visible', 'Independent vs contents QA']),
    ('Certification', ['Products, processes', 'Management systems, persons', 'ISO 9001, 20000-1, 27001']),
    ('TQM', ['Holistic, culture from the top', 'Deming, Baldrige, EFQM awards', 'Enablers and results'])],
   'Mind map of Part 4: quality management'),
 5: mindmap('Maturity models',
   [('Why use one?', ['Prove capability to customers', 'Process improvement', 'IT governance']),
    ('Capability', ['Ability to meet business goals', 'Capability level: six-point scale']),
    ('CMMI philosophy', ['Adequacy: it depends', 'Consistency: say it, do it', 'Visibility: measure, report'])],
   [('SCAMPI appraisals', ['A: thorough, gives a rating', 'B: strengths and weaknesses', 'C: few days, one or two people']),
    ('SPICE', ['ISO/IEC 33002 (was 15504-2)', 'Usually per project', 'INTACS 2003, IntRSA 2006']),
    ('Agile and lean', ['No conflict with maturity models', 'SPI Manifesto', 'Katas: practise until natural'])],
   'Mind map of Part 5: capability maturity models, assessment and agile improvement'),
}

# ====================================================================== Part 1: quality of processes and process models
layers = svg(760, 250,
    box(30, 30, 700, 190, [''], 'bx2') + txt(380, 60, 'Quality of the overall process', 'tb')
    + box(60, 90, 300, 100, ['Process model', 'what should be done'], 'bx', small_rest=True)
    + box(400, 90, 300, 100, ['Performed process', 'what is actually done'], 'bx', small_rest=True)
    + arr(362, 140, 398, 140, 'p1') + txt(380, 212, 'ideally the performed process conforms to the model', 'ts'),
    'Overall process quality covers the process model and the performed process, which should conform to the model', 'p1')

p1_vis = f'''
  <h3>Why assess processes regularly?</h3>
  <div class="two"><div><h4>Processes go stale</h4><p>Once a process is defined and deployed, the <b>technical and organisational environment changes</b>, so the process must change too. Parts also turn out less than ideal, new ideas come up, and sometimes the process is <b>not performed as expected</b>.</p></div>
  <div><h4>No guarantee</h4><p>No method can <b>ensure</b> the quality of process results. Good methods <b>increase the probability</b> of quality results; the complexity and size of the task reduce it. You can hope for a high likelihood, but there is never a guarantee.</p></div></div>

  <h3>What a "process" is made of</h3>
  {layers}
  <p class="small">Redrawn from the slides: a process consists of a <b>process model</b> and the <b>performed process</b>; the quality of the overall process includes all three aspects (process, model, performance).</p>
  {tbl(['Term', 'What the slides say'], [
   ['Software process', 'A structured, coherent set of activities used to develop a software system: specifying, designing, implementing and testing it.'],
   ['Software process model', 'An abstract representation of a process from a particular perspective. It defines <b>what tasks</b> are performed, in <b>what sequence</b>, under <b>what conditions</b>, by <b>whom</b>, to achieve the desired result: a high-quality software product.'],
   ['Activities every process has', '<b>Specification</b> (what the system should do), <b>design and implementation</b> (organise and build it), <b>validation</b> (does it do what the customer wants?), <b>evolution</b> (change it as needs change).'],
   ['Types of process model', 'Waterfall, V, incremental, RAD, agile, iterative, spiral, prototype.']])}
  <p class="small">The slide's "simple process" warns that developers hit problems when <b>steps are skipped</b> or the <b>problem statement is not well stated or understood</b>.</p>

  <h3>Three frameworks for the quality of process models</h3>
  <ol class="tl">
    <li><b>SIQ framework</b><span>Syntactic, semantic and pragmatic quality (this part).</span></li>
    <li><b>Guidelines of modelling</b><span>Six quality criteria (Part 2).</span></li>
    <li><b>7PMG</b><span>Seven Process Modelling Guidelines (Part 2).</span></li>
  </ol>
  <h4>The SIQ framework</h4>
  {tbl(['Quality', 'Question it asks', 'Slide example of poor quality'], [
   ['Syntactic', 'Does the model follow the rules of the meta-model or notation (your modelling standards)?', 'Sharp-cornered rectangles (UML classes) used for UML actions and activities instead of rounded rectangles.'],
   ['Semantic', 'Does the model describe the relevant part of the real world correctly and completely?', 'A UML class diagram with associations labelled "has" or "is a" instead of aggregation, composition or generalization.'],
   ['Pragmatic', 'Can the people involved understand it, and does it fit its purpose?', 'A class diagram used instead of a sequence diagram to document interactions between components.']])}
  <p class="small">A model never describes the real world completely (models reduce), so semantic quality asks only for the <b>relevant</b> part. The slides call it the "SIQ framework" in the headings and the "SQI framework" on the scoring slides; it is the same framework.</p>
  {shot('p1-expense.jpg', 'Slide: expense claim process in swimlanes for employee, supervisor and administration', 'The slides\' example model: an expense claim process across Employee, Supervisor and Administration lanes.')}

  <h4>Turning SIQ into a score (the slides\' class example)</h4>
  {tbl(['Category', 'Points', 'How you score it'], [
   ['Semantic', '40', 'Count the objects associated with an activity for <b>completeness</b>.'],
   ['Syntactic', '40', 'Deduct points for every breach of your modelling <b>standards</b>.'],
   ['Pragmatic', '20', 'Ask someone who actually <b>uses</b> the model for feedback.'],
   ['Total', '100', 'Set a minimum <b>threshold</b>, say 80. Below it, send the model back for review and correction; above it, it is ready for use.']])}
  <div class="two"><div><h4>Model A</h4><p>23/40 + 21/40 + 13/20 = <b>57/100</b>. Below 80: <b>send back for review</b>.</p></div>
  <div><h4>Model B</h4><p>36/40 + 32/40 + 18/20. The slide writes <b>88/100</b>, but 36 + 32 + 18 = <b>86</b> <span class="small">(my own check)</span>. Either way it passes 80: <b>ready for consumption</b>.</p></div></div>
  {shot('p1-scores.jpg', 'Slide: two handwritten score cards, 57 out of 100 sent back and 88 out of 100 ready', 'The slide\'s two score cards. The second one\'s total does not add up: 36 + 32 + 18 is 86.', narrow=True)}

  <h4>Two walls protect each category</h4>
  <div class="two"><div><h4>Wall of checking</h4><p>Quality assurance <b>checks</b> each category to see whether quality was achieved. An <b>analytical</b> approach: it tells you <b>afterwards</b> whether you did a good job.</p></div>
  <div><h4>Wall of ensuring</h4><p>The <b>constructive</b> approach: make sure process quality is achieved <b>by design</b>.</p></div></div>
'''
p1_terms = terms([
 ('Process model', 'The defined process: what tasks, in what order, under what conditions, by whom.'),
 ('Performed process', 'What people actually do. Ideally it conforms to the process model.'),
 ('Syntactic quality', 'The model follows the rules of its notation or meta-model.'),
 ('Semantic quality', 'The model describes the relevant real world correctly and completely.'),
 ('Pragmatic quality', 'The people involved can understand and use the model for its purpose.'),
 ('Threshold', 'The minimum total score (80 of 100 in the example) a model needs before it is used.'),
 ('Wall of checking', 'Analytical quality assurance that checks afterwards.'),
 ('Wall of ensuring', 'Constructive approach that builds quality in by design.'),
])
p1_boss = qa('A process has a perfect process model, but projects skip half the steps. Which aspect of process quality is poor, and why?',
 '<p>The <b>performed process</b>. The slides split a process into the model and the performed process, and the quality of the overall process includes both. Ideally the performed process conforms to the model; here it does not.</p>', 1) + \
 qa('Classify each problem as syntactic, semantic or pragmatic: (a) activities drawn as sharp rectangles; (b) a missing approval step that happens in real life; (c) the team cannot follow the diagram.',
 '<p>(a) <b>Syntactic</b>: breaks the notation. (b) <b>Semantic</b>: the model does not describe the real world completely. (c) <b>Pragmatic</b>: the people involved cannot understand it. <span class="small">(My own examples, built on the slide definitions.)</span></p>', 2) + \
 qa('Using the 40/40/20 scheme with a threshold of 80, a model scores 34, 30 and 15. What happens?',
 '<p>34 + 30 + 15 = <b>79</b>, one point below 80, so it goes back for review and correction. <span class="small">(My own numbers.)</span></p>', 3) + \
 qa('Why do the slides say you need a "wall of ensuring" as well as a "wall of checking"?',
 '<p>Checking is analytical: it only tells you <b>afterwards</b> whether the process was set up well. Ensuring is constructive: it builds quality in <b>by design</b>, before problems appear.</p>', 4)

# ====================================================================== Part 2: guidelines and 7PMG
p2_vis = f'''
  <h3>Guidelines of modelling (GoM)</h3>
  <p>The guidelines of modelling define a set of <b>quality criteria</b> for process models. Like SIQ, they were developed for <b>business</b> processes but apply equally to software processes.</p>
  {tbl(['Guideline', 'Group', 'Meaning'], [
   ['Correctness', 'Basic', 'Both <b>syntactic and semantic</b> correctness (the slide\'s note).'],
   ['Relevance', 'Basic', 'Listed on the slide; no further explanation given.'],
   ['Economic efficiency', 'Basic', 'Listed on the slide; no further explanation given.'],
   ['Clarity', 'Optional', 'Listed on the slide; no further explanation given.'],
   ['Comparability', 'Optional', 'Listed on the slide; no further explanation given.'],
   ['Systematic design', 'Optional', 'Listed on the slide; no further explanation given.']])}
  {shot('p1-guidelines.jpg', 'Slide: fishbone diagram of six guidelines leading to information model quality', 'The six guidelines all feed "Information Model Quality".')}

  <h3>Seven Process Modelling Guidelines (7PMG)</h3>
  <p>7PMG recommends how to build a process model from scratch and how to improve an existing one. The same behaviour can be modelled in different ways (formal behaviour equivalence such as <b>bisimulation</b>); 7PMG points you towards a <b>behaviour-equivalent but more understandable</b> model.</p>
  {tbl(['No.', 'Guideline', 'Why (from the slides)'], [
   ['G1', 'Use as few elements in the model as possible', 'Larger models are harder to understand and have a higher error probability.'],
   ['G2', 'Minimise the routing paths per element', 'The higher an element\'s degree (input plus output arcs), the harder the model; errors correlate strongly with the average or maximum degree.'],
   ['G3', 'Use one start and one end event', 'More start and end events go with more errors; most workflow engines need a single start and end; it allows analysis such as soundness checks.'],
   ['G4', 'Model as structured as possible', 'Every split connector matches a join of the same type, like balanced brackets. Unstructured models have more errors and are harder to understand.'],
   ['G5', 'Avoid OR routing elements', 'Models with only AND and XOR connectors are less error-prone; the OR-join has ambiguous semantics leading to paradoxes.'],
   ['G6', 'Use verb-object activity labels', '"Inform complainant" is less ambiguous and more useful than action-noun ("Complaint analysis") or other labels ("Incident agenda").'],
   ['G7', 'Decompose a model with more than 50 elements', 'Above 50 elements the error probability tends to be higher than 50%. Replace a large single-entry, single-exit part with one activity pointing to a sub-model.']])}

  <h4>When guidelines pull in different directions: the priority order</h4>
  <ol class="tl">
    <li><b>G4</b><span>Model as structured as possible</span></li>
    <li><b>G7</b><span>Decompose above 50 elements</span></li>
    <li><b>G1</b><span>Use as few elements as possible</span></li>
    <li><b>G6</b><span>Verb-object labels</span></li>
    <li><b>G2</b><span>Minimise routing paths</span></li>
    <li><b>G3</b><span>One start, one end event</span></li>
    <li><b>G5</b><span>Avoid OR routing</span></li>
  </ol>
  <p class="small"><b>Slide typo:</b> the priority table writes "Model as structured as possible" next to G1 in position 3 as well. G1 is "Use as few elements in the model as possible". The slide adds that the interaction effects between the guidelines are intricate and diverse.</p>
  <h4>Limits of 7PMG</h4>
  <div class="two"><div><h4>Validity</h4><p>7PMG says nothing about the <b>content</b> of a process model, only how the content is organised and represented.</p></div>
  <div><h4>Prioritising</h4><p>The priority list is <b>too coarse</b> for micro-level choices, such as deciding between two conflicting guidelines.</p></div></div>
  <h4>Sample: a food delivery process</h4>
  {tbl(['Step on the slide', 'What to do'], [
   ['Simplify elements', 'Merge closely related tasks such as "Receive Order" and "Confirm Order".'],
   ['Minimise routing paths', 'One decision gateway with outcomes such as "Payment Successful" and "Payment Failed", not a path per payment method.'],
   ['Single start and end', 'Start "Customer Places Order", end "Order Delivered".'],
   ['Structured model', 'Order Placement → Order Preparation → Delivery.'],
   ['Avoid orphans', 'Connect tasks like "Notify Customer" to the flow after "Order Prepared".'],
   ['Minimise crossings', 'Align delivery tasks in one column so lines do not cross.'],
   ['Consistent naming', '"Prepare Order", not "Do Kitchen Work".']])}
  <p class="small">The last three rows (orphans, crossings) go beyond G1 to G7; the slide lists them as practical steps anyway.</p>

  <h3>Process quality in business process management</h3>
  <p>Business process management measures process performance on three dimensions, the <b>project triangle</b>:</p>
  {tbl(['Dimension', 'Detail'], [
   ['Time', 'Especially cycle (throughput) time = processing time + waiting time.'],
   ['Cost', '(No breakdown on the slide.)'],
   ['Quality / scope', '<b>External</b> quality: the client\'s satisfaction with the process or product. <b>Internal</b> quality: the participants\' view, such as the feeling of control and how much the process varies. Scope sometimes replaces quality as the third corner.']])}
  <p class="small">Occasionally <b>flexibility</b> is added as a fourth dimension of process performance.</p>
'''
p2_terms = terms([
 ('Guidelines of modelling', 'Six quality criteria for process models: three basic, three optional.'),
 ('7PMG', 'Seven Process Modelling Guidelines for building and improving understandable process models.'),
 ('Degree of an element', 'Its number of input plus output arcs (G2).'),
 ('Structured model', 'Every split connector has a matching join of the same type, like balanced brackets (G4).'),
 ('Verb-object label', 'An activity name such as "Inform complainant" (G6).'),
 ('Behaviour-equivalent', 'Two models that describe the same behaviour in different ways (e.g. bisimulation).'),
 ('Cycle time', 'Throughput time: processing time plus waiting time.'),
 ('External vs internal quality', 'Client satisfaction vs the participants\' feeling of control and variation.'),
])
p2_boss = qa('A model has 72 elements, three end events and several OR-joins. Which guidelines does it break, and which do you fix first?',
 '<p>It breaks <b>G7</b> (over 50 elements), <b>G1</b> (too many elements), <b>G3</b> (one end event) and <b>G5</b> (avoid OR). By the priority order, G7 (position 2) comes before G1 (3), G3 (6) and G5 (7). So decompose first. <span class="small">(If it is unstructured, G4 comes first of all.)</span></p>', 1) + \
 qa('Rewrite these labels in verb-object style: "Invoice creation", "Customer notification".',
 '<p>"Create invoice", "Notify customer". <span class="small">(My own examples of G6.)</span></p>', 2) + \
 qa('Why do the slides say 7PMG has limits even though it is practical?',
 '<p>It only covers <b>how</b> content is organised and represented, not whether the content is valid; and its priority list is too coarse to settle a conflict between two guidelines at the micro level.</p>', 3) + \
 qa('A delivery process takes 40 minutes, of which 25 are waiting. Which dimension is this, and what part would you attack?',
 '<p><b>Time</b> (cycle or throughput time = processing + waiting). Waiting is 25 of the 40 minutes, so cutting waiting time helps most. <span class="small">(My own numbers.)</span></p>', 4)

# ====================================================================== Part 3: software process improvement
p3_vis = f'''
  <h3>Why improvement never stops</h3>
  <p>Even "perfect" processes would not stay perfect, because the technical and organisational environment, the customer\'s requirements and many other things keep changing. In practice perfection is never reached, so organisations must <b>continually improve</b> their processes.</p>
  {tbl(['Idea', 'What the slides say'], [
   ['SPI methodology', 'A sequence of tasks, tools and techniques to plan and implement improvement activities towards goals such as <b>faster development</b>, <b>higher product quality</b> or <b>lower cost</b>.'],
   ['SPI as change', 'Process re-engineering or change management that detects inefficiencies in the software development lifecycle and resolves them. It must be aligned with organisational goals and change drivers.'],
   ['The big picture', 'Write down the whole software process, make sure each project follows it, and look at entire projects to find areas to improve.']])}

  <h3>Two foundations</h3>
  <div class="two"><div><h4>1. Start from organisational goals and strategy</h4><p>Most changes improve some parameters (number of problems, speed of delivery, cost) and make others worse. Even a genuine improvement may only touch low-priority parameters. So start by clarifying what really matters to the organisation, derive the <b>process objectives</b>, then improve towards them.</p></div>
  <div><h4>2. A quality and improvement culture</h4><p>Doing work <b>right the first time</b> instead of fixing it later. The improvement style follows the development style: <b>agile</b> teams improve in <b>sprint retrospectives</b>; <b>plan-driven</b> teams use longer cycles such as <b>"lessons learnt"</b> sessions at the end of a project or stage, and separate long-term initiatives.</p></div></div>

  <h3>The SPI cycle</h3>
  {cycle('p3', ['Collection', 'Handling', 'Analysis', 'Assessments', 'Appraisals', 'Audits'], 'SPI cycle: collection, handling, analysis, assessments, appraisals, audits, back to collection')}
  <p class="small">Redrawn from the slide. A core task is the systematic <b>collection, handling and analysis</b> of improvement ideas. Ideas come from <b>process performers and stakeholders</b>, who see what could be better, and from <b>customer complaints</b>, especially repeated complaints about the same issue. To look more systematically, the organisation runs <b>assessments, appraisals and audits</b>.</p>
  <p class="small"><b>Tools:</b> process tools may have a <b>feedback button</b>, so performers comment on the process definition as they read it. The feedback carries the affected part of the definition and may email the process engineering group or open a ticket.</p>

  <h3>The SPI Manifesto</h3>
  <p>Written by a group of experts starting at the <b>EuroSPI conference 2009</b> in Spain, published in <b>2010</b>, to address difficulties in process improvement and name its success factors.</p>
  {tbl(['Value: SPI ...', 'Principles'], [
   ['must involve people actively and affect their daily activities (<b>People</b>)', 'Know the culture and focus on needs; motivate all people involved; base improvement on experience and measurements; create a learning organisation.'],
   ['is what you do to make business successful (<b>Business</b>)', 'Support the organisation\'s vision and objectives; use dynamic and adaptable models as needed; apply risk management.'],
   ['is inherently connected with change (<b>Change</b>)', 'Manage the organisational change in your improvement effort; ensure all parties understand and agree on the process; do not lose focus.']])}
  {shots(shot('p2-manifesto.jpg', 'Slide: SPI Manifesto values and principles', 'The SPI Manifesto: three values and their principles.'),
         shot('p2-lifecycle.jpg', 'Slide: overall SPI lifecycle from assess to evaluate', 'The overall SPI lifecycle with its feedback questions.'))}

  <h3>An overall SPI lifecycle</h3>
  <ol class="tl">
    <li><b>Assess current practice</b><span>Produces findings and recommendations.</span></li>
    <li><b>Plan improvement actions</b><span>Produces an action plan.</span></li>
    <li><b>Create, pilot and implement processes</b><span>Produces new processes, pilot results and rollout experience. "Plan next improvement cycle" loops back to planning.</span></li>
    <li><b>Evaluate results</b><span>Asks three questions, one per earlier step (below).</span></li>
  </ol>
  {tbl(['Question from Evaluate', 'Goes back to'], [
   ['Do the new processes achieve the desired results?', 'Assess current practice'],
   ['How well did the action planning process work?', 'Plan improvement actions'],
   ['How smoothly did the pilot and rollout go?', 'Create, pilot and implement']])}
'''
p3_terms = terms([
 ('Software Process Improvement (SPI)', 'Tasks, tools and techniques to plan and implement improvements towards goals such as speed, quality or cost.'),
 ('Process objectives', 'What the process must achieve, derived from the organisation\'s goals and strategy.'),
 ('Improvement culture', 'Doing work right the first time rather than correcting it later.'),
 ('Sprint retrospective', 'The agile way to improve, at the end of each sprint.'),
 ('Lessons learnt', 'The plan-driven way: a review at the end of a project or major stage.'),
 ('Assessment, appraisal, audit', 'Systematic ways of checking processes to find improvement needs.'),
 ('SPI Manifesto', 'Values (people, business, change) and principles for SPI, from EuroSPI 2009, published 2010.'),
 ('Pilot', 'Trying a new process on a limited scale before rolling it out.'),
])
p3_boss = qa('A change makes delivery 20% faster but doubles defects. The CEO cares most about quality. Is it an improvement?',
 '<p>Not for this organisation. The slides warn that most changes improve some parameters and worsen others, so improvement must start from organisational goals and strategy. Here quality is the priority, so the change moves the wrong way. <span class="small">(My own scenario.)</span></p>', 1) + \
 qa('Name the six steps of the SPI cycle and the two sources of improvement ideas.',
 '<p>Collection, handling, analysis, assessments, appraisals, audits. Ideas come from process performers and other stakeholders, and from customer complaints (especially repeated ones).</p>', 2) + \
 qa('An agile team and a plan-driven team both want to improve. How would each typically do it?',
 '<p>Agile: <b>sprint retrospectives</b>, short cycles. Plan-driven: <b>lessons-learnt</b> sessions at the end of a project or stage plus separate, longer-term improvement initiatives.</p>', 3) + \
 qa('In the SPI lifecycle, which question checks the step "Plan improvement actions"?',
 '<p>"How well did the action planning process work?"</p>', 4)

# ====================================================================== Part 4: quality management
pdca = cycle('p4', ['Plan', 'Do', 'Check', 'Act'], 'PDCA cycle: Plan, Do, Check, Act, then back to Plan', 'PDCA')
p4_vis = f'''
  <h3>Foundations of quality management</h3>
  <p>Assessing and improving software processes borrows many general <b>quality management</b> ideas. Reaching agreement on what quality means for all stakeholders requires quality to be formally defined and discussed, and research shows the whole development process must itself be focused on quality.</p>
  {tbl(['When', 'Focus'], [
   ['Definition', 'ISO 9000:2005: "coordinated activities to direct and control an organization with regard to quality". A management discipline for the quality of products, services and processes.'],
   ['1930s', 'Statistical methods in industrial production: statistical quality control, later statistical process control (SPC). Focus on the <b>end product</b>.'],
   ['1980s onward', 'First in industry, then in software engineering, <b>processes</b> are seen as the lever for product quality. Almost all approaches today manage process quality, sometimes with extra product checks. Best known: the <b>ISO 9000 series</b>.']])}

  <h3>Two goals, and the wrong way round</h3>
  <div class="two"><div><h4>Certification</h4><p>Prove to customers (and sometimes other bodies) that the organisation can be relied on to deliver adequate quality.</p></div>
  <div><h4>Improvement</h4><p>Improve the processes for better results, better insight into the current state and better control of where things are heading.</p></div></div>
  <p class="small"><b>Wrong practice:</b> organisations should aim at improvement and get the certificate as a by-product. In practice it is often the other way round: big effort to get a certificate "proving" standard processes, while evading those standards day to day.</p>

  <h3>The Plan-Do-Check-Act cycle (Shewhart or Deming cycle)</h3>
  {pdca}
  {tbl(['Phase', 'What you do'], [
   ['Plan', 'Decide what to improve and how.'],
   ['Do', 'Implement the improvement as planned, for example as a pilot in a single project.'],
   ['Check', 'Was it successful? Did it achieve the intended benefit, that is, resolve the underlying problem?'],
   ['Act', 'Learn from the check: adapt the improvement if needed, roll it out to the whole organisation if it was a pilot, or go back to Plan with further improvements.']])}
  <p class="small">PDCA or a variation is used in almost all improvement methods, such as ISO 9001, ITIL, the EFQM RADAR model and Kaizen. <b>Frequent mistake:</b> an <b>incomplete check</b> step, focusing on selected aspects and forgetting other, possibly more important ones. Local optimisation can lower overall process quality.</p>

  <h3>Who is responsible for quality?</h3>
  <p>A common argument between quality management and development. QA can only take responsibility for making quality <b>visible</b>. Responsibility for the quality of results lies with <b>those who produce them</b> (development). Without performing the process, quality management has only indirect influence.</p>
  {tbl(['Independent QA function', ''], [
   ['Pro', 'Less risk that QA does not (want to) see or report relevant problems.'],
   ['Con', 'More distant from the product or process, so harder to understand it; insufficient regard for content.'],
   ['Solution 1', 'Include <b>both</b>: content-oriented QA close to the team (valuable feedback) and independent QA (objective feedback).'],
   ['Solution 2', 'Make sure independent QA still focuses on valuable feedback that improves results, not on minor formalities.']])}
  <p class="small"><b>Separation of powers:</b> QA must be independent of development, but whether process definition and process QA should be separated is less clear. If the same people do both, process engineers see first-hand what needs improving, but there is a risk of a <b>conflict of interest</b>. Example: when QA finds a problem, it should ask whether the fault is in how the process is <b>performed</b> or how it is <b>defined</b>.</p>

  <h3>Certification</h3>
  <p>SEVOCAB definition: "Formal demonstration that a system or component complies with its specified requirements and is acceptable for operational use." Used when an organisation wants to confirm it meets a set of requirements, such as ISO 9001.</p>
  {tbl(['A certification may relate to', 'Example from the slides'], [
   ['1. Products', 'Software quality and safety, in addition to development process testing.'],
   ['2. Processes', 'Indirectly confirms properties such as quality and safety.'],
   ['3. Management systems', 'ISO 9001 (quality), ISO/IEC 20000-1 (IT service management), ISO/IEC 27001 (IT security management). Their structure and content have been streamlined; the slide calls the combination a "56k" certification (the deck does not explain the name).'],
   ['4. Persons', 'Certain qualifications or skills.']])}

  <h3>Total Quality Management (TQM)</h3>
  <p>An extension of quality management that takes a <b>total, holistic</b> view, based on a quality-oriented culture <b>from top management downwards</b>, going far beyond processes. (SEVOCAB\'s definition, "a holistic approach to quality improvement in all life cycle phases", is called vague on the slide.)</p>
  {tbl(['Quality award to use as a guideline', 'Based on'], [
   ['Japanese Deming Prize', '(no detail on the slide)'],
   ['US Malcolm Baldrige National Quality Award', 'Baldrige Excellence Framework'],
   ['European Quality Award', 'EFQM Excellence Model (European Foundation for Quality Management)']])}
  <p class="small">The EFQM model has <b>nine main criteria</b> grouped into <b>enablers</b> (what lets an organisation achieve excellent results: processes, leadership, people) and <b>results</b> (measuring whether the enablers actually achieve the expected results).</p>
'''
p4_terms = terms([
 ('Quality management', 'ISO 9000:2005: coordinated activities to direct and control an organisation with regard to quality.'),
 ('SPC', 'Statistical process control: the 1930s statistical approach focused on the end product.'),
 ('PDCA', 'Plan, Do, Check, Act: the improvement cycle (Shewhart or Deming cycle).'),
 ('Local optimisation', 'Improving some factors while overall process quality drops; comes from an incomplete check.'),
 ('Independent QA', 'QA separate from development: objective, but further from the content.'),
 ('Certification', 'Formal demonstration that a system or component meets its requirements and is fit for use (SEVOCAB).'),
 ('TQM', 'Holistic quality management driven by culture from top management down.'),
 ('Enablers and results', 'The two groups of EFQM criteria: what makes results possible, and whether they were achieved.'),
])
p4_boss = qa('A company spends months getting ISO 9001 but staff quietly ignore the processes. What do the slides call this, and what should the company do instead?',
 '<p>The <b>wrong practice</b>: chasing the certificate first. The company should aim at improving its processes and collect certification as a by-product.</p>', 1) + \
 qa('A team pilots code reviews, sees fewer bugs and rolls it out, but never notices that delivery doubled in time. Which PDCA mistake is this?',
 '<p>An <b>incomplete check</b>: it looked only at selected aspects (bugs) and forgot others (delivery time). This local optimisation may lower overall process quality. <span class="small">(My own scenario.)</span></p>', 2) + \
 qa('Who is responsible for software quality: QA or development? Explain.',
 '<p><b>Development</b>, because responsibility lies with those who produce the results. QA can only make quality visible; without performing the process it has only indirect influence.</p>', 3) + \
 qa('Give one pro and one con of an independent QA function, and the slides\' first solution.',
 '<p>Pro: less risk that problems go unseen or unreported. Con: further from the product, so it understands it less. Solution: include both content-oriented QA and independent QA.</p>', 4)

# ====================================================================== Part 5: maturity models, CMMI, SPICE, agile
p5_vis = f'''
  <h3>(Capability) maturity models</h3>
  <p>Capability maturity models (CMMs) are tools to <b>assess</b> development processes and their "maturity". They collect <b>best practices</b> and use them as criteria to judge whether an organisation or project is mature enough to deliver what it promised. Organisations use them by choice, or because a customer demands it. Example: CMMI-DEV says every project needs a defined project life cycle, but does not prescribe which one.</p>
  <p class="small">SEVOCAB definition: a model with the essential elements of effective processes for one or more disciplines, describing an <b>evolutionary improvement path</b> from ad hoc, immature processes to disciplined, mature ones. Different parties\' work led to two norms: <b>CMMI</b> and <b>SPICE</b>.</p>
  {tbl(['Purpose', 'What the slides say'], [
   ['1. Prove capability', 'To customers, especially when far away from them. CMMI became very popular in the Indian and Chinese software industries.'],
   ['2. Process improvement', 'Built on collections of best practices, so a useful internal improvement tool.'],
   ['3. IT governance', 'Clear process goals, activities that support them and transparent status give leadership the tools to direct the organisation.']])}
  <p class="small"><b>Why a maturity model on top of a process model?</b> Mainly because it helps to <b>deploy and improve</b> the process model.</p>
  {tbl(['Term (SEVOCAB)', 'Meaning'], [
   ['Process capability', 'The ability of a process to meet current or projected business goals.'],
   ['Process capability level', 'A rating of a process on an ordinal scale of capability: a <b>six-point scale</b>.']])}

  <h3>The basic philosophy of CMMI</h3>
  <ol class="tl">
    <li><b>Adequacy</b><span>Processes must give business value. "How should I do this?" gets the answer "it depends ... do it as adequate". Hard for beginners, but it keeps CMMI usable for plan-driven and agile alike.</span></li>
    <li><b>Consistency</b><span>Between process definitions and how they are performed, and between policies and daily work. A policy that says quality matters needs matching QA priorities and measurements.</span></li>
    <li><b>Visibility</b><span>Measurements, reporting, reviews and other QA show whether objectives are met and projects are on plan.</span></li>
  </ol>
  <p class="small">Using CMMI cannot be delegated to quality management or development: <b>higher-level management</b> must take an active part.</p>

  <h3>CMMI appraisals: SCAMPI A, B and C</h3>
  <p>Appraisals follow the <b>Standard CMMI Appraisal Method for Process Improvement (SCAMPI)</b>. They combine documents (process definitions and documents produced by performing them) with <b>interviews</b> from developers and testers up to senior management. <b>Primary goal:</b> find improvement needs and opportunities. <b>Secondary goal:</b> objective feedback on the maturity or capability of the processes, for management or customers.</p>
  {tbl(['', 'SCAMPI A', 'SCAMPI B', 'SCAMPI C'], [
   ['Thoroughness', 'Most thorough', 'Less thorough, less effort, less reliable than A', 'Least effort'],
   ['Team', 'At least four members', '(not given on the slide)', 'One or two members'],
   ['Duration', 'About one week or more on site (medium organisation, maturity level 3)', '(not given)', 'Typically a few days'],
   ['Result', 'Only one allowed to give a <b>rating</b> (maturity or capability level, goals satisfied or not)', 'Strengths and weaknesses; practices on a red / yellow / green scale', 'Feedback for internal improvement'],
   ['Typical use', 'Official rating; results can be published on the CMMI Institute website if the organisation asks', 'Mainly internal improvement', 'Internal improvement, where there is little reason to hide problems'],
   ['Led by', 'Certified lead appraiser', 'Certified team lead', 'Certified team lead']])}
  <p class="small">All team members must have taken the official CMMI Introduction training.</p>
  <h4>What changed in CMMI 2</h4>
  <ul class="traps"><li>More emphasis on <b>performance</b> and performance measurement / benchmarking.</li>
  <li>More methodology-specific guidance, in particular for using CMMI with <b>Scrum</b>.</li>
  <li><b>Easier language</b> for non-specialists.</li>
  <li>The distinction between <b>specific and generic practices is removed</b>.</li></ul>

  <h3>SPICE assessments</h3>
  {tbl(['Question', 'CMMI', 'SPICE'], [
   ['Feedback from', 'Interviews and documents', 'Interviews and documents'],
   ['Who guards assessment quality?', 'The CMMI Institute', '<b>No defined institution</b>; different users define their own methods with varying thoroughness'],
   ['Requirements defined in', 'SCAMPI', '<b>ISO/IEC 33002</b> (replaced ISO/IEC 15504-2 in 2015)'],
   ['Usually applied to', 'An <b>entire organisation</b>', '<b>Individual projects</b>'],
   ['Typical use', 'Internally to find weaknesses, or to select a contractor before a contract', 'Monitoring projects from the <b>customer</b> point of view'],
   ['Assessor qualification', 'Certified by the CMMI Institute', 'ISO/IEC 33002 sets minimum requirements; in theory anyone could self-certify. Two accepted schemes: <b>INTACS</b> (2003) and <b>IntRSA</b> (split from INTACS in 2006)']])}
  <h4>Using assessment results to improve (ISO/IEC TR 33014)</h4>
  <ol class="tl">
    <li><b>Process perspective</b><span>Process improvement is a process itself and should be managed adequately.</span></li>
    <li><b>Organisational perspective</b><span>Improve the organisation\'s standard processes and support the projects that use them.</span></li>
    <li><b>Project perspective</b><span>Improve the processes as performed in the projects.</span></li>
  </ol>

  <h3>Assessment and improvement in agile and lean development</h3>
  <p>SPICE and CMMI apply to agile as well as plan-driven development: there is <b>no conflict</b> between agile and maturity models. The <b>SPI Manifesto</b> (Part 3) is another way to bring agile ideas into improvement. A technique well known in the agile community is the <b>kata</b>: a Japanese martial-arts term for a predefined movement practised repeatedly until it becomes the natural reaction, without thinking about what to do next.</p>
'''
p5_terms = terms([
 ('CMM', 'Capability maturity model: best practices used to judge whether processes are mature enough.'),
 ('CMMI', 'Capability Maturity Model Integration; appraised organisation-wide with SCAMPI.'),
 ('SPICE', 'The ISO process assessment norm; requirements in ISO/IEC 33002; usually per project.'),
 ('Process capability level', 'A process\'s rating on a six-point ordinal scale.'),
 ('SCAMPI', 'Standard CMMI Appraisal Method for Process Improvement: classes A, B and C.'),
 ('Rating', 'A statement on whether CMMI goals are satisfied and a level achieved; only SCAMPI A may give it.'),
 ('INTACS / IntRSA', 'The two accepted schemes that certify SPICE assessment leaders (2003 / 2006).'),
 ('Kata', 'A pattern practised repeatedly until it becomes natural; used for improvement in agile teams.'),
])
p5_boss = qa('A customer wants an official CMMI maturity level from your supplier. Which SCAMPI class must be used, and what does it need?',
 '<p><b>SCAMPI A</b>, the only class allowed to report a maturity or capability level. A team of at least four, led by a certified lead appraiser, typically about a week or more on site for a medium-sized organisation at level 3.</p>', 1) + \
 qa('Give three differences between SPICE and CMMI assessments.',
 '<p>SPICE is usually applied to <b>individual projects</b>, CMMI to the <b>whole organisation</b>. SPICE has <b>no single institution</b> guarding assessment quality (requirements in ISO/IEC 33002), CMMI has the CMMI Institute. SPICE often monitors projects from the <b>customer\'s</b> side; CMMI is used internally or to select a contractor.</p>', 2) + \
 qa('A manager says "CMMI is for waterfall shops, we are agile". Answer using the slides.',
 '<p>The slides say there is no conflict between agile development and maturity models; SPICE and CMMI apply to both. CMMI\'s <b>adequacy</b> principle ("it depends") keeps it independent of any one approach, and CMMI 2 even adds guidance for Scrum.</p>', 3) + \
 qa('Name CMMI\'s three basic concepts and give a one-line example of a consistency failure.',
 '<p>Adequacy, consistency, visibility. Consistency failure: a quality manual says customer satisfaction matters most, but nobody measures or tracks it.</p>', 4)

# ====================================================================== story, cheat sheet, flashcards
story = [
 (1, 'Is our process any good?', 'Processes drift as the world changes, and nothing guarantees quality results.',
  'Look at the process model and the performed process; score models on syntactic, semantic and pragmatic quality; check and ensure.', 'A score says a model is bad. How do you build a good one?'),
 (2, 'Building a good process model', 'Models are hard to read and error-prone when they are big and tangled.',
  'Guidelines of modelling, 7PMG (G1 to G7 with a priority order), and time, cost and quality as performance dimensions.', 'A good model today will not stay good. How do you keep improving it?'),
 (3, 'Improve, continually', 'Perfect processes do not stay perfect, and changes can make things worse.',
  'SPI: start from goals, build a quality culture, run the cycle of collection to audits, follow the SPI Manifesto and lifecycle.', 'Improvement needs a management system behind it: who owns quality, and how do you prove it?'),
 (4, 'Managing quality', 'Organisations need to show and improve quality, but often chase the certificate instead.',
  'Quality management, PDCA, responsibility with development, independent QA, certification and TQM.', 'How mature is a process, and how do you measure it in a way customers trust?'),
 (5, 'Measuring maturity', 'Customers and managers need an objective view of process capability.',
  'Maturity models (CMMI and SPICE), SCAMPI A/B/C appraisals, ISO/IEC 33002 and 33014, and katas in agile teams.', 'Assessment results feed back into Part 3\'s improvement cycle.'),
]
story_html = '<ol class="story">' + ''.join(
    f'<li class="w{n}"><a href="#week-{n}"><span class="wk">Part {n} · {WEEK_OF[n]}</span><h3>{t}</h3>'
    f'<p><b>Problem</b>{p}</p><p><b>Fix</b>{s}</p><p class="but"><b>But then</b>{b}</p></a></li>' for n, t, p, s, b in story) + '</ol>'

numbers = [('3', 'aspects of process quality: process, model, performed process'), ('40 · 40 · 20', 'semantic · syntactic · pragmatic points'),
           ('80', 'example threshold out of 100'), ('57', 'model A: send back for review'), ('86', 'model B (slide writes 88): ready'),
           ('6', 'guidelines of modelling (3 basic, 3 optional)'), ('7', 'process modelling guidelines (7PMG)'),
           ('> 50', 'elements: decompose (G7); error probability above 50%'), ('G4 G7 G1 G6 G2 G3 G5', '7PMG priority order'),
           ('6', 'SPI cycle steps'), ('2009 / 2010', 'SPI Manifesto: EuroSPI / published'), ('4', 'SPI lifecycle steps'),
           ('1930s / 1980s', 'quality control on products / on processes'), ('ISO 9000:2005', 'definition of quality management'),
           ('4', 'things a certification can relate to'), ('9', 'EFQM main criteria (enablers and results)'),
           ('3', 'purposes of a maturity model'), ('6', 'points on the capability level scale'), ('≥ 4', 'SCAMPI A team members'),
           ('1 to 2', 'SCAMPI C team members'), ('ISO/IEC 33002', 'SPICE assessments (replaced 15504-2 in 2015)'),
           ('ISO/IEC TR 33014', 'guide to process improvement: 3 perspectives'), ('2003 / 2006', 'INTACS / IntRSA')]
numbers_html = '<ul class="nums">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in numbers) + '</ul>'
traps = [
 'Syntactic = follows the <b>notation</b>; semantic = matches the <b>real world</b>; pragmatic = <b>understood</b> and fit for purpose.',
 'Wall of <b>checking</b> is analytical (afterwards); wall of <b>ensuring</b> is constructive (by design).',
 'The slide\'s second score card says 88, but <b>36 + 32 + 18 = 86</b>.',
 'Correctness, relevance and economic efficiency are <b>basic</b>; clarity, comparability and systematic design are <b>optional</b>.',
 '7PMG priority starts with <b>G4</b> (structured), not G1. The table\'s row 3 wrongly repeats G4\'s text next to G1.',
 'G7 threshold is <b>50 elements</b>; above it the error probability tends to exceed 50%.',
 'Keep <b>AND</b> and <b>XOR</b>; avoid <b>OR</b> routing (G5).',
 'Responsibility for quality lies with <b>development</b>; QA makes quality <b>visible</b>.',
 'The most common PDCA mistake is an <b>incomplete check</b> step.',
 'Only <b>SCAMPI A</b> may give a rating. B uses red / yellow / green.',
 '<b>SPICE</b>: usually per project, no single institution. <b>CMMI</b>: whole organisation, CMMI Institute.',
 'CMMI 2 <b>removes</b> the specific vs generic practices distinction.',
]
traps_html = '<ul class="traps">' + ''.join(f'<li>{t}</li>' for t in traps) + '</ul>'
cards = [
 ('Why assess processes regularly?', 'The environment changes, parts turn out less than ideal, new ideas appear, and the process may not be performed as expected.'),
 ('Process model vs performed process', 'What is defined vs what is done. Ideally the performed process conforms to the model.'),
 ('Software process model defines ...', 'What tasks, in what sequence, under what conditions, by whom, to achieve the desired result.'),
 ('Four activities of every process', 'Specification, design and implementation, validation, evolution.'),
 ('SIQ framework', 'Syntactic, semantic and pragmatic quality of process models.'),
 ('SIQ scoring example', '40 semantic + 40 syntactic + 20 pragmatic = 100; threshold 80; below it, send back for review.'),
 ('Two walls', 'Wall of checking (analytical, afterwards) and wall of ensuring (constructive, by design).'),
 ('Guidelines of modelling', 'Basic: correctness, relevance, economic efficiency. Optional: clarity, comparability, systematic design.'),
 ('7PMG G1 to G4', 'Few elements; minimise routing paths per element; one start and one end event; as structured as possible.'),
 ('7PMG G5 to G7', 'Avoid OR routing; verb-object labels; decompose above 50 elements.'),
 ('7PMG priority order', 'G4, G7, G1, G6, G2, G3, G5.'),
 ('Limits of 7PMG', 'Says nothing about content; priority list too coarse for micro-level conflicts.'),
 ('Process performance dimensions', 'Time, cost, quality or scope (project triangle); sometimes flexibility.'),
 ('SPI definition', 'Tasks, tools and techniques to plan and implement improvements towards speed, quality or cost goals.'),
 ('Two foundations of SPI', 'Start from organisational goals and strategy; a quality and improvement culture.'),
 ('SPI cycle steps', 'Collection, handling, analysis, assessments, appraisals, audits.'),
 ('SPI Manifesto values', 'SPI involves people, makes business successful, is connected with change.'),
 ('SPI lifecycle', 'Assess current practice, plan improvement actions, create / pilot / implement, evaluate results.'),
 ('Two goals of quality management', 'Certification (prove to customers) and improving processes.'),
 ('PDCA', 'Plan, Do (pilot), Check (benefit achieved?), Act (adapt, roll out or re-plan). Also Shewhart or Deming cycle.'),
 ('Certification can relate to', 'Products, processes, management systems (ISO 9001, 20000-1, 27001), persons.'),
 ('TQM', 'Holistic quality culture from top management down; use Deming, Baldrige or EFQM award criteria.'),
 ('Three purposes of a maturity model', 'Prove capability to customers, process improvement, IT governance.'),
 ('CMMI basic concepts', 'Adequacy, consistency, visibility.'),
 ('SCAMPI A, B, C', 'A: thorough, ≥ 4 people, rating. B: strengths and weaknesses, red / yellow / green. C: few days, 1 to 2 people.'),
 ('SPICE vs CMMI', 'SPICE: per project, ISO/IEC 33002, no single institution. CMMI: whole organisation, CMMI Institute.'),
 ('ISO/IEC TR 33014 perspectives', 'Process, organisational, project.'),
 ('Kata', 'A pattern practised repeatedly until it becomes the natural reaction; used for agile improvement.'),
]
cards_html = flashcards(cards)


def W(n, *a):
    return week(n, *a, unit=f'{WEEK_OF[n]} · Part', mid=quiz(n) + scenario(n), end=mock(n, f'Part {n}') + done_button(n, f'Part {n}'))


weeks_html = ''.join([
 W(1, '', 'Quality of processes and process models', 'Topic 5 Part 1, Week 9 first session (section 5.1).',
   psn('Processes drift as the environment changes, may not be followed, and no method can guarantee quality results.',
       'Judge a process by its model and its performance; rate models on syntactic, semantic and pragmatic quality, with a score and a threshold; add walls of checking and ensuring.',
       'The score tells you a model is poor. But how should a good process model be built in the first place?'), MAPS[1], p1_vis, p1_terms, p1_boss),
 W(2, '', 'Guidelines for good process models', 'Topic 5 Part 1, Week 9 second session (end of section 5.1).',
   psn('Process models get large and tangled, which makes them hard to understand and full of errors.',
       'Guidelines of modelling (basic and optional), the seven 7PMG guidelines with a priority order, and time, cost and quality to judge process performance.',
       'Even a well-built model will not stay good as things change. How do you keep improving the process itself?'), MAPS[2], p2_vis, p2_terms, p2_boss),
 W(3, '', 'Software process improvement', 'Topic 5 Part 1, Week 9 second session (section 5.2).',
   psn('Perfect processes do not stay perfect, and most changes improve some parameters while worsening others.',
       'SPI that starts from organisational goals, a quality and improvement culture, a cycle from collecting ideas to audits, the SPI Manifesto and a four-step lifecycle.',
       'Improvement needs a management system behind it. Who is responsible for quality, and how do you prove it to customers?'), MAPS[3], p3_vis, p3_terms, p3_boss),
 W(4, '', 'Quality management', 'Topic 5 Part 2, Week 10 (Quality Management).',
   psn('Organisations must show customers they deliver quality and keep improving, yet often chase certificates while ignoring their own processes.',
       'Quality management as defined in ISO 9000, the PDCA cycle, responsibility with development and a balanced QA function, certification and TQM.',
       'How mature is a process? Customers and managers need an objective measure they can trust.'), MAPS[4], p4_vis, p4_terms, p4_boss),
 W(5, '', 'Maturity models, CMMI and SPICE', 'Topic 5 Part 2, Week 10 ((Capability) Maturity Models; Assessment and Improvement in Agile and Lean Development).',
   psn('Customers, managers and improvers need an objective view of how capable a process is.',
       'Capability maturity models: CMMI with SCAMPI A, B and C appraisals, SPICE under ISO/IEC 33002, ISO/IEC TR 33014 for improvement, and katas for agile teams.',
       'The assessment results feed straight back into Part 3\'s improvement cycle: assess, plan, pilot, evaluate.'), MAPS[5], p5_vis, p5_terms, p5_boss),
])
nav = '<a class="wx" href="#big-picture">Big picture</a>' + ''.join(f'<a class="w{n}" href="#week-{n}">Part {n}</a>' for n in range(1, 6)) + '<a class="wx" href="#cheat-sheet">Cheat sheet</a><a class="wx" href="#drill">Flashcards</a>'

CSS = (open(os.path.join(HERE, 'style.css')).read() + open(os.path.join(HERE, 'extra_cst.css')).read()
       + open(os.path.join(HERE, 'bigp.css')).read() + open(os.path.join(HERE, 'extra_cmt323.css')).read()
       + open(os.path.join(HERE, 'engage.css')).read())
JS = open(os.path.join(HERE, 'script.js')).read() + open(os.path.join(HERE, 'engage.js')).read()

PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#060510">
<title>CSE441 Notes: Software Processes and Quality Assurance</title>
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
  <img class="subj" src="../assets/subjects/cse441.svg" width="96" height="96" alt="">
  <p class="eyebrow">CSE441 · Software Processes and Quality Assurance · Y4S1 (SE)</p>
  <h1>Topic 5, Weeks 9 and 10, as one story</h1>
  <p class="lead">Topic 5 is <b>Software Process Assessment and Improvement</b>. It is split here into five parts that follow the decks&rsquo; own outline. Read it as <b>problem, solution, new problem</b>. Every part ends with a <b>quick check</b>, a <b>"You're the engineer"</b> scenario, boss-fight questions and a <b>mock test</b>; your progress is saved in this browser.</p>
  <nav class="jump" aria-label="Jump to a section">{nav}</nav>
</header>
{progress_bar()}
<main>

<section id="big-picture" class="bigp wx">
  <h2 class="sec">Big picture: read this first</h2>
  <p class="headsup"><b>One question runs through all five parts:</b> how do you know your software process is good, and how do you make it better? Part 1 judges a process and its model. Part 2 says how to build a good model. Part 3 keeps improving the process. Part 4 puts quality management behind it. Part 5 measures maturity in a way customers trust, and its results feed the improvement cycle again.</p>
  <p class="small">Only Topic 5 is in the folder (three decks: Week 9 first and second sessions, and Week 10). Other CSE441 topics are not covered here yet.</p>
  <h3>The chain: each part fixes a gap the last one left</h3>
  <ol class="chain">
    <li class="w1"><span class="tn">Part 1 · Week 9</span><b>Quality of processes</b><span class="kw">Model vs performed process; SIQ: syntactic, semantic, pragmatic; score and threshold</span><span class="bridge">But how do you build a good model &hellip;</span></li>
    <li class="w2"><span class="tn">Part 2 · Week 9</span><b>Good process models</b><span class="kw">Guidelines of modelling, 7PMG and its priority, time / cost / quality</span><span class="bridge">But models do not stay good &hellip;</span></li>
    <li class="w3"><span class="tn">Part 3 · Week 9</span><b>Process improvement</b><span class="kw">Goals first, quality culture, SPI cycle, Manifesto, lifecycle</span><span class="bridge">But who owns quality, and how do you prove it &hellip;</span></li>
    <li class="w4"><span class="tn">Part 4 · Week 10</span><b>Quality management</b><span class="kw">ISO 9000, PDCA, QA independence, certification, TQM</span><span class="bridge">But how mature is the process &hellip;</span></li>
    <li class="w5"><span class="tn">Part 5 · Week 10</span><b>Maturity models</b><span class="kw">CMMI, SCAMPI A / B / C, SPICE, ISO/IEC 33002 and 33014, katas</span><span class="bridge">Results feed Part 3&rsquo;s cycle again</span></li>
  </ol>

  <h3>How Part 1 connects to Part 5</h3>
  <p class="small">The decks open with a single promise: processes must be <b>assessed</b> regularly and the results <b>used to improve</b> them, with CMMI and SPICE named as the two major models. Part 1 assesses a single process model with a score; Part 5 assesses a whole organisation or project with CMMI or SPICE. Both end the same way: a result below the bar goes back for improvement. That loop is my own summary of the decks.</p>
  <div class="promise tbl-wrap"><table><thead><tr><th>Raised in &hellip;</th><th>Answered in &hellip;</th></tr></thead><tbody>
    <tr><td>Part 1: processes must be assessed and improved regularly</td><td><b>Part 3</b> (SPI) and <b>Part 5</b> (CMMI and SPICE).</td></tr>
    <tr><td>Part 1: frameworks for model quality (three are listed)</td><td><b>Part 2</b> (guidelines of modelling and 7PMG).</td></tr>
    <tr><td>Part 3: assessments, appraisals and audits in the SPI cycle</td><td><b>Part 5</b> (SCAMPI appraisals, SPICE assessments).</td></tr>
    <tr><td>Part 3: the SPI Manifesto</td><td><b>Part 5</b> (applying agile ideas to improvement).</td></tr></tbody></table></div>

  <h3>Four threads that run through all five parts</h3>
  <p class="small">These links are my own summary of the slides, to show how the parts connect. They are not slide text.</p>
  <div class="tbl-wrap"><table><thead><tr><th>Thread</th><th class="t1">P1</th><th class="t2">P2</th><th class="t3">P3</th><th class="t4">P4</th><th class="t5">P5</th></tr></thead><tbody>
    <tr><th>Check vs build in</th><td>Wall of checking vs ensuring</td><td>Guidelines build quality in</td><td>Assessments, audits</td><td>Check step of PDCA</td><td>SCAMPI, SPICE</td></tr>
    <tr><th>Measure it</th><td>40 / 40 / 20 score</td><td>Element count, degree</td><td>Base improvement on measurements</td><td>SPC, EFQM results</td><td>Capability levels, visibility</td></tr>
    <tr><th>People and culture</th><td>Pragmatic quality: users understand</td><td>Readable labels</td><td>Quality culture, Manifesto</td><td>TQM from the top</td><td>Management must take part</td></tr>
    <tr><th>Never finished</th><td>No guarantee</td><td>Priority list too coarse</td><td>Continual improvement</td><td>PDCA loops</td><td>Results feed improvement</td></tr></tbody></table></div>

  <h3>If you remember only five sentences</h3>
  <ol class="five">
    <li><b>Part 1:</b> a process is its model plus how it is performed; rate models on syntactic, semantic and pragmatic quality and send them back below the threshold.</li>
    <li><b>Part 2:</b> build models with the guidelines of modelling and 7PMG, applied in the order G4, G7, G1, G6, G2, G3, G5.</li>
    <li><b>Part 3:</b> improve continually, starting from organisational goals, inside a quality culture, through the SPI cycle and lifecycle.</li>
    <li><b>Part 4:</b> quality management runs on PDCA; development owns quality, QA makes it visible, and certification should be a by-product.</li>
    <li><b>Part 5:</b> CMMI (organisation-wide, SCAMPI A / B / C) and SPICE (per project, ISO/IEC 33002) measure maturity, and fit agile too.</li>
  </ol>
</section>

<section id="story" class="band">
  <h2 class="sec">Previously on CSE441</h2>
  <p class="small">Tap a card to jump to that part. Read the "But then" line, then the next card&rsquo;s "Problem": they are the same idea.</p>
  {story_html}
</section>
{weeks_html}
<section id="cheat-sheet" class="band wx">
  <h2 class="sec">Cheat sheet</h2>
  <h3>Numbers and rules to remember</h3>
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
<footer class="foot"><p>Built from the three CSE441 Topic 5 lecture decks (Software Process Assessment and Improvement): Part 1 Week 9 first and second sessions, and Part 2 Week 10. Written in my own words with redrawn diagrams, plus cropped lecture-slide pictures (marked "Lecture slide"), which belong to the lecturers. Answers and examples the slides do not give are labelled as my own. Quizzes, scenarios and mock tests use only facts on this page; scenarios are my own practice stories.</p></footer>
<dialog id="lightbox" aria-label="Enlarged picture"><button type="button" class="close" aria-label="Close">Close</button><img alt=""></dialog>
<script>
{JS}
</script>
</body>
</html>'''
open(os.path.join(OUT, 'index.html'), 'w').write(PAGE)
print('cse441 ok', len(PAGE))
