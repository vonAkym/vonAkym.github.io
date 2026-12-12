"""Engagement content for the CST435 page: quick checks, "You're the engineer" scenarios and mock tests,
one set per topic. The markup comes from engage_lib.py (shared with CMT322).

Every quiz and mock answer comes from the lecture material already on the page. The scenarios are my own
practice stories built on those facts, and the page says so."""
import engage_lib as L

KEY = 'storymode-cst435-v1'

# topic -> list of (question, [options], index of the right option, why)
QUIZ = {
    1: [('Doubling the cores while halving the clock gives the same performance at about what power?', ['The same power', 'Half the power', 'A quarter of the power', 'Double the power'], 2,
         'About a quarter: that is the slides\' case for multi-core.'),
        ('Efficiency is ...', ['T(1) / T(p)', 'speedup divided by p', 'p × T(p)', 'computation time / communication time'], 1,
         'E = S / p. T(1)/T(p) is speedup, p × T(p) is cost.'),
        ('Weak scalability means ...', ['fixed input, more processors', 'input grows with the processors', 'fewer processors, same input', 'only one processor'], 1,
         'Weak: n grows with p (n = 1024 × p on the slides). Strong: n stays fixed.')],
    2: [('Which is NOT one of the five cloud characteristics?', ['On-demand self-service', 'Resource pooling', 'Vendor lock-in', 'Measured service'], 2,
         'Vendor lock-in is a consumer challenge. The five: on-demand self-service, broad network access, resource pooling, rapid elasticity, measured service.'),
        ('Amazon EC2 is an example of ...', ['SaaS', 'PaaS', 'IaaS', 'a community cloud'], 2,
         'IaaS: you rent virtual servers, storage and network.'),
        ('A cloud shared by organisations with a common vision is a ...', ['public cloud', 'private cloud', 'community cloud', 'hybrid cloud'], 2,
         'Community cloud. Hybrid is any two or more models combined.')],
    3: [('Which Flynn class is not commercially available?', ['SISD', 'SIMD', 'MISD', 'MIMD'], 2,
         'MISD. GPUs are SIMD, multi-core chips and clusters are MIMD.'),
        ('Why does invalidation usually beat update for cache coherence?', ['It is simpler to build', 'It signals once instead of broadcasting every write', 'It needs no bus', 'It skips the cache'], 1,
         'After several writes, invalidate signals once; update must send every new value, so more bus traffic.'),
        ('The TLB caches ...', ['instructions', 'page-table entries', 'whole pages', 'L3 lines'], 1,
         'The translation lookaside buffer keeps recent virtual-to-physical translations.')],
    4: [('Fence painting: 30 min prep, 300 pickets at 1 min, 30 min cleanup. Max speedup with infinite painters?', ['5.7', '6', '10', 'Unlimited'], 1,
         '360 / 60 = 6. The 60 serial minutes cap it: Amdahl\'s law.'),
        ('Gustafson\'s law assumes the problem size ...', ['stays fixed', 'grows with the processors', 'shrinks with the processors', 'is always 1'], 1,
         'Gustafson scales the problem up; Amdahl keeps it constant.'),
        ('Splitting exam grading so each grader marks all questions in their own pile of exams is ...', ['task parallelism', 'data parallelism', 'pipelining', 'multicast'], 1,
         'Each grader does the same work on different data. Grading by question would be task parallelism.')],
    5: [('MPI has 129 calls. How many are enough for a complete program?', ['2', '4', '6', '12'], 2,
         'Six: MPI_INIT, MPI_FINALIZE, MPI_COMM_SIZE, MPI_COMM_RANK, MPI_SEND, MPI_RECV.'),
        ('RMI differs from RPC because it ...', ['uses no stubs', 'invokes methods on remote objects', 'cannot fail', 'is only asynchronous'], 1,
         'RPC calls functions; RMI calls methods on objects with unique references.'),
        ('gRPC carries protocol buffers over ...', ['UDP', 'SMTP', 'HTTP/2', 'FTP'], 2,
         'Protocol buffers over HTTP/2, open-sourced by Google in 2015.')],
    6: [('A thread is the unit of ...', ['allocation', 'execution', 'storage', 'security'], 1,
         'Thread: unit of execution (PC, SP, registers). Process: unit of allocation.'),
        ('What do all threads of a process share?', ['Their stacks', 'Their registers', 'The code and data segments', 'Nothing'], 2,
         'Code and data segments are shared; each thread has its own stack.'),
        ('Two threads are in progress at once, taking turns on one core. That is ...', ['parallelism', 'concurrency', 'deadlock', 'a barrier'], 1,
         'Concurrency. Parallelism means executing at the same instant, which needs multiple cores.'),
        ('Robin Hood and Little John on the log bridge illustrate ...', ['deadlock', 'livelock', 'a barrier', 'mutual exclusion'], 1,
         'Livelock: they keep reacting to each other without progress. The traffic jam is deadlock.')],
    7: [('Which call waits for a thread to finish?', ['pthread_create', 'pthread_join', 'pthread_mutex_lock', 'sem_post'], 1,
         'pthread_join, called once per thread.'),
        ('Why does busy-waiting degrade badly with 64 threads on 8 cores?', ['Mutexes are disabled', 'Spinning threads waste slices while the next-in-turn thread is suspended', 'Memory runs out', 'The compiler removes the loop'], 1,
         'Busy-wait forces rank order. If the right thread is not scheduled, the rest just spin. 3.56 s vs 0.38 s for the mutex.'),
        ('Which is true of a semaphore but not a mutex?', ['It locks a critical section', 'It can start at any non-negative value and has no owner', 'It is part of pthread.h', 'Only one thread can use it'], 1,
         'Semaphores (semaphore.h) can be initialised to any non-negative value and any thread can post them.')],
    8: [('Ranks in a communicator of N processes run from ...', ['1 to N', '0 to N−1', '0 to N', 'any unique numbers'], 1,
         'Contiguous from 0 to N−1.'),
        ('A blocking MPI_Send returns when ...', ['the receiver has the data', 'the send buffer is safe to reuse', 'all processes reach a barrier', 'immediately'], 1,
         'Safe to reuse, which does not mean received: the data may sit in a system buffer.'),
        ('MPI_Allreduce is equivalent to ...', ['Reduce + Scatter', 'Reduce + Bcast', 'Gather + Scatter', 'Bcast + Barrier'], 1,
         'Reduce, then broadcast the result to all. Reduce_scatter is Reduce + Scatter.')],
    9: [('In the CUDA execution model, a thread block runs on ...', ['an SP', 'an SM', 'the host', 'global memory'], 1,
         'Thread to SP, block to SM (streaming multiprocessor), grid to the device.'),
        ('Which GPU memory is on-chip and shared by all threads in a block?', ['Global', 'Local', 'Shared', 'Texture'], 2,
         'Shared memory: on-chip, read/write, block scope and lifetime.'),
        ('What is step 1 of the CUDA processing flow?', ['Launch the kernel', 'Copy data from main memory to GPU memory', 'Free device memory', 'Copy results back'], 1,
         'Copy in, launch, run in parallel, copy back.')],
    10: [('What happens at the end of an OpenMP parallel region?', ['A new process starts', 'The team joins and only the master continues', 'Threads keep running forever', 'The program exits'], 1,
          'Join: team threads synchronise and terminate, leaving the master thread.'),
         ('A variable declared before the parallel directive is, by default ...', ['private', 'shared', 'firstprivate', 'undefined'], 1,
          'Shared before the directive; private inside the block.'),
         ('Which schedule hands out chunks that get smaller each time?', ['static', 'dynamic', 'guided', 'auto'], 2,
          'Guided: first block ∝ iterations / threads, later ∝ remaining / threads.'),
         ('Fastest way to protect a single assignment like count++?', ['A lock', 'critical', 'atomic', 'barrier'], 2,
          'atomic is potentially the fastest, but only for one assignment.')],
    11: [('A bare-metal hypervisor is ...', ['installed on top of Windows', 'installed directly on the hardware', 'an emulator', 'a Docker image'], 1,
          'Bare metal, e.g. VMware ESXi with a 32 MB footprint.'),
         ('A Docker container is ...', ['a persisted snapshot', 'a runnable instance of an image', 'a guest OS', 'a Kubernetes node'], 1,
          'The image is the snapshot; the container is a running instance of it.'),
         ('In Kubernetes, what gives a stable, load-balanced endpoint for a set of pods?', ['A Namespace', 'A Label', 'A Service', 'Helm'], 2,
          'A Service. Pod IPs are ephemeral.')],
}

# topic -> (setup, [(prompt, [(choice, is_best, feedback)])], ending)
SCEN = {
    1: ('Your lab must sum 1024 numbers fast. You can split the work across 2, 4 or 8 PEs; each send costs 3 time units.',
        [('With 8 PEs the run takes 148 units (serial 1023). What is the efficiency?', [
            ('About 98.75%', False, 'That is the 2-PE figure.'),
            ('About 86%', True, '1023 / 148 ≈ 6.91 speedup, divided by 8 ≈ 86%.'),
            ('Exactly 100%', False, 'Communication costs time, so efficiency falls below 100%.')]),
         ('Your boss asks why efficiency keeps dropping as PEs are added.', [
            ('Communication grows, so the computation-to-communication ratio falls', True, 'Right: more distribution steps, each costing sends.'),
            ('The processors get slower', False, 'The processors are the same; the overhead grows.')])],
        'You can judge a parallel run. Next problem: buying all these processors is expensive (Topic 2).'),
    2: ('A start-up has a busy weekend sale and a quiet week. They are deciding how to host their shop.',
        [('Buying servers for the peak would leave them mostly ...', [
            ('idle', True, 'Data centres built for peak sit mostly unused; Amazon\'s ran at about 10%.'),
            ('overloaded', False, 'Only at the peak. The rest of the week they would be idle.')]),
         ('They want to upload their own code without managing servers. Which model?', [
            ('IaaS', False, 'IaaS gives raw virtual machines that they would still manage.'),
            ('PaaS', True, 'PaaS, such as Google App Engine or Azure.'),
            ('SaaS', False, 'SaaS is a finished application; they want to run their own code.')])],
        'They rent instead of buying. Next problem: whatever they rent, speed depends on the hardware (Topic 3).'),
    3: ('Two cores both cached x = 15213. Core 1 writes x = 21660.',
        [('Core 2 reads x from its own cache. What does it get?', [
            ('21660', False, 'Not without a coherence protocol; its cache still holds the old value.'),
            ('15213, the stale value', True, 'That is the cache coherence problem.')]),
         ('Which fix do the slides recommend?', [
            ('Update every cache on every write', False, 'Possible, but it broadcasts every write and creates more bus traffic.'),
            ('Invalidate with snooping', True, 'Core 2\'s copy is marked invalid and it refetches. Less bus traffic.')])],
        'Your caches agree. Next problem: hardware cannot parallelise your program for you (Topic 4).'),
    4: ('Your program is 67% serial (α = 0.67) and you have 10 processors.',
        [('With a fixed problem size, what speedup do you expect?', [
            ('About 1.42 (Amdahl)', True, 'S = 1 / (0.67 + 0.33 / 10) ≈ 1.42.'),
            ('About 3.97', False, 'That is Gustafson\'s answer, which assumes the problem grows.')]),
         ('You enlarge the problem to keep all 10 busy. Which law applies now?', [
            ('Amdahl', False, 'Amdahl keeps the problem size constant.'),
            ('Gustafson-Barsis', True, 'S = P + (1 − P)α ≈ 3.97: the serial share shrinks as the problem grows.')])],
        'You know your limits. Next problem: separate processes must exchange messages (Topic 5).'),
    5: ('You design the back end of a ride app: a phone calls the server, and drivers need trip alerts.',
        [('The phone app calls a method on a remote fare-calculator object. Which model?', [
            ('RMI', True, 'Methods on remote objects, through proxies and skeletons.'),
            ('Message queue', False, 'Queues decouple sender and receiver in time; this is a direct call.')]),
         ('Drivers should get only the alerts for areas they chose.', [
            ('Publish-subscribe', True, 'Subscribers register interest; the event service delivers matching events.'),
            ('Broadcast to all machines', False, 'Everyone would get every alert.')])],
        'Your services talk. Next problem: inside one machine, messages are overkill; threads can share memory (Topic 6).'),
    6: ('You are building a photo app that applies one filter to 10,000 photos on a 4-core laptop.',
        [('How do you split the work?', [
            ('Data decomposition: each thread filters its own share of the photos', True, 'Independent elements and the same work: like graders with one answer key.'),
            ('Task decomposition: one thread per filter step', False, 'Possible, but here there is one filter and many independent photos.')]),
         ('All threads add to one shared "photos done" counter. What is the risk?', [
            ('None: threads are always safe', False, 'Threads share data, so unsynchronised writes race.'),
            ('A race condition: guard the counter with mutual exclusion', True, 'The counter is a critical region; one thread at a time.')])],
        'The design is sound. Next problem: you need real code for those locks (Topic 7).'),
    7: ('Your Pthreads π program gives a different wrong answer every run on 2 threads.',
        [('What is the first fix?', [
            ('Add more threads', False, 'More threads means more collisions on the shared sum.'),
            ('Protect sum with a mutex, ideally once per thread after a private my_sum', True, 'The slides\' best version: one critical section per thread.')]),
         ('Thread i must not read a message until thread i−1 has written it.', [
            ('Use a mutex', False, 'A mutex gives exclusion, not order.'),
            ('Use a semaphore: wait in thread i, post in thread i−1', True, 'Producer-consumer synchronization.')])],
        'Correct and in order. Next problem: Pthreads stops at the edge of one machine (Topic 8).'),
    8: ('A weather model runs on 16 cluster nodes with MPI. Rank 0 loads the grid.',
        [('Each rank should get its own slice of the grid.', [
            ('MPI_Bcast', False, 'Broadcast gives everyone the same whole message.'),
            ('MPI_Scatter', True, 'Distinct pieces from the root to each task.')]),
         ('Ranks want to compute while their boundary data is in flight.', [
            ('Non-blocking MPI_Isend / MPI_Irecv, then wait before touching the buffers', True, 'Non-blocking calls overlap computation with communication.'),
            ('Blocking MPI_Send / MPI_Recv', False, 'Blocking calls wait, so no overlap.')])],
        'Your cluster talks efficiently. Next problem: each node has only tens of CPU cores (Topic 9).'),
    9: ('You must brighten every pixel of 4K video frames in real time.',
        [('CPU or GPU?', [
            ('CPU: fewer but stronger cores', False, 'The same small operation on millions of pixels is data parallelism, which suits GPU cores.'),
            ('GPU: thousands of threads, one per pixel', True, 'SIMD-style data parallelism; GPUs need thousands of threads for full efficiency.')]),
         ('Threads in a block share a small lookup table. Where do you keep it?', [
            ('Shared memory', True, 'On-chip, visible to the whole block.'),
            ('Local memory', False, 'Local memory is off-chip and private to one thread.')])],
        'Frames fly. Next problem: CUDA means rewriting code; can you parallelise existing CPU code more easily? (Topic 10).'),
    10: ('A colleague hands you a serial C program with one slow loop: <code>for (i = 0; i &lt; n; i++) total += f(i);</code>',
         [('How do you parallelise it with the least change?', [
             ('Rewrite it with Pthreads', False, 'Works, but you would write and manage threads by hand.'),
             ('Add #pragma omp parallel for reduction(+: total)', True, 'Incremental parallelization; the reduction removes the race on total.')]),
          ('f(i) gets slower as i grows. Which schedule?', [
             ('Default static (one big block per thread)', False, 'The last thread would get all the expensive iterations.'),
             ('Static with small chunks, or dynamic / guided', True, 'Cost rising linearly: the slides suggest static with small chunks.')])],
         'One pragma, real speedup. Next problem: who owns and shares the machines all this runs on? (Topic 11).'),
    11: ('Your team ships a Flask web app that must survive traffic spikes.',
         [('How do you package it so it runs the same on a laptop and in the cloud?', [
             ('A Docker image built from a Dockerfile', True, 'Same container everywhere: dev, test, prod.'),
             ('Install Python by hand on every server', False, 'Exactly the problem containers remove.')]),
          ('Traffic spikes: you need several copies behind one address.', [
             ('A Deployment with replicas, plus a LoadBalancer Service', True, 'The Deployment manages pods; the Service gives a stable, load-balanced endpoint.'),
             ('One pod and its IP', False, 'Pod IPs are ephemeral and one pod cannot scale.')])],
         'Your app runs at scale on rented, virtualised machines: the cloud of Topic 2, built from the parallel hardware of Topic 1.'),
}

# topic -> list of (question, [options], index of the right option, why). Answers stay hidden until Submit.
MOCK = {
    1: [('Moore\'s law (as the slides state it) says transistor density doubles roughly every ...', ['6 months', '12 months', '18 months', '5 years'], 2, '18 months.'),
        ('Hyper-Threading means ...', ['two cores on one die', 'two threads executing at once on one core', 'one thread on two cores', 'a faster clock'], 1, 'Two threads on one core; the OS sees two logical processors.'),
        ('Which describes a distributed system rather than a parallel one?', ['Fine grain', 'Tightly coupled', 'Loosely coupled, sharing resources', 'One application faster'], 2, 'Distributed: coarse grain, loosely coupled, heterogeneous, resource sharing.'),
        ('Cost of a parallel run is ...', ['T(1) / T(p)', 'S / p', 'p × T(p)', 'T(p) / p'], 2, 'Cost = p × T(p).'),
        ('TOP500 ranks HPC systems by ...', ['power use', 'LINPACK performance', 'number of cores', 'price'], 1, 'LINPACK (dense A·x = b, GFlop/s). Green500 adds power efficiency.'),
        ('Modern HPC is hybrid: MPI between nodes, OpenMP inside a node and ...', ['RPC for GPUs', 'CUDA on GPU accelerators', 'Java threads', 'SQL'], 1, 'GPUs with CUDA as accelerators.')],
    2: [('Who first suggested computation may someday be a public utility?', ['Douglas Parkhill', 'John McCarthy', 'Nicholas Carr', 'Jeff Bezos'], 1, 'John McCarthy in the 1960s; Parkhill wrote the 1966 book.'),
        ('Amazon launched AWS in ...', ['1999', '2003', '2006', '2010'], 2, '2006, selling spare data-centre capacity.'),
        ('"CapEx becomes OpEx" means ...', ['you buy more hardware', 'upfront capital spending becomes pay-as-you-go spending', 'costs always fall', 'the provider pays'], 1, 'And long-run operating cost can end up higher.'),
        ('Salesforce Sales Cloud is ...', ['IaaS', 'PaaS', 'SaaS', 'a private cloud'], 2, 'A finished application: SaaS.'),
        ('Which is a challenge for providers rather than consumers?', ['Vendor lock-in', 'Network latency', 'SLA compliance', 'Control of data'], 2, 'Providers: SLA compliance, licensing model, proprietary APIs.'),
        ('Multi-tenancy means ...', ['one user per server', 'many users share the same resources and costs', 'many clouds per user', 'data in many countries'], 1, 'Raises utilisation from the typical 10 to 20%.')],
    3: [('Accessing a nearby location next is ...', ['temporal locality', 'spatial locality', 'a cache miss', 'write-back'], 1, 'Spatial. The same location again soon is temporal.'),
        ('Write-back caches ...', ['update memory on every write', 'mark lines dirty and write on replacement', 'never write to memory', 'skip the cache'], 1, 'Write-through updates on every write.'),
        ('1000 additions on a 7-stage pipeline (1 ns per stage) take about ...', ['7000 ns', '1006 ns', '1000 ns', '143 ns'], 1, '7 ns to fill, then one result per ns: about 1006 ns.'),
        ('NUMA means ...', ['equal memory access time', 'unequal memory access time', 'no shared memory', 'no caches'], 1, 'Non-uniform: memory across the link is slower.'),
        ('A shared bus stops scaling well beyond about ...', ['8 processors', '64 processors', '1000 processors', 'it never stops'], 1, 'About 64, because of bus contention.'),
        ('The bisection width of a hypercube with p nodes is ...', ['1', 'p/2', 'p²/4', 'log p'], 1, 'p/2. Its diameter is log p.')],
    4: [('Amdahl\'s law: S = ...', ['P + (1 − P)α', '1 / (α + (1 − α)/P)', 'T(1)/T(p)', 'p × T(p)'], 1, 'Gustafson is P + (1 − P)α.'),
        ('With α = 0.67 on 10 processors, Gustafson gives about ...', ['1.42', '3.97', '6.7', '10'], 1, '10 + (1 − 10) × 0.67 ≈ 3.97.'),
        ('Fence painting with 10 painters takes 90 minutes. The efficiency is ...', ['4%', '40%', '85%', '100%'], 1, 'Speedup 360/90 = 4, divided by 10 = 40%.'),
        ('Coarse-grained parallelism has ...', ['easier load balancing', 'a high computation-to-communication ratio', 'more messages', 'no overhead'], 1, 'Fine grain balances load more easily.'),
        ('Work a parallel version does that the serial one never does is ...', ['idling', 'contention', 'excess computation', 'synchronization'], 2, 'One of the five sources of overhead.'),
        ('Which timer do you use in OpenMP?', ['MPI_Wtime', 'omp_get_wtime', 'clock_gettime only', 'gettimeofday only'], 1, 'MPI_Wtime in MPI, omp_get_wtime in OpenMP.')],
    5: [('In MPI, a communicator ...', ['is a network cable', 'groups processes and defines the context', 'is a data type', 'is a thread'], 1, 'MPI_COMM_WORLD holds all processes.'),
        ('The RR request-reply style means ...', ['request only', 'request and reply', 'request, reply, acknowledge', 'reply only'], 1, 'R, RR and RRA.'),
        ('In RPC, packing arguments into a message is ...', ['dispatching', 'marshalling', 'multicasting', 'polling'], 1, 'The server stub unmarshals them.'),
        ('A synchronous RPC client ...', ['carries on at once', 'blocks until the reply arrives', 'never gets a reply', 'uses a queue'], 1, 'Asynchronous RPC carries on.'),
        ('Which message-queue primitive never blocks?', ['Put', 'Get', 'Poll', 'Notify'], 2, 'Get blocks; Poll checks without blocking; Notify installs a handler.'),
        ('Group communication needs which orderings?', ['FIFO, causal or total', 'Only random', 'Alphabetical', 'None'], 0, 'FIFO, causal or total ordering, plus membership and failure detection.')],
    6: [('To the OS, a process plays which two roles?', ['Compiler and linker', 'Resource holder and execution unit', 'Client and server', 'Reader and writer'], 1, 'Resource holder and execution (thread) unit.'),
        ('Each thread gets its own ...', ['code segment', 'data segment', 'stack', 'process ID'], 2, 'Own stack (and PC, SP, registers); code and data are shared.'),
        ('Context switching between threads is light because ...', ['the OS is skipped', 'only the register state is saved', 'threads never switch', 'memory is copied'], 1, 'Processes must save the whole state.'),
        ('Masking one thread\'s communication wait with another thread\'s work is ...', ['load balancing', 'latency hiding', 'livelock', 'polling'], 1, 'Latency hiding.'),
        ('Setting one dinner table as fast as possible is threading for ...', ['throughput', 'turnaround', 'functionality', 'security'], 1, 'Turnaround: one task fastest. Banquet tables are throughput.'),
        ('Paint-by-numbers with one task per colour is ...', ['data decomposition', 'task decomposition', 'a barrier', 'a race'], 1, 'Task decomposition. Grading papers is data decomposition.'),
        ('Which is NOT a synchronization object on the slides?', ['Semaphore', 'Condition variable', 'Atomic', 'Stub'], 3, 'Stubs are RPC. Objects: lock, semaphore, critical section, event, condition variable, atomic.')],
    7: [('Pthreads is ...', ['a language', 'a C library API (POSIX standard)', 'a GPU platform', 'a cloud service'], 1, 'Linked with C programs, like MPI.'),
        ('The 4th argument of pthread_create is ...', ['the thread ID', 'attributes', 'the start function', 'a pointer to the function\'s argument'], 3, 'thread_p, attr_p, start_routine, arg_p.'),
        ('In Pthreads, global variables are ...', ['private to each thread', 'visible to all threads', 'illegal', 'copied per thread'], 1, 'Local variables are usually private to the thread.'),
        ('Busy-waiting can be unreliable because ...', ['mutexes break it', 'an optimising compiler may reorder the loop', 'it uses no CPU', 'it needs a GPU'], 1, '"Beware of optimizing compilers."'),
        ('A barrier built with busy-waiting and a mutex needs ...', ['no counter', 'one shared counter per barrier instance', 'a semaphore per thread', 'a GPU'], 1, 'Reusing one counter for several barriers causes problems.'),
        ('A condition variable is always associated with ...', ['a semaphore', 'a mutex', 'a barrier', 'a file'], 1, 'Suspend until signalled; always with a mutex.'),
        ('With 99.9% Member operations on 4 threads, the fastest list version was ...', ['one mutex for the list', 'one mutex per node', 'a read-write lock', 'busy-waiting'], 2, 'Read-write lock: 0.098 s vs 0.385 and 3.450.'),
        ('False sharing happens when ...', ['two threads share one variable', 'different variables sit in the same cache line', 'a thread reads uninitialised memory', 'semaphores are mixed'], 1, 'The cache controller invalidates the whole line.')],
    8: [('MPI\'s goals include ...', ['practical, portable, efficient, flexible', 'graphical, simple', 'secure, encrypted', 'automatic parallelisation'], 0, 'Practical, portable, efficient, flexible.'),
        ('Which call returns the number of processes in a communicator?', ['MPI_Comm_rank', 'MPI_Comm_size', 'MPI_Wtick', 'MPI_Init'], 1, 'MPI_Comm_rank returns the caller\'s rank.'),
        ('Which call creates a communicator for a new group?', ['MPI_Group_incl', 'MPI_Comm_create', 'MPI_Comm_group', 'MPI_Comm_free'], 1, 'Group_incl forms the subset; Comm_create makes its communicator.'),
        ('MPI_Wtick returns ...', ['the wall clock time', 'the resolution of MPI_Wtime', 'the rank', 'the processor name'], 1, 'Resolution in seconds.'),
        ('MPI_Irecv takes which final argument?', ['status', 'request', 'root', 'op'], 1, 'Non-blocking calls return a request; MPI_Recv takes status.'),
        ('Does MPI guarantee fairness between competing senders?', ['Yes, always', 'No, the programmer must prevent starvation', 'Only with MPI_Barrier', 'Only for rank 0'], 1, 'Order is guaranteed; fairness is not.'),
        ('Each task sends a distinct message to every other task, in rank order. Which routine?', ['MPI_Allgather', 'MPI_Alltoall', 'MPI_Bcast', 'MPI_Reduce'], 1, 'Alltoall: every task performs a scatter.'),
        ('Collective computation (reduction) means ...', ['one member collects data and applies an operation', 'everyone waits', 'data is copied unchanged', 'messages are encrypted'], 0, 'min, max, add, multiply...')],
    9: [('The world\'s first GPU was ...', ['Intel 8088', 'IBM POWER4', 'Nvidia GeForce 256 (1999)', 'GeForce 8 (2006)'], 2, 'GeForce 256 in 1999. POWER4 was the first multicore CPU.'),
        ('GPGPU stands for ...', ['General Purpose computation on GPUs', 'Graphics Pipeline GPU', 'Global Parallel GPU', 'GPU for Gaming'], 0, 'Since about 2006, with CUDA.'),
        ('In Flynn\'s taxonomy, GPUs are a form of ...', ['SISD', 'SIMD', 'MISD', 'MIMD'], 1, 'One of three SIMD variations.'),
        ('Tesla 20-series on the slide: cores and performance?', ['448, 1.03 TFLOPs', '2560, 2.7 TFLOPs', '1536, 345 GFLOPs', '16, 40 GFLOPs'], 0, 'ATI Radeon: 1,536 cores, 2.7 TFLOPs.'),
        ('Which memory is cached and read-only for all threads and the host?', ['Register', 'Shared', 'Constant', 'Local'], 2, 'Constant and texture: off-chip, cached, read-only.'),
        ('Which approach is a high-level directive standard similar to OpenMP?', ['CUDA', 'OpenCL', 'OpenACC', 'MPI'], 2, 'OpenACC annotates C, C++ and Fortran with directives.'),
        ('GPU threads compared with CPU threads are ...', ['heavy, few needed', 'extremely lightweight, thousands needed', 'the same', 'not real threads'], 1, 'Very little creation overhead; thousands for full efficiency.'),
        ('In the GPU_increment kernel, which value picks each thread\'s element?', ['blockDim.y', 'threadIdx.x', 'gridDim.x', 'N'], 1, 'int index = threadIdx.x;')],
    10: [('OpenMP\'s three components are ...', ['directives, runtime routines, environment variables', 'send, receive, barrier', 'host, device, kernel', 'images, containers, pods'], 0, '44 directives, 35 routines, 13 environment variables.'),
         ('Which is an OpenMP goal?', ['All-or-nothing parallelisation', 'Lean and mean: a few directives', 'Distributed memory only', 'Automatic parallelisation'], 1, 'Standardization, lean and mean, ease of use, portability.'),
         ('firstprivate(x) means ...', ['x is shared', 'each thread gets a private x initialised with its value before the region', 'x keeps its last value after the region', 'x is a reduction variable'], 1, 'lastprivate copies the final value out.'),
         ('Reduction list variables must be ...', ['arrays', 'structures', 'named scalar variables', 'pointers only'], 2, 'No arrays or structures; shared in the enclosing context.'),
         ('Which loop form is NOT allowed in a reduction statement?', ['x = x op expr', 'x++', 'x = expr - x', 'x binop= expr'], 2, 'x = expr op x is allowed except for subtraction.'),
         ('Why are two <code>for</code> directives faster than two <code>parallel for</code> directives in odd-even sort?', ['They skip iterations', 'for divides work among the existing team instead of forking a new one', 'They use the GPU', 'They are not faster'], 1, '0.239 s vs 0.305 s on 4 threads.'),
         ('schedule(runtime) reads its choice from ...', ['OMP_NUM_THREADS', 'OMP_SCHEDULE', 'the compiler', 'a chunk size argument'], 1, 'A chunk size with runtime is illegal.'),
         ('Nesting mutual-exclusion constructs can lead to ...', ['faster code', 'deadlock', 'false sharing', 'nothing'], 1, 'No fairness may cause starvation; mixing kinds gives wrong results.')],
    11: [('Virtualization is ...', ['running many OSes on one physical system sharing its hardware', 'splitting one OS across machines', 'emulating the internet', 'a GPU feature'], 0, 'One computer hosting the appearance of many.'),
         ('Which product is emulation-based (and slow)?', ['VMware ESXi', 'QEMU', 'Hyper-V', 'KVM'], 1, 'Bochs, QEMU and MS Virtual PC emulate hardware.'),
         ('Container-based (shared kernel) virtualization typically uses ...', ['chroot', 'a guest OS per app', 'a SAN', 'Helm'], 0, 'Examples: Solaris zones, OpenVZ.'),
         ('Which is one of the five benefits of virtualization?', ['Encapsulation', 'Vendor lock-in', 'Busy-waiting', 'Livelock'], 0, 'Cost, isolation, encapsulation, hardware independence, portability.'),
         ('docker commit ...', ['deletes a container', 'creates an image from a container', 'pulls an image', 'lists containers'], 1, 'A container\'s new state becomes a new image.'),
         ('Which runs on a Kubernetes node (not the control plane)?', ['API server', 'Scheduler', 'Kubelet', 'etcd'], 2, 'Nodes: kubelet, kube-proxy, cAdvisor, container runtime.'),
         ('Containers in one pod share ...', ['nothing', 'storage and network, on the same node', 'only a label', 'a hypervisor'], 1, 'They can talk over localhost.'),
         ('Which Service type exposes the app on each node\'s IP at a static port?', ['ClusterIP', 'NodePort', 'LoadBalancer', 'Namespace'], 1, 'ClusterIP is internal; LoadBalancer adds an external balancer.')],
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
