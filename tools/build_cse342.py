#!/usr/bin/env python3
"""CSE342 Dependable Software Systems Engineering notes page, built from the user's 3 lecture decks
(folder IMAN/CSE342/LECTURE NODE on their computer). Content rules: only what is in the decks; anything that is
my own summary, answer or link between topics is labelled on the page. Diagrams are redrawn as inline SVG.

Three topics, one per deck (the Chapter 5 decks carry no week number, so one topic per deck, as on CST435):
  Topic 1 = Dealing with Faults Part 1 (sections 5.1 to 5.6)
  Topic 2 = Dealing with Faults Part 2 (5.7 Byzantine faults)
  Topic 3 = Degradation Faults and Software Part 1 (Week 11, sections 6.1 to 6.3)
The (STUD) and non-STUD files are the student copies; "(STUD) ... Part1" is the Chapter 6 deck."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # repo root (the folder that GitHub Pages serves)
from notes_lib import mindmap, terms, psn, qa, week, E
from cse342_engage import quiz, scenario, mock, done_button, progress_bar
from engage_lib import flashcards

OUT = os.path.join(ROOT, 'cse342')
os.makedirs(OUT, exist_ok=True)


# ====================================================================== tiny SVG helpers (same as build_cse341.py)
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


def arr(x1, y1, x2, y2, uid, dash=False, fb=False, both=False):
    cls = 'ln' + (' dash' if dash else '') + (' fb' if fb else '')
    m = 'af' if fb else 'ah'
    start = f' marker-start="url(#{m}{uid})"' if both else ''
    return f'<line class="{cls}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#{m}{uid})"{start}/>'


def shot(src, alt, cap):
    """A cropped lecture-slide picture (the owner asked for slide pictures on CSE342 only). Tap to enlarge."""
    return (f'<figure class="shot"><button class="zoom" type="button" aria-label="Enlarge: {E(alt)}">'
            f'<img src="img/{src}" alt="{E(alt)}" loading="lazy"></button><figcaption>{cap} <i>(Lecture slide.)</i></figcaption></figure>')


def shots(*figs):
    return '<div class="shots">' + ''.join(figs) + '</div>'


def tbl(head, rows, cls=''):
    h = ''.join(f'<th>{c}</th>' for c in head)
    b = ''.join('<tr>' + ''.join((f'<th>{c}</th>' if i == 0 else f'<td>{c}</td>') for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<div class="tbl-wrap{(" " + cls) if cls else ""}"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def phases(rows, head='What happens'):
    """The four fault-tolerance phases as a table: rows = 4 strings."""
    names = ['1. Error detection', '2. Damage assessment', '3. State restoration', '4. Continued service']
    return tbl(['Phase', head], list(zip(names, rows)))


def voter(uid, inputs, outs, result, label, bad=(), src=None, src_bad=False):
    """Input source -> three processors -> voter -> display. bad = indexes of faulty processors."""
    inner = ''
    sx = 20
    if src is not None:
        inner += box(sx, 130, 130, 60, [src] + (['(faulty)'] if src_bad else []), 'bx2' if not src_bad else 'bx', small_rest=True)
    for i in range(3):
        y = 30 + i * 110
        name = f'Processor {i + 1}'
        state = 'Faulty' if i in bad else 'Non-faulty'
        inner += box(250, y, 150, 60, [name, state], 'bxs' if i in bad else 'bx', small_rest=i not in bad)
        if src is not None:
            inner += arr(150, 160, 250, y + 30, uid, fb=src_bad and inputs[i] != inputs[0])
            inner += txt(200, (160 + y + 30) / 2 - 6, str(inputs[i]), 'tb')
        inner += arr(400, y + 30, 520, 160, uid, fb=outs[i] != result)
        inner += txt(462, (y + 30 + 160) / 2 - 6, str(outs[i]), 'tb')
    inner += box(520, 130, 110, 60, ['Voter'])
    inner += arr(630, 160, 680, 160, uid)
    inner += box(680, 125, 100, 70, ['Display', str(result)], 'bx2')
    return svg(800, 340, inner, label, uid)


# ====================================================================== mind maps
MAPS = {
 1: mindmap('Dealing with faults',
   [('Fault avoidance', ['Stop faults arising at all', 'Low degradation risk for short use', 'Coding rules: initialise variables', 'Default branch in every switch']),
    ('Fault elimination', ['Find and remove before deployment', 'Replace defective components', 'Burn in: infant mortality', 'Detect, identify, repair, verify']),
    ('Fault forecasting', ['How often, and how bad?', 'Five-step process', 'Model is the hardest step', 'Depends on operating environment'])],
   [('Fault tolerance', ['Keep service despite faults', 'Normal, reduced or safe state', 'Hard: timing, design, Byzantine', 'Semantics: during, after, how long']),
    ('Four phases', ['Error detection', 'Damage assessment', 'State restoration', 'Continued service']),
    ('TMR example', ['Three processors and a voter', '15, 15, 20 gives 15', 'Two can agree on a wrong value', 'Voter and power are shared'])],
   'Mind map of Topic 1: the four ways to deal with faults'),
 2: mindmap('Byzantine faults',
   [('The fault', ['Behaves inconsistently', 'Different values to receivers', 'Lamport, Shostak, Pease']),
    ('Generals story', ['Divisions talk by messenger', 'All attack or all retreat', 'Traitor commander splits orders', 'A cannot tell who lied']),
    ('Conditions', ['IC1 agreement: same order', 'IC2 validity: keep loyal order', 'Train: conflict means STOP'])],
   [('In computers', ['TMR with a faulty processor', 'TMR with a faulty input source', 'Faulty peer reports twice', 'Agree, compute, then vote']),
    ('Oral messages', ['A1 delivered correctly', 'A2 sender is known', 'A3 missing message detected', 'N >= 3m + 1, so 4 for one fault']),
    ('Signed messages', ['Forward the signed orders', 'Verify both signatures', 'Apply one shared rule', 'Three participants can agree'])],
   'Mind map of Topic 2: Byzantine faults and agreement'),
 3: mindmap('Degradation and software',
   [('Impact on software', ['Platform is more complex', 'Standby processor and watchdog', 'Software runs the four phases', 'Three-sensor monitor example']),
    ('Redundancy', ['Extra resources keep service', 'Replication: spare copies', 'Parity: one check bit', 'Mirrored disks and resilvering']),
    ('Design choices', ['Large vs small units', 'Static: all units run', 'Dynamic: powered-down spares', 'Spares save power, start slow'])],
   [('Dual redundancy', ['Comparator spots disagreement', 'Cannot tell who is right', 'Shuts down: shorter MTTF', 'Same input, compare in step']),
    ('Switched dual', ['Primary, backup, switch', 'Watchdog heartbeat', 'Cold, warm, hot spares', 'Failover keeps completed work']),
    ('N-modular', ['N modules and a voter', 'Majority: more than half', 'TMR is N = 3', 'Hybrid: voters plus spares'])],
   'Mind map of Topic 3: degradation faults and the software that handles them'),
}

# ====================================================================== Topic 1: Dealing with faults
t1_vis = f'''
  <h3>Four ways to deal with a fault</h3>
  <p class="small">Once potential faults have been identified, decide how to deal with each one.</p>
  {tbl(['Approach', 'Purpose', 'When it mostly happens <span class="small">(my own reading)</span>'], [
   ['Fault avoidance', 'Prevent faults from being introduced during development.', 'Design and coding'],
   ['Fault elimination', 'Find and remove faults introduced during development.', 'Before deployment'],
   ['Fault tolerance', 'Keep the system operating despite faults that remain.', 'During operation'],
   ['Fault forecasting', 'Assess the effects of remaining faults that the system cannot tolerate.', 'Before you accept the system, about its operation']])}

  <h3>5.2 Fault avoidance</h3>
  <p>Fault avoidance means building a system so that a particular fault or class of faults <b>does not arise</b>.</p>
  <div class="two"><div><h4>Degradation faults</h4><p>You cannot stop parts wearing out, but you can reduce the likelihood. For a limited operating period the degradation risk may be low enough to meet the reliability requirement. Example: a device with a <b>mean time to failure (MTTF)</b> of several million hours may be fine for a system that must run continuously for only a few hundred hours.</p></div>
  <div><h4>Software design faults</h4><p>Systematic design techniques and coding rules prevent specific classes of design faults. Apply them throughout the lifecycle, because faults can enter at any stage. <b>Coding standards</b> document the rules; compilers and analysis tools can check some of them.</p></div></div>
  {tbl(['Coding rule', 'Fault it helps prevent'], [
   ['Initialise variables to an appropriate known value before use.', 'Calculations or decisions based on uninitialised values.'],
   ['Include a default branch in a case or switch statement.', 'Leaving unexpected input values unhandled.']])}

  <h3>5.3 Fault elimination</h3>
  <p>Fault elimination means <b>actively examining</b> a system to locate and remove faults. It is mainly carried out <b>before deployment</b>.</p>
  <div class="two"><div><h4>Degradation faults</h4><p><b>Defective components:</b> test installed components and replace those that do not work as expected.<br><b>Early-life failures (infant mortality):</b> run components for a controlled test period to expose early failures, and replace them before deployment.</p></div>
  <div><h4>Design faults</h4><p>A design fault stays from the moment it is introduced until it is removed, so software faults are a major focus of elimination.</p></div></div>
  <ol class="tl">
    <li><b>Detect</b><span>Determine that a fault is present.</span></li>
    <li><b>Identify</b><span>Locate the fault and determine its cause.</span></li>
    <li><b>Repair</b><span>Correct the faulty design or implementation.</span></li>
    <li><b>Verify</b><span>Confirm the repair solves the original problem, and check the change added no new faults.</span></li>
  </ol>

  <h3>5.4 Fault tolerance</h3>
  <p>Fault tolerance means <b>avoiding service failures in the presence of faults</b>. The system responds <b>automatically</b> to the faults it was designed to handle. Depending on the requirements it can keep <b>normal service</b>, give a <b>predefined reduced service</b>, or enter a <b>safe state</b>. Examples: emergency lighting that lets people leave safely after a power cut; error-correcting memory that fixes a single-bit error.</p>
  <h4>Why faults are difficult to tolerate</h4>
  {tbl(['Fault type', 'What makes it difficult'], [
   ['Degradation fault', 'The failure mode may be known, but the <b>time</b> of failure is uncertain.'],
   ['Design fault', 'The <b>location, nature and effects</b> of a software fault are hard to predict.'],
   ['Byzantine fault', 'A faulty component can send <b>inconsistent information</b> to different parts of the system (all of Topic 2).']])}
  <h4>Semantics of fault tolerance: what users should see</h4>
  {tbl(['Dimension', 'Requirement to specify'], [
   ['During the response', 'Must normal service continue, or is temporary reduced service acceptable?'],
   ['After the response', 'Must normal service resume, or is a predefined alternative service acceptable?'],
   ['Duration of disruption', 'How long may service differ from normal? If the allowed time is <b>zero</b>, the mechanism must <b>mask</b> the fault\'s effects.']])}
  <h4>The four phases of fault tolerance</h4>
  <ol class="tl">
    <li><b>Error detection</b><span>Detect that the system state is erroneous.</span></li>
    <li><b>Damage assessment</b><span>Work out which part of the state is affected.</span></li>
    <li><b>State restoration</b><span>Replace the affected state with a valid state.</span></li>
    <li><b>Continued service</b><span>Provide the required service using the valid state.</span></li>
  </ol>
  <p class="small"><b>Error recovery</b> = damage assessment + state restoration. These four phases come back in every example of Topics 2 and 3.</p>

  <h3>5.4.5 Worked example: triple modular redundancy (TMR)</h3>
  <p class="small">Three processors receive the same input and run in parallel. A voter selects the value at least two of them agree on. Redrawn from the slide idea.</p>
  {voter('t1', [None] * 3, [15, 15, 20], 15, 'TMR: processors output 15, 15 and 20; the voter outputs 15', bad=(2,))}
  <p class="small">With a working voter and at most one faulty processor, the two correct processors always form the majority.</p>
  {shot('t1-tmr.jpg', 'Slide: input to three processors, majority voter, system output', 'The slide\'s TMR figure: one input, three processors, a majority voter and the system output.')}
  {phases(['The voter detects a mismatch among the outputs.', 'Under the <b>single-fault assumption</b>, the voter identifies Processor 3 as the faulty unit.',
           'The voter isolates Processor 3 by ignoring its later outputs.', 'The system keeps using the matching outputs of Processors 1 and 2.'], 'What happens in TMR (Processor 3 has a permanent fault and returns 20)')}
  <h4>Limits of TMR</h4>
  <ul class="traps">
    <li><b>Two processors can agree on a wrong value.</b> If two faulty processors produce the same wrong result, the voter may select it.</li>
    <li><b>Isolation reduces redundancy.</b> If the two remaining processors later disagree, the voter sees it but cannot tell which is right. The system may have to stop producing output.</li>
    <li><b>Shared components can still fail.</b> A fault in the voter or a shared power supply hits the whole system. A design fault copied into all three processors gives the same wrong result three times.</li>
  </ul>

  <h3>5.5 Fault forecasting</h3>
  <p>Fault forecasting estimates <b>how often</b> remaining faults may cause failures and <b>what the consequences</b> would be. Stakeholders use the estimates to decide whether the risk is acceptable.</p>
  <ol class="tl">
    <li><b>Confirm</b><span>Avoiding, eliminating or tolerating the fault is impractical or too costly.</span></li>
    <li><b>Consequences</b><span>Assess the consequences of the resulting failure.</span></li>
    <li><b>Model</b><span>Build a statistical model of how often the failure will occur. Usually the hardest step.</span></li>
    <li><b>Risk</b><span>Estimate system risk from likelihood and consequences.</span></li>
    <li><b>Compare</b><span>Compare it with the risk stakeholders are willing to accept.</span></li>
  </ol>
  {tbl(['Fault type', 'What to model', 'Example'], [
   ['Degradation fault', 'How temperature, humidity and vibration affect component failure rates.', 'Test a sample of components under representative conditions to estimate MTTF.'],
   ['Design fault', 'How often operational inputs or conditions trigger an existing fault.', 'Model the sensor readings the software is likely to receive.']])}
  <div class="callout"><b>Example from the slides.</b> A program reads a sensor and calculates an actuator setting. A design fault makes it fail every time the setting is <b>0.46617815</b>. The forecasting question: how often will real sensor readings produce that value? The same software can have <b>different failure rates in different environments</b>, because the triggering input may be more common in one place than another.</div>

  <h3>5.6 Applying the four approaches</h3>
  <p class="small">Start with fault avoidance. Add treatments based on the type of fault, the dependability requirements and the cost.</p>
  {tbl(['Approach', 'Degradation faults', 'Design faults', 'Cost'], [
   ['Avoidance', 'Reduce the likelihood through manufacturing and operating practices.', 'Systematic design and coding practices against known classes of faults.', 'Typically the lowest cost.'],
   ['Elimination', 'Detect and replace defective or early-failing components before deployment.', 'Detect, identify and repair faults, then verify the repair.', 'Adds inspection, testing and repair effort.'],
   ['Tolerance', 'Mechanisms such as redundancy keep acceptable service when components fail.', 'Harder: fault triggers and effects are hard to anticipate.', 'Needs additional mechanisms or resources.'],
   ['Forecasting', 'Estimate failure rates under expected physical conditions.', 'Estimate how often operational inputs trigger failures.', 'Account for the consequences and costs of failures that may still occur.']])}
'''
t1_terms = terms([
 ('Fault avoidance', 'Building a system so that a particular fault or class of faults does not arise.'),
 ('Fault elimination', 'Actively examining a system to locate and remove faults, mainly before deployment.'),
 ('Fault tolerance', 'Avoiding service failures in the presence of faults; the system responds automatically.'),
 ('Fault forecasting', 'Estimating how often remaining faults cause failures and what the consequences are.'),
 ('MTTF', 'Mean time to failure: the average running time before a component fails.'),
 ('Infant mortality', 'Early-life failures, exposed by running components for a controlled test period.'),
 ('Masking', 'Hiding a fault\'s effects completely, so service never differs from normal (needed when the allowed disruption is zero).'),
 ('Error recovery', 'Damage assessment plus state restoration.'),
 ('TMR', 'Triple modular redundancy: three processors in parallel and a voter that takes the value at least two agree on.'),
 ('Single-fault assumption', 'Assuming at most one component is faulty, so the odd one out is the faulty one.'),
])
t1_boss = qa('Name the four approaches to dealing with faults and say which happen before deployment.',
 '<p>Avoidance (prevent faults being introduced), elimination (find and remove them), tolerance (keep operating despite remaining faults) and forecasting (assess the effects of faults the system cannot tolerate). Avoidance and elimination happen during development, before deployment; elimination is "mainly carried out before deployment". Tolerance works during operation.</p>', 1) + \
 qa('Walk through the four phases of fault tolerance for TMR when Processor 3 returns 20 and the others return 15.',
 '<ol><li><b>Error detection:</b> the voter sees a mismatch.</li><li><b>Damage assessment:</b> under the single-fault assumption it identifies Processor 3.</li><li><b>State restoration:</b> it isolates Processor 3 by ignoring its later outputs.</li><li><b>Continued service:</b> it keeps using the matching outputs of Processors 1 and 2 (15).</li></ol>', 2) + \
 qa('Give three limits of TMR.',
 '<ul><li>Two faulty processors can agree on a wrong value and win the vote.</li><li>After isolation only two remain; if they disagree, the voter cannot tell which is right and may have to stop.</li><li>Shared parts (the voter, the power supply) and a design fault copied into all three processors can defeat it.</li></ul>', 3) + \
 qa('A program fails whenever it calculates 0.46617815. Explain why its failure rate is a forecasting question, not a fixed number.',
 '<p>The fault is always there, but it only causes a failure when real inputs make the program compute that value. How often that happens depends on the sensor readings the software receives, so the same software can fail more often in one operating environment than another. Forecasting models those operational inputs.</p>', 4)

# ====================================================================== Topic 2: Byzantine faults
tri_traitor = svg(700, 240,
  box(250, 20, 200, 56, ['Commander', '(traitor)'], 'bxs')
  + arr(290, 76, 140, 160, 't2a', fb=True) + arr(410, 76, 560, 160, 't2a', fb=True)
  + txt(185, 112, 'ATTACK', 'tb tc') + txt(520, 112, 'RETREAT', 'tb tc')
  + box(60, 160, 170, 56, ['Lieutenant A', '(loyal)'], small_rest=True) + box(470, 160, 170, 56, ['Lieutenant B', '(loyal)'], small_rest=True)
  + arr(230, 180, 470, 180, 't2a', dash=True) + arr(470, 200, 230, 200, 't2a', dash=True)
  + txt(350, 172, '"I received ATTACK"', 'ts') + txt(350, 222, '"I received RETREAT"', 'ts'),
  'A traitor commander sends ATTACK to Lieutenant A and RETREAT to Lieutenant B; the lieutenants then compare messages', 't2a')
agree_flow = '''<ol class="chain c3">
    <li class="w2"><span class="tn">Step 1</span><b>Agree on input</b><span class="kw">IC1: all healthy processors use the same booked count. IC2: if the booking service is healthy, they all use 18.</span></li>
    <li class="w2"><span class="tn">Step 2</span><b>Compute in parallel</b><span class="kw">Each healthy processor works out 30 − 18 = 12 seats available.</span></li>
    <li class="w2"><span class="tn">Step 3</span><b>Vote on outputs</b><span class="kw">One faulty processor returns 9. The voter gets 12, 12, 9 and selects 12.</span></li>
  </ol>'''
t2_vis = f'''
  <h3>5.7 What is a Byzantine fault?</h3>
  <p>A Byzantine fault makes a component <b>behave inconsistently</b>. For example, it may send <b>different values to different receivers</b> for the same input. Topic 1 listed it as the third kind of fault that is hard to tolerate.</p>

  <h3>5.7.1 The Byzantine Generals Problem</h3>
  <p class="small">Named in the work of <b>Leslie Lamport</b> (2013 Turing Award, also known for LaTeX), <b>Robert Shostak</b> and <b>Marshall Pease</b>.</p>
  <p>Several divisions of the Byzantine army camp outside an enemy city, each led by its own general. The generals can talk <b>only by messenger</b>. After watching the enemy they must agree on <b>one common plan</b>: either <b>all attack</b> or <b>all retreat</b>.</p>
  {shot('t2-generals.jpg', 'Slide: generals around a castle, all attacking or all retreating', 'Left: every division attacks together. Right: every division retreats together. Either is fine; a split is not.')}
  <h4>The lieutenants compare messages</h4>
  {tri_traitor}
  <p class="small">Both lieutenants are loyal, and each sees only the order delivered to them. If each simply follows its own order, A attacks alone and B retreats. So they compare. But from A's point of view, two different stories fit what A sees:</p>
  {tbl(['What might have happened?', 'Commander told A', 'Commander told B', 'What B tells A'], [
   ['The commander gave conflicting orders. B reports honestly.', 'ATTACK', 'RETREAT', '"I received RETREAT."'],
   ['The commander gave the same order to both. B lies about it.', 'ATTACK', 'ATTACK', '"I received RETREAT."']])}
  <p class="small">A receives exactly the same messages in both rows, so A cannot tell who the traitor is.</p>

  <h3>Interactive consistency conditions</h3>
  <p>A commander must send an order to its n − 1 lieutenants such that:</p>
  {tbl(['Condition', 'Rule', 'In plain words'], [
   ['IC1 Agreement', 'All loyal lieutenants follow the same order.', 'Applies even when the commander is a traitor.'],
   ['IC2 Validity', 'If the commander is loyal, all loyal lieutenants follow the order the commander sent.', 'A loyal commander\'s order must be preserved.']])}
  <h4>Which condition is violated? (slide exercise)</h4>
  <p class="small">A and B are loyal in every row. The slides leave the last column blank; the answers below are <b>my own</b>.</p>
  {tbl(['Commander', 'A decides', 'B decides', 'Violated (my answer)'], [
   ['Faulty: told A Attack and B Retreat', 'Attack', 'Retreat', '<b>IC1</b>: loyal lieutenants disagree. IC2 does not apply (commander is faulty).'],
   ['Loyal: told both Attack', 'Retreat', 'Retreat', '<b>IC2</b>: they agree, but ignore a loyal commander\'s order.'],
   ['Faulty: told A Attack and B Retreat', 'Retreat', 'Retreat', '<b>Neither</b>: they agree, and IC2 does not apply.']])}
  <h4>IC1 and IC2 in software: the train controller</h4>
  {tbl(['What happens', 'How the software handles it'], [
   ['The controller is <b>healthy</b>. The route is clear, all safety checks pass, and it sends PROCEED to both computers.', 'Both choose PROCEED. This is <b>IC2, validity</b>: the healthy controller\'s instruction is kept.'],
   ['The controller is <b>faulty</b>. It sends PROCEED to A and STOP to B for the same decision.', 'After exchanging instructions, both see the conflict and apply a shared rule: <b>if commands conflict, choose STOP</b>. Both stop, so <b>IC1, agreement</b> holds. The train is held while the fault is investigated.']])}
  {shot('t2-train.jpg', 'Slide: signal controller sending PROCEED and STOP to two computers, train held at red', 'The slide\'s train example: the controller (commander) sends to Computer A and Computer B (the lieutenants), which exchange instructions; the train is held at red.')}

  <h3>5.7.2 The Byzantine generals and computers</h3>
  <h4>TMR with a faulty processor</h4>
  {voter('t2b', [18, 18, 18], [18, 18, 24], 18, 'TMR with a faulty processor: inputs 18, 18, 18; outputs 18, 18, 24; display 18', bad=(2,), src='Input source')}
  <p class="small">The source sends the same count to all three. The two healthy processors agree on 18, so the voter shows 18. This is Topic 1's TMR working as designed.</p>
  <h4>TMR with a faulty input source</h4>
  {voter('t2c', [18, 18, 24], [18, 18, 24], 18, 'TMR with a faulty input source: inputs 18, 18, 24; all processors healthy; display 18', src='Input source', src_bad=True)}
  <p class="small">All three processors work correctly, but the source sent two different counts for the same update. The slide asks: <i>what can the voter infer from 18, 18 and 24?</i> No answer is given. <b>My own answer:</b> only that the outputs disagree. The voter cannot tell a faulty processor from a faulty source, it may wrongly blame the healthy Processor 3, and nothing proves that 18 was the true value. Voting on outputs cannot fix a Byzantine <b>input</b>.</p>
  <h4>Conflicting reports during input exchange</h4>
  <p>Processors can compare their inputs <b>before</b> computing. But a faulty processor can send conflicting reports: Processor 3 tells Processor 1 "I received 18" and Processor 2 "I received 24".</p>
  <h4>Input agreement before computation</h4>
  {tbl(['Requirement', 'Rule'], [['IC1 Agreement', 'All non-faulty receivers use the same input value.'], ['IC2 Validity', 'If the sender is non-faulty, all non-faulty receivers use the value it sent.']])}
  <p class="small">Example from the slides: a computer lab has 30 seats and the healthy booking service reports 18 booked.</p>
  {agree_flow}

  <h3>The oral-message model</h3>
  <p>In the oral-message model, each sender chooses what to tell each receiver.</p>
  {tbl(['Message', 'What the receiver knows'], [['Direct message', 'Who sent it and what that participant said.'], ['Relayed report', 'Who forwarded the report. It has <b>no signed copy</b> of the original message.']])}
  {tbl(['Assumption', 'Rule', 'What it means for you as Lieutenant 1 (Lieutenant 2 says "The commander told me to retreat")'], [
   ['A1 Delivery', 'Every message sent is delivered correctly.', 'You receive exactly "Retreat", even if Lieutenant 2 is lying.'],
   ['A2 Sender identity', 'The receiver knows who sent it.', 'You know Lieutenant 2 sent the report. Whether the commander really said retreat is still unknown.'],
   ['A3 Missing message', 'The absence of a message can be detected.', 'If no report arrives by the end of the round, you know it is missing.']])}
  <div class="callout"><b>The limit:</b> with oral messages (no transferable signatures) you need <b>N ≥ 3m + 1</b>, where N = participants in the agreement protocol and m = maximum Byzantine faults. For <b>one</b> Byzantine fault you need at least <b>four</b> participants.</div>
  <h4>Why three participants are not enough</h4>
  <p class="small">The commander tells you (Lieutenant 1) <b>Attack</b>, and Lieutenant 2 tells you "The commander told me <b>Retreat</b>".</p>
  <div class="two"><div><h4>Possibility 1: the commander is loyal</h4><p>So Lieutenant 2 is lying. IC2 requires you to choose <b>Attack</b>.</p></div>
  <div><h4>Possibility 2: the commander is faulty</h4><p>It told you Attack and told Lieutenant 2 Retreat, and Lieutenant 2 reports honestly.</p></div></div>
  <p class="small"><b>My own explanation of why this breaks:</b> you see the same two messages in both cases, so you must act the same way: Attack. In possibility 2, Lieutenant 2 is in your mirror position (commander says Retreat, you report "he said Attack"), so by the same reasoning it chooses Retreat. Two loyal lieutenants disagree, and IC1 fails. With only three participants no rule can satisfy both conditions.</p>
  {shots(shot('t2-three-loyal.jpg', 'Slide: commander says attack to both; lieutenant 2 says he said retreat', 'Possibility 1: the commander is loyal and sent attack to both; Lieutenant 2 lies. Since the commander is loyal, IC2 requires you to choose Attack.'), shot('t2-three-faulty.jpg', 'Slide: commander says attack to lieutenant 1 and retreat to lieutenant 2', 'Possibility 2: the commander is faulty; Lieutenant 2 reports honestly. Lieutenant 1 sees the same messages in both.'))}

  <h3>5.7.4 Solutions</h3>
  {tbl(['Message model', 'Protocol', 'Example with one fault'], [
   ['Oral messages', 'Exchange reports over several rounds, then vote. Requires N ≥ 3m + 1.', 'At least four participants'],
   ['Signed messages', 'Forward signed orders, verify them and apply a shared decision rule.', 'Three participants can agree']])}
  <p class="small">A faulty commander signs "Attack" for Lieutenant 1 and "Retreat" for Lieutenant 2. How do they reach consensus?</p>
  <ol class="tl">
    <li><b>Forward</b><span>The lieutenants send each other the signed orders they received.</span></li>
    <li><b>Verify</b><span>Each checks both orders and sees the commander signed two different values.</span></li>
    <li><b>Decide</b><span>Both apply the same rule to the same set of orders, for example: choose Retreat when orders conflict.</span></li>
  </ol>
'''
t2_terms = terms([
 ('Byzantine fault', 'A fault that makes a component behave inconsistently, such as sending different values to different receivers.'),
 ('Interactive consistency', 'The pair of conditions IC1 and IC2 that an agreement protocol must meet.'),
 ('IC1 Agreement', 'All loyal (non-faulty) lieutenants follow the same order, even if the commander is a traitor.'),
 ('IC2 Validity', 'If the commander is loyal, all loyal lieutenants follow the order it sent.'),
 ('Input agreement protocol', 'Processors agree on one input value before computing in parallel and voting.'),
 ('Oral message', 'A message whose sender is known but which carries no signed copy when relayed.'),
 ('Signed message', 'A message with a signature that receivers can forward and verify, so a liar is exposed.'),
 ('N ≥ 3m + 1', 'Participants needed with oral messages to tolerate m Byzantine faults.'),
])
t2_boss = qa('State IC1 and IC2, and say which one protects a loyal commander.',
 '<p><b>IC1 Agreement:</b> all loyal lieutenants follow the same order, even when the commander is a traitor. <b>IC2 Validity:</b> if the commander is loyal, all loyal lieutenants follow the order it sent. IC2 protects a loyal commander\'s order.</p>', 1) + \
 qa('Why does voting on outputs not protect TMR from a faulty input source?',
 '<p>All three processors are healthy and compute correctly from what they received, so a source that sends 18, 18 and 24 makes a healthy processor output 24. The voter sees 18, 18, 24 and may blame a working processor; it cannot know the true value. The fix is an <b>input agreement</b> step (IC1 and IC2) before computing. (The voter part is my own answer; the slide leaves it as a question.)</p>', 2) + \
 qa('How many participants are needed to tolerate two Byzantine faults with oral messages? Show the working.',
 '<p>N ≥ 3m + 1 = 3 × 2 + 1 = <b>7</b> participants. (My own calculation from the slide formula; the slides work only the m = 1 case: four participants.)</p>', 3) + \
 qa('A faulty commander signs "Attack" for L1 and "Retreat" for L2. Show how signed messages let them agree.',
 '<ol><li><b>Forward:</b> each lieutenant sends the other the signed order it received.</li><li><b>Verify:</b> each checks both signatures and sees the commander signed two different values.</li><li><b>Decide:</b> both apply the same rule to the same set, for example retreat when orders conflict. Both retreat, so IC1 holds, with only three participants.</li></ol>', 4)

# ====================================================================== Topic 3: Degradation faults and software
standby = svg(780, 170,
  box(10, 30, 190, 70, ['Main processor', 'runs the monitor program'], small_rest=True)
  + box(295, 30, 190, 70, ['Watchdog timer', 'flags a missed heartbeat'], 'bx2', small_rest=True)
  + box(580, 30, 190, 70, ['Standby processor', 'takes over if main fails'], small_rest=True)
  + arr(200, 65, 295, 65, 't3a') + arr(485, 65, 580, 65, 't3a', fb=True)
  + txt(247, 55, 'heartbeat', 'ts') + txt(532, 55, 'alert', 'ts')
  + txt(390, 145, 'Redrawn idea of the slide "Why we need the standby processor?"', 'ts'),
  'Temperature monitor: main processor sends heartbeats to a watchdog timer, which alerts the standby processor', 't3a')
switched = svg(760, 260,
  box(20, 30, 170, 64, ['Server A', 'primary'], small_rest=True) + box(20, 160, 170, 64, ['Server B', 'backup'], 'bx2', small_rest=True)
  + box(300, 30, 170, 64, ['Error detector', 'watches A'], 'bx2', small_rest=True)
  + box(330, 150, 120, 84, ['Switch'], 'bxs') + box(580, 160, 160, 64, ['Students', 'get one output'], 'bx2', small_rest=True)
  + arr(190, 62, 300, 62, 't3b', dash=True) + arr(385, 94, 390, 150, 't3b', dash=True)
  + arr(190, 70, 330, 175, 't3b') + arr(190, 192, 330, 210, 't3b', dash=True) + arr(450, 192, 580, 192, 't3b')
  + txt(240, 54, 'heartbeat', 'ts') + txt(255, 232, 'after failover', 'ts'),
  'Switched dual redundancy: primary and backup servers feed a switch controlled by an error detector', 't3b')
static_dyn = '''<div class="bars" role="table" aria-label="Operating units after each failure: static versus dynamic redundancy">
    <div class="row" role="row"><span>Initially</span><span class="track"><span class="fill" style="width:100%"></span></span><span>static 4 · dynamic 2 + 2 spares</span></div>
    <div class="row" role="row"><span>1st failure</span><span class="track"><span class="fill" style="width:75%"></span></span><span>static 3 · dynamic 2 + 1 spare</span></div>
    <div class="row" role="row"><span>2nd failure</span><span class="track"><span class="fill" style="width:50%"></span></span><span>static 2 · dynamic 2 + 0 spares</span></div>
    <div class="row" role="row"><span>3rd failure</span><span class="track"><span class="fill" style="width:25%"></span></span><span>static 1 · dynamic 1: both below 2</span></div>
  </div>'''
t3_vis = f'''
  <p class="small">Week 11 deck, Chapter 6. It opens by recalling Topic 1's four approaches and highlights <b>fault tolerance</b>: this topic is about the hardware and software that make tolerance real.</p>
  <h3>6.1 Impact of fault tolerance on software</h3>
  <h4>1. Target platform architecture</h4>
  <p>The platform the software runs on can be <b>much more complicated than expected</b>. Some equipment would not be needed just to execute the software, but the software must still run properly on the actual platform with all that equipment present.</p>
  <p class="small">Example: a temperature monitor reads a sensor, shows the temperature and raises an alarm when it is too high. One processor with memory can run it, and another processor acts as <b>standby</b>.</p>
  {standby}
  {shot('t3-standby.jpg', 'Slide: main processor, watchdog timer, standby processor', 'The slide\'s picture: the main processor runs the monitor, the watchdog flags a missed heartbeat, the standby takes over.')}
  <h4>2. Software functionality: the four phases again</h4>
  {tbl(['Phase', 'What the software does'], [
   ['Detect errors', 'Compare readings from different hardware components and flag disagreements.'],
   ['Assess the damage', 'Examine component data or run diagnostics to find which components have failed.'],
   ['Establish a consistent state', 'Reconfigure the hardware and update the software to use the working components.'],
   ['Continue service', 'Start, stop or reconfigure components to keep essential functions running.']])}
  <p class="small">The system may give a different or reduced level of service, and managing that change can need extensive software processing.</p>
  <h4>Example: a room monitor with three sensors (shows a temperature when at least two agree)</h4>
  {phases(['Sensors A and B report 25°C, C reports 48°C. The software flags the disagreement: a symptom, cause not yet confirmed.',
           'A diagnostic test confirms C has failed. The software checks A and B are still available.',
           'C is taken out of service, its last reading discarded, and the logic updated to use A and B. Display and alarm use the same two sensors.',
           'While A and B agree within tolerance, the temperature is shown. If they disagree, it shows an "uncertain reading" warning.'])}

  <h3>6.2 Redundancy</h3>
  <h4>6.2.1 Redundancy and replication</h4>
  <p><b>Redundancy</b> provides extra resources so a system can keep providing service when a component fails. <b>Replication</b> is one form of it: more copies of a component than the service needs (a temperature monitor needs one processor; with two, the standby can take over).</p>
  <p class="small"><b>Cost of replication:</b> if one component is enough, buying two roughly doubles its cost. Lower-cost designs can tolerate specified faults with less than a complete copy. The design question is <b>"What extra equipment do we need to keep the service running?"</b></p>
  <h4>Example 1: parity</h4>
  <p>Memory parity adds one check bit, the <b>parity bit</b>, to a group of data bits: redundancy without copying the data. With <b>even parity</b> the parity bit makes the total number of 1s even; with odd parity, odd. On every read the hardware checks the group still obeys the rule. The designer picks how many bits each parity bit protects (such as 8 or 32) based on the expected pattern of faults.</p>
  {tbl(['What happens', 'Data bits', 'Parity bit', 'Total 1s', 'Check result'], [
   ['Original value', '1011', '1', '4', 'Pass'], ['One data bit flips', '1001', '1', '3', 'Error detected'],
   ['The parity bit flips', '1011', '0', '3', 'Error detected'], ['Two data bits flip', '1000', '1', '2', '<b>Error goes undetected</b> (passes)']])}
  <p class="small"><b>Detection rule:</b> parity detects any <b>odd</b> number of flipped bits in the group. An even number of flips preserves parity.</p>
  {phases(['Hardware detects a mismatch with the expected parity.', 'The check cannot say which bit changed, so the whole group is treated as unreliable.',
           'Restoring the original value needs another recovery mechanism.', 'The operation stops before using the suspect data. A higher-level mechanism may resume, for example by loading a verified copy.'], 'What happens with parity')}
  <div class="callout"><b>Slide story:</b> a quiz system stores a mark of 11/15 as 1011 with parity 1. It reads back 1001 (9) with parity 1: three 1s, so a parity error. It cannot tell whether a data bit or the parity bit flipped, so it distrusts the mark, restores 11 from a verified copy of the saved submission, and if no copy exists shows "Mark unavailable" instead of the suspect value.</div>
  <h4>Example 2: mirrored disks</h4>
  <p>A disk mirror uses <b>two disks</b>, each with a complete copy of the data. Every update is written to both, and reads can come from either. Two 1 TB disks give <b>1 TB</b> of usable mirrored storage.</p>
  {shot('t3-mirror.jpg', 'Slide: two disks with identical copies and identical write operations', 'Identical write operations go to both disks; reads come from one disk, chosen for efficiency.')}
  <ol class="tl">
    <li><b>Disk A fails</b><span>The file system carries on with Disk B: <b>fault masking</b>.</span></li>
    <li><b>Degraded mode</b><span>Users still reach their files, but B holds the only complete, up-to-date copy.</span></li>
    <li><b>Window of vulnerability</b><span>If B also fails before the rebuild, the file service can stop.</span></li>
    <li><b>Resilvering</b><span>Replace or repair A and copy the data from B to A.</span></li>
    <li><b>Full redundancy</b><span>Both disks hold complete copies; the mirror can tolerate one failure again.</span></li>
  </ol>
  <h4>6.2.2 Large vs small component redundancy</h4>
  <p class="small">Designers choose the size of the unit protected: a whole subsystem, one component or one memory word. Smaller units can cost more (check bits, checking circuits, connections) but damage assessment improves: a fault found only "somewhere in a big unit" condemns the whole unit, while small units can be isolated one by one.</p>
  {tbl(['What happens?', 'Whole A–B pairs replicated', 'A and B replicated separately'], [
   ['Normal operation', 'Fixed pairs A1–B1 and A2–B2.', 'Either A can connect to either B.'],
   ['A1 fails', 'The whole A1–B1 pair leaves service, including the healthy B1. A2–B2 carries on.', 'Only A1 is isolated. A2–B2 carries on, B1 stays available.'],
   ['B2 then fails', 'Neither fixed pair works. <b>Service stops.</b>', 'The system connects A2 to B1. <b>Service continues.</b>']])}
  <p class="small">Slide example: A is a scanner, B a printer; a photocopy needs one working scanner linked to one working printer. In the flexible design copying survives A1 and B2 failing; it stops only if A2 also fails after A1.</p>
  {shot('t3-copier.jpg', 'Slide: copiers made of scanner A and printer B in fixed and flexible designs', 'Fixed design: losing A1 and B2 stops copying. Flexible design: either scanner can send to either printer, so copying continues until A2 also fails.')}
  <h4>6.2.3 Static vs dynamic redundancy</h4>
  {tbl(['Design question', 'Static redundancy', 'Dynamic redundancy with powered-down spares'], [
   ['Which units operate normally?', 'All units operate from the start.', 'j units operate and detect errors; k more stay powered down as <b>cold spares</b>.'],
   ['An active unit fails?', 'The rest carry on. The active count drops by one.', 'Power on a spare, initialise it, reconfigure. A successful takeover restores the active count.']])}
  <p class="small">Four units installed, service needs at least two. Each failure hits an active unit and each spare starts successfully (static: A, B, C, D all run with a voter; dynamic: A, B run, C, D wait). Bar length = static units operating.</p>
  {static_dyn}
  <p class="small">After the second failure the dynamic system still serves, but its last spare is in use. After the third, both fall below two units: service is no longer available.</p>
  <div class="two"><div><h4>Why keep a spare powered down?</h4><p>Less power and heat; reduced thermal stress may extend its life.</p></div>
  <div><h4>The catch</h4><p>It is still exposed to temperature changes, vibration, humidity and damage, and may fail when powered on. Even a healthy spare takes time to start, so service may pause during takeover.</p></div></div>

  <h3>6.3 Redundant architectures</h3>
  <p>A redundant architecture arranges extra hardware or software so the system can tolerate anticipated faults. It can protect a whole processor or memory, a functional or memory unit, or one component. <b>Is it worth the cost?</b></p>
  {tbl(['When the cost arises', 'What the system requires'], [
   ['During development', 'Extra hardware and software, system-specific fault-handling mechanisms, and verifying and validating the design.'],
   ['During operation', 'More power, more heat to remove, more weight and more space.']])}
  <h4>6.3.1 Dual redundancy detects disagreement</h4>
  <p>Two units get the same input and run on a <b>shared clock</b>. A <b>comparator</b> checks whether their outputs agree. A mismatch signals an error, but two outputs alone cannot show which unit is right, so the software needs a defined response (flag the result as unreliable, request a diagnostic).</p>
  {shot('t3-dual.jpg', 'Slide: two units on a shared clock feeding a comparator', 'Dual redundancy: Unit 1 and Unit 2 share the input, the clock and the power; a comparator produces the output.')}
  {phases(['The comparator detects different outputs.', 'It cannot identify the faulty component, so the whole system is treated as unreliable.',
           'The system shuts down to stop further use of its output.', 'Service stops. In monitoring, a warning tells the operator the reading is unavailable.'], 'Basic dual-redundant system')}
  <p class="small"><b>Why accept a design that shuts down?</b> A visible "reading unavailable" warning can be more useful than a plausible but wrong reading. Trade-off: the MTTF can be <b>shorter than a single unit\'s</b>, because a fault in either unit stops service.</p>
  <p class="small"><b>Avoiding false alarms:</b> two healthy units can seem to disagree if they do different work or answer at different times. So distribute the <b>same input</b> (one temperature sample to both), make execution <b>deterministic</b> (control event and thread order), and <b>compare at defined points</b> (synchronise at the end of the same cycle).</p>
  <h4>6.3.2 Switched dual redundancy</h4>
  <p>Two units can provide the service, but only <b>one unit's output reaches users</b> at a time. Slide example: a university assignment portal.</p>
  {switched}
  {shot('t3-switched.jpg', 'Slide: two units, error detection mechanism and a switch', 'The slide\'s switched dual figure: an error detection mechanism watches Unit 1 and controls the switch that picks the output.')}
  {tbl(['Part', 'Role'], [['Primary unit', 'Server A normally takes submissions and sends receipts.'], ['Backup unit', 'Server B can take over if A fails.'],
   ['Error detector', 'Monitors A and signals a suspected failure.'], ['Switch', 'Forwards A\'s output; once B is ready, forwards B\'s instead.']])}
  <p class="small">Moving service from primary to backup is <b>failover</b>. Basic dual redundancy compares two outputs; here a switch <b>selects</b> one.</p>
  {tbl(['Detection mechanism', 'What it checks'], [
   ['Watchdog timer', 'Expects a regular "I\'m running" signal, the <b>heartbeat</b>. A missed deadline raises an alert.'],
   ['Data checks', 'Parity bits or checksums catch changes to stored or sent data; some error-correcting codes fix a single-bit error.'],
   ['Memory and arithmetic checks', 'Catch operations such as writing to protected memory or an impossible arithmetic result.']])}
  {tbl(['Type of spare', 'Before the primary fails', 'What takeover requires'], [
   ['Cold', 'No application work; may be powered off.', 'Start, launch the application, restore state. Usually the <b>longest</b> delay.'],
   ['Warm', 'Keeps some state (such as recent submissions) and does part of the preparation.', 'Bring state up to date and start full processing.'],
   ['Hot', 'Runs the same computations with synchronised state; only the primary\'s output reaches users.', 'Switch the output. Usually the <b>shortest</b> delay.']])}
  <p class="small">The spare's <b>state</b> is what it needs to carry on, such as saved submissions and active sessions.</p>
  {phases(['The watchdog alerts after Server A misses its heartbeat deadline.', 'A is treated as suspect; the system checks B is ready.',
           'B starts or catches up, works out which submissions were saved, and the switch directs service to B.', 'Students submit through B. The portal now has <b>no spare</b> until another backup is ready.'], 'Assignment portal')}
  <ul class="traps"><li><b>Service resumes before repair</b>, so it suits business systems and network services where a brief interruption is fine.</li>
  <li><b>Recovery takes time:</b> users may see a delay, sign in again or retry an unfinished request.</li>
  <li><b>Software must preserve completed work:</b> the backup must tell a completed transaction from an interrupted one.</li></ul>
  <h4>6.3.3 N-modular redundancy</h4>
  <p><b>N identical modules</b> get the same input and compute in parallel; a <b>voter</b> picks the output. With <b>majority voting</b> more than half must agree. Two modules only reveal disagreement; a third lets two matching answers form a majority: <b>triple modular redundancy (TMR)</b>.</p>
  {shots(shot('t3-nmr.jpg', 'Slide: N units on a shared clock feeding a voter', 'N-modular redundancy: Unit 1 to Unit N on a shared clock, all feeding the voter.'), shot('t3-hybrid.jpg', 'Slide: hybrid redundancy figure with phase table', 'Hybrid redundancy: N − S units vote, the rest wait as spares, with the slide\'s four-phase table.'))}
  {tbl(['Unit A', 'Unit B', 'Unit C', 'What the voter does (correct reading 25°C)'], [
   ['25°C', '25°C', '25°C', 'Outputs 25°C. All agree.'], ['25°C', '25°C', '48°C', 'Outputs 25°C despite C\'s error.'],
   ['25°C', '31°C', '48°C', '<b>No majority.</b> The rule cannot pick a result.'], ['25°C', '48°C', '48°C', 'Outputs <b>48°C</b>: two faulty units agreeing win.']])}
  <h4>Hybrid redundancy</h4>
  <p>Active units vote, and spares replace failed units. With N installed and S powered-down spares, <b>N − S</b> are active at first. Example: A, B, C active, D a powered-down spare.</p>
  {phases(['A and B say 25°C, C says 48°C. The voter sees the disagreement and selects 25°C.', 'Assuming one faulty unit, C is suspect and removed from voting.',
           'D is powered on, given the current data and synchronised with A and B before it may vote.', 'A, B and D give three votes again. The only spare is used.'])}
  <p class="small"><b>Why hybrid?</b> Long service without maintenance (a remote monitoring station or spacecraft link, where repair is hard). But software must prepare the replacement (correct data and timing, or it votes on an old reading), the application must tolerate a brief switchover, and software must track how many spares remain.</p>
'''
t3_terms = terms([
 ('Degradation fault', 'A hardware fault from components wearing out; the failure mode may be known but not when it will happen.'),
 ('Redundancy', 'Extra resources that let a system keep providing service when a component fails.'),
 ('Replication', 'Having more copies of a component than the service needs.'),
 ('Parity bit', 'One check bit that makes the number of 1s even (or odd). Detects any odd number of flips.'),
 ('Degraded mode', 'Still serving after a failure, but with less (or no) remaining protection.'),
 ('Window of vulnerability', 'The time before redundancy is restored, when one more failure stops the service.'),
 ('Resilvering', 'Rebuilding a mirror by copying the surviving disk to the replaced one.'),
 ('Static vs dynamic redundancy', 'All units run from the start vs some units wait as powered-down spares.'),
 ('Comparator', 'Checks whether two outputs agree (dual redundancy).'),
 ('Failover', 'Moving service from the primary unit to the backup.'),
 ('Heartbeat / watchdog', 'A regular "I\'m running" signal / the timer that raises an alert when it is missed.'),
 ('Cold, warm, hot spare', 'Idle and maybe off / partly prepared with some state / fully synchronised; longest to shortest takeover.'),
 ('Hybrid redundancy', 'N-modular voting plus powered-down spares: N − S units active at first.'),
])
t3_boss = qa('Data 1011 is stored with even parity. Give the parity bit, then say which of these reads are caught: 1001/1, 1011/0, 1000/1.',
 '<p>1011 has three 1s, so the parity bit is <b>1</b> (total four). 1001 with 1: three 1s, odd, <b>caught</b>. 1011 with 0: three 1s, <b>caught</b>. 1000 with 1: two 1s, even, <b>not caught</b>, because two flipped bits preserve parity.</p>', 1) + \
 qa('Four units, service needs two. Compare static and dynamic redundancy after one, two and three failures.',
 '<p>Static (all four run): 3, then 2, then 1 operating. Dynamic (two run, two cold spares): 2 with 1 spare, 2 with 0 spares, then 1. Both serve after two failures, both fail after the third. Dynamic saves power and heat, but each takeover may pause service and a spare may fail when powered on.</p>', 2) + \
 qa('Why can basic dual redundancy have a shorter MTTF than one unit, and why would anyone use it?',
 '<p>A fault in <b>either</b> unit causes a mismatch, and since the comparator cannot tell which is right, the system shuts down. Two units means roughly twice the chances of a stopping fault. It is used where a visible "reading unavailable" warning is better than a plausible wrong reading, as in monitoring.</p>', 3) + \
 qa('Compare cold, warm and hot spares for the assignment portal on deadline night.',
 '<p><b>Cold:</b> no work, maybe off; must start, launch and restore state: longest delay. <b>Warm:</b> keeps some state such as recent submissions; must catch up then start full processing. <b>Hot:</b> runs the same computations with synchronised state; only the switch changes: shortest delay. On deadline night the hot spare loses the least time.</p>', 4) + \
 qa('A TMR voter receives 25, 48, 48 when the true value is 25. What happens, and which earlier idea predicted it?',
 '<p>The voter outputs 48: two faulty units agreeing form a wrong majority. Topic 1\'s "limits of TMR" said exactly this: two processors can agree on a wrong value.</p>', 5)

# ====================================================================== story, cheat sheet, flashcards
story = [
 (1, 'Faults will happen: now what?', 'Once potential faults are identified, each one needs a plan.',
  'Four approaches: avoid, eliminate, tolerate, forecast. Tolerance runs in four phases; TMR votes 2 out of 3.', 'TMR trusts that a faulty part tells everyone the same thing. What if it lies differently to each?'),
 (2, 'When a part lies two ways', 'A Byzantine fault sends different values to different receivers.',
  'Interactive consistency (IC1, IC2), input agreement before computing, N ≥ 3m + 1 with oral messages, or signed messages.', 'Every answer needs extra units and messages. What does that redundancy cost, and what must the software do?'),
 (3, 'Redundancy meets software', 'Parts wear out, and keeping service needs spare equipment and the software to manage it.',
  'Replication, parity, mirrors, static and dynamic spares, dual, switched dual, N-modular and hybrid designs.', 'Spares run out and windows of vulnerability remain: back to forecasting whether the risk is acceptable.'),
]
story_html = '<ol class="story">' + ''.join(
    f'<li class="w{n}"><a href="#week-{n}"><span class="wk">Topic {n}</span><h3>{t}</h3>'
    f'<p><b>Problem</b>{p}</p><p><b>Fix</b>{s}</p><p class="but"><b>But then</b>{b}</p></a></li>' for n, t, p, s, b in story) + '</ol>'

numbers = [('4', 'approaches: avoidance, elimination, tolerance, forecasting'), ('4', 'phases: detect, assess, restore, continue'),
           ('4', 'elimination steps: detect, identify, repair, verify'), ('5', 'forecasting steps (model is hardest)'),
           ('2 of 3', 'TMR majority; 15, 15, 20 → 15'), ('N ≥ 3m + 1', 'oral messages; 4 participants for one fault'),
           ('3', 'participants enough with signed messages'), ('A1 A2 A3', 'delivered · sender known · absence detected'),
           ('30 − 18 = 12', 'lab seats example; voter gets 12, 12, 9'), ('odd', 'parity catches any odd number of flips'),
           ('2 × 1 TB = 1 TB', 'usable mirrored storage'), ('4 → 3 → 2 → 1', 'static units after each failure (needs 2)'),
           ('2 · 2 · 2 · 1', 'dynamic units operating (spares 2 · 1 · 0 · 0)'), ('N − S', 'active units at first in hybrid redundancy'),
           ('0.46617815', 'the value that triggers the forecasting example\'s fault')]
numbers_html = '<ul class="nums">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in numbers) + '</ul>'
traps = [
 '<b>Elimination</b> removes faults (mainly before deployment); <b>tolerance</b> lives with the faults that remain.',
 '<b>Error recovery</b> = damage assessment + state restoration, not all four phases.',
 'Allowed disruption of <b>zero</b> means the fault must be <b>masked</b>.',
 'TMR can output a <b>wrong</b> value if two units agree on it; the voter and power supply are shared single points.',
 '<b>IC1</b> applies even to a traitor commander; <b>IC2</b> only when the commander is loyal.',
 'Voting on outputs cannot fix a faulty <b>input source</b>: agree on the input first.',
 '<b>Three</b> participants are not enough for one Byzantine fault with <b>oral</b> messages, but are with <b>signed</b> messages.',
 'Parity <b>detects</b> but cannot say <b>which</b> bit flipped; two flips go unnoticed.',
 'A mirror of two 1 TB disks gives <b>1 TB</b>, not 2 TB.',
 'Basic dual redundancy <b>detects</b> but cannot <b>choose</b>: it shuts down, and its MTTF can be shorter than one unit.',
 'Comparator = compares two outputs (dual). Switch = selects one output (switched dual). Voter = majority (N-modular).',
 '<b>Cold</b> spare: longest takeover. <b>Hot</b> spare: shortest.',
]
traps_html = '<ul class="traps">' + ''.join(f'<li>{t}</li>' for t in traps) + '</ul>'
cards = [
 ('Four approaches to faults', 'Avoidance (prevent), elimination (find and remove), tolerance (keep operating), forecasting (assess what remains).'),
 ('Fault avoidance for software', 'Systematic design and coding rules: initialise variables, add a default branch to every switch. Coding standards; tools check some.'),
 ('Fault elimination steps', 'Detect, identify, repair, verify (and check the repair added no new faults).'),
 ('Infant mortality', 'Early-life failures; run components for a controlled test period and replace failures before deployment.'),
 ('Fault tolerance outcomes', 'Keep normal service, give a predefined reduced service, or enter a safe state.'),
 ('Why faults are hard to tolerate', 'Degradation: unknown timing. Design: unpredictable location and effects. Byzantine: inconsistent information.'),
 ('Semantics of fault tolerance', 'During the response, after the response, duration of disruption (zero means mask).'),
 ('Four phases', 'Error detection, damage assessment, state restoration, continued service. Recovery = middle two.'),
 ('Limits of TMR', 'Two units agreeing on a wrong value; isolation leaves two that cannot break a tie; shared voter, power or design faults.'),
 ('Forecasting process', 'Confirm other approaches impractical, assess consequences, build a statistical model (hardest), estimate risk, compare with what stakeholders accept.'),
 ('Byzantine fault', 'A component behaves inconsistently, e.g. sends different values to different receivers for the same input.'),
 ('IC1 and IC2', 'Agreement: loyal lieutenants follow the same order. Validity: a loyal commander\'s order is followed.'),
 ('Input agreement protocol', 'Agree on input, compute in parallel, vote on outputs.'),
 ('Oral-message assumptions', 'A1 every message delivered correctly; A2 receiver knows the sender; A3 a missing message is detected.'),
 ('N ≥ 3m + 1', 'Participants needed with oral messages for m Byzantine faults. One fault needs four.'),
 ('Signed messages', 'Forward, verify, decide with a shared rule. Three participants can agree.'),
 ('Redundancy vs replication', 'Redundancy: extra resources to keep service. Replication: one form, more copies than needed.'),
 ('Parity', 'One check bit; even parity makes the 1s even. Detects any odd number of flips, cannot locate the bit.'),
 ('Mirrored disks', 'Two full copies. One fails: masking, degraded mode, window of vulnerability. Rebuild: resilvering.'),
 ('Large vs small units', 'Small units cost more checking but let you isolate only the failed part, keeping more working.'),
 ('Static vs dynamic redundancy', 'All units run from the start vs j run and k wait as powered-down (cold) spares.'),
 ('Dual redundancy', 'Two units, shared clock, comparator. Mismatch: cannot tell who is right, so shut down.'),
 ('Switched dual redundancy', 'Primary, backup, error detector, switch. Failover moves service to the backup.'),
 ('Cold, warm, hot spares', 'Idle/off (longest takeover), partial state, fully synchronised (shortest takeover).'),
 ('N-modular and hybrid', 'N modules plus a majority voter (TMR is N = 3). Hybrid adds S powered-down spares; N − S active.'),
]
cards_html = flashcards(cards)


def W(n, *a):
    return week(n, *a, mid=quiz(n) + scenario(n), end=mock(n, f'Topic {n}') + done_button(n, f'Topic {n}'))


weeks_html = ''.join([
 W(1, '', 'Dealing with faults', 'Dealing with Faults, Part 1 (sections 5.1 to 5.6).',
   psn('Once potential faults are identified, you have to decide how to deal with each one.',
       'Four approaches: avoid, eliminate, tolerate and forecast. Tolerance runs in four phases, shown with triple modular redundancy.',
       'TMR assumes a faulty part gives everyone the same wrong answer. What if it tells each receiver something different?'), MAPS[1], t1_vis, t1_terms, t1_boss),
 W(2, '', 'Byzantine faults', 'Dealing with Faults, Part 2 (section 5.7).',
   psn('A Byzantine fault behaves inconsistently: it sends different values to different receivers, so honest parts end up disagreeing.',
       'Interactive consistency (IC1 agreement, IC2 validity), input agreement before computing, and enough participants (N ≥ 3m + 1) or signed messages.',
       'Every fix needs extra units and messages. What does that redundancy cost, and what must the software do with it?'), MAPS[2], t2_vis, t2_terms, t2_boss),
 W(3, '', 'Degradation faults and software', 'Degradation Faults and Software, Part 1 (Week 11, sections 6.1 to 6.3).',
   psn('Hardware wears out at unknown times. Keeping service needs spare equipment, and software that detects, assesses, restores and continues.',
       'Redundancy: replication, parity, mirrors, static and dynamic spares, and the dual, switched dual, N-modular and hybrid architectures.',
       'Spares run out and windows of vulnerability remain. Is the leftover risk acceptable? That is Topic 1\'s fault forecasting again.'), MAPS[3], t3_vis, t3_terms, t3_boss),
])
nav = '<a class="wx" href="#big-picture">Big picture</a>' + ''.join(f'<a class="w{n}" href="#week-{n}">Topic {n}</a>' for n in range(1, 4)) + '<a class="wx" href="#cheat-sheet">Cheat sheet</a><a class="wx" href="#drill">Flashcards</a>'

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
<title>CSE342 Notes: Dependable Software Systems Engineering</title>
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
  <img class="subj" src="../assets/subjects/cse342.svg" width="96" height="96" alt="">
  <p class="eyebrow">CSE342 · Dependable Software Systems Engineering</p>
  <h1>Topics 1 to 3, as one story</h1>
  <p class="lead">Every topic exists because the one before it left a gap. Read it as <b>problem, solution, new problem</b>, and the facts hang together. Every topic ends with a <b>quick check</b>, a <b>"You're the engineer"</b> scenario, boss-fight questions and a <b>mock test</b>; your progress is saved in this browser.</p>
  <nav class="jump" aria-label="Jump to a section">{nav}</nav>
</header>
{progress_bar()}
<main>

<section id="big-picture" class="bigp wx">
  <h2 class="sec">Big picture: read this first</h2>
  <p class="headsup"><b>One question runs through all three topics:</b> faults will exist in any real system, so how do you keep it dependable anyway? Topic 1 gives the four answers (avoid, eliminate, tolerate, forecast) and the four phases of tolerance. Topic 2 meets the nastiest fault, one that lies differently to different parts, and shows how honest parts can still agree. Topic 3 builds tolerance out of real redundant hardware and shows what the software must do to run it.</p>
  <h3>The chain: each topic fixes a gap the last one left</h3>
  <ol class="chain c3">
    <li class="w1"><span class="tn">Topic 1</span><b>Dealing with faults</b><span class="kw">Avoidance, elimination, tolerance, forecasting; four phases; TMR</span><span class="bridge">But a faulty part can lie differently to each receiver &hellip;</span></li>
    <li class="w2"><span class="tn">Topic 2</span><b>Byzantine faults</b><span class="kw">Generals problem, IC1 and IC2, input agreement, N ≥ 3m + 1, signed messages</span><span class="bridge">But all of this needs extra units, and they cost &hellip;</span></li>
    <li class="w3"><span class="tn">Topic 3</span><b>Degradation faults and software</b><span class="kw">Replication, parity, mirrors, static and dynamic spares, dual, switched, N-modular, hybrid</span><span class="bridge">Back to Topic 1: forecast the risk that is left</span></li>
  </ol>

  <h3>How Topic 1 connects to Topic 3</h3>
  <p class="small">Topic 3's deck opens by recalling Topic 1's table of four approaches and highlighting <b>fault tolerance</b>. Topic 1 introduced TMR and the four phases; Topic 3 uses the same four phases for every design (parity, mirrors, dual, switched dual, hybrid) and widens TMR into N-modular redundancy. The loop back to forecasting is my own link: Topic 3 leaves risks (spares run out, windows of vulnerability), and Topic 1 says forecasting is how stakeholders decide whether such leftover risk is acceptable.</p>
  <div class="promise tbl-wrap"><table><thead><tr><th>Topic 1 raised &hellip;</th><th>Answered in &hellip;</th></tr></thead><tbody>
    <tr><td>Byzantine faults are hard to tolerate</td><td><b>Topic 2</b> (interactive consistency, oral and signed messages).</td></tr>
    <tr><td>TMR: two units can agree on a wrong value; shared parts</td><td><b>Topic 2</b> (faulty input source) and <b>Topic 3</b> (25, 48, 48 gives 48).</td></tr>
    <tr><td>Degradation faults: known failure mode, unknown time</td><td><b>Topic 3</b> (redundancy and spares).</td></tr>
    <tr><td>The four phases of fault tolerance</td><td><b>Topic 3</b> (every example walks through them).</td></tr></tbody></table></div>

  <h3>Four threads that run through all three topics</h3>
  <p class="small">These links are my own summary of the slides, to show how the topics connect. They are not slide text.</p>
  <div class="tbl-wrap"><table><thead><tr><th>Thread</th><th class="t1">T1 Dealing with faults</th><th class="t2">T2 Byzantine faults</th><th class="t3">T3 Degradation and software</th></tr></thead><tbody>
    <tr><th>The four phases</th><td>Defined; applied to TMR</td><td>Detecting a conflict, then agreeing on a value</td><td>Applied to the monitor, parity, mirrors, dual, switched dual, hybrid</td></tr>
    <tr><th>Voting and agreement</th><td>TMR voter: two of three</td><td>IC1 and IC2; agree on input before voting on outputs</td><td>Comparator, switch, majority voter</td></tr>
    <tr><th>Assumptions</th><td>Single-fault assumption; working voter</td><td>A1 to A3; N ≥ 3m + 1</td><td>Each spare starts; one faulty unit</td></tr>
    <tr><th>Cost</th><td>Avoidance cheapest; tolerance needs resources</td><td>More participants or signatures</td><td>Double hardware, power, heat, weight, space</td></tr></tbody></table></div>

  <h3>If you remember only three sentences</h3>
  <ol class="five">
    <li><b>Topic 1:</b> deal with each fault by avoiding, eliminating, tolerating or forecasting it; tolerance runs in four phases (detect, assess, restore, continue), as in TMR.</li>
    <li><b>Topic 2:</b> a Byzantine part tells different receivers different things, so honest parts need interactive consistency, which takes N ≥ 3m + 1 participants with oral messages or fewer with signed ones.</li>
    <li><b>Topic 3:</b> redundancy (replication, parity, mirrors, spares, dual, switched dual, N-modular, hybrid) keeps service through degradation faults, and the software must run the four phases and track what protection is left.</li>
  </ol>
</section>

<section id="story" class="band">
  <h2 class="sec">Previously on CSE342</h2>
  <p class="small">Tap a card to jump to that topic. Read the "But then" line, then the next card&rsquo;s "Problem": they are the same idea.</p>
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
<footer class="foot"><p>Built from the three CSE342 lecture decks: Dealing with Faults Part 1, Dealing with Faults Part 2 and Degradation Faults and Software Part 1 (Week 11). Written in my own words with redrawn diagrams, plus cropped lecture-slide pictures (marked "Lecture slide"), which belong to the lecturer. Answers the slides leave blank are labelled as my own. Quizzes, scenarios and mock tests use only facts on this page; scenarios are my own practice stories.</p></footer>
<dialog id="lightbox" aria-label="Enlarged picture"><button type="button" class="close" aria-label="Close">Close</button><img alt=""></dialog>
<script>
{JS}
</script>
</body>
</html>'''
open(os.path.join(OUT, 'index.html'), 'w').write(PAGE)
print('cse342 ok', len(PAGE))
