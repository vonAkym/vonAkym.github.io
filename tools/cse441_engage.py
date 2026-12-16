"""Engagement content for the CSE441 page: quick checks, "You're the engineer" scenarios and mock tests,
one set per part (Parts 1 to 5 of Topic 5). The markup comes from engage_lib.py (shared with the other subjects).

Every quiz and mock answer comes from the lecture material already on the page. The scenarios are my own
practice stories built on those facts, and the page says so."""
import engage_lib as L

KEY = 'storymode-cse441-v1'

# part -> list of (question, [options], index of the right option, why)
QUIZ = {
    1: [('A UML class diagram labels its associations "has" and "is a" instead of using composition and generalization. Which quality suffers?', ['Syntactic', 'Semantic', 'Pragmatic', 'Economic'], 1,
         'The slides give exactly this as the example of impaired semantic quality.'),
        ('Pragmatic quality asks whether ...', ['the model follows the notation', 'the model is complete', 'the people involved can understand and use it', 'the model is cheap'], 2,
         'Pragmatic = understood by the people involved and fit for its purpose.'),
        ('In the class example, how many points does pragmatic quality get out of 100?', ['40', '20', '80', '33'], 1,
         'Semantic 40, syntactic 40, pragmatic 20.'),
        ('The "wall of ensuring" is ...', ['an analytical check afterwards', 'the constructive approach: quality by design', 'a firewall', 'the threshold score'], 1,
         'Checking is analytical and comes afterwards; ensuring builds quality in by design.')],
    2: [('Which of these is a BASIC guideline of modelling?', ['Clarity', 'Comparability', 'Economic efficiency', 'Systematic design'], 2,
         'Basic: correctness, relevance, economic efficiency. The other three are optional.'),
        ('7PMG G3 says ...', ['avoid OR routing', 'use one start and one end event', 'use verb-object labels', 'decompose above 50 elements'], 1,
         'G3: one start and one end event.'),
        ('Which 7PMG guideline has the highest priority?', ['G1', 'G3', 'G4', 'G7'], 2,
         'The priority order is G4, G7, G1, G6, G2, G3, G5.'),
        ('Which label follows G6?', ['Complaint analysis', 'Incident agenda', 'Inform complainant', 'Complaint'], 2,
         'Verb-object: a verb followed by its object.')],
    3: [('Where should any software process improvement start?', ['With the cheapest change', 'With organisational goals and strategy', 'With a new tool', 'With an audit'], 1,
         'Most changes improve some parameters and worsen others, so start from what really matters to the organisation.'),
        ('An agile team typically improves through ...', ['lessons-learnt sessions at the end of the project', 'sprint retrospectives', 'SCAMPI A', 'certification'], 1,
         'Agile teams use their agile practices for improvement too.'),
        ('The SPI Manifesto was started at ...', ['ICSE 2001', 'EuroSPI 2009 in Spain', 'ISO in 2015', 'the CMMI Institute'], 1,
         'Started at EuroSPI 2009, published in 2010.'),
        ('Which step of the SPI lifecycle produces the action plan?', ['Assess current practice', 'Plan improvement actions', 'Create, pilot and implement', 'Evaluate results'], 1,
         'Assess gives findings and recommendations; Plan gives the action plan.')],
    4: [('ISO 9000:2005 defines quality management as ...', ['testing the end product', '"coordinated activities to direct and control an organization with regard to quality"', 'statistical process control', 'getting certified'], 1,
         'That is the quoted definition on the slides.'),
        ('In PDCA, the Do step is often carried out ...', ['across the whole organisation at once', 'as a pilot in a single project', 'by the customer', 'only on paper'], 1,
         'Do = implement as planned, for example as a pilot.'),
        ('Who carries responsibility for the quality of development results?', ['Quality assurance', 'Those who produce the results (development)', 'The customer', 'The certification body'], 1,
         'QA can only make quality visible.'),
        ('ISO/IEC 27001 certifies ...', ['IT service management', 'IT security management', 'quality management', 'people'], 1,
         'ISO 9001: quality; ISO/IEC 20000-1: IT service management; ISO/IEC 27001: IT security management.')],
    5: [('Which SCAMPI class is the only one allowed to give a rating?', ['A', 'B', 'C', 'All of them'], 0,
         'Only SCAMPI A may report a maturity or capability level.'),
        ('SPICE assessments are usually applied to ...', ['the whole organisation', 'individual projects', 'single people', 'products only'], 1,
         'SPICE: individual projects. CMMI: the entire organisation.'),
        ('Which is NOT one of CMMI\'s basic concepts?', ['Adequacy', 'Consistency', 'Visibility', 'Certification'], 3,
         'The three are adequacy, consistency and visibility.'),
        ('The process capability level uses ...', ['a three-point scale', 'a five-point scale', 'a six-point scale', 'percentages'], 2,
         'SEVOCAB: an ordinal six-point scale.')],
}

# part -> (setup, [(prompt, [(choice, is_best, feedback)])], ending)
SCEN = {
    1: ('You are the process engineer for a software house. Three teams hand you their process models to review.',
        [('Team A\'s model draws activities as sharp-cornered rectangles, breaking your notation standard. Which category do you deduct from?', [
            ('Syntactic', True, 'Syntactic quality = conformance to the notation and your modelling standards.'),
            ('Semantic', False, 'Semantic is about describing the real world correctly and completely.'),
            ('Pragmatic', False, 'Pragmatic is about whether users understand it.')]),
         ('Team B scores 30, 28 and 16. Your threshold is 80. What do you do?', [
            ('Send it back for review: 30 + 28 + 16 = 74', True, 'Below the threshold means back for review and correction.'),
            ('Approve it: it is close enough', False, 'The rule on the slides is strict: below the threshold, send it back.')]),
         ('Team C asks how to stop failing reviews instead of fixing models afterwards. What do you suggest?', [
            ('Add the "wall of ensuring": build quality in by design', True, 'Checking only finds problems afterwards; ensuring prevents them.'),
            ('More reviews', False, 'That strengthens checking, which is analytical and comes afterwards.')])],
        'The models pass. But how should your teams build a good model in the first place (Part 2)?'),
    2: ('A colleague shows you a food delivery process model with 68 elements, two start events and an OR-join.',
        [('Which guideline applies to the size?', [
            ('G7: decompose models with more than 50 elements', True, 'Above 50 elements the error probability tends to be higher than 50%.'),
            ('G6: verb-object labels', False, 'G6 is about labels, not size.')]),
         ('The colleague asks what to fix first if the model is also unstructured.', [
            ('Structure (G4), then decompose (G7)', True, 'The priority order begins G4, G7, G1.'),
            ('The OR-join (G5) first', False, 'G5 is last in the priority order.')]),
         ('A task is labelled "Do Kitchen Work". What is better?', [
            ('"Prepare Order"', True, 'The slide\'s sample uses exactly this rename.'),
            ('"Kitchen work analysis"', False, 'Action-noun labels are more ambiguous than verb-object labels.')])],
        'The model is clean. But business keeps changing: how do you keep improving the process (Part 3)?'),
    3: ('You lead the process improvement group. Requests are piling up.',
        [('A developer proposes a change that speeds up releases but may add defects. Management\'s top goal is reliability. What do you do?', [
            ('Check the change against organisational goals first; reliability comes first here', True, 'Improvement must start from goals and strategy.'),
            ('Adopt it: faster is always better', False, 'Most changes improve some parameters and worsen others.')]),
         ('How can people report process problems the moment they notice them?', [
            ('A feedback button in the process tool, feeding a ticket system', True, 'The slides describe exactly this kind of tool support for collection.'),
            ('A yearly survey', False, 'Collection should be systematic and continual.')]),
         ('You piloted a new review process. What comes next in the SPI lifecycle?', [
            ('Evaluate results: did it work, how did planning and rollout go?', True, 'Evaluate asks one question about each earlier step.'),
            ('Immediately start a new assessment', False, 'Evaluate the pilot first.')])],
        'Improvement is running. Next: who is responsible for quality, and how do you prove it (Part 4)?'),
    4: ('You are the new quality manager. The company wants ISO 9001 "by next quarter".',
        [('The CEO wants the certificate even if nobody follows the processes. Your advice?', [
            ('Aim at improving processes; certification should be a by-product', True, 'The slides call the opposite the wrong practice.'),
            ('Get the certificate first, fix the processes later', False, 'That is exactly the wrong practice.')]),
         ('A bug escapes to production. Development says "QA should have caught it". Who owns the quality of the code?', [
            ('Development: those who produce the results', True, 'QA can only make quality visible.'),
            ('QA', False, 'Without performing the process, QA has only indirect influence.')]),
         ('After piloting a fix you check only the defect count. What risk does the slide warn about?', [
            ('An incomplete check step: local optimisation can lower overall quality', True, 'The most frequent PDCA mistake.'),
            ('No risk', False, 'Other, possibly more important aspects may get worse.')])],
        'Quality has an owner. Next: how mature are your processes, in a way customers trust (Part 5)?'),
    5: ('A large overseas customer will only sign with suppliers that hold an official CMMI maturity level.',
        [('Which appraisal do you need?', [
            ('SCAMPI A', True, 'Only SCAMPI A may report a maturity or capability level.'),
            ('SCAMPI C', False, 'C is short and internal; it cannot give a rating.')]),
         ('Before that, you want a cheaper internal look at strengths and weaknesses on a red / yellow / green scale.', [
            ('SCAMPI B', True, 'B gives strengths and weaknesses and colour-codes the practices.'),
            ('SPICE per ISO/IEC 33002', False, 'SPICE is another model, usually applied per project.')]),
         ('Your agile teams worry CMMI will force waterfall. What do you say?', [
            ('No conflict: CMMI\'s adequacy principle fits agile too, and CMMI 2 adds Scrum guidance', True, 'Both points are on the slides.'),
            ('They must switch to plan-driven', False, 'The slides say maturity models apply to agile too.')])],
        'You get the rating, and the findings go straight back into the improvement cycle from Part 3.'),
}

MOCK = {
    1: [('A process consists of ...', ['a process model and a performed process', 'only a process model', 'code and tests', 'people and tools'], 0,
         'Ideally the performed process conforms to the model.'),
        ('Which is NOT one of the four activities every software process involves?', ['Specification', 'Validation', 'Evolution', 'Certification'], 3,
         'Specification, design and implementation, validation, evolution.'),
        ('Why can no method guarantee quality process results?', ['Methods are too expensive', 'They only raise the probability; complexity and size lower it', 'Standards forbid it', 'Customers change'], 1,
         'The slides: a high likelihood, but never a guarantee.'),
        ('Syntactic quality is impaired when ...', ['a model misses a real step', 'sharp rectangles are used for UML activities', 'users cannot read it', 'it is too costly'], 1,
         'Breaking the notation\'s rules is syntactic.'),
        ('Using a class diagram instead of a sequence diagram to show interactions hurts ...', ['syntactic quality', 'semantic quality', 'pragmatic quality', 'none'], 2,
         'The wrong diagram for the purpose: pragmatic.'),
        ('Model scores: 23/40, 21/40, 13/20. Result?', ['57, send back', '67, ready', '80, ready', '57, ready'], 0,
         '23 + 21 + 13 = 57, below 80.')],
    2: [('Correctness in the guidelines of modelling refers to ...', ['syntactic and semantic correctness', 'only spelling', 'pragmatic quality', 'cost'], 0,
         'The slide\'s note under the fishbone diagram.'),
        ('Why minimise routing paths per element (G2)?', ['Fewer colours', 'Errors correlate strongly with element degree', 'Engines need it', 'Shorter labels'], 1,
         'The higher the degree (input plus output arcs), the harder and more error-prone the model.'),
        ('A model is "structured" when ...', ['it has fewer than 50 elements', 'every split connector has a matching join of the same type', 'it uses only OR', 'all labels are verbs'], 1,
         'Like balanced brackets.'),
        ('Models with only which connectors are less error-prone?', ['OR and XOR', 'AND and XOR', 'OR only', 'AND and OR'], 1,
         'G5: avoid OR; the OR-join has ambiguous semantics.'),
        ('One limitation of 7PMG is that it ...', ['is too detailed', 'does not relate to the content of the model', 'needs 50 elements', 'forbids decomposition'], 1,
         'It covers organisation and representation only.'),
        ('Cycle time is broken down into ...', ['cost and scope', 'processing time and waiting time', 'internal and external quality', 'plan and do'], 1,
         'Time dimension of process performance.')],
    3: [('SPI is described as ...', ['a testing technique', 'process re-engineering or change management for the SDLC', 'a certification', 'a coding standard'], 1,
         'It detects lifecycle inefficiencies and resolves them, aligned with organisational goals.'),
        ('The main foundation for consistent improvement is ...', ['a new tool', 'a quality and improvement culture', 'more audits', 'a bigger QA team'], 1,
         'Doing work right the first time rather than correcting it later.'),
        ('Which is NOT a step of the SPI cycle on the slides?', ['Collection', 'Analysis', 'Appraisals', 'Deployment'], 3,
         'Collection, handling, analysis, assessments, appraisals, audits.'),
        ('Repeated customer complaints about the same issue are ...', ['ignored', 'a likely sign of an improvement need', 'a certification problem', 'a syntactic error'], 1,
         'Not every complaint points to improvement, but repeated ones often do.'),
        ('Which is a value of the SPI Manifesto?', ['SPI is inherently connected with change', 'SPI must be plan-driven', 'SPI is done by QA alone', 'SPI needs CMMI'], 0,
         'People, business, change.'),
        ('"How smoothly did the pilot and rollout go?" evaluates which step?', ['Assess current practice', 'Plan improvement actions', 'Create, pilot and implement processes', 'Evaluate results'], 2,
         'Each evaluation question checks one earlier step.')],
    4: [('In the 1930s, quality management focused on ...', ['processes', 'the end product, with statistical methods', 'people', 'certification'], 1,
         'Statistical quality control, later SPC.'),
        ('The "wrong practice" is ...', ['improving first', 'chasing certification while evading the standards day to day', 'using PDCA', 'independent QA'], 1,
         'Improvement should come first, certification as a by-product.'),
        ('Which method does NOT use PDCA according to the slides?', ['ISO 9001', 'ITIL', 'Kaizen', 'None: all three use it'], 3,
         'The slide lists ISO 9001, ITIL, the EFQM RADAR model and Kaizen.'),
        ('A con of an independent QA function is ...', ['it hides problems', 'it is further from the product and understands it less', 'it is too cheap', 'it writes code'], 1,
         'Insufficient regard for the contents of the product or process.'),
        ('If process engineers also do process QA, the risk is ...', ['too little knowledge', 'a conflict of interest', 'more certification', 'no PDCA'], 1,
         'The benefit is first-hand insight; the risk is a conflict of interest.'),
        ('EFQM\'s nine criteria are grouped into ...', ['plan and act', 'enablers and results', 'products and persons', 'A, B and C'], 1,
         'Enablers (processes, leadership, people) and results.')],
    5: [('A maturity model mainly helps a process model by ...', ['replacing it', 'helping to deploy and improve it', 'certifying people', 'reducing elements'], 1,
         'That is the slides\' answer to "why use a maturity model?".'),
        ('CMMI became very popular in ...', ['the US and Europe', 'the Indian and Chinese software industries', 'Japan only', 'open source'], 1,
         'Used to prove capability to faraway customers.'),
        ('A SCAMPI A team has at least ...', ['one member', 'two members', 'four members', 'ten members'], 2,
         'At least four; SCAMPI C has one or two.'),
        ('Which change came with CMMI 2?', ['More specific vs generic practices', 'Removal of the specific vs generic practices distinction', 'No Scrum guidance', 'Harder language'], 1,
         'Plus more emphasis on performance, Scrum guidance and easier language.'),
        ('ISO/IEC 33002 replaced which standard in 2015?', ['ISO 9001', 'ISO/IEC 15504-2', 'ISO/IEC 27001', 'ISO/IEC 20000-1'], 1,
         'It defines the requirements on SPICE assessments.'),
        ('Which is NOT a perspective of ISO/IEC TR 33014?', ['Process', 'Organisational', 'Project', 'Customer'], 3,
         'Process, organisational and project perspectives.')],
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
    return L.progress_bar(KEY, 'Parts')
