"""CPC357 Topics 7 and 8, from the two decks added on 30 Dec 2026 (both by Dr Yung-Wey Chong, USM):
  deck 11 "Data Management and Analytics in IoT" (41 slides, PDF dated 24 Dec 2026) -> Topic 7
  deck 12 "Security, Trust, and Privacy" (37 slides, PDF dated 20 Dec 2026)         -> Topic 8
They replace the 2024/25 decks. One labelled paragraph in Topic 8 keeps the real cases that only the older deck has.
add(...) fills the dictionary that cpc357_more.build() returns. Same content rules: decks only, own links and answers labelled, no slide pictures."""
from notes_lib import mindmap, terms, psn, qa


def add(D, table, cards3, svg, box, txt, arr, ln):
    D['maps'].update({
    7: mindmap('Data and Analytics',
      [('The data', ['Four forms, structured to raw', 'Velocity, veracity, variability', 'Metadata gives it meaning', 'Garbage in, garbage out']),
       ('Quality fixes', ['Noise reduction', 'Anomaly detection, cleansing', 'Missing value prediction', 'Data fusion']),
       ('Databases', ['RDBMS: schema, ACID, scale up', 'NoSQL: five types, BASE', 'Downsample and expire', 'CAP: consistent or available'])],
      [('Analytics', ['Six-stage pipeline', 'Descriptive to prescriptive', 'Batch vs stream', 'Local network vs cloud']),
       ('Machine learning', ['Supervised, unsupervised', 'Reinforcement', 'Eight steps, split by time', 'Watch for model drift']),
       ('Using it', ['Spark, TensorFlow, Kibana', 'Match chart to question', 'Alert, decide, actuate', 'Maintenance and traffic cases'])],
      'Mind map of Topic 7: IoT data, quality fixes, databases, analytics, machine learning and acting on results'),
    8: mindmap('Security, Trust, Privacy',
      [('Security goals', ['Confidentiality, integrity', 'Availability', 'Authenticity', 'Non-repudiation']),
       ('Why it is hard', ['Small CPU, battery, bandwidth', 'Years unattended', 'Attacks on all three layers']),
       ('Access', ['Authentication, then permission', 'RBAC, ABAC, tokens', 'Unique identity per device', 'Least privilege'])],
      [('Cryptography', ['Hash, MAC, signature', 'AES fast, RSA/ECC for keys', 'TLS on TCP, DTLS on UDP', 'Hop-by-hop vs end-to-end']),
       ('Defences', ['Secure boot, signed updates', 'Segment, allow-list, monitor', 'Mirai: default passwords', 'Risk = likelihood x impact']),
       ('Trust', ['Chain of trust, attestation', 'Four trust models', 'Zero trust']),
       ('Privacy', ['Five threats', 'GDPR and PDPA', 'Privacy by design', 'Six protecting techniques'])],
      'Mind map of Topic 8: security goals, constraints, access control, cryptography, defences, trust and privacy'),
    })

    # ================================================================== topic 7: data and analytics
    d_dq = svg(700, 212,
        ''.join(box(10, 10 + 50 * i, 180, 40, [a], bold=False) + box(280, 10 + 50 * i, 220, 40, [b], bold=False) + arr(190, 30 + 50 * i, 280, 30 + 50 * i, 'dq') + arr(500, 30 + 50 * i, 580, 88 + 12 * i, 'dq')
                for i, (a, b) in enumerate([('Noise and error', 'Noise reduction'), ('Abnormal points', 'Detection, cleansing'), ('Missing values', 'Missing value prediction'), ('Duplicate, inconsistent', 'Data fusion')]))
        + box(580, 66, 114, 80, ['Confident', 'decisions'], 'bxs', small_rest=True),
        'Redrawn: four data problems, the quality fix for each, and confident decisions as the result', 'dq')
    pipe = [('1. Sense', 'collect'), ('2. Transport', 'move'), ('3. Ingest', 'and store'), ('4. Process', 'and clean'), ('5. Analyse', 'learn'), ('6. Visualise', 'and act')]
    d_pipe = svg(700, 140,
        ''.join(box(4 + 117 * i, 12, 106, 54, list(s), 'bxs' if i == 5 else 'bx', small_rest=True) for i, s in enumerate(pipe))
        + ''.join(arr(110 + 117 * i, 39, 121 + 117 * i, 39, 'an') for i in range(5))
        + f'<path class="ln dash" d="M640 66 V104 H57 V72" fill="none" marker-end="url(#ahan)"/>'
        + txt(350, 126, 'closing the loop: the result can drive an actuator, which changes what is sensed (loop drawn by me)', 'ts'),
        'Redrawn: the six-stage IoT analytics pipeline from sensing to acting, with a loop back to the device', 'an')
    d_types = svg(700, 120,
        ''.join(box(10 + 174 * i, 14, 158, 58, list(s), 'bxs' if i == 3 else 'bx', small_rest=True) for i, s in enumerate(
            [('Descriptive', 'What happened?'), ('Diagnostic', 'Why did it happen?'), ('Predictive', 'What will happen?'), ('Prescriptive', 'What should be done?')]))
        + ''.join(arr(168 + 174 * i, 43, 184 + 174 * i, 43, 'ty') for i in range(3)) + txt(350, 106, 'From looking back to choosing the next action (order as on the slide)', 'ts'),
        'Redrawn: four types of analytics, descriptive, diagnostic, predictive and prescriptive, with the question each answers', 'ty')

    D['vis'][7] = f'''
  <p class="small src"><b>Source of this topic:</b> deck 11, &ldquo;Data Management and Analytics in IoT&rdquo; by Dr Yung-Wey Chong (41 slides, PDF dated 24 Dec 2026), added on 30 Dec 2026. It replaces the older 2024/25 deck this page used before.</p>
  <h3>Part 1: what IoT data is like</h3>
  <p class="small">Data is the foundation for insights, decisions and automation. It can be stored locally, centrally or distributed. The deck opens with a quote it credits to W. Edwards Deming: without data, you&rsquo;re just another person with an opinion.</p>
  {table(['Form', 'What it is', 'IoT example', 'Typical storage'], [
   ('Structured', 'Fixed fields, predefined schema', 'Meter ID, timestamp and reading in a table', 'Relational database'),
   ('Semi-structured', 'Self-describing records, flexible fields (JSON, XML)', '<code>{"id":"t1","temp":24.5}</code>', 'Document database'),
   ('Unstructured', 'No predefined data model', 'Camera images, audio, free-text logs', 'Object storage, data lake'),
   ('Time-series', 'Values ordered by timestamp', 'Temperature every 30 s', 'Time-series database')])}
  <p class="small"><b>Metadata</b> (unit, location, sensor type, calibration date) makes a raw reading interpretable. Without it, quality problems follow.</p>
  {cards3([
   ('Volume and mix', 'Hundreds or thousands of nodes over a wide area give massive, mixed, streaming, often redundant data.'),
   ('Velocity', 'Data is generated, sent and processed at high speed.'),
   ('Veracity', 'It may be inaccurate: sleeping nodes, flat batteries, limited sensors.'),
   ('Variability', 'The flow is inconsistent and fluctuates.')])}
  <p class="small"><b>Why analyse it (slide):</b> decision making and insights, operational efficiency, real-time monitoring and control, better user experience, scalability, cost reduction, innovation. The &ldquo;explosion of data&rdquo; slide gives figures such as 13.4 billion connected IoT devices and 91 million Google searchers a day, with no year or source, so treat them as illustrations.</p>
  <h3>Garbage in, garbage out</h3>
  <p class="small">Computers process poor input without question and produce nonsense. It gets worse when metadata is not maintained or the database is too complex to understand. A data management framework turns garbage data and bad decisions into accurate data and actionable insight.</p>
  {d_dq}
  {table(['Fix', 'Techniques'], [
   ('Noise reduction', '<b>Filtering</b> (digital signal processing), <b>smoothing</b> (reduce high-frequency variation), <b>quality-aware sampling</b> (choose points to reduce noise).'),
   ('Anomaly detection and cleansing', 'Build a model of &ldquo;normal&rdquo;, flag what does not fit. <b>Statistical</b> methods, <b>machine learning</b> (isolation forests, clustering), <b>rules</b>.'),
   ('Missing value prediction', '<b>Imputation</b> (mean, median, mode), <b>machine learning</b> from other features, <b>time-series interpolation</b>.'),
   ('Data fusion', '<b>Sensor</b> fusion (several sensors), <b>model-based</b> fusion (mathematical models), <b>information</b> fusion (different levels of abstraction).')])}
  <p class="small">My reading of slide 12: its chart plots a float sensor and an ultrasonic sensor measuring the same depth. Both are noisy and disagree slightly, which is the case for smoothing and sensor fusion.</p>

  <h3>Part 2: where to keep it</h3>
  {table(['', 'Relational (RDBMS)', 'NoSQL (&ldquo;not only SQL&rdquo;)'], [
   ('Data', 'Structured, uniform; tables and columns; predefined schema', 'No fixed schema; denormalised data avoids joins'),
   ('Query', 'SQL: select, insert, update, delete', 'Does not use SQL as its query language'),
   ('Scaling', '<b>Up:</b> more hardware power', '<b>Out:</b> spread the load by partitioning and replication'),
   ('Transactions', '<b>ACID</b>', '<b>BASE</b>'), ('CAP choice', 'Favours consistency', 'Favours availability')])}
  {table(['NoSQL type', 'Data model', 'Typical IoT use', 'Example'], [
   ('Key-value', 'A key points to a value', 'Latest state of each device, sessions', 'Redis'),
   ('Document', 'JSON-like documents', 'Device profiles, mixed messages', 'MongoDB'),
   ('Column-family', 'Wide rows grouped by key and column', 'Very high write volume of sensor history', 'Cassandra'),
   ('Graph', 'Nodes and relationships', 'Relationships between devices, city topology', 'Neo4j'),
   ('Time-series', 'Timestamped points with compression', 'Telemetry and monitoring', 'InfluxDB')])}
  <p class="small"><b>Choose by query pattern, not popularity.</b> IoT data is not uniform, so several types often coexist.</p>
  <h4>Time-series data</h4>
  <p class="small">Every record has a timestamp, writes are continuous and append-only, and queries ask for a time range. <b>Downsampling</b> replaces raw values with aggregates. A <b>retention policy</b> keeps raw data briefly and aggregates longer, then deletes. <b>Windowed queries</b> give the mean, minimum or maximum per hour or day. Time-series databases are built for high write rates, time-based indexing and compression.</p>
  <p class="small"><b>Worked example (slide):</b> 1000 sensors, one sample a second: 1000 x 86,400 = <b>86.4 million</b> records a day. One-minute averages: 1000 x 1,440 = <b>1.44 million</b> a day, a <b>60-fold</b> reduction.</p>
  <h4>Transactions and the CAP theorem</h4>
  {table(['ACID (relational)', 'Meaning'], [('Atomic', 'The transaction is one indivisible unit'), ('Consistent', 'The database is consistent before and after'), ('Isolated', 'Transactions run without interfering'), ('Durable', 'Committed changes persist')])}
  {table(['BASE (NoSQL)', 'Meaning'], [('Basically available', 'Basic availability even during failures'), ('Soft state', 'Temporary inconsistency is allowed'), ('Eventually consistent', 'The system becomes consistent over time')])}
  <p class="small"><b>CAP:</b> when the network is partitioned, a distributed database cannot guarantee all three of <b>consistency</b> (every read returns the latest write), <b>availability</b> (every request gets a response) and <b>partition tolerance</b> (it works when messages between nodes are lost). IoT networks are unreliable, so partitions must be tolerated, and the real choice is <b>consistency or availability</b>. A temperature dashboard can be slightly stale (availability). An actuator interlock or billing record needs the latest value (consistency).</p>

  <h3>Part 3: turning data into decisions</h3>
  {d_pipe}
  {d_types}
  {table(['Type', 'Typical methods', 'IoT example'], [
   ('Descriptive', 'Aggregation, statistics, dashboards', 'Daily energy use of a building'),
   ('Diagnostic', 'Correlation, drill-down, root-cause analysis', 'Why a pump overheated'),
   ('Predictive', 'Regression, classification, forecasting', 'Remaining life of a motor'),
   ('Prescriptive', 'Optimisation, rules, reinforcement learning', 'Schedule HVAC to minimise energy')])}
  {table(['', 'Batch', 'Stream'], [
   ('Data', 'Stored data collected over time', 'Continuous events as they arrive'), ('Latency', 'Minutes to hours', 'Milliseconds to seconds'),
   ('Use', 'Historical analysis, model training, reports', 'Alarms, live control, anomaly detection'),
   ('Tools', 'Hadoop MapReduce, Spark', 'Spark Streaming, Kafka Streams, Flink'),
   ('Difficulty', 'Simpler; can be re-run', 'Must handle late, out-of-order and lost data')])}
  {table(['', 'Local network (device, gateway, local server)', 'Cloud'], [
   ('Latency', 'Low', 'Highest'), ('Computing power', 'Very limited to moderate', 'Very large, elastic'),
   ('Bandwidth', 'Lowest to moderate', 'Highest if raw data are sent'), ('Privacy', 'Data stay on site', 'Data leave the site'),
   ('Typical task', 'Filtering, threshold alarms, small models, local dashboards', 'Model training, long-term storage, fleet analytics')])}
  <h4>Machine learning on IoT data</h4>
  {table(['Learning', 'Task', 'Algorithms', 'IoT example'], [
   ('Supervised', 'Classification', 'Decision tree, random forest, SVM, neural network', 'Machine is normal, worn or faulty'),
   ('Supervised', 'Regression, forecasting', 'Linear regression, ARIMA, LSTM', 'Forecast energy demand'),
   ('Unsupervised', 'Clustering', 'k-means', 'Group sensors that behave alike'),
   ('Unsupervised', 'Anomaly detection', 'Isolation forest, one-class SVM', 'Detect abnormal vibration'),
   ('Reinforcement', 'Control', 'Q-learning', 'Learn a heating control policy')])}
  <p class="small"><b>Eight steps to a prediction model:</b> (1) define the goal and decision, such as predicting a bearing failure within 7 days; (2) collect and clean; (3) prepare features (windows, mean, variance, normalisation, aligned timestamps); (4) <b>split by time</b> into training, validation and test, and do not shuffle a time series; (5) train and select; (6) evaluate on unseen data; (7) deploy in the cloud or as a compact edge model; (8) monitor and retrain, because accuracy <b>drifts</b> as conditions change.</p>
  <h4>Tools, charts and alerts</h4>
  {table(['Tool', 'Role', 'Typical IoT use'], [
   ('Apache Spark', 'Distributed batch and stream processing', 'Large historical analysis, streaming aggregation'),
   ('TensorFlow', 'Machine learning (TensorFlow Lite for devices)', 'Train and deploy prediction models'),
   ('Kibana', 'Dashboards over search and time-series data', 'Real-time logs and metrics'),
   ('Power BI', 'Business intelligence and reporting', 'Management reports'), ('Tableau', 'Visual analytics', 'Exploring and presenting data')])}
  <p class="small"><b>Match the chart to the question:</b> line for a trend, gauge or single number for the current value, histogram for a distribution, heat map for patterns by time or place, map for location. <b>Alerts</b> come from thresholds, rate of change or an anomaly detector; too many false alarms cause <b>alert fatigue</b>, and real ones get ignored. <b>Closing the loop:</b> an alert leads to a decision that can drive an actuator, and the response time needed decides whether that runs at the edge or in the cloud. Good dashboards show few indicators, with units and time ranges.</p>
  <h3>Two case studies</h3>
  {table(['', 'Predictive maintenance', 'Smart city traffic'], [
   ('Goal', 'Predict failures before they happen', 'Improve traffic flow'), ('Data', 'Vibration and temperature sensors', 'Roadside sensors and cameras'),
   ('Analytics', 'Predictive', 'Predictive, with prescriptive signal timing'), ('Processing', 'Stream for alarms, batch for training', 'Stream for real-time signal control'),
   ('Where', 'Edge for alarms, private or cloud for training', 'Junction edge or fog, cloud for city-wide analysis'),
   ('Data quality risk', 'Noise, missing data when links fail, model drift', 'Noisy and missing sensors, duplicate feeds'),
   ('Security and privacy', 'Proprietary process data, ransomware', 'Camera data about people, falsified counts'),
   ('Result', 'Less unplanned downtime, higher equipment efficiency (OEE)', 'Less congestion, safer, shorter commutes')])}
  <p class="small"><b>Four common challenges:</b> data volume, data variety, real-time processing, interoperability.</p>
'''
    D['terms'][7] = terms([
     ('Semi-structured data', 'Self-describing records with flexible fields, such as JSON or XML.'),
     ('Metadata', 'Data about a reading: unit, location, sensor type, calibration date.'),
     ('Velocity, veracity, variability', 'Speed of data, how accurate it is, and how unevenly it flows.'),
     ('Imputation', 'Filling a missing value with a statistic such as the mean, median or mode.'),
     ('Data fusion', 'Combining several sources to filter out interference.'),
     ('Denormalised data', 'Data stored with copies so that joins are not needed (the copies part is my gloss).'),
     ('Downsampling', 'Replacing raw values with aggregates, such as one-minute averages.'),
     ('Retention policy', 'A rule for how long raw data and aggregates are kept.'),
     ('ACID / BASE', 'Relational transaction guarantees / NoSQL availability with eventual consistency.'),
     ('CAP theorem', 'When the network is partitioned, a distributed database must choose consistency or availability.'),
     ('Batch / stream', 'Process stored data later / process events as they arrive.'),
     ('Supervised / unsupervised / reinforcement', 'Learn from labelled examples / find structure without labels / learn a policy by trial (glosses are mine; the slide gives tasks).'),
     ('Model drift', 'Accuracy falling over time because conditions change.'),
     ('Alert fatigue', 'So many false alarms that people ignore them all.'),
    ])
    D['boss'][7] = '<p class="small">The first four are the deck&rsquo;s own review questions. The slides print no answers, so these are built from the deck&rsquo;s content.</p>' + ''.join([
     qa('Differentiate descriptive, diagnostic, predictive and prescriptive analytics, with an IoT example of each.',
      '<p>Descriptive: what happened? Daily energy use of a building. Diagnostic: why did it happen? Why a pump overheated. Predictive: what will happen? Remaining life of a motor. Prescriptive: what should be done? Schedule HVAC to minimise energy.</p>', 1),
     qa('Compare batch and stream processing for a network of smart electricity meters. (The meter examples are mine.)',
      '<p>Batch works on stored data with minutes to hours of delay: monthly bills, demand reports, training a forecast model. It is simpler and can be re-run. Stream handles readings as they arrive, in milliseconds to seconds: outage alarms or sudden abnormal use. It must cope with late, out-of-order and lost data. A meter network needs both.</p>', 2),
     qa('Analyse where to run the analytics (edge, fog or cloud) for camera-based parking monitoring. (My reasoning; the deck does not define fog, so I take it as a local server between device and cloud.)',
      '<p><b>Edge:</b> detect occupied bays on the camera or gateway, because raw video uses the most bandwidth and shows people and number plates. Send only counts. <b>Fog:</b> combine the cameras of one car park, run the local display and keep working if the uplink fails. <b>Cloud:</b> compare many car parks, store history, train the model. Latency, bandwidth and privacy push detection to the edge; scale and computing power push training to the cloud.</p>', 3),
     qa('Compare key-value, document and time-series databases for storing sensor readings.',
      '<p>Key-value (Redis): fast lookup of one value per key, so it suits the latest state of each device, not history. Document (MongoDB): JSON-like records with flexible fields, so it suits device profiles and messages of different shapes. Time-series (InfluxDB): timestamped points with compression, high write rates, downsampling and windowed queries, so it is the best fit for the readings themselves. Several can coexist.</p>', 4),
     qa('500 sensors sample every 2 seconds. How many records a day, and how many after one-minute averaging? (My own numbers, using the slide&rsquo;s method.)',
      '<p>Raw: each sensor gives 86,400 / 2 = 43,200 a day, so 500 x 43,200 = 21.6 million. One-minute averages: 500 x 1,440 = 720,000. That is a 30-fold reduction, because each minute had 30 samples.</p>', 5),
     qa('State the CAP theorem. Why is partition tolerance not optional in IoT, and what do a dashboard and an interlock each choose?',
      '<p>When the network is partitioned, a distributed database cannot guarantee consistency, availability and partition tolerance together. IoT links are unreliable, so partitions will happen and must be tolerated. A temperature dashboard chooses availability and accepts slightly stale data. An actuator interlock chooses consistency because it needs the latest value.</p>', 6),
     qa('Match each data problem to its quality fix and give one technique for each.',
      '<p>Noise and error: noise reduction (filtering, smoothing, quality-aware sampling). Abnormal points: anomaly detection and cleansing (statistics, isolation forest, rules). Missing values: prediction (mean imputation, interpolation). Duplicate or inconsistent data: data fusion (sensor, model-based, information fusion).</p>', 7),
     qa('Why must a time series be split by time rather than shuffled, and why retrain a deployed model?',
      '<p>The deck gives the rule: keep training, validation and test in time order. My reason: shuffling lets the model train on readings from after the ones it is tested on, so the score looks better than it will be in use. Retrain because conditions change and accuracy drifts.</p>', 8),
    ])

    # ================================================================== topic 8: security, trust, privacy
    d_goal = svg(700, 200,
        ''.join(box(10 + 234 * i, 14, 212, 58, list(s), 'bxs', small_rest=True) for i, s in enumerate(
            [('Confidentiality', 'only authorised can read'), ('Integrity', 'not altered'), ('Availability', 'works when needed')]))
        + box(126, 112, 212, 58, ['Authenticity', 'sender is who it claims'], small_rest=True) + box(362, 112, 212, 58, ['Non-repudiation', 'cannot deny an action'], small_rest=True)
        + txt(350, 96, 'extended by', 'ts') + txt(350, 192, 'Both extra goals depend on identity and cryptographic proof', 'ts'),
        'Redrawn: the three core security goals, confidentiality, integrity and availability, extended by authenticity and non-repudiation', 'go')
    d_hop = svg(700, 236,
        ''.join(box(10, y, 130, 48, ['Sensor'], bold=False) + box(285, y, 130, 48, b, c, bold=False) + box(560, y, 130, 48, ['Subscriber'], bold=False)
                + arr(140, y + 24, 285, y + 24, 'hp') + arr(415, y + 24, 560, y + 24, 'hp')
                for y, b, c in ((34, ['Broker reads it'], 'bxs'), (150, ['Broker: sealed'], 'bx')))
        + txt(350, 20, 'Hop-by-hop: TLS on each connection', 'tb') + txt(212, 50, 'TLS', 'ts') + txt(487, 50, 'TLS', 'ts')
        + txt(350, 136, 'End-to-end: the payload itself is encrypted', 'tb') + txt(212, 166, 'sealed payload', 'ts') + txt(487, 166, 'sealed payload', 'ts')
        + txt(350, 224, 'Topic names stay visible to the broker in both cases', 'ts'),
        'Redrawn: with TLS on each hop the broker can read the payload; with payload encryption only the subscriber can', 'hp')
    chain = [('1. Root of trust', 'cannot be modified'), ('2. Secure boot', 'signed code only'), ('3. Identity', 'key in hardware'), ('4. Attestation', 'proves software'), ('5. Authorise', 'or refuse')]
    d_chain = svg(700, 104,
        ''.join(box(4 + 140 * i, 14, 130, 58, list(s), 'bxs' if i == 0 else 'bx', small_rest=True) for i, s in enumerate(chain))
        + ''.join(arr(134 + 140 * i, 43, 144 + 140 * i, 43, 'ch') for i in range(4)) + txt(350, 96, 'If one link fails, nothing above it can be trusted', 'ts'),
        'Redrawn: the five-step chain of trust from hardware root of trust to platform authorisation', 'ch')

    D['vis'][8] = f'''
  <p class="small src"><b>Source of this topic:</b> deck 12, &ldquo;Security, Trust, and Privacy&rdquo; by Dr Yung-Wey Chong (37 slides, PDF dated 20 Dec 2026), added on 30 Dec 2026. It replaces the older 2024/25 deck this page used before.</p>
  <p class="small">The deck opens with two news stories: the FBI seeing more &ldquo;swatting&rdquo; crimes as people hack into Ring doorbell cameras, and an 11-year-old who hacked Bluetooth devices at a security conference to control his robotic teddy bear.</p>
  <h3>Part 1: three words that are not the same</h3>
  {table(['', 'Security', 'Trust', 'Privacy'], [
   ('Central question', 'Is the system protected from attack?', 'Can it be relied on to behave as expected?', 'Is personal data collected and used appropriately?'),
   ('Main goal', 'Confidentiality, integrity, availability', 'Confidence in devices, data and the ecosystem', 'Individual control over personal data'),
   ('Typical measures', 'Encryption, authentication, patching', 'Attestation, certificates, audits, reputation', 'Minimisation, consent, anonymisation'),
   ('Example failure', 'A botnet takes over cameras', 'Falsified sensor data is accepted as genuine', 'Smart meter data shows when a home is empty')])}
  <p class="small"><b>How they link:</b> security measures supply the evidence for trust, but a secure system can still violate privacy by collecting too much.</p>
  {d_goal}
  {table(['Goal', 'Example IoT attack', 'Typical control'], [
   ('Confidentiality', 'Eavesdropping on an unencrypted link', 'Encryption (TLS, DTLS)'), ('Integrity', 'False data injection, command tampering', 'Hash, MAC, digital signature'),
   ('Availability', 'DDoS, radio jamming, battery drain', 'Rate limiting, redundancy'), ('Authenticity', 'Spoofing, rogue device', 'Certificates, mutual authentication'),
   ('Non-repudiation', 'A disputed actuator command', 'Digital signatures, audit logs')])}

  <h3>Part 2: why IoT is hard to protect</h3>
  <p class="small"><b>Five challenges:</b> device proliferation, communication security, resource constraints, firmware and software vulnerabilities, lack of standardisation.</p>
  {table(['Constraint', 'Effect on security', 'Typical response'], [
   ('Limited CPU and memory', 'Heavy cryptography is slow or impossible', 'Lightweight ciphers, elliptic curve cryptography'),
   ('Limited battery', 'Security work costs energy; attacks can drain it', 'Efficient protocols, sleep schedules, rate limiting'),
   ('Low bandwidth and loss', 'Long handshakes and large certificates are costly', 'Session resumption, compact messages'),
   ('Long life, unattended', 'Years without patches', 'Secure over-the-air updates, support commitment'),
   ('Physical exposure', 'An attacker can open the device and extract keys', 'Tamper resistance, secure element'),
   ('Heterogeneity', 'Many vendors, no common baseline', 'Standards, gateway enforcement')])}
  {table(['Layer', 'Typical attacks', 'Example defences'], [
   ('Perception (device)', 'Physical tampering, node capture, side-channel attacks, fake sensor data', 'Tamper resistance, secure boot, sensor fusion'),
   ('Network', 'Eavesdropping, man-in-the-middle, replay, jamming, spoofing', 'TLS or DTLS, message counters, authentication'),
   ('Application and cloud', 'Weak APIs, default credentials, injection, account takeover, data breach', 'Strong authentication, input validation, least privilege, patching')])}
  <p class="small"><b>Replay:</b> a captured valid message is sent again, for example to unlock a door; counters and timestamps defeat it. <b>Man-in-the-middle:</b> an attacker relays and alters messages between two parties who think they talk directly.</p>

  <h3>Part 3: who are you, and what may you do?</h3>
  <p class="small"><b>Authentication</b> verifies identity before access (passwords, biometrics, certificates, multi-factor). <b>Authorisation</b> then grants permissions. <b>Least privilege</b> applies to every model: only the rights needed, for only as long as needed.</p>
  {table(['Model', 'Decision based on', 'IoT example', 'Limitation'], [
   ('RBAC', 'The role assigned', 'A technician reads all sensors, changes none', 'Roles become coarse or numerous'),
   ('ABAC', 'Attributes of user, device, resource, context', 'Maintenance right valid at one site in working hours', 'Policies are complex to manage'),
   ('Token (OAuth 2.0 scopes)', 'A signed token with specific rights for a limited time', 'An app allowed to read one device&rsquo;s data', 'Tokens must be protected and expire; ACE-OAuth (RFC 9200) adapts it to constrained devices')])}
  {cards3([
   ('Unique identity', 'Every device needs its own credentials. Shared or default passwords were the root cause of Mirai.'),
   ('Certificates (PKI)', 'A certificate authority signs a certificate that binds a public key to a device identity.'),
   ('Mutual authentication', 'In TLS the device verifies the server and the server verifies the device.'),
   ('Pre-shared keys (PSK)', 'Cheaper for small devices, but each key must be distributed securely and it scales poorly.'),
   ('Key lifecycle', 'Provision, rotate periodically, revoke when a device is lost or compromised.'),
   ('Key storage', 'In a secure element or protected memory, not in plain flash.')])}

  <h3>Part 4: cryptography you need to tell apart</h3>
  {table(['Mechanism', 'Key', 'Accidental error?', 'Deliberate change?', 'Identifies the sender?', 'IoT example'], [
   ('Checksum or CRC', 'None', 'Yes', 'No', 'No', ''),
   ('Hash (SHA-256)', 'None', 'Yes', '<b>No:</b> the attacker recomputes it', 'No', 'Check of a downloaded firmware file'),
   ('MAC (HMAC)', 'Shared secret', 'Yes', 'Yes', 'Only that the sender holds the shared key', 'Sensor messages to a gateway'),
   ('Digital signature', 'Private signs, public verifies', 'Yes', 'Yes', '<b>Yes,</b> with non-repudiation', 'Signed firmware or command')])}
  <p class="small"><b>The firmware attack (slide):</b> a file and its hash come from the same server. An attacker who controls the server replaces both, and the check still passes. <b>Defence:</b> the vendor signs with a private key and the device verifies with the public key stored at manufacture. <b>Watch out:</b> an earlier slide lists hash functions and checksums as detecting tampering; the later slides correct that to accidental corruption only, unless a key is involved.</p>
  {table(['', 'Symmetric (AES)', 'Asymmetric (RSA, ECC)'], [
   ('Keys', 'One shared secret', 'A public and private pair'), ('Speed and energy', 'Fast, low energy', 'Slower, higher energy'),
   ('Key distribution', 'Hard: must be shared securely', 'Easier: the public key can be published'), ('Typical use', 'Bulk data in a session', 'Key exchange, signatures, certificates'),
   ('Constrained devices', 'AES hardware is common', '256-bit ECC is comparable to 3072-bit RSA')])}
  <p class="small"><b>TLS uses both:</b> asymmetric to authenticate and agree a session key, then symmetric to protect the data. Lightweight ciphers exist too, such as Ascon, selected by NIST in 2023.</p>
  {table(['Protocol', 'Secure form', 'Transport', 'Port'], [('HTTP', 'HTTPS (TLS)', 'TCP', '443'), ('MQTT', 'MQTT over TLS', 'TCP', '8883 (1883 unencrypted)'), ('CoAP', 'CoAPS (DTLS)', 'UDP', '5684 (5683 unencrypted)')])}
  <p class="small"><b>DTLS</b> adapts TLS to datagrams, so it tolerates loss and reordering. The handshake adds round trips and bytes, which matters on a 100 kbit/s link; session resumption reduces it. Encryption does not replace per-device credentials and topic permissions at the broker.</p>
  {d_hop}
  {table(['Approach', 'Protection ends at', 'Broker sees payload?', 'Example'], [
   ('TLS or DTLS per connection', 'The broker or proxy', 'Yes', 'MQTT over TLS on 8883'),
   ('Payload encryption', 'The subscriber that holds the key', 'No (topic names stay visible)', 'AES-GCM payload with shared keys'),
   ('Object security', 'The recipient that verifies or decrypts', 'No', 'CoAP with OSCORE (RFC 8613), across proxies')])}
  <p class="small"><b>Trap:</b> TLS alone is not end-to-end encryption when a broker sits in the middle. The price of end-to-end is key management between publishers and subscribers, and a broker that cannot filter on content.</p>

  <h3>Part 5: defending devices and networks</h3>
  {table(['Device defence', 'What it does'], [
   ('Secure boot', 'Each start-up stage verifies the signature of the next, so tampered firmware does not run'),
   ('Hardware root of trust', 'A secure element or trusted platform module stores keys and does the first check'),
   ('Secure OTA update', 'Images are signed, verified before installation, and sent encrypted'),
   ('Rollback protection', 'Version numbers stop an attacker reinstalling old, vulnerable firmware'),
   ('Smaller attack surface', 'Change default credentials; disable unused services such as Telnet and debug ports'),
   ('Support lifetime', 'A device that cannot be patched is a permanent weakness')])}
  <p class="small">Rollback means two things: in Topic 6 it is returning to a working version when an update fails; here it is an attack that forces an old version (my note).</p>
  {table(['Network defence', 'What it does'], [
   ('Defence in depth', 'Independent layers (device, network, cloud, people), so one failure does not expose everything'),
   ('Segmentation', 'IoT on its own network (VLAN), away from business systems'),
   ('Gateway enforcement', 'Authenticates, filters and protects devices too limited to do it themselves'),
   ('Allow-list firewall', 'A sensor talks only to its broker or server'),
   ('Monitoring', 'Compare traffic with a baseline; a camera contacting many addresses suggests infection'),
   ('Rate limiting', 'Limits damage from flooding and resource-draining requests')])}
  <h4>Case study: Mirai</h4>
  <p class="small"><b>Mechanism:</b> scan the Internet for open Telnet (ports 23 and 2323) and try a built-in list of default usernames and passwords. <b>No software vulnerability was exploited.</b> <b>2016 attacks:</b> Krebs on Security (September), the host OVH, and the DNS provider Dyn (October), which disrupted many well-known sites. <b>Victims:</b> embedded Linux devices, mainly IP cameras, DVRs and home routers. The source code was published in late 2016 and produced many variants. <b>Lessons:</b> unique credentials, disable Telnet and unused services, do not expose management services to the Internet, provide an update path.</p>
  <p class="small"><b>The two Mirai slides differ:</b> the first says it targets devices with ARC processors; the second says the original builds covered ARM, MIPS and PowerPC, and ARC came with later variants in 2018. The second is the more detailed account.</p>
  <h4>Risk assessment</h4>
  <p class="small"><b>Risk = likelihood x impact.</b> Identify assets, identify threats and weaknesses, score, select controls, review. Example bands: 1 to 6 low, 7 to 12 medium, 13 to 25 high. Treat the highest scores first.</p>
  {table(['Threat', 'Likelihood', 'Impact', 'Score', 'Priority'], [('Default password on a camera', '5', '4', '20', 'High'), ('Firmware never updated', '4', '4', '16', 'High'), ('Unencrypted MQTT on the local network', '3', '3', '9', 'Medium'), ('Physical theft of a sensor', '2', '2', '4', 'Low')])}
  {table(['Standard', 'Scope', 'Example requirements'], [
   ('ETSI EN 303 645', 'Consumer IoT', 'No universal default passwords; a way to report vulnerabilities; keep software updated'),
   ('NIST IR 8259', 'Manufacturer baseline', 'Device identification, configuration, data protection, access, update, state awareness'),
   ('IEC 62443', 'Industrial control systems', 'Security levels; zones joined by controlled conduits'),
   ('ISO/IEC 27400', 'IoT security and privacy guidelines', 'Risks, principles and controls')])}
  <p class="small">Standards are voluntary unless a regulation or contract requires them.</p>

  <h3>Part 6: trust</h3>
  <p class="small">Trust needs consistent performance, protection against breaches, and open communication about data use. It is built from <b>verifiable evidence, not assumed</b>.</p>
  {d_chain}
  <p class="small"><b>Remote attestation:</b> the device sends signed measurements of its software state, so a verifier learns that approved firmware is running. Compromised or outdated devices are refused.</p>
  {table(['Trust model', 'How trust is decided', 'Limitation'], [
   ('Certificate-based (PKI)', 'A certificate authority vouches for the device', 'Heavy for small devices; a compromised authority breaks trust'),
   ('Reputation-based', 'Past behaviour and reports from other nodes', 'Slow to build; colluding nodes can lie'),
   ('Hardware-based', 'The device proves its software state (attestation)', 'Secure hardware adds cost'),
   ('Decentralised ledger', 'Identities and events in a shared tamper-evident ledger', 'Storage, latency and energy costs')])}
  {table(['Level', 'Question', 'Evidence', 'Failure example'], [
   ('Device', 'Does it run the intended firmware?', 'Secure boot, attestation, signed updates', 'A camera infected by a botnet'),
   ('Data', 'Is the reading genuine and accurate?', 'Signatures, sensor fusion, anomaly detection', 'Falsified traffic counts'),
   ('Ecosystem', 'Can the platform and vendor be relied on?', 'Certification, audits, update support', 'Vendor ends support while devices are in use')])}
  <p class="small"><b>Zero trust:</b> no device is trusted because of its network location; every device and request is verified and given least privilege.</p>

  <h3>Part 7: privacy</h3>
  {table(['Threat', 'Meaning', 'IoT example'], [
   ('Identification', 'Linking data to a named person', 'A meter record tied to a home address'),
   ('Inference', 'Deriving sensitive facts from harmless-looking data', 'Load patterns show when people are home or asleep'),
   ('Linkability', 'Combining data sets into a profile', 'Wearable, phone and car location merged'),
   ('Tracking', 'Following movement over time', 'The same Bluetooth identifier at several sites'),
   ('Secondary use', 'Using data for a purpose never agreed', 'Health data passed to an insurer')])}
  <p class="small">Removing names is not enough: patterns can re-identify a person.</p>
  {table(['Principle', 'Technique', 'IoT example'], [
   ('Consent and transparency', 'Granular settings, privacy dashboard', 'A wearable lets you switch off location sharing'),
   ('Data minimisation', 'Edge processing, sampling, aggregation', 'A camera sends occupancy counts, not video'),
   ('Purpose limitation', 'Access control, data tagged by purpose', 'Billing data is not released to marketing'),
   ('Storage limitation', 'Retention rules, automatic deletion', 'Raw readings deleted after 30 days, hourly averages kept'),
   ('Security of processing', 'Encryption, authentication, patching', 'Encrypted storage and TLS to the cloud'),
   ('Accountability', 'Logs, audits, a data protection officer', 'An access log for each query')])}
  <div class="two"><div><h4>GDPR (Article 5)</h4><p>Lawfulness, fairness and transparency; purpose limitation; data minimisation; accuracy; storage limitation; integrity and confidentiality; accountability.</p></div>
  <div><h4>Malaysia PDPA 2010: seven principles</h4><p>General, Notice and Choice, Disclosure, Security, Retention, Data Integrity, Access.</p></div></div>
  {table(['PDPA 2024 amendment, in force', 'Change'], [
   ('1 April 2025', 'The security principle applies directly to data processors, with higher penalties; revised rules for transfers outside Malaysia'),
   ('1 June 2025', 'Mandatory data protection officer; mandatory breach notification to the Commissioner; right to data portability')])}
  <p class="small">It came into force in three phases during 2025, starting on 1 January. For IoT, a cloud platform that stores device data is often a processor and now has direct security duties. The slide says to check the Act and the Commissioner&rsquo;s guidelines for scope and exemptions.</p>
  <p class="small"><b>Privacy by design, seven principles:</b> (1) proactive, not reactive; (2) privacy as the default; (3) embedded into design; (4) full functionality, not a trade-off; (5) end-to-end security across the lifecycle; (6) visibility and transparency; (7) respect for user privacy. Example: a smart speaker that ships with history off, detects the wake word on the device and deletes audio by default.</p>
  {table(['Technique', 'How it works', 'IoT example'], [
   ('Data minimisation', 'Collect, keep and share only what is needed', 'Send a count, not the image'),
   ('Pseudonymisation', 'Replace identifiers with codes; key stored separately', 'Meter ID becomes a random token'),
   ('Anonymisation', 'Remove identifying information irreversibly', 'Statistics with no record of any person'),
   ('k-anonymity', 'Each record matches at least k-1 others on identifying attributes', 'Report by district, not address'),
   ('Differential privacy', 'Add calibrated noise to published results', 'City-wide energy statistics'),
   ('Federated learning', 'Train on devices, share only model updates', 'Wearables that never upload raw data')])}
  <p class="small"><b>Trap:</b> pseudonymised data is still personal data, because the key can restore identity.</p>
  <h4>Older deck: more real cases</h4>
  <p class="small">These come from the 2024/25 deck, not this year&rsquo;s, and may not be examinable. <b>Verkada:</b> admin credentials found online opened over 150,000 cameras. <b>Ring:</b> weak, recycled and default credentials exposed live feeds. <b>SILEX:</b> malware deleted device firmware. <b>ChargePoint:</b> flaws let attackers set an EV charger&rsquo;s maximum current.</p>
'''
    D['terms'][8] = terms([
     ('Authenticity / non-repudiation', 'The sender is who it claims to be / a party cannot deny an action.'),
     ('Replay attack', 'Sending a captured valid message again.'),
     ('Man-in-the-middle', 'Relaying and altering messages between two parties who think they talk directly.'),
     ('RBAC / ABAC', 'Access by role / by attributes such as location and time.'),
     ('PKI', 'Public key infrastructure: authorities sign certificates that bind keys to identities.'),
     ('Mutual authentication', 'Both sides prove who they are.'),
     ('MAC', 'Message authentication code: integrity and authenticity using a shared key.'),
     ('Digital signature', 'Made with a private key, checked with the public key; adds non-repudiation.'),
     ('TLS / DTLS', 'Secures TCP connections / secures UDP datagrams.'),
     ('OSCORE', 'Object security for CoAP that survives proxies (RFC 8613).'),
     ('Secure element', 'A protected chip that stores keys (my gloss: the slide names it as key storage).'),
     ('Remote attestation', 'A device sends signed measurements to prove what software it runs.'),
     ('Segmentation', 'Putting IoT devices on a separate network.'),
     ('Zero trust', 'Verify every device and request, wherever it is on the network.'),
     ('Pseudonymisation', 'Replacing identifiers with codes; reversible with the key.'),
     ('Federated learning', 'Training on devices and sharing only model updates.'),
    ])
    D['boss'][8] = '<p class="small">The first seven are the deck&rsquo;s own review questions. The slides print no answers, so these are built from the deck&rsquo;s content.</p>' + ''.join([
     qa('Differentiate security, trust and privacy, with an IoT example of a failure of each.',
      '<p>Security: is the system protected from attack? Failure: a botnet takes over cameras. Trust: can it be relied on to behave as expected? Failure: falsified sensor data accepted as genuine. Privacy: is personal data used appropriately? Failure: smart meter data shows when a home is empty. Security supplies evidence for trust, but a secure system can still violate privacy by collecting too much.</p>', 1),
     qa('Analyse how limited CPU, battery and bandwidth affect the choice of security mechanisms for a battery-powered sensor.',
      '<p>CPU: heavy cryptography is slow or impossible, so use AES (often in hardware), a lightweight cipher such as Ascon, and ECC rather than RSA (256-bit ECC is comparable to 3072-bit RSA). Battery: security work costs energy and attacks can drain it, so use efficient protocols, sleep schedules and rate limiting. Bandwidth: long handshakes and large certificates are costly, so use session resumption and compact messages. A gateway can enforce what the sensor cannot.</p>', 2),
     qa('Compare symmetric and asymmetric encryption in terms of speed, key distribution and use in TLS.',
      '<p>Symmetric (AES): fast and low energy, but the shared secret must be distributed securely. Asymmetric (RSA, ECC): slower and costs more energy, but the public key can be published. TLS uses asymmetric cryptography to authenticate the parties and agree a session key, then symmetric encryption for the data.</p>', 3),
     qa('Differentiate a hash, a MAC and a digital signature, with an IoT example of each.',
      '<p>Hash: no key; detects change, but anyone can recompute it. Example: checking a downloaded firmware file for corruption. MAC: shared secret key; integrity and authenticity between two parties. Example: sensor messages to a gateway. Digital signature: private key signs, public key verifies; adds non-repudiation. Example: a signed firmware update.</p>', 4),
     qa('Examine the weaknesses exploited by Mirai and WannaCry and the measures that would have prevented them.',
      '<p><b>Mirai (deck):</b> open Telnet and unchanged default passwords, with no software vulnerability exploited. Prevention: unique credentials per device, disable Telnet and unused services, keep management off the Internet, provide an update path.</p><p><b>WannaCry (not in this deck, so this part is my own knowledge):</b> ransomware from May 2017 that spread between Windows computers through a flaw in the SMB file-sharing service. Microsoft had already released a patch in March 2017. Prevention: patch promptly, disable old SMB, segment the network, keep offline backups. Check your lecture notes for how much detail is expected.</p><p><b>Contrast:</b> Mirai was a credentials failure; WannaCry was a patching failure.</p>', 5),
     qa('A threat has likelihood 4 and impact 3. Calculate its risk score and classify it using the bands shown.',
      '<p>Risk = 4 x 3 = <b>12</b>. The bands are 1 to 6 low, 7 to 12 medium, 13 to 25 high, so it is <b>medium</b>, at the very top of the band.</p>', 6),
     qa('Analyse how smart meter data can reveal private behaviour without names, and how this risk can be reduced.',
      '<p>This is inference: load patterns show when occupants are home, away or asleep. Removing names is not enough, because patterns or a home address can re-identify people. Reduce it with aggregation (hourly averages, or process at the edge), retention limits (delete raw readings after 30 days), pseudonymised meter IDs with the key kept apart, purpose limits (billing only), encryption and access logs, and differential privacy for published statistics.</p>', 7),
     qa('An MQTT system uses TLS on port 8883 everywhere. Is it end-to-end encrypted?',
      '<p>No. TLS protects each hop and ends at the broker, which sees the payload. End-to-end protection needs payload encryption (such as AES-GCM with keys shared by publisher and subscriber) or object security. The cost is key management, and the broker cannot filter on content.</p>', 8),
     qa('List the five links in the chain of trust. What happens if the bootloader is unsigned?',
      '<p>Hardware root of trust, secure boot, device identity, remote attestation, platform authorisation. If one link fails, such as an unsigned bootloader, nothing above it can be trusted.</p>', 9),
    ])

    D['psn'][7] = psn('Data piles up in the cloud, but it is noisy, incomplete, arrives fast and comes in many shapes.',
                      'Clean it with four quality fixes, store it in a database that fits the query, then analyse it to describe, explain, predict and act.',
                      'The data now drives real decisions and describes real people. Who else can read it, fake it or misuse it?')
    D['psn'][8] = psn('Data and devices now drive real decisions and describe real people, and attackers want both.',
                      'Security goals with matching controls, trust built from evidence, and privacy designed in from the start.',
                      'This completes the lectures; the project joins all eight topics into a working system.')
    D['weeks'] += [(7, 'Data and analytics', 'Data quality, databases, the analytics pipeline and machine learning.'),
                   (8, 'Security, trust and privacy', 'Attacks and defences, cryptography, Mirai, trust models, and PDPA.')]
    # new cards go after the existing ones, so "I know this" marks saved in the browser stay on the right card
    D['late_cards'] = [
     ('Four forms of IoT data', 'Structured, semi-structured (JSON), unstructured, time-series.'),
     ('CAP theorem', 'With a network partition, choose consistency (interlock, billing) or availability (dashboard).'),
     ('Five NoSQL types', 'Key-value (Redis), document (MongoDB), column-family (Cassandra), graph (Neo4j), time-series (InfluxDB).'),
     ('Downsampling example', '1000 sensors at 1 s: 86.4 million a day; one-minute averages: 1.44 million; 60 times fewer.'),
     ('Four types of analytics', 'Descriptive (what), diagnostic (why), predictive (what next), prescriptive (what to do).'),
     ('Batch vs stream', 'Minutes to hours on stored data / milliseconds to seconds on arriving events.'),
     ('Splitting a time series', 'Training, validation, test in time order. Never shuffle.'),
     ('Security, trust, privacy', 'Protected from attack? / Reliable as expected? / Personal data used appropriately?'),
     ('Five security goals', 'Confidentiality, integrity, availability, authenticity, non-repudiation.'),
     ('Hash vs MAC vs signature', 'No key, accidental only / shared key, two parties / private key, non-repudiation.'),
     ('Symmetric vs asymmetric', 'AES: fast, hard to share the key / RSA, ECC: slow, easy to share. TLS uses both.'),
     ('Secure ports', 'HTTPS 443, MQTT over TLS 8883, CoAPS 5684 (DTLS on UDP).'),
     ('Is TLS end-to-end over a broker?', 'No. The broker sees the payload. Use payload encryption or OSCORE.'),
     ('Risk score', 'Likelihood x impact. 1 to 6 low, 7 to 12 medium, 13 to 25 high.'),
     ('Chain of trust', 'Root of trust, secure boot, identity, attestation, authorisation.'),
     ('PDPA seven principles', 'General, Notice and Choice, Disclosure, Security, Retention, Data Integrity, Access.'),
     ('Pseudonymised vs anonymised', 'Reversible with a key, still personal data / irreversible.'),
    ]
    return D
