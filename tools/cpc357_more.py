"""CPC357 Topics 4 to 6, from the three decks added on 30 Dec 2026 (all by Dr Yung-Wey Chong, USM):
  "IoT Networks" (26 slides, PDF dated 27 Nov 2026)            -> Topic 4
  "IoT Protocols" updated (44 slides, PDF dated 17 Dec 2026)   -> Topic 5
  "Cloud Technology" v2 (30 slides, PDF dated 17 Dec 2026)     -> Topic 6
Topic 4 also keeps the network-basics part (PAN/LAN/WAN, OSI vs TCP/IP) of the earlier Lecture 5 deck, labelled.
Topics 7 and 8 (data analytics, security) are in cpc357_data.py, which build() calls at the end.
Content rules as for the rest of the page: only what is in the decks, my own links and answers labelled, diagrams redrawn (no slide pictures).
build(...) takes the SVG helpers from build_cpc357.py so the drawings match the other topics."""
from notes_lib import mindmap, terms, psn, qa
import cpc357_data


def table(head, rows):
    return ('<div class="tbl-wrap"><table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>'
            + ''.join('<tr><th>' + r[0] + '</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rows) + '</tbody></table></div>')


def cards3(items):
    return '<div class="cards3">' + ''.join(f'<div class="c"><h4>{t}</h4><p>{d}</p></div>' for t, d in items) + '</div>'


def build(svg, box, txt, arr, ln):
    D = {'vis': {}, 'terms': {}, 'boss': {}, 'psn': {}}
    # ================================================================== mind maps
    D['maps'] = {
    4: mindmap('IoT Networks',
      [('Where it sits', ['Between perception and middleware', 'Access, backhaul, protocols', 'Data up, commands down']),
       ('Why IoT is different', ['Coin cell for years', 'Bytes, not megabytes', 'Lossy, asymmetric links', '10 years in place']),
       ('Wireless basics', ['Modulation of a carrier', 'Always a trade-off', 'Star, mesh, cluster tree'])],
      [('Short range', ['RFID and NFC', 'Bluetooth and BLE', 'ZigBee, 6LoWPAN', 'Wi-Fi, up to 100 m']),
       ('LPWAN', ['Long range, low power, low rate', 'LoRaWAN: 0.3 to 50 kbps', 'Sigfox: 140 messages a day']),
       ('Cellular', ['4G/5G: fast, more power', 'NB-IoT: licensed, low power', 'Operator + IoT strengths'])],
      'Mind map of Topic 4: where the network sits, why IoT networks are different, wireless basics, short-range, LPWAN and cellular technologies'),
    5: mindmap('IoT Protocols',
      [('The stack', ['IPv6 over 6LoWPAN', '1280 bytes into 127-byte frames', 'TCP: reliable but costly', 'UDP: 8-byte header, no setup']),
       ('REST', ['Every resource has a URL', 'Stateless communication', 'HTTP too heavy for IoT']),
       ('CoAP', ['REST on UDP, 4-byte header', 'CON, NON, ACK, RST', 'Token vs Message ID', 'Max-Age and proxies'])],
      [('MQTT', ['Publish/subscribe via a broker', 'On TCP: 1883, or 8883 with TLS', 'Wildcards + and #', 'Clean session, keep-alive']),
       ('MQTT safety nets', ['Retained message', 'Last will', 'QoS 0, 1, 2']),
       ('Choosing', ['Many users, alerts: MQTT', 'Sleeping nodes: CoAP', 'Alarm: QoS 1 or CON', 'Reading: QoS 0 or NON'])],
      'Mind map of Topic 5: the IoT protocol stack, REST, CoAP, MQTT, and how to choose between them'),
    6: mindmap('Cloud Technology',
      [('What it is', ['On demand, pay as you go', 'Five NIST characteristics', 'VM, container, serverless']),
       ('Service models', ['IaaS: most control', 'PaaS: AWS IoT Core, IoT Hub', 'SaaS: least control']),
       ('Deployment', ['Public, private, community', 'Hybrid', 'Multi-cloud (not NIST)'])],
      [('IoT in the cloud', ['Six-stage pipeline', 'Device management, twin, OTA', 'Five kinds of storage', 'Sizing: 167 messages/s']),
       ('Local or cloud', ['Fast, private, offline: local', 'Big history, many sites: cloud']),
       ('Good and bad', ['Six advantages', 'Scale up, out, elasticity', 'Five constraints', 'Security and PDPA'])],
      'Mind map of Topic 6: cloud definition, service and deployment models, cloud architecture for IoT, placement, advantages and constraints'),
    }

    # ================================================================== topic 4: IoT networks
    layers = [('Application', 'smart farm dashboard, building analytics, alarms'), ('Middleware and edge', 'message broker, device management, edge inference'),
              ('Network', 'access radio, gateway, backhaul, protocols'), ('Perception', 'sensors, actuators, tags, embedded firmware')]
    d_arch = svg(700, 262,
        ''.join(box(10, 10 + 62 * i, 440, 52, [t, s], 'bxs' if i == 2 else 'bx', small_rest=True) for i, (t, s) in enumerate(layers))
        + arr(500, 246, 500, 12, 'na') + arr(610, 12, 610, 246, 'na')
        + txt(516, 134, 'data up', 'ts', 'start') + txt(626, 134, 'commands', 'ts', 'start') + txt(626, 150, 'down', 'ts', 'start'),
        'Redrawn: four layers of an IoT architecture, application, middleware and edge, network (highlighted) and perception, with data flowing up and commands flowing down', 'na')

    def dot(x, y, r=8, solid=True):
        return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{"var(--c)" if solid else "var(--card)"};stroke:var(--c);stroke-width:2"/>'

    def net(edges, pts, hub):
        return ''.join(ln(*pts[a], *pts[b]) for a, b in edges) + ''.join(dot(x, y, 11 if i == hub else 8, i == hub) for i, (x, y) in enumerate(pts))
    star = [(115, 85), (115, 35), (165, 60), (165, 112), (115, 137), (65, 112), (65, 60)]
    mesh = [(285, 60), (345, 35), (415, 55), (425, 115), (355, 137), (290, 115)]
    tree = [(585, 35), (540, 80), (630, 80), (510, 130), (565, 130), (605, 130), (660, 130)]
    d_topo = svg(700, 176,
        net([(0, i) for i in range(1, 7)], star, 0) + net([(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (1, 4), (0, 4), (1, 3)], mesh, 4)
        + net([(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)], tree, 0)
        + txt(115, 168, 'Star', 'tb') + txt(355, 168, 'Mesh', 'tb') + txt(585, 168, 'Cluster tree', 'tb'),
        'Redrawn: a star with one hub, a mesh where nodes link to several neighbours, and a cluster tree with parents and children', 'tp')

    def pill(x, y, w, s, on=False):
        return (f'<rect class="{"bxs" if on else "bx"}" x="{x}" y="{y}" width="{w}" height="28" rx="14"/>'
                f'<text class="ts{" ton" if on else ""}" x="{x + w / 2}" y="{y + 19}" text-anchor="middle">{s}</text>')
    d_bw = svg(700, 330,
        ''.join(f'<rect class="bx2" x="{100 + 198 * c}" y="{8 + 94 * r}" width="198" height="94"/>' for c in range(3) for r in range(3))
        + txt(50, 60, 'High BW', 'ts') + txt(50, 154, 'Medium BW', 'ts') + txt(50, 248, 'Low BW', 'ts')
        + txt(199, 312, 'Short range', 'ts') + txt(397, 312, 'Medium range', 'ts') + txt(595, 312, 'Long range', 'ts')
        + pill(116, 40, 166, '802.11n / ac / ad') + pill(362, 22, 70, '5G') + pill(362, 66, 70, '4G')
        + pill(116, 134, 166, '802.11a / b / g') + pill(362, 112, 70, '3G') + pill(362, 156, 70, '2G') + pill(550, 134, 90, 'VSAT')
        + pill(116, 202, 166, 'Bluetooth BLE') + pill(116, 246, 80, 'RFID/NFC') + pill(236, 246, 122, 'WBAN 802.15.6')
        + pill(318, 202, 158, 'ZigBee 802.15.4') + pill(368, 246, 118, 'WPAN 802.15.3') + pill(550, 224, 90, 'LPWAN', True),
        'Redrawn: wireless technologies placed by bandwidth and range. LPWAN is alone in the low bandwidth, long range corner', 'bw')

    d_osi = svg(700, 256,
        '<text class="tb" x="120" y="18" text-anchor="middle">TCP/IP model</text><text class="tb" x="580" y="18" text-anchor="middle">OSI model</text>'
        + box(10, 30, 220, 42, ['Application']) + box(10, 80, 220, 42, ['Host-to-host (transport)']) + box(10, 130, 220, 42, ['Internet']) + box(10, 180, 220, 42, ['Network access'])
        + ''.join(box(470, 30 + 28 * i, 220, 26, [t], bold=False) for i, t in enumerate(['Application', 'Presentation', 'Session', 'Transport', 'Network', 'Data link', 'Physical']))
        + arr(230, 51, 470, 71, 'os', both=True, dash=True) + arr(230, 101, 470, 127, 'os', both=True, dash=True)
        + arr(230, 151, 470, 155, 'os', both=True, dash=True) + arr(230, 201, 470, 197, 'os', both=True, dash=True)
        + txt(350, 248, 'Matches drawn by me from the slide figure', 'ts'),
        'Redrawn: the TCP/IP four-layer model beside the seven-layer OSI model, with matching layers', 'os')

    D['vis'][4] = f'''
  <p class="small src"><b>Source of this topic:</b> &ldquo;IoT Networks&rdquo; by Dr Yung-Wey Chong (26 slides, PDF dated 27 Nov 2026), added to this page on 30 Dec 2026. The last part, marked &ldquo;Lecture 5 deck&rdquo;, keeps the network basics from the earlier Lecture 5 (19 Nov 2025, Mohd Nadhir Ab Wahab), which this deck does not repeat. The slide numbers jump from 9 to 11, so slide 10 is missing from the PDF.</p>
  <h3>Where the network sits</h3>
  <p class="small">The deck defines IoT as the network of <b>physical objects accessed through the Internet</b>: uniquely identifiable things and their virtual representations in an Internet-like structure. The value chain is connect things, control anything, gain insights, take action. The four figures beside it (30B connected devices, $1.5M average increase in operating income, 10% of the data on earth, $10B automation tools market) are old forecasts, three of them for 2020.</p>
  {d_arch}
  <p class="small">The network layer carries three things: <b>access</b> (the radio or wire between node and gateway), <b>backhaul</b> (gateway to platform over Ethernet, cellular or fibre) and <b>protocols</b> (addressing, transport and application messaging, which is Topic 5). Every layer boundary is a point where a <b>protocol translation</b> can happen.</p>

  <h3>Why IoT networks differ from enterprise networks</h3>
  {table(['Dimension', 'Enterprise or consumer network', 'Constrained IoT network'], [
   ('Power', 'Mains or daily charging', 'Coin cell or small battery for years; energy harvesting'),
   ('Payload', 'Kilobytes to megabytes', 'Bytes to tens of bytes per message'),
   ('Traffic', 'User driven, bursty, downlink heavy', 'Periodic uplink, long sleep, rare downlink'),
   ('Scale', 'Tens of clients per access point', 'Hundreds to thousands per gateway'),
   ('Link quality', 'Managed, mostly stable', 'Lossy, asymmetric, interference prone'),
   ('Lifetime', '3 to 5 years, easy replacement', '10 years in place')])}
  <p class="small"><b>The slide asks:</b> which constraint would break a standard HTTP over TCP stack first, and why? It gives no answer; mine is in the boss fight below.</p>

  <h3>Wireless basics</h3>
  <p class="small">A <b>wireless device</b> sends signals as electromagnetic waves: the transmitter encodes the signal and the receiver decodes it. <b>Modulation</b> converts digital bits to an analog signal by changing a carrier&rsquo;s frequency, amplitude or phase. The slide figures show data plus carrier giving a modulated signal, and the same signal carried by AM and FM.</p>
  {d_bw}
  <p class="small">Positions follow the slide figure; some ovals there sit on a border (4G between high and medium bandwidth, for example), so treat the boxes as approximate. <b>Why so many protocols?</b> Because there are always trade-offs: short or long distance, high or low power, high or low speed, few or many devices, device-to-device or device-to-infrastructure, indoor or outdoor.</p>
  <h3>Topologies</h3>
  {d_topo}
  {table(['Topology', 'Used by', 'Good', 'Bad'], [
   ('Star', 'LoRaWAN, BLE connections, Wi-Fi, cellular', 'Simple, lowest node energy', 'Single point of failure per hub'),
   ('Mesh', 'Zigbee, BLE Mesh', 'Self-healing, extends range', 'Relays must stay awake'),
   ('Cluster tree', 'Hierarchical 802.15.4, some industrial systems', 'Predictable paths', 'A parent failure cuts a branch')])}

  <h3>Short-range technologies</h3>
  {table(['Technology', 'Key facts from the slides'], [
   ('RFID', 'Tags on objects; two-way radios called interrogators or readers signal the tag and read its response. Passive, active or battery-assisted passive. From 120-150 kHz (LF) and 13.56 MHz (HF) through 433 MHz and 865-868 MHz (Europe) or 902-928 MHz (North America) UHF to microwave. <b>10 cm to 200 m.</b> Road tolls, building access, inventory.'),
   ('NFC', '<b>13.56 MHz</b>, based on RFID standards. Read/write mode (device reads a tag) and peer-to-peer mode (two devices exchange data). Tags are passive and store information. Contactless payment, smart home, access control, asset tracking.'),
   ('Bluetooth / BLE', 'Short-distance PAN in the <b>2.4 GHz</b> ISM band; connects in milliseconds; 1 Mbps. BLE goes into sleep mode until a connection is re-established, so batteries last several years. Beacons give location services.'),
   ('ZigBee', 'IEEE 802.15.4 for layers 1 and 2, ZigBee stack above. CSMA with collision avoidance, optional time slots. Low power, cost and throughput; <b>up to 65k nodes</b>; low to no QoS guarantees.'),
   ('6LoWPAN', 'Small packets; 16-bit short or 64-bit extended addresses; 250/40/20 kbps; star and mesh; ad hoc, battery-powered devices; inherently unreliable. Topic 5 explains how it fits IPv6 into these links.'),
   ('Wi-Fi', 'WLAN based on IEEE 802.11; 2.4, 3.6 and 4.9/5.0 GHz bands; <b>up to 100 m</b>; tablets, laptops, smartphones.')])}

  <h3>LPWAN: far, frugal and slow</h3>
  <p class="small"><b>Low-power wide-area networks</b> run on batteries for months to years, reach several kilometres, send at low data rates, and penetrate buildings and vegetation. They suit smart cities, agriculture, industrial monitoring and asset tracking, use various bands including sub-GHz, and can be publicly operated or privately deployed.</p>
  <div class="two"><div><h4>LoRaWAN</h4><p>Wide-area links for power-constricted devices, with secure two-way communication, mobility and localisation. <b>Extended star</b>: gateways relay messages between end devices and a central network server. <b>0.3 to 50 kbps.</b> Multi-layer encryption with unique keys at application, network and device level.</p></div>
  <div><h4>Sigfox</h4><p>A network <b>provider</b> using ultra narrow band. <b>140 messages a day per device</b>, 12-byte uplink and 8-byte downlink payload. Cloud platform with a Sigfox-defined API; roaming.</p></div></div>

  <h3>Cellular: 4G/5G and NB-IoT</h3>
  <p class="small">The operator slide is a Venn diagram. <b>Operators</b> bring enterprise reliability, global coverage, roaming, licensed spectrum, customer service, security and trust. <b>IoT</b> brings fast time to market, diversity and an engaged developer community. <b>Together:</b> deep and wide coverage, low device cost, long battery life.</p>
  {table(['', '4G/5G', 'NB-IoT'], [
   ('Data rate', 'High; real-time and large transfers', 'Low; narrow bandwidth, efficient spectrum use'),
   ('Power', 'Higher than LPWAN', 'Low; long battery life'),
   ('Coverage', 'Widespread, urban and rural', 'Extended; reaches indoors and underground'),
   ('Devices', 'Massive number per square kilometre', 'Large number within one cell; cheap modules'),
   ('Standing', 'Mature infrastructure, low latency', '3GPP standard in licensed spectrum; standalone or inside existing LTE'),
   ('Use', 'Smart cities, industrial IoT, connected vehicles', 'Many small devices in remote or difficult places')])}

  <h3>Lecture 5 deck: network basics</h3>
  <p class="small">A <b>PAN</b> spans a few metres around a person. A <b>LAN</b> covers a small area, usually high speed under one administrator. A <b>WAN</b> covers a wide area, may be slower, and joins parts from different ISPs. <b>End devices</b> are the source or destination of a message; <b>intermediary devices</b> connect them; <b>addresses</b> identify devices; <b>media</b> carry the message. <b>Ethernet</b> rules cover local devices, <b>IP</b> covers remote ones, and <b>routers</b> direct packets across networks.</p>
  {d_osi}
  <p class="small">OSI is complex while TCP/IP is widely used, so TCP/IP is the mainstream reference model. That deck also says IoT devices need a secure framework: authentication, authorization, network-enforced policy and secure analytics.</p>
'''
    D['terms'][4] = terms([
     ('Access / backhaul', 'The link between node and gateway / the link from gateway to platform.'),
     ('Constrained network', 'A network of battery-powered devices sending tiny messages over lossy links.'),
     ('Modulation', 'Encoding digital bits as changes in a carrier&rsquo;s frequency, amplitude or phase.'),
     ('Star / mesh / cluster tree', 'One hub / many linked relays / parents and children in a hierarchy.'),
     ('RFID / NFC', 'Tag-and-reader identification; NFC works at 13.56 MHz and is based on RFID standards.'),
     ('BLE', 'Bluetooth Low Energy: sleeps between connections for years of battery life.'),
     ('ZigBee', 'Low-power, low-cost stack on IEEE 802.15.4 for networks of up to 65k nodes.'),
     ('LPWAN', 'Low-power wide-area network: long range, low rate, low power. LoRaWAN and Sigfox are examples.'),
     ('NB-IoT', 'Narrowband cellular standard from 3GPP for many low-data devices, in licensed spectrum.'),
     ('Licensed spectrum', 'Frequencies reserved for an operator (my gloss); the slide links it to better reliability and security.'),
     ('PAN / LAN / WAN', 'Personal (metres), local (small area, one administrator) and wide (large area, several ISPs) networks.'),
     ('Routing', 'Directing a packet to its destination across several networks.'),
    ])
    D['boss'][4] = ''.join([
     qa('What three things does the network layer carry, and which way do data and commands flow?',
      '<p>Access (radio or wire between node and gateway), backhaul (gateway to platform over Ethernet, cellular or fibre) and protocols (addressing, transport, application messaging). Data flows up, commands flow down. Every layer boundary is a point where a protocol translation can happen.</p>', 1),
     qa('Give four ways a constrained IoT network differs from an enterprise network.',
      '<p>Any four: power (coin cell for years, not mains); payload (bytes, not kilobytes to megabytes); traffic (periodic uplink with long sleep, not bursty and downlink heavy); scale (hundreds to thousands per gateway, not tens per access point); link quality (lossy and asymmetric, not stable); lifetime (10 years in place, not 3 to 5).</p>', 2),
     qa('Slide question: which constraint would break a standard HTTP over TCP stack first, and why? (The slide gives no answer; this is my reasoning.)',
      '<p><b>My answer: power.</b> TCP needs a handshake before any data and keeps connection state, so the radio stays awake for many packets just to send a few bytes. Lossy links make it worse, because each retransmission costs more radio time. Payload is a close second: HTTP&rsquo;s text headers can be far bigger than a reading of a few bytes. Topic 5 gives the facts behind this.</p>', 3),
     qa('Compare star, mesh and cluster tree. Which suits battery sensors that must sleep?',
      '<p>Star: simple, lowest node energy, but each hub is a single point of failure. Mesh: self-healing and longer range, but relays must stay awake. Cluster tree: predictable paths, but a parent failure cuts a branch. Sleeping battery sensors suit a star, because no node has to stay awake to relay for others.</p>', 4),
     qa('Why are there so many wireless technologies? Place BLE, Wi-Fi and LoRaWAN on the trade-offs.',
      '<p>Because distance, power, speed, number of devices, direction and environment trade off against each other. BLE: short range, low power, 1 Mbps, years of battery. Wi-Fi: up to 100 m, high bandwidth, for laptops and phones. LoRaWAN: long range and low power, but only 0.3 to 50 kbps.</p>', 5),
     qa('A sensor in an underground car park must report a few bytes a day for years. Compare NB-IoT, 4G/5G and Sigfox for it. (The choice is my reasoning.)',
      '<p>4G/5G covers it but uses more power and offers speed the sensor does not need. NB-IoT is low power, cheap, and designed to reach indoors and underground, in licensed spectrum. Sigfox fits the tiny payload (12 bytes up, 140 messages a day) but depends on that provider covering the site. <b>My choice: NB-IoT</b>, because underground coverage is the slide&rsquo;s own selling point for it.</p>', 6),
     qa('Distinguish PAN, LAN and WAN, and say which protocols handle local and remote communication. (Lecture 5 deck)',
      '<p>PAN: a few metres around a person. LAN: small area, high speed, one administrator. WAN: wide area, often slower, parts from several ISPs. Ethernet rules cover local devices; IP covers remote devices.</p>', 7),
    ])

    # ================================================================== topic 5: protocols
    rows = [('Payload', 'HTML, XML, JSON', 'Binary, JSON'), ('Application', 'HTTP', 'CoAP, MQTT'), ('Transport', 'TCP / UDP', 'TCP / UDP'),
            ('Internet', 'IPv4, IPv6', 'IPv6 routing + 6LoWPAN'), ('Network / link', 'Ethernet MAC, PHY', '802.X MAC, PHY')]
    d_stack = svg(700, 270,
        txt(140, 18, 'Conventional web', 'tb') + txt(560, 18, 'Internet of Things', 'tb')
        + ''.join(box(10, 28 + 48 * i, 260, 40, [a], bold=False) + box(430, 28 + 48 * i, 260, 40, [b], 'bxs', bold=False) + txt(350, 53 + 48 * i, n, 'ts')
                  for i, (n, a, b) in enumerate(rows)),
        'Redrawn: the conventional web stack beside the IoT stack, layer by layer', 'st')

    def lifeline(x, name, h):
        return box(x - 65, 8, 130, 32, [name]) + ln(x, 40, x, h, True)
    d_coap = svg(700, 262,
        lifeline(75, 'Client', 210) + lifeline(275, 'Server', 210) + lifeline(425, 'Client', 210) + lifeline(625, 'Server', 210)
        + arr(75, 74, 275, 74, 'cp') + txt(175, 66, 'CON 0x12aa GET /temp', 'ts') + arr(275, 110, 75, 110, 'cp') + txt(175, 102, 'ACK 0x12aa', 'ts')
        + arr(275, 156, 75, 156, 'cp') + txt(175, 148, 'CON 0xc111 2.05 "24.5 C"', 'ts') + arr(75, 192, 275, 192, 'cp') + txt(175, 184, 'ACK 0xc111', 'ts')
        + arr(425, 90, 625, 90, 'cp') + txt(525, 82, 'NON GET /temp', 'ts') + arr(625, 146, 425, 146, 'cp') + txt(525, 138, 'NON 2.05 "24.5 C"', 'ts')
        + txt(175, 232, 'Confirmable, separate response', 'tb') + txt(525, 232, 'Non-confirmable', 'tb')
        + txt(175, 250, 'token 0x66 links answer to request', 'ts') + txt(525, 250, 'token 0x67, no ACK at all', 'ts'),
        'Redrawn: a confirmable CoAP exchange with acknowledgements in both directions, beside a non-confirmable exchange with none', 'cp')
    d_px = svg(700, 300,
        lifeline(110, 'CoAP server', 290) + lifeline(350, 'Proxy', 290) + lifeline(590, 'HTTP client', 290)
        + arr(590, 72, 350, 72, 'px') + txt(470, 64, 'HTTP GET /light', 'ts') + arr(350, 98, 110, 98, 'px') + txt(230, 90, 'CON GET /light', 'ts')
        + arr(110, 128, 350, 128, 'px') + txt(230, 120, 'ACK 2.05, max-age 30 s', 'ts') + arr(350, 150, 590, 150, 'px') + txt(470, 142, '200 OK', 'ts')
        + box(285, 164, 130, 28, ['cache /light'], bold=False)
        + arr(590, 220, 350, 220, 'px') + txt(470, 212, 'HTTP GET /light', 'ts') + box(285, 232, 130, 28, ['cache fresh'], 'bxs', bold=False)
        + arr(350, 280, 590, 280, 'px') + txt(470, 272, '200 OK from cache', 'ts') + txt(200, 250, 'device not contacted', 'ts'),
        'Redrawn: the first request goes through the proxy to the CoAP server; the second is answered from the proxy cache while it is still fresh', 'px')
    d_mq = svg(700, 160,
        box(10, 20, 130, 50, ['Publisher', 'temperature sensor'], small_rest=True) + box(10, 90, 130, 50, ['Publisher', 'pacemaker monitor'], small_rest=True)
        + box(270, 50, 150, 60, ['Broker', 'topics, pushes'], 'bxs', small_rest=True)
        + box(550, 20, 140, 50, ['Subscriber', 'analytics app'], small_rest=True) + box(550, 90, 140, 50, ['Subscriber', 'dashboard'], small_rest=True)
        + arr(140, 45, 270, 70, 'mq') + arr(140, 115, 270, 92, 'mq') + arr(420, 70, 550, 45, 'mq') + arr(420, 92, 550, 115, 'mq')
        + txt(205, 40, 'publish to topic', 'ts') + txt(478, 40, 'push', 'ts')
        + txt(350, 154, 'Publishers do not need to know the subscribers (slide)', 'ts'),
        'Redrawn: MQTT publishers send messages to topics on a broker, and the broker pushes them to subscribers', 'mq')

    def qos(x, title, msgs):
        out = txt(x + 105, 18, title, 'tb') + ln(x + 10, 30, x + 10, 176, True) + ln(x + 200, 30, x + 200, 176, True)
        for i, (m, right) in enumerate(msgs):
            y = 58 + 36 * i
            out += (arr(x + 10, y, x + 200, y, 'qs') if right else arr(x + 200, y, x + 10, y, 'qs')) + txt(x + 105, y - 7, m, 'ts')
        return out
    d_qos = svg(700, 200,
        qos(5, 'QoS 0', [('PUBLISH', 1)]) + qos(245, 'QoS 1', [('PUBLISH', 1), ('PUBACK', 0)])
        + qos(485, 'QoS 2', [('PUBLISH', 1), ('PUBREC', 0), ('PUBREL', 1), ('PUBCOMP', 0)])
        + txt(110, 194, '1 packet', 'ts') + txt(350, 194, '2 packets', 'ts') + txt(590, 194, '4 packets', 'ts'),
        'Redrawn: packets between sender on the left and receiver on the right, one for QoS 0, two for QoS 1, four for QoS 2', 'qs')

    D['vis'][5] = f'''
  <p class="small src"><b>Source of this topic:</b> &ldquo;IoT Protocols&rdquo; by Dr Yung-Wey Chong (the updated 44-slide version, PDF dated 17 Dec 2026), added on 30 Dec 2026. It replaces the older protocols deck this page used before. New in this version: 6LoWPAN in detail, TCP vs UDP on constrained links, CON and NON, Max-Age, wildcard, retained-message and QoS examples, the three-way comparison, and review questions.</p>
  <h3>Part 1: the stack underneath</h3>
  {d_stack}
  {table(['Layer', 'Why the IoT side differs'], [
   ('Link / physical', 'Low-power radios such as IEEE 802.15.4: low power, low data rate, short frames.'),
   ('Network', 'Large IPv6 packets must fit small frames, and very many devices need addresses.'),
   ('Transport', 'Mainly UDP (CoAP), because the TCP handshake and retransmission are costly on lossy, low-rate links. TCP where a persistent connection is acceptable (MQTT).'),
   ('Application', 'Small headers, less parsing, one-to-many and push messaging.')])}
  <h4>6LoWPAN: squeezing IPv6 into tiny frames</h4>
  <p class="small"><b>Problem:</b> IPv6 needs links that carry packets of at least <b>1280 bytes</b>, but an IEEE 802.15.4 frame is at most <b>127 bytes</b>. <b>Solution:</b> 6LoWPAN, an adaptation layer between the link layer and IPv6, gives <b>header compression</b> (the 40-byte IPv6 header and the UDP header shrink to a few bytes), <b>fragmentation and reassembly</b>, and <b>short addresses</b> (16-bit or 64-bit). <b>Result:</b> every sensor node can have its own IPv6 address. <b>New problem:</b> lose one fragment and the whole packet is lost, so messages should be small. That is why CoAP is designed to fit in a single frame.</p>
  <h4>Internet layer</h4>
  <p class="small"><b>IPv6</b> addresses are 128 bits (about 3.4 x 10<sup>38</sup>); <b>IPv4</b> allows 2<sup>32</sup>, about 4.3 billion. The two are not interoperable, which complicates the move. <b>IANA</b> hands address blocks to five <b>regional Internet registries</b>, ISPs get blocks from their registry, and ISPs assign addresses to customers and decide where to forward traffic.</p>
  <h4>Transport layer on a constrained link</h4>
  {table(['Aspect', 'TCP', 'UDP'], [
   ('Connection setup', 'Three-way handshake before any data', 'None: data is sent immediately'),
   ('Reliability', 'Built in: acknowledgements, retransmission, ordering', 'None: the application adds it if needed'),
   ('Overhead', 'Header of at least 20 bytes; state kept at both ends', '8-byte header; no connection state'),
   ('Lossy, low-rate link', 'Retransmission and congestion control cut throughput and keep the radio on longer', 'Losses are tolerated; a sleeping device can send and go back to sleep'),
   ('Used by', 'HTTP, MQTT', 'CoAP')])}
  <p class="small"><b>Remember it like this (slide):</b> CoAP = UDP + its own reliability (CON messages). MQTT = TCP + QoS levels.</p>

  <h3>Part 2: REST and CoAP</h3>
  <p class="small"><b>REST</b> is the architecture style of the web: every resource has an ID (a URL such as <code>http://example.com/domain/sensor3/temp1</code>), resources are linked and handled with standard methods (GET, POST, PUT, DELETE), can have several representations (JSON, XML), and communication is <b>stateless</b>. One HTTP read costs a TCP three-way handshake, GET /light, 200 OK, then a two-way termination.</p>
  <p class="small">IoT networks need microwatt power use and long sleep, have very limited computing, about 100 kbit/s, high loss and variable links. The slide&rsquo;s verdict in red: <b>TCP and HTTP are not suitable.</b> A &ldquo;cloud data acquisition&rdquo; figure shows servers for all three protocols (HTTP, MQTT, CoAP) side by side, sharing a persistence store and a publish/subscribe service.</p>
  <p class="small"><b>CoAP</b> (Constrained Application Protocol) is RESTful services for networked embedded devices: 4-byte header, multicast, asynchronous messages, and it fits a single UDP packet or 802.15.4 frame. Resources are identified by URIs; response codes are a subset of HTTP&rsquo;s; options carry extra information in a compact encoding.</p>
  {table(['Method', 'What it does'], [('GET', 'Retrieves information of an identified resource'), ('POST', 'Creates a new resource under the requested URI'), ('PUT', 'Updates the resource identified by a URI'), ('DELETE', 'Deletes the resource identified by a URI')])}
  <p class="small"><b>Message format:</b> version (1), type T (CON, ACK, NON, RST), OC, code (method or response), Message ID, then token, options and payload if there are any. The slide calls OC the &ldquo;number of options&rdquo;; in the final CoAP standard (RFC 7252) those four bits hold the <b>token length</b> instead (my note, not from the slide).</p>
  {d_coap}
  {cards3([
   ('CON: confirmable', 'The receiver must answer with ACK, or RST if it cannot process the message. No ACK? The sender retransmits after about 2 s, doubling each time, up to 4 retries. For <b>alarms and important requests</b>.'),
   ('NON: non-confirmable', 'No ACK, no retransmission; a lost message is simply lost. For <b>routine periodic readings</b>, where the next value replaces a lost one.'),
   ('Two IDs, two jobs', 'The <b>token</b> matches a response to its request. The <b>Message ID</b> matches an ACK to its message, spots duplicates, and stays the same during retransmission.'),
   ('Two ways to answer', '<b>Piggybacked:</b> the answer travels inside the ACK. <b>Separate:</b> an empty ACK first, the answer later (the left side of the drawing).')])}
  <h4>Caching: let the proxy answer</h4>
  {d_px}
  <p class="small"><b>Max-Age</b> is the number of seconds a response may be reused (default 60 s; the figure uses 30 s). Within it, the proxy answers from its cache and the device is not contacted; after it, the proxy asks the device again. A <b>cross-proxy</b> also translates HTTP requests into CoAP. <b>Slide example:</b> a soil-moisture sensor answers with Max-Age 60 s and 100 clients ask within a minute: 1 request reaches the sensor, 99 come from the cache. The device sleeps more, the link carries less, clients wait less. <b>Trade-off:</b> a reading may be up to Max-Age seconds old.</p>
  <p class="small"><b>CoAP software on the slide:</b> libcoap (client and server; x86, Contiki, TinyOS), Californium (client and server; Java), Copper (client; JavaScript), Erbium (client and server; Contiki).</p>

  <h3>Part 3: MQTT</h3>
  <p class="small"><b>The gap HTTP and CoAP leave:</b> firewalls block incoming connections and hide home networks behind one IP address, and IoT needs an <b>event-oriented</b> style: one-to-many, listen for events whenever they happen, tiny packets in huge volumes, pushed over unreliable networks.</p>
  {d_mq}
  {table(['Why MQTT suits constrained links', 'Detail'], [
   ('Small overhead', '2-byte fixed header; small client libraries.'),
   ('Outbound connection', 'The device opens one TCP connection to the broker (port 1883, or 8883 with TLS), so firewalls and NAT do not stop it. Users connect to the broker, never to the device.'),
   ('Push model', 'The device publishes only when it has data. The broker serves every subscriber, so the load on the device does not grow with the number of users.'),
   ('Keep-alive', 'An idle client sends a small PINGREQ. If the broker hears nothing, it treats the client as lost and publishes its last will.'),
   ('The cost', 'TCP retransmission and a persistent connection use energy and bandwidth; TLS adds more. CoAP is connectionless, so a device sleeps freely, but clients must request data or use a proxy.')])}
  <h4>Topics and wildcards</h4>
  <p class="small">Topics are a hierarchy split by /, like folders: <code>sensors/COMPUTER1/temperature/HDD1</code>. <b>+</b> replaces exactly one level. <b>#</b> replaces all remaining levels and must be last (<code>greenhouse/#/temperature</code> is invalid). Wildcards are for subscriptions only. Keep command topics on a separate branch.</p>
  {table(['Subscription', 'Receives', 'Does not receive'], [
   ('greenhouse/gh1/zone1/temperature', 'That one topic', 'All other topics'),
   ('greenhouse/gh1/+/temperature', 'Temperature of every zone in gh1', 'Humidity; gh2'),
   ('greenhouse/+/+/temperature', 'Temperature in all zones of all greenhouses', 'Humidity'),
   ('greenhouse/gh1/#', 'Everything under gh1', 'gh2'),
   ('greenhouse/#', 'Everything in all greenhouses', 'Other branches')])}
  <h4>Sessions, retained messages and the last will</h4>
  <p class="small"><b>Clean session true:</b> the client&rsquo;s subscriptions are removed at the start and end of the session (non-durable). <b>False:</b> they survive a disconnection (durable). A <b>retained</b> message is kept by the server and sent to every new subscriber. The <b>last will</b> is a message registered at connection time and published if the client drops unexpectedly.</p>
  <p class="small"><b>Slide example, a river-level station:</b> it registers the will &ldquo;offline&rdquo; (retained) on <code>rivers/rv1/status</code>, then publishes &ldquo;online&rdquo; (retained) there. Every 10 minutes it publishes the level, retained, to <code>rivers/rv1/level</code>. A new user gets the last level and status at once, without contacting the station. If power fails, the broker publishes the will and everyone sees &ldquo;offline&rdquo;. A normal DISCONNECT does not trigger the will. A retained level can go stale, so the status topic tells you whether to trust it. To clear a retained message, publish an empty retained payload.</p>
  <h4>Quality of service</h4>
  {d_qos}
  {table(['Message type', 'QoS', 'Reason'], [
   ('Periodic readings', '0, at most once', 'Lowest overhead; the next value replaces a lost one'),
   ('Alarms and fault events', '1, at least once', 'Delivery is assured; a duplicate alarm is harmless'),
   ('Commands safe to repeat (set to 22 C)', '1, at least once', 'Repeating does no harm'),
   ('Commands that must act once only (open a valve for a dose)', '2, exactly once', 'Prevents a repeated action')])}
  <p class="small">QoS 1: the sender stores the message until PUBACK. QoS 2: the sender stores it until PUBREC, and the receiver keeps the packet identifier until it has sent PUBCOMP. Higher QoS means more packets, energy, delay and stored state. QoS applies <b>on each hop separately</b> (publisher to broker, broker to subscriber), and the effective QoS is the <b>lower</b> of the two.</p>
  <h4>Security</h4>
  <p class="small">Native user authentication is weak: a plain-text username and password. SSL/TLS protects it but adds significant overhead. Outside the protocol itself you can use client certificates or pre-shared keys, or encrypt the contents so only the right receivers can read them.</p>

  <h3>Part 4: choosing</h3>
  {table(['', 'HTTP (REST)', 'CoAP', 'MQTT'], [
   ('Transport', 'TCP', 'UDP', 'TCP'), ('Pattern', 'Request/response', 'Request/response (RESTful)', 'Publish/subscribe via a broker'),
   ('Header', 'Large, text-based', '4 bytes', '2 bytes minimum'), ('Reliability', 'From TCP only', 'CON and NON messages', 'QoS 0, 1, 2'),
   ('Distribution', 'One to one', 'One to one; multicast', 'One to none, one or many'), ('Constrained links', 'Not suitable', 'Suitable; sleeping nodes', 'Suitable; keeps a connection')])}
  <p class="small">MQTT against HTTP in the slides&rsquo; own words: data centric vs document centric, simple vs more complex, three service levels vs the same level for all, client libraries of 30 KB (C) and 100 KB (Java).</p>
  {table(['Slide example', 'Smart greenhouse', 'Battery sensors on a 6LoWPAN mesh'], [
   ('Situation', '40 sensors and valves on Wi-Fi; a dashboard and several staff need alerts', 'Sleeping nodes behind a gateway; a web application asks for readings'),
   ('Best fit', '<b>MQTT</b>', '<b>CoAP</b>'), ('Reliability', 'QoS 0 for readings, QoS 1 for alarms', 'NON for routine readings, CON for important requests'),
   ('Scaling', 'Wildcard topics; any number of subscribers', 'Max-Age caching in a proxy protects the nodes'),
   ('Web access', 'Dashboard subscribes to the broker', 'HTTP-to-CoAP proxy translates web requests')])}
  <p class="small"><b>MQTT in use (slide):</b> patients with pacemakers at home. An MQTT client in the monitoring appliance collects diagnostics when the patient is near and sends them to the broker; an analytics application subscribed to the topic looks for abnormalities and notifies the clinician.</p>
'''
    D['terms'][5] = terms([
     ('6LoWPAN', 'Adaptation layer that fits IPv6 into small 802.15.4 frames by compressing headers and fragmenting packets.'),
     ('Fragmentation', 'Cutting a packet into pieces that fit one frame each; losing one piece loses the packet.'),
     ('TCP / UDP', 'Reliable, connection-oriented transport / fast, best-effort, connectionless transport.'),
     ('REST', 'Web architecture style: resources with IDs, standard methods, stateless communication.'),
     ('CoAP', 'Constrained Application Protocol: REST-like, on UDP, 4-byte header.'),
     ('CON / NON / ACK / RST', 'Confirmable, non-confirmable, acknowledgement and reset message types in CoAP.'),
     ('Token vs Message ID', 'Token pairs a response with its request; Message ID pairs an ACK with its message.'),
     ('Max-Age', 'How many seconds a CoAP response may be reused from a cache; default 60.'),
     ('Cross-proxy', 'A proxy that translates HTTP requests into CoAP.'),
     ('MQTT broker', 'Intermediary that receives published messages and pushes them to topic subscribers.'),
     ('Wildcards + and #', '+ stands for one topic level; # for all remaining levels, only at the end.'),
     ('Retained message', 'The message a broker keeps on a topic and gives to each new subscriber.'),
     ('Last will', 'A message the broker publishes if a client drops without a normal DISCONNECT.'),
     ('Keep-alive / PINGREQ', 'The small message an idle client sends so the broker knows it is still there.'),
     ('QoS 0 / 1 / 2', 'At most once / at least once / exactly once delivery.'),
    ])
    D['boss'][5] = '<p class="small">The first six are the deck&rsquo;s own review questions. The slides print no answers, so these are built from the deck&rsquo;s content.</p>' + ''.join([
     qa('Explain why an adaptation layer such as 6LoWPAN is needed on an IEEE 802.15.4 link.',
      '<p>IPv6 needs links that carry at least 1280 bytes, but an 802.15.4 frame holds at most 127. 6LoWPAN sits between the link layer and IPv6: it compresses the 40-byte IPv6 header (and the UDP header) to a few bytes, fragments and reassembles larger packets, and allows 16-bit or 64-bit addresses. Every node can then have an IPv6 address. Trade-off: one lost fragment loses the whole packet, so keep messages small.</p>', 1),
     qa('Compare TCP and UDP for a sensor that sleeps most of the time on a lossy 100 kbit/s link.',
      '<p>TCP needs a three-way handshake, a header of at least 20 bytes and state at both ends; retransmission and congestion control keep the radio on longer. UDP sends at once with an 8-byte header and no state, so the sensor sends and returns to sleep. UDP suits it better. If a message matters, the application adds reliability, as CoAP does with CON.</p>', 2),
     qa('Design topics and wildcard subscriptions for a car park with sensors on each level and bay, for an operator display. (The design is my own.)',
      '<p>Publish to <code>carpark/&lt;level&gt;/&lt;bay&gt;/occupied</code>, for example <code>carpark/L2/B014/occupied</code>.</p><ul><li>Whole car park: <code>carpark/+/+/occupied</code></li><li>Level 2 only: <code>carpark/L2/+/occupied</code></li><li>Everything on level 2, including status: <code>carpark/L2/#</code></li></ul><p>Retain each message so a display that has just started shows every bay immediately. Keep commands on a separate branch such as <code>carparkcmd/...</code>.</p>', 3),
     qa('Compare CON and NON messages and state when each is used.',
      '<p>CON must be answered with ACK (or RST). Without an ACK the sender retransmits after about 2 s, doubling each time, up to 4 retries. Use it for alarms and important requests. NON has no ACK and no retransmission; use it for frequent readings, where the next value replaces a lost one.</p>', 4),
     qa('A pump station loses power. Describe what its subscribers receive and why.',
      '<p>The station cannot send a DISCONNECT. When the keep-alive runs out, the broker treats it as lost and publishes the last will registered at connection time, for example &ldquo;offline&rdquo; on the status topic, so every subscriber sees the change. If the will is retained, later subscribers see it too. The last retained reading is still served but is now stale, which is why the status topic matters. (This assumes the station registered a will.)</p>', 5),
     qa('Analyse the QoS level to use for a meter reading, a leak alarm and a command to close a valve.',
      '<p>Meter reading: QoS 0, since the next reading replaces a lost one (1 packet). Leak alarm: QoS 1, since delivery is assured and a duplicate is harmless (2 packets). Close a valve: QoS 1, because closing a closed valve does no harm. It would be QoS 2 only if repeating had an effect, such as opening a valve for one dose (4 packets). My reasoning for the valve follows the slide&rsquo;s &ldquo;safe to repeat&rdquo; rule.</p>', 6),
     qa('100 clients ask a CoAP sensor for a reading within one minute, and Max-Age is 60 s. How many requests reach the sensor, and what is the catch?',
      '<p>One. The proxy forwards the first request, caches the answer and serves the other 99. The catch: a client may get a reading up to 60 seconds old.</p>', 7),
     qa('A publisher sends with QoS 2 and a subscriber subscribed with QoS 0. What is the effective QoS, and why?',
      '<p>QoS 0. QoS applies on each hop separately (publisher to broker, broker to subscriber), and the effective level is the lower of the two.</p>', 8),
    ])

    # ================================================================== topic 6: cloud
    stages = [('Devices,', 'gateway'), ('Ingestion', ''), ('Rules and', 'streams'), ('Storage', ''), ('Analytics', 'and ML'), ('Apps', '')]
    d_pipe = svg(700, 236,
        ''.join(box(4 + 117 * i, 14, 104, 54, [x for x in s if x], 'bxs' if i == 0 else 'bx') for i, s in enumerate(stages))
        + ''.join(arr(108 + 117 * i, 41, 121 + 117 * i, 41, 'pl') for i in range(5))
        + ''.join(txt(56 + 117 * i, 88, a, 'ts') + txt(56 + 117 * i, 104, b, 'ts') for i, (a, b) in enumerate(
            [('sensors,', 'actuators'), ('MQTT broker,', 'login'), ('filter, route,', 'alert'), ('hot: time-series', 'cold: objects'), ('dashboards,', 'forecasts'), ('mobile, API,', 'commands')]))
        + box(4, 120, 689, 32, ['Device management: registry, shadow or twin, provisioning, over-the-air updates'], bold=False)
        + box(4, 158, 689, 32, ['Security: per-device identity, TLS, access policies, audit logs'], bold=False)
        + box(4, 196, 689, 32, ['Monitoring and cost control: metrics, alarms, usage reports'], bold=False),
        'Redrawn: a cloud IoT pipeline from devices through ingestion, rules, storage, analytics and applications, above three shared bars for device management, security and monitoring', 'pl')
    names = ['On-prem', 'IaaS', 'CaaS', 'PaaS', 'FaaS', 'SaaS']
    stack = ['Data, configuration', 'Application code', 'Scaling', 'Runtime', 'OS', 'Virtualisation', 'Hardware']
    you = [7, 5, 4, 3, 2, 1]  # rows from the top that you manage

    def cell(c, r):
        mine = r < you[c]
        return (f'<rect class="{"bxs" if mine else "bx"}" x="{152 + 91 * c}" y="{30 + 30 * r}" width="84" height="25" rx="7"/>'
                f'<text class="ts{" ton" if mine else ""}" x="{194 + 91 * c}" y="{47 + 30 * r}" text-anchor="middle">{"you" if mine else "provider"}</text>')
    d_who = svg(700, 246,
        ''.join(txt(194 + 91 * c, 20, n, 'tb') for c, n in enumerate(names)) + ''.join(txt(4, 47 + 30 * r, s, 'ts', 'start') for r, s in enumerate(stack))
        + ''.join(cell(c, r) for c in range(6) for r in range(7)),
        'Redrawn: who manages each layer. On-premises you manage all seven layers; IaaS five, CaaS four, PaaS three, FaaS two, SaaS only data and configuration', 'wh')

    D['vis'][6] = f'''
  <p class="small src"><b>Source of this topic:</b> &ldquo;Cloud Technology&rdquo; version 2 by Dr Yung-Wey Chong (30 slides, PDF dated 17 Dec 2026), added on 30 Dec 2026. It replaces the older cloud deck (Jan 2025) this page used before.</p>
  <h3>Part 1: what the cloud is</h3>
  <p class="small"><b>Cloud computing</b> is the <b>on-demand</b> delivery of compute power, database, storage, applications and other IT resources <b>via the internet</b> with <b>pay-as-you-go</b> pricing.</p>
  {table(['NIST characteristic', 'Meaning', 'IoT example'], [
   ('On-demand self-service', 'Resources provisioned automatically, without the provider&rsquo;s staff', 'Create a device registry and 1,000 device identities through an API in minutes'),
   ('Broad network access', 'Reached over the network by standard mechanisms', 'Dashboards on phone and laptop; devices connect by Wi-Fi, cellular or a LoRaWAN gateway'),
   ('Resource pooling', 'Pooled resources serve many customers (multi-tenancy), assigned dynamically', 'Many customers&rsquo; workloads share the same servers, separated logically'),
   ('Rapid elasticity', 'Capacity added and released quickly, often automatically', 'More processing when 100,000 meters report together'),
   ('Measured service', 'Usage is metered, monitored and reported', 'Billing by messages, gigabytes stored and compute time')])}
  <p class="small"><b>Building blocks (slides):</b> servers and virtualisation, networking, storage systems, data centres, middleware, runtime environments, virtualisation software, management and monitoring tools, APIs, security infrastructure, user interfaces, billing and metering. One figure pairs on-premises parts with AWS ones: firewalls and access lists with security groups, network ACLs and IAM; routers and switches with Elastic Load Balancing and VPC; servers with EC2 instances; DAS, SAN, NAS and RDBMS with EBS, EFS, S3 and RDS.</p>
  <h4>Virtual machine, container or serverless?</h4>
  {table(['Aspect', 'Virtual machine', 'Container', 'Serverless function'], [
   ('What is virtualised', 'The whole computer, through a hypervisor; each VM has its own guest OS', 'The operating system; containers share the host kernel', 'Only the code; the provider runs the servers'),
   ('Size and start', 'Gigabytes; tens of seconds to minutes', 'Megabytes; seconds', 'No server to manage; milliseconds to seconds (cold start)'),
   ('Isolation', 'Strong', 'Weaker, because the kernel is shared', 'Provided by the platform'),
   ('IoT use', 'Back end needing full control, such as a self-run MQTT broker', 'Microservices; gateways at the edge', 'Run a function on each message or rule match; billed per execution')])}
  <p class="small">A <b>hypervisor</b> allocates physical CPU, memory and storage to VMs, which is how pooling works. Sizes and start times are typical values and vary by platform.</p>

  <h3>Part 2: service and deployment models</h3>
  {d_who}
  <p class="small">Redrawn from the slide&rsquo;s sketch (credited there to #GCPSketchnote, @pvergadia). Moving right, you hand over one or two more layers each step, so you have <b>less control, less effort and stronger lock-in</b>.</p>
  {table(['Model', 'Provider manages', 'You manage', 'IoT example'], [
   ('IaaS', 'Physical servers, storage, network, virtualisation', 'Operating system, middleware, runtime, application, data', 'An MQTT broker (such as Mosquitto) on a cloud VM'),
   ('PaaS', 'IaaS layers plus OS, middleware and runtime', 'Application and data; device configuration', 'AWS IoT Core or Azure IoT Hub (commonly classed as PaaS)'),
   ('SaaS', 'The complete application', 'User accounts, settings, data entry', 'A hosted monitoring dashboard by subscription')])}
  {table(['Deployment', 'Who uses it', 'Typical IoT use'], [
   ('Public', 'Open to the general public; owned and run by a provider', 'Start-up sensor dashboard with variable load'),
   ('Private', 'One organisation, on its premises or hosted for it', 'Hospital monitoring where patient data must stay in-house'),
   ('Community', 'Organisations that share concerns (mission, security, compliance)', 'Several agencies sharing a smart-campus or research platform'),
   ('Hybrid', 'Two or more models linked so data and applications can move', 'Raw plant data on-premises, analytics in a public cloud'),
   ('Multi-cloud', 'Services from more than one public provider', 'Avoid lock-in; best coverage in each country')])}
  <p class="small"><b>Trap:</b> the slide title says five deployment models, but NIST SP 800-145 lists <b>four</b>. Multi-cloud describes using several providers and is not one of them.</p>

  <h3>Part 3: an IoT solution in the cloud</h3>
  {d_pipe}
  <h4>Managing devices you cannot reach</h4>
  {table(['Function', 'Purpose', 'Constraint it addresses'], [
   ('Registry and identity', 'A record of every device with its credentials and metadata', 'Millions of devices, each needing its own identity'),
   ('Provisioning', 'Zero-touch onboarding with a factory-installed certificate or key', 'Manual set-up does not scale'),
   ('Device shadow or twin', 'Cloud copy of the last reported and the desired state, kept while the device is offline', 'Devices sleep or lose the link; apps can still read and set state'),
   ('Remote configuration', 'Settings and commands sent to devices', 'Field visits are costly'),
   ('Over-the-air update', 'Signed firmware delivered in stages, with rollback', 'Vulnerabilities must be fixed without bricking the device')])}
  <h4>Where the data goes</h4>
  {table(['Storage type', 'Typical data', 'IoT use'], [
   ('Object storage', 'Files: raw archives, images, firmware', 'Raw data lake; cheap, durable, slower access'),
   ('Time-series database', 'Timestamped readings', 'Dashboards and trends; downsampling and retention rules'),
   ('Relational database', 'Structured records with relationships', 'Device inventory, customers, billing'),
   ('NoSQL key-value or document', 'Flexible schema, high write rate', 'Latest state of each device; JSON messages'),
   ('Block storage', 'Disk volumes attached to a VM', 'Storage under a self-managed database')])}
  <h4>Worked example: sizing the ingestion</h4>
  <p class="small">10,000 devices, each sending one 200-byte payload every 60 seconds, protocol headers excluded.</p>
  {table(['Quantity', 'Calculation', 'Result'], [
   ('Messages per second', '10,000 / 60', 'about 167'), ('Messages per day', '10,000 x 1,440 minutes', '14.4 million'),
   ('Data per day', '14.4 million x 200 bytes', '2.88 GB'), ('Data per 30 days', '2.88 GB x 30', '86.4 GB'),
   ('Messages per 30 days (billing unit)', '14.4 million x 30', '432 million'), ('Average uplink rate', '10,000 x 200 x 8 bits / 60 s', 'about 0.27 Mbit/s')])}
  <p class="small"><b>The catch:</b> if every device reports exactly on the minute, 10,000 messages land in one burst, far above the 167 per second average. Random delay (<b>jitter</b>) and a <b>queue</b> flatten the peak.</p>
  <h4>Local or cloud?</h4>
  <p class="small"><b>Local</b> means on or beside the device (edge), or on a gateway or server serving several devices. <b>Cloud</b> means a remote data centre reached through the uplink.</p>
  {table(['Factor', 'Favours local', 'Favours cloud'], [
   ('Latency needed', 'Milliseconds to about a second (alarms, control)', 'Seconds to hours are acceptable'),
   ('Data rate', 'High-rate source with a small useful result', 'Small messages or aggregated data'),
   ('Connectivity', 'Uplink intermittent or costly; must work offline', 'Reliable, affordable broadband'),
   ('Privacy', 'Raw personal data kept on site', 'Anonymised or aggregated data'),
   ('Scope and compute', 'One site, light computing', 'Many sites, large history, heavy training')])}

  <h3>Part 4: advantages, limits and protection</h3>
  <p class="small"><b>Six advantages:</b> trade capital expense for variable expense; massive economies of scale; stop guessing capacity; increase speed and agility (minutes, not weeks, to get resources); stop spending money running data centres; go global in minutes. Platforms shown: ThingWorx, V-ONE, SAP, Favoriot, Google Cloud, ThingSpeak, Salesforce, Microsoft Azure, AWS.</p>
  {table(['Concept', 'Meaning', 'IoT example'], [
   ('Vertical scaling (up)', 'A larger server', 'Bigger VM for the database; limited by hardware and needs a restart'),
   ('Horizontal scaling (out)', 'More servers behind a load balancer', 'More message-processing instances as the fleet grows'),
   ('Scalability', 'Handling growth by adding resources', 'Fleet grows from 1,000 to 1,000,000 devices'),
   ('Elasticity', 'Resources added <b>and released</b> automatically as demand changes', 'Capacity for the morning peak, released at night'),
   ('Burst handling', 'A queue between producers and consumers absorbs peaks', '100,000 meters reporting in the same minute')])}
  {table(['Constraint of cloud IoT', 'Effect', 'Mitigation'], [
   ('Latency', 'The round trip adds tens to hundreds of milliseconds, too slow for tight control loops', 'Process locally; use the cloud for analytics'),
   ('Bandwidth and cost', 'Raw high-rate data fills the uplink and raises charges', 'Filter, aggregate and compress before sending'),
   ('Dependence on connectivity', 'A link failure stops cloud features', 'Local buffering, store-and-forward, offline operation'),
   ('Energy', 'Repeated connections and transmissions drain batteries', 'Persistent connection, batching, longer reporting interval'),
   ('Vendor lock-in', 'Proprietary interfaces make migration costly', 'Open protocols (MQTT, HTTP) and standard data formats')])}
  {table(['Security issue', 'Risk', 'Preventive measure'], [
   ('Device identity', 'Default or shared credentials allow impersonation and botnets', 'Unique certificate or key per device; hardware secure element'),
   ('Data protection', 'Eavesdropping on the link; theft from storage', 'TLS in transit (MQTT on 8883); encryption at rest with managed keys'),
   ('Access control', 'Over-privileged accounts and exposed storage', 'Least-privilege roles, multi-factor authentication, audit logs'),
   ('Trust in the provider', 'Other tenants or provider staff may reach the data', 'Contracts and certifications; customer-managed keys; encrypt before upload'),
   ('Privacy and residency', 'Personal data stored in another country', 'PDPA 2010 section 129 (amended, in force from 1 April 2025, per the slide): transfer abroad only when a prescribed condition is met; minimise data; keep records')])}
'''
    D['terms'][6] = terms([
     ('Cloud computing', 'On-demand delivery of IT resources via the internet with pay-as-you-go pricing.'),
     ('Multi-tenancy', 'Many customers share the same physical resources, separated logically.'),
     ('Hypervisor', 'Software that allocates physical CPU, memory and storage to virtual machines.'),
     ('Container', 'A package that virtualises the operating system and shares the host kernel.'),
     ('Serverless / cold start', 'Run only code, billed per execution / the delay before a function starts.'),
     ('IaaS / PaaS / SaaS', 'Infrastructure, platform and software as a service; control falls from left to right.'),
     ('Hybrid vs multi-cloud', 'Linked deployment models vs services from several public providers.'),
     ('Ingestion', 'The entry point where a broker receives and authenticates device messages.'),
     ('Device shadow or twin', 'Cloud copy of a device&rsquo;s last reported and desired state.'),
     ('OTA update', 'Over-the-air firmware update: signed, staged, with rollback.'),
     ('Hot / cold storage', 'Time-series database for recent data / object store for archives (the pipeline slide&rsquo;s labels).'),
     ('Jitter', 'A random delay added before reporting so devices do not all send at once.'),
     ('Elasticity', 'Adding and releasing resources automatically as demand changes.'),
     ('Vendor lock-in', 'Depending on one provider&rsquo;s proprietary interfaces, so moving is costly.'),
    ])
    D['boss'][6] = ''.join([
     qa('Define cloud computing and explain the five NIST characteristics with an IoT example for two of them.',
      '<p>On-demand delivery of IT resources via the internet with pay-as-you-go pricing. On-demand self-service, broad network access, resource pooling, rapid elasticity, measured service. Examples: self-service, 1,000 device identities created through an API in minutes; elasticity, more processing when 100,000 meters report together.</p>', 1),
     qa('You need an MQTT broker. Compare running it as IaaS with using a PaaS service.',
      '<p>IaaS: run Mosquitto on a cloud VM. You manage the OS, middleware, runtime, application and data, so you get full control and more work. PaaS: AWS IoT Core or Azure IoT Hub. The provider also manages OS, middleware and runtime; you handle the application, data and device configuration. Less effort, less control, stronger lock-in.</p>', 2),
     qa('Compare virtual machines, containers and serverless functions on isolation and start-up.',
      '<p>VM: strong isolation because each has its own guest OS; gigabytes; tens of seconds to minutes. Container: weaker isolation because the kernel is shared; megabytes; seconds. Serverless: isolation provided by the platform; milliseconds to seconds, including the cold start.</p>', 3),
     qa('5,000 devices each send a 100-byte payload every 30 seconds. Find messages per second, messages per day and data per day. (My own numbers, using the slide&rsquo;s method.)',
      '<p>Per second: 5,000 / 30 = about 167. Per day: each device sends 2 x 1,440 = 2,880, so 5,000 x 2,880 = 14.4 million. Data: 14.4 million x 100 bytes = 1.44 GB a day. The message count matches the slide&rsquo;s example, but the data is half.</p>', 4),
     qa('For a factory with a safety shut-off, vibration sensors and monthly reports, what runs locally and what runs in the cloud? (My reasoning from the placement table.)',
      '<p>Safety shut-off: local, because it needs milliseconds and must work offline. Vibration: local filtering, because it is a high-rate source with a small useful result, then send summaries. Monthly reports and model training: cloud, because they need a large history and heavy computing, and delay is acceptable.</p>', 5),
     qa('What does a device shadow do, and why does IoT need it?',
      '<p>It is a cloud copy of the last reported state and the desired state. Devices sleep or lose the link, so applications read and set the shadow, and the state is kept while the device is offline.</p>', 6),
     qa('Smart-home case study (slide): how can the cloud handle the data volume, how do you cut latency, and which security measures protect users? (The slide gives no answers; these use the deck&rsquo;s other slides.)',
      '<p><b>Volume:</b> broker ingestion, a queue and jitter for bursts, elastic scaling out, time-series storage for recent data and object storage for archives; filter and aggregate at the gateway first. <b>Latency:</b> run alarms and light control locally and use the cloud for analytics; keep a persistent connection for remote commands. <b>Security:</b> unique certificate per device, TLS on 8883, encryption at rest, least-privilege roles with multi-factor login, audit logs, minimal data, and a check of PDPA rules before storing personal data abroad.</p>', 7),
     qa('Scalability versus elasticity: what is the difference?',
      '<p>Scalability handles growth by adding resources (1,000 to 1,000,000 devices). Elasticity also <b>releases</b> them automatically as demand changes (morning peak, released at night).</p>', 8),
    ])

    # ================================================================== story pieces
    D['psn'] = {
     4: psn('Devices run on small batteries, send a few bytes at a time and sit on lossy links, but must reach a gateway and a platform.',
            'Choose the topology and the wireless technology by trade-offs: BLE or ZigBee nearby, LPWAN or NB-IoT far away, 4G/5G when speed matters.',
            'The radio only carries bits. What language do devices speak without wasting battery?'),
     5: psn('A radio link only carries bits, and the web&rsquo;s HTTP over TCP is too heavy for small, sleepy devices.',
            '6LoWPAN fits IPv6 into tiny frames; CoAP brings REST to UDP; MQTT publishes and subscribes through a broker.',
            'Thousands of devices now send messages non-stop. What receives, stores and runs all of it?'),
     6: psn('Messages from thousands of devices need a place to land, be stored and be processed, and load comes in bursts.',
            'Rent it on demand: a cloud pipeline from ingestion to applications, with the right service model, storage and local/cloud split.',
            'The data is stored, but is it any good, and what does it tell you?'),
    }
    D['weeks'] = [(4, 'IoT networks', 'Constrained networks, topologies, and the wireless technologies from RFID to NB-IoT.'),
                  (5, 'IoT protocols', '6LoWPAN, TCP and UDP, REST, CoAP and MQTT, and how to choose.'),
                  (6, 'Cloud technology', 'Service and deployment models, the IoT cloud pipeline, sizing, placement and limits.')]
    D['cards'] = [
     ('What does the network layer carry?', 'Access (node to gateway), backhaul (gateway to platform), protocols.'),
     ('Constrained IoT traffic', 'Periodic uplink, long sleep, rare downlink; bytes to tens of bytes per message.'),
     ('Star, mesh, cluster tree', 'Lowest node energy but hub can fail / self-healing but relays stay awake / predictable paths but parent failure cuts a branch.'),
     ('PAN, LAN, WAN', 'Personal (metres), local (small area, one administrator), wide (large area, many ISPs).'),
     ('BLE', '2.4 GHz, sleeps between connections, years of battery, 1 Mbps.'),
     ('LPWAN', 'Low power, long range, low data rate, deep penetration; LoRaWAN and Sigfox.'),
     ('NB-IoT', '3GPP cellular standard in licensed spectrum: low power, cheap modules, reaches indoors and underground.'),
     ('Why 6LoWPAN?', 'IPv6 needs 1280-byte links; an 802.15.4 frame is at most 127 bytes. It compresses headers and fragments packets.'),
     ('IPv6 vs IPv4', '128-bit (about 3.4 x 10^38) vs 32-bit (about 4.3 billion); not interoperable.'),
     ('TCP vs UDP', 'Handshake, 20+ byte header, reliable / no setup, 8-byte header, best effort.'),
     ('CoAP', 'REST-like on UDP, 4-byte header, GET POST PUT DELETE, Max-Age caching.'),
     ('CON vs NON', 'CON: ACK needed, retries at about 2 s doubling, up to 4. NON: no ACK, no retry.'),
     ('Token vs Message ID', 'Token: response to request. Message ID: ACK to message, and finds duplicates.'),
     ('MQTT', 'Publish/subscribe through a broker on TCP; 2-byte header; port 1883, or 8883 with TLS.'),
     ('+ and # wildcards', '+ is exactly one level; # is all remaining levels and must be last. Subscriptions only.'),
     ('Retained message vs last will', 'Kept for new subscribers / published by the broker when a client drops abnormally.'),
     ('Which QoS?', 'Reading 0 (1 packet), alarm or repeatable command 1 (2 packets), once-only command 2 (4 packets).'),
     ('Cloud definition', 'On-demand delivery of IT resources via the internet with pay-as-you-go pricing.'),
     ('Five NIST characteristics', 'On-demand self-service, broad network access, resource pooling, rapid elasticity, measured service.'),
     ('IaaS, PaaS, SaaS for IoT', 'Own broker on a VM; AWS IoT Core or Azure IoT Hub; hosted dashboard.'),
     ('Four NIST deployment models', 'Public, private, community, hybrid. Multi-cloud is not one of them.'),
     ('Cloud IoT pipeline', 'Devices and gateway, ingestion, rules and streams, storage, analytics and ML, applications.'),
     ('Device shadow', 'Cloud copy of last reported and desired state, available while the device is offline.'),
     ('10,000 devices, 200 bytes, every 60 s', 'About 167 messages/s, 14.4 million a day, 2.88 GB a day.'),
     ('Five constraints of cloud IoT', 'Latency, bandwidth and cost, connectivity, energy, vendor lock-in.'),
    ]
    return cpc357_data.add(D, table, cards3, svg, box, txt, arr, ln)
