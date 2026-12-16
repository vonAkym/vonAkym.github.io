"""CAT402 Topics 6 to 8, from the three lecture decks added on 16 Dec 2026 (Dr Azizul's half of the course):
  deck 9  "Digital Transformation" (26 slides)          -> Topic 6
  deck 10 "Data Comunication" (26 slides)                -> Topic 7 (the file name says Data Communication, but every slide is about
                                                            building a tech company: costs, pricing, readiness, stakeholders, funding)
  deck 11 "Etchic" (13 slides, Ethics in tech start-ups) -> Topic 8
Content rules as for the rest of the page: only what is in the decks, my own links labelled, diagrams redrawn (no slide pictures).
build(...) takes the SVG helpers from build_cat402.py so the drawings match the other topics."""
from notes_lib import mindmap, terms, psn, qa


def build(svg, box, txt, arr, ln):
    D = {}
    # ================================================================== mind maps
    D['maps'] = {
    6: mindmap('Digital Transformation',
      [('Where we are', ['Phone eras: brick to touch', 'Mobile computing every day', 'We are at Industry 4.0', 'Next: metaverse, Industry 5.0?']),
       ('Next big things', ['Digital twin', 'Tactile Internet, haptics', 'Internet of Nano Things', 'AR glasses, brain chips']),
       ('Human side', ['Phone dependence and anxiety', 'Micro-checks drive stress', 'Habit-forming app design', 'Techlash: harms vs evidence'])],
      [('Why phones won', ['Network effect', 'Affordable hardware', '2015/16 data boom']),
       ('Recipe for solutions', ['Lightbulb moment: the idea', 'Wisdom: engineering judgement', 'Discover, execute, iterate']),
       ('Symbiotic loop', ['Culture and society', 'Economy', 'Technology']),
       ('Business waves', ['1.0 linear, pre-2005', '2.0 platforms, 2005-2023', '3.0+ AI-native, 2026 on'])],
      'Mind map of Topic 6: where mobile technology is heading, its effect on people, and how businesses change with it'),
    7: mindmap('Building a Tech Company',
      [('Issues and factors', ['12 factors on the wheel', 'Ignored = your nightmare']),
       ('CAPEX vs OPEX', ['CAPEX: upfront, over 1 year', 'OPEX: recurring, under 1 year', 'Minimise CAPEX, optimise OPEX']),
       ('Pricing', ['Van Westendorp meter', 'Four price questions', 'Optimal price, e.g. $26', 'ChatGPT Plus at $20/month'])],
      [('Readiness levels', ['TRL 0-9: can we build it?', 'MRL 0-9: will they pay?', 'MTRL combines both']),
       ('Stakeholders', ['Internal and external', 'Primary and secondary', 'Identify, analyse, plan']),
       ('Funding', ['Internal and operational', 'Debt and asset-based', 'Equity and venture capital', 'Grants and non-dilutive', 'Community and alternative']),
       ('People', ['Career plan for every employee', 'Avoid staff attrition'])],
      'Mind map of Topic 7: the factors, costs, pricing, readiness, stakeholders and funding of a tech company'),
    8: mindmap('Ethics in Tech Start-ups',
      [('Why it matters', ['Speed vs responsibility', 'Trust drives growth', 'Scale amplifies impact', 'Long-term viability']),
       ('Five pillars', ['Beneficence', 'Non-maleficence', 'Autonomy', 'Justice', 'Explicability']),
       ('Data privacy', ['Data minimisation', 'Purpose limitation', 'Encrypt, let users delete', 'GDPR and PDPA'])],
      [('AI fairness', ['Training data bias', 'Explainable AI, no black box', 'Human in the loop']),
       ('Ethical UX', ['Avoid dark patterns', 'Roach motels, guilt-tripping', 'Adopt humane design']),
       ('Security and culture', ['Security as moral duty', 'Honest breach disclosure', 'Psychological safety', 'Diverse teams, aligned capital']),
       ('Footprint and checklist', ['Green software, WCAG', 'Five pre-launch checks'])],
      'Mind map of Topic 8: why ethics matters, the five pillars, privacy, AI fairness, ethical design, security, culture and the checklist'),
    }

    # ================================================================== topic 6
    d_rev = svg(700, 160,
        ''.join(box(8 + i * 138, 28, 128, 62, [t, s], 'bxs' if i == 3 else 'bx', small_rest=True)
                for i, (t, s) in enumerate([('1st', 'water and steam'), ('2nd', 'electricity'), ('3rd', 'automation'), ('4th', 'cyber-physical'), ('5th ???', 'metaverse')]))
        + ''.join(arr(136 + i * 138, 59, 146 + i * 138, 59, 'rv') for i in range(4))
        + txt(486, 18, 'WE ARE HERE', 'tb')
        + txt(440, 112, 'driverless cars, IoT,', 'ts') + txt(440, 128, '3D printing, AR, haptics,', 'ts') + txt(440, 144, 'autonomous robots', 'ts')
        + txt(630, 112, 'digital twin, AI, ML,', 'ts') + txt(630, 128, 'blockchain, IoT,', 'ts') + txt(630, 144, '6G/7G, wearables', 'ts')
        + txt(200, 120, 'Pushing the 4th along:', 'ts') + txt(200, 138, 'AI, ML, blockchain, IoT', 'ts'),
        'Redrawn: the five industrial revolutions from water and steam to a possible fifth revolution, the metaverse, with a marker at the fourth, where we are', 'rv')

    d_loop = svg(700, 250,
        box(250, 14, 200, 56, ['Culture and society', 'human demand'], small_rest=True)
        + box(40, 178, 200, 56, ['Economy', 'capital and scale'], small_rest=True)
        + box(460, 178, 200, 56, ['Technology', 'capability'], small_rest=True)
        + box(280, 112, 140, 46, ['Digital shift'], 'bxs')
        + arr(300, 72, 170, 176, 'lp', both=True) + arr(400, 72, 530, 176, 'lp', both=True) + arr(242, 206, 458, 206, 'lp', both=True)
        + txt(178, 116, 'value and', 'ts') + txt(178, 132, 'adoption', 'ts') + txt(522, 116, 'demand and', 'ts') + txt(522, 132, 'capability', 'ts')
        + txt(350, 226, 'innovation and capital', 'ts'),
        'Redrawn: the symbiotic loop, where culture, economy and technology each push the other two, around a digital shift in the middle', 'lp')

    d_lw = svg(700, 120,
        box(10, 24, 200, 66, ['1. Discovery', 'lightbulb moment'], 'bxs', small_rest=True)
        + box(250, 24, 200, 66, ['2. Execution', 'wisdom'], small_rest=True)
        + box(490, 24, 200, 66, ['3. Iteration', 'both combined'], small_rest=True)
        + arr(210, 57, 250, 57, 'lw') + arr(450, 57, 490, 57, 'lw')
        + txt(350, 112, 'The idea starts it; judgement keeps it running; data after launch sparks the next idea', 'ts'),
        'Redrawn: building a solution in three steps, discovery by lightbulb moment, execution by wisdom, iteration using both', 'lw')

    w6_vis = f'''
  <p class="small"><b>Where this deck sits:</b> it is the first deck of the second half of the course (deck 9 in the folder). The schedule in Topic 1 names Week 9 &ldquo;Introduction to future technologies and concepts&rdquo;, which matches it. Test 2 is on 18 December 2026; the slides do not say which decks it covers.</p>
  <h3>Where we are: phones and mobile computing</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Era (slide)</th><th>Years</th><th>Names on the slide</th></tr></thead><tbody>
  <tr><th>Traditional phone</th><td>before 1973</td><td>(no maker named)</td></tr>
  <tr><th>Brick era</th><td>1973 to 1988</td><td>Motorola</td></tr>
  <tr><th>Candy bar era</th><td>1988 to 1998</td><td>Nokia, Motorola</td></tr>
  <tr><th>Feature phone era</th><td>1998 to 2008</td><td>Motorola, Nokia</td></tr>
  <tr><th>Smartphone era</th><td>around 2002</td><td>Nokia, RIM</td></tr>
  <tr><th>Touch phone era</th><td>2007 to now</td><td>Apple iPhone, Samsung Galaxy/Note, OPPO, Xiaomi</td></tr></tbody></table></div>
  <p class="small">After the touch phone the slide shows wearables and sensors, Sophia (named as the world&rsquo;s first AI robot) and the <b>metaverse</b>: a virtual world of reality built with AR and VR, the &ldquo;digital twin paradigm&rdquo;. The &ldquo;before 1973&rdquo; is my reading; the slide gives the traditional phone no date. The smartphone era (around 2002) overlaps the feature phone era on the slide.</p>
  <p class="small"><b>Mobile computing</b> (slide definition): transferring, storing and processing multimedia data while moving from place to place, using mobile internet devices (smartphones) connected to many wireless networks and cellular technologies. The slide says we use it daily and depend on it, and that most of us are hooked on mobile apps and &ldquo;quite happy about it&hellip; for now&rdquo;. Its question: <b>what is the next big thing, the next killer application?</b></p>

  <h3>The revolutions trajectory</h3>
  {d_rev}
  <p class="small">The slide marks &ldquo;we are here&rdquo; at the 4th industrial revolution. Steam and water power replaced human and animal power (1st); electricity, combustion engines, aeroplanes, telephones, radio and mass production (2nd); electronics, the internet and IT raised automation (3rd); cyber-physical systems (4th). The 5th, with question marks, is the metaverse.</p>

  <h3>Four candidates for &ldquo;what next&rdquo;</h3>
  <div class="cards3">
    <div class="c"><h4>Digital twin</h4><p>An integrated, data-driven virtual copy of real things and processes, kept in sync at a set frequency and fidelity. The Digital Twin Consortium: an abstraction of something real, either <b>physical</b> (a device, product, system) or <b>conceptual</b> (a service, process or notion).</p></div>
    <div class="c"><h4>Tactile Internet and haptics</h4><p>The Tactile Internet carries <b>touch and actuation in real time</b>, so you can exert haptic control through the Internet, on top of normal data such as video and audio. Haptic communication is its main application (paper cited on the slide: haptics over 5G networks).</p></div>
    <div class="c"><h4>Internet of Nano Things (IoNT)</h4><p>Nanoscale networks joining many nanosensors, devices that talk to them and process data in a distributed way, and service management on top. Examples: networks inside the body for healthcare, and the interconnected office. The slide stresses: <b>humans are the vital entity</b> in IoNT.</p></div>
    <div class="c"><h4>After the smartphone</h4><p>One slide predicts the <b>death of the smartphone around 2035</b>, replaced by AR or smart glasses. Another asks if brain implants are &ldquo;the end game&rdquo;, naming Neuralink (owned by Elon Musk, developing brain chips).</p></div>
  </div>

  <h3>The smartphone as the &ldquo;ultimate&rdquo; personal device</h3>
  <p class="small">An extension of the user&rsquo;s self that people cannot avoid using or leave behind. Uses on the slide: mobile sensing, healthcare, payment, personalised services and apps, open and programmable platforms. Phones keep gaining processors, batteries, sensors (altimeter, heart rate, humidity, 3D, fingerprint, NFC) and soon AI processors. Open SDKs and APIs exist, but <b>fine-grained, low-level control of the sensors is still a problem</b>. Then the slide asks: what about behavioural changes in humans?</p>

  <h3>What phones did to people (slide figures)</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Figure</th><th>What it measures</th><th>Source named on the slide</th></tr></thead><tbody>
  <tr><th>57%</th><td>US adults who call themselves addicted to their phone (up from 47%)</td><td>SlickText 2026 report</td></tr>
  <tr><th>46%</th><td>Owners who &ldquo;couldn&rsquo;t live without&rdquo; their phone</td><td>Pew / consumer surveys</td></tr>
  <tr><th>71%</th><td>Sleep with or next to their phone</td><td>SlickText</td></tr>
  <tr><th>84.6%</th><td>University students anxious without their phone</td><td>Open Public Health Journal, 2025</td></tr>
  <tr><th>186 a day</th><td>Phone checks by US adults (11.6 an hour, once every ~5 waking minutes)</td><td>Reviews.org 2026</td></tr>
  <tr><th>58 to 63 a day</th><td>Conservative count of full unlocks (~30 during work)</td><td>Dazzle.ai / SlickText</td></tr>
  <tr><th>4 to 6 hours</th><td>Typical daily screen time (~4 h for adults; 48.1% of students log 4 to 6 h)</td><td>Open Public Health Journal and others</td></tr>
  <tr><th>46% / 78%</th><td>US teens online almost constantly / checking at least hourly (95% have a phone)</td><td>Pew, Common Sense Media</td></tr>
  <tr><th>11%</th><td>Youth aged 11 to 15 in 44 countries with addiction-like social media symptoms (7% in 2018)</td><td>WHO Europe HBSC, 2024</td></tr>
  <tr><th>38.9% to 39.9%; 61.4%</th><td>University cohorts (UK, Kerala) with addiction symptoms; young adults in a Bangladesh survey</td><td>King&rsquo;s College London; PMC studies</td></tr></tbody></table></div>
  <p class="small"><b>Key research insight on the slide:</b> a 7-month Aalto University study (277 people, over 13 million device events) found total screen time barely predicted mental overload. Short, repeated micro-checks, called <b>session sparseness</b>, especially before noon, strongly predicted stress and burnout. 69% of pickups last under 2 minutes. Pattern on the slide: the younger the user, the more problematic the use.</p>

  <h3>How smartphones won, and what came with it</h3>
  <div class="cards3">
    <div class="c"><h4>1. Network effect</h4><p>Like the fax machine, each new user made the network more valuable. Android (76% Statista / 87% IDC) and iOS (22% / 13%) took over 98% of the market; Nokia, BlackBerry, Palm and Windows phones vanished by 2019.</p></div>
    <div class="c"><h4>2. Affordable hardware</h4><p>Moore&rsquo;s Law: chip performance doubled while costs halved every two years. Sub-$79 Android phones reached billions. Battery life was the one part that did not follow Moore&rsquo;s Law.</p></div>
    <div class="c"><h4>3. The 2015/16 data boom</h4><p>Data became 25 times cheaper: plans went from 2 to 3 GB to 50 to 100 GB at flat prices. Always-on video and feeds; one device replaced camera, maps, music player and wallet.</p></div>
  </div>
  <div class="two"><div><h4>Habit-forming design</h4><p>Nir Eyal (author of <i>Hooked</i>, 2013): as screens shrank, apps had less room for visual prompts, so designers moved from <b>external</b> to <b>internal triggers</b>, tying apps to boredom, loneliness and uncertainty so checking became automatic. Two-thirds of owners never change default notifications. <b>Nomophobia</b>, the anxiety of being without a mobile phone, was Cambridge Dictionary&rsquo;s 2018 Word of the Year (users unlock ~150 times a day, per that slide). Eyal&rsquo;s own view: most of us are not addicted, just distracted.</p></div>
  <div><h4>The &ldquo;techlash&rdquo;</h4><p><b>Critics:</b> traffic deaths, misinformation, election interference, falling literacy and numeracy scores (Pasi Sahlberg), parents glued to screens instead of their kids (&ldquo;technoference&rdquo;). <b>Longitudinal evidence:</b> no broad teen mental health crisis caused by phones (Dr Tim Sharp), social connection helps mental health, effects are mixed by person, but there is clear agreement that <b>late-night screen use harms sleep</b>. Calling phones irresistible brain-hijackers breeds &ldquo;learned helplessness&rdquo;.</p></div></div>
  <p class="small">The two daily-check figures (186 checks, ~150 unlocks, 58 to 63 pickups) come from different sources and measure different things, so they do not agree. The slides do not reconcile them.</p>

  <h3>Recipe for building solutions</h3>
  <p class="small">The slides put two images side by side: a <b>lightbulb moment</b> (an informal phrase for a sudden realisation, insight or creative idea when something unclear finally makes sense) plus <b>wisdom</b> (the ability to make good decisions by applying knowledge, understanding and life experience).</p>
  <div class="tbl-wrap"><table><thead><tr><th></th><th>Lightbulb moment (innovation)</th><th>Wisdom (engineering judgement)</th></tr></thead><tbody>
  <tr><th>Looks like</th><td>A new architecture, clever algorithm or simpler UX flow that halves the steps</td><td>Not over-engineering, choosing proven tools, spotting failure modes early</td></tr>
  <tr><th>Strength</th><td>Breaks through dead ends, creates competitive advantage</td><td>Prevents technical debt, outages and wasted months</td></tr>
  <tr><th>Risk if used alone</th><td>Something brilliant nobody needs, or a fragile prototype that breaks at scale</td><td>Too slow, outdated habits, missing simpler solutions</td></tr></tbody></table></div>
  {d_lw}
  <p class="small">The slide&rsquo;s example: you realise users want a single daily alert, not a complex dashboard (discovery); you use a reliable existing notification service instead of building one (execution); post-launch data shows a bottleneck and experience guides the fix without breaking workflows (iteration). &ldquo;How do we reach there&rdquo; lists the building blocks: applications, low- and high-level software, cloud, database and analytics, network architectures and protocols, mobile devices, mathematics and algorithms, AI/ML, and service quality close to human experience.</p>

  <h3>The symbiotic loop of digital transformation</h3>
  {d_loop}
  <p class="small">The slide&rsquo;s main factors are <b>cultural or social change</b>, <b>economic growth</b> and <b>technology shift</b>. They are complementary: a positive shift in one causes a jump in another. Culture drives tech (digital fatigue pushes engineers toward simple AI agents) and tech reshapes culture (wearables, instant AI). Tech drives the economy (automation, new revenue models) and the economy funds tech (venture capital, competition). The economy shapes culture (cheap devices and subscriptions widen access) and culture validates the economy (trust and willingness to pay decide which business models last).</p>

  <h3>Three waves of business</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Dimension</th><th>Business 1.0 (pre-2005)</th><th>Business 2.0 (2005 to 2023)</th><th>Business 3.0+ / Industry 5.0 (2026 on)</th></tr></thead><tbody>
  <tr><th>Model</th><td>Industrial and linear: own assets, push products one way</td><td>Digital platforms joining producers and consumers</td><td>AI-native and regenerative: AI agents deliver outcomes</td></tr>
  <tr><th>Core technology</th><td>Mainframes, desktop software, physical retail</td><td>Cloud, mobile, SaaS, Web 2.0</td><td>Agentic AI, IoT, open protocols (MCP), digital twins</td></tr>
  <tr><th>Revenue</th><td>One-time sales, physical licences</td><td>SaaS subscriptions, ads, commissions</td><td>Outcome-as-a-Service, usage-based AI</td></tr>
  <tr><th>Organisation</th><td>Top-down hierarchy, silos</td><td>Cross-functional agile teams, remote work</td><td>Lean human orchestrators plus fleets of AI agents</td></tr>
  <tr><th>Scaling driver</th><td>Capital spending and headcount (linear)</td><td>Network effects, viral growth</td><td>Compute and copying autonomous workflows (near-zero marginal cost)</td></tr>
  <tr><th>Priority</th><td>Cost efficiency, market share</td><td>Speed, user growth, data monetisation</td><td>Resilience, human-centricity, circular sustainability</td></tr></tbody></table></div>
  <p class="small"><b>Four shifts that make 2026 on different:</b> (1) from passive tools to <b>agentic AI</b> that plans, executes and checks multi-step work; (2) <b>Outcome-as-a-Service</b>: vendors sell finished outcomes (resolved tickets, closed leads, audits) instead of software seats where the buyer still does the work; (3) <b>Industry 5.0</b>: human-machine collaboration, resilience to supply shocks, circular low-carbon production; (4) <b>composable architecture</b>: modular APIs and open agent protocols such as MCP replace all-in-one suites. The slide leaves 2023 to 2026 between Era 2 and Era 3 unassigned.</p>
'''
    w6_terms = terms([
     ('Digital transformation', 'The deck&rsquo;s title. Not defined in one sentence on the slides; the deck shows it as culture, economy and technology pushing each other forward.'),
     ('Mobile computing', 'Moving, storing and processing multimedia data while on the move, through smartphones on wireless and cellular networks.'),
     ('Metaverse', 'A virtual world of reality built with AR and VR (slide wording). Shown as the possible 5th industrial revolution.'),
     ('AR / VR', 'Augmented reality (digital layers over the real world) / virtual reality (a fully virtual world). The slides use the abbreviations without spelling them out.'),
     ('Digital twin', 'A data-driven virtual copy of a real thing or process, kept in sync at a set frequency and fidelity; physical or conceptual.'),
     ('Tactile Internet', 'An internet that carries touch and actuation in real time, enabling haptic communication.'),
     ('Haptic', 'To do with touch. Haptic control means controlling something remotely by touch.'),
     ('IoNT', 'Internet of Nano Things: networks of nanosensors and devices, for example inside the body for healthcare.'),
     ('Session sparseness', 'Short, repeated phone micro-checks. The Aalto study found it predicts stress better than total screen time.'),
     ('Nomophobia', 'Anxiety of being without a mobile phone. Cambridge Dictionary Word of the Year 2018.'),
     ('Network effect', 'Each new user makes the whole network more valuable to everyone.'),
     ('Lightbulb moment', 'A sudden insight or creative idea when something unclear finally makes sense.'),
     ('Wisdom', 'Making good decisions by applying knowledge, understanding and experience.'),
     ('Agentic AI', 'AI agents that plan, carry out and check multi-step work on their own.'),
     ('Outcome-as-a-Service', 'Selling a finished result (a resolved ticket, a closed lead) instead of software the buyer must operate.'),
     ('Industry 5.0', 'Beyond pure automation: human-machine collaboration, resilience and circular, low-carbon production.'),
    ])
    w6_boss = ''.join([
     qa('Name the five industrial revolutions on the slide and say where &ldquo;we are&rdquo;.',
      '<p>1st water and steam, 2nd electricity, 3rd automation (electronics, internet, IT), 4th cyber-physical systems, and a possible 5th, the metaverse. The slide marks us at the 4th.</p>', 1),
     qa('Define a digital twin and give the two kinds the Digital Twin Consortium names.',
      '<p>An integrated, data-driven virtual representation of real-world things and processes, synchronised at a set frequency and fidelity. It can be physical (a device, product, system or asset) or conceptual (a service, process or notion).</p>', 2),
     qa('What does the Tactile Internet add to today&rsquo;s internet?',
      '<p>Transport of touch and actuation in real time, so people can exert haptic control through the Internet, in addition to non-haptic control and data such as video and audio. Haptic communication is its primary application.</p>', 3),
     qa('According to the Aalto study, what predicts stress better than total screen time?',
      '<p>Session sparseness: short, repeated micro-checks, especially before noon. 69% of pickups last under two minutes.</p>', 4),
     qa('Give the three forces that made smartphones a universal utility.',
      '<p>The network effect (each user adds value; Android and iOS took over 98% share), affordable hardware (Moore&rsquo;s Law, sub-$79 phones) and the 2015/16 data boom (data 25 times cheaper, plans from 2 to 3 GB to 50 to 100 GB).</p>', 5),
     qa('Why do the slides pair a lightbulb moment with wisdom? Use the three building steps.',
      '<p>Each alone fails: an idea alone gives something nobody needs or a fragile prototype; wisdom alone is slow and misses simpler ways. Discovery uses the lightbulb (users want one daily alert), execution uses wisdom (use a proven notification service), iteration uses both (data shows a bottleneck, experience fixes it safely).</p>', 6),
     qa('Explain the symbiotic loop with one example for each pair.',
      '<p>Culture, economy and technology reinforce one another. Culture and tech: digital fatigue pushes simpler AI agents, and wearables change how people socialise. Tech and economy: automation opens revenue models, and venture capital funds R&amp;D. Economy and culture: cheap devices widen access, and consumer trust decides which business models survive.</p>', 7),
     qa('Compare Business 2.0 and Business 3.0+ on technology, revenue and scaling.',
      '<p>2.0: cloud, mobile, SaaS; subscriptions, ads and commissions; scales by network effects. 3.0+: agentic AI, IoT, open protocols such as MCP and digital twins; Outcome-as-a-Service and usage-based AI; scales by compute and copying autonomous workflows at near-zero marginal cost.</p>', 8),
    ])

    # ================================================================== topic 7
    factors = ['Market readiness', 'Electronics', 'Software', 'Cybersecurity, privacy, data protection', 'Govt. support', 'Regulations, acts',
               'Ethics', 'Competitor', 'Tech/platform progression', 'Funding', 'Cost on consumer', 'CAPEX and OPEX']
    w7_factor_chips = '<ul class="chips-row">' + ''.join(f'<li>{f}</li>' for f in factors) + '</ul>'

    # Van Westendorp: schematic redraw. Only the $26 / 3% point is from the slide; the curve shapes are mine.
    X = lambda p: 60 + p * 10      # $0..$60 -> 60..660
    Y = lambda pc: 200 - pc * 1.7  # 0..100% -> 200..30
    cheap = [(0, 100), (5, 75), (10, 38), (15, 18), (20, 9), (26, 3), (29, 0), (60, 0)]
    dear = [(0, 0), (24, 0), (26, 3), (30, 8), (40, 20), (50, 27), (60, 50)]
    path = lambda pts: 'M' + ' L'.join(f'{X(p):.0f} {Y(c):.0f}' for p, c in pts)
    d_vw = svg(700, 250,
        ln(60, 200, 670, 200) + ln(60, 30, 60, 200)
        + ''.join(txt(X(p), 218, f'${p}', 'ts') for p in (0, 10, 20, 30, 40, 50, 60))
        + txt(52, Y(0) + 4, '0%', 'ts', 'end') + txt(52, Y(50) + 4, '50%', 'ts', 'end') + txt(52, Y(100) + 4, '100%', 'ts', 'end')
        + f'<path class="ln" fill="none" d="{path(cheap)}"/>' + f'<path class="ln dash" fill="none" d="{path(dear)}"/>'
        + f'<circle class="bxs" cx="{X(26)}" cy="{Y(3):.0f}" r="7"/>'
        + ln(X(26), Y(3) - 8, X(26), Y(3) - 62, True)
        + txt(X(26), Y(3) - 92, 'Optimal price $26', 'tb') + txt(X(26), Y(3) - 74, 'only 3% too cheap, 3% too expensive', 'ts')
        + txt(150, 80, 'too cheap', 'ts') + txt(600, 100, 'too expensive', 'ts')
        + txt(350, 244, 'Price (schematic: only the $26 / 3% point is from the slide; curve shapes are my sketch)', 'ts'),
        'Redrawn sketch of a Van Westendorp chart: the too cheap curve falls and the too expensive curve rises, and they meet low at 26 dollars, where only 3 percent say too cheap and 3 percent too expensive', 'vw')

    d_stk = svg(700, 122,
        box(10, 24, 200, 62, ['1. Identify them', 'list everyone involved'], 'bxs', small_rest=True)
        + box(250, 24, 200, 62, ['2. Analyse', 'power, interest, needs, impact'], small_rest=True)
        + box(490, 24, 200, 62, ['3. Plan and update', 'how often, how deep'], small_rest=True)
        + arr(210, 55, 250, 55, 'sk') + arr(450, 55, 490, 55, 'sk')
        + '<path class="ln dash" fill="none" d="M590 88 C 590 100, 110 100, 110 88"/>' + txt(350, 116, 'adjust as the project evolves', 'ts'),
        'Redrawn: managing stakeholders in a three-step cycle, identify, analyse power and interest, then plan and update engagement', 'sk')

    w7_vis = f'''
  <p class="small"><b>Heads up on the file:</b> the deck is saved as &ldquo;10 - Data Comunication&rdquo;, but no slide is about data communication. Every slide is about building a tech company or IT project: costs, pricing, readiness, stakeholders and funding. That matches the schedule&rsquo;s Week 10 &ldquo;ICT project challenges&rdquo;, so I named the topic after the content.</p>
  <h3>The factors that can become your nightmare</h3>
  <p class="small">The opening slide is a wheel of arrows pointing at &ldquo;Issues / factors&rdquo; when building an IT or technology company, with the warning that they can be your nightmare if not well considered:</p>
  {w7_factor_chips}
  <p class="small">The rest of the deck takes a few of these in turn: CAPEX and OPEX, cost on consumer (pricing), market readiness and tech progression (readiness levels), and funding. Ethics is the whole next deck (Topic 8).</p>

  <h3>CAPEX versus OPEX</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Dimension</th><th>CAPEX (capital expenditure)</th><th>OPEX (operating expenditure)</th></tr></thead><tbody>
  <tr><th>Timeframe</th><td>Long-term value, over 1 year</td><td>Short-term, used within 1 year</td></tr>
  <tr><th>Payment</th><td>Large upfront lump sums</td><td>Recurring monthly or annual bills</td></tr>
  <tr><th>Accounting</th><td>Capitalised as an asset on the balance sheet</td><td>Expensed at once on the income statement</td></tr>
  <tr><th>Tax</th><td>Depreciated or amortised over several years</td><td>100% deducted in the year incurred</td></tr>
  <tr><th>Start-up strategy</th><td>Kept low to keep the cash runway</td><td>Kept flexible to scale up or down with demand</td></tr></tbody></table></div>
  <div class="two"><div><h4>CAPEX in an IT start-up</h4><p>Servers and storage for on-premise setups, switches, routers, firewalls, UPS and cooling; developer laptops, monitors, test phones; office renovation, furniture, meeting-room AV and access security; perpetual software licences (most dev tools are now SaaS, so OPEX); buying patents, trademarks, domains, codebases or small start-ups.</p></div>
  <div><h4>OPEX in an IT start-up</h4><p>Salaries, payroll tax, insurance, contractors; cloud compute and storage (AWS, GCP, Azure), CDNs, managed databases; SaaS (GitHub, Jira, Slack, CRM); ads, SEO, PR, events; rent, internet, electricity; legal, bookkeeping, security audits (SOC 2, ISO 27001, GDPR). The slide calls these the &ldquo;overheads&rdquo;, your monthly headache when the business is not bringing money in.</p></div></div>
  <p class="small"><b>Core rule (slide): minimise CAPEX, optimise OPEX.</b> Investors look closely at the CAPEX-to-OPEX ratio: heavy upfront CAPEX locks up seed money in hardware that loses value, while lean, cloud-based OPEX keeps cash for product and customers.</p>
  <p class="small">The deck also asks two people questions: how does an owner make sure every employee has a <b>career plan</b>, to avoid staff leaving (attrition)? And how do you build products that are marketable, sellable and profitable, so employees have a good career path? The slides pose these without answering them.</p>

  <h3>Pricing that feels fair: the Van Westendorp meter</h3>
  <p class="small">The <b>Van Westendorp Price Sensitivity Meter (PSM)</b> is a survey method that estimates an acceptable price range by asking customers four questions about price perception (the title slide spells it &ldquo;Westendrop&rdquo;):</p>
  <div class="tbl-wrap"><table><thead><tr><th>#</th><th>Question: at what price would the product be &hellip;</th></tr></thead><tbody>
  <tr><th>1</th><td><b>Too expensive</b> to consider?</td></tr>
  <tr><th>2</th><td><b>Expensive but acceptable</b>: you would still consider buying?</td></tr>
  <tr><th>3</th><td><b>A bargain but acceptable</b>: you would still consider buying?</td></tr>
  <tr><th>4</th><td><b>Too cheap</b>: so cheap you would doubt its quality and not buy?</td></tr></tbody></table></div>
  {d_vw}
  <p class="small"><b>Reading the chart (slide):</b> the price where the lowest share of people say &ldquo;too cheap&rdquo; or &ldquo;too expensive&rdquo; is the <b>optimal price</b>. In the slide&rsquo;s Stanley cup example, only 3% said $26 is too cheap and 3% said it is too expensive, so about 94% find $26 suitable. The infographic slide shows an <b>optimal price range</b> between the point of marginal expensiveness and the point of marginal cheapness, plus a point of indifference. So one slide gives a single point and the other a range.</p>
  <div class="cards3">
    <div class="c"><h4>Five good times to use it</h4><p>(1) A brand-new product with no competitor to copy; (2) moving from free or beta to paid; (3) entering a new country, for example US to Malaysia or Singapore; (4) testing premium positioning (the too-cheap line shows if a low price hurts perceived quality); (5) tight budget or timeline: a basic form and a spreadsheet in a few days.</p></div>
    <div class="c"><h4>Real case: ChatGPT Plus</h4><p>Before the first paid plan in early 2023, OpenAI&rsquo;s Head of ChatGPT, Nick Turley, posted a four-question Van Westendorp Google Form in the official Discord. The results pointed to <b>$20 a month</b>, which became the standard price across most consumer AI.</p></div>
    <div class="c"><h4>Be your own customer</h4><p>Would you buy what you built? If so, how much would you pay? <b>Too cheap</b>: customers start to argue about quality. <b>Too expensive</b>: customers run away.</p></div>
  </div>

  <h3>Market and technology readiness levels</h3>
  <p class="small">The <b>Market and Technology Readiness Level (MTRL)</b> measures how close project outputs are to the market. It combines the <b>TRL</b> (maturity of the technology) and the <b>MRL</b> (commercial readiness of the offering). Reference on the slides: David Wallom, University of Oxford; ladders adapted by the CloudWATCH2 project.</p>
  <div class="tbl-wrap"><table><thead><tr><th>Level</th><th>TRL: how ready is the technology?</th><th>MRL: how ready is the market?</th></tr></thead><tbody>
  <tr><th>0</th><td>Idea: unproven concept, no testing</td><td>Hunch: you sense a need</td></tr>
  <tr><th>1</th><td>Basic research</td><td>Basic research: you can describe the need, no evidence</td></tr>
  <tr><th>2</th><td>Technology formulation: concept and application formulated</td><td>Needs formulation: written as a customer or user story</td></tr>
  <tr><th>3</th><td>Needs validation</td><td>Needs validation: an initial offering; stakeholders like your slideware</td></tr>
  <tr><th>4</th><td>Large scale prototype: tested in intended environment (as printed)</td><td>Small-scale stakeholder campaign: closed beta, 50 friendly stakeholders</td></tr>
  <tr><th>5</th><td>Small scale prototype: built in a lab, &ldquo;ugly&rdquo; prototype (as printed)</td><td>Large-scale early-adopter campaign: open beta, 100 intended customers</td></tr>
  <tr><th>6</th><td>Prototype system: tested in intended environment close to expected performance</td><td>Proof of traction: 100 paying customers (problem/solution fit)</td></tr>
  <tr><th>7</th><td>Demonstration system: operating at pre-commercial scale</td><td>Proof of satisfaction: happy team and customers (vision/team fit)</td></tr>
  <tr><th>8</th><td>First of a kind commercial system</td><td>Proof of scalability: stable pipeline, revenue projections (product/market fit)</td></tr>
  <tr><th>9</th><td>Full commercial application: generally available</td><td>Proof of stability: KPIs beaten, predictable growth (business model/market fit)</td></tr></tbody></table></div>
  <p class="small">Stage groups on the ladders: TRL 0 to 3 idea, 4 to 5 prototype, 6 to 7 validation, 8 to 9 production; MRL 0 to 3 ideation, 4 to 5 testing, 6 to 7 traction, 8 to 9 scaling. <b>Slide quirks:</b> on the TRL ladder, level 4 (large scale) comes before level 5 (small scale, built in a lab), which looks swapped; and the TRL wording for levels 1 and 3 repeats the MRL wording (&ldquo;describe the need&rdquo;, &ldquo;stakeholders like your slideware&rdquo;). I copied them as printed.</p>
  <div class="tbl-wrap"><table><thead><tr><th></th><th>TRL 1 to 9</th><th>MRL 1 to 9</th></tr></thead><tbody>
  <tr><th>Core question</th><td>Can we build it, and does it work reliably?</td><td>Do customers want it, and will they pay?</td></tr>
  <tr><th>Key focus</th><td>Prototypes, architecture, testing, operational reliability</td><td>Customer discovery, value proposition, pricing, competition, go-to-market</td></tr>
  <tr><th>Risk reduced</th><td>Technical failure, bugs, unfeasible engineering</td><td>A product nobody wants, poor product-market fit, costly customer acquisition</td></tr></tbody></table></div>

  <h3>Project stakeholders</h3>
  <p class="small"><b>Stakeholders</b> are people, groups or organisations with an interest in a project, who can influence it or are affected by its decisions and deliverables.</p>
  <div class="cards3">
    <div class="c"><h4>Internal</h4><p>Inside your organisation: project manager and team, executives and sponsors, owners, board and internal investors, project beneficiary.</p></div>
    <div class="c"><h4>External</h4><p>Outside it: customers and end users, vendors, suppliers and contractors, consultants, regulators and communities.</p></div>
    <div class="c"><h4>Primary vs secondary</h4><p><b>Primary:</b> directly affected by project activities or outcomes. <b>Secondary:</b> indirect effects or secondary influence.</p></div>
  </div>
  <p class="small"><b>Why they matter:</b> scope and funding (sponsors fund the work, approve scope changes and clear roadblocks), execution and delivery (team, managers and vendors bring skills, resources and tools to finish on time and budget), risk and adoption (engaging them early uncovers requirements and risks and reduces resistance at launch).</p>
  {d_stk}
  <p class="small"><b>Project example (slide):</b> a USM LoRa/LoRaWAN platform for monitoring and managing inshore Malaysian fishermen&rsquo;s vessels, a rural IoT initiative. Internal stakeholders shown by logo include NEKMAT, USM&rsquo;s School of Computer Sciences, CEMACS, CEDEC and MIMOS; external ones include the Ministry of Agriculture and Agro-Based Industry, LKIM, the Fisheries Department and a maritime agency. The second example slide shows a joint prototype deployment with collaborators, MOA in the middle and end users (the benefactors) on the right. Which logo is which agency is my reading of the logos.</p>

  <h3>Funding: is it enough?</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Category</th><th>Options (slide)</th><th>Best for (summary slide)</th></tr></thead><tbody>
  <tr><th>1. Internal and operational</th><td>Self-financing or bootstrapping (own cash, no equity or debt); project-based vs product-centric budgeting; chargeback, showback or IT-pays models</td><td>Enterprise IT, internal tools, product teams with established revenue</td></tr>
  <tr><th>2. Debt and asset-based</th><td>Bank loans and credit lines; equipment and software leasing; revenue-based financing (repay a share of future revenue)</td><td>Predictable cash flow, hardware or cloud scaling, avoiding equity dilution</td></tr>
  <tr><th>3. Equity and venture capital</th><td>Angel investors (early capital for equity or convertible notes); venture capital (high-growth start-ups) and private equity (mature firms, buyouts)</td><td>High-growth commercial start-ups needing big capital and networks</td></tr>
  <tr><th>4. Grants and non-dilutive</th><td>Government grants and R&amp;D incentives; corporate and foundation grants, cloud credits (AWS, Google Cloud); public-private partnerships and impact funding</td><td>R&amp;D-heavy innovation, cloud cost offsets, public or social-impact tech</td></tr>
  <tr><th>5. Community and alternative</th><td>Crowdfunding (many small backers; also validates demand); in-kind contributions and partnerships (donated hardware, licences, engineering help)</td><td>Early consumer validation, open source, co-development</td></tr></tbody></table></div>
  <p class="small"><b>Hybrid strategy:</b> organisations often combine sources across project stages to balance cost, risk and control. The slides show Malaysian examples by logo and poster: SME loans, Khazanah Nasional, Jelawang Capital, Cradle Seed Ventures, Artem Ventures, KWAP, a Malaysia Digital Catalyst Grant (RM 1,000,000 on the poster) and crowdfunding sites such as Indiegogo, Republic and SeedInvest. <b>Dilution</b> (not defined on the slides) means owners hold a smaller share of the company after selling new shares to investors.</p>
'''
    w7_terms = terms([
     ('CAPEX', 'Capital expenditure: large upfront spending on assets that give value for over a year; depreciated over time.'),
     ('OPEX', 'Operating expenditure: recurring day-to-day costs used within a year; fully deducted that year.'),
     ('Depreciation / amortisation', 'Spreading an asset&rsquo;s cost over its useful life (physical / non-physical assets). Named, not defined, on the slides.'),
     ('Burn rate / runway', 'How fast a start-up spends cash / how long its cash lasts. Named on the slides without definition.'),
     ('Overheads', 'The slide&rsquo;s plain name for OPEX: the monthly bills that keep coming.'),
     ('Attrition', 'Employees leaving the company. The slides link avoiding it to a career plan.'),
     ('Van Westendorp PSM', 'Price Sensitivity Meter: a four-question survey that finds an acceptable price range and an optimal price.'),
     ('Optimal price', 'Where the fewest people say too cheap or too expensive (slide example: $26, 3% each).'),
     ('TRL', 'Technology Readiness Level, 0 to 9: how mature the technology is.'),
     ('MRL', 'Market Readiness Level, 0 to 9: how commercially ready the offering is.'),
     ('MTRL', 'Market and Technology Readiness Level: TRL and MRL combined.'),
     ('Stakeholder', 'Anyone with an interest in a project, who can influence it or is affected by it.'),
     ('Bootstrapping', 'Funding with your own cash flow or savings, with no equity sold and no debt.'),
     ('Angel investor', 'A wealthy individual who gives early-stage money for equity or convertible notes.'),
     ('Venture capital / private equity', 'Institutions funding high-growth start-ups / mature companies and buyouts, for equity and governance rights.'),
     ('Non-dilutive funding', 'Money you do not repay with shares, such as grants and cloud credits.'),
     ('Crowdfunding', 'Raising small amounts from many backers through reward, donation or equity platforms.'),
    ])
    w7_boss = ''.join([
     qa('Name six of the factors on the &ldquo;issues and factors&rdquo; wheel.',
      '<p>Any six of: market readiness, electronics, software, cybersecurity/privacy/data protection, government support, regulations and acts, ethics, competitor, tech/platform progression, funding, cost on consumer, CAPEX and OPEX.</p>', 1),
     qa('Compare CAPEX and OPEX on timeframe, payment, accounting and tax. What rule do the slides give start-ups?',
      '<p>CAPEX: over a year, big upfront sums, an asset on the balance sheet, depreciated over years. OPEX: under a year, recurring bills, expensed on the income statement, 100% deducted the same year. Rule: minimise CAPEX, optimise OPEX, because upfront hardware locks up seed money while cloud OPEX keeps cash flexible.</p>', 2),
     qa('Classify: developer laptops, AWS bill, perpetual compiler licence, Slack subscription, buying a patent, office rent.',
      '<p>CAPEX: developer laptops, perpetual compiler licence, buying a patent. OPEX: AWS bill, Slack subscription, office rent. (All six appear on the slide lists.)</p>', 3),
     qa('Give the four Van Westendorp questions and say how the optimal price is read.',
      '<p>At what price is it too expensive; expensive but still acceptable; a bargain but still acceptable; too cheap to trust? The optimal price is where the fewest say too cheap or too expensive: in the slide example $26, with 3% each, so about 94% find it suitable.</p>', 4),
     qa('Name three situations where Van Westendorp is a good choice, and the real case on the slides.',
      '<p>Any three of: a brand-new product with no competitor, moving from free or beta to paid, entering a new country, testing premium positioning, a tight budget or timeline. Case: OpenAI surveyed its Discord before ChatGPT Plus and landed on $20 a month.</p>', 5),
     qa('What question does each readiness level answer, and what risk does each reduce?',
      '<p>TRL: can we build it and does it work reliably? Reduces technical failure, bugs, unfeasible engineering. MRL: do customers want it and will they pay? Reduces building something nobody wants, poor product-market fit, unsustainable acquisition costs. MTRL combines both.</p>', 6),
     qa('A team has an open beta with 100 intended customers but no paying ones yet. Which MRL is that, and what is the next level?',
      '<p>MRL 5, large-scale early-adopter campaign. Next is MRL 6, proof of traction: sales to 100 paying customers (problem/solution fit).</p>', 7),
     qa('Define stakeholders, give the internal/external and primary/secondary split, and the three management steps.',
      '<p>People, groups or organisations with an interest in a project who can influence it or are affected by it. Internal: team, sponsors, owners, board. External: customers, vendors, consultants, regulators, communities. Primary: directly affected; secondary: indirectly. Steps: identify, analyse power and interest, plan and update engagement.</p>', 8),
     qa('List the five funding categories with one example each, and say what the summary slide recommends.',
      '<p>Internal and operational (bootstrapping), debt and asset-based (bank loan, leasing, revenue-based financing), equity and VC (angel investors), grants and non-dilutive (government grants, cloud credits), community and alternative (crowdfunding, in-kind help). Recommendation: a hybrid strategy, combining sources across stages to balance cost, risk and control.</p>', 9),
    ])

    # ================================================================== topic 8
    d_pil = svg(700, 128,
        ''.join(box(4 + i * 139, 16, 134, 70, [t, s], 'bxs' if i == 0 else 'bx', small_rest=True)
                for i, (t, s) in enumerate([('Beneficence', 'create real value'), ('Non-maleficence', 'foresee harm'),
                                            ('Autonomy', 'no manipulation'), ('Justice', 'fair for all'), ('Explicability', 'transparent')]))
        + txt(350, 112, 'Five pillars of responsible tech development (redrawn)', 'ts'),
        'Redrawn: the five pillars, beneficence, non-maleficence, autonomy, justice and explicability', 'pl')

    d_chk = svg(730, 126,
        ''.join(box(2 + i * 148, 18, 134, 62, [t, s], 'bxs' if i == 4 else 'bx', small_rest=True)
                for i, (t, s) in enumerate([('1. Purpose', 'real need?'), ('2. Privacy', 'minimise, encrypt'), ('3. Bias, safety', 'test, red-team'),
                                            ('4. Transparency', 'clear to users?'), ('5. Kill switch', 'human override')]))
        + ''.join(arr(136 + i * 148, 49, 150 + i * 148, 49, 'ck') for i in range(4))
        + txt(365, 108, 'Pre-launch ethics checklist: pass all five, then launch', 'ts'),
        'Redrawn: the five-step pre-launch ethics checklist, purpose, privacy, bias and safety, transparency, kill-switch readiness', 'ck')

    w8_vis = f'''
  <p class="small"><b>Where this deck sits:</b> deck 11, &ldquo;Ethics in Tech and IT Start-ups: building responsible, human-centric technology solutions&rdquo;. The Topic 1 schedule names Week 11 &ldquo;Technology project proposal requirements&rdquo;, but the deck in the folder is about ethics, which is CLO3 in Topic 1. The ten numbered slides are marked 2/10 to 10/10. Its five headline values: <b>privacy, fairness, transparency, wellbeing, accountability</b>.</p>
  <h3>Two companies, one question</h3>
  <div class="two"><div><h4>Always Rich Sdn Bhd</h4><p>Happy clients and successful deployments bring profits. But what if its <b>funding</b> came from scams, gambling or other illicit sources, which is money laundering? The client knows nothing and just wants a good, quality solution. So: what about the company&rsquo;s ethics, and the client&rsquo;s?</p></div>
  <div><h4>Wanna Rich Sdn Bhd</h4><p>Borrows from banks, private lenders and government grants because it has a good idea and plan; the client needs it fast and trusts the company completely without understanding the technology. Everyone gets a raise, the owner is already on holiday buying cars, and the project is still in development. The temptation: hide things, fool the client, avoid responsibility, mislead, take short-cuts. The result: poor design, slow, missing features, expensive, not intuitive, complicated. And what if the plan goes badly or something big changes?</p></div></div>
  <p class="small">The slides leave these as questions. <b>My own reading:</b> they connect Topic 7 (funding, stakeholders, client trust) to this topic: the money and the trust you gained can be misused.</p>

  <h3>Why ethics matters when building tech</h3>
  <div class="cards3">
    <div class="c"><h4>Speed vs responsibility</h4><p>&ldquo;Move fast and break things&rdquo; often breaks user trust and safety. Early technical short-cuts become costly <b>ethical debt</b>. Proactive design prevents backlash and regulatory fines.</p></div>
    <div class="c"><h4>Trust as a growth engine</h4><p>Users choose platforms that respect their data and autonomy; enterprise clients demand strict compliance and security; an ethical reputation attracts top engineers and investors.</p></div>
    <div class="c"><h4>Scale amplifies impact</h4><p>Software reaches millions within months, so small design flaws can grow into society-wide harm. Founders hold real power over people&rsquo;s attention and decisions.</p></div>
    <div class="c"><h4>Long-term viability</h4><p>Dark patterns give short-term clicks but high churn; laws such as GDPR and AI Acts punish reckless data use; ethical products last through market and tech shifts.</p></div>
  </div>

  <h3>Five pillars of responsible tech</h3>
  {d_pil}
  <div class="tbl-wrap"><table><thead><tr><th>Pillar</th><th>Meaning (slide)</th></tr></thead><tbody>
  <tr><th>1. Beneficence</th><td>Create genuine value that improves human life and solves real problems.</td></tr>
  <tr><th>2. Non-maleficence</th><td>Anticipate misuse, security leaks and unintended harms before launch.</td></tr>
  <tr><th>3. Autonomy</th><td>Respect user agency; avoid manipulative interfaces or forced lock-in.</td></tr>
  <tr><th>4. Justice</th><td>Ensure fair access and prevent algorithmic discrimination.</td></tr>
  <tr><th>5. Explicability</th><td>Make system decisions transparent, understandable and auditable.</td></tr></tbody></table></div>
  <div class="two"><div><h4>Forced (vendor) lock-in</h4><p>A company deliberately makes switching to a competitor very expensive, technically hard or practically impossible, trapping customers with artificial exit barriers instead of keeping them with value and quality.</p></div>
  <div><h4>Algorithmic discrimination</h4><p>Automated systems give unfair or unequal outcomes for some people or groups, often by race, gender, age, income or disability. Software looks neutral, but algorithms often inherit, amplify or automate human bias, even with no bad intent from the developers.</p></div></div>

  <h3>Data stewardship: privacy by design</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Privacy-by-design principles</th><th>Red flags to avoid</th></tr></thead><tbody>
  <tr><td><b>Data minimisation:</b> collect only what the core function needs</td><td>Buried 40-page terms of service with pre-ticked boxes</td></tr>
  <tr><td><b>Purpose limitation:</b> never reuse data without fresh, explicit consent</td><td>Keeping deleted user data forever on backup servers</td></tr>
  <tr><td><b>End-to-end security:</b> encrypt sensitive records at rest and in transit</td><td>Selling behavioural profiles to third-party data brokers</td></tr>
  <tr><td><b>User ownership:</b> simple tools to view, export and delete data</td><td></td></tr></tbody></table></div>
  <p class="small"><b>Start-up action steps:</b> run Privacy Impact Assessments before new features, anonymise analytics telemetry by default, align early with GDPR (General Data Protection Regulation), PDPA (Personal Data Protection Act) and global standards. <b>Anonymising telemetry by default</b> means personal identifiers are stripped from usage, performance and error data from the start, without the user switching it on: you still get useful metrics, but nobody can be traced. (Telemetry = automatic diagnostics and usage stats sent back by an app; anonymise = remove, mask or aggregate so data cannot be linked to a person; by default = on out of the box.)</p>

  <h3>Algorithmic integrity: AI fairness, bias and transparency</h3>
  <div class="cards3">
    <div class="c"><h4>Training data bias</h4><p>Unbalanced datasets give unequal accuracy across groups; historical data reflects human prejudice. Audit datasets for representation gaps before training.</p></div>
    <div class="c"><h4>Explainable AI (XAI)</h4><p>Avoid black-box decisions in high-stakes areas (hiring, credit, health). Give clear reasons when an algorithm denies or flags someone. Disclose clearly when users talk to an AI agent.</p></div>
    <div class="c"><h4>Human in the loop</h4><p>Keep humans accountable for critical automated outputs, monitor AI hallucinations and model drift continuously, keep clear human appeal paths.</p></div>
  </div>
  <p class="small">A <b>black-box decision</b> is one where you see the inputs and the result but cannot tell how or why the model got there. Why it happens: high model complexity (huge numbers of weights in deep networks and LLMs), proprietary secrecy (vendors keep models closed), and opacity versus accuracy (a model can be accurate without being transparent, and an explanation alone does not prove a decision is fair or bug-free).</p>

  <h3>Human attention: ethical UX vs dark patterns</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Manipulative design (avoid)</th><th>Humane design (adopt)</th></tr></thead><tbody>
  <tr><td>Endless variable-reward feeds engineered to exploit boredom</td><td><b>Intentional friction:</b> natural stopping cues and session summaries</td></tr>
  <tr><td><b>Roach motels:</b> one-click sign-up, impossible cancellation</td><td><b>Quiet defaults:</b> users opt into notifications on purpose</td></tr>
  <tr><td>Guilt-tripping copy (&ldquo;No thanks, I hate saving money&rdquo;)</td><td><b>Clear pricing:</b> transparent costs, instant self-serve cancellation</td></tr>
  <tr><td>Constant default notifications fragmenting attention</td><td><b>Respectful metrics:</b> measure satisfaction, not just screen time</td></tr></tbody></table></div>
  <p class="small"><b>How an endless variable-reward feed works (slide):</b> <b>infinite scroll</b> removes the bottom of the page, the natural stopping cue; <b>variable rewards</b> (B.F. Skinner&rsquo;s research, the slot-machine effect) mean most posts are average but every few swipes brings something great, and the unpredictability triggers dopamine spikes; and <b>exploiting boredom</b> means the app loads instantly and needs no effort, so any spare moment becomes a reflex to open it. <b>My own link:</b> this is the internal-trigger design and session sparseness from Topic 6, seen from the ethics side.</p>

  <h3>Security, culture and footprint</h3>
  <div class="cards3">
    <div class="c"><h4>Cybersecurity as a moral obligation</h4><p><b>Secure architecture:</b> security in CI/CD from day one, zero-trust access, multi-factor authentication. <b>Honest breach disclosure:</b> never hide incidents to protect stock or PR; notify users quickly with clear steps. <b>Abuse prevention:</b> red-team for fraud, harassment and deepfakes; rate limits and safety guardrails early. <b>Reliability:</b> failover and disaster recovery; report downtime on public status pages.</p></div>
    <div class="c"><h4>An ethical start-up culture</h4><p>Culture starts at the founding table: <b>what a start-up rewards in its KPIs becomes its real moral code</b>. Psychological safety (engineers can flag risks without retaliation; anonymous escalation). Diverse teams spot blind spots; include ethicists, domain experts and end users in testing. Aligned capital: choose investors who value sustainable, compliant growth and reject growth-at-all-costs targets.</p></div>
    <div class="c"><h4>Digital sustainability and inclusion</h4><p><b>Green software:</b> optimise code and AI inference to save energy, choose renewable-powered cloud regions, cut bloated media and redundant storage, avoid planned obsolescence. <b>Inclusive access:</b> follow WCAG (Web Content Accessibility Guidelines, the global standard for usable content for people with disabilities), build light apps for low-end phones and slow networks, support local languages, bridge the digital divide.</p></div>
  </div>

  <h3>Pre-launch ethics checklist</h3>
  {d_chk}
  <div class="tbl-wrap"><table><thead><tr><th>Check</th><th>Question to answer before launch (slide)</th></tr></thead><tbody>
  <tr><th>1. Purpose check</th><td>Does this feature genuinely solve a user need without exploiting vulnerabilities?</td></tr>
  <tr><th>2. Privacy audit</th><td>Have we minimised data collection, encrypted sensitive fields and enabled easy deletion?</td></tr>
  <tr><th>3. Bias and safety test</th><td>Did we test edge cases across diverse user groups and red-team for abuse?</td></tr>
  <tr><th>4. Transparency review</th><td>Are pricing, AI involvement and algorithmic decisions clear to an everyday user?</td></tr>
  <tr><th>5. Kill-switch readiness</th><td>Do we have monitoring and human override controls if the system behaves unexpectedly?</td></tr></tbody></table></div>
  <p class="small"><b>My own link:</b> the five checks line up with the five pillars: purpose with beneficence, privacy and safety with non-maleficence, transparency with explicability, bias testing with justice, and quiet, honest design with autonomy. The slides do not draw this link.</p>
'''
    w8_terms = terms([
     ('Ethical debt', 'The cost later of early short-cuts that ignored ethics (slide phrase, by analogy with technical debt).'),
     ('Beneficence', 'Create genuine value that improves lives.'),
     ('Non-maleficence', 'Do no harm: foresee misuse, leaks and side effects before launch.'),
     ('Autonomy', 'Respect user choice: no manipulation, no forced lock-in.'),
     ('Justice', 'Fair access; no algorithmic discrimination.'),
     ('Explicability', 'Decisions are transparent, understandable and auditable.'),
     ('Vendor lock-in', 'Deliberate barriers that make leaving for a competitor costly or impossible.'),
     ('Algorithmic discrimination', 'Automated systems giving unfair outcomes to some groups, often by inheriting human bias.'),
     ('Data minimisation', 'Collect only the data the core function needs.'),
     ('Purpose limitation', 'Do not reuse data for a new purpose without fresh, explicit consent.'),
     ('GDPR / PDPA', 'General Data Protection Regulation (EU) / Personal Data Protection Act (Malaysia).'),
     ('Telemetry', 'Automatic diagnostics, usage stats and error reports an app sends back.'),
     ('Explainable AI (XAI)', 'AI whose decisions come with understandable reasons.'),
     ('Black-box decision', 'A model output whose reasoning you cannot see, only inputs and result.'),
     ('Human in the loop', 'Humans stay accountable for, and can appeal, critical automated decisions.'),
     ('Dark pattern', 'A design that manipulates users against their interest (roach motel, guilt-tripping, endless feeds).'),
     ('Roach motel', 'Easy to get in (one-click sign-up), impossible to get out (cancellation).'),
     ('Red-teaming', 'Deliberately attacking your own product to find abuse and safety gaps (my plain gloss; the slide uses the term).'),
     ('WCAG', 'Web Content Accessibility Guidelines, the global accessibility standard.'),
    ])
    w8_boss = ''.join([
     qa('Give the four reasons the slides say ethics matters when building tech.',
      '<p>Speed versus responsibility (move fast breaks trust; short-cuts become ethical debt), trust as a growth engine (users, enterprise clients, talent and investors choose ethical firms), scale amplifies impact (small flaws reach millions), long-term viability (dark patterns cause churn, regulations punish, ethical products endure).</p>', 1),
     qa('Name and explain the five pillars of responsible tech development.',
      '<p>Beneficence: real value. Non-maleficence: anticipate misuse and harm before launch. Autonomy: respect agency, no manipulation or forced lock-in. Justice: fair access, no algorithmic discrimination. Explicability: transparent, understandable, auditable decisions.</p>', 2),
     qa('A fitness app wants to sell users&rsquo; location history to an ad broker. Which principles and red flags apply?',
      '<p>Purpose limitation (no reuse without fresh, explicit consent) and the red flag &ldquo;selling behavioural profiles to third-party data brokers&rdquo;; also data minimisation if location is not needed for the core function. Applying them to this app is my example.</p>', 3),
     qa('What is a black-box decision, and give the three reasons it happens.',
      '<p>An AI output where you see inputs and result but not how or why. Causes: high model complexity, proprietary secrecy, and opacity versus accuracy (accurate is not the same as transparent, and an explanation does not prove fairness).</p>', 4),
     qa('List three manipulative designs and the humane design that replaces each.',
      '<p>Endless variable-reward feeds &rarr; intentional friction (stopping cues, session summaries). Roach motels &rarr; clear pricing with instant self-serve cancellation. Constant default notifications &rarr; quiet defaults (opt in). Guilt-tripping copy &rarr; respectful design and metrics of satisfaction, not screen time.</p>', 5),
     qa('Explain the three parts of an &ldquo;endless variable-reward feed engineered to exploit boredom&rdquo;.',
      '<p>Endless feed: infinite scroll removes the natural stopping cue. Variable rewards: unpredictable good posts work like a slot machine and trigger dopamine (Skinner). Exploit boredom: instant, effortless loading turns every spare moment into a reflex to open the app.</p>', 6),
     qa('What do the slides say about security breaches and about KPIs?',
      '<p>Breaches: never hide incidents to protect stock or PR; notify affected users quickly with clear remediation steps. KPIs: what a start-up rewards in its KPIs becomes its true moral code.</p>', 7),
     qa('Give the five pre-launch checks.',
      '<p>Purpose check, privacy audit, bias and safety test, transparency review, kill-switch readiness (monitoring and human override).</p>', 8),
     qa('Use the slides to judge Wanna Rich Sdn Bhd.',
      '<p>The slides pose it as a question. <b>My own answer from the deck:</b> the owner spends borrowed money while the client trusts blindly, which invites hiding things and short-cuts; it breaks explicability (not transparent), non-maleficence (a poor, expensive product harms the client) and the idea that trust is the growth engine. The fix in the deck&rsquo;s terms is honest disclosure and incentives (KPIs) that reward delivery, not spending.</p>', 9),
    ])

    D['vis'] = {6: w6_vis, 7: w7_vis, 8: w8_vis}
    D['terms'] = {6: w6_terms, 7: w7_terms, 8: w8_terms}
    D['boss'] = {6: w6_boss, 7: w7_boss, 8: w8_boss}
    D['psn'] = {
     6: psn('Phones and mobile apps already run daily life. What is the next big thing, and what is it doing to people?',
            'Map the trajectory (4th revolution, metaverse, digital twin, Tactile Internet, IoNT), see the human cost, and build with a lightbulb moment plus wisdom as culture, economy and technology push each other.',
            'You have an idea for the next wave. But building a real tech company brings costs, pricing, readiness, stakeholders and funding.'),
     7: psn('A good idea is not a company: costs, pricing, readiness, stakeholders and funding can each become your nightmare.',
            'Minimise CAPEX and optimise OPEX, price with Van Westendorp, measure TRL and MRL, manage stakeholders in three steps, and mix funding sources.',
            'Money and client trust give power. What stops a start-up from cutting corners with them?'),
     8: psn('Money, data and client trust can be misused, and software spreads any harm to millions.',
            'Five pillars, privacy by design, fair and explainable AI, humane UX, security as a duty, an ethical culture and a five-step pre-launch checklist.',
            'This closes the course loop: CLO3 (ethics and social issues) from Topic 1 is now covered.'),
    }
    D['weeks'] = [
     (6, 'Digital transformation: what comes after the smartphone', 'Where mobile tech is heading, what it does to people, and how business changes with it (deck 9).'),
     (7, 'Building a tech company: costs, pricing, readiness, funding', 'The factors that can make or break an IT start-up (deck 10, filed as &ldquo;Data Communication&rdquo;).'),
     (8, 'Ethics in tech and IT start-ups', 'Building responsible, human-centric technology (deck 11).'),
    ]
    D['story'] = [
     (6, 'Digital transformation', 'Phones already run daily life; what is the next big thing, and what does it do to us?',
      'The revolutions trajectory, digital twins, Tactile Internet, IoNT, the human cost, lightbulb plus wisdom, the symbiotic loop, Business 3.0.',
      'An idea for the next wave still has to become a real company.'),
     (7, 'Building a tech company', 'Costs, pricing, readiness, stakeholders and funding can each sink a start-up.',
      'CAPEX vs OPEX, Van Westendorp pricing, TRL and MRL, stakeholder management, five funding categories.',
      'With money and client trust in hand, what stops a company from cutting corners?'),
     (8, 'Ethics in tech start-ups', 'Money, data and trust can be misused, and software scales harm fast.',
      'Five pillars, privacy by design, fair AI, humane UX, security, culture and the pre-launch checklist.',
      'The course loop closes: ethics (CLO3) is covered.'),
    ]
    D['numbers'] = [('186 / 58-63', 'daily phone checks / conservative pickups (different sources)'), ('69%', 'pickups under 2 minutes'),
                    ('2035', 'predicted death of the smartphone (AR glasses)'), ('98%+', 'Android plus iOS share'), ('25x', 'cheaper mobile data after 2015/16'),
                    ('3', 'waves: Business 1.0 / 2.0 / 3.0+'), ('12', 'factors on the issues wheel'), ('1 year', 'CAPEX over / OPEX under'),
                    ('4', 'Van Westendorp questions'), ('$26 / 3%', 'slide example optimal price / share saying too cheap or too expensive'),
                    ('$20', 'ChatGPT Plus monthly price from a Van Westendorp survey'), ('0 to 9', 'TRL and MRL levels'), ('3', 'stakeholder management steps'),
                    ('5', 'funding categories'), ('5', 'pillars of responsible tech'), ('5', 'pre-launch ethics checks')]
    D['traps'] = [
     'CAPEX is depreciated over years; OPEX is 100% deducted in the year incurred. Do not swap them.',
     'Most modern dev tools are SaaS subscriptions, so OPEX, not CAPEX.',
     'TRL asks &ldquo;can we build it?&rdquo;; MRL asks &ldquo;will they pay?&rdquo;. MTRL is both together.',
     'Van Westendorp optimal price = where fewest say too cheap <b>or</b> too expensive, not the cheapest price.',
     'Primary stakeholders are directly affected; secondary ones indirectly. Internal/external is a separate split.',
     'Non-dilutive funding (grants, cloud credits) does not give away shares; equity and VC do.',
     'Non-maleficence = avoid harm; beneficence = do good. Explicability = transparency of decisions.',
     'Session sparseness (micro-checks), not total screen time, predicted stress in the Aalto study.',
     'Deck 10 is filed as &ldquo;Data Communication&rdquo;, but its content is building a tech company.',
    ]
    D['cards'] = [
     ('Five industrial revolutions', 'Water and steam, electricity, automation, cyber-physical (we are here), metaverse (5th?).'),
     ('Digital twin', 'Data-driven virtual copy of a real thing or process, synced at set frequency and fidelity; physical or conceptual.'),
     ('Tactile Internet', 'Carries touch and actuation in real time; haptic communication is its main use.'),
     ('Session sparseness', 'Short repeated micro-checks; predicted stress better than total screen time (Aalto).'),
     ('Why smartphones won', 'Network effect, affordable hardware, the 2015/16 data boom.'),
     ('Lightbulb vs wisdom', 'Idea that sparks the invention vs judgement that keeps it running. Discovery, execution, iteration.'),
     ('Symbiotic loop', 'Culture, economy and technology reinforce each other around the digital shift.'),
     ('Business 1.0 / 2.0 / 3.0+', 'Linear assets / digital platforms / AI-native with agents and Outcome-as-a-Service.'),
     ('CAPEX vs OPEX', 'Upfront asset over a year, depreciated / recurring cost under a year, fully deducted. Minimise CAPEX, optimise OPEX.'),
     ('Van Westendorp questions', 'Too expensive; expensive but acceptable; bargain but acceptable; too cheap.'),
     ('TRL vs MRL', 'Technology maturity (can we build it?) vs market readiness (will they pay?), each 0 to 9.'),
     ('Stakeholder steps', 'Identify, analyse power and interest, plan and update engagement.'),
     ('Five funding categories', 'Internal, debt, equity/VC, grants/non-dilutive, community/alternative.'),
     ('Five pillars of responsible tech', 'Beneficence, non-maleficence, autonomy, justice, explicability.'),
     ('Privacy by design', 'Data minimisation, purpose limitation, end-to-end security, user ownership.'),
     ('Pre-launch ethics checklist', 'Purpose, privacy, bias and safety, transparency, kill switch.'),
    ]
    return D
