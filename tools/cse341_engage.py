"""Engagement content for the CSE341 page: quick checks, "You're the engineer" scenarios and mock tests, one set
per topic (Topics 1 to 14). The markup comes from engage_lib.py (shared with CMT322, CST435 and CSE342).

Every quiz and mock answer comes from the lecture material already on the page. The scenarios are my own
practice stories built on those facts, and the page says so."""
import engage_lib as L

KEY = 'storymode-cse341-v1'

# topic -> list of (question, [options], index of the right option, why)
QUIZ = {
    1: [('A structure is ...', ['a picture drawn for stakeholders', 'a set of elements held together by a relation', 'a quality attribute', 'a UML diagram'], 1,
         'A view is the picture; the structure is the elements and relations as they exist.'),
        ('Which category of structure is the main tool for reasoning about modifiability?', ['Module', 'Component-and-connector', 'Allocation', 'Deployment only'], 0,
         'Module structures are static code units: who does what and who may use whom.'),
        ('"Which processor does each element run on?" is answered by ...', ['a module structure', 'a C&amp;C structure', 'an allocation structure', 'no structure'], 2,
         'Allocation maps software onto non-software things such as processors and teams.'),
        ('Architecture, as an abstraction, keeps ...', ['the private details of each element', 'the public side of each element&rsquo;s interface', 'only the code', 'every detail'], 1,
         'Interfaces split an element into public and private details; architecture is about the public side.')],
    2: [('How many views are in the 4+1 model?', ['4', '5', '6', '1'], 1, 'Logical, process, development, physical, plus the use case view.'),
        ('"Limit coupling so a change touches few elements" serves which attribute?', ['Performance', 'Modifiability', 'Security', 'Scalability'], 1, 'That is the slides&rsquo; advice for modifiability.'),
        ('Which view shows hardware and where software is placed?', ['Logical', 'Process', 'Development', 'Physical'], 3, 'The physical view; UML deployment diagrams.'),
        ('Which is NOT one of the three uses of architecture documentation?', ['Education', 'Communication', 'Basis for analysis and construction', 'Marketing'], 3, 'The three uses are education, communication, and analysis and construction.')],
    3: [('A style is made of components, connectors, constraints and ...', ['semantic models', 'test cases', 'user stories', 'metrics'], 0, 'Semantic models let a designer understand the overall properties.'),
        ('Every node has the same capabilities and talks directly to the others. Which style?', ['Client-server', 'Peer-to-peer', 'Layered', 'Main program / subprogram'], 1, 'Peer-to-peer, e.g. BitTorrent.'),
        ('In event-driven architecture, who routes events from producers to consumers?', ['The event broker', 'The consumer', 'The database', 'The client'], 0, 'Kafka, RabbitMQ and AWS Lambda are named as ways to build it.'),
        ('Filters joined by pipes belong to which style?', ['Data flow', 'Event-driven', 'SOA', 'Data-centered'], 0, 'Pipe-and-filter is the data flow style.')],
    4: [('The decomposition style requires ...', ['loops allowed, many parents', 'no loops, one parent per module', 'at least two layers', 'a broker'], 1, 'Is-part-of with no loops and a single parent.'),
        ('"A uses B" means ...', ['A inherits from B', 'A needs a correctly working B', 'A contains B', 'A is in a lower layer'], 1, 'Uses is a form of depends-on.'),
        ('In the layered style, which is forbidden?', ['A layer using the one below', 'Circular use between layers', 'Two layers', 'A sidecar'], 1, 'No circular allowed-to-use; every piece of software in exactly one layer.'),
        ('Why are module views alone not enough?', ['They are static and do not show runtime behaviour', 'They cannot show inheritance', 'They have no notation', 'They are only for managers'], 0, 'So they are mapped to C&amp;C views.')],
    5: [('Logging, access control and transactions are examples of ...', ['crosscutting concerns', 'data entities', 'layers', 'connectors'], 0, 'The aspects style moves them into aspect modules.'),
        ('The relation that binds an aspect to the modules it affects is called ...', ['is-a', 'crosscuts', 'allocated-to', 'attachment'], 1, 'Crosscuts.'),
        ('The elements of the data model style are ...', ['processes', 'data entities', 'teams', 'files'], 1, 'Data entities with attributes, a primary key and access rules.'),
        ('Which two notations does the slide give for the data model?', ['Crow&rsquo;s Foot ERD and UML class diagram', 'DFD and sequence diagram', 'Stack and rings', 'Petri net and CRC'], 0, 'Crow&rsquo;s Foot ERD or a UML class diagram.')],
    6: [('The only relation in a C&amp;C view is ...', ['is-part-of', 'attachment', 'uses', 'crosscuts'], 1, 'Attachment ties component ports to connector roles.'),
        ('Event-based C&amp;C styles interact ...', ['synchronously by calls', 'asynchronously by events', 'through shared files only', 'not at all'], 1, 'Call-return is synchronous; event-based is asynchronous.'),
        ('Which allocation style maps modules to teams?', ['Deployment', 'Install', 'Work assignment', 'Publish-subscribe'], 2, 'Work assignment: the basis for budget and schedule.'),
        ('Copy-migrates-to ...', ['moves the element and deletes it', 'sends a copy and keeps the original', 'installs files', 'assigns a team'], 1, 'Migrates-to moves; copy-migrates-to keeps the original.')],
    7: [('Which design activity searches for reusable components?', ['Architectural design', 'Interface design', 'Database design', 'Component selection and design'], 3, 'It also leaves the details to programmers.'),
        ('Architectural design is ... level and describes ...', ['low; component behaviour', 'high; decomposition into components', 'high; user interfaces', 'low; the network'], 1, 'Detailed (low-level) design describes component behaviour.'),
        ('A good design aims for ...', ['high coupling, low cohesion', 'low coupling, high cohesion', 'high both', 'low both'], 1, 'Minimise interdependencies; group related work.'),
        ('Going down the abstraction hierarchy from Car to SUV is ...', ['generalisation', 'specialisation', 'encapsulation', 'decomposition'], 1, 'Up is generalised, down is specialised.')],
    8: [('Grabby MIS is split into CRS, HRS and AMS. This shows ...', ['decomposition and modularisation', 'information hiding', 'primitiveness', 'Liskov substitution'], 0, 'System, then subsystems, then modules.'),
        ('totalPay in Payment breaks which idea?', ['Sufficiency', 'Primitiveness', 'Cohesion', 'DRY'], 1, 'It can be derived from rentRate and the rental dates.'),
        ('"Closed to modification, open to extension" is ...', ['single responsibility', 'open/closed', 'interface segregation', 'KISS'], 1, 'Keeps tested code intact while adding features.'),
        ('The three levels of separation are interface, problem domain and ...', ['network', 'database', 'testing', 'security'], 1, 'Interface, problem domain (business logic), database (physical).')],
    9: [('Which is NOT a benefit of distributed systems on the slides?', ['Resource sharing', 'Concurrency', 'Fault tolerance', 'No network latency'], 3, 'Latency is one of the network issues, not a benefit.'),
        ('In CRS, :Customer is ...', ['a passive object', 'an active object that starts the control thread', 'a data store', 'a broker'], 1, ':Rental and :Payment are passive.'),
        ('The system checks today&rsquo;s date and frees a car. This is ...', ['an external event', 'a temporal event', 'an exception', 'volatile data'], 1, 'Time-triggered.'),
        ('Rental days computed from startDate and endDate and not stored are ...', ['persistent data', 'volatile data', 'a component', 'a callback'], 1, 'Kept in memory and erased when the system exits.')],
    10: [('Which review is the most formal?', ['Walkthrough', 'Informal review', 'Inspection', 'Technical review'], 2, 'Checklists, moderator, metrics; aimed at finding defects.'),
         ('A compiler checking syntax is an example of ...', ['simulation', 'static analysis', 'a walkthrough', 'prototyping'], 1, 'It does not execute the test object.'),
         ('Which Moore category holds traceability, consistency and completeness?', ['Observable during execution', 'Not observable during execution', 'Intrinsic to the architecture or design', 'None'], 2, 'Built into the design.'),
         ('Users are not sure what they want. Which prototyping?', ['Evolutionary', 'Throw-away', 'Simulation', 'None'], 1, 'Discard it once requirements are captured.')],
    11: [('Which is NOT one of the three humanising pillars?', ['Social cues', 'Culture', 'Care', 'Speed'], 3, 'Social cues, culture and care.'),
         ('CASA stands for ...', ['Computers as Social Actors', 'Culture and Social Awareness', 'Care, Accessibility, Safety, Access', 'Conversational AI Social Agent'], 0, 'People apply social rules to computers.'),
         ('GrabFood&rsquo;s live delivery updates are the slides&rsquo; example of ...', ['anthropomorphic design', 'empathy and feedback', 'emotional design', 'minimalism'], 1, 'Real-time updates and ways to get help.'),
         ('Care in design is accessibility, privacy and ...', ['speed', 'safety', 'colour', 'profit'], 1, 'Are users protected from harm?')],
    12: [('V(G) for 7 edges and 6 nodes is ...', ['1', '3', '13', '15'], 1, '7 &minus; 6 + 2 = 3.'),
         ('Which FP component is the Contact table in the slide example?', ['EI', 'EQ', 'ILF', 'EIF'], 2, 'An internal logical file.'),
         ('VAF ranges from ...', ['0 to 1', '0.65 to 1.35', '1 to 14', '0 to 5'], 1, 'Based on 14 characteristics rated 0 to 5.'),
         ('CC tells you the ... number of test cases.', ['maximum', 'minimum', 'average', 'exact LOC'], 1, 'The number of test cases equals the CC of the unit, at least.')],
    13: [('Visibility symbol # means ...', ['public', 'private', 'protected', 'package'], 2, 'Protected: special scope for inheritance.'),
         ('Parts are destroyed when the whole is destroyed. Which relationship?', ['Association', 'Aggregation', 'Composition', 'Dependency'], 2, 'Objects live and die with the whole.'),
         ('A node in a deployment diagram is ...', ['an executable module', 'a physical computing resource', 'a class', 'a database table'], 1, 'An artifact is the executable module.'),
         ('CRC stands for ...', ['Class, Responsibility, Collaborator', 'Component, Relation, Connector', 'Create, Read, Change', 'Class, Role, Constraint'], 0, 'An index-card brainstorming tool.')],
    14: [('Which diagram focuses on the timing order of messages?', ['Collaboration', 'Sequence', 'Activity', 'DFD'], 1, 'Time runs down the vertical axis.'),
         ('DFDs suit systems built with ...', ['object-oriented languages', 'structured languages', 'only UML 2.0', 'any language equally'], 1, 'For OO, a sequence diagram suits better.'),
         ('In a decision table, rules go in the ...', ['rows', 'columns', 'cells marked Y', 'title'], 1, 'Conditions and actions in rows, rules in columns.'),
         ('Which activities does a state chart leave out?', ['Ones that change state', 'Ones that do not change state', 'The initial state', 'Guard conditions'], 1, 'That is the difference from an activity diagram.')],
}

# topic -> (setup, [(prompt, [(choice, is_best, feedback)])], ending)
SCEN = {
    1: ('A start-up asks you to explain their delivery app&rsquo;s architecture to a new investor, a tester and the operations team.',
        [('The investor wants one diagram that shows "everything". Your reply?', [
            ('There is no single picture; I will show the views that answer each person&rsquo;s questions', True, 'Architects design structures and document views; each view suits a purpose.'),
            ('Print the whole codebase', False, 'Architecture is an abstraction: public details only.')]),
         ('Operations asks which server each service runs on. Which structure do you use?', [
            ('Allocation (deployment)', True, 'Allocation maps software to hardware.'),
            ('Module', False, 'Modules are static code units.'),
            ('C&amp;C', False, 'C&amp;C shows runtime interaction, not where it is placed.')]),
         ('The tester asks which parts can run in parallel. Which structure?', [
            ('Component-and-connector', True, 'A C&amp;C question from the slide list.'),
            ('Work assignment', False, 'That is about teams.')])],
        'Each reader gets the right view. Next: why architecture matters and how to document it (Topic 2).'),
    2: ('You are documenting the architecture of a university library system.',
        [('A new team member joins tomorrow. Which use of documentation helps first?', [
            ('Education: introduce people to the system', True, 'The first of the three uses.'),
            ('Analysis and construction', False, 'That is for implementers and evaluators.')]),
         ('Managers ask which servers host the catalogue. Which 4+1 view?', [
            ('Physical', True, 'Hardware and how software is spread across it.'),
            ('Logical', False, 'Classes and objects of the domain.')]),
         ('Someone suggests keeping all five views up to date forever, whatever the cost. Your answer?', [
            ('Not all views are needed; keeping many views in step costs effort', True, 'The slides&rsquo; own summary.'),
            ('Yes, always draw every view', False, 'The slides say not all views are needed.')])],
        'The docs are useful and lean. Next: reusable shapes for systems (Topic 3).'),
    3: ('You are choosing a style for a campus food-ordering platform with phones, kitchen screens and a payment service.',
        [('Orders should flow to the kitchen as they happen, without the app calling the kitchen directly. Which style?', [
            ('Event-driven, with an event broker', True, 'Producers and consumers are decoupled through the broker.'),
            ('Main program / subprogram', False, 'A control hierarchy, not decoupled events.')]),
         ('Orders, inventory and payments should be separate services you can update independently. Which style?', [
            ('Service oriented (or microservice)', True, 'Each service does one task and can be updated alone.'),
            ('Peer-to-peer', False, 'P2P nodes all have the same role.')]),
         ('The admin web app should separate presentation, business logic and data access. Which style?', [
            ('Layered', True, 'Each layer has one responsibility.'),
            ('Pipe-and-filter', False, 'That transforms data through filters.')])],
        'The platform has its styles. Next: the detail of module views (Topic 4).'),
    4: ('You are drawing module views for a hospital records system.',
        [('A colleague draws one module inside two different parents. Which rule is broken?', [
            ('Decomposition: a module has only one parent', True, 'Also no loops.'),
            ('Layered: at least two layers', False, 'Unrelated to parents.')]),
         ('You want to plan which features to ship first. Which style helps?', [
            ('Uses', True, 'Plan increments and subsets; long chains hurt incremental delivery.'),
            ('Generalization', False, 'That is about inheritance.')]),
         ('The data layer starts calling the UI layer. Problem?', [
            ('Yes: no circular use; a lower layer cannot use one above', True, 'Layered style constraint.'),
            ('No, layers may use each other freely', False, 'Allowed-to-use goes one direction.')])],
        'The module views are clean. Next: crosscutting code and data (Topic 5).'),
    5: ('Your banking modules (Account, Customer, ATM) each contain copies of logging and access-control code.',
        [('How do you tidy this up?', [
            ('Move logging and access control into aspect modules that crosscut the others', True, 'The aspects style.'),
            ('Copy the code into more modules', False, 'That spreads the concern further.')]),
         ('You now describe the stored data: accounts, customers, transactions. Which style?', [
            ('Data model', True, 'Data entities with attributes, keys and relations.'),
            ('Uses', False, 'That is about module dependencies.')]),
         ('Which notation fits?', [
            ('Crow&rsquo;s Foot ERD or a UML class diagram', True, 'Both are on the slides.'),
            ('A deployment diagram', False, 'That shows hardware.')])],
        'Code and data are modelled. Next: what happens at runtime and where it lives (Topic 6).'),
    6: ('You are documenting a news site where writers publish and readers get alerts.',
        [('Readers should get alerts without writers knowing who they are. Which C&amp;C style?', [
            ('Publish-subscribe through an event distributor', True, 'Producers and consumers stay isolated.'),
            ('Client-server request/reply', False, 'That ties the client to a known server.')]),
         ('Ops ask where log and configuration files sit. Which allocation style?', [
            ('Install', True, 'Components to files and folders.'),
            ('Work assignment', False, 'That is about teams.')]),
         ('A service must move to a new server while the old one keeps running a copy. Which relation?', [
            ('Copy-migrates-to', True, 'Sends a copy, keeps the original.'),
            ('Migrates-to', False, 'That moves it.')])],
        'Runtime and allocation are documented. Next: designing the inside of each part (Topic 7).'),
    7: ('You lead the design of i-learn, the personalised learning system from the slides.',
        [('Where do you start?', [
            ('Set the goals and constraints (budget, 10,000+ students, privacy)', True, 'Step 1 of design as problem solving.'),
            ('Write the chatbot code', False, 'Coding comes after design.')]),
         ('Your Student class exposes every field publicly. Which technique fixes this?', [
            ('Encapsulation and information hiding', True, 'Release only selected details to limit the effect of changes.'),
            ('Decomposition', False, 'That splits the system into parts.')]),
         ('One class downloads, parses and saves data. What is wrong?', [
            ('Low cohesion: unrelated jobs in one class', True, 'Like DownloadAndStore on the slides.'),
            ('High cohesion', False, 'It is the opposite.')])],
        'The design is taking shape. Next: three more techniques and the SOLID family (Topic 8).'),
    8: ('You are designing USM Campus Online for three programmers.',
        [('How do you share the work?', [
            ('Decompose into packages and give one to each programmer, then integrate', True, 'Like Client, Transaction and Vehicle in CRS.'),
            ('All three edit every class', False, 'Modules can be assigned among team members.')]),
         ('Someone wants to store age in Profile even though IC number is stored. Which principle warns against it?', [
            ('Primitiveness: age can be derived', True, 'No attribute that can be derived from others.'),
            ('Open/closed', False, 'That is about extension.')]),
         ('A teammate builds a CSV export nobody asked for "in case". Which principle?', [
            ('YAGNI', True, 'Do not implement until it is needed.'),
            ('DRY', False, 'DRY is about repeating code.')])],
        'The design is tidy. Next: running it across many computers (Topic 9).'),
    9: ('X-Rent opens branches in Kuala Lumpur and Johor and asks you to design the online rental flow.',
        [('How do Johor clients reach the servers?', [
            ('Through an object request broker as middleware', True, 'Client, broker and servers at different locations.'),
            ('Copy the database to every PC', False, 'Not the slide design.')]),
         ('A customer takes 45 seconds to pay. What should happen?', [
            ('Payment is not invoked; Rental is terminated with a callback', True, 'Payment must be within 30 seconds.'),
            ('Wait forever', False, 'The car would be held from other customers.')]),
         ('A user types letters into the custID field. How do you respond?', [
            ('Handle the exception with a clear, concise message and the next action', True, 'Violation of constraints alerted to the user.'),
            ('Show a cryptic code', False, 'The slide exercise marks this false.')])],
        'The flow is robust. Next: checking the design&rsquo;s quality (Topic 10).'),
    10: ('You are the quality lead for X-Rent&rsquo;s new CRS website.',
         [('You want to find as many defects as possible in the design document. Which review?', [
             ('Inspection', True, 'Main purpose: find defects; most formal.'),
             ('Informal review', False, 'Cheap but least formal.')]),
          ('Before the review, what do you run?', [
             ('Static analysis, so there is less to review', True, 'Static analysis then review.'),
             ('Nothing', False, 'The slides say run it first.')]),
          ('Users cannot describe the booking screen they want. What do you build?', [
             ('A throw-away prototype', True, 'Capture requirements, then discard it.'),
             ('A flight-style simulation', False, 'Simulation suits critical systems.')])],
         'Quality is checked. Next: does it feel human (Topic 11)?'),
    11: ('You are redesigning a campus app&rsquo;s feedback form for Malaysian students.',
         [('Students rarely criticise lecturers openly. What helps?', [
             ('An anonymous option, as with Mentimeter', True, 'Hofstede: respect for hierarchy.'),
             ('Require full names', False, 'That makes participation more intimidating.')]),
          ('A submission fails. Which microcopy is best?', [
             ('Say what went wrong and how to fix it, with a retry button', True, 'Repair paths: user control and freedom.'),
             ('"Error 500"', False, 'Not caring or clear.')]),
          ('Which pillar covers screen-reader support?', [
             ('Care (accessibility)', True, 'Can everyone use it?'),
             ('Culture', False, 'Culture is about expectations and context.')])],
         'The form feels human. Next: measuring the design (Topic 12).'),
    12: ('Your manager wants a size and cost estimate for a form before any code exists.',
         [('LOC or function points?', [
             ('Function points: they work from the design', True, 'LOC is exact only after coding.'),
             ('LOC', False, 'You cannot count code that does not exist.')]),
          ('UFP is 25 and the 14 ratings total 40. What is FP?', [
             ('26.25', True, 'VAF = 0.65 + 0.40 = 1.05; 25 &times; 1.05.'),
             ('25.40', False, 'Multiply by VAF, do not add.'),
             ('65', False, 'VAF is 0.65 + sum / 100.')]),
          ('A method&rsquo;s flow graph has 10 edges and 8 nodes. How many test cases at least?', [
             ('4', True, '10 &minus; 8 + 2 = 4 (my own practice numbers).'),
             ('2', False, 'Remember the + 2.')])],
         'Measured. Next: writing the design down in standard notations (Topic 13).'),
    13: ('You are documenting the structure of the car rental system.',
         [('The team needs to agree on class responsibilities in a workshop. What do you hand out?', [
             ('CRC cards', True, 'A brainstorming tool for classes, responsibilities, collaborators.'),
             ('A DFD', False, 'That is dynamic and for structured systems.')]),
          ('A Rental cannot exist without its Customer record in your model. Relationship?', [
             ('Composition', True, 'The part lives and dies with the whole.'),
             ('Aggregation', False, 'Aggregated parts can exist independently.')]),
          ('Ops want to see which server hosts which executable. Diagram?', [
             ('Deployment diagram', True, 'Nodes and artifacts.'),
             ('Class diagram', False, 'Classes, not hardware.')])],
         'The structure is documented. Next: behaviour (Topic 14).'),
    14: ('You now document the behaviour of "Customer rents a car".',
         [('You want to show checks and loops (found or not, more cars). Which diagram?', [
             ('Activity diagram', True, 'Good at conditions and loops.'),
             ('Deployment diagram', False, 'Static.')]),
          ('You need the exact order of messages between Rental, Customer, Car and Payment. Which?', [
             ('Sequence diagram', True, 'Time runs down the page.'),
             ('State chart', False, 'That is one object&rsquo;s states.')]),
          ('The business rules have many condition combinations. What summarises them best?', [
             ('A decision table', True, 'Conditions and actions in rows, rules in columns.'),
             ('A context diagram', False, 'That is the top DFD level.')])],
         'Behaviour is documented. The loop closes: these are the views Topic 1 said an architect must document.'),
}

# topic -> list of (question, [options], index of the right option, why)
MOCK = {
    1: [('Which is one of the four ideas in the definition of architecture?', ['Only good systems have one', 'Every system has one', 'It includes private details', 'It is the code'], 1, 'Every system has an architecture, good or bad.'),
        ('A view is ...', ['the elements as they exist', 'a representation of a structure', 'a component', 'a connector'], 1, 'Architects document views.'),
        ('Ports attach to connector ...', ['roles', 'layers', 'modules', 'teams'], 0, 'Components have ports; ports attach to roles.'),
        ('The skeleton, blood vessels and X-ray analogy shows ...', ['one view is enough', 'many related views describe one system', 'only module views matter', 'hardware matters most'], 1, 'Different views, one body.'),
        ('Which structure answers "Which team builds it?"', ['Module', 'C&amp;C', 'Allocation (work assignment)', 'None'], 2, 'Work assignment is an allocation structure.'),
        ('Step 3 of the building analogy for software is ...', ['requirements are specified', 'detailed algorithms are developed', 'the system is deployed', 'code is written'], 1, 'Blueprints correspond to detailed algorithms.')],
    2: [('How many reasons does the slide list for why architecture is important?', ['3', '4', '7', '9'], 2, 'Seven reasons.'),
        ('Scalability means the architecture should ...', ['avoid hard-coding resource limits', 'encrypt data', 'limit coupling', 'reduce latency'], 0, 'Do not hard-code assumptions or limits.'),
        ('Who proposed the 4+1 model, and when?', ['Kruchten, 1995', 'Hofmeister, 2000', 'McCabe, 1976', 'Albrecht, 1981'], 0, 'Philippe Kruchten of IBM.'),
        ('Hofmeister, Nord and Soni add which view?', ['Physical', 'Conceptual', 'Process', 'Data'], 1, 'Named but not described.'),
        ('The process view shows ...', ['classes and objects', 'interacting runtime processes and concurrency', 'packages', 'hardware'], 1, 'Control and data flow charts.'),
        ('The +1 view ...', ['shows hardware', 'ties the other four together', 'is optional code', 'is the database'], 1, 'Use cases tie the views together.')],
    3: [('Data-centered style promotes ...', ['integrability', 'portability only', 'latency', 'redundancy'], 0, 'Components can change and clients be added without affecting others.'),
        ('Which style does the slide tag as a module style?', ['SOA', 'Data-centered', 'Layered', 'Peer-to-peer'], 2, 'Data-centered and SOA are C&amp;C.'),
        ('How many general styles are in this lecture?', ['4', '6', '9', '12'], 2, 'Nine.'),
        ('The ERP example has how many layers?', ['3', '4', '5', '7'], 2, 'User interaction, functionality, business rules, application core, database.'),
        ('A main program calling components in a control hierarchy is ...', ['main program / subprogram', 'microservice', 'EDA', 'P2P'], 0, 'The classic structure.'),
        ('Microservices talk through ...', ['shared memory', 'APIs', 'a pipe', 'a layer'], 1, 'Independent services that talk through APIs.')],
    4: [('Which relation belongs to the generalization style?', ['Is-part-of', 'Is-a', 'Uses', 'Allowed-to-use'], 1, 'Inheritance is a special case.'),
        ('A layered style needs at least ...', ['one layer', 'two layers', 'three layers', 'five layers'], 1, 'At least two.'),
        ('A dependency structure matrix shows ...', ['dependencies between modules', 'hardware', 'events', 'tests'], 0, 'A square matrix of dependencies.'),
        ('Which notation draws the innermost circle as the lowest layer?', ['Stack', 'Rings', 'Sidecar', 'Segmented'], 1, 'Rings.'),
        ('A subsystem is ...', ['a single class', 'an aggregated module that can run independently', 'a layer', 'a connector'], 1, 'Functionally cohesive and deployable in increments.'),
        ('The uses style is good for ...', ['planning increments and testing', 'drawing hardware', 'event routing', 'data models'], 0, 'Plan subsets and debug.')],
    5: [('An aspect that crosscuts itself can ...', ['recurse forever', 'improve speed', 'become a layer', 'be deleted'], 0, 'The slides warn about infinite recursion.'),
        ('Aspects come from ...', ['aspect-oriented programming', 'DFDs', 'layered style', 'Crow&rsquo;s Foot'], 0, 'AOP complements OOP.'),
        ('Data model relations include ...', ['one-to-many and generalization', 'allocated-to', 'attachment', 'migrates-to'], 0, 'Plus one-to-one, many-to-many and aggregation.'),
        ('A data entity has a name, attributes and ...', ['a port', 'a primary key', 'a layer', 'a broker'], 1, 'And access rules.'),
        ('Aspects are shown in UML as ...', ['stereotyped classes', 'nodes', 'artifacts', 'lifelines'], 0, 'Stereotyped UML classes.'),
        ('After Topic 5, all six module styles share which limit?', ['They are static', 'They need hardware', 'They are runtime', 'They have no notation'], 0, 'None shows runtime behaviour.')],
    6: [('Which category includes pipe-and-filter?', ['Call-return', 'Data flow', 'Event-based', 'Repository'], 1, 'With batch sequential.'),
        ('SOA appears under which C&amp;C categories?', ['Call-return and event-based', 'Data flow only', 'Repository only', 'None'], 0, 'Depends on the connector type.'),
        ('Blackboard is a ... style.', ['repository', 'data flow', 'call-return', 'allocation'], 0, 'Shared data and blackboard.'),
        ('The install style maps components to ...', ['processors', 'files and folders', 'teams', 'events'], 1, 'Folders form a tree.'),
        ('In publish-subscribe, components talk ...', ['directly', 'through an event distributor', 'through a pipe', 'by shared files'], 1, 'They do not talk directly.'),
        ('Deployment style elements are usually ...', ['processes from C&amp;C views', 'modules', 'teams', 'aspects'], 0, 'Mapped onto hardware.')],
    7: [('A software design describes structure, data models, interfaces and sometimes ...', ['algorithms', 'salaries', 'marketing', 'hardware prices'], 0, 'Algorithms are used sometimes.'),
        ('i-learn must handle how many concurrent students?', ['1,000', '10,000+', '100', '1 million'], 1, '10,000+ students concurrently.'),
        ('Which item belongs to system architectural design?', ['Network interfaces', 'Attributes and operations', 'User interface prototype', 'Verification'], 0, 'Platform, language, database, COTS, utility classes, network interfaces.'),
        ('Moore&rsquo;s six techniques suit which approach?', ['Object-oriented', 'Assembly', 'Hardware design', 'Waterfall only'], 0, 'Designing software using an OO approach.'),
        ('Customer calling Rental across packages creates ...', ['cohesion', 'coupling', 'abstraction', 'primitiveness'], 1, 'The cross-package call is coupling.'),
        ('Abstract nouns ...', ['exist physically', 'exist conceptually', 'are always classes', 'are attributes'], 1, 'Concrete nouns exist physically.')],
    8: [('carType holding the full car description may make which class unnecessary?', ['Car', 'SuvCar', 'Rental', 'Payment'], 1, 'Sufficiency.'),
        ('Objects of a subclass can replace objects of the superclass. Which principle?', ['SRP', 'OCP', 'LSP', 'DIP'], 2, 'Liskov substitution.'),
        ('Separation of interface and implementation reduces ...', ['ripple effects', 'cohesion', 'modules', 'users'], 0, 'Changes in one level do not ripple.'),
        ('When should a system be decomposed?', ['When it is still small', 'After release', 'Never', 'Only in testing'], 0, 'Decompose and modularise while small.'),
        ('DRY says ...', ['code should occur only once', 'keep it simple', 'do not build early', 'one reason to change'], 0, 'Write reusable code.'),
        ('Interface segregation says ...', ['one big interface is best', 'depend on the smallest possible interface', 'interfaces are optional', 'no interfaces'], 1, 'Large interfaces force unneeded methods.')],
    9: [('The fork node in an activity diagram shows ...', ['an error', 'concurrent flows', 'a decision', 'the end'], 1, 'The thick bar.'),
        ('The CRS transaction must finish within ...', ['30 seconds', '2 minutes', '5 minutes', '1 hour'], 1, 'Payment within 30 seconds.'),
        ('Which class gets a state machine diagram in CRS?', ['Customer', 'Rental', 'Payment', 'None'], 1, 'Only classes with important state changes.'),
        ('A multi-processor environment suits ...', ['real-time systems such as flight radar', 'word processors', 'static websites', 'spreadsheets'], 0, 'Cannot miss time constraints.'),
        ('Which is a trait of good dialogue?', ['Maximal user input', 'Consistency', 'Cryptic errors', 'Random layouts'], 1, 'Plus support, feedback and minimal input.'),
        ('Deriving age from the IC number every time saves ...', ['running time', 'database space', 'nothing', 'network bandwidth'], 1, 'At the cost of running time.')],
    10: [('Which quality model has six characteristics?', ['McCall', 'Boehm', 'ISO/IEC 9126-1', 'Moore'], 2, 'Functionality, reliability, usability, efficiency, maintainability, portability.'),
         ('A walkthrough&rsquo;s main purpose is ...', ['learning and understanding', 'metrics', 'legal audit', 'deployment'], 0, 'Also finding defects.'),
         ('Peer review in eXtreme Programming is a kind of ...', ['inspection', 'informal review', 'simulation', 'static analysis'], 1, 'Informal review.'),
         ('Which tool is security-focused (SAST)?', ['Pylint', 'ESLint', 'Snyk Code', 'Figma'], 2, 'Checkmarx and Snyk Code.'),
         ('Simulation focuses on ...', ['user interaction', 'system behaviour and performance', 'colour schemes', 'look and feel'], 1, 'Prototyping focuses on interaction.'),
         ('The first stage of Pressman&rsquo;s prototyping model is ...', ['communication', 'build prototype', 'deploy', 'quick plan'], 0, 'Then quick plan and design, build, deploy and feedback.')],
    11: [('Which app is the slides&rsquo; example of anthropomorphic design?', ['Maybank', 'AirAsia Ask Bo', 'ZUS Coffee', 'Shopee'], 1, 'A chatbot named after an executive.'),
         ('Timing and pacing supports which Nielsen principle?', ['Visibility of system status', 'Error prevention', 'Help and documentation', 'Aesthetic design'], 0, 'As does acknowledgement.'),
         ('Malaysia leans towards ... communication (Hall).', ['low-context', 'high-context', 'no-context', 'written-only'], 1, 'Meaning through tone and implicit cues.'),
         ('LinkedIn is the slides&rsquo; example of ...', ['high-context design', 'low-context design', 'maximalism', 'emotional design'], 1, 'Explicit instructions and step-by-step onboarding.'),
         ('Which is NOT a reason to humanise?', ['Retention', 'Clarity', 'Inclusion', 'Lower hardware cost'], 3, 'Retention, trust and safety, clarity, inclusion.'),
         ('Repair paths support ...', ['user control and freedom', 'consistency', 'recognition over recall', 'minimalism'], 0, 'Recovering when things go wrong.')],
    12: [('Who proposed function points?', ['McCabe', 'Albrecht', 'Myers', 'DeMarco'], 1, 'Albrecht, 1981, IBM.'),
         ('ILF and EIF are rated using ...', ['FUR and DET', 'RET and DET', 'RET and FUR', 'LOC'], 1, 'EI, EO, EQ use FUR and DET.'),
         ('EO rated Average is worth ...', ['3', '4', '5', '7'], 2, 'EO: 4, 5, 7.'),
         ('ECC formula?', ['e &minus; n + 2', 'Pe + 1', 'UFP &times; VAF', '0.65 + sum / 100'], 1, 'Myers 1977.'),
         ('CC between 20 and 50 (Pezze and Young) is ...', ['simple', 'complex', 'very complex', 'untestable'], 1, 'Over 50 is very complex.'),
         ('LCOM measures ...', ['lack of cohesion in methods', 'lines of code', 'depth of inheritance', 'coupling'], 0, 'Methods with disjoint sets of instance variables.')],
    13: [('A model is ...', ['the real system', 'an abstract representation of a reality', 'always mathematical', 'only text'], 1, 'Existing or to be created.'),
         ('Which is the most expressive: UML class model or package diagram?', ['Class model', 'Package diagram', 'Same', 'Neither'], 0, 'Package diagrams have a loose interpretation.'),
         ('Object diagrams act as ... for the class diagram.', ['test cases', 'code', 'hardware', 'metrics'], 0, 'Verify accuracy and completeness.'),
         ('The «manifest» dependency goes from ...', ['component to artifact', 'artifact to component', 'node to node', 'class to class'], 1, 'Dashed line, open arrow from artifact.'),
         ('A CRC card is how big?', ['A4', '15 cm by 8 cm', '10 cm by 10 cm', 'Any size'], 1, 'An index card.'),
         ('ERD is dedicated to ...', ['object-oriented design', 'structured design', 'hardware', 'networks'], 1, 'UML class diagrams play that role in OO.')],
    14: [('Collaboration diagrams are also called ...', ['communication diagrams', 'activity diagrams', 'DFDs', 'state charts'], 0, 'They show links and messages.'),
         ('In analysis, a sequence diagram shows ...', ['all objects', 'messages between actors and the system only', 'hardware', 'data stores'], 1, 'In design, all objects in the scenario.'),
         ('The highest DFD level is ...', ['level 0', 'level 1', 'context diagram', 'process 4.3'], 2, 'System and external agents.'),
         ('Which DFD flow is allowed?', ['Entity to entity', 'Entity to data store', 'Entity to process', 'Data store to data store'], 2, 'Every flow begins or ends at a process.'),
         ('In the CRS decision table, Rule 4 (customer does not exist, no more rental) leads to ...', ['add rental', 'add new customer', 'no action', 'both'], 1, 'Only add new customer.'),
         ('Which dynamic notation is used only in design (D) per the summary?', ['Activity', 'Sequence', 'State transition and state charts', 'DFD'], 2, 'All the others are A, D.')],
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
