"""Engagement content for the CMT322 page: quick-check quizzes, "You're the engineer" scenarios
and the progress tracker markup. Used by build_notes.py. The behaviour is in engage.js, the look in engage.css.

Every quiz fact comes from the lecture slides already on the page. The scenarios are my own practice
stories built on those facts, and the page says so."""
import html, random
E = html.escape


def shuffled(opts, ans, seed):
    """Shuffle options the same way on every build, so the right answer is not always in one spot."""
    order = list(range(len(opts)))
    random.Random(seed).shuffle(order)
    return [opts[i] for i in order], order.index(ans)

# week key -> list of (question, [options], index of the right option, why)
QUIZ = {
    1: [('Cutter (2000): what share of web projects failed to meet their business objectives?', ['53%', '63%', '79%', '84%'], 3,
         '84%. The others: 79% schedule delays, 63% budget overrun, 53% lacked functionality.'),
        ('Which is NOT one of the four Web Engineering solutions?', ['Clearly defined goals and objectives', 'Careful planning', 'Fast, intuition-driven decisions', 'Iterative and continuous auditing'], 2,
         'Intuition and urgency are the habits Web Engineering replaces, not one of its solutions.'),
        ('Online banking belongs to which category of web application?', ['Document-centric', 'Interactive', 'Transactional', 'Collaborative'], 2,
         'Transactional: online banking, shopping and booking.')],
    2: [('"Did we specify the RIGHT thing?" is which check?', ['Verification', 'Validation', 'Elucidation', 'Documentation'], 1,
         'Validation = the right thing. Verification = specified correctly.'),
        ('What is the order of the four Requirements Engineering activities?', ['Documentation, Elucidation, Management, Validation', 'Elucidation, Documentation, Validation and Verification, Management', 'Elucidation, Validation, Documentation, Management', 'Management, Elucidation, Documentation, Validation'], 1,
         'Elicit and negotiate first, write it down, check it, then manage the changes.'),
        ('How many parts does the IEEE 610.12 definition of a requirement have?', ['2', '3', '4', '5'], 1,
         'Three: solves a user\'s problem, meets a formal agreement, and a documented representation of both.')],
    3: [('Probability 4, Impact 5. What is the score and level?', ['9, Medium', '16, High', '20, Critical', '25, Critical'], 2,
         '4 x 5 = 20, which falls in 17 to 25: Critical. Respond immediately and escalate.'),
        ('Buying insurance against a server failure is which response strategy?', ['Avoid', 'Mitigate', 'Transfer', 'Accept'], 2,
         'Transfer = share the risk with someone else, such as an insurer or a vendor.'),
        ('"Users keep changing what they want" is which type of risk?', ['Operational or Management', 'Technical', 'Project Scope'], 2,
         'Project Scope: requirements or deliverables unclear or constantly changing.')],
    4: [('Which diagram shows objects interacting over time in one scenario?', ['Use case diagram', 'Class diagram', 'Sequence diagram', 'User diagram'], 2,
         'Sequence diagram: one scenario, step by step.'),
        ('When a class diagram becomes a database, attributes become ...', ['tables', 'columns', 'primary and foreign keys', 'actors'], 1,
         'Classes become tables, attributes become columns, relationships become keys.'),
        ('U-C-I-F-?: what is the fifth thing to model?', ['Code', 'Configuration', 'Customers', 'Colours'], 1,
         'Users, Content, Interaction, Functionality, Configuration.')],
    5: [('"The same controls, icons and colours on every page" is which principle?', ['Identity', 'Consistency', 'Robustness', 'Navigability'], 1,
         'Consistency: same look, templates and navigation behaviour everywhere.'),
        ('The Efficiency principle optimises whose work?', ['The developer\'s', 'The server\'s', 'The user\'s', 'The web engineer\'s'], 2,
         'The user\'s efficiency. A classic exam trap.'),
        ('How many steps does the interface design workflow have?', ['3', '5', '7', '13'], 2,
         'Seven steps, from reviewing the analysis model to writing the interaction procedure. 13 is the number of principles.')],
    9: [('Which TCP/IP layer generates the logical (IP) address?', ['Application', 'Transport', 'Internet', 'Network Access'], 2,
         'Internet layer = logical address. Transport = port, Network Access = physical.'),
        ('Which port does HTTPS use?', ['21', '80', '443', '8080'], 2,
         'HTTPS uses 443. Plain HTTP uses 80.'),
        ('Voice chat in an online game should use ...', ['TCP: it resends lost packets', 'UDP: low overhead, no waiting for resends'], 1,
         'UDP. Real-time traffic (gaming, VoIP, streaming) values speed over perfect delivery.'),
        ('Which one is NOT a markup or programming language?', ['HTML', 'DHTML', 'XHTML', 'XML'], 1,
         'DHTML is just a name for HTML + CSS + DOM + JavaScript used together.')],
    10: [('In MVC, which part receives the request and picks the model and the view?', ['Model', 'View', 'Controller', 'Router'], 2,
          'The Controller is the bridge between Model and View.'),
         ('<code>/user/{id}</code> matching <code>/user/123</code> is an example of ...', ['Middleware', 'Dynamic routing', 'URL rewriting', 'A session object'], 1,
          'Dynamic routing: a placeholder in the route. Do not mix it up with URL rewriting, which is a session technique.'),
         ('In the request flow, what runs first on the server?', ['Controller', 'View', 'Middleware', 'Model'], 2,
          'Middleware runs before the router and the controller: authentication, logging, validation.'),
         ('Why does a web app need session management at all?', ['HTTP is connection-oriented and stateful', 'HTTP is connectionless and stateless', 'HTTP is encrypted', 'HTTP is too slow'], 1,
          'HTTP keeps no connection and no memory, so the server forgets the user after each request.'),
         ('An opaque token ...', ['carries signed user information', 'is a random string with no user information', 'can only live in the URL', 'is another name for a cookie'], 1,
          'Opaque tokens carry nothing identifiable, so the resource server cannot decide access from the token alone. A JWT does carry information.')],
}

# week key -> (setup, [(prompt, [(choice, is_best, feedback)])], ending)
SCEN = {
    1: ('A friend\'s startup wants a food-ordering site in two weeks. "Just build it," they say.',
        [('What do you push for first?', [
            ('Start coding the homepage today', False, 'That is informality and urgency, the habits behind Cutter\'s failures (79% late, 63% over budget).'),
            ('Agree clear goals, then plan the work in phases', True, 'Yes: clearly defined goals plus systematic, phased development.'),
            ('Make it look amazing first', False, 'That is "art". It looks good, but features go missing (53% lacked functionality).')]),
         ('Halfway through, the owner asks for changes.', [
            ('Ignore them until launch', False, 'Problems pile up unseen. Web Engineering asks for iterative, continuous auditing.'),
            ('Review and adjust in the next phase', True, 'Right: iterative and continuous auditing keeps the project on track.')])],
        'You kept the discipline. Next problem: you still have to find out exactly what to build (Week 2).'),
    2: ('Your club wants an event-booking app.',
        [('Who do you gather requirements from?', [
            ('Only the club president', False, 'You would miss stakeholders. Anyone with direct or indirect influence counts.'),
            ('Members, the committee and the university office', True, 'Yes: direct and indirect stakeholders.')]),
         ('The requirement document is neat and clear. What now?', [
            ('Start building straight away', False, 'Clear is not the same as right. You skipped validation: "That\'s not what I asked for."'),
            ('Check with members that it is what they need', True, 'Validation: did we specify the right thing?')])],
        'You built the right thing. Next problem: events can still derail the plan (Week 3).'),
    3: ('Your only back-end developer might leave mid-project. Probability 4, Impact 5.',
        [('How serious is it?', [
            ('Medium: review it monthly', False, '4 x 5 = 20. That is Critical (17 to 25), not Medium.'),
            ('Critical: respond now and escalate', True, 'Right: 20 is Critical, so immediate response and escalation to the project manager.')]),
         ('Which response fits best?', [
            ('Accept it and just watch', False, 'Accept means only monitoring. Too weak for a Critical risk.'),
            ('Mitigate: pair a second developer and document the code', True, 'Mitigate reduces the impact if the developer does leave.')])],
        'The plan is protected. Next problem: everything is still in words, and words are ambiguous (Week 4).'),
    4: ('The client wants "a page where students see their bookings and can cancel them".',
        [('Which diagram shows what each user can do?', [
            ('Sequence diagram', False, 'A sequence diagram shows the order of steps in one scenario, not the list of things users can do.'),
            ('Use case diagram', True, 'Yes: actors and their main functions.')]),
         ('Now show what happens, step by step, when a booking is cancelled.', [
            ('Class diagram', False, 'A class diagram shows static structure, not steps over time.'),
            ('Sequence diagram', True, 'Right: objects interacting over time in one scenario.')])],
        'Everyone now pictures the same system. Next problem: models do not show how it feels to use (Week 5).'),
    5: ('Testers say the student portal makes them feel lost.',
        [('They cannot tell which part of the site they are in. Which question is not answered?', [
            ('What can I do now?', False, 'That one is about available functions and links.'),
            ('Where am I?', True, 'Yes: show which part of the app and where in the content hierarchy.')]),
         ('Which fix fits? (my own example fixes)', [
            ('Add more animations', False, 'Motion does not tell users where they are.'),
            ('Highlight the current menu item and show a breadcrumb trail', True, 'That answers "Where am I?" and supports visible navigation.')])],
        'The design is usable. Next problem: it has to reach users over a network (Week 9).'),
    9: ('You are building a live quiz-show app for 10,000 players, with cash prizes.',
        [('The live question is broadcast to every player at once. Which transport?', [
            ('TCP', False, 'The handshake and resends slow a live broadcast down; a late question is useless.'),
            ('UDP', True, 'Like the slide\'s stock-price example: speed matters more than a missing packet.')]),
         ('A winner\'s prize is paid out. How should it travel?', [
            ('UDP over HTTP', False, 'Money must not be lost or read by others. UDP does not resend, and HTTP is unencrypted.'),
            ('TCP, over HTTPS', True, 'Reliable, ordered delivery (TCP) and encryption with a CA-signed certificate (HTTPS).')])],
        'Data now gets across safely. Next problem: HTTP only moves documents, so the logic must run on a server (Week 10).'),
    10: ('A campus food-delivery platform is growing fast, with four teams working on it.',
         [('Which architecture?', [
             ('One monolith', False, 'Four teams in one unit means code conflicts, and you cannot scale one part on its own.'),
             ('Microservices, with MVC inside each service', True, 'The slide\'s Uber answer: independent services, team per service, loose coupling.')]),
          ('Users must stay logged in across all the services.', [
             ('A PHP session object on one server', False, 'The slides say to avoid it for microservices and scalable, load-balanced apps.'),
             ('A JWT, verified by middleware on every request', True, 'Stateless token-based authentication fits microservices.')])],
         'Your platform runs and remembers its users. The slides\' open question stays: which session technique, or a combination?'),
}


def quiz(n):
    items = QUIZ.get(n)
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


def scenario(n):
    sc = SCEN.get(n)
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


def progress_bar():
    return ('<div class="prog" id="prog" role="region" aria-label="Your progress">'
            '<div class="row"><b class="pct">0%</b><div class="bar" aria-hidden="true"><i></i></div>'
            '<button type="button" class="reset">Reset</button></div>'
            '<p class="stats" aria-live="polite">Weeks done <span data-k="weeks">0</span>'
            ' · Quick checks <span data-k="quiz">0</span>'
            ' · Scenarios <span data-k="scen">0</span>'
            ' · Mock tests <span data-k="mock">0</span>'
            ' · Flashcards known <span data-k="cards">0</span></p></div>')


# ---------------------------------------------------------------- mock tests
# week key -> list of (question, [options], index of the right option, why). Answers stay hidden until Submit.
MOCK = {
    1: [('Who gave the definition of Web Engineering used in the slides (1999)?', ['Cutter', 'Murugesan et al.', 'Escalona', 'Tim Berners-Lee'], 1, 'Murugesan et al., 1999: scientific, engineering and management principles plus systematic approaches.'),
        ('When was the first web page published?', ['1989', '6 August 1991', '1997', '2000'], 1, 'Tim Berners-Lee, 6 August 1991.'),
        ('Which is a back-end task?', ['Interaction design', 'Creating the UI design', 'Accessing the database', 'Interface programming'], 2, 'Back-end: logic programming, accessing the database, implementing security. The others are front-end.'),
        ('Which habit means "make it look good" before anything else?', ['Informality', 'Urgency', 'Intuition', 'Art'], 3, 'Art: pleasing look, but features go missing.'),
        ('Which is one of the 8 traits that set web apps apart from desktop apps?', ['Single user', 'Concurrency', 'Installed locally', 'No network needed'], 1, 'The eight: network intensiveness, concurrency, performance, availability, content, aesthetics, security, data-driven.'),
        ('Facebook and Netflix fit which category?', ['Portal-oriented', 'Workflow-based', 'Social Web', 'Semantic Web'], 2, 'Social Web: Netflix, weblogs, Facebook.')],
    2: [('A stakeholder is someone with ...', ['only direct influence on the requirements', 'direct or indirect influence on the requirements', 'access to the source code', 'a paid contract only'], 1, 'Direct or indirect influence: managers, customers, owners, government, HR, financial advisors.'),
        ('Elucidation means ...', ['writing the requirement document', 'elicitation and negotiation to reach consensus', 'testing the final app', 'managing change requests'], 1, 'A learning and consensus-building process through communication.'),
        ('"Did we specify things CORRECTLY?" is ...', ['Validation', 'Verification', 'Management', 'Elucidation'], 1, 'Verification = done correctly. Validation = the right thing.'),
        ('Which is a reason given for Agile web engineering?', ['Requirements never change', 'Stakeholders keep changing their minds', 'Teams must be large', 'Analysis matters more than delivery'], 1, 'Business rules change fast, management wants quick results and stakeholders change their minds.'),
        ('Which matters for web app requirements but not desktop ones (slide comparison)?', ['OS compatibility', 'Installation', 'Browser compatibility', 'Local performance'], 2, 'Web: connectivity, browser compatibility, scalability. Desktop: OS compatibility, local performance, installation.'),
        ('Agile values ...', ['analysis and design over delivery', 'delivery over analysis and design', 'big up-front documents', 'minimal customer contact'], 1, 'Delivery over analysis and design, with continuous customer communication.')],
    3: [('Risk management protects which three things?', ['Code, tests, servers', 'Timeline, budget, application quality', 'Users, owners, government', 'Design, colour, layout'], 1, 'Timeline, budget and the quality of the application.'),
        ('What is the second step of the risk process?', ['Identification', 'Analysis', 'Planning', 'Monitoring and control'], 1, 'Identification, Analysis, Planning, Monitoring and control.'),
        ('A risk score of 12 is ...', ['Low', 'Medium', 'High', 'Critical'], 2, '10 to 16 is High: act quickly and assign ownership.'),
        ('A score of 6 calls for ...', ['monitoring only', 'planning mitigation and regular review', 'immediate escalation', 'stopping the project'], 1, '5 to 9 is Medium: plan mitigation, review regularly.'),
        ('Server failure and security holes are which type of risk?', ['Operational', 'Technical', 'Project Scope'], 1, 'Technical: technology, tools, integration, system performance.'),
        ('In risk analysis, "probability" means ...', ['when the risk will happen', 'how likely the risk is', 'how much it costs', 'who owns the risk'], 1, 'How likely, not when. A common trap.')],
    4: [('Why do we model at all?', ['Words are ambiguous', 'Diagrams are required by law', 'Code is too slow', 'Clients dislike documents'], 0, 'Requirements written in words are ambiguous (the watering can).'),
        ('Which diagram shows users, roles and access rights?', ['User diagram', 'Class diagram', 'Sequence diagram', 'Use case diagram'], 0, 'The user diagram: who uses the app and with what rights.'),
        ('What is true of a prototype?', ['All links work', 'It never changes', 'Links are inactive and it will change', 'It is the final interface'], 2, 'Links are not active, and the prototype changes before the final interface.'),
        ('In the process model, Analysis and Design belong to ...', ['Communication', 'Planning', 'Modelling', 'Deployment'], 2, 'Modelling (Analysis + Design).'),
        ('Relationships in a class diagram become ...', ['tables', 'columns', 'primary and foreign keys', 'web pages'], 2, 'Relationships become keys.'),
        ('Where the web server lives (cloud or intranet) is part of modelling ...', ['Content', 'Interaction', 'Functionality', 'Configuration'], 3, 'Configuration: server, OS, where it is hosted, browsers.')],
    5: [('Which is NOT one of the 7 design goals?', ['Simplicity', 'Identity', 'Profitability', 'Compatibility'], 2, 'The seven: simplicity, consistency, identity, robustness, navigability, visual appeal, compatibility.'),
        ('Response time and page speed fall under which quality attribute?', ['Usability', 'Reliability', 'Efficiency', 'Maintainability'], 2, 'Efficiency: response time, page and graphics speed.'),
        ('Input validation and error recovery fall under ...', ['Reliability', 'Functionality', 'Usability', 'Efficiency'], 0, 'Reliability: correct link processing, error recovery, input validation.'),
        ('"Log off and resume where you left" is which principle?', ['Anticipation', 'Track State', 'Focus', 'Metaphor'], 1, 'Track State.'),
        ('Content design covers ...', ['Interaction, information and functional design', 'Only colours and fonts', 'Server set-up', 'Database tables'], 0, 'Interaction design, information design, functional design.'),
        ('Step 1 of the interface design workflow starts from ...', ['the final code', 'the analysis model (user tasks and use cases)', 'the colour palette', 'the database'], 1, 'Review user characteristics, tasks and use cases from the analysis model.')],
    9: [('The three elements of a protocol are ...', ['Speed, size, security', 'Syntax, semantics, timing', 'Client, server, network', 'Header, data, trailer'], 1, 'SST: syntax, semantics, timing.'),
        ('Which protocol turns www.example.com into an IP address?', ['DHCP', 'DNS', 'FTP', 'ICMP'], 1, 'DNS, the "phonebook of the internet".'),
        ('Which protocol hands out IP addresses automatically?', ['DHCP', 'SMTP', 'IMAP', 'TCP'], 0, 'DHCP.'),
        ('What is the correct TCP handshake order?', ['ACK, SYN, SYN-ACK', 'SYN, ACK, SYN-ACK', 'SYN, SYN-ACK, ACK', 'SYN-ACK, SYN, ACK'], 2, 'SYN (client asks), SYN-ACK (server acknowledges), ACK (client confirms).'),
        ('OSI has how many layers, and who developed it?', ['4, DoD', '7, ISO', '7, IETF', '5, W3C'], 1, '7 layers, developed by ISO. TCP/IP has 4 and came from the DoD.'),
        ('What does HTTPS need that HTTP does not?', ['A port number', 'An SSL certificate signed by a CA', 'A DNS server', 'An HTML file'], 1, 'A CA-signed SSL certificate and at least domain validation.'),
        ('Which XHTML rule is correct?', ['Attribute minimisation is allowed', 'Element names may be uppercase', 'Attribute values must be quoted', '&lt;head&gt; is optional'], 2, 'Values quoted, lowercase names, every element closed, minimisation forbidden, head mandatory.'),
        ('How big is a TCP header on the slide\'s layered-protocol figure?', ['4 bytes', '14 bytes', '20 bytes', '1500 bytes'], 2, 'TCP header 20, IP header 20, Ethernet header 14, Ethernet trailer 4.')],
    10: [('Which runs on the server?', ['Form validation in the browser', 'Animations', 'Authenticating users', 'Rendering HTML in the browser'], 2, 'Server-side: authentication, storing and fetching data, generating dynamic content.'),
         ('Compared with raw development, a framework is ...', ['slower to build with', 'faster, with a standard structure', 'easier to learn but harder to secure', 'only for small projects'], 1, 'Faster (pre-built parts), structured (e.g. MVC), with security tools; steeper learning curve.'),
         ('Traditional PHP websites are an example of ...', ['Microservices', 'Monolithic architecture', 'Middleware', 'Token authentication'], 1, 'Monolith: one single-tier unit.'),
         ('Which is a middleware job?', ['Deciding which view to show', 'Fetching a user\'s order history', 'Logging request details', 'Formatting the profile page'], 2, 'Middleware: authentication, logging, data validation. The others are controller or view jobs.'),
         ('Which is one of the three functions of a session?', ['Encrypting traffic', 'Maintaining virtual lists such as a cart', 'Routing URLs', 'Compressing images'], 1, 'Store preferences, maintain virtual lists, track pages and their order.'),
         ('<code>index.jsp;jsessionid=xyc</code> is an example of ...', ['a cookie', 'URL rewriting', 'a hidden form field', 'a JWT'], 1, 'Java URL rewriting adds the session ID when cookies are not supported.'),
         ('Where are cookies set by the server?', ['In the URL', 'In the HTTP response header', 'In a hidden form field', 'In the database only'], 1, 'Sent in the HTTP response header, then sent back by the browser with every request.'),
         ('How does the client send a token on a protected route?', ['In the page title', 'Authorization: Bearer &lt;token&gt;', 'As a hidden field only', 'Inside the cookie name'], 1, 'In the Authorization header as Bearer &lt;token&gt;; middleware verifies it.')],
}


def mock(n, label):
    items = MOCK.get(n)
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
