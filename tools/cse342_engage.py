"""Engagement content for the CSE342 page: quick checks, "You're the engineer" scenarios and mock tests,
one set per topic. The markup comes from engage_lib.py (shared with CMT322 and CST435).

Every quiz and mock answer comes from the lecture material already on the page. The scenarios are my own
practice stories built on those facts, and the page says so."""
import engage_lib as L

KEY = 'storymode-cse342-v1'

# topic -> list of (question, [options], index of the right option, why)
QUIZ = {
    1: [('Which approach keeps the system running despite faults that remain?', ['Fault avoidance', 'Fault elimination', 'Fault tolerance', 'Fault forecasting'], 2,
         'Fault tolerance. Avoidance prevents faults, elimination removes them before deployment, forecasting assesses the ones left over.'),
        ('Error recovery is made of which two phases?', ['Error detection and continued service', 'Damage assessment and state restoration', 'Detect and repair', 'Avoidance and elimination'], 1,
         'The slides: error recovery comprises damage assessment and state restoration.'),
        ('A TMR voter receives 15, 15 and 20. It outputs ...', ['20', '15', 'nothing: no majority', 'the average'], 1,
         'At least two processors agree on 15, so the voter selects 15.'),
        ('Which is usually the hardest step of fault forecasting?', ['Confirming the fault cannot be avoided', 'Assessing consequences', 'Building an accurate model of how often failures occur', 'Comparing with what stakeholders accept'], 2,
         'The slides name the statistical model of failure frequency as the hardest step.')],
    2: [('A Byzantine fault is a component that ...', ['stops sending anything', 'sends different values to different receivers for the same input', 'always sends the same wrong value', 'runs too slowly'], 1,
         'It behaves inconsistently, for example by telling two receivers different things.'),
        ('IC2 (validity) says ...', ['all loyal lieutenants follow the same order', 'if the commander is loyal, loyal lieutenants follow the order it sent', 'every message is delivered', 'the receiver knows the sender'], 1,
         'IC2 protects a loyal commander\'s order. IC1 is agreement.'),
        ('With oral messages, how many participants are needed to tolerate one Byzantine fault?', ['2', '3', '4', '7'], 2,
         'N ≥ 3m + 1, so with m = 1 you need at least 4.'),
        ('Assumption A3 of the oral-message model says ...', ['every message is delivered correctly', 'the receiver knows who sent a message', 'the absence of a message can be detected', 'messages are signed'], 2,
         'A1 delivery, A2 sender identity, A3 a missing message can be detected.')],
    3: [('Data 1011 with even parity. Which read is NOT caught by the parity check?', ['1001 with parity 1', '1011 with parity 0', '1000 with parity 1', 'All are caught'], 2,
         '1000 + parity 1 has two 1s, an even count, so it passes: two flipped bits preserve parity.'),
        ('A mirror has lost Disk A and runs on Disk B only. This state is called ...', ['resilvering', 'degraded mode', 'hot spare', 'fault forecasting'], 1,
         'Degraded mode. If B also fails before the rebuild, service can stop: the window of vulnerability.'),
        ('Which spare usually gives the shortest takeover delay?', ['Cold', 'Warm', 'Hot', 'All the same'], 2,
         'A hot spare already runs the same computations with synchronised state; only the output switch changes.'),
        ('Basic dual redundancy finds a mismatch. What does it do?', ['Picks the larger output', 'Shuts down, because it cannot tell which unit is right', 'Switches to a spare', 'Votes'], 1,
         'Two outputs cannot identify the faulty unit, so the whole system is treated as unreliable and shuts down.')],
}

# topic -> (setup, [(prompt, [(choice, is_best, feedback)])], ending)
SCEN = {
    1: ('You lead the team building a hospital drug-pump controller. A design review lists the faults that could still appear.',
        [('A teammate wants to skip coding rules and "just test harder". Where should you start?', [
            ('Fault avoidance: coding rules such as initialising variables and a default branch in every switch', True, 'The slides say start with avoidance, typically the lowest-cost approach.'),
            ('Fault forecasting first', False, 'Forecasting is for the faults you cannot avoid, eliminate or tolerate.'),
            ('Fault tolerance only', False, 'Tolerance adds mechanisms and resources; begin with avoidance.')]),
         ('Testing finds a bug. Your developer fixes it and wants to close the ticket at once. What is missing?', [
            ('Verify: confirm the repair works and check the change added no new faults', True, 'Detect, identify, repair, verify.'),
            ('Nothing, the repair is enough', False, 'Step 4, verify, is part of fault elimination.')]),
         ('One processor of your TMR unit has a permanent fault. How does the voter keep service going?', [
            ('Detect the mismatch, assume one fault, ignore that processor, carry on with the other two', True, 'That is the four phases applied to TMR.'),
            ('Average the three outputs', False, 'TMR selects the value at least two processors agree on.'),
            ('Stop the pump', False, 'With one faulty processor, the two correct ones still form a majority.')])],
        'The pump runs through a single fault. Next problem: what if a faulty part tells each processor something different (Topic 2)?'),
    2: ('You design the train-control software from the slides: a controller sends PROCEED or STOP to computers A and B.',
        [('A receives PROCEED and B receives STOP for the same decision. What should A and B do first?', [
            ('Exchange the instructions they received', True, 'Exchanging lets both see that the controller issued conflicting commands.'),
            ('Each obeys its own instruction', False, 'Then A proceeds and B stops: they disagree, breaking IC1.')]),
         ('Both now know the commands conflict. Which shared rule do the slides use?', [
            ('If commands conflict, choose STOP', True, 'Both choose STOP, so IC1 (agreement) holds and the train is held while the fault is investigated.'),
            ('If commands conflict, choose PROCEED', False, 'The slides choose the safe action, STOP.'),
            ('Toss a coin', False, 'Each computer could pick differently; the rule must be shared.')]),
         ('Your manager wants only three participants with plain (oral) messages to survive one traitor. Your answer?', [
            ('Not possible: oral messages need N ≥ 3m + 1, so four; or switch to signed messages', True, 'With signed messages, three participants can agree.'),
            ('Three is fine', False, 'With oral messages and one Byzantine fault, three is not enough.')])],
        'The train stops safely. Next problem: all this agreement needs extra hardware. What does it cost, and how does the software cope (Topic 3)?'),
    3: ('You run the university assignment portal from the slides: Server A is primary, Server B is the backup.',
        [('How will the system notice that Server A has died?', [
            ('A watchdog timer that expects a regular heartbeat', True, 'If the heartbeat misses its deadline, the watchdog raises an alert.'),
            ('A comparator checking both outputs', False, 'That is basic dual redundancy. Here only one server\'s output reaches users.')]),
         ('Deadline night: you want the shortest takeover delay. Which kind of spare is B?', [
            ('Hot: same computations, synchronised state', True, 'Only the switch has to change.'),
            ('Cold: powered off', False, 'Cold spares must start, launch and restore state: the longest delay.'),
            ('Warm', False, 'Warm keeps some state but must catch up first.')]),
         ('After failover, what must B\'s software be able to tell?', [
            ('Which submissions were completed and which were interrupted', True, 'Software must preserve completed work.'),
            ('Which student uses which browser', False, 'Not relevant to failover.')])],
        'Students keep submitting through B. But the portal now has no spare left until another backup is ready.'),
}

MOCK = {
    1: [('Fault avoidance means ...', ['finding and removing faults before deployment', 'building a system so a particular fault or class of faults does not arise', 'tolerating faults during operation', 'estimating failure rates'], 1,
         'That is the slide definition. Finding and removing is elimination.'),
        ('Running components for a controlled test period to expose early failures targets ...', ['design faults', 'infant mortality', 'Byzantine faults', 'the window of vulnerability'], 1,
         'Early-life failures (infant mortality), part of eliminating degradation faults.'),
        ('Which coding rule prevents leaving unexpected input values unhandled?', ['Initialise variables', 'Include a default branch in a case or switch', 'Use parity bits', 'Add a voter'], 1,
         'Default branch. Initialising variables prevents decisions based on uninitialised values.'),
        ('Why are design faults hard to tolerate?', ['Their time of failure is uncertain', 'Their location, nature and effects are hard to predict', 'They send inconsistent information', 'They never happen'], 1,
         'Uncertain time is degradation; inconsistent information is Byzantine.'),
        ('If the allowed duration of disruption is zero, the mechanism must ...', ['enter a safe state', 'mask the fault\'s effects', 'restart the system', 'call the operator'], 1,
         'Zero allowed time means users must not see any difference: masking.'),
        ('In TMR, if two faulty processors produce the same wrong result ...', ['the voter always catches it', 'the voter may select it', 'the system shuts down', 'the third processor wins'], 1,
         'Two processors can agree on a wrong value. That is one of the limits of TMR.'),
        ('A program fails whenever it computes 0.46617815. Why can its failure rate differ between sites?', ['The code changes per site', 'The triggering input may be more common in one environment', 'The hardware degrades', 'It cannot differ'], 1,
         'Same software, different operational inputs, different failure rates.'),
        ('Which approach is typically the lowest cost?', ['Avoidance', 'Elimination', 'Tolerance', 'Forecasting'], 0,
         'The slides\' summary table: avoidance is typically the lowest-cost approach.')],
    2: [('Who described the Byzantine Generals Problem?', ['Lamport, Shostak and Pease', 'Turing and von Neumann', 'Knuth and Dijkstra', 'Codd and Date'], 0,
         'Leslie Lamport, Robert Shostak and Marshall Pease.'),
        ('A faulty commander tells A "Attack" and B "Retreat". A attacks, B retreats. Which condition is violated?', ['IC1', 'IC2', 'Both', 'Neither'], 0,
         'The loyal lieutenants disagree, so IC1 (agreement) fails. IC2 only applies to a loyal commander. (My own answer to the slide exercise.)'),
        ('A loyal commander tells both "Attack", but both retreat. Which condition is violated?', ['IC1', 'IC2', 'Both', 'Neither'], 1,
         'They agree (IC1 holds) but ignore a loyal commander\'s order, so IC2 fails. (My own answer to the slide exercise.)'),
        ('TMR: the input source sends 18, 18 and 24; all three processors work. The voter outputs ...', ['24', '18', 'nothing', '20'], 1,
         'Two outputs are 18, so the voter picks 18, even though processor 3 itself is healthy.'),
        ('In the lab example (30 seats, 18 booked), one faulty processor returns 9. The voter receives ...', ['12, 12, 9 and selects 12', '18, 18, 9 and selects 18', '12, 9, 9 and selects 9', '30, 18, 12'], 0,
         'Healthy processors compute 30 − 18 = 12.'),
        ('In the oral-message model, a relayed report ...', ['carries a signed copy of the original', 'tells you who forwarded it but has no signed copy', 'cannot be delivered', 'is always true'], 1,
         'You know who forwarded it, not whether the original was really said.'),
        ('Lieutenant 2 tells you "The commander told me to retreat". By A2 you know for sure ...', ['the commander said retreat', 'Lieutenant 2 sent you that report', 'Lieutenant 2 is loyal', 'nothing'], 1,
         'A2 gives sender identity only. Whether the commander really said it is still unknown.'),
        ('With signed messages, how many participants can agree despite one faulty commander?', ['2', '3', '4', 'none'], 1,
         'Three: forward the signed orders, verify them, apply a shared rule such as "retreat when orders conflict".')],
    3: [('Replication means ...', ['adding a parity bit', 'having more copies of a component than the service needs', 'testing components', 'voting'], 1,
         'Replication is one form of redundancy.'),
        ('A parity check detects ...', ['any number of flipped bits', 'any odd number of flipped bits', 'only the parity bit flipping', 'which bit flipped'], 1,
         'An even number of flips preserves parity, and parity cannot say which bit changed.'),
        ('Two 1 TB disks in a mirror give how much usable storage?', ['2 TB', '1 TB', '0.5 TB', '3 TB'], 1,
         'Both disks hold the same content.'),
        ('Copying data from the surviving disk to the replaced disk is called ...', ['masking', 'failover', 'resilvering', 'voting'], 2,
         'Resilvering restores full redundancy.'),
        ('Four units, service needs two. After the second failure, how many units does static redundancy have operating?', ['4', '3', '2', '1'], 2,
         'Static: 4, then 3, then 2. Dynamic still has 2 operating but no spares left.'),
        ('Why can a powered-down spare still let you down?', ['It uses too much power', 'It may fail when powered on, and starting takes time', 'It votes wrongly', 'It cannot be reconfigured'], 1,
         'It is still exposed to temperature, vibration, humidity and damage, and service may pause while it initialises.'),
        ('In switched dual redundancy, which part decides whose output reaches the users?', ['The comparator', 'The voter', 'The switch', 'The parity bit'], 2,
         'The switch forwards the primary\'s output, or the backup\'s after failover.'),
        ('Hybrid redundancy with N installed units and S powered-down spares starts with how many active units?', ['N', 'S', 'N − S', 'N + S'], 2,
         'N − S active; spares replace failed voters.')],
}


def quiz(n):
    return L.quiz(n, QUIZ.get(n))


def scenario(n):
    return L.scenario(n, SCEN.get(n))


def mock(n, label):
    return L.mock(n, MOCK.get(n), label)


def done_button(n, label):
    return L.done_button(n, label)


def progress_bar():
    return L.progress_bar(KEY, 'Topics')
