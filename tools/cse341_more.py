"""CSE341 Topics 7 to 14 (lecture decks 7.pdf to 14.pdf, added to the owner's folder on 14 Dec 2026): mind maps,
visuals, terms and boss fights. Used by build_cse341.py.

One topic per deck, like Topics 1 to 6. The decks themselves are the course's Topic 3 (decks 7 to 9: design
fundamentals and issues), Topic 4 (decks 10 to 12: quality analysis and evaluation, including the guest talk
"Humanising Interfaces") and Topic 5 (decks 13 and 14: design notations, static then dynamic views).

Every fact comes from the decks. My own readings, answers and example values are labelled on the page.
Pictures marked "Lecture slide" are cropped from the lecturer's slides (the owner asked for CSE341 to follow the
CSE342 format, which includes slide pictures, on 15 Dec 2026). Slides that are company screenshots or photos
were left out."""
from notes_lib import mindmap, terms, qa, E


def shot(src, alt, cap):
    """A lecture-slide picture. Tap to enlarge (the lightbox code is in script.js)."""
    return (f'<figure class="shot"><button class="zoom" type="button" aria-label="Enlarge: {E(alt)}">'
            f'<img src="img/{src}" alt="{E(alt)}" loading="lazy"></button><figcaption>{cap} <i>(Lecture slide.)</i></figcaption></figure>')


def shots(*figs):
    return '<div class="shots">' + ''.join(figs) + '</div>'


def table(head, rows):
    h = ''.join(f'<th>{c}</th>' for c in head)
    b = ''.join('<tr><th>' + r[0] + '</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rows)
    return f'<div class="tbl-wrap"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def cards(items, cls='cards3'):
    return f'<div class="{cls}">' + ''.join(f'<div class="c"><h4>{t}</h4><p>{d}</p></div>' for t, d in items) + '</div>'


MAPS = {
7: mindmap('Design Fundamentals',
  [('Architecture vs design', ['Design: how the arch is built', 'Classes, interfaces, patterns', 'Structure, data, interfaces', 'Developed and revised in stages']),
   ('Four design activities', ['Architectural design', 'Interface design', 'Database design', 'Component selection and design']),
   ('Design as problem solving', ['Set goals and constraints', 'Identify the main problems', 'Find alternatives', 'Evaluate solutions'])],
  [('Design process', ['High-level: architectural', 'Low-level: detailed', 'System and software arch design', 'Verify the design']),
   ('6 techniques (Moore 2006)', ['Abstraction', 'Encapsulation, info hiding', 'Coupling and cohesion', 'Decomposition, modularisation', 'Separate interface, implementation', 'Sufficiency, completeness ...']),
   ('First three in detail', ['Abstraction: Car to SUV', 'Encapsulation: Customer, Rental', 'Low coupling, high cohesion'])],
  'Mind map of Topic 7: software design versus architecture, the design process and the first three design techniques'),
8: mindmap('More Design Principles',
  [('Decomposition', ['Split into smaller parts', 'System, subsystem, module', 'Grabby MIS: CRS, HRS, AMS', 'Modules shared among a team']),
   ('Separate interface and impl.', ['Interface level', 'Problem domain level', 'Database level', 'No ripple effects'])],
  [('Sufficiency, completeness ...', ['Enough data for the rules', 'Complete yet primitive', 'No derived attributes', 'age, totalPay are derived']),
   ('SOLID', ['Single responsibility', 'Open/closed', 'Liskov substitution', 'Interface segregation', 'Dependency inversion']),
   ('Three more', ['KISS: keep it simple', 'YAGNI: not until needed', 'DRY: do not repeat yourself'])],
  'Mind map of Topic 8: decomposition, separation of interface and implementation, sufficiency and the SOLID, KISS, YAGNI and DRY principles'),
9: mindmap('Other Design Issues',
  [('Distributed systems', ['Many computers, one system', 'Independently managed', 'Network latency, reliability']),
   ('Benefits', ['Resource sharing', 'Concurrency', 'Fault tolerance']),
   ('Concurrency', ['Fork node in activity diagram', 'Active vs passive objects', 'CRS: 2 min, pay in 30 s'])],
  [('Events', ['External: user enters data', 'Temporal: date check', 'State machine for Rental']),
   ('Components', ['Replaceable, plug and play', 'Build own or buy or free', 'Collocated or distributed', 'Broker as middleware']),
   ('Errors', ['Clear, concise messages', 'Suggest the next action', 'Exceptions: bad input type']),
   ('Interaction and data', ['Dialogue metaphor', '4 traits of good dialogue', 'Persistent vs volatile data', 'Space vs running time'])],
  'Mind map of Topic 9: distributed systems and the six other issues in software design'),
10: mindmap('Quality and Evaluation',
  [('Quality attributes', ['Measurable or testable', 'Objective, detailed enough', 'Requirement: acceptable values']),
   ('Quality models', ['McCall: 3 uses of software', 'Boehm: adds attributes', 'ISO/IEC 9126-1: 6 traits', 'Moore: 3 categories']),
   ('Moore categories', ['Observable when running', 'Not observable when running', 'Intrinsic to the design'])],
  [('A. Design reviews', ['Inspection: find defects', 'Technical review: decide', 'Walkthrough: learn', 'Informal review']),
   ('B. Static analysis', ['Does not run the code', 'Compiler, spell-checker', 'ESLint, SonarQube, Pylint', 'Do it before the review']),
   ('C. Simulation, prototyping', ['Simulation: critical systems', 'Prototype: early version', 'Evolutionary vs throw-away', 'Pressman 4 stages'])],
  'Mind map of Topic 10: quality attributes and models, and the three groups of design evaluation techniques'),
11: mindmap('Humanising Interfaces',
  [('Why', ['Retention', 'Trust and safety', 'Clarity', 'Inclusion']),
   ('Pillar 1: Social cues', ['CASA, then MASA', 'Anthropomorphic design', 'Conversational language', 'Emotional design', 'Empathy and feedback'])],
  [('Micro behaviours', ['Tone of voice in microcopy', 'Timing and pacing', 'Acknowledgement', 'Repair paths']),
   ('Pillar 2: Culture', ['Hall: high vs low context', 'Hofstede dimensions', 'Rituals and seasonality', 'Language and honorifics']),
   ('Pillar 3: Care', ['Accessibility', 'Privacy', 'Safety', 'Nielsen heuristics'])],
  'Mind map of Topic 11: why humanise interfaces, and the three pillars of social cues, culture and care'),
12: mindmap('Software Design Measures',
  [('Why measure', ['Quality of the product', 'Productivity of people', 'Baseline for estimation', 'Benefit of new methods']),
   ('Types of metrics', ['Product', 'Process', 'Project']),
   ('Size: LOC', ['Physical lines', 'Logical lines (LLOC)', 'No comments or blanks', 'Exact only after coding'])],
  [('Size: function points', ['EI, EO, EQ, ILF, EIF', 'Weights from RET, DET, FUR', 'UFP, then x VAF', 'VAF = 0.65 + sum / 100']),
   ('Complexity: CC', ['McCabe 1976', 'V(G) = e - n + 2', 'Independent paths', 'CC = minimum test cases']),
   ('More complexity', ['ECC = Pe + 1 (Myers 1977)', 'WMC, DIT, NOC', 'RFC, CBO, LCOM'])],
  'Mind map of Topic 12: why measure, LOC, function points, cyclomatic complexity and other complexity metrics'),
13: mindmap('Static Notations',
  [('Models', ['Abstract picture of reality', 'Notation or text', 'Expressive to informal', 'Which models, how much detail']),
   ('Static vs dynamic', ['Static: structure, no flow', 'Dynamic: flow and behaviour']),
   ('Class and object', ['Attributes, operations', 'Visibility + - #', 'Object: snapshot of instances'])],
  [('Relationships', ['Inheritance: is-a', 'Association', 'Aggregation: part of', 'Composition: live and die', 'Dependency']),
   ('Component, deployment', ['Component: executable module', 'Node: physical resource', 'Artifact: compiled module']),
   ('CRC cards and ERD', ['Class, responsibility, collab.', '15 cm by 8 cm index card', 'ERD: persistent data', 'Multiplicity like 1..*'])],
  'Mind map of Topic 13: models, static versus dynamic views and the five static notations'),
14: mindmap('Dynamic Notations',
  [('Activity diagram', ['Control flow between activities', 'Decision node, guard', 'Good for loops and ifs']),
   ('Collaboration diagram', ['Links and numbered messages', 'Also: communication diagram']),
   ('Sequence diagram', ['Time runs down the page', 'Lifeline, activation, message'])],
  [('State chart', ['States, transitions, events', 'Only activities that change state']),
   ('Data flow diagram', ['Structured, not OO', 'Context, level 0, level 1', 'Every flow touches a process']),
   ('Decision table', ['Conditions and actions in rows', 'Rules in columns', 'Y / N, X for an action'])],
  'Mind map of Topic 14: the six dynamic notations'),
}

# ====================================================================== Topic 7
VIS = {}
VIS[7] = f'''
  <h3>Software architecture versus software design</h3>
  <p class="small">The slides put it simply: <b>design is how the architecture is implemented</b> in the overall system. That means coding, using specific design patterns, choosing classes, interfaces, functions and responsibilities, and working with specific components and modules. A software design describes the <b>structure</b> to be implemented, the <b>data models and structures</b>, the <b>interfaces</b> between components and, sometimes, the <b>algorithms</b>. It is developed in stages and revised throughout development, because new information keeps changing earlier decisions.</p>
  {table(['Design activity', 'What it does (from the slides)'], [
   ['Architectural design', 'Identify the overall structure, the principal components (modules or subsystems), their relationships and how they are distributed.'],
   ['Interface design', 'Define the interfaces between system components.'],
   ['Database design', 'Design the system data structures and how they are represented in a database.'],
   ['Component selection and design', 'Search for reusable components or design new ones. Give a simple description and leave the details to programmers.']])}

  <h3>Design is problem solving: four steps</h3>
  <ol class="steps-h"><li><b>Set</b> the goals and constraints.</li><li><b>Identify</b> the main problems.</li><li><b>Find</b> alternatives.</li><li><b>Evaluate</b> potential solutions to the problems.</li></ol>
  <h4>The i-learn case study</h4>
  <p class="small">A university plans <i>i-learn</i>, mixing in-person, online classes and AI. E-learn and student progress tracking already exist; personalised learning-style recommendation and a real-time AI tutoring chatbot are still to be built. Users: lecturer, student and system administrator.</p>
  {table(['Step', 'i-learn (from the slides)'], [
   ['Goals and constraints', 'Goal: a holistic personalised learning system. Constraints: limited budget; must handle 10,000+ students at once; must protect student privacy and academic data.'],
   ['Main problems', 'How to personalise content per student; integrating with the existing e-learn; data privacy and performance.'],
   ['Alternatives', 'Rule-based or ML model; access authorisation and data encryption for privacy.'],
   ['Evaluation', 'A hybrid rule-based and ML model plus a chatbot for engagement; test and release in phases.']])}

  <h3>Where design sits in the SDLC</h3>
  <p class="small">Design is one stage of the SDLC with several activities. You must understand how it follows from analysis (the requirements) and how it feeds implementation. For i-learn the slides walk round the cycle: feasibility study, interview users, list the requirements to computerise, design the class diagram, turn each class into code, build the database, test and maintain until fully released.</p>
  <div class="cards3">
    <div class="c"><h4>Architectural design (high level)</h4><p>Decomposes the software into components.</p></div>
    <div class="c"><h4>Detailed design (low level)</h4><p>Describes the behaviour of those components.</p></div>
  </div>
  {table(['Activity', 'What happens', 'Typical items'], [
   ['System architectural design', 'Design and integrate the network, the system interfaces and the system controls.', 'Platform, programming language, database, COTS, utility classes, network interfaces'],
   ['Software architectural design', 'Design the application architecture; design and integrate the database.', 'System, subsystems, packages or modules, classes or components, attributes and operations, relationships'],
   ['Software detailed design', 'Design the user interfaces, a prototype, the design details.', 'Low-level design'],
   ['Verification of design', 'Check that the design is correct.', '']])}
  <p class="small"><b>Why system architectural design comes early:</b> it makes sure the whole system&rsquo;s architecture meets the non-functional requirements, such as performance (depends on network design), reliability (a failed control does not bring down the whole system) and security (data exchanged between systems is protected). The slide title says it is best done <i>before</i> the analysis stage, while the SDLC figure on the next slide draws it alongside analysis; I quote both as given.</p>
  {shots(shot('t7-activities.jpg', 'Slide: four boxes for system architectural, software architectural, software detailed design and verification', 'The four activities of the design process, from high-level system structure down to the low-level design and its verification.'))}

  <h3>Design principles and the six techniques</h3>
  <p class="small">The designer&rsquo;s main task is to specify the best solution and describe how it is organised. That description is a <b>plan</b> for programmers, typically showing the static structure, interactions between components, data objects and algorithms. The slides use <b>six fundamental techniques</b> (Moore, 2006), suited to object-oriented design:</p>
  {cards([('1. Abstraction', 'Remove detail, keep the essentials.'), ('2. Encapsulation and information hiding', 'Group parts together; release only selected details.'),
          ('3. Coupling and cohesion', 'Few dependencies between components; related work inside one.'), ('4. Decomposition and modularisation', 'Split a problem into smaller parts (Topic 8).'),
          ('5. Separation of interface and implementation', 'Interface, problem domain and database levels (Topic 8).'), ('6. Sufficiency, completeness and primitiveness', 'Enough data, nothing derivable stored (Topic 8).')])}

  <h3>1. Abstraction</h3>
  <p class="small">Abstraction removes detail from a description of an object while keeping its essential properties: focus on the essentials, ignore the irrelevant. It hides complexity so developers can work with a simpler model. The slides build it up with furniture (wardrobes, kitchen cabinets, living-room, dining and bedroom sets) and then the <b>Car Rental Service (CRS)</b>. Objects are nouns: <b>concrete</b> (exist physically) or <b>abstract</b> (exist as a concept). CRS has four types of car: normal (sedan or compact), MPV, SUV and electric (EV). The SUV group has its own characteristics (AWD or FWD, petrol or diesel, 5 or 7 seats), which become attributes of the subclass.</p>
  <p class="small"><b>Hierarchy of abstraction:</b> at the top, objects are <b>generalised</b>; going down, they are <b>specialised</b>. Subclasses inherit the general attributes of the superclass Car and add their own.</p>
  {shots(shot('t7-hierarchy.jpg', 'Slide: class Car with subclasses for normal car, SUV and electric car, generalisation at the top and specialisation below', 'Hierarchy of abstraction: Car at the top, specialised subclasses below.'))}

  <h3>2. Encapsulation and information hiding</h3>
  <p class="small">Parts of the software are grouped together, and only selected details are released to other parts. In CRS, the Customer and Rental classes are encapsulated with their own attributes and operations; Java and C++ show information hiding with private members. Hiding each class&rsquo;s details <b>minimises the effects of changes</b> in design and implementation.</p>

  <h3>3. Coupling and cohesion</h3>
  {table(['Idea', 'Definition (from the slides)', 'Aim'], [
   ['Cohesion', 'How far the modules of a component can be considered functionally related.', '<b>High</b>: group classes with the same functions together.'],
   ['Coupling', 'How far different components depend on each other.', '<b>Low</b>: keep relationships between components to a minimum.']])}
  <p class="small">Relationships in a class diagram (function calls, data flow) are what create coupling and cohesion. CRS puts its classes into three packages: <b>Client</b>, <b>Transaction</b> and <b>Vehicle</b>. Customer (in Client) calls Rental (in Transaction): when a clerk searches for a customer who rented a car on a given day, <code>getCust()</code> finds the customer and calls <code>getRental()</code>. That cross-package call is coupling; classes grouped inside one package give cohesion.</p>
  <p class="small"><b>Low-cohesion example from the slides:</b> a class <code>DownloadAndStore</code> with <code>downloadFromInternet()</code>, <code>parseData()</code>, <code>saveToDatabase()</code> and a <code>doEverything()</code> that calls all three. Each method does something unrelated to the others.</p>
  {shots(shot('t7-crs-packages.jpg', 'Slide: CRS classes grouped into Client, Transaction and Vehicle packages with cohesion and coupling marked', 'CRS split into three packages. The call from Customer to Rental crosses packages (coupling).'))}
'''
TERMS = {}
TERMS[7] = terms([
 ('Software design', 'A description of the structure to build, the data models, the interfaces between components and sometimes the algorithms. How the architecture is implemented.'),
 ('Architectural (high-level) design', 'Decomposes the software into components.'),
 ('Detailed (low-level) design', 'Describes the behaviour of the components.'),
 ('Abstraction', 'Removing detail from a description while keeping the essential properties.'),
 ('Generalisation / specialisation', 'Going up the hierarchy objects are more general; going down they are more special. Subclasses inherit the superclass attributes.'),
 ('Concrete vs abstract noun', 'A concrete noun exists physically (car); an abstract noun exists as a concept (rental).'),
 ('Encapsulation', 'Grouping a class&rsquo;s attributes and operations together.'),
 ('Information hiding', 'Releasing only selected details, so changes inside a class do not spread.'),
 ('Cohesion', 'How functionally related the parts inside a component are. Aim high.'),
 ('Coupling', 'How much components depend on each other. Aim low.'),
 ('COTS', 'Commercial off-the-shelf software, one of the items chosen during system architectural design.'),
])
BOSS = {}
BOSS[7] = ''.join([
 qa('List the four design activities and what each produces.', 'Architectural design (overall structure, principal components, their relationships and distribution); interface design (interfaces between components); database design (data structures and their database representation); component selection and design (reuse or design components, with details left to programmers).', 1),
 qa('Apply the four problem-solving steps to i-learn.', 'Set goals and constraints (personalised learning; limited budget, 10,000+ concurrent students, privacy). Identify problems (personalising content, integrating with e-learn, privacy and performance). Find alternatives (rule-based or ML; authorisation and encryption). Evaluate (hybrid rule-based and ML plus chatbot; phased testing and release).', 2),
 qa('What is the difference between architectural and detailed design?', 'Architectural (high-level) design decomposes the software into components. Detailed (low-level) design describes the behaviour of those components.', 3),
 qa('Show abstraction with the CRS cars.', 'Car is the general superclass. Normal car, MPV, SUV and EV are subclasses. SUV adds its own attributes (AWD or FWD, petrol or diesel, 5 or 7 seats) and inherits the general Car attributes. Up the hierarchy is generalisation, down is specialisation.', 4),
 qa('Why is DownloadAndStore a bad class, and what principle should it follow?', 'Its methods (download, parse, save) do unrelated jobs, so cohesion is very low. Aim for high cohesion and low coupling. Splitting it into one class per job is my own suggested fix; the slide only points out the low cohesion.', 5),
])

# ====================================================================== Topic 8
VIS[8] = f'''
  <h3>4. Decomposition and modularisation</h3>
  <p class="small">A problem is divided into a set of smaller parts. The slides advise decomposing and modularising a complex system <b>while it is still small</b>. Example: <b>Grabby MIS</b>. The whole MIS is split into three subsystems: the existing Car Rental System (CRS, written in Java), a new Human Resource System (HRS) and a new Account Management System (AMS). Each subsystem is split further into modules or packages; for CRS those are Client, Transaction and Vehicle.</p>
  {shots(shot('t8-grabby.jpg', 'Slide: Grabby MIS decomposed into CRS, HRS and AMS, and CRS into Client, Transaction and Vehicle', 'Grabby MIS: system, then subsystems, then modules.'))}
  <h4>Why decompose and modularise?</h4>
  <ul class="small"><li>Modules are easy to replace.</li><li>Each module captures one feature, which helps understanding and so maintenance.</li><li>A well-structured module can be reused for another problem.</li><li>Modules can be shared out in a team: programmer A takes Client, B takes Transaction, C takes Vehicle. They integrate the packages into a subsystem, then all subsystems into the complete MIS.</li></ul>

  <h3>5. Separation of interface and implementation</h3>
  <p class="small">This is <b>separation of concerns</b>. A good design has three levels:</p>
  {table(['Level', 'Handles', 'Example'], [
   ['Interface', 'All events of interaction from users', 'A button'],
   ['Problem domain (business logic)', 'The business logic', 'A rental list'],
   ['Database (physical)', 'All the data', '']])}
  <p class="small">Fewer dependencies mean a change in one level does not cause <b>ripple effects</b> in the others.</p>
  {shots(shot('t8-three-levels.jpg', 'Slide: three packages stacked, Interface, ProblemDomain and Database', 'Three-level separation of a design, drawn as packages.'))}

  <h3>6. Sufficiency, completeness and primitiveness (SCP)</h3>
  <p class="small">SCP are the criteria for a good specification of an abstraction. A good design abstracts the real problem, but that does not mean storing every possible piece of data: the data must be <b>sufficient</b> for the scope of the business logic and rules. <b>Primitiveness</b> means no attribute is created that takes database space unnecessarily because its value can be <b>derived</b> from other attributes.</p>
  {table(['Example (CRS)', 'Principle', 'Why'], [
   ['carType holds "SUV-Chevrolet Captiva AWD 2.0 Diesel"', 'Sufficiency', 'If carType is enough, the SuvCar subclass is probably not needed.'],
   ['age', 'Primitiveness', 'Derived from current date minus date of birth.'],
   ['totalPay in Payment', 'Complete yet primitive', 'Not primitive: it can be calculated from rentRate in Car and the days between startDate and endDate in Rental.']])}

  <h3>Class activity: USM Campus Online</h3>
  <p class="small">The slides ask you to name the principle behind each statement. <b>The slides give no answers.</b> The right-hand column is <b>my own answer</b>.</p>
  {table(['Statement', 'My answer'], [
   ['1. A class in Registration links to a class in Student.', 'Coupling and cohesion (a link between packages is coupling)'],
   ['2. The Calendar package can be integrated, but its functions cannot be changed.', 'Encapsulation and information hiding'],
   ['3. Changing the Registration interface does not affect the package&rsquo;s functions.', 'Separation of interface and implementation'],
   ['4. User keeps general details inherited by subclasses.', 'Abstraction (generalisation)'],
   ['5. Profile links to Hostel, both in Student.', 'Coupling and cohesion (related classes inside one package is cohesion)'],
   ['6. Age is derived from the IC number in Profile.', 'Sufficiency, completeness and primitiveness']])}

  <h3>Other principles: SOLID, KISS, YAGNI, DRY</h3>
  <p class="small">The SOLID principles build on Moore&rsquo;s single-responsibility and modularity ideas but give a broader framework for object-oriented design.</p>
  {table(['Principle', 'Meaning (from the slides)'], [
   ['S: Single responsibility', 'A class has one job and one reason to change. Prevents coupling of responsibilities and improves cohesion.'],
   ['O: Open/closed', 'Once written and tested, a class is closed to modification but open to extension, so new features do not break existing code.'],
   ['L: Liskov substitution', 'Objects of a subclass can replace objects of the superclass without impairing the program.'],
   ['I: Interface segregation', 'Each class has its own small, isolated interface; a large interface forces clients to depend on methods they do not need.'],
   ['D: Dependency inversion', 'High-level modules do not depend on low-level ones; both depend on abstractions. Example: reference an abstract logging service, not a specific logging library.'],
   ['KISS', 'Keep it simple: avoid complexity, write code that is easy to implement and maintain.'],
   ['YAGNI', 'You ain&rsquo;t gonna need it: do not implement functionality until it is actually needed.'],
   ['DRY', 'Don&rsquo;t repeat yourself: a piece of code should occur only once in the system; write reusable code.']])}
'''
TERMS[8] = terms([
 ('Decomposition', 'Dividing a problem into a set of smaller parts: system, subsystems, modules.'),
 ('Modularisation', 'Organising the parts as modules (packages), each capturing one feature.'),
 ('Separation of concerns', 'Keeping interface, problem domain and database apart so changes do not ripple.'),
 ('Ripple effect', 'A change in one part forcing changes in others.'),
 ('Sufficiency', 'The data is enough for the scope of the business logic and rules.'),
 ('Primitiveness', 'No stored attribute whose value can be derived from others.'),
 ('Derived attribute', 'A value calculated from other attributes, such as age or totalPay.'),
 ('SOLID', 'Single responsibility, open/closed, Liskov substitution, interface segregation, dependency inversion.'),
 ('KISS / YAGNI / DRY', 'Keep it simple; do not build it until needed; write each piece of code once.'),
])
BOSS[8] = ''.join([
 qa('Give four reasons to decompose and modularise.', 'Modules are easy to replace; each captures one feature, so it is easier to understand and maintain; a well-structured module can be reused; modules can be assigned to team members and then integrated.', 1),
 qa('Name the three levels of separation of interface and implementation, with an example of each.', 'Interface (user interaction events, e.g. a button), problem domain or business logic (e.g. a rental list), database or physical (all the data). Separating them stops ripple effects.', 2),
 qa('Why should totalPay not be stored in Payment?', 'It is not primitive: it can be derived from rentRate in Car and the number of days between startDate and endDate in Rental. Storing it would take database space unnecessarily.', 3),
 qa('A logging feature calls a specific logging library directly. Which SOLID principle is broken, and what is the fix?', 'Dependency inversion. The high-level module should reference an abstract logging service so the library can be switched later.', 4),
 qa('Match: "don&rsquo;t build the export feature until someone asks for it".', 'YAGNI (You ain&rsquo;t gonna need it). This matching is my own example; the slides give the definition only.', 5),
])

# ====================================================================== Topic 9
VIS[9] = f'''
  <h3>Most systems are distributed</h3>
  <p class="small">A <b>distributed system</b> is a collection of independent computers that appears to the user as a single coherent system. Its parts run on independently managed computers, and the network brings its own issues such as latency and reliability. The slides&rsquo; examples range from search engines, Wikipedia, cloud services, MySejahtera and MyDigitalID to e-learning and MOOCs, environmental sensors (NASA&rsquo;s Earth Observing System), online banking, Amazon, eBay, PayPal, online gaming, YouTube, Spotify and Netflix.</p>
  {cards([('Resource sharing', 'Share hardware and software across the network: file and printing services, databases, disks, processors, servers.'),
          ('Concurrency', 'Several processes run at the same time; many clients use one service at once.'),
          ('Fault tolerance', 'Tolerate some hardware and software failures: tell users and ask them to try later; recover and roll back data after a crash.')])}

  <h3>Six other issues in software design</h3>
  {table(['Issue', 'What it is about (from the slides)'], [
   ['Concurrency', 'Synchronise systems with multiple processes so they run correctly and efficiently.'],
   ['Control and handling of events', 'Organise software to react to temporal and external events.'],
   ['Distribution of components', 'Divide software for multiple processors into parts that communicate effectively.'],
   ['Error and exception handling', 'Handle faults and exceptional conditions of software and hardware.'],
   ['Interaction and presentation', 'Organise software to respond to users effectively and efficiently.'],
   ['Data persistence', 'Handle permanent data archived in the database.']])}

  <h3>1. Concurrency</h3>
  <p class="small">In UML, the <b>fork node</b> (the thick bar) in an activity diagram shows concurrent flows. For the runtime view, the slides show a C&amp;C-style figure. <b>CRS example:</b> a customer reserves, confirms and pays online. <code>:Customer</code> is the <b>active object</b> (it starts the control thread when the customer clicks to rent); <code>:Rental</code> and <code>:Payment</code> are <b>passive objects</b>. Customer signals Rental to hold the car until payment is confirmed; Rental invokes Payment when the customer clicks pay, so the car cannot go to another customer. Time constraints: the whole transaction must finish within <b>2 minutes</b> (time <i>t</i>), and payment within <b>30 seconds</b> (duration <i>d</i>). If payment takes longer than 30 seconds, Payment is not invoked and Rental is terminated with a return message (a <b>callback</b>).</p>
  {shots(shot('t9-timing.jpg', 'Slide: sequence diagram of Customer, Rental and Payment with time and duration constraints', 'CRS timing: the transaction within 2 minutes, payment within 30 seconds.'))}

  <h3>2. Control and handling of events</h3>
  <p class="small">An object&rsquo;s <b>state</b> comes from the values assigned to its attributes. When a customer enters startDate and endDate online, that is an <b>external event</b> that sets the rental&rsquo;s state. A <b>temporal event</b> happens when the system checks today&rsquo;s date: if endDate is before the current date, the car changes from &ldquo;rented&rdquo; to &ldquo;available&rdquo;. Only classes with important state changes (Rental, not Customer) get a <b>state machine diagram</b> (also called a state chart diagram).</p>
  {shots(shot('t9-rental-states.jpg', 'Slide: state machine for Rental, In Process to Rented to Available', 'State machine for Rental: In Process, Rented, Available, with date conditions on the transitions.'))}

  <h3>3. Distribution of components</h3>
  <p class="small">A <b>component</b> is a modular, easily replaceable implementation construct, such as Java libraries or Beans. Like a library of books, components are catalogued and grouped. A component needs an <b>interface</b> to talk to other applications; a subsystem can be a component too. You can <b>develop your own</b> (a generic utility class such as <code>comInterface</code> for website layouts that teammates import) or <b>buy or get free</b> ones (third-party, bundled such as applets, OSS or freeware). Components matter because they are reusable, plug-and-play executables that may be written in different languages on different platforms, so how they are distributed and how they communicate is a design issue (collocated or distributed).</p>
  <p class="small"><b>X-Rent example:</b> with branches in Kuala Lumpur and Johor, X-Rent needs a distributed information system. Decide where the database server goes and choose an architecture, for example an <b>object request broker</b>: middleware connecting a client in Johor to servers in Langkawi and Kuala Lumpur. Client, server and broker are processes at different locations.</p>
  {shots(shot('t9-broker.jpg', 'Slide: client in Johor connected through a broker to servers in Langkawi and Kuala Lumpur', 'Distributed MIS for X-Rent: client, broker, servers.'))}
  {table(['Setup', 'When (from the slides)'], [
   ['Passive objects or processes on the same logical processor, same physical processor', 'No concurrency needed.'],
   ['Concurrent processes on different logical processors that share one physical processor (multitasking OS, e.g. Windows XP)', 'No strict time constraint; otherwise a scheduler is needed to meet deadlines.'],
   ['Multi-processor: each task on its own physical processor', 'Real-time systems that cannot miss a time constraint, e.g. flight radar.']])}

  <h3>4. Error and exception handling</h3>
  <p class="small">Failures can happen at any time, so the design must say how errors and exceptional conditions are handled. Messages must be <b>informative, concise and understandable</b>: explain the type of error and offer the next action (for example a &ldquo;Yes&rdquo; button). Examples: Word warning about a copied picture before closing (a user action), Internet Explorer failing to open a page with troubleshooting steps (a software failure). Entering letters into a number field is an <b>exception</b>, or violation of constraints: each form field matches a class attribute with a type (custID Integer, custName String), and exception handling alerts the user.</p>

  <h3>5. Interaction and presentation</h3>
  <p class="small">User interface design: where to put buttons, whether to have both buttons and menus, icons or text. Interaction follows a <b>dialogue metaphor</b>: messages from users as input and from the system as output (prompts, data, status, errors). Voice input now lets blind users take part; AI chatbots, smart home assistants and help wizards are examples.</p>
  {table(['Good dialogue (Bennett et al., 2006)', 'Meaning and example'], [
   ['Consistency', 'Same commands, formats, layouts and colours: if one form has add, edit, delete and find buttons at the bottom, all forms do.'],
   ['Appropriate user support', 'Help messages, recovery advice, tooltips, status bar messages.'],
   ['Adequate feedback', 'The system responds when users act, e.g. continues after OK.'],
   ['Minimal user input', 'Codes for key data, pick from a list, allow editing, defaults. An X-Rent member only enters the membership number.']])}

  <h3>6. Data persistence</h3>
  <p class="small"><b>Persistent</b> data is kept in the database (secondary storage) until users delete it, such as each rental transaction. <b>Volatile</b> data lives in memory and is erased when the system exits, such as the number of rental days computed from startDate and endDate. <b>Trade-off:</b> database space is limited and expensive, so you weigh space against running time. Age can be derived from the first six digits of the IC number each time (saves space, costs computing time) or stored once (costs space). Persistent data becomes attributes in the class diagram. This links back to <b>primitiveness</b> in Topic 8.</p>

  <h3>Slide exercise: true or false</h3>
  <p class="small">These answers are in the deck.</p>
  {table(['Statement', 'Answer'], [
   ['A benefit of distributed systems is that many clients can use one service at once.', 'True'],
   ['Concurrency needs synchronising processes for correct, efficient execution.', 'True'],
   ['Event handling covers only user events, not temporal ones.', 'False: it handles both external and temporal events.'],
   ['Error messages should be cryptic so users are not confused.', 'False: clear, concise and informative, with the next action.'],
   ['Interaction and presentation is about effective interfaces, such as button placement and icons.', 'True'],
   ['The dialogue metaphor is a back-and-forth exchange between users and the system.', 'True'],
   ['Persistent data is temporary memory deleted when the system closes.', 'False: it is stored permanently in secondary storage.']])}
  <p class="small"><b>Matching exercise (slides 94 and 95, no answers in the deck; my own answers):</b> preventing and tolerating faults is error and exception handling; how software is spread on hardware and how components communicate is distribution of components; long-lived data is data persistence; organising data and control flow and handling external and temporal events is control and handling of events; the approach to interacting with users is interaction and presentation.</p>
'''
TERMS[9] = terms([
 ('Distributed system', 'Independent computers that appear to the user as one coherent system.'),
 ('Active object', 'An object that starts a control thread, e.g. :Customer.'),
 ('Passive object', 'An object invoked by others, e.g. :Rental and :Payment.'),
 ('Fork node', 'The thick bar in an activity diagram that splits into concurrent flows.'),
 ('Callback', 'A return message that ends a waiting process, e.g. Rental terminated after a 30-second payment timeout.'),
 ('External event', 'An event from outside, such as a customer entering dates.'),
 ('Temporal event', 'An event triggered by time, such as the daily date check that frees a car.'),
 ('Component', 'A modular, easily replaceable implementation construct with an interface.'),
 ('Object request broker', 'Middleware that lets clients and servers in different places communicate.'),
 ('Exception (violation of constraints)', 'Input that breaks a field&rsquo;s type or rule, such as letters in a number field.'),
 ('Dialogue metaphor', 'Interaction as messages: user input and system output.'),
 ('Persistent vs volatile data', 'Stored permanently in the database vs kept in memory and erased on exit.'),
])
BOSS[9] = ''.join([
 qa('Name the three benefits of distributed systems from the slides.', 'Resource sharing, concurrency and fault tolerance.', 1),
 qa('Explain the CRS timing constraints and what happens on a slow payment.', 'The transaction must finish within 2 minutes (t) and payment within 30 seconds (d). If payment takes over 30 seconds, :Payment is not invoked and :Rental is terminated with a return message (callback).', 2),
 qa('Give one external and one temporal event in CRS.', 'External: the customer enters startDate and endDate online. Temporal: the system checks today&rsquo;s date and changes a car from rented to available when endDate has passed.', 3),
 qa('When do you need a multi-processor environment instead of multitasking on one processor?', 'When there is a strict time constraint that cannot be missed, as in real-time systems such as flight radar. Multitasking on one physical processor suits tasks without strict time constraints (otherwise a scheduler is needed).', 4),
 qa('What is the trade-off in storing a customer&rsquo;s age?', 'Space versus running time. Deriving it from the IC number saves database space but must be computed every time; storing it computes once but uses space. Topic 8&rsquo;s primitiveness argues for deriving.', 5),
])

# ====================================================================== Topic 10
VIS[10] = f'''
  <h3>Quality attributes, requirements and models</h3>
  <p class="small">A <b>quality attribute</b> is a measurable or testable property that shows how well the system meets its stakeholders&rsquo; needs (the <i>what</i>): maintainability, portability, reliability, usability. It should be objective and detailed enough. A <b>quality requirement</b> (the <i>how</i>) specifies the acceptable values of a quality attribute. Leaving an attribute out of the requirements implies it does not matter, though it was probably left out because people did not understand it or how to specify it. A <b>quality model</b> specifies the characteristics a system must show.</p>
  {table(['Quality model', 'In one line (from the slides)'], [
   ['McCall', 'Organises quality around three uses of software: product revision, product operations, product transition.'],
   ['Boehm', 'Shares a common subset with McCall and adds more attributes.'],
   ['ISO/IEC 9126-1:2001', 'Six characteristics: functionality, reliability, usability, efficiency, maintainability, portability.'],
   ['Moore', 'Three categories: observable during execution, not observable during execution, intrinsic to the architecture or design.']])}
  {table(['Moore category', 'Attributes on slide 8', 'CRS example (slide 10)'], [
   ['Observable during execution', 'Functionality, performance, reliability, usability', 'Performance: how many users can use online CRS at once. Reliability: payment charged straight after confirmation. Usability: details shown again before paying.'],
   ['Not observable during execution', 'Modifiability, reusability, testability', 'Portability: runs on Windows and Linux. Reusability: Rental class reused for other products. Testability: data input through forms to test a reservation.'],
   ['Intrinsic to architecture or design', 'Traceability, consistency, completeness', 'Traceability: a change in Rental traced to affected classes. Consistency: all menus on the left. Completeness: all functional requirements in the UML diagrams.']])}
  <p class="small"><b>Note:</b> slide 8 lists modifiability in the second category, but the CRS table on slide 10 uses portability there instead. I show both as given.</p>
  <p class="small">The case study is <b>X-Rent Sdn Bhd</b>, a Langkawi car rental company (owner Mr Adam) whose MIS has three modules: CRS, HRS and AMS.</p>

  <h3>Three groups of evaluation techniques</h3>
  {cards([('A. Software design reviews', 'Static techniques on design artefacts: technical reviews (architecture and design), inspections.'),
          ('B. Static analysis', 'Static, non-executable analysis: fault-tree analysis, automated cross-checking.'),
          ('C. Simulation and prototyping', 'Dynamic techniques: simulation of critical systems, exploratory prototyping.')])}

  <h3>A. Software design reviews</h3>
  <p class="small">A <b>review</b> evaluates a software product to find discrepancies from planned results and recommend improvements. Reviews work at any SDLC stage and find errors early. Kinds: management review, inspection, technical review, walkthrough, informal review. They range from informal to very formal and are often done in groups.</p>
  {table(['Type', 'Main purpose', 'How'], [
   ['Inspection', 'Find defects', 'Most formal. Checklists of criteria; peer examination led by a moderator; a limited amount per inspector; metrics.'],
   ['Technical review', 'Discuss, decide, find defects, check conformity to spec and regulations', 'Peer examination led by a moderator.'],
   ['Walkthrough', 'Learn, gain understanding, find defects', 'The author presents step by step to build a shared understanding.'],
   ['Informal review', 'A cheap way to get benefits', 'One review with no formal process; your own or someone else&rsquo;s design; peer review in eXtreme Programming.']])}
  {shots(shot('t10-formality.jpg', 'Slide: pyramid with inspection at the top, then technical review, walkthrough and informal at the bottom', 'Degree of formality: inspection highest, informal lowest.'))}
  <p class="small"><b>Inspections verify</b> documents (quality instructions, project plans, correctness and relevance of the work) and code (all or part of the code, readability, comments, compliance with the design). <b>Walkthroughs</b> are informal, collaborative reviews of requirements, design, test plans; benefits are early defect detection (cheaper fixes), better communication, less risk and happier users. Types: requirements, design, code and test plan walkthroughs.</p>
  <p class="small"><b>Case study (slides 20 and 21):</b> an e-commerce team walks through the checkout <i>test plan</i> and finds missing edge cases (invalid payment methods), unclear acceptance criteria and possible payment-gateway security holes; the plan is revised before coding. The slide asks which type of walkthrough this is and gives no answer. <b>My answer:</b> a test plan walkthrough.</p>

  <h3>B. Static analysis</h3>
  <p class="small">Evaluation that does <b>not execute</b> the test object. A compiler checks syntax; a spell-checker finds defects in documents. Tools: ESLint (JavaScript, TypeScript), SonarQube (many languages), Pylint (Python, PEP8), Checkmarx and Snyk Code (security, SAST: injection flaws, hardcoded secrets). A static code analysis tool parses the code into a normalised syntax tree, runs dataflow, structural, semantic and configuration analysers that simulate attacks, and reports the vulnerabilities found.</p>
  {shots(shot('t10-sca.jpg', 'Slide: four circles from developers write code to tool reports vulnerabilities', 'How a static code analysis tool works.'))}
  <p class="small"><b>Order:</b> run static analysis <b>before</b> a formal review. It finds a number of defects and deviations first, so there is less to review. The slide &ldquo;What cannot be identified in static analysis?&rdquo; is a question with no answer in the deck.</p>

  <h3>C. Simulation and prototyping</h3>
  <p class="small">Some questions, such as how many participants one web-conferencing server can host or whether latency hurts users, are hard to answer analytically because they depend on how components behave together. <b>Simulation</b> represents selected behaviour of one system by another. Critical systems need it (a flight simulator); a non-critical MIS like X-Rent&rsquo;s can use normal prototyping. Simulation software builds a visual mock-up with timings, rules, resources and constraints, for example customers moving round a supermarket to plan staffing, layout and supply.</p>
  <p class="small">A <b>prototype</b> is an early, rapidly built working version with basic features, at least a user interface with basic forms and fields. It is a dynamic evaluation technique. Benefits: early user validation, lower development risk, better communication. Tools: Figma, Adobe XD, InVision, Sketch, Proto.io; low-tech paper prototypes and whiteboard sketches; online sharing; and usability testing (watch users and find pain points). Prototypes evolve from sketch to paper prototype to digital mock-up to working prototype.</p>
  {table(['Feature', 'Simulation', 'Prototyping'], [
   ['Focus', 'System behaviour and performance', 'User interaction and functionality'],
   ['Complexity', 'Can be highly complex models', 'From simple mock-ups to functional prototypes'],
   ['Fidelity', 'Abstract or detailed', 'Should look and feel like the final product'],
   ['Cost', 'Can be expensive to build and maintain', 'Cheaper and faster']])}
  {table(['Approach', 'What happens', 'Suits'], [
   ['Evolutionary prototyping', 'The prototype is improved until it becomes the delivered system.', 'Users who are sure what they want.'],
   ['Throw-away prototyping', 'The prototype is discarded once requirements are captured.', 'Users who are not sure what they want.']])}
  {shots(shot('t10-prototype-stages.jpg', 'Slide: communication, quick plan and design model, build prototype, deploy deliver feedback', 'Stages in the prototyping model (Pressman, 2005).'))}
'''
TERMS[10] = terms([
 ('Quality attribute', 'A measurable or testable property showing how well the system meets stakeholder needs.'),
 ('Quality requirement', 'The acceptable values of a quality attribute.'),
 ('Quality model', 'A specification of the characteristics a system must show (McCall, Boehm, ISO/IEC 9126-1, Moore).'),
 ('Review', 'An evaluation of a product to find discrepancies from plan and recommend improvements.'),
 ('Inspection', 'The most formal review; finds defects with checklists, a moderator and metrics.'),
 ('Walkthrough', 'The author presents step by step for learning and shared understanding.'),
 ('Static analysis', 'Evaluation that does not run the code, e.g. a compiler or linter.'),
 ('SAST', 'Static application security testing, e.g. Checkmarx, Snyk Code.'),
 ('Simulation', 'Representing selected behaviour of one system by another.'),
 ('Prototype', 'An early, rapidly built working version with basic features.'),
 ('Evolutionary vs throw-away', 'Grow the prototype into the product vs discard it after capturing requirements.'),
])
BOSS[10] = ''.join([
 qa('Name Moore&rsquo;s three categories with one attribute each.', 'Observable during execution (e.g. performance), not observable during execution (e.g. reusability), intrinsic to the architecture or design (e.g. traceability).', 1),
 qa('Order the four review types from most to least formal and give each one&rsquo;s purpose.', 'Inspection (find defects), technical review (discuss, decide, find defects, check conformity), walkthrough (learn and understand), informal review (cheap benefits).', 2),
 qa('Why run static analysis before a review?', 'It finds a number of defects and deviations first, so the amount left to review is lower.', 3),
 qa('Your users cannot say what they want. Which prototyping approach, and why?', 'Throw-away prototyping: build a prototype to capture requirements, then discard it. Evolutionary suits users who are sure what they want.', 4),
 qa('When would you choose simulation over prototyping?', 'For critical systems or questions about behaviour and performance (e.g. flight simulator, server capacity). Prototyping is for user interaction and functionality in non-critical systems such as an MIS.', 5),
])

# ====================================================================== Topic 11
VIS[11] = f'''
  <p class="small">This deck is a guest talk inside the course&rsquo;s Topic 4 (the &ldquo;humanising interfaces in design&rdquo; item): <i>Humanising Interfaces: Social Cues, Culture, and Care in Design. From Clicks to Connection</i>, by Dr Nursakirah Ab Rahman Muton, School of Computer Sciences, USM (dated 24/11/2026). Many slides are app screenshots; I describe them in words and do not copy them.</p>
  <h3>Why humanise interfaces?</h3>
  {cards([('Retention', 'When an app makes people feel good and respected, they come back.'), ('Trust and safety', 'When an interface feels human, people feel safer using it.'),
          ('Clarity', 'Human cues help our brain quickly understand what to do next.'), ('Inclusion', 'Humanised design respects different abilities, cultures and contexts.')], 'cards2')}
  <p class="small"><b>Humanising</b> means designing interactions that use <b>social cues</b>, <b>cultural signals</b> and <b>care practices</b>: the three pillars. The ice-breaker asks which app feels most human; the slide answers point to apps that match how people talk, use subtle social cues, support real relationships and have low-friction, low-ego design.</p>

  <h3>Pillar 1: Social cues</h3>
  {table(['Theory', 'Idea', 'Examples'], [
   ['CASA: Computers as Social Actors (Nass et al. 1994; Nass and Moon 2000)', 'People apply social rules to computers, even with simple interfaces.', 'Desktop computers, websites, virtual assistants'],
   ['MASA: Media as Social Actors (Lombard and Xu 2021; Xu 2018)', 'Extends this across media, stressing cues such as voice, facial expressions and gestures.', 'Conversational AI, virtual agents, social robots']])}
  {table(['Social cue', 'Malaysian example on the slides'], [
   ['Anthropomorphic design', 'AirAsia&rsquo;s chatbot Ask Bo (2023), named after an executive and taking on his identity, replaced AVA.'],
   ['Conversational language', 'Maybank uses simple, familiar, local words instead of financial jargon.'],
   ['Emotional design', 'ZUS Coffee&rsquo;s in-app mini-game ZUS Catch (Hari Raya, March 2025) made ordering playful.'],
   ['Empathy and feedback', 'GrabFood shows live delivery updates, arrival times and ways to contact the rider or support.']])}
  <p class="small"><b>Micro behaviours</b> and the Nielsen heuristic each one supports: tone of voice in microcopy (match between system and real world), timing and pacing (visibility of system status), acknowledgement (visibility of system status), repair paths (user control and freedom). Examples: Grab&rsquo;s live driver location and &ldquo;Pemandu anda akan tiba dalam 2 minit&rdquo;; Shopee and Lazada&rsquo;s &ldquo;Penjual sedang menyediakan pesanan anda&rdquo; and &ldquo;Maaf, penghantaran anda lewat&rdquo; with recovery options. &ldquo;Microcopy that cares&rdquo; shows a sign-up form whose error text says exactly what to fix.</p>
  {shots(shot('t11-micro.jpg', 'Slide: four puzzle pieces, tone of voice, timing and pacing, acknowledgement, repair paths, each with a Nielsen principle', 'Micro behaviours and the usability principle behind each.'))}

  <h3>Pillar 2: Culture in interaction</h3>
  {table(['Pattern', 'What the slides say'], [
   ['Hall&rsquo;s theory of communication', 'Malaysia leans towards <b>high-context</b> communication: meaning comes through tone, relationships and implicit messages. Examples: indirect requests (&ldquo;Kalau sempat, boleh tolong tengok ya&rdquo;), silence (read but no reply), implicit emotion (&ldquo;Penat, tapi tak apa&rdquo;), respectful disagreement (&ldquo;Mungkin kita boleh pertimbangkan cara lain, Prof.&rdquo;).'],
   ['Hofstede&rsquo;s cultural dimensions', 'Respect for hierarchy may make users less willing to question or criticise. Mentimeter&rsquo;s anonymous participation and Zoom&rsquo;s private chat, reactions and raise-hand give gentler ways in.'],
   ['Rituals and seasonality', 'Culture shows up in rituals and seasons through the year (e.g. Merdeka, Ramadan, sale days).'],
   ['Language and honorifics', 'How we address users matters a lot in this region.']])}
  {table(['', 'Low-context design (e.g. LinkedIn)', 'High-context design (e.g. Shopee Malaysia)'], [
   ['Style', 'Direct and explicit', 'Contextual and implicit'],
   ['Features', 'Explicit instructions, step-by-step onboarding, clear navigation, little assumed knowledge', 'Familiar symbols, culturally relevant promotions, shared shopping conventions, meaning through imagery']])}
  <p class="small"><b>Minimalism vs maximalism</b> (linked to Hofstede&rsquo;s uncertainty avoidance): a clean, spacious layout with clear hierarchy, fewer choices and progressive disclosure, versus an information-rich layout with many offers, ratings, reviews, social proof and visible promotions.</p>

  <h3>Pillar 3: Care in design</h3>
  <p class="small"><b>Care = Accessibility, Privacy, Safety.</b> Can everyone use it? Can users control their information? Are they protected from harm? The slide sets this against Jakob Nielsen&rsquo;s 10 usability heuristics (visibility of system status; match between system and real world; user control and freedom; consistency and standards; error prevention; recognition rather than recall; flexibility and efficiency of use; aesthetic and minimalist design; help users recognise, diagnose and recover from errors; help and documentation). The deck then has three &ldquo;Microcopy Fix-It&rdquo; activity slides with no content in the file.</p>
  <h3>In a nutshell (closing slide)</h3>
  {cards([('Humanise the experience', 'Design for people, not just tasks. Consider emotions, not only functions.'), ('Connect through social cues', 'Thoughtful tone, timing and feedback make people feel guided and reassured.'),
          ('Respect cultural differences', 'What feels natural in one culture may feel unfamiliar in another. Design for context.'), ('Design with care', 'Accessible, private and safe technology builds trust.')], 'cards2')}
'''
TERMS[11] = terms([
 ('Humanising', 'Designing interactions that use social cues, cultural signals and care practices.'),
 ('CASA', 'Computers as Social Actors: people apply social rules to computers.'),
 ('MASA', 'Media as Social Actors: extends CASA across media, stressing voice, faces and gestures.'),
 ('Anthropomorphic design', 'Giving an interface a human identity or traits, like a named chatbot.'),
 ('Microcopy', 'The short text in an interface, such as buttons, hints and error messages.'),
 ('Repair path', 'A way for users to recover when something goes wrong (user control and freedom).'),
 ('High-context communication', 'Meaning carried by tone, relationships and implicit cues (Hall).'),
 ('Uncertainty avoidance', 'A Hofstede dimension the slides link to minimalist versus maximalist layouts.'),
 ('Care', 'Accessibility, privacy and safety.'),
])
BOSS[11] = ''.join([
 qa('Give the four reasons to humanise interfaces.', 'Retention, trust and safety, clarity, inclusion.', 1),
 qa('What is the difference between CASA and MASA?', 'CASA: people apply social rules to computers, even simple ones. MASA extends this across media technologies and stresses cues such as voice, facial expressions and gestures (conversational AI, virtual agents, social robots).', 2),
 qa('Name the four social cues with the slide&rsquo;s Malaysian example for each.', 'Anthropomorphic design (AirAsia Ask Bo), conversational language (Maybank), emotional design (ZUS Catch), empathy and feedback (GrabFood live updates).', 3),
 qa('Why do Mentimeter&rsquo;s anonymous mode and Zoom&rsquo;s raise-hand suit Malaysian classrooms, per the slides?', 'Hofstede: respect for hierarchy may make users unwilling to question authority or criticise openly. Anonymous or less direct channels make participation less intimidating.', 4),
 qa('What three things make up care in design?', 'Accessibility (can everyone use it), privacy (can users control their information), safety (are users protected from harm).', 5),
])

# ====================================================================== Topic 12
VIS[12] = f'''
  <h3>Why measure?</h3>
  <p class="small">&ldquo;You can&rsquo;t control what you can&rsquo;t measure&rdquo; (Tom DeMarco). Metrics help project managers, measurement is fundamental to engineering, it supports decisions, and it is instrumental to quality analysis. Four reasons: indicate product quality, assess the productivity of the people, form a baseline for estimation, assess the benefit of new methods and tools. Measures are also called <b>metrics</b>.</p>
  {table(['Type', 'Measures', 'Example'], [
   ['Product metrics', 'The software product at any stage', 'Design complexity, program size'],
   ['Process metrics', 'The development process, for long-term improvement', 'Overall development time, testers&rsquo; productivity'],
   ['Project metrics', 'The project, to monitor and control it', 'Completion time, man-hours']])}
  <p class="small">Four categories of metrics: <b>size-related</b> (LOC, function points), <b>complexity</b> (logical complexity, information or data flow), <b>Halstead</b> (vocabulary, length, volume) and <b>quality</b> (defects, reliability, maintainability). <b>This course focuses on size-related and complexity.</b></p>

  <h3>Size: lines of code</h3>
  <p class="small">LOC is one of the earliest measures. The team must agree what counts; Pezze and Young (2008) exclude comments and blank lines. Variants (Khan et al., 2006): file size in bytes; all lines; eLOC (excluding comments, blanks and lone braces); LLOC (logical lines, by separators such as semicolons). LOC can be estimated from pseudo-code in detailed design but is exact only once the program exists.</p>
  {table(['Slide example', 'Physical LOC', 'Logical LOC', 'Comment lines'], [
   ['C++ even-number program (#include, main, if, cout, return)', '9', '2 (the if and the cout)', '2'],
   ['<code>for (i = 0; i &lt; 100; i++) printf("hello"); /* ... */</code>', '1', '2 (the for and the printf)', '1']])}

  <h3>Size: function points (FP)</h3>
  <p class="small">Albrecht (1981, IBM) proposed function points to fix LOC&rsquo;s problem: you can estimate size from the design (pseudo-code, algorithms, GUI) before code exists. FP measures the <b>amount of functionality</b>. House analogy: square feet is like LOC (size only); bedrooms and baths are like FP (size and function).</p>
  <ol class="steps-h"><li>Count business functions in five components: <b>EI</b> external inputs, <b>EO</b> external outputs, <b>EQ</b> external inquiries, <b>ILF</b> internal logical files, <b>EIF</b> external interface files.</li><li>Rate each Low, Average or High using <b>RET</b> (record element types: subsets of data in an ILF or EIF), <b>DET</b> (data element types: unique user-recognised fields) and <b>FUR</b> (files updated or referenced). EI, EO, EQ use FUR and DET; ILF and EIF use RET and DET. Sum the weights: the <b>unadjusted FP (UFP)</b>.</li><li>Compute the <b>value adjustment factor</b> from 14 general characteristics, each rated 0 (no influence) to 5 (strong): VAF ranges 0.65 to 1.35.</li><li><b>FP = UFP &times; VAF.</b></li></ol>
  {table(['EI, EO, EQ: FUR \\ DET', '1 to 4', '5 to 15', 'over 15'], [['0 to 1', 'Low', 'Low', 'Average'], ['2', 'Low', 'Average', 'High'], ['3 or more', 'Average', 'High', 'High']])}
  {table(['ILF, EIF: RET \\ DET', '1 to 19', '20 to 50', 'over 50'], [['1', 'Low', 'Low', 'Average'], ['2 to 5', 'Low', 'Average', 'High'], ['over 5', 'Average', 'High', 'High']])}
  {table(['Rating', 'EO', 'EQ', 'EI', 'ILF', 'EIF'], [['Low', '4', '3', '3', '7', '5'], ['Average', '5', '4', '4', '10', '7'], ['High', '7', '6', '6', '15', '10']])}
  <h4>Worked example: X-Rent Contact Details form (from the slides)</h4>
  <div class="work"><p>The form has 16 input fields, so <b>DET = 16</b>. One table, Contact, is the only ILF and there is no EIF, so <b>FUR = 1</b> and <b>RET = 1</b>.</p>
  <p>EI, EO, EQ: FUR 1 and DET 16 gives <b>Average</b>, so EO = 5, EQ = 4, EI = 4.<br>ILF, EIF: RET 1 and DET 16 gives <b>Low</b>, so ILF = 7, EIF = 5.</p>
  <p>UFP = (1 &times; 4) + (1 &times; 5) + (1 &times; 4) + (1 &times; 7) + (1 &times; 5) = <b>25</b></p>
  <p>Ratings of the 14 characteristics total 40: VAF = 0.65 + 40 / 100 = <b>1.05</b></p>
  <p>FP = 25 &times; 1.05 = <b>26.25</b></p>
  <p><b>Effort:</b> the slides treat 26.25 FP as 26.25% of a software engineer&rsquo;s effort, with 8 hours a day as 100%. Time = (8 / 100) &times; 26.25 = <b>2.1 hours</b>. Pay RM100 a day = RM12.50 an hour, so cost = RM12.50 &times; 2.1 = <b>RM26.25</b>.</p></div>
  {shots(shot('t12-weights.jpg', 'Slide: weight table for EO, EQ and EI with the Average cell highlighted', 'Weights for EO, EQ and EI, with the example&rsquo;s Average row.'), shot('t12-vaf.jpg', 'Slide: VAF formula and the example total 40 giving 1.05 and FP 26.25', 'How to calculate VAF, with the example.'))}
  <p class="small">The 14 characteristics (Longstreet, 2008): data communications, distributed processing, performance, configuration, transaction rate, online data entry, end-user efficiency, online update, complex processing, reusability, installation, operational ease, multiple installations, maintainability. How to rate them is outside the course. Values come from the <b>system document</b> or a <b>prototype</b>; experienced managers or project leaders set the weights, which can differ by project. <b>Why FP:</b> better than LOC as a benchmark for quality and for estimating cost from time and effort. If delivery slips past the FP estimate, it hints at design or implementation flaws. Longstreet&rsquo;s FP includes non-functional requirements; ISO/IEC defines FP concepts without endorsing a technique; IFPUG is the de facto standard.</p>

  <h3>Complexity: cyclomatic complexity (CC)</h3>
  <p class="small">Complexity is the degree to which a component&rsquo;s design or structure is hard to understand, maintain and verify. <b>McCabe&rsquo;s CC (1976)</b> counts the linearly independent paths through a unit (function, module, method or class), using its <b>control flow graph</b>: nodes are statements or expressions, edges are transfers of control, with a start node and ideally one terminal node.</p>
  <div class="formula">V(G) = e &minus; n + 2 &nbsp;&nbsp; (e = edges, n = nodes)</div>
  {table(['Example', 'Edges e', 'Nodes n', 'CC'], [
   ['setCust() (slide 44)', '7', '6', '7 &minus; 6 + 2 = <b>3</b> (worked on the slide)'],
   ['Exercise 1: procedure XYZ', '9', '8', '9 &minus; 8 + 2 = <b>3</b> (my working; the slide gives e and n only)'],
   ['Exercise 2: <code>f1(x, y)</code> with a while and an if', '7', '6', '7 &minus; 6 + 2 = <b>3</b> (my working)']])}
  {shots(shot('t12-setcust.jpg', 'Slide: pseudo code of setCust with its flow graph, e = 7, n = 6, V(G) = 3', 'CC of setCust(): 7 edges, 6 nodes, CC 3.'), shot('t12-ex2.jpg', 'Slide: exercise 2 code with a flow graph of six nodes', 'Exercise 2: count edges and nodes, then apply the formula.'))}
  <p class="small"><b>Ratings.</b> Pezze and Young (2008): CC &lt; 20 simple (low to moderate); 20 to 50 complex (high); over 50 very complex (very high, hard to test thoroughly). Another slide table: 1 to 10 simple, little risk; 11 to 20 more complex, moderate risk; 21 to 50 complex, high risk; 51 and over untestable, very high risk. A third: 1 to 10 well-written, high testability; 11 to 20 medium; 21 to 40 very complex, low testability; over 40 not testable. The slides say there are no fixed ratings.</p>
  <p class="small"><b>What CC tells you:</b> how complex the unit is; the <b>minimum number of test cases</b> (equal to CC, for path coverage); where instability may be; testability and understandability (maintainability); and the effort needed to test.</p>
  <p class="small"><b>Extended CC</b> (Myers, 1977) also counts the AND/OR parts of a condition: <b>eV(G) = Pe + 1</b>, where Pe is the number of predicate nodes weighted by compound conditions. setCust() has a while and an if with one condition each (weight 1 each), so ECC = 2 + 1 = <b>3</b>.</p>
  {table(['Metric (Pezze and Young, 2008)', 'Meaning'], [
   ['WMC', 'Weighted methods per class: total method complexity over all classes divided by the number of classes.'], ['DIT', 'Depth of inheritance of a class.'],
   ['NOC', 'Number of children (subclasses) per class.'], ['RFC', 'Response for a class: methods executed when a method of an object is called.'],
   ['CBO', 'Coupling between object classes: number of classes a class is related to.'], ['LCOM', 'Lack of cohesion in methods: methods with pairwise disjoint sets of instance variables.']])}
'''
TERMS[12] = terms([
 ('Metric', 'Another word for a measure.'),
 ('LOC / LLOC / eLOC', 'Physical lines; logical lines by separators; effective lines without comments, blanks or lone braces.'),
 ('Function point (FP)', 'A measure of the amount of functionality, estimated from the design (Albrecht, 1981).'),
 ('EI, EO, EQ, ILF, EIF', 'External input, external output, external inquiry, internal logical file, external interface file.'),
 ('RET, DET, FUR', 'Record element types, data element types, files updated or referenced.'),
 ('UFP', 'Unadjusted function points: the sum of the five weighted components.'),
 ('VAF', 'Value adjustment factor = 0.65 + (sum of 14 ratings) / 100, from 0.65 to 1.35.'),
 ('Control flow graph', 'A directed graph of a unit: nodes are statements, edges are transfers of control.'),
 ('Cyclomatic complexity', 'V(G) = e &minus; n + 2: the number of linearly independent paths (McCabe, 1976).'),
 ('Extended CC', 'eV(G) = Pe + 1, counting compound AND/OR conditions (Myers, 1977).'),
])
BOSS[12] = ''.join([
 qa('Give the three types of metrics with an example each.', 'Product (design complexity, program size), process (overall development time, testers&rsquo; productivity), project (completion time, man-hours).', 1),
 qa('Count LOC, LLOC and comment lines in <code>for (i = 0; i &lt; 100; i++) printf("hello"); /* ... */</code>.', '1 physical LOC, 2 logical lines (the for and the printf), 1 comment line.', 2),
 qa('Work through the Contact Details function point example.', 'DET 16, FUR 1, RET 1. EI, EO, EQ are Average: 4, 5, 4. ILF and EIF are Low: 7, 5. UFP = 25. VAF = 0.65 + 40/100 = 1.05. FP = 25 &times; 1.05 = 26.25.', 3),
 qa('A control flow graph has 11 edges and 9 nodes. What is CC, how many tests do you need at least, and how is it rated?', 'CC = 11 &minus; 9 + 2 = 4. At least 4 test cases. Under 20, so a simple program (Pezze and Young). These numbers are my own practice values.', 4),
 qa('Why is FP better than LOC for estimating at the design stage?', 'LOC is exact only when the program exists. FP is estimated from the design (pseudo-code, GUI, prototype) and gives a benchmark for quality and for cost from time and effort.', 5),
])

# ====================================================================== Topic 13
VIS[13] = f'''
  <h3>Why notations, and what is a model?</h3>
  <p class="small">The whole course answers one question: <b>how do you document an architecture so that others can use it, maintain it and build a system from it?</b> What to document, which notations to use, how to write it. Analysts, architects and designers must use <b>standard notations</b>: designs have to be expressed, and diagrams are a communication medium among stakeholders. Users usually take part only in analysis, so only analysis diagrams are shown to them.</p>
  <p class="small">A <b>model</b> is an abstract representation of an existing reality or a reality to be created, specified in a modelling language (notation) or in text. Kuala Lumpur can be modelled as a map or as a public transport diagram. Models range from <b>expressive</b> (UML class models: a rich language for classes and relationships) to <b>informal</b> (UML package diagrams: simple notation, loose meaning); critical systems such as a nuclear plant use formal mathematical specifications. The challenge: which models to build and how much detail to put in.</p>
  {table(['', 'Structural descriptions (static views)', 'Behavioural descriptions (dynamic views)'], [
   ['Shows', 'The structure, without the working flow: objects, attributes, operations, relationships. E.g. class diagram.', 'Working flows and behaviour: collaborations and state changes. E.g. sequence diagram.'],
   ['Notations', 'Class and object diagrams; component diagrams; deployment diagrams; CRC cards; ERD', 'Activity, collaboration and sequence diagrams; state transition and state charts; DFD; decision tables (Topic 14)']])}

  <h3>1. Class and object diagrams</h3>
  <p class="small">A class diagram is a set of classes and their relationships. A class has a name, <b>attributes</b> (what its objects know) and <b>operations</b> (what they can do).</p>
  {table(['Visibility', 'Symbol', 'Same class', 'Derived classes', 'Any other class'], [['Public', '+', 'yes', 'yes', 'yes'], ['Private', '&minus;', 'yes', 'no', 'no'], ['Protected', '#', 'yes', 'yes', 'no']])}
  {table(['Relationship', 'Meaning (from the slides)'], [
   ['Inheritance (generalisation)', '&ldquo;Is-a&rdquo;: subclasses specialise the superclass.'],
   ['Simple association', 'A structural link between two peer classes.'],
   ['Aggregation', '&ldquo;Part of&rdquo;; the child and parent can exist independently; * means many.'],
   ['Composition', 'A strong aggregation: parts are destroyed with the whole; the child cannot exist alone.'],
   ['Dependency', 'A change to one class may change the other (not the reverse): Class1 depends on Class2.']])}
  <p class="small">An <b>object diagram</b> is a snapshot of instances at a point in time. In analysis it acts as a test case for the class diagram&rsquo;s accuracy and completeness, and can show constraints a class diagram cannot (e.g. object John of Writer linked to two Document objects, Draft and Master). Use it to make things explicit, to discover classes from objects, and for debugging.</p>

  <h3>2. Component diagrams</h3>
  <p class="small">A component diagram shows the overall architecture and the relationships of its logical components. A <b>component</b> is an executable module holding all the classes compiled into one entity; a port (e.g. a printer driver) is a small rectangle on its edge. The CRS example shows the CRS Client component, the CRS Service interface and the artifact CRSclient.jar linked by a dashed <b>&laquo;manifest&raquo;</b> arrow from artifact to component. A second example has three components: Payment (three provided interfaces) and three UI components.</p>
  {shots(shot('t13-component.jpg', 'Slide: CRS Client component, CRS Service interface and CRSclient.jar with a manifest dependency', 'Component diagram notation for CRS.'))}

  <h3>3. Deployment diagrams</h3>
  <p class="small">Deployment diagrams show the physical side. A <b>node</b> is a single computing resource (a computer, a server). An <b>artifact</b> is an executable module: a component after compilation. Examples: an Internet system (client browser, web and application servers, database), a video store with three nodes, a hotel management system.</p>

  <h3>4. CRC cards</h3>
  <p class="small">Class, Responsibility, Collaborator cards are a brainstorming and design tool for object-oriented development, used in design workshops, OO analysis and design, and team collaboration. Each card (an index card, 15 cm &times; 8 cm) names a <b>class</b> (objects sharing structure and behaviour), its <b>responsibilities</b> (behaviour it is held accountable for) and its <b>collaborators</b> (classes that cooperate with it). They match the analysis of object interaction in a use case scenario, which a sequence diagram shows, and help find class responsibilities as input to design.</p>
  {shots(shot('t13-crc.jpg', 'Slide: CRC card for Rental, responsibility provide list of cars rented, collaborators Car and Customer', 'CRC card for Rental in CRS.'))}
  <p class="small"><b>How to use them:</b> brainstorm the classes (get users involved), filter them (remove redundant ones, find missing and related ones), define the data in each class (everyone means the same thing), assign classes to participants, then run the scenarios: for each event decide which class is responsible and which classes collaborate.</p>

  <h3>5. Entity-relationship diagrams</h3>
  <p class="small">An ERD models <b>persistent data</b>: data objects (entities, drawn as rectangles named with nouns such as Customer, Car, or concepts such as Rental) and the relationships between them (verbs: Customer <i>rents</i> Car). ERD suits structured design (e.g. C); in object-oriented design the UML class diagram plays the role of the ERD, with classes as entities. <b>Multiplicity</b> gives minimum and maximum: a customer is in the database once they make at least one rental with no upper limit, so 1..*; a limit of five cars is 1..5; no maximum means unlimited. Multiplicity depends on business rules. <b>Composition</b> controls the life of the related entity; <b>aggregation</b> does not.</p>
  {shots(shot('t13-erd.jpg', 'Slide: ERD for car rental with Customer, Rental, Car and car subclasses, multiplicity and composition marked', 'ERD for the Car Rental System.'))}
  {table(['Static view', 'Shows'], [['Class and object diagrams', 'Relationships of classes and objects'], ['Component diagrams', 'Relationships of components'], ['CRC cards', 'Classes, their responsibilities and collaborators'], ['Deployment diagrams', 'Relationships of physical nodes'], ['ERD', 'A conceptual model of stored data']])}
  <p class="small"><b>Why structural descriptions help:</b> clarity in design, communication with stakeholders, early detection of design issues before implementation, and modularisation into manageable components.</p>
'''
TERMS[13] = terms([
 ('Model', 'An abstract representation of an existing reality or one to be created.'),
 ('Static view', 'Shows structure without the working flow (e.g. class diagram).'),
 ('Dynamic view', 'Shows working flows and behaviour (e.g. sequence diagram).'),
 ('Visibility', 'Public +, private &minus;, protected # (inheritance only).'),
 ('Aggregation vs composition', 'Part-of where both can live apart vs parts that die with the whole.'),
 ('Object diagram', 'A snapshot of instances and their links at one moment.'),
 ('Component', 'An executable module of classes compiled into one entity.'),
 ('Node / artifact', 'A physical computing resource / an executable module (a compiled component).'),
 ('CRC card', 'Class, Responsibility, Collaborator: an index card used to brainstorm classes.'),
 ('Multiplicity', 'Minimum and maximum in a relationship, e.g. 1..* or 1..5.'),
])
BOSS[13] = ''.join([
 qa('What is the difference between static and dynamic views? Give one notation each.', 'Static views show structure without working flow (class diagram). Dynamic views show working flows, collaborations and state changes (sequence diagram).', 1),
 qa('Aggregation or composition: rooms in a building; players in a team?', 'Rooms are destroyed with the building: composition. Players exist without the team: aggregation. These examples are my own; the slides use Class1 and Class2.', 2),
 qa('What are the three parts of a CRC card, and when do you use the cards?', 'Class, responsibilities, collaborators. In design workshops, OO analysis and design, and to get the team collaborating; especially in analysis to find class responsibilities.', 3),
 qa('A customer may rent at most five cars and must have at least one rental to be stored. What multiplicity?', '1..5 near the rental entity.', 4),
 qa('Why use an object diagram if you already have a class diagram?', 'It shows real instances at a moment, tests the class diagram&rsquo;s accuracy and completeness, can show constraints a class diagram cannot, helps discover classes and helps debugging.', 5),
])

# ====================================================================== Topic 14
VIS[14] = f'''
  <h3>1. Activity diagrams</h3>
  <p class="small">Activity diagrams show <b>control flows</b> from one activity to the next. They can be used from analysis onwards; detailed ones help programmers see which objects call which. They are good at conditions and loops.</p>
  <p class="small"><b>CRS use case &ldquo;Customer rents a car&rdquo;:</b> (1) check whether the customer exists (<code>getCust</code>); (2) if not found, add the customer (<code>setCust</code>); (3) add the car (<code>setCar</code>) and calculate the payment (<code>totalPay</code>); (4) if there are more cars, add the next one; (5) if not, generate the grand total (<code>setPay</code>). The slide labels the initial node, decision node, guard conditions such as [found] and [more cars], actions, control flow and end node.</p>
  {shots(shot('t14-activity.jpg', 'Slide: CRS activity diagram from getCust through setCust, setCar, totalPay to setPay', 'Activity diagram: Customer rents a car.'))}

  <h3>2. Collaboration diagrams</h3>
  <p class="small">Also called <b>communication diagrams</b>. They show interactions among objects through their <b>links</b> and numbered <b>messages</b>, focusing on the relationships between objects, and help find class responsibilities and interfaces. In the CRS example the customer sends 1: setRental to Rental, which sends 2: getCust and 2.1 [not found]: setCust to Customer, 2.2 [found]: setCar and 3: [more cars] setCar to Car, then 4: totalPay and 5: setPay to Payment.</p>

  <h3>3. Sequence diagrams</h3>
  <p class="small">Sequence diagrams focus on the <b>timing order</b> of messages: time runs down the vertical axis. In analysis they show only the messages between actors and the system; in design they show all the objects in a scenario. The CRS example labels the lifeline, messages, activation bars, an iteration and a condition for an alternative flow.</p>
  {shots(shot('t14-sequence.jpg', 'Slide: sequence diagram with Rental, Customer, Car and Payment lifelines', 'Sequence diagram for Customer rents a car.'))}

  <h3>4. State transition and state chart diagrams</h3>
  <p class="small">A state diagram has <b>states, transitions, events and activities</b> and shows control flow and changes of state in a state machine. Activities that do not change state are left out; that is the difference from an activity diagram, which includes all related activities. The car example goes from an initial state through In Process, Rented and Available to a final state, with guard conditions on the dates (e.g. startDate &le; currentDate &le; endDate) and activity expressions such as <code>setRental()</code> and <code>setAvailability()</code>. A second example is airport check-in, with a trigger to send the passenger to a travel agency.</p>
  {shots(shot('t14-statechart.jpg', 'Slide: state chart of a car, In Process, Rented, Available, with guard conditions and activity expressions', 'State chart for a car, with its labelled parts.'))}

  <h3>5. Data flow diagrams</h3>
  <p class="small">DFDs show data flowing among processes, including inputs, outputs and data stores. They model systems built with a <b>structured</b> language, not object-oriented ones: if CRS is written in a structured language, use a DFD; for an OO approach a sequence diagram suits better. Levels: <b>context diagram</b> (system and external agents), <b>level 0</b> (the system&rsquo;s details in one level), <b>level 1</b> (a level-0 process decomposed further).</p>
  <p class="small"><b>DFD rule:</b> every flow must begin or end at a process, because data cannot transform without being processed. So an entity cannot send data straight to another entity, an entity cannot write straight to a data store, a data store cannot send straight to an entity, and one data store cannot move data straight to another.</p>
  <h4>Lemonade stall exercise (worked in the deck)</h4>
  <p class="small">Steps: list the activities, build the context-level DFD (sources and sinks), level 0 (subprocesses), level 1 to n (actual data flows and stores). Activities: customer order, serve product, collect payment, produce product, store product, order raw materials, pay for raw materials, pay for labour. The context diagram has process <b>0.0 Lemonade System</b> with CUSTOMER, EMPLOYEE and VENDOR.</p>
  {table(['Level 0 process', 'Level 1 processes', 'Data stores'], [
   ['1.0 Sale', '1.1 Record Order, 1.2 Receive Payment, 1.3 Produce Sales Forecast', 'ORDER, PAYMENT'],
   ['2.0 Production', '2.1 Serve Product, 2.2 Produce Product, 2.3 Store Product', 'ORDER, RAW MATERIALS, INVENTORY'],
   ['3.0 Procurement', '3.1 Produce Purchase Order, 3.2 Receive Items, 3.3 Pay Vendor', 'PURCHASE ORDER, RAW MATERIALS, RECEIVED ITEMS'],
   ['4.0 Payroll', '4.1 Record Time Worked, 4.2 Calculate Payroll, 4.3 Pay Employee', 'TIME CARDS, PAYROLL, PAYMENTS']])}

  <h3>6. Decision tables and diagrams</h3>
  <p class="small">For complex combinations of conditions and actions (complex business logic). Conditions and actions go in the <b>rows</b>, rules in the <b>columns</b>. Mark Y or N for each condition and X for each action taken. Activity diagrams show flow, collaboration diagrams show interaction, decision tables show conditions and actions.</p>
  {table(['Customer rents a car', 'Rule 1', 'Rule 2', 'Rule 3', 'Rule 4'], [
   ['Does customer exist?', 'N', 'Y', 'Y', 'N'], ['Is there more rental?', 'Y', 'N', 'Y', 'N'],
   ['Action: no action', '', '&minus;', '', ''], ['Action: add new customer', 'X', '', '', 'X'], ['Action: add rental', 'X', '', 'X', '']])}
  <p class="small">Rule 1: the customer does not exist, so add them first; there is more rental, so add the rental. Four combinations give four rules. <b>Note:</b> the slide marks Rule 2&rsquo;s &ldquo;no action&rdquo; with a dash rather than an X; I copy it as given.</p>
  <p class="small"><b>Supermarket XYZ exercise</b> (no answer in the deck). <b>My own answer:</b> conditions are &ldquo;loyalty card holder?&rdquo;, &ldquo;chooses discount (not points)?&rdquo; and &ldquo;spent over RM100 this visit?&rdquo;. Card holder choosing discount: additional discount. Card holder choosing points: loyalty points (convertible to vouchers or partner points). No card and over RM100: additional discount. No card and RM100 or less: only the special offers open to all customers.</p>

  <h3>Summary table from the slides</h3>
  {table(['Notation', 'Paradigm', 'In UML 2.0?', 'SDLC stage'], [
   ['Class and object diagrams', 'O', 'Y', 'A, D'], ['Component diagrams', 'O', 'Y', 'D'], ['CRC cards', 'S, O', 'N', 'A, D'], ['Deployment diagrams', 'O', 'Y', 'D'], ['ERD', 'S', 'N', 'A, D'],
   ['Activity diagrams', 'O', 'Y', 'A, D'], ['Collaboration diagrams', 'O', 'Y', 'A, D'], ['DFD', 'S', 'N', 'A, D'], ['Decision tables and diagrams', 'S, O', 'N', 'A, D'], ['Sequence diagrams', 'O', 'Y', 'A, D'], ['State transition and state charts', 'O', 'Y', 'D']])}
  <p class="small">S = structured, O = object-oriented; Y = yes, N = no; A = analysis, D = design. The first five rows are static views, the last six dynamic.</p>
  {shots(shot('t14-decision.jpg', 'Slide: decision table for Customer rents a car with four rules', 'Decision table: Customer rents a car.'))}
'''
TERMS[14] = terms([
 ('Activity diagram', 'Control flow from activity to activity, with decisions and guards.'),
 ('Guard condition', 'A condition in brackets on a flow, such as [found] or [more cars].'),
 ('Collaboration (communication) diagram', 'Objects, their links and numbered messages.'),
 ('Sequence diagram', 'Messages in time order down the page, with lifelines and activations.'),
 ('State chart', 'States, transitions, events and activities of one object; only state-changing activities.'),
 ('DFD', 'Data flow among processes, inputs, outputs and stores; for structured systems.'),
 ('Context diagram', 'The highest DFD level: the system and its external agents.'),
 ('Decision table', 'Conditions and actions in rows, rules in columns, Y/N and X marks.'),
])
BOSS[14] = ''.join([
 qa('How does a state chart differ from an activity diagram?', 'A state chart shows only states, transitions, events and the activities that change state. An activity diagram shows all the activities in the process.', 1),
 qa('Collaboration versus sequence diagram: what does each focus on?', 'Collaboration: relationships between objects (links and numbered messages). Sequence: the timing order of messages, with time down the vertical axis.', 2),
 qa('CRS is rewritten in a structured language. Which dynamic notation should model its data flow, and which would you use for an OO version?', 'A DFD for the structured version; a sequence diagram for the object-oriented version (slide 22).', 3),
 qa('Why can a customer not write directly into a data store in a DFD?', 'All flow must begin or end at a process, because data cannot transform without being processed.', 4),
 qa('Read Rule 3 of the CRS decision table.', 'The customer exists (Y) and there is more rental (Y), so the only action is add rental.', 5),
])

# ====================================================================== story, chain, numbers, traps and cards for Topics 7 to 14
STORY = [
 (7, 'Design fundamentals', 'The architecture says what the big parts are, but not how to build them.',
  'Design turns architecture into classes, interfaces, data and components, solved step by step, guided by six techniques starting with abstraction, encapsulation, coupling and cohesion.',
  'Three techniques are left, and the team still needs to split and organise the work.'),
 (8, 'More design principles', 'A big system has to be split up, kept tidy and stored without waste.',
  'Decomposition and modularisation, three-level separation, sufficiency and primitiveness, plus SOLID, KISS, YAGNI and DRY.',
  'A tidy design still has to run across many computers, react to time and users, fail gracefully and keep data.'),
 (9, 'Other design issues', 'Real systems are distributed, concurrent and used by people who make mistakes.',
  'Six issues: concurrency, events, distribution of components, errors and exceptions, interaction, data persistence.',
  'How do we know the resulting design is any good?'),
 (10, 'Quality and evaluation', 'Good design needs a definition of quality and a way to check it.',
  'Quality attributes and models, then reviews, static analysis, simulation and prototyping.',
  'Quality also means the interface feels right to real people.'),
 (11, 'Humanising interfaces', 'Interfaces can be correct but cold, confusing or culturally off.',
  'Three pillars: social cues, culture and care, tied to Nielsen&rsquo;s heuristics.',
  'Feelings are hard to count. What can we actually measure?'),
 (12, 'Design measures', 'You cannot control what you cannot measure.',
  'Size (LOC, function points) and complexity (cyclomatic, extended, OO metrics).',
  'To review, measure and build a design, people need it written down in standard notations.'),
 (13, 'Static notations', 'Others must use, maintain and build from the design.',
  'Models and five static notations: class and object, component, deployment, CRC cards, ERD.',
  'Static views show structure only. How does the system behave?'),
 (14, 'Dynamic notations', 'We need to show flow, timing and state changes.',
  'Activity, collaboration, sequence, state charts, DFD and decision tables.',
  'Back to Topic 1: these are the views an architect documents. The loop closes.'),
]
CHAIN = [
 (7, 'Design fundamentals', 'Design vs architecture, design process, abstraction, encapsulation, coupling and cohesion', 'But three techniques are left &hellip;'),
 (8, 'More design principles', 'Decomposition, separation, SCP, SOLID, KISS, YAGNI, DRY', 'But it must run distributed and fail well &hellip;'),
 (9, 'Other design issues', 'Concurrency, events, components, errors, interaction, persistence', 'But is the design any good? &hellip;'),
 (10, 'Quality and evaluation', 'Quality models, reviews, static analysis, simulation, prototyping', 'But quality is also how it feels to people &hellip;'),
 (11, 'Humanising interfaces', 'Social cues, culture, care, Nielsen heuristics', 'But feelings are hard to measure &hellip;'),
 (12, 'Design measures', 'LOC, function points, cyclomatic complexity', 'But to measure a design, it must be written down &hellip;'),
 (13, 'Static notations', 'Class, object, component, deployment, CRC, ERD', 'But structure does not show behaviour &hellip;'),
 (14, 'Dynamic notations', 'Activity, collaboration, sequence, state chart, DFD, decision table', 'Back to Topic 1&rsquo;s views: the loop closes.'),
]
NUMBERS = [('4', 'design activities: architectural, interface, database, component'), ('4', 'problem-solving steps: set, identify, find, evaluate'),
           ('6', 'design techniques (Moore, 2006)'), ('3', 'levels of separation: interface, problem domain, database'), ('5', 'SOLID principles'),
           ('6', 'other design issues (Topic 9)'), ('2 min / 30 s', 'CRS transaction / payment time limits'), ('4', 'traits of good dialogue (Bennett et al., 2006)'),
           ('3', 'Moore quality categories'), ('6', 'ISO/IEC 9126-1 characteristics'), ('3', 'evaluation groups: reviews, static analysis, simulation and prototyping'),
           ('3', 'humanising pillars: social cues, culture, care'), ('5', 'FP components: EI, EO, EQ, ILF, EIF'), ('14', 'general characteristics for VAF'),
           ('0.65 to 1.35', 'VAF range; VAF = 0.65 + sum / 100'), ('26.25', 'FP of the Contact Details example (25 &times; 1.05)'),
           ('e &minus; n + 2', 'cyclomatic complexity V(G)'), ('Pe + 1', 'extended cyclomatic complexity'), ('&lt; 20 / 20 to 50 / &gt; 50', 'CC: simple / complex / very complex (Pezze and Young)'),
           ('15 &times; 8 cm', 'CRC index card'), ('5 + 6', 'static and dynamic notations')]
TRAPS = [
 'Architectural design is <b>high-level</b> (decomposition); detailed design is <b>low-level</b> (behaviour).',
 'Aim for <b>low coupling and high cohesion</b>, not the other way round.',
 'A <b>derived</b> attribute (age, totalPay) breaks primitiveness: do not store it unless the space-versus-time trade-off says so.',
 '<b>Temporal</b> events are triggered by time; <b>external</b> events by users or other systems. Event handling covers both.',
 'Persistent data is in the database; <b>volatile</b> data is in memory and lost on exit.',
 'Inspection is the <b>most formal</b> review; informal review the least. Run static analysis <b>before</b> the review.',
 'Throw-away prototyping suits users who are <b>not sure</b> what they want; evolutionary suits those who are.',
 'EI, EO, EQ are rated by <b>FUR and DET</b>; ILF and EIF by <b>RET and DET</b>.',
 'FP = UFP &times; VAF, and VAF = 0.65 + (sum of ratings) / <b>100</b>.',
 'CC = e &minus; n <b>+ 2</b>, and CC is the <b>minimum</b> number of test cases.',
 'Composition: parts <b>die with</b> the whole. Aggregation: parts live on.',
 'DFDs are for <b>structured</b> systems; for OO use a sequence diagram. Every DFD flow must touch a <b>process</b>.',
 'A state chart leaves out activities that do not change state; an activity diagram includes them all.',
]
CARDS = [
 ('Four design activities', 'Architectural, interface, database, component selection and design.'),
 ('Four problem-solving steps', 'Set goals and constraints, identify problems, find alternatives, evaluate solutions.'),
 ('Six design techniques (Moore)', 'Abstraction; encapsulation and information hiding; coupling and cohesion; decomposition and modularisation; separation of interface and implementation; sufficiency, completeness and primitiveness.'),
 ('Coupling vs cohesion', 'Coupling: dependence between components (keep low). Cohesion: functional relatedness inside one (keep high).'),
 ('Three levels of separation', 'Interface, problem domain (business logic), database.'),
 ('SOLID', 'Single responsibility, open/closed, Liskov substitution, interface segregation, dependency inversion.'),
 ('KISS, YAGNI, DRY', 'Keep it simple; you ain&rsquo;t gonna need it; don&rsquo;t repeat yourself.'),
 ('Six other design issues', 'Concurrency, control and handling of events, distribution of components, error and exception handling, interaction and presentation, data persistence.'),
 ('Four traits of good dialogue', 'Consistency, appropriate user support, adequate feedback, minimal user input.'),
 ('Moore&rsquo;s three quality categories', 'Observable during execution, not observable during execution, intrinsic to the architecture or design.'),
 ('Three evaluation groups', 'Software design reviews, static analysis, simulation and prototyping.'),
 ('Evolutionary vs throw-away prototype', 'Improve it into the product vs discard it once requirements are captured.'),
 ('Three humanising pillars', 'Social cues, culture, care (accessibility, privacy, safety).'),
 ('Five FP components', 'External input, external output, external inquiry, internal logical file, external interface file.'),
 ('VAF formula', 'VAF = 0.65 + (sum of the 14 ratings) / 100; FP = UFP &times; VAF.'),
 ('Cyclomatic complexity', 'V(G) = e &minus; n + 2; the minimum number of test cases.'),
 ('Five static notations', 'Class and object diagrams, component diagrams, deployment diagrams, CRC cards, ERD.'),
 ('Six dynamic notations', 'Activity, collaboration, sequence, state transition and state chart, DFD, decision tables.'),
 ('Node vs artifact', 'Node: a physical computing resource. Artifact: an executable (compiled) module.'),
 ('DFD levels', 'Context diagram, level 0, level 1 (and further).'),
]
