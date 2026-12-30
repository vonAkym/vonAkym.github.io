#!/usr/bin/env python3
"""CPC357 IoT Architecture and Smart Applications notes page.
Sources (all from the owner's folders and uploads): this year's decks Lecture 1 Introduction to IoT (added 11 Nov 2026), 2 Sensors and Actuators,
3 IoT Circuit, 4 Embedded System, 5 IoT Networks (Mohd Nadhir Ab Wahab, USM); IoT Networks, IoT Protocols (updated) and Cloud Technology v2
(Yung-Wey Chong, USM, added 30 Dec 2026); older Learning Materials decks for extra depth and for Topic 7, which this year's files do not cover yet:
Chapters 1 and 2 (Yung-Wey Chong) and the Data Analytics and Security decks (Mohd Nadhir, 2024/25); the project brief.
Content rules: only what is in the decks; my own summaries, calculations and readings of figures are labelled on the page.
Diagrams are redrawn as inline SVG; no slide images.

Topics: 1 = Lecture 1 + older Chapters 1+2, 2 = Sensors and Actuators, 3 = IoT Circuit + Embedded System, 4 = IoT Networks, 5 = IoT Protocols,
6 = Cloud Technology (4 to 6 are in cpc357_more.py), 7 = Data Analytics + Security.
Quick checks, scenarios, mock tests and progress tracking are in cpc357_engage.py (localStorage key storymode-cpc357-v1)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # repo root (the folder that GitHub Pages serves)
from notes_lib import mindmap, terms, psn, qa, week, E
from cpc357_engage import quiz, scenario, mock, done_button, progress_bar
from engage_lib import flashcards
import cpc357_more

OUT = os.path.join(ROOT, 'cpc357')
os.makedirs(OUT, exist_ok=True)


# ====================================================================== tiny SVG helpers (same idea as build_cmt323.py)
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


def ln(x1, y1, x2, y2, dash=False):
    return f'<line class="ln{" dash" if dash else ""}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'

# ====================================================================== mind maps
MAPS = {
1: mindmap('IoT System',
  [('What IoT is', ['Devices with sensors, actuators', 'Collect and exchange data', 'Sensed, controlled remotely', 'Term: Kevin Ashton, 1999']),
   ('Five key features', ['AI', 'Connectivity', 'Sensors', 'Active engagement', 'Small devices']),
   ('Good and bad', ['+ Engagement, optimisation', '+ Less waste, better data', '- Security, privacy', '- Complexity, flexibility', '- Compliance'])],
  [('Enablers', ['Sensors and actuators', 'Smartphone, smart devices', 'Embedded systems', 'Connectivity, computing']),
   ('Ecosystem', ['IoT devices and hub', 'Internet network', 'Company platform, analytics', 'IoT remote sends commands']),
   ('Older deck adds', ['Eight design considerations', 'Gateway: four jobs', 'Stack: CoAP, MQTT, UDP', 'Four challenges'])],
  'Mind map of Topic 1: what IoT is, its five key features, advantages and disadvantages, enablers, ecosystem, and the older deck additions'),
2: mindmap('Sensors and Actuators',
  [('Sensors', ['Output for a measurand', 'A transducer', 'Passive or active', 'Analog or digital']),
   ('Choosing one', ['Environment: temperature, size', 'Economics: cost, lifetime', 'Sensitivity, range, linearity', 'Response time, stability']),
   ('Sensor chain', ['Sensing element', 'Signal conditioning', 'ADC: sample, quantize, encode', 'Errors and calibration'])],
  [('Examples', ['Temperature, humidity', 'Accelerometer, gyro', 'Light, ultrasonic', 'Ultrasonic: echo timing']),
   ('Actuators', ['Produce action or motion', 'Hydraulic: big force', 'Pneumatic: air, quick', 'Electric: precise']),
   ('Electric kinds', ['Solenoid (linear)', 'DC and AC motor', 'Stepper and servo', 'Heater, light, siren']),
   ('The loop', ['Sensor measures', 'Controller decides', 'Actuator acts'])],
  'Mind map of Topic 2: sensors, how to choose them, the signal chain, and the types of actuators'),
3: mindmap('Circuit and Embedded',
  [('Basic circuit', ['Source, closed path, load', 'Current, voltage, resistance', 'Ohm: V = I x R', 'Open path: nothing works']),
   ('Series', ['Same current everywhere', 'Resistances add up', 'Voltage drops add up', 'One break stops all']),
   ('Parallel', ['Same voltage on each branch', 'Branch currents add up', 'Total R is smaller', 'Branches work separately'])],
  [('Embedded system', ['Hardware plus software', 'One task, runs alone', 'Real-time limits', 'Microcontroller on a chip']),
   ('Boards', ['Arduino', 'Raspberry Pi', 'Maker Feather AIoT S3', 'Factors: power, memory, pins']),
   ('Arduino program', ['setup() once, loop() forever', 'pinMode, digitalWrite', 'digitalRead, analogRead', 'analogWrite, servo write'])],
  'Mind map of Topic 3: circuit basics with Ohm law, series and parallel circuits, and embedded systems programming'),
7: mindmap('Data and Security',
  [('Data in IoT', ['Volume, velocity, veracity', 'Garbage in, garbage out', 'Noise, anomalies, gaps']),
   ('Quality fixes', ['Noise reduction', 'Anomaly detection, cleansing', 'Missing value prediction', 'Data fusion']),
   ('Analytics', ['Predictive maintenance', 'Smart-city traffic signals', 'Edge computing for volume'])],
  [('Databases', ['RDBMS: schema, ACID', 'NoSQL: flexible, BASE', 'Scale up vs scale out']),
   ('Security', ['Confidentiality', 'Integrity', 'Availability', 'Authentication, encryption']),
   ('Trust and privacy', ['Secure protocols: TLS, DTLS', 'Data minimisation', 'User consent', 'Transparency']),
   ('Real attacks', ['Mirai: default passwords', 'Verkada, Ring cameras', 'SILEX, ChargePoint'])],
  'Mind map of Topic 7: IoT data quality, analytics and databases, and security, trust and privacy'),
}

SRC12 = '<p class="small src"><b>Source of this topic:</b> this year&rsquo;s Lecture 1, &ldquo;Introduction and Architecture of IoT System&rdquo; (dated 11 Nov 2026, Mohd Nadhir Ab Wahab). Most of its 26 slides are pictures and charts, so several parts below are my reading of a figure, and I say so. The last part, marked &ldquo;older deck&rdquo;, comes from the Learning Materials Chapters 1 and 2 (Dr Yung-Wey Chong), which go deeper into architecture.</p>'
SRC2 = '<p class="small src"><b>Source of this topic:</b> this year&rsquo;s Lecture 2 (7 Oct 2026, Mohd Nadhir Ab Wahab). Where marked &ldquo;older deck&rdquo;, the point comes from the Learning Materials Chapter 3 (Dr Chong), which covers the same topic in more depth.</p>'

# ====================================================================== topic 1
d_sys = svg(700, 150,
    box(8, 36, 100, 56, ['Sensors', 'detect'], small_rest=True) + box(128, 36, 100, 56, ['Embedded', 'device'], small_rest=True)
    + box(248, 36, 100, 56, ['Gateway', 'aggregate'], small_rest=True) + box(368, 36, 100, 56, ['Network', 'wireless, IP'], small_rest=True)
    + box(488, 36, 100, 56, ['Cloud', 'store, analyse'], small_rest=True) + box(608, 36, 86, 56, ['User', 'interface'], 'bxs', small_rest=True)
    + ''.join(arr(108 + 120 * i, 64, 128 + 120 * i, 64, 'sy') for i in range(5))
    + txt(350, 20, 'Older deck: my own sketch of the parts named across Chapters 1 and 2', 'ts')
    + txt(68, 124, 'Actuators act on the', 'ts') + txt(68, 140, 'result (Topic 2)', 'ts')
    + arr(68, 112, 68, 96, 'sy', dash=True),
    'Sketch of an IoT system: sensors, embedded device, gateway, network, cloud and user interface, with actuators acting on the result', 'sy')

d_eco = svg(700, 284,
    box(10, 20, 150, 56, ['IoT company', 'or platform'], small_rest=True) + box(10, 180, 150, 56, ['IoT remote', 'the user side'], 'bxs', small_rest=True)
    + box(255, 96, 140, 60, ['Internet', 'network'], small_rest=True) + box(470, 96, 100, 60, ['IoT hub'])
    + ''.join(box(612, 14 + 62 * i, 82, 40, ['Device'], bold=False) for i in range(4))
    + arr(85, 76, 85, 180, 'ec') + txt(92, 132, 'analytics', 'ts', 'start')
    + arr(160, 196, 262, 152, 'ec') + txt(232, 190, 'command,', 'ts', 'start') + txt(232, 206, 'request for info', 'ts', 'start')
    + arr(262, 104, 160, 60, 'ec') + txt(222, 70, 'data', 'ts', 'start')
    + arr(395, 112, 470, 112, 'ec') + txt(432, 100, 'command', 'ts')
    + arr(470, 140, 395, 140, 'ec') + txt(432, 160, 'data', 'ts')
    + ''.join(arr(570, 126, 612, 34 + 62 * i, 'ec', both=True) for i in range(4))
    + txt(350, 272, 'Redrawn from the slide figure: commands flow out to the devices, data flows back', 'ts'),
    'Redrawn IoT ecosystem: IoT devices exchange commands and data with an IoT hub, the hub with the internet network, the network sends data to the company platform, analytics reach the IoT remote, and the remote sends commands back through the network', 'ec')

d_io = svg(700, 130,
    box(10, 36, 170, 56, ['Sensors', 'physical to electrical'], small_rest=True) + box(265, 36, 170, 56, ['IoT system'], 'bxs')
    + box(520, 36, 170, 56, ['Actuators', 'electrical to physical'], small_rest=True)
    + arr(180, 64, 265, 64, 'io') + arr(435, 64, 520, 64, 'io')
    + txt(350, 118, 'Redrawn from the slide: sensors are the inputs, actuators are the outputs', 'ts'),
    'Redrawn: sensors feed the IoT system and the IoT system drives actuators', 'io')

_impact = [('Internet of things', 72), ('Artificial intelligence', 68), ('Cloud infrastructure', 64), ('Big data / analytics', 54), ('Nanotechnology', 44),
           ('Advanced robotics / RPA', 40), ('Sensors', 40), ('Blockchain', 17), ('3D printing', 10), ('Augmented reality', 9), ('Quantum computing', 7), ('Edge computing', 6)]
bars_impact = ('<div class="bars" role="table" aria-label="Share of organisations expecting each Industry 4.0 technology to have the most profound impact">'
               + ''.join(f'<div class="row" role="row"><span role="cell">{E(n)}</span><span class="track" aria-hidden="true"><span class="fill" style="width:{v}%"></span></span><span role="cell"><b>{v}%</b></span></div>' for n, v in _impact)
               + '</div>')

w1_vis = f'''
  {SRC12}
  <h3>What IoT is</h3>
  <p class="small">The <b>Internet of Things (IoT)</b> is the internetworking of physical devices, vehicles, buildings and other items that have electronics, software, sensors, actuators and network connectivity built in, so they can <b>collect and exchange data</b>. The slide also calls these &ldquo;connected devices&rdquo; and &ldquo;smart devices&rdquo;. In 2013 the Global Standards Initiative on Internet of Things (IoT-GSI) defined IoT as &ldquo;the infrastructure of the information society&rdquo;. The point of it: objects can be <b>sensed and/or controlled remotely</b> over the network that already exists, which ties the physical world into computer systems and gives better <b>efficiency, accuracy and economic benefit</b>.</p>

  <h3>How it got here (timeline slide)</h3>
  <ol class="tl">
    <li><b>1999</b><span>The term &ldquo;Internet of Things&rdquo; is used by Kevin Ashton (MIT) in a presentation about RFID technology to Procter &amp; Gamble. It described a future where all kinds of electronic devices link to each other through the Internet.</span></li>
    <li><b>2000</b><span>LG announces its first Internet refrigerator plans.</span></li>
    <li><b>2004</b><span>The number of active mobile connected devices passes the number of people in the world.</span></li>
    <li><b>2017</b><span>Amazon&rsquo;s Alexa stands out at CES (a consumer electronics show; my gloss) as a would-be &ldquo;IoT operating system&rdquo;, appearing in Ford cars, LG&rsquo;s new refrigerator and Huawei&rsquo;s Mate 9 phone.</span></li>
    <li><b>2022</b><span>5G expanding (the slide spells it &ldquo;Expending&rdquo;).</span></li>
  </ol>

  <h3>Why people care: the four numbers slides</h3>
  <p class="small"><b>1. Impact.</b> A survey chart (source on the slide: Deloitte Global analysis, N = 2,029) asks which Industry 4.0 technologies are expected to have the most profound impact on the organisation. IoT is first.</p>
  {bars_impact}
  <p class="small"><b>2. Market forecast.</b> The figure adds up nine &ldquo;settings&rdquo; to a total potential impact of <b>$3.9 trillion to $11.1 trillion per year in 2025</b>. The slide shows no source for it.</p>
  <div class="tbl-wrap"><table><thead><tr><th>Setting</th><th>Example use on the figure</th><th>Value per year</th></tr></thead><tbody>
  <tr><th>Factories</th><td>Operations and equipment optimisation</td><td>$1.2T to $3.7T</td></tr>
  <tr><th>Cities</th><td>Public health and transportation</td><td>$930B to $1.7T</td></tr>
  <tr><th>Human</th><td>Health and fitness</td><td>$170B to $1.6T</td></tr>
  <tr><th>Retail environments</th><td>Automated checkout</td><td>$410B to $1.2T</td></tr>
  <tr><th>Worksites</th><td>Operations optimisation, health and safety</td><td>$160B to $930B</td></tr>
  <tr><th>Outside</th><td>Logistics and navigation</td><td>$560B to $850B</td></tr>
  <tr><th>Vehicles</th><td>Autonomous vehicles and condition-based maintenance</td><td>$210B to $740B</td></tr>
  <tr><th>Home</th><td>Chore automation and security</td><td>$200B to $350B</td></tr>
  <tr><th>Offices</th><td>Security and energy</td><td>$70B to $150B</td></tr></tbody></table></div>
  <p class="small">The order (largest upper value first) is mine; the figure arranges them in a circle. Factories is the largest setting and Offices the smallest.</p>
  <p class="small"><b>3. Growth.</b> The &ldquo;explosion of connected possibility&rdquo; chart plots connected devices by year.</p>
  <div class="tbl-wrap"><table><thead><tr><th>Year</th><td>1992</td><td>2003</td><td>2009</td><td>2012</td><td>2013</td><td>2014</td><td>2015</td><td>2016</td><td>2017</td><td>2018</td><td>2019</td><td>2020</td></tr></thead><tbody>
  <tr><th>Devices</th><td>1 million</td><td>0.5 billion</td><td>&ldquo;IoT inception&rdquo;</td><td>8.7 B</td><td>11.2 B</td><td>14.4 B</td><td>18.2 B</td><td>22.9 B</td><td>28.4 B</td><td>34.8 B</td><td>42.1 B</td><td>50.1 B</td></tr></tbody></table></div>
  <p class="small">The 2009 point carries no device count on the chart, only the label &ldquo;IoT inception&rdquo;. The small print under each point is too blurred in the PDF to read reliably, so I left it out.</p>
  <p class="small"><b>4. Need.</b> The &ldquo;2020&rdquo; slide gives five headline figures: <b>4 billion</b> connected people, <b>$4 trillion</b> revenue opportunity, <b>25+ million</b> apps, <b>25+ billion</b> embedded and intelligent systems, <b>50 trillion GB</b> of data.</p>
  <p class="small"><b>My note:</b> these are forecasts made years ago for 2020 and 2025, not measured results, and they come from different sources. That is why the growth chart says 50.1 billion devices in 2020 while the &ldquo;need&rdquo; slide says 25+ billion embedded and intelligent systems. Learn each number with its slide.</p>

  <h3>Five key features</h3>
  <div class="cards3">
    <div class="c"><h4>AI</h4><p>IoT makes almost anything &ldquo;smart&rdquo; by combining data collection, artificial intelligence algorithms and networks. Slide example: a refrigerator and cabinets that notice milk and cereal running low and place an order with your grocer.</p></div>
    <div class="c"><h4>Connectivity</h4><p>New networking technologies mean networks are no longer tied only to major providers. They can be much smaller and cheaper and still practical. IoT builds these small networks between its devices.</p></div>
    <div class="c"><h4>Sensors</h4><p>Without sensors IoT loses its distinction. They turn a standard passive network of devices into an active system that can integrate with the real world.</p></div>
    <div class="c"><h4>Active engagement</h4><p>Most interaction with connected technology today is passive. IoT brings active engagement with content, products and services.</p></div>
    <div class="c"><h4>Small devices</h4><p>Devices keep getting smaller, cheaper and more powerful. IoT uses purpose-built small devices to get precision, scalability and versatility.</p></div>
  </div>

  <h3>Advantages and disadvantages</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Four advantages</th><th>What the slide says</th></tr></thead><tbody>
  <tr><th>Improved customer engagement</th><td>Current analytics have blind spots and accuracy flaws, and engagement stays passive. IoT gives richer, more effective engagement with audiences.</td></tr>
  <tr><th>Technology optimisation</th><td>The same technologies and data that improve the customer experience also improve device use and help improve the technology. IoT opens up critical functional and field data.</td></tr>
  <tr><th>Reduced waste</th><td>IoT makes areas of improvement clear. It gives real-world information, so resources are managed more effectively.</td></tr>
  <tr><th>Enhanced data collection</th><td>Modern data collection is limited and designed for passive use. IoT places it where people actually want to analyse the world, giving an accurate picture of everything.</td></tr></tbody></table></div>
  <div class="tbl-wrap"><table><thead><tr><th>Five disadvantages</th><th>What the slide says</th></tr></thead><tbody>
  <tr><th>Security</th><td>An ecosystem of constantly connected devices talking over networks offers little control despite security measures, so users are exposed to attackers.</td></tr>
  <tr><th>Privacy</th><td>IoT yields a lot of personal data in extreme detail, without the user actively taking part.</td></tr>
  <tr><th>Complexity</th><td>Design, deployment and maintenance are complicated because many technologies, including new ones, are used together.</td></tr>
  <tr><th>Flexibility</th><td>Worry about how easily one IoT system integrates with another; people fear ending up with several conflicting or locked systems.</td></tr>
  <tr><th>Compliance</th><td>IoT must follow regulations like any business technology, and its complexity makes that very hard.</td></tr></tbody></table></div>

  <h3>Where the technology is heading (roadmap figure)</h3>
  <p class="small">The roadmap (source on the slide: SRI Consulting Business Intelligence) plots &ldquo;technology reach&rdquo; against time from 2000 to past 2020 as four steps. The position of each step on the time axis is approximate on the figure, so I give no exact year per step.</p>
  <div class="tbl-wrap"><table><thead><tr><th>Step</th><th>What it does</th><th>What pushes it (label beside the step)</th></tr></thead><tbody>
  <tr><th>1. Supply-chain helpers</th><td>RFID tags for routing, inventorying and loss prevention.</td><td>Demand for expedited logistics.</td></tr>
  <tr><th>2. Vertical-market applications</th><td>Surveillance, security, healthcare, transport, food safety, document management.</td><td>Cost reduction leading to diffusion into a second wave of applications.</td></tr>
  <tr><th>3. Ubiquitous positioning</th><td>Locating people and everyday objects.</td><td>Ability of devices located indoors to receive geological signals.</td></tr>
  <tr><th>4. Physical-world web</th><td>Teleoperation and telepresence: monitor and control distant objects.</td><td>Miniaturisation, power-efficient electronics and available spectrum.</td></tr></tbody></table></div>
  <p class="small">Beyond step 4 the arrow points to &ldquo;software agents and advanced sensor fusion&rdquo;. Which label pushes which step is my reading of where the labels sit on the figure.</p>

  <h3>Where IoT is used</h3>
  <p class="small">The slide (its title is cut off as &ldquo;How IoT&rdquo;) shows eight application areas all joined to one <b>network</b> in the middle:</p>
  <ul class="chips-row"><li>Consumer and home</li><li>Smart infrastructure</li><li>Security and surveillance</li><li>Healthcare</li><li>Transportation</li><li>Retail</li><li>Industrial</li><li>Others</li></ul>

  <h3>From devices to insights (framework figure)</h3>
  <p class="small">The &ldquo;IoT Insights&rdquo; slide shows one vendor&rsquo;s framework as three layers. Read it from the top down; I describe the layers and leave out the product branding.</p>
  <div class="layers">
    <div class="l"><b>1. Connect devices</b><span>Cameras, smart watch, mobiles, sensors, GPS services, smart glasses. Two ways in: <strong>REST and real-time APIs</strong> (connect the app with data coming from devices) and <strong>MQTT</strong> (the device or an edge gateway pushes data on the open, lightweight MQTT protocol). An identity and security framework sits under this layer.</span></div>
    <div class="l"><b>2. Data blend, associate and enrich</b><span>Big data integration and analytics. Tools shown: MongoDB, Spark, Hadoop.</span></div>
    <div class="l"><b>3. Real-time insights and analytics</b><span>Real-time insights, actionable alerts, enterprise system integration, data lakes.</span></div>
  </div>
  <p class="small">REST and MQTT are explained in Topic 5; databases and big data in Topic 7.</p>

  <h3>The IoT ecosystem</h3>
  {d_eco}
  <p class="small"><b>My reading of the figure</b> (the slide has no text): many <b>IoT devices</b> talk to an <b>IoT hub</b>. The hub sends them commands and requests for information, and they send data back. The hub passes data through the <b>internet network</b> to the <b>IoT company or platform</b>, which runs <b>analytics</b>. The result reaches the <b>IoT remote</b> (the user&rsquo;s control point), which sends commands and requests back through the network to the hub. Commands go out, data comes back.</p>

  <h3>IoT enablers: what makes it possible</h3>
  {d_io}
  <div class="two"><div><h4>Sensor</h4><p>Measures physical parameters such as temperature, sound and light. It maps a <b>physical quantity into an electrical signal</b>.</p></div>
  <div><h4>Actuator</h4><p>Modifies physical parameters. It maps an <b>electrical signal into a physical quantity</b>.</p></div></div>
  <p class="small">A second slide names five more enablers with pictures only: <b>smartphone, connectivity, smart devices, embedded systems, computing</b>.</p>
  <div class="tbl-wrap"><table><thead><tr><th>Enabler</th><th>What the slides show</th></tr></thead><tbody>
  <tr><th>Smartphone sensors</th><td>Thirteen sensors around a phone: proximity, ambient light, CMOS imager (camera), GPS, accelerometer, humidity, microphone, touch, gyroscope, magnetometer, fingerprint, pressure, temperature.</td></tr>
  <tr><th>Smart devices</th><td>Photos only. My reading: a smart weighing scale with its phone app, smart glasses, and fitness watches and bands.</td></tr>
  <tr><th>Embedded systems</th><td>Three boards with their pin diagrams: Arduino Uno, Raspberry Pi 4 (GPIO pinout) and the Maker Feather AIoT S3, which is built on an ESP32-S3 WROOM-1 module and has a USB-C port, LiPo battery connector, reset, boot and user buttons, an RGB LED, a piezo buzzer with a mute switch, and Maker ports. Topic 3 covers these boards.</td></tr>
  <tr><th>Networks</th><td>A protocol-standards figure in four rows (below).</td></tr></tbody></table></div>
  <p class="small"><b>Maker Feather pins printed on the diagram</b> (useful for the lab): status LED D2, RGB LED D46, boot button D0, user button D3, piezo buzzer D12, peripheral power on/off D11, battery sense on A12.</p>
  <div class="tbl-wrap"><table><thead><tr><th>Row on the Networks figure</th><th>Standards shown</th></tr></thead><tbody>
  <tr><th>Application</th><td>ZigBee ZAL (SE 2.0), REST/HTTPS, CoAP, XMPP, SIP/SIMPLE, DDS-RTPS, MQTT, IEEE 1888, IEC standards (60870, 61850 and others), DNP, MODBUS</td></tr>
  <tr><th>Network</th><td>TCP/UDP, IPv6/IPv4, 802.1x / EAP-TLS based access control, 6LoWPAN (RFC 6282), ZigBee NWK</td></tr>
  <tr><th>Link</th><td>IEEE 802.15.4 MAC (with 802.15.4e enhancements), IEEE P1901.2 MAC</td></tr>
  <tr><th>PHY (physical)</th><td>IEEE 802.15.4 2.4 GHz DSSS, IEEE 802.15.4g, IEEE P1901.2 PHY; and, spanning link and PHY, IEEE 802.11 Wi-Fi, IEEE 802.3 Ethernet, IEEE 802.16 WiMax, 2G/3G/LTE mobile</td></tr></tbody></table></div>
  <p class="small">The lecturer shows this figure without explanation. You do not need every name; the point is that IoT uses <b>many standards at every layer</b>. Topics 4 and 5 explain the ones the course uses (Wi-Fi, 6LoWPAN, UDP, CoAP, MQTT).</p>

  <h3>Older deck: architecture in more depth</h3>
  <p class="small"><b>Everything from here to the end of this topic is from the older Learning Materials Chapters 1 and 2 (Dr Chong), not this year&rsquo;s Lecture 1.</b> It fills in the architecture that this year&rsquo;s slides only show as pictures. Confirm with your lecturer whether it is examinable.</p>
  <p class="small">The older slides describe how IoT works in four steps: <b>sensor, connectivity, data processing, user interface</b>. A second slide frames the value as <b>connect things, control anything, gain insights, take action</b>.</p>
  {d_sys}
  <h4>Design considerations (the eight on the older slide)</h4>
  <ul class="chips-row"><li>Scalability</li><li>Reliability and availability</li><li>Security and privacy</li><li>Performance</li><li>Interoperability</li><li>Power efficiency</li><li>Cost</li><li>Maintainability</li></ul>
  <p class="small">Interoperability means devices from different makers can work together. The slides use these eight as the checklist for the hospital scenario below.</p>
  <div class="tbl-wrap"><table><thead><tr><th>Scenario on the slide</th><th>Discussion questions on the slide</th></tr></thead><tbody>
  <tr><td>MediCare Hospital tracks 5000 medical assets (wheelchairs, IV pumps, monitors) in a 10-storey building. Assets move between floors; battery replacement about once a year; location within 5 metres; usage history kept; budget $200,000; HIPAA compliance needed.</td><td>Which sensors and why? How to trade location accuracy against battery life? Edge or cloud processing? Main security concerns and fixes?</td></tr></tbody></table></div>
  <p class="small"><b>The slides give no model answers.</b> Use the eight considerations, the gateway (below) and Topic 2 to argue your own.</p>

  <h4>Embedded system, gateway and wireless choice</h4>
  <div class="two"><div><h4>Embedded versus general-purpose</h4><p>An embedded system does one dedicated job inside a larger system, with tightly matched software (firmware), a microcontroller, low power, a minimal interface and a small size. A general-purpose computer runs many tasks, has a full operating system, and uses more power.</p></div>
  <div><h4>IoT gateway</h4><p>A device that connects IoT devices to the cloud. It <b>aggregates</b> data, <b>translates</b> protocols, gives a <b>secure</b> channel and does some <b>local processing</b>. Benefits: lower delay, less bandwidth (filter and combine before sending), better security by local encryption.</p></div></div>
  <p class="small"><b>My link:</b> the &ldquo;IoT hub&rdquo; in this year&rsquo;s ecosystem figure sits in the same place as the older deck&rsquo;s gateway, between the devices and the internet. The slides do not say they are the same thing.</p>
  <p class="small"><b>Choosing a wireless technology</b> (slide criteria): range, power use, data rate, delay, topology (point-to-point, star, mesh), cost, scalability, and the environment (indoor or outdoor, interference).</p>

  <h4>Protocol stack and challenges</h4>
  <div class="tbl-wrap"><table><thead><tr><th>Layer</th><th>Conventional web</th><th>IoT</th></tr></thead><tbody>
  <tr><th>Application and payload</th><td>HTML, XML, JSON over HTTP</td><td>Binary or JSON over CoAP or MQTT</td></tr>
  <tr><th>Transport</th><td>TCP or UDP</td><td>UDP</td></tr>
  <tr><th>Internet</th><td>IPv4, IPv6</td><td>IPv6 and IP routing, with 6LoWPAN</td></tr>
  <tr><th>Network and link</th><td>Ethernet MAC and PHY</td><td>802.X MAC and PHY</td></tr></tbody></table></div>
  <p class="small">The older deck&rsquo;s own advantage and disadvantage lists are shorter than this year&rsquo;s: less human effort and time, more automation, less waste; against security of confidential data, network attacks and privacy. For the exam, learn this year&rsquo;s four and five above.</p>
  <p class="small"><b>Four challenges:</b> security and privacy (encryption, authentication and access control, privacy rules such as PDPA); interoperability (many standards, need common frameworks); data analytics and AI (big data, predictive machine learning, AI-driven decisions); scalability and management (huge device counts, over-the-air updates, device lifecycle).</p>
'''
w1_terms = terms([
 ('IoT', 'Internetworking of physical devices, vehicles, buildings and other items with electronics, software, sensors, actuators and connectivity, so they collect and exchange data.'),
 ('IoT-GSI', 'Global Standards Initiative on Internet of Things. In 2013 it defined IoT as the infrastructure of the information society.'),
 ('RFID', 'The technology Kevin Ashton was presenting when he used the term IoT in 1999. The slide does not expand it; Topic 4 covers RFID.'),
 ('Industry 4.0', 'The label on the impact chart for the group of technologies it compares (IoT, AI, cloud and others). The slide does not define it.'),
 ('Five key features', 'AI, connectivity, sensors, active engagement, small devices.'),
 ('Active engagement', 'IoT lets people and products interact actively, instead of the passive engagement of most connected technology today.'),
 ('Sensor', 'Measures physical parameters; maps a physical quantity into an electrical signal.'),
 ('Actuator', 'Modifies physical parameters; maps an electrical signal into a physical quantity.'),
 ('IoT enablers', 'Sensors and actuators, plus smartphone, connectivity, smart devices, embedded systems and computing.'),
 ('IoT hub', 'The box in the ecosystem figure that all IoT devices connect to; it relays commands to them and data from them.'),
 ('IoT remote', 'The control point in the ecosystem figure that receives analytics and sends commands and requests for information.'),
 ('Teleoperation and telepresence', 'Monitoring and controlling distant objects; the fourth roadmap step.'),
 ('Four-step flow (older deck)', 'Sensor, connectivity, data processing, user interface.'),
 ('Embedded system', 'A computer built into a larger machine to do one dedicated task, with software tuned to its hardware.'),
 ('IoT gateway (older deck)', 'Device between IoT devices and the cloud: aggregates, translates protocols, secures and pre-processes data.'),
 ('Edge versus cloud processing', 'Processing near the device versus in the cloud. The older slides ask you to choose and justify; they give no rule.'),
 ('CoAP', 'Constrained Application Protocol, a light, HTTP-like protocol for small devices.'),
 ('MQTT', 'Message Queuing Telemetry Transport, a light publish/subscribe messaging protocol.'),
 ('6LoWPAN', 'A way to run IPv6 over low-power wireless links (named in the IoT stack).'),
 ('Interoperability', 'Devices and systems from different makers working together.'),
 ('PDPA', 'The privacy law named on the older challenges slide. The slide gives no detail on it.'),
])
w1_boss = ''.join([
 qa('Define the Internet of Things and say what it allows.',
  '''<p>IoT is the internetworking of physical devices, vehicles, buildings and other items embedded with electronics, software, sensors, actuators and network connectivity, which lets these objects collect and exchange data. It allows objects to be sensed and/or controlled remotely across existing network infrastructure, so the physical world is integrated more directly into computer-based systems, giving improved efficiency, accuracy and economic benefit.</p>''', 1),
 qa('Who used the term &ldquo;Internet of Things&rdquo; first on the slides, when, and in what setting? Give two later milestones.',
  '''<p>Kevin Ashton (MIT) in 1999, in a presentation about RFID technology made to Procter &amp; Gamble. Later milestones (any two): 2000, LG announces its first Internet refrigerator plans; 2004, active mobile connected devices pass the number of people in the world; 2017, Amazon&rsquo;s Alexa at CES; 2022, 5G expanding.</p>''', 2),
 qa('List the five key features of IoT and explain two of them.',
  '''<p>AI, connectivity, sensors, active engagement, small devices. AI: data collection, AI algorithms and networks make almost anything smart (the refrigerator that reorders milk). Sensors: without them IoT loses its distinction; they turn a passive network of devices into an active system integrated with the real world. (Connectivity: small, cheap networks no longer tied to major providers. Active engagement: replaces passive engagement. Small devices: smaller, cheaper, more powerful, purpose-built.)</p>''', 3),
 qa('Give the four advantages and five disadvantages of IoT.',
  '''<p>Advantages: improved customer engagement, technology optimisation, reduced waste, enhanced data collection. Disadvantages: security, privacy, complexity, flexibility, compliance.</p>''', 4),
 qa('State what a sensor and an actuator do, in the words of the enablers slide, and name the other five enablers.',
  '''<p>A sensor measures physical parameters (temperature, sound, light) and maps a physical quantity into an electrical signal. An actuator modifies physical parameters and maps an electrical signal into a physical quantity. The other enablers are smartphone, connectivity, smart devices, embedded systems and computing.</p>''', 5),
 qa('Describe how commands and data move in the IoT ecosystem figure. (The slide has no text; this is my reading of the figure.)',
  '''<p><b>My reading:</b> IoT devices connect to an IoT hub. The hub sends commands and requests for information to the devices, and the devices send data back. The hub exchanges the same with the internet network, which passes data to the IoT company or platform. The platform&rsquo;s analytics reach the IoT remote, and the remote sends commands and requests for information back through the network to the hub and devices.</p>''', 6),
 qa('Name the four steps of the IoT technology roadmap in order.',
  '''<p>Supply-chain helpers (RFID tags for routing, inventorying and loss prevention); vertical-market applications (surveillance, security, healthcare, transport, food safety, document management); ubiquitous positioning (locating people and everyday objects); physical-world web (teleoperation and telepresence: monitoring and controlling distant objects). After that the figure points to software agents and advanced sensor fusion.</p>''', 7),
 qa('On the impact and market slides, which technology ranks first, and which market setting is largest and smallest?',
  '''<p>Internet of things ranks first at 72%, ahead of artificial intelligence (68%) and cloud infrastructure (64%). In the market forecast for 2025 (total $3.9 trillion to $11.1 trillion per year across nine settings), Factories is the largest ($1.2T to $3.7T) and Offices the smallest ($70B to $150B).</p>''', 8),
 qa('Older deck: what are the four jobs of an IoT gateway, and two benefits?',
  '''<p>Data aggregation, protocol translation, security, local processing. Benefits (any two): lower delay because data is processed locally; less bandwidth because data is filtered and combined before going to the cloud; better security through local encryption and data management.</p>''', 9),
 qa('Older deck: list the eight design considerations.',
  '''<p>Scalability, reliability and availability, security and privacy, performance, interoperability, power efficiency, cost, maintainability.</p>''', 10),
 qa('Older deck: how does the IoT protocol stack differ from the conventional web stack?',
  '''<p>Application layer: CoAP or MQTT with binary or JSON payload instead of HTTP with HTML, XML or JSON. Transport: UDP. Internet layer: IPv6 with 6LoWPAN. Link: 802.X MAC and PHY instead of Ethernet. Each choice suits low-power, small devices (the reason is spelled out in Topic 5).</p>''', 11),
 qa('Older deck: for the MediCare scenario, name two design considerations that matter most and say why. (The slides give no answer; this is my own reasoning.)',
  '''<p><b>My reasoning:</b> power efficiency, because the target is one battery change per year across 5000 assets; and security and privacy, because the hospital needs HIPAA compliance. Cost also matters because of the $200,000 budget. The slides leave the actual answers open.</p>''', 12),
])

# ====================================================================== topic 2
d_loop = svg(700, 130,
    box(10, 30, 150, 56, ['Sensor', 'measures temperature'], small_rest=True) + box(270, 30, 150, 56, ['Controller', 'decision maker'], small_rest=True)
    + box(530, 30, 150, 56, ['Actuator', 'cooling fan'], 'bxs', small_rest=True)
    + arr(160, 58, 270, 58, 'lp') + arr(420, 58, 530, 58, 'lp')
    + txt(215, 46, 'reading', 'ts') + txt(475, 46, 'if too hot: fan on', 'ts') + txt(475, 78, 'else: no action', 'ts')
    + txt(350, 116, 'The usable output of a sensor becomes the input of an actuator (slide)', 'ts'),
    'Redrawn: sensor measures temperature, controller decides, actuator turns on a cooling fan', 'lp')

d_adc = svg(700, 120,
    box(10, 30, 120, 56, ['Physical', 'quantity'], small_rest=True) + box(160, 30, 120, 56, ['Sensing', 'element'], small_rest=True)
    + box(310, 30, 120, 56, ['Signal', 'conditioning'], small_rest=True) + box(460, 30, 120, 56, ['ADC', 'to digital'], small_rest=True)
    + box(610, 30, 84, 56, ['Controller'], 'bxs')
    + ''.join(arr(130 + 150 * i, 58, 160 + 150 * i, 58, 'ad') for i in range(4))
    + txt(350, 108, 'Older deck (Chapter 3), my chain drawing from its slides', 'ts'),
    'Redrawn: sensor signal chain from physical quantity to sensing element, signal conditioning, analog to digital conversion, controller', 'ad')

w2_vis = f'''
  {SRC2}
  <h3>What a sensor is</h3>
  <p class="small">The American National Standards Institute (ANSI) defines a sensor as a device that gives a usable output in response to a specified <b>measurand</b> (the thing being measured). It acquires a physical parameter and converts it into a signal suitable for processing (optical, electrical, mechanical), so a sensor is a <b>transducer</b>. Without sensors there would be no automation. Sensors detect many kinds of phenomena: <b>acoustic</b> (wave amplitude, phase, velocity), <b>electric</b> (charge, voltage, current), <b>optical</b> (refractive index, reflectivity), <b>mechanical</b> (position, velocity, force, pressure), <b>biological/chemical</b> (fluid concentrations), <b>magnetic</b> (field, flux) and <b>thermal</b> (temperature, heat).</p>
  <p class="small">The slide lists four physical principles behind sensors: Ampere&rsquo;s law (a current-carrying conductor in a magnetic field feels a force), the Curie-Weiss law (above a transition temperature a ferromagnetic material behaves as paramagnetic), Faraday&rsquo;s law of induction (a coil resists a change in magnetic field), and the photoconductive effect (light on certain semiconductors lowers their resistance, as in a photoresistor).</p>
  <h3>Choosing a sensor</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Environmental factors</th><th>Economic factors</th><th>Sensor characteristics</th></tr></thead><tbody>
  <tr><td>Temperature range, humidity effects, corrosion, size, overrange protection, susceptibility to EM interference, ruggedness, power consumption, self-test capability</td><td>Cost, availability, lifetime</td><td>Sensitivity, range, stability, repeatability, linearity, error, response time, frequency response</td></tr></tbody></table></div>
  <p class="small"><b>Older deck (Chapter 3):</b> a good sensor has accuracy and precision, sensitivity (output change per input change), suitability to its environment, linearity, fast response time, high resolution, selectivity (specific to its target) and low noise sensitivity. <b>Passive</b> sensing detects energy that is naturally available (such as reflected sunlight); <b>active</b> sensing uses its own energy source and measures the reflection (examples on the slide: synthetic aperture radar and laser fluorosensors).</p>

  <h3>Sensors on the slides</h3>
  <div class="cards3">
    <div class="c"><h4>Temperature</h4><p>Used in buildings, plants, engines, appliances and computers. Temperature can also be measured indirectly through pressure, volume, electrical resistance or strain.</p></div>
    <div class="c"><h4>Accelerometer</h4><p>Measures along one axis and ignores the other directions. Used for vibration, impacts, air bags, washing machines, heart monitors, car alarms.</p></div>
    <div class="c"><h4>Gyro</h4><p>Senses angular velocity: rotation angle change per unit time, in degrees per second. Used in car navigation, stability control, mobile games, camera-shake detection, robots.</p></div>
    <div class="c"><h4>Light</h4><p>Built from a photoresistor, photodiode or phototransistor. Used in cameras, infrared detectors and ambient lighting.</p></div>
    <div class="c"><h4>Ultrasonic</h4><p>The transmitter (trig pin) sends a 40 kHz sound; if it hits an object the sound bounces back to the receiver (echo pin). This is SONAR; the radio version is RADAR. The slide says distance is calculated from time-of-flight. <b>My own working:</b> distance = speed of sound x echo time / 2, because the sound travels there and back.</p></div>
    <div class="c"><h4>More modules</h4><p>The slides show a photo catalogue of Arduino-style sensor modules (soil moisture, flame, PIR motion, DHT11, and others) with no text. See the DHT code in Topic 3.</p></div>
  </div>
  <h3>From signal to data (older deck)</h3>
  {d_adc}
  <div class="tbl-wrap"><table><thead><tr><th>Step</th><th>Idea</th></tr></thead><tbody>
  <tr><th>Sensing element</th><td>The transducer that touches the phenomenon: thermistor for temperature, piezoelectric crystal for pressure, photoresistor for light.</td></tr>
  <tr><th>Signal conditioning</th><td>Amplification, attenuation, filtering (reject unwanted noise), linearisation, isolation (protect equipment), cold junction compensation (for thermocouples).</td></tr>
  <tr><th>Analog versus digital</th><td>Analog output is continuous (0 to 100 &deg;C) and needs ADC; digital output is 0s and 1s (motion or no motion).</td></tr>
  <tr><th>ADC</th><td>Sampling (continuous to discrete; Nyquist: sample at least twice the highest frequency, otherwise aliasing), quantisation (match to the nearest of limited levels; more bits give more levels), encoding (binary code).</td></tr>
  <tr><th>Errors</th><td>Systematic (repeatable: calibration, design, environment) and random (noise, thermal, vibration). Fixes: bridge circuits, temperature compensation, shielding, digital filtering, calibration curves.</td></tr></tbody></table></div>

  <h3>Actuators: the other half</h3>
  <p class="small">An actuator produces action or motion. Its input is mainly an electrical signal, air or fluid; its output is a position or a rate, from a few microns to a few metres. The slide&rsquo;s loop: the <b>sensor</b> reads temperature, the <b>controller</b> decides, the <b>actuator</b> acts.</p>
  {d_loop}
  <div class="tbl-wrap"><table><thead><tr><th>Type</th><th>How it works</th><th>Advantages</th><th>Disadvantages</th></tr></thead><tbody>
  <tr><th>Hydraulic</th><td>Fluid pressure in a cylinder or fluid motor gives linear, rotary or oscillating motion.</td><td>Very large force and high speed; welding, clamping, lifting vehicles.</td><td>Leaks, expensive, needs noise reduction, heat exchangers and high maintenance.</td></tr>
  <tr><th>Pneumatic</th><td>Vacuum or compressed air gives linear or rotary motion.</td><td>Low cost, works at extreme temperatures, low maintenance, long life, quick start and stop.</td><td>Pressure loss reduces efficiency; compressor must run all the time; air can be polluted.</td></tr>
  <tr><th>Electric</th><td>A motor turns electrical energy into torque (the slide&rsquo;s example is a solenoid electric bell).</td><td>Many industrial uses (automating valves), quiet, no fluid leaks, reprogrammable, best position control.</td><td>Expensive; depends on environmental conditions.</td></tr></tbody></table></div>
  <p class="small"><b>Electric examples on the slides:</b> a <b>solenoid</b> is a tightly wound coil that makes a magnetic field when current flows (control valves, car doors). Rotary actuators include <b>DC, AC, stepper and servo motors</b>. <b>Other actuators:</b> heaters (with a temperature sensor and controller), lights (show machine state) and sirens or horns (warn about unattended or dangerous machines). The older deck adds thermal and magnetic actuators (a wax that expands as it warms).</p>
  <p class="small">One slide shows the cycle as &ldquo;the observation&rdquo; (sensor sees a physical change and gives a low-power electrical output), &ldquo;the translation&rdquo; (the microcontroller reads it and triggers a response) and &ldquo;the action&rdquo; (a higher-power electrical input becomes a physical change, such as a heater turning on). <b>Two slips on the slides (my note):</b> the electric actuator text sits under a repeated &ldquo;Pneumatic Actuators&rdquo; title, and the rotary actuator slide calls a rotary actuator a &ldquo;pneumatic cylinder&rdquo; yet lists motors.</p>
'''
w2_terms = terms([
 ('Sensor', 'Device that gives a usable output in response to a specified measurand (ANSI definition).'),
 ('Measurand', 'The physical quantity being measured. (My plain gloss; the slide uses the word without defining it.)'),
 ('Transducer', 'Converts one form of energy or signal into another; a sensor is one.'),
 ('Passive / active sensing', 'Passive uses naturally available energy; active sends out its own energy and reads the reflection (older deck).'),
 ('Sensitivity', 'Change in output relative to change in input.'),
 ('Linearity', 'Output proportional to input; an ideal sensor is not nonlinear.'),
 ('Signal conditioning', 'Amplifying, filtering, isolating and otherwise preparing the sensor signal.'),
 ('ADC', 'Analog-to-digital conversion: sampling, quantisation, encoding.'),
 ('Nyquist criterion', 'Sample at least twice the highest frequency in the signal.'),
 ('Aliasing', 'Overlap of frequency components when sampling is too slow.'),
 ('Actuator', 'Device that produces action or motion from an input such as an electrical signal, air or fluid.'),
 ('Solenoid', 'A coil of wire that makes a magnetic field when current passes; a linear actuator.'),
 ('Servo motor', 'Motor with position feedback; the slide code sets its angle from 0 to 180 degrees.'),
])
w2_boss = ''.join([
 qa('Define sensor and actuator, and say how they connect in an IoT system.',
  '''<p>A sensor gives a usable output (an electrical signal) in response to a measurand, converting a physical parameter into a signal. An actuator produces action or motion from an input such as an electrical signal, air or fluid. The controller reads the sensor and decides; the usable output of a sensor becomes the input signal for an actuator. Example on the slide: temperature sensor, controller, cooling fan.</p>''', 1),
 qa('List the three groups of factors for choosing a sensor, with two examples each.',
  '''<p>Environmental (temperature range, humidity effects, corrosion, size, ruggedness, power consumption); economic (cost, availability, lifetime); sensor characteristics (sensitivity, range, stability, repeatability, linearity, response time).</p>''', 2),
 qa('How does an ultrasonic sensor measure distance? Give the formula and a worked example (the formula is my own working).',
  '''<p>The trig pin sends a 40 kHz sound; if an object is in the way, it reflects back to the echo pin. The slide says the distance comes from time-of-flight. <b>My working:</b> distance = speed x time / 2 (divide by 2 because the sound goes out and back). <b>Example (my numbers, speed of sound taken as about 343 m/s, not on the slide):</b> an echo time of 0.01 s gives 343 x 0.01 / 2 = 1.715 m.</p>''', 3),
 qa('Walk through the sensor signal chain from the older deck, and say why each step exists.',
  '''<p>Sensing element touches the phenomenon; signal conditioning amplifies, filters and cleans the weak or noisy signal; the ADC samples, quantises and encodes it into digital values; the controller then uses the data. Sampling must be at least twice the highest signal frequency (Nyquist) or aliasing happens.</p>''', 4),
 qa('Compare hydraulic, pneumatic and electric actuators.',
  '''<p>Hydraulic: huge force, but leaks, cost and maintenance. Pneumatic: cheap, durable, quick, but the compressor must keep running and pressure loss costs efficiency. Electric: quiet, leak-free and reprogrammable with the best position control, but expensive and sensitive to environment.</p>''', 5),
 qa('Name four rotary-motor types and three non-motor actuators from the slides.',
  '''<p>DC, AC, stepper and servo motors. Heaters, lights, and sirens or horns. (Solenoids are the linear electric example.)</p>''', 6),
])
# ====================================================================== topic 3
d_sp = svg(700, 190,
    '<text class="tb" x="170" y="22" text-anchor="middle">Series: 9 V battery, 500 uA</text>'
    + box(10, 40, 70, 44, ['9 V'], 'bxs') + box(110, 40, 80, 44, ['R1', '3 kOhm'], small_rest=True) + box(220, 40, 80, 44, ['R2', '10 kOhm'], small_rest=True) + box(330, 40, 80, 44, ['R3', '5 kOhm'], small_rest=True)
    + arr(80, 62, 110, 62, 'sp') + arr(190, 62, 220, 62, 'sp') + arr(300, 62, 330, 62, 'sp')
    + txt(150, 106, '1.5 V', 'ts') + txt(260, 106, '5.0 V', 'ts') + txt(370, 106, '2.5 V', 'ts') + txt(260, 124, 'drops add to 9 V', 'ts')
    + '<text class="tb" x="560" y="22" text-anchor="middle">Parallel: 9 V on each</text>'
    + box(440, 40, 70, 128, ['9 V'], 'bxs')
    + box(540, 34, 152, 36, ['10 kOhm: 0.9 mA'], bold=False) + box(540, 76, 152, 36, ['2 kOhm: 4.5 mA'], bold=False) + box(540, 118, 152, 36, ['1 kOhm: 9.0 mA'], bold=False)
    + arr(510, 52, 540, 52, 'sp') + arr(510, 94, 540, 94, 'sp') + arr(510, 136, 540, 136, 'sp')
    + txt(590, 180, 'total 14.4 mA (my sum)', 'ts'),
    'Redrawn: a series circuit with three resistors and their voltage drops, and a parallel circuit with three branches and their currents', 'sp')

d_up = svg(700, 130,
    box(10, 30, 110, 56, ['Button', 'open'], small_rest=True) + box(160, 30, 140, 56, ['INPUT_PULLUP', 'pin pulled to 5 V'], small_rest=True)
    + box(340, 30, 130, 56, ['reads HIGH', 'not pressed'], small_rest=True) + box(510, 30, 180, 56, ['pressed: pin to ground', 'reads LOW'], 'bxs', small_rest=True)
    + arr(120, 58, 160, 58, 'up') + arr(300, 58, 340, 58, 'up') + arr(470, 58, 510, 58, 'up', dash=True)
    + txt(350, 112, 'Pull-up logic from the slide: unpressed = HIGH, pressed = LOW', 'ts'),
    'Redrawn: with an internal pull-up the pin reads HIGH when the button is open and LOW when it is pressed', 'up')

SRC3 = '<p class="small src"><b>Source of this topic:</b> this year&rsquo;s Lecture 3 (IoT Circuit, 22 Oct 2026) and Lecture 4 (Embedded System, 28 Oct 2026), both by Mohd Nadhir Ab Wahab. Points marked &ldquo;older deck&rdquo; are from the Learning Materials Chapter 4 (Dr Chong).</p>'

w3_vis = f'''
  {SRC3}
  <h3>Part 1: the circuit that powers it</h3>
  <p class="small">Every electric circuit has three parts: a <b>source of energy</b>, a <b>closed path</b> and a <b>device that uses the energy</b>. If any part is open, the device does not work. <b>Current</b> is the flow of electrons, <b>voltage</b> is the driving force that pushes it, and <b>resistance</b> is anything that slows it. They link through <b>Ohm&rsquo;s law: V = I x R</b>, which rearranges to I = V / R and R = V / I.</p>
  <div class="tbl-wrap"><table><thead><tr><th>Slide example</th><th>Working</th></tr></thead><tbody>
  <tr><td>Find current: 12 V across 3 ohm</td><td>I = V / R = 12 / 3 = <b>4 A</b></td></tr>
  <tr><td>Find resistance: 36 V, 4 A</td><td>R = V / I = 36 / 4 = <b>9 ohm</b></td></tr>
  <tr><td>Find voltage: 2 A through 7 ohm</td><td>V = I x R = 2 x 7 = <b>14 V</b></td></tr></tbody></table></div>
  {d_sp}
  <div class="tbl-wrap"><table><thead><tr><th></th><th>Series</th><th>Parallel</th></tr></thead><tbody>
  <tr><th>Layout</th><td>Components end to end in a line</td><td>All components across the same two nodes</td></tr>
  <tr><th>Current</th><td>Same through every component</td><td>Splits; total = sum of branch currents</td></tr>
  <tr><th>Voltage</th><td>Drops add up to the total</td><td>Same across every branch</td></tr>
  <tr><th>Total resistance</th><td>R1 + R2 + R3</td><td>1 / (1/R1 + 1/R2 + 1/R3), always less than the smallest branch</td></tr>
  <tr><th>Advantages (slide)</th><td>Does not heat easily, so little fire risk (the series slide repeats its advantage text in both columns)</td><td>Each branch gets the same voltage; add or remove a device without affecting the others; a fault in one branch leaves other paths working</td></tr>
  <tr><th>Disadvantages (slide)</th><td>A fault or break stops all appliances after it</td><td>Needs many wires; cannot give an exact same current to each element; cannot raise voltage because resistance drops</td></tr></tbody></table></div>
  <p class="small"><b>Series example (slide):</b> 3 + 10 + 5 = 18 kohm. The current is 500 microamp, so the drops are 500 uA x 3 k = 1.5 V, x 10 k = 5.0 V, x 5 k = 2.5 V; these add to 9 V (my check). <b>Parallel example (slide):</b> 1/R = 1/10k + 1/2k + 1/1k, so R = 625 ohm. With 9 V across each: 9/10k = 0.9 mA, 9/2k = 4.5 mA, 9/1k = 9.0 mA. <b>The slide&rsquo;s total-resistance formula is typed as 1/(R1 + R2 + R3), which is a typo;</b> the working above uses the correct form, and 625 ohm matches only that form.</p>
  <h4>Series-parallel worked example (slide: 24 V, R1 = 100, R2 = 250, R3 = 350, R4 = 200 ohm)</h4>
  <div class="tbl-wrap"><table><thead><tr><th>Step</th><th>Working</th></tr></thead><tbody>
  <tr><td>1. Parallel pairs</td><td>R1//R2 = 100 x 250 / 350 = 71.429 ohm; R3//R4 = 350 x 200 / 550 = 127.27 ohm (shortcut of two resistors: product over sum)</td></tr>
  <tr><td>2. Series total</td><td>71.429 + 127.27 = 198.70 ohm</td></tr>
  <tr><td>3. Total current</td><td>I = 24 / 198.70 = 120.78 mA</td></tr>
  <tr><td>4. Voltage drops</td><td>Across R1//R2: 120.78 mA x 71.429 = 8.6275 V; across R3//R4: 120.78 mA x 127.27 = 15.373 V</td></tr>
  <tr><td>5. Branch currents</td><td>I1 = 8.6275 / 100 = 86.275 mA; I2 = 8.6275 / 250 = 34.51 mA; I3 = 15.373 / 350 = 43.922 mA; I4 = 15.373 / 200 = 76.863 mA</td></tr></tbody></table></div>
  <p class="small">The slide reaches the same table (E, I, R rows). The shortcut in step 1 is my note, not slide text.</p>
  <p class="small"><b>Slide exercises and answers:</b> (a) 4 A through 1, 2, 3 ohm in series: drops 4, 8, 12 V and power 16, 32, 48 W (the slide gives these; P = V x I, my note on the formula). (b) 24 V across 1, 2, 3 ohm in parallel: currents 24, 12, 8 A and power 576, 288, 192 W. (c) 4 V across 1 k, 2.2 k, 6.8 k and 470 ohm in parallel: currents 4 mA, 1.82 mA, 588.2 uA, 8.51 mA; total 14.92 mA; total R 268.1 ohm. <b>No answer on the slides for:</b> the 24 V circuit with R1 = 5, R2 = 4, R3 = 12 (R2 and R3 in parallel) and R4 = 8 ohm, nor the 10-resistor equivalent-resistance puzzle. <b>My working for the first, from my reading of the figure:</b> R2//R3 = 4 x 12 / 16 = 3 ohm; R total = 5 + 3 + 8 = 16 ohm; I total = 24 / 16 = 1.5 A; V1 = 7.5 V; V across R2//R3 = 4.5 V (I2 = 1.125 A, I3 = 0.375 A); V4 = 12 V; 7.5 + 4.5 + 12 = 24 V.</p>

  <h3>Part 2: the brain, an embedded system</h3>
  <p class="small">An <b>embedded system</b> is hardware and software that together form a component of a larger machine. What is unique: it is designed for one specific task, runs on its own without human intervention, and must meet real-time performance limits. Examples on the slides: industrial robots, GPS receivers, cameras, DVD players, routers, set-top boxes, game consoles, photocopiers, microwave ovens, refrigerators and car systems.</p>
  <div class="two"><div><h4>Microprocessor</h4><p>Only a CPU, in one or a few chips. It has no RAM, ROM or peripherals of its own and depends on external circuits.</p></div>
  <div><h4>Microcontroller</h4><p>&ldquo;A computer on a chip&rdquo;: CPU, input/output, memory, clock, timer and other peripherals together, running a single program for dedicated tasks.</p></div></div>
  <p class="small">The slides show an Arduino Uno WiFi, a Raspberry Pi 4 and the <b>Maker Feather AIoT S3</b> board (an ESP32-S3 board; its pin map refers to the ESP32-S3 datasheets). Older deck: embedded hardware is the microcontroller or microprocessor plus memory (RAM, ROM, flash); software is firmware, middleware and application; interfaces are sensors in, actuators out, and communication interfaces such as UART, I2C and SPI. When choosing a board, check processor speed and power, memory, pins and connectivity, language and IDE support, and community support.</p>

  <h3>Programming it (Arduino, in C)</h3>
  <p class="small">A sketch has two main functions: <code>setup()</code> runs <b>once</b> after power-up or reset (set variables, pin modes, libraries) and <code>loop()</code> runs again and again to respond. Variables can be local (inside a function), formal parameters, or global (outside all functions, kept for the whole program). Pins are inputs by default; <code>pinMode(pin, mode)</code> sets INPUT, OUTPUT or INPUT_PULLUP.</p>
  {d_up}
  <pre class="code">int LED = 6;                 // LED on pin 6
void setup() {{ pinMode(LED, OUTPUT); }}
void loop() {{
  digitalWrite(LED, HIGH); delay(500);   // on for 500 ms
  digitalWrite(LED, LOW);  delay(500);   // off for 500 ms
}}</pre>
  <div class="tbl-wrap"><table><thead><tr><th>Function</th><th>What it does (slides)</th></tr></thead><tbody>
  <tr><th>digitalWrite(pin, HIGH/LOW)</th><td>Sets an OUTPUT pin to 5 V (3.3 V on 3.3 V boards) or 0 V. If you forget pinMode(OUTPUT), an LED may look dim because the internal pull-up is enabled.</td></tr>
  <tr><th>digitalRead(pin)</th><td>Reports whether a voltage is applied: on/off sensors.</td></tr>
  <tr><th>analogRead(pin)</th><td>Returns 0 to 1023 for 0 to 5 V. Example: 2.5 V on pin 0 gives 512 (about half of 1023).</td></tr>
  <tr><th>analogWrite(pin, 0-255)</th><td>Used for the DC motor speed example (type a speed 0 to 255).</td></tr>
  <tr><th>map(val, 0, 1023, 0, 180)</th><td>Scales a potentiometer reading to a servo angle for myservo.write().</td></tr>
  <tr><th>delay(), millis()</th><td>Wait, or time since start (time functions listed in the summary slide).</td></tr></tbody></table></div>
  <p class="small"><b>Sensor example (slide):</b> the DHT22 humidity and temperature sensor on pin 2, read every 2 seconds. Each reading takes about 250 ms. The code checks <code>isnan()</code> on the readings and prints &ldquo;Failed to read from DHT sensor!&rdquo; if any failed, then prints humidity, temperature (C and F) and the heat index. <b>Small typos on the slides (my note):</b> the analog example writes <code>serial.begin</code> where Arduino expects <code>Serial.begin</code>, and the setup example is written <code>Void</code> with a capital V.</p>
'''
w3_terms = terms([
 ('Ohm&rsquo;s law', 'V = I x R: voltage equals current times resistance.'),
 ('Series circuit', 'Components end to end; same current, resistances and voltage drops add.'),
 ('Parallel circuit', 'Components across the same nodes; same voltage, branch currents add.'),
 ('Voltage drop', 'The part of the supply voltage used across one component (V = I x R for that component).'),
 ('Microcontroller', 'A computer on one chip: CPU, memory, clock, timer and input/output.'),
 ('Microprocessor', 'A CPU alone; needs external memory and peripherals.'),
 ('Firmware', 'Low-level software tightly tied to the hardware (older deck).'),
 ('setup() / loop()', 'Arduino functions: run once at start / repeat forever.'),
 ('INPUT_PULLUP', 'Enables the pin&rsquo;s internal pull-up resistor so an open button reads HIGH and a pressed one reads LOW.'),
 ('analogRead', 'Reads a voltage as a number 0 to 1023 for 0 to 5 V.'),
 ('UART / I2C / SPI', 'Communication interfaces between the embedded system and other devices (older deck; the slides only name them).'),
])
w3_boss = ''.join([
 qa('State Ohm&rsquo;s law and solve: a battery pushes current through 3 ohm and 12 V is applied. Then find the voltage for 2 A through 7 ohm.',
  '''<p>V = I x R. First: I = V / R = 12 / 3 = 4 A. Second: V = 2 x 7 = 14 V.</p>''', 1),
 qa('Three resistors 3 k, 10 k and 5 k are in series across a battery that drives 500 microamp. Find total resistance, battery voltage and each drop.',
  '''<p>Total R = 3 + 10 + 5 = 18 kohm. Drops: 500 uA x 3 k = 1.5 V; x 10 k = 5.0 V; x 5 k = 2.5 V. Battery voltage = sum = 9 V (equally 500 uA x 18 k = 9 V, my check).</p>''', 2),
 qa('Three resistors 10 k, 2 k and 1 k are in parallel across 9 V. Find total resistance and each branch current.',
  '''<p>1/R = 1/10k + 1/2k + 1/1k = 0.1 + 0.5 + 1.0 = 1.6 mS, so R = 625 ohm. Currents: 9/10k = 0.9 mA, 9/2k = 4.5 mA, 9/1k = 9.0 mA; total 14.4 mA (my sum; 9 V / 625 ohm = 14.4 mA agrees).</p>''', 3),
 qa('Series versus parallel: give one advantage and one disadvantage of each.',
  '''<p>Series: advantage, it does not heat easily; disadvantage, one break stops everything after it. Parallel: advantage, same voltage for each branch and a fault in one branch leaves the rest working; disadvantage, it needs many wires.</p>''', 4),
 qa('Differentiate a microprocessor from a microcontroller, and name three unique features of an embedded system.',
  '''<p>A microprocessor is a CPU only and relies on external memory and peripherals. A microcontroller puts CPU, memory, input/output, clock and timer on one chip and runs dedicated tasks. Embedded systems are built for one task, run without human intervention, and have real-time constraints.</p>''', 5),
 qa('A button wired with INPUT_PULLUP reads HIGH. Is it pressed? Why? And what does analogRead return for 2.5 V?',
  '''<p>No, it is not pressed. The internal pull-up ties the pin to 5 V, so an open button reads HIGH; pressing the button connects the pin to ground and it reads LOW. analogRead gives 0 to 1023 for 0 to 5 V, so 2.5 V gives about 512 (the slide&rsquo;s figure).</p>''', 6),
])

# ====================================================================== topics 4 to 6 (cpc357_more.py)
MORE = cpc357_more.build(svg, box, txt, arr, ln)
MAPS.update(MORE['maps'])

# ====================================================================== topic 7
d_cia = svg(700, 120,
    box(10, 28, 200, 56, ['Confidentiality', 'no unauthorised disclosure'], small_rest=True) + box(250, 28, 200, 56, ['Integrity', 'accurate, unaltered'], small_rest=True)
    + box(490, 28, 200, 56, ['Availability', 'working when needed'], small_rest=True)
    + txt(350, 108, 'The three key aspects of security on the slide', 'ts'),
    'Redrawn: the three key aspects of IoT security, confidentiality, integrity and availability', 'ci')

SRC7 = '<p class="small src"><b>Source of this topic:</b> two older Learning Materials decks by Mohd Nadhir Ab Wahab: Data Analytics for IoT and Smart Applications (Jan 2025) and Security, Trust, and Privacy (Jan 2025). This year&rsquo;s versions are not in your files yet, so check they still match your lectures. This year&rsquo;s cloud deck has its own storage and security tables: see <a href="#week-6">Topic 6</a>.</p>'

w7_vis = f'''
  {SRC7}
  <h3>Part 1: data from IoT</h3>
  <p class="small"><b>Structured data</b> sits in fixed fields in a file or record; <b>unstructured data</b> is raw. Storage can be local, centralised or distributed. IoT data is a massive volume of mixed, streaming, geographically spread data with high speed (<b>velocity</b>), doubtful accuracy (<b>veracity</b>: sleeping nodes, flat batteries, limited sensors) and uneven flow (<b>variability</b>). The slides stress <b>garbage in, garbage out</b>: bad input gives bad decisions, accurate data gives actionable insight. The reasons to analyse: decision making, operational efficiency, real-time monitoring, user experience, scalability, cost reduction, innovation.</p>
  <div class="tbl-wrap"><table><thead><tr><th>Data problem</th><th>Quality fix and techniques (slides)</th></tr></thead><tbody>
  <tr><th>Noise and error</th><td><b>Noise reduction:</b> filtering, smoothing, quality-aware sampling.</td></tr>
  <tr><th>Abnormal points</th><td><b>Anomaly detection and cleansing:</b> model &ldquo;normal&rdquo;, flag what does not fit; statistical methods, machine learning (isolation forests, clustering), rule-based.</td></tr>
  <tr><th>Missing values</th><td><b>Missing value prediction:</b> imputation (mean, median, mode), machine learning models, time-series interpolation.</td></tr>
  <tr><th>Duplicate and inconsistent data</th><td><b>Data fusion:</b> combine sources to filter interference (sensor fusion, model-based fusion, information fusion).</td></tr></tbody></table></div>
  <div class="tbl-wrap"><table><thead><tr><th></th><th>Relational (RDBMS)</th><th>NoSQL (&ldquo;not only SQL&rdquo;)</th></tr></thead><tbody>
  <tr><th>Data</th><td>Structured, uniform; tables and columns; predefined schema</td><td>Key-value and document stores; no fixed schema; denormalised data avoids joins</td></tr>
  <tr><th>Query</th><td>SQL (select, insert, update, delete)</td><td>Does not use SQL as its query language</td></tr>
  <tr><th>Scaling</th><td>Scale up (more hardware power)</td><td>Scale out (spread the load by partitioning and replication)</td></tr>
  <tr><th>Transactions</th><td><b>ACID:</b> atomic, consistent, isolated, durable</td><td><b>BASE:</b> basically available, soft state, eventually consistent</td></tr></tbody></table></div>
  <p class="small">The slide says IoT data gathering is <b>not uniform</b>, which is the argument for NoSQL (my link: this is why a flexible schema suits sensors). Popular analytics tools shown: Apache Spark, TensorFlow, Power BI, Kibana, Tableau, SAP. Case studies: predictive maintenance on factory machines (less unplanned downtime) and smart-city traffic signals (less congestion). Challenges and answers: <b>volume</b> (distributed computing, cloud, <b>edge computing</b> near the source), <b>variety</b>, <b>real-time processing</b>, <b>interoperability</b>; plus security (encryption in transit and at rest, access control, audits) and privacy (anonymise and aggregate, follow regulations, be transparent).</p>

  <h3>Part 2: security, trust and privacy</h3>
  {d_cia}
  <div class="cards3">
    <div class="c"><h4>Security</h4><p>Measures that protect connected devices, networks and data from unauthorised access, attacks and disruption. Challenges: many devices, secure transmission, limited processing power and memory, firmware flaws, no uniform standards.</p></div>
    <div class="c"><h4>Trust</h4><p>User reliance on the security, reliability and ethical behaviour of devices and the whole ecosystem: device, data and ecosystem trust. Built by secure protocols (MQTT with TLS, CoAP with DTLS), end-to-end encryption and integrity checks (digital signatures, hash functions).</p></div>
    <div class="c"><h4>Privacy</h4><p>Control over how personal data is collected, processed and shared. Key aspects: data minimisation (collect only what is needed), user consent, transparency. Concerns: profiling, weak consent, breaches, location tracking, cross-device tracking, third-party sharing, retention.</p></div>
  </div>
  <div class="tbl-wrap"><table><thead><tr><th>Control</th><th>What it does (slides)</th></tr></thead><tbody>
  <tr><th>Authentication</th><td>Verify identity before access: passwords, biometrics, digital certificates, multi-factor.</td></tr>
  <tr><th>Authorization</th><td>Give permissions to authenticated entities: role-based access control (RBAC) and the least privilege principle.</td></tr>
  <tr><th>Encryption</th><td>Code data so only a key holder can read it: end-to-end encryption and TLS.</td></tr>
  <tr><th>Data integrity</th><td>Detect tampering: hash functions and checksums.</td></tr></tbody></table></div>
  <p class="small"><b>Real cases on the slides:</b> <b>Mirai</b> botnet scans for IoT devices and logs in if the default username and password were never changed. <b>Verkada</b>: attackers used admin credentials found online to reach feeds from over 150,000 cameras. <b>Ring</b>: weak, recycled and default credentials exposed live feeds. <b>SILEX</b> malware deleted device firmware. <b>ChargePoint</b> EV charger flaws let attackers set the maximum charging current, which could disable the home electrical system. <b>Pattern across the cases (my note):</b> most began with default or weak credentials, which links straight to the authentication row above. Fixes for privacy: design it in from the start, inform users, give control over shared data, minimum collection, update and patch, work with legal experts.</p>
'''
w7_terms = terms([
 ('Structured data', 'Data in fixed fields in a file or record.'),
 ('Velocity, veracity, variability', 'Speed of data, how accurate it is, and how unevenly it flows.'),
 ('GIGO', 'Garbage in, garbage out: poor input data gives poor decisions.'),
 ('Data fusion', 'Combining several data sources to filter interference.'),
 ('Edge computing', 'Processing data closer to the source (named as a fix for scale).'),
 ('ACID / BASE', 'Relational transaction rules / NoSQL transaction rules (eventual consistency).'),
 ('Scale up / scale out', 'Add power to one machine / spread the load over many.'),
 ('Confidentiality, integrity, availability', 'Keep data private, correct, and reachable.'),
 ('RBAC / least privilege', 'Role-based access control / give only the permissions a function needs.'),
 ('TLS / DTLS', 'Transport security for MQTT / for CoAP (the slide pairs them).'),
 ('Data minimisation', 'Collect only the data needed for the purpose.'),
])
w7_boss = ''.join([
 qa('Why does garbage in mean garbage out matter for IoT, and what four data quality techniques fix it?',
  '''<p>IoT data can be noisy, missing or unreliable (sleeping nodes, flat batteries, limited sensors), and computers process bad input without question, leading to bad decisions. Fixes: noise reduction (filtering, smoothing, quality-aware sampling), anomaly detection and cleansing, missing value prediction (imputation, interpolation) and data fusion.</p>''', 1),
 qa('Compare relational and NoSQL databases on schema, scaling and transactions. Which fits IoT?',
  '''<p>Relational: predefined schema, scale up, ACID transactions. NoSQL: no fixed schema, scale out by partitioning and replication, BASE transactions (eventual consistency). The slides stress that IoT data is not uniform, which suits NoSQL (my link; the slide shows the contrast rather than a verdict).</p>''', 2),
 qa('Define the three key aspects of IoT security and give one real case that broke the first of them.',
  '''<p>Confidentiality: no disclosure to unauthorised parties. Integrity: data and device operations stay accurate. Availability: systems are working when needed. A confidentiality case: Verkada, where attackers used admin credentials found online to reach private feeds from over 150,000 cameras.</p>''', 3),
 qa('What stopped Mirai-style attacks being easy, according to the slides, and what controls match?',
  '''<p>Mirai logs in with the default username and password, so changing defaults and using strong authentication (strong passwords, certificates, multi-factor) with authorization (RBAC, least privilege) blocks it. Regular updating of firmware and access policies also helps (best-practice lists on the slides).</p>''', 4),
])

# ====================================================================== project section
w_pj = f'''
<section id="project" class="band wx">
  <h2 class="sec">Project and assignment</h2>
  <p class="small">From the project brief (<b>CPC357-Project.pdf</b>) in your folder. The project: build a working IoT system for a real urban problem that supports <b>UN SDG 11, Sustainable Cities and Communities</b> (smart cities), and hand in one technical report per group. <b>Due 3 January 2027, 11.59 pm Malaysia time; late work is not accepted.</b></p>
  <div class="tbl-wrap"><table><thead><tr><th>Requirement</th><th>Detail from the brief</th></tr></thead><tbody>
  <tr><th>Objectives</th><td>Design and build a functional smart city IoT system; show you understand IoT architecture; apply cloud computing and data analytics; visualise sensor data in a web or mobile app.</td></tr>
  <tr><th>Hardware</th><td>Any suitable platform, for example Raspberry Pi, Maker Feather S3, or another microcontroller with sensors. <b>Justify the sensor choice</b> for your application.</td></tr>
  <tr><th>Cloud</th><td>Any platform, for example AWS or GCP.</td></tr>
  <tr><th>Visualisation</th><td>A web or mobile app showing real-time or historical data. The core requirement is working hardware-to-cloud integration: collect, process, visualise.</td></tr></tbody></table></div>
  <h3>The report must contain</h3>
  <div class="cards3">
    <div class="c"><h4>1. System architecture</h4><p>Detailed architecture diagram; each component and how they interact.</p></div>
    <div class="c"><h4>2. Hardware documentation</h4><p>List of sensors and parts, why you chose them, and a setup and configuration guide.</p></div>
    <div class="c"><h4>3. SDG 11 impact analysis</h4><p>How the system tackles smart city challenges, and the possible real-world impact.</p></div>
    <div class="c"><h4>4. Repository link</h4><p>GitHub or GitLab with all source code, a full README (description, setup and install steps, dependencies).</p></div>
    <div class="c"><h4>5. Video link</h4><p>YouTube (public or unlisted): system overview and architecture, a live demonstration, and the data visualisation.</p></div>
  </div>
  <div class="tbl-wrap"><table><thead><tr><th>Rubric</th><th>Weight</th><th>What earns the top band (70 to 100%)</th></tr></thead><tbody>
  <tr><th>IoT system design, plan and implementation</th><td>35%</td><td>Clear architecture, well-justified sensors, seamless hardware-cloud integration, effective data visualisation.</td></tr>
  <tr><th>Technical documentation</th><td>35%</td><td>Clear diagrams, detailed hardware documentation, organised code, complete README, accessible repository, working links.</td></tr>
  <tr><th>SDG 11 impact and innovation</th><td>10%</td><td>Highly innovative, clear alignment with SDG 11 goals, real-world applicability.</td></tr>
  <tr><th>Presentation (video)</th><td>20%</td><td>Clear, professional, covers overview, live prototype, visualisation and SDG 11 impact within the time limit.</td></tr></tbody></table></div>
  <p class="small"><b>Rules that cost marks:</b> the repository and video links must be inside the PDF report (links sent by email are not accepted); broken or inaccessible links lose marks; check them before submitting. The work must be your own: no copying internet projects or another student&rsquo;s work; plagiarism can mean an F for the report or the whole coursework. <b>The brief does not state the video time limit,</b> only that the rubric measures work &ldquo;within time limit&rdquo;; ask your lecturer.</p>
  <h3>Assignment 1 (review of IoT applications)</h3>
  <p class="small">The brief in your folder (<b>CPC357 - Assignment 1_v1.pdf</b>) asks a group of 2 to review <b>four recent-trend IoT applications</b> in a report of at most <b>15 pages</b> excluding references (Times New Roman 12, single spacing), with a cover page, figures, comparison tables, recent references, and layman&rsquo;s wording. It counts for <b>10%</b> of the course grade, graded A to F; the rubric is Style and format 10%, Contents 60% (must pass the Turnitin plagiarism filter), Language 10%, Structure 10%, Completeness and accuracy 10%. <b>Check the date:</b> this file is headed Semester 1, 2023/2024 and gives a due date of 1 December 2022, so confirm this year&rsquo;s deadline on eLearn.</p>
  <p class="small"><b>My own links, not from the brief:</b> sensors and actuators (Topic 2) and boards (Topic 3) feed the hardware documentation; the network (Topic 4) and protocol choice (Topic 5, for example MQTT) feed the architecture diagram; cloud and storage choices (Topic 6) and data quality (Topic 7) feed the integration; security and privacy (Topic 7) feed the SDG 11 impact discussion.</p>
</section>
'''

# ====================================================================== story, cheat sheet, flashcards
story = [
 (1, 'What is an IoT system?', 'Physical objects sit outside computer systems: nobody can sense or control them from a distance.',
  'Build in sensors, actuators, software and connectivity so objects collect and exchange data, through a hub and network to a platform.',
  'The first enablers are sensors and actuators. How do they work?'),
 (2, 'Sensors and actuators', 'The world is physical, but computers only understand electrical signals.',
  'Sensors turn a measurand into a usable signal; actuators turn the controller&rsquo;s signal into action.',
  'Both need power and a brain. What circuit and computer sit in the middle?'),
 (3, 'Circuit and embedded system', 'Sensors and actuators need a powered, closed circuit and something to decide.',
  'Ohm&rsquo;s law and series/parallel circuits for power; a microcontroller running Arduino code for decisions.',
  'One working device is alone. How does it talk to others?'),
 (4, 'IoT networks', 'Devices are small, battery-powered and sit on poor links, but must reach distant systems.',
  'Pick a topology and a wireless technology by trade-offs: range, power, data rate.',
  'The radio only carries bits. What language do devices speak without wasting battery?'),
 (5, 'IoT protocols', 'HTTP over TCP is too heavy for small, sleepy devices on lossy links.',
  '6LoWPAN fits IPv6 into tiny frames, CoAP brings REST to UDP, and MQTT publishes through a broker.',
  'Thousands of devices now send messages non-stop. What receives, stores and runs all of it?'),
 (6, 'Cloud technology', 'Messages need a place to land, be stored and be processed, and load comes in bursts.',
  'Rent it on demand: a cloud pipeline with the right service model, storage and local/cloud split.',
  'The data is stored, but is it any good, and who else can reach it?'),
 (7, 'Data and security', 'Piles of unreliable data, and a connected world open to attack.',
  'Data quality fixes, the right database, and security, trust and privacy controls.',
  'This is the end of the material so far; the project puts the whole chain together.'),
]
story_html = '<ol class="story">' + ''.join(
    f'<li class="w{n}"><a href="#week-{n}"><span class="wk">Topic {n}</span><h3>{t}</h3>'
    f'<p><b>Problem</b>{p}</p><p><b>Fix</b>{s}</p><p class="but"><b>But then</b>{b}</p></a></li>' for n, t, p, s, b in story) + '</ol>'

numbers = [('1999', 'Kevin Ashton uses the term &ldquo;Internet of Things&rdquo;'), ('2013', 'IoT-GSI definition: infrastructure of the information society'),
           ('5 / 4 / 5', 'IoT key features / advantages / disadvantages'), ('72%', 'IoT tops the Industry 4.0 impact chart (AI 68%, cloud 64%)'),
           ('$3.9T to $11.1T', 'forecast IoT impact per year in 2025, across 9 settings'), ('50.1 billion', 'connected devices forecast for 2020 on the growth chart'),
           ('4 B, $4 T, 25+ M, 25+ B, 50 T GB', 'the &ldquo;2020&rdquo; slide: people, revenue, apps, embedded systems, data'),
           ('V = I x R', 'Ohm&rsquo;s law'), ('4 A, 9 ohm, 14 V', 'the three Ohm examples (12 V/3, 36 V/4 A, 2 A x 7)'),
           ('18 kohm', 'series example 3 + 10 + 5'), ('625 ohm', 'parallel example 10 k, 2 k, 1 k'),
           ('198.70 ohm, 120.78 mA', 'series-parallel example at 24 V'), ('0 to 1023', 'analogRead range for 0 to 5 V (2.5 V gives about 512)'),
           ('0 to 255', 'analogWrite range in the motor example'), ('0 to 180', 'servo angle after map()'),
           ('40 kHz', 'ultrasonic sensor sound'), ('13.56 MHz', 'NFC frequency'), ('2.4 GHz', 'Bluetooth ISM band'),
           ('1 Mbps', 'Bluetooth data rate'), ('~65k', 'ZigBee node limit'), ('0.3 to 50 kbps', 'LoRaWAN data rate'),
           ('140 / day, 12 B, 8 B', 'Sigfox messages per device, uplink and downlink payload'),
           ('10 cm to 200 m', 'RFID range'), ('up to 100 m', 'Wi-Fi range'),
           ('128-bit vs 32-bit', 'IPv6 vs IPv4 address size'), ('1280 vs 127 bytes', 'packet size IPv6 links must carry vs the 802.15.4 frame limit (why 6LoWPAN exists)'),
           ('20+ / 8 / 4 / 2 bytes', 'TCP / UDP / CoAP / MQTT minimum header'), ('1883 / 8883', 'MQTT port / MQTT over TLS port'),
           ('2 s, doubled, 4 retries', 'CoAP CON retransmission'), ('60 s', 'default CoAP Max-Age'), ('1 / 2 / 4', 'packets for QoS 0 / 1 / 2'),
           ('QoS 0, 1, 2', 'at most / at least / exactly once'), ('5 / 3 / 4', 'NIST cloud characteristics / service models / deployment models'), ('6', 'cloud advantages on the slides'),
           ('167/s, 14.4 M, 2.88 GB', '10,000 devices x 200 bytes every 60 s: messages per second, messages and data per day'),
           ('150,000', 'cameras reached in the Verkada hack'), ('35 / 35 / 10 / 20', 'project rubric: design, documentation, SDG 11, presentation (%)'),
           ('3 Jan 2027, 11.59 pm', 'project due date')]
numbers_html = '<ul class="nums">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in numbers) + '</ul>'
traps = [
 'Parallel total resistance is <b>smaller</b> than the smallest branch; use 1/R = 1/R1 + 1/R2 + ... (the slide prints it wrongly as 1/(R1 + R2 + R3)).',
 'Series: same <b>current</b>. Parallel: same <b>voltage</b>.',
 'Two resistors in parallel: product over sum (my shortcut), for example 100 and 250 give 71.429 ohm.',
 'An INPUT_PULLUP button reads <b>HIGH when not pressed</b> and LOW when pressed.',
 'analogRead is 0 to 1023, analogWrite is 0 to 255; they are different scales.',
 'Ultrasonic distance divides the echo time by 2 (out and back); the slide only says time-of-flight.',
 'A microprocessor is only a CPU; a microcontroller has CPU, memory and peripherals on one chip.',
 'TCP/IP model has four layers (application, host-to-host, internet, network access); OSI has seven.',
 'CoAP runs on <b>UDP</b> (4-byte header); MQTT runs on <b>TCP</b> through a broker (2-byte minimum header). MQTT is light, but it is not a UDP protocol.',
 'The token matches a response to a request; the Message ID matches an ACK to a message.',
 '# must be the last level of a subscription; greenhouse/#/temperature is invalid.',
 'A normal DISCONNECT does <b>not</b> trigger the last will. The effective QoS is the lower of the two hops.',
 'NB-IoT is cellular (licensed spectrum, 3GPP); LoRaWAN and Sigfox are the LPWAN examples with their own slides.',
 'Mesh relays must stay awake, so a mesh is not the lowest-energy choice; a star is.',
 'NIST has <b>four</b> deployment models. Multi-cloud is on the slide as a fifth row but is not a NIST model.',
 'Elasticity includes <b>releasing</b> resources; scalability is only about coping with growth.',
 'MQTT: + is one level, # is all remaining levels. QoS 1 may deliver twice; QoS 2 delivers exactly once.',
 'IaaS gives the most control, SaaS the least. Hybrid keeps sensitive data on-premises.',
 'ACID goes with relational databases, BASE with NoSQL. Relational scales up, NoSQL scales out.',
 'Project links must be in the PDF report, not by email. The Assignment 1 brief in the folder carries 2022 and 2023/24 dates.',
 'This year&rsquo;s Lecture 1 lists <b>four</b> advantages and <b>five</b> disadvantages; the older deck&rsquo;s shorter lists are different. Use this year&rsquo;s.',
 'Sensor: physical quantity <b>to</b> electrical signal. Actuator: electrical signal <b>to</b> physical quantity. Do not swap them.',
 'The Lecture 1 market and growth figures are old forecasts for 2020 and 2025 from different sources, so they do not agree with each other (50.1 billion devices vs 25+ billion systems).',
 'The gateway, eight design considerations and four-step flow in Topic 1 are from the older deck, not this year&rsquo;s Lecture 1.',
 'Topic 7 and the last part of Topic 1 come from older decks, not this year&rsquo;s files; confirm they match your lectures.',
]
traps_html = '<ul class="traps">' + ''.join(f'<li>{t}</li>' for t in traps) + '</ul>'
cards = [
 ('IoT definition', 'Physical devices, vehicles, buildings and other items with electronics, software, sensors, actuators and connectivity that collect and exchange data.'),
 ('Who coined &ldquo;Internet of Things&rdquo;?', 'Kevin Ashton (MIT), 1999, in a presentation about RFID to Procter &amp; Gamble.'),
 ('Five key features of IoT', 'AI, connectivity, sensors, active engagement, small devices.'),
 ('Four advantages of IoT', 'Improved customer engagement, technology optimisation, reduced waste, enhanced data collection.'),
 ('Five disadvantages of IoT', 'Security, privacy, complexity, flexibility, compliance.'),
 ('IoT enablers', 'Sensors and actuators; smartphone, connectivity, smart devices, embedded systems, computing.'),
 ('Sensor vs actuator (Lecture 1)', 'Sensor: physical quantity to electrical signal. Actuator: electrical signal to physical quantity.'),
 ('IoT ecosystem parts', 'IoT devices, IoT hub, internet network, IoT company or platform, analytics, IoT remote.'),
 ('Roadmap: four steps', 'Supply-chain helpers, vertical-market applications, ubiquitous positioning, physical-world web.'),
 ('IoT four-step flow (older deck)', 'Sensor, connectivity, data processing, user interface.'),
 ('Eight IoT design considerations (older deck)', 'Scalability, reliability, security and privacy, performance, interoperability, power efficiency, cost, maintainability.'),
 ('Gateway functions (older deck)', 'Aggregate data, translate protocols, secure the channel, process locally.'),
 ('Sensor (ANSI)', 'A device that gives a usable output in response to a specified measurand.'),
 ('Sensor choice: three factor groups', 'Environmental, economic, sensor characteristics.'),
 ('Ultrasonic sensor', 'Trig sends 40 kHz sound; echo receives it; distance from time-of-flight (sound goes out and back).'),
 ('Sensor to actuator', 'Sensor measures, controller decides, actuator acts; the sensor output becomes the actuator input.'),
 ('Hydraulic vs pneumatic vs electric', 'Big force and leaks / cheap, quick, compressor on / quiet, precise, expensive.'),
 ('ADC steps', 'Sampling, quantisation, encoding. Sample at least twice the highest frequency.'),
 ('Ohm&rsquo;s law', 'V = I x R; I = V / R; R = V / I.'),
 ('Series rules', 'Same current; resistances add; voltage drops add.'),
 ('Parallel rules', 'Same voltage; currents add; total resistance smaller than any branch.'),
 ('Parallel example', '10 k, 2 k, 1 k in parallel = 625 ohm; at 9 V: 0.9, 4.5, 9.0 mA.'),
 ('Embedded system: three unique points', 'One specific task, runs without human intervention, real-time constraints.'),
 ('Microprocessor vs microcontroller', 'CPU only, needs external parts / computer on a chip with memory and peripherals.'),
 ('setup() and loop()', 'setup runs once after power-up or reset; loop repeats.'),
 ('INPUT_PULLUP', 'Internal pull-up to 5 V: open button reads HIGH, pressed reads LOW.'),
 *MORE['cards'],
 ('Four data quality fixes', 'Noise reduction, anomaly detection and cleansing, missing value prediction, data fusion.'),
 ('ACID vs BASE', 'Atomic, consistent, isolated, durable / basically available, soft state, eventually consistent.'),
 ('CIA of security', 'Confidentiality, integrity, availability.'),
 ('Mirai lesson', 'It logs in with default credentials; change defaults, use strong authentication.'),
 ('Project at a glance', 'SDG 11 smart city system; hardware + cloud + visualisation; PDF report with repo and video links; due 3 Jan 2027, 11.59 pm.'),
]
cards_html = flashcards(cards)
N_CARDS = len(cards)

def W(n, *a):
    return week(n, *a, mid=quiz(n) + scenario(n), end=mock(n, f'Topic {n}') + done_button(n, f'Topic {n}'))


weeks_html = ''.join([
 W(1, '', 'The IoT system', 'What IoT is, why it matters, its features, ecosystem and enablers.',
      psn('Physical objects sit outside computer systems: nobody can sense or control them from a distance.',
          'Build in sensors, actuators, software and connectivity so objects collect and exchange data; devices reach a platform through a hub and the network.',
          'The first enablers are sensors and actuators. How do they work?'), MAPS[1], w1_vis, w1_terms, w1_boss),
 W(2, '', 'Sensors and actuators', 'Turning the physical world into signals and signals into action.',
      psn('The world is physical but computers only understand electrical signals.',
          'Sensors give a usable signal for a measurand; actuators turn the controller&rsquo;s signal into motion.',
          'Both need power and a brain: what circuit and computer sit in the middle?'), MAPS[2], w2_vis, w2_terms, w2_boss),
 W(3, '', 'IoT circuit and embedded systems', 'Ohm&rsquo;s law, series and parallel circuits, and programming a microcontroller.',
      psn('Sensors and actuators need a closed, powered circuit and something to decide.',
          'Ohm&rsquo;s law and series/parallel analysis; a microcontroller running Arduino code.',
          'One device on its own is isolated: how does it talk to others?'), MAPS[3], w3_vis, w3_terms, w3_boss),
] + [W(n, '', t, b, MORE['psn'][n], MAPS[n], MORE['vis'][n], MORE['terms'][n], MORE['boss'][n]) for n, t, b in MORE['weeks']] + [
 W(7, '', 'Data and security', 'IoT data quality, analytics and databases, then security, trust and privacy.',
      psn('Large amounts of unreliable data, and a connected world open to attack.',
          'Data quality methods, suitable databases, and security, trust and privacy controls.',
          'The material so far ends here; the project joins all seven topics into a working system.'), MAPS[7], w7_vis, w7_terms, w7_boss),
])
nav = ('<a class="wx" href="#big-picture">Big picture</a>' + ''.join(f'<a class="w{n}" href="#week-{n}">Topic {n}</a>' for n in range(1, 8))
       + '<a class="wx" href="#project">Project</a><a class="wx" href="#cheat-sheet">Cheat sheet</a><a class="wx" href="#drill">Flashcards</a>')

CSS = (open(os.path.join(HERE, 'style.css')).read() + open(os.path.join(HERE, 'extra_cst.css')).read()
       + open(os.path.join(HERE, 'bigp.css')).read() + open(os.path.join(HERE, 'extra_cmt323.css')).read()
       + open(os.path.join(HERE, 'engage.css')).read()
       + '\n.week .tbl-wrap + h4, .week .cards3 + h4, .week .dgw + h4 { margin-top: 20px; }\n')
JS = open(os.path.join(HERE, 'script.js')).read() + open(os.path.join(HERE, 'engage.js')).read()

PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#060510">
<title>CPC357 Notes: IoT Architecture and Smart Applications</title>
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
  <img class="subj" src="../assets/subjects/cpc357.svg" width="96" height="96" alt="">
  <p class="eyebrow">CPC357 · IoT Architecture and Smart Applications</p>
  <h1>Topics 1 to 7, as one story</h1>
  <p class="lead">Every topic exists because the one before it left a gap. Read it as <b>problem, solution, new problem</b>, and the facts hang together. Every topic ends with a <b>quick check</b>, a <b>"You're the engineer"</b> scenario, boss-fight questions and a <b>mock test</b>; your progress is saved in this browser.</p>
  <nav class="jump" aria-label="Jump to a section">{nav}</nav>
</header>
{progress_bar()}
<main>

<section id="big-picture" class="bigp wx">
  <h2 class="sec">Big picture: read this first</h2>
  <p class="headsup"><b>One question runs through all seven topics:</b> how does a physical thing sense the world, act on it, talk to others, and put its data to safe use? Topic 1 is the system map. Topic 2 gives it senses and muscles. Topic 3 gives it power and a brain. Topic 4 gives it a radio. Topic 5 gives it a language. Topic 6 gives the data somewhere to go. Topic 7 makes the data trustworthy and keeps it safe.</p>
  <p class="small"><b>Where the material comes from:</b> Topics 1 to 3 use this year&rsquo;s Lectures 1 to 4. Topics 4 to 6 use Dr Yung-Wey Chong&rsquo;s decks added on 30 Dec 2026 (IoT Networks, IoT Protocols, Cloud Technology). Topic 7 (data and security) still comes from the older 2024/25 decks, because this year&rsquo;s versions are not in your files yet. Topic 1 keeps the older deck&rsquo;s architecture detail at the end, labelled. Each topic says which decks it uses.</p>
  <h3>The chain: each topic fixes a gap the last one left</h3>
  <ol class="chain c7">
    <li class="w1"><span class="tn">Topic 1</span><b>The IoT system</b><span class="kw">Features, ecosystem, enablers</span><span class="bridge">But what does it sense and do? &hellip;</span></li>
    <li class="w2"><span class="tn">Topic 2</span><b>Sensors and actuators</b><span class="kw">Measurand, signal chain, motion</span><span class="bridge">But they need power and a brain &hellip;</span></li>
    <li class="w3"><span class="tn">Topic 3</span><b>Circuit and embedded</b><span class="kw">Ohm&rsquo;s law, microcontroller, Arduino</span><span class="bridge">But it is alone &hellip;</span></li>
    <li class="w4"><span class="tn">Topic 4</span><b>IoT networks</b><span class="kw">Topologies, BLE, LPWAN, NB-IoT</span><span class="bridge">But what language does it speak? &hellip;</span></li>
    <li class="w5"><span class="tn">Topic 5</span><b>IoT protocols</b><span class="kw">6LoWPAN, CoAP, MQTT</span><span class="bridge">But where do the messages go? &hellip;</span></li>
    <li class="w6"><span class="tn">Topic 6</span><b>Cloud technology</b><span class="kw">Service models, pipeline, sizing</span><span class="bridge">But is the data good, and safe? &hellip;</span></li>
    <li class="w7"><span class="tn">Topic 7</span><b>Data and security</b><span class="kw">Quality, databases, protection</span><span class="bridge">Then the project builds the whole chain.</span></li>
  </ol>

  <h3>How Topic 1 connects to Topic 7</h3>
  <p class="small">Topic 1 draws the whole system once: devices with sensors and actuators, a hub, the network, a platform with analytics, and the user&rsquo;s remote. Its enablers list is the table of contents for the rest: Topics 2 to 7 open each box in turn, the sensing and acting box (2), the embedded device box (3), the connectivity box (4 and 5), the computing and storage box (6) and the analytics and protection box (7). The project asks you to build all of them and show them working.</p>
  <div class="promise tbl-wrap"><table><thead><tr><th>Topic 1 raised &hellip;</th><th>Answered in &hellip;</th></tr></thead><tbody>
    <tr><td>Enablers: sensors and actuators</td><td><b>Topic 2</b>.</td></tr>
    <tr><td>Enabler: embedded systems (Arduino, Raspberry Pi, Maker Feather)</td><td><b>Topic 3</b> (and the circuit that powers it).</td></tr>
    <tr><td>Enabler: connectivity; the Networks standards figure; REST and MQTT</td><td><b>Topics 4 and 5</b>.</td></tr>
    <tr><td>Enabler: computing; the insights layers (big data, analytics)</td><td><b>Topics 6 and 7</b>.</td></tr>
    <tr><td>Disadvantages: security, privacy, compliance</td><td><b>Topic 7</b> (and the cloud security table in Topic 6).</td></tr></tbody></table></div>

  <h3>Four threads that run through all seven topics</h3>
  <p class="small">These links are my own summary of the slides, to show how the topics connect. They are not slide text.</p>
  <div class="tbl-wrap"><table><thead><tr><th>Thread</th><th class="t1">Topic 1</th><th class="t2">Topic 2</th><th class="t3">Topic 3</th><th class="t4">Topic 4</th><th class="t5">Topic 5</th><th class="t6">Topic 6</th><th class="t7">Topic 7</th></tr></thead><tbody>
    <tr><th>Small and power-limited</th><td>Small devices feature</td><td>Low-power signals</td><td>Microcontroller, circuit</td><td>BLE, LPWAN, NB-IoT</td><td>UDP, 4-byte CoAP</td><td>Device shadow, OTA</td><td>Edge computing</td></tr>
    <tr><th>Signal to data</th><td>Sensor maps to a signal</td><td>ADC</td><td>analogRead</td><td>Modulation</td><td>Payload, topics</td><td>Ingestion, storage</td><td>Data quality</td></tr>
    <tr><th>Trade-offs</th><td>Advantages vs disadvantages</td><td>Choosing a sensor</td><td>Series vs parallel</td><td>Range, power, rate</td><td>CoAP vs MQTT</td><td>Local vs cloud</td><td>SQL vs NoSQL</td></tr>
    <tr><th>Protection</th><td>Security, privacy risks</td><td>Isolation, error control</td><td>Real-time limits</td><td>Licensed spectrum, keys</td><td>TLS on 8883</td><td>Identity, least privilege</td><td>CIA, authentication</td></tr></tbody></table></div>

  <h3>If you remember only seven sentences</h3>
  <ol class="five">
    <li><b>Topic 1:</b> IoT builds sensors, actuators, software and connectivity into physical things so they collect and exchange data and can be sensed and controlled remotely; it has five key features, four advantages and five disadvantages, and its enablers are the rest of the course.</li>
    <li><b>Topic 2:</b> sensors turn a measurand into a usable signal through a conditioning and ADC chain, and actuators (hydraulic, pneumatic, electric) turn the controller&rsquo;s decision into motion.</li>
    <li><b>Topic 3:</b> Ohm&rsquo;s law (V = I x R) with series and parallel rules powers the circuit, and a microcontroller running setup() and loop() is the brain.</li>
    <li><b>Topic 4:</b> IoT nodes are battery-powered, send bytes and sit on lossy links, so pick the topology and wireless technology by range, power and rate: BLE or ZigBee near, LoRaWAN, Sigfox or NB-IoT far, 4G/5G when speed matters.</li>
    <li><b>Topic 5:</b> 6LoWPAN fits IPv6 into 127-byte frames, CoAP is REST on UDP for sleepy nodes, and MQTT is publish/subscribe on TCP through a broker, with QoS, retained messages and a last will.</li>
    <li><b>Topic 6:</b> the cloud is on-demand, pay-as-you-go computing (IaaS, PaaS, SaaS) that ingests, stores and analyses device data, while fast, private or offline work stays local.</li>
    <li><b>Topic 7:</b> data quality fixes and the right database make data useful, and security, trust and privacy controls (authentication, encryption, minimisation) keep it safe.</li>
  </ol>
</section>

<section id="story" class="band">
  <h2 class="sec">Previously on CPC357</h2>
  <p class="small">Tap a card to jump to that topic. Read the "But then" line, then the next card&rsquo;s "Problem": they are the same sentence.</p>
  {story_html}
</section>
{weeks_html}
{w_pj}
<section id="cheat-sheet" class="band wx">
  <h2 class="sec">Cheat sheet</h2>
  <h3>Numbers to remember</h3>
  {numbers_html}
  <h3>Exam traps</h3>
  {traps_html}
</section>
<section id="drill" class="band wx">
  <h2 class="sec">Flashcards</h2>
  <p class="small">Tap a card to flip it. Say the answer out loud before you flip.</p>
  {cards_html}
</section>
</main>
<footer class="foot"><p>Built from the CPC357 lecture decks in the owner&rsquo;s folders and the project and assignment briefs. The slides belong to their lecturers; this page is a student&rsquo;s own summary in own words, with redrawn diagrams and no slide images. Items marked "my own" or "my reading" are not from the slides.</p></footer>
<script>
{JS}
</script>
</body>
</html>'''
open(os.path.join(OUT, 'index.html'), 'w').write(PAGE)
print('cpc357 ok', len(PAGE), 'cards', N_CARDS)
