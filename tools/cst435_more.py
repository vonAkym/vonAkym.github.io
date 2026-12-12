"""CST435 Topics 6 to 11 (lecture decks 6 to 11, added 12 Dec 2026): mind maps, visuals, terms and boss fights.
Used by build_cst435.py. Every fact comes from the owner's lecture decks; my own readings and example values are labelled."""
from notes_lib import mindmap, terms, qa

MAPS = {
6: mindmap('Shared Memory Model',
  [('Process vs thread', ['Process: unit of allocation', 'Thread: unit of execution', 'Threads share code and data', 'Each thread has its own stack']),
   ('Why threads', ['Cheap data sharing via memory', 'Latency hiding on multi-core', 'Portable: serial to parallel', 'Runtime maps tasks to cores']),
   ('Risks', ['Data races and deadlocks', 'Hard to test and debug', 'More code complexity'])],
  [('Concurrency vs parallelism', ['Concurrency: in progress together', 'Parallelism: run at the same time', 'Parallelism needs many cores']),
   ('Why you thread', ['Functionality: one job per thread', 'Performance: turnaround', 'Performance: throughput']),
   ('Decomposition', ['Task: paint by numbers', 'Data: grading test papers']),
   ('Synchronization', ['Race condition: musical chairs', 'Critical region + mutual excl.', 'Lock, semaphore, barrier', 'Deadlock and livelock'])],
  'Mind map of Topic 6: processes and threads, why threads, concurrency, decomposition and synchronization'),
7: mindmap('Pthreads',
  [('The API', ['POSIX standard for Unix-likes', 'C library: pthread.h', 'pthread_create starts a thread', 'pthread_join waits for it']),
   ('Estimating pi', ['Split the loop among threads', 'Shared sum gives wrong answer', 'Race on sum = sum + ...']),
   ('Critical sections', ['Busy-waiting: flag + while', 'Mutex: lock and unlock', 'Semaphore: sem_wait, sem_post'])],
  [('Ordering threads', ['Producer-consumer: semaphores', 'Barrier: wait for everyone', 'Condition variable + mutex']),
   ('Read-write locks', ['Many readers at once', 'Only one writer', 'Best when reads dominate']),
   ('Performance traps', ['More threads than cores', 'False sharing of a cache line', 'Thread safety: strtok, static'])],
  'Mind map of Topic 7: Pthreads API, critical sections, semaphores, barriers, condition variables, read-write locks'),
8: mindmap('MPI',
  [('Basics', ['Spec of a message library', 'MPI Forum, 40+ organisations', 'Practical, portable, efficient', 'C and Fortran bindings']),
   ('Who talks', ['Group: ordered set of processes', 'Communicator: who may talk', 'Rank 0 to N-1 (task ID)', 'MPI_COMM_WORLD = everyone']),
   ('Program shape', ['MPI_Init', 'MPI_Comm_size, MPI_Comm_rank', 'Work and messages', 'MPI_Finalize'])],
  [('Point to point', ['Exactly two tasks', 'Buffering when out of sync', 'Blocking: MPI_Send, MPI_Recv', 'Non-blocking: MPI_Isend, Irecv']),
   ('Order and fairness', ['Messages never overtake', 'No fairness guarantee', 'Starvation is your problem']),
   ('Collectives', ['Everyone in the communicator', 'Sync: MPI_Barrier', 'Move: Bcast, Scatter, Gather', 'Compute: Reduce, Allreduce'])],
  'Mind map of Topic 8: MPI communicators, ranks, program structure, point-to-point and collective communication'),
9: mindmap('GPGPU',
  [('History', ['1980s: PCs at 1 MHz, one core', '2001: POWER4, first multicore', '1999: GeForce 256, first GPU', '2006: GeForce 8 and CUDA']),
   ('Why GPUs', ['SIMD: data parallelism', 'Hundreds to thousands of cores', 'Heterogeneous CPU + GPU', 'High-throughput floating point']),
   ('Architecture', ['Device holds many SMs', 'SM holds many SPs', 'Thread to SP, block to SM', 'Grid runs on the device'])],
  [('Memory', ['Registers: one thread, on-chip', 'Shared: whole block, on-chip', 'Global: all threads + host', 'Constant, texture: cached, read']),
   ('Programming models', ['OpenACC: directives, like OpenMP', 'OpenCL: heterogeneous framework', 'CUDA: Nvidia platform and API']),
   ('CUDA flow', ['Copy data host to GPU', 'CPU launches the kernel', 'GPU cores run it in parallel', 'Copy results back']),
   ('CUDA code', ['__global__ marks a kernel', 'kernel<<<blocks, threads>>>', 'threadIdx.x picks the element'])],
  'Mind map of Topic 9: GPU history, data parallelism, GPU architecture and memory, OpenACC, OpenCL and CUDA'),
10: mindmap('OpenMP',
  [('What it is', ['API for shared-memory threads', 'Directives, routines, env vars', 'Explicit, not automatic', 'Incremental: add pragmas']),
   ('Fork-join', ['Master thread runs serial code', 'Fork: team at parallel region', 'Join: team ends, master goes on']),
   ('Clauses', ['num_threads, if', 'shared, private', 'firstprivate, lastprivate', 'default(none), reduction'])],
  [('parallel for', ['Loop must be canonical', 'Loop variable is private', 'No check for dependences', 'Loop-carried dependence breaks it']),
   ('Scheduling', ['static: fixed chunks', 'dynamic: chunk on request', 'guided: shrinking chunks', 'runtime: OMP_SCHEDULE; auto']),
   ('Mutual exclusion', ['atomic: one assignment, fastest', 'critical: any block', 'locks: for data structures', 'barrier: wait for the team']),
   ('Pitfalls', ['Mixing exclusion types', 'No fairness: starvation', 'Nesting: deadlock', 'False sharing, thread safety'])],
  'Mind map of Topic 10: OpenMP fork-join model, directives and clauses, parallel for, scheduling and mutual exclusion'),
11: mindmap('Virtualization',
  [('The idea', ['Many OSes on one machine', 'One computer looks like many', 'Pool physical resources', 'Uses idle multi-core power']),
   ('Kinds', ['Hosted: VirtualBox', 'Bare-metal hypervisor: ESXi', 'Emulation: QEMU (slow)', 'Kernel-level: KVM', 'Shared kernel: containers']),
   ('Hypervisor (VMM)', ['Schedules CPU for VMs', 'Manages memory', 'Emulates I/O and network', 'Keeps VMs from disrupting']),
   ('Benefits', ['Cost, isolation', 'Encapsulation', 'Hardware independence', 'Portability: migrate VMs'])],
  [('Docker', ['Containers share the host OS', 'Image: persisted snapshot', 'Container: running image', 'Dockerfile builds images']),
   ('Docker use cases', ['Dev and test environments', 'Microservices', 'Same env dev, test, prod']),
   ('Kubernetes', ['Manages many containers', 'Control plane + nodes', 'Pods, Deployments, Services', 'Namespaces, labels, Helm'])],
  'Mind map of Topic 11: virtualization, hypervisors, Docker containers and Kubernetes'),
}

PSN = {
6: ('Processes cooperating by messages pay for copying and context switches, and Topic 5 showed how much can go wrong in between.',
    'Inside one machine, use threads: they live in one process and share its code and data, so they communicate through memory cheaply.',
    'Shared data invites race conditions and deadlocks. You need a real API with locks and waits: Pthreads.'),
7: ('The ideas of Topic 6 (critical regions, mutual exclusion, barriers) have to become real C code.',
    'POSIX threads: create and join threads, then protect shared data with busy-waiting, mutexes, semaphores, barriers, condition variables and read-write locks.',
    'Pthreads only works inside one shared-memory machine. A cluster has separate memories, so you need message passing: MPI.'),
8: ('Threads stop at the edge of one machine. Topic 5 named MPI and its six basic calls, but a real cluster program needs more.',
    'MPI in detail: groups, communicators and ranks, the program skeleton, blocking and non-blocking point-to-point messages, and collective operations.',
    'A CPU, even in a cluster node, has only tens of cores. Some jobs apply one operation to millions of data items.'),
9: ('CPUs offer tens of cores, but graphics and data-heavy jobs repeat one small operation over huge arrays.',
    'Use the GPU: hundreds to thousands of lightweight cores (SIMD style), programmed for general work (GPGPU) through CUDA, OpenCL or OpenACC.',
    'CUDA and Pthreads mean rewriting code by hand. Is there a simpler way to parallelise existing serial code on a multi-core CPU?'),
10: ('Pthreads makes you create, pass arguments to and join every thread by hand, and CUDA needs a new kernel. Both are an all-or-nothing rewrite.',
     'OpenMP: add compiler directives (pragmas) to serial code. The fork-join model, clauses for data sharing and reduction, parallel for and loop scheduling do the rest.',
     'Every model so far assumes you own the hardware. How do many users and apps share machines safely, as Topic 2\'s cloud promised?'),
11: ('Physical machines sit underused, and each OS or app wanting its own box is costly. Topic 2\'s cloud needs a way to slice big servers.',
     'Virtualization: a hypervisor runs many isolated virtual machines on one host. Containers (Docker) go lighter by sharing the host kernel, and Kubernetes runs them at scale.',
     'This is the engine under Topic 2\'s cloud, so the story loops back to the start: rent the parallel machines of Topic 1, sliced up by virtualization.'),
}

TITLES = {
6: ('Shared memory model', 'Threads inside one process share memory.'),
7: ('Pthreads', 'Real thread code, and how to keep it correct.'),
8: ('MPI in depth', 'Message passing across a cluster, call by call.'),
9: ('GPU and GPGPU', 'Thousands of small cores for data-parallel work.'),
10: ('OpenMP', 'Parallelise serial code by adding pragmas.'),
11: ('Virtualization, Docker and Kubernetes', 'Many machines inside one, then containers at scale.'),
}

# ====================================================================== topic 6
VIS = {}
VIS[6] = '''
  <h3>One process, many threads</h3>
  <div class="proc" aria-label="A process with three threads">
    <b>Process (unit of allocation: ID, environment, working directory, resources, privileges)</b>
    <div class="shared"><div>Code segment<br><small>shared by all threads</small></div><div>Data segment<br><small>shared by all threads</small></div></div>
    <div class="thr"><div><b>main()</b><small>own stack, PC, SP, registers</small></div><div><b>Thread 1</b><small>own stack, PC, SP, registers</small></div><div><b>Thread N</b><small>own stack, PC, SP, registers</small></div></div>
  </div>
  <p class="small">The process starts at its entry point as the <b>main thread</b>. Any thread can create other threads. Each thread belongs to exactly one process; a process can have one or more threads. (Diagram redrawn from the slides.)</p>
  <div class="tbl-wrap"><table><thead><tr><th>Category</th><th>Process</th><th>Thread</th></tr></thead><tbody>
  <tr><th>Address space</th><td>Its own, protected by the operating system</td><td>Shares the process address space with the other threads</td></tr>
  <tr><th>Interaction</th><td>Through operating-system primitives and shared locations in the kernel</td><td>Through the concurrency primitives of the language or library, inside the shared memory</td></tr>
  <tr><th>Context switch</th><td><b>Heavy</b>: the whole process state must be saved</td><td><b>Light</b>: only the current register state is saved</td></tr>
  <tr><th>Communication cost</th><td>Expensive (context switching)</td><td>Cheap (uses process memory, may not need a context switch)</td></tr>
  <tr><th>Safety</th><td>Secure: one process cannot corrupt another</td><td>Not secure: a thread can write memory another thread uses</td></tr></tbody></table></div>
  <h3>Why use threads, and what it costs</h3>
  <div class="two">
    <div><h4>Benefits</h4><p><b>Portability</b>: develop on a serial machine, run on a parallel one unchanged. <b>Performance</b> through <b>latency hiding</b>: while one thread waits for communication another uses the CPU. <b>Efficient data sharing</b>: memory is cheaper than message passing. <b>Many concurrent tasks</b>: the system maps tasks to processors dynamically, so the programmer is freed from explicit scheduling and load balancing. So thread programs are easier to write than message passing.</p></div>
    <div><h4>Risks</h4><p>More complex applications, hard to debug (<b>data races</b>, <b>deadlocks</b>), code complexity, portability issues, and testing and debugging difficulty.</p></div>
  </div>
  <h3>Concurrency vs parallelism</h3>
  <div class="cp">
    <figure><div class="lane"><span>Thread 1</span><span class="bar"><i class="a"></i><i class="z"></i><i class="a"></i><i class="z"></i><i class="a"></i><i class="z"></i></span></div>
      <div class="lane"><span>Thread 2</span><span class="bar"><i class="z"></i><i class="b"></i><i class="z"></i><i class="b"></i><i class="z"></i><i class="b"></i></span></div>
      <figcaption><b>Concurrency</b>: both threads are <b>in progress</b> at the same time, taking turns. One core is enough.</figcaption></figure>
    <figure><div class="lane"><span>Thread 1</span><span class="bar"><i class="a"></i><i class="a"></i><i class="a"></i><i class="a"></i><i class="a"></i><i class="a"></i></span></div>
      <div class="lane"><span>Thread 2</span><span class="bar"><i class="b"></i><i class="b"></i><i class="b"></i><i class="b"></i><i class="b"></i><i class="b"></i></span></div>
      <figcaption><b>Parallelism</b>: both threads are <b>executing</b> at the same time. Needs multiple cores.</figcaption></figure>
  </div>
  <h3>Why you thread, with the slides' examples</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Goal</th><th>Meaning</th><th>Slide example</th></tr></thead><tbody>
  <tr><th>Functionality</th><td>Give separate functions of the application their own threads. Easiest, since overlap is unlikely.</td><td>Building a house: bricklayer, carpenter, roofer, plumber</td></tr>
  <tr><th>Performance</th><td>Speed up computation, improving turnaround or throughput.</td><td>Car assembly line; postal service branches, sorters, delivery</td></tr>
  <tr><th>Turnaround</th><td>Finish <b>one</b> task in the shortest time.</td><td>Setting one dinner table: one person for plates, one for napkins, one for cutlery, one for glasses</td></tr>
  <tr><th>Throughput</th><td>Finish the <b>most</b> tasks in a fixed time.</td><td>Setting banquet tables: many waiters each do separate tables</td></tr></tbody></table></div>
  <div class="two">
    <div><h4>Task decomposition</h4><p>Split by natural independent tasks and give each task its data. <b>Paint-by-numbers</b>: one colour is one task, so tasks = colours; two artists take even and odd numbers.</p></div>
    <div><h4>Data decomposition</h4><p>Split a large data set whose elements are independent, with the computation that goes with it. <b>Grading test papers</b>: several graders with the same answer key. (The slide asks: what if different keys are needed?)</p></div>
  </div>
  <h3>Synchronization vocabulary, with the slides' analogies</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Term</th><th>Meaning</th><th>Analogy</th></tr></thead><tbody>
  <tr><th>Race condition</th><td>Threads "race" for a resource; the execution order is assumed but not guaranteed. Most common: a storage conflict, where several threads access one memory location and at least one writes.</td><td>Musical chairs</td></tr>
  <tr><th>Critical region</th><td>Code that reads and writes shared variables.</td><td></td></tr>
  <tr><th>Mutual exclusion</th><td>Program logic that lets only one thread at a time into the critical region.</td><td>Safe-deposit box attendants; an ATM</td></tr>
  <tr><th>Synchronization</th><td>Implementing mutual exclusion to coordinate access to shared resources; controls the relative order of threads. Objects: lock, semaphore, critical section, event, condition variable, atomic. One thread holds the object, others wait.</td><td>Library book: one patron has it, others wait</td></tr>
  <tr><th>Barrier</th><td>Threads pause at a point until all arrive, then all are released. Waiting threads sit idle (overhead).</td><td>Race starting line</td></tr>
  <tr><th>Deadlock</th><td>Threads wait for an event that will never happen.</td><td>Traffic jam at an intersection, no one can turn or back up</td></tr>
  <tr><th>Livelock</th><td>Threads keep changing state in response to each other, but no one progresses.</td><td>Robin Hood and Little John on a log bridge</td></tr></tbody></table></div>
  <p class="small"><b>Thread basics</b> (the slides' summary): thread creation, synchronization, data management, scheduling and process interaction; the three tools are <b>mutexes</b>, <b>condition variables</b> and <b>join</b>. POSIX threads (Pthreads) put all of this into practice, next topic.</p>
'''
TERMS = {}
TERMS[6] = terms([
 ('Process', 'A loaded program. Two roles for the OS: resource holder and execution unit. Its main thread initialises it and starts running instructions.'),
 ('Thread', 'A single sequential flow of control within a program: a sequence of instructions that is executed.'),
 ('Unit of allocation / execution', 'A process owns resources (ID, environment, working directory, instructions, privileges). A thread executes (program counter, stack pointer, registers).'),
 ('Latency hiding', 'While one thread waits on communication, another uses the CPU, so the wait is masked.'),
 ('Concurrency', 'Two or more threads in progress at the same time (can be one core, taking turns).'),
 ('Parallelism', 'Two or more threads executing at the same time. Needs multiple cores.'),
 ('Turnaround / throughput', 'Finish one task fastest / finish the most tasks in a fixed time.'),
 ('Task / data decomposition', 'Split by independent tasks / split a large data set among threads.'),
 ('Race condition', 'Order of execution is assumed but not guaranteed; several threads touch one location and at least one writes.'),
 ('Critical region', 'Code that reads and writes shared variables.'),
 ('Mutual exclusion', 'Only one thread at a time in the critical region.'),
 ('Synchronization objects', 'Lock, semaphore, critical section, event, condition variable, atomic.'),
 ('Deadlock / livelock', 'Waiting for something that never happens / busy reacting to each other without progress.'),
])
BOSS = {}
BOSS[6] = qa('Compare a process and a thread on address space, interaction and context switching. Why are threads cheaper but riskier?',
 '''<ul><li><b>Address space:</b> a process has its own, protected by the OS; threads share their process's address space.</li>
 <li><b>Interaction:</b> processes use OS primitives and shared locations in the kernel; threads use the library's primitives inside shared memory.</li>
 <li><b>Context switch:</b> heavy for processes (whole state saved), light for threads (only registers).</li></ul>
 <p><b>Cheaper</b> because data moves through memory with no copying and little switching. <b>Riskier</b> because any thread can overwrite memory another thread uses, so you get data races and deadlocks.</p>''', 1) + \
 qa('Your friend says "my 2 threads run concurrently, so they run in parallel". Correct them, and say which synchronization tool each case needs: (a) threads must not update a shared total at the same time, (b) no thread may start phase 2 until all finish phase 1.',
 '''<p>Concurrent only means both are <b>in progress</b>; they may take turns on one core. Parallel means they <b>execute at the same instant</b>, which needs several cores.</p>
 <ul><li><b>(a)</b> Mutual exclusion on the critical region, e.g. a <b>lock</b> (mutex).</li><li><b>(b)</b> A <b>barrier</b>.</li></ul>''', 2) + \
 qa('Two threads each wait for a lock the other holds. Is that a deadlock or a livelock? What is the other one?',
 '''<p><b>Deadlock</b>: both wait for an event (the other's lock release) that will never happen, like the traffic jam. A <b>livelock</b> is when threads keep changing state in response to each other without progress, like Robin Hood and Little John both stepping aside on the log bridge, again and again.</p>''', 3)

# ====================================================================== topic 7
VIS[7] = '''
  <h3>Why Pthreads</h3>
  <div class="two">
    <div><h4>Light weight</h4><p>Creating a thread costs much less OS overhead than a process (the slides compare <code>pthread_create()</code> with <code>fork()</code>), and managing threads needs fewer system resources.</p></div>
    <div><h4>Cheap communication</h4><p>Threads share one address space, so exchanging data usually involves no data transfer. Other reasons: overlapping CPU work with I/O, and priority or real-time scheduling (web browsers, modern OSes).</p></div>
  </div>
  <p class="small"><b>POSIX threads</b> is a standard for Unix-like systems (Linux, macOS, Solaris). It is a <b>library</b> linked with C programs, like MPI, that specifies an API for multithreaded programming. Include <code>pthread.h</code>.</p>
  <h3>Start and stop threads</h3>
<pre class="code"><code>int pthread_create(
    pthread_t*            thread_p,     /* out: one object per thread, allocate before calling */
    const pthread_attr_t* attr_p,       /* in:  attributes, we just pass NULL */
    void* (*start_routine)(void*),      /* in:  the function the thread runs */
    void*                 arg_p);       /* in:  pointer to that function's argument */

void* thread_function(void* args_p);    /* void* can point to a list of values in or out */
int   pthread_join(pthread_t thread, void** ret_val_p);  /* wait for that thread to finish */</code></pre>
  <p class="small">Slide typo flagged: the slide's prototype writes the start routine as <code>void* (*start_routine)(void)</code>, but its own next slide (and the function prototype above) takes a <code>void*</code> argument.</p>
  <p class="small">The main thread <b>forks</b> the threads and <b>joins</b> them, calling <code>pthread_join</code> once per thread. A <code>pthread_t</code> stores system-specific data you cannot read directly, but it is guaranteed to identify its thread uniquely.</p>
  <h3>Worked example: estimating π with two threads</h3>
  <p class="small">π = 4 (1 − 1/3 + 1/5 − 1/7 + … + (−1)<sup>n</sup>/(2n+1) + …). Each thread takes a block of n / thread_count terms and adds them into a <b>shared</b> <code>sum</code>.</p>
  <div class="tbl-wrap"><table><thead><tr><th></th><th>n = 10<sup>5</sup></th><th>10<sup>6</sup></th><th>10<sup>7</sup></th><th>10<sup>8</sup></th></tr></thead><tbody>
  <tr><th>π</th><td>3.14159</td><td>3.141593</td><td>3.1415927</td><td>3.14159265</td></tr>
  <tr><th>1 thread</th><td>3.14158</td><td>3.141592</td><td>3.1415926</td><td>3.14159264</td></tr>
  <tr><th>2 threads</th><td>3.14158</td><td>3.141480</td><td>3.1413692</td><td>3.14164686</td></tr></tbody></table></div>
  <p class="small"><b>Why do two threads get worse as n grows?</b> Both threads do <code>sum += …</code> on the same variable. That is a load, an add and a store, and the steps can interleave:</p>
  <div class="tbl-wrap"><table><thead><tr><th>Time</th><th>Thread 0</th><th>Thread 1</th></tr></thead><tbody>
  <tr><td>1</td><td>Started by main thread</td><td></td></tr><tr><td>2</td><td>Call Compute()</td><td>Started by main thread</td></tr>
  <tr><td>3</td><td>Assign y = 1</td><td>Call Compute()</td></tr><tr><td>4</td><td>Put x = 0 and y = 1 into registers</td><td>Assign y = 2</td></tr>
  <tr><td>5</td><td>Add 0 and 1</td><td>Put x = 0 and y = 2 into registers</td></tr><tr><td>6</td><td>Store 1 in x</td><td>Add 0 and 2</td></tr>
  <tr><td>7</td><td></td><td>Store 2 in x</td></tr></tbody></table></div>
  <p class="small">x should be 3 but ends as 2: thread 0's update is lost. More terms means more chances to collide.</p>
  <h3>Three ways to guard a critical section</h3>
  <div class="tbl-wrap"><table><thead><tr><th></th><th>Busy-waiting</th><th>Mutex</th><th>Semaphore</th></tr></thead><tbody>
  <tr><th>How</th><td>A shared <code>flag</code> and an empty <code>while (flag != my_rank);</code> loop, then <code>flag++</code></td><td><code>pthread_mutex_t</code>: <code>pthread_mutex_lock</code> before, <code>pthread_mutex_unlock</code> after (init and destroy too)</td><td>Unsigned int with <code>sem_wait</code> (decrement or block) and <code>sem_post</code> (increment); <code>sem_init</code>, <code>sem_destroy</code></td></tr>
  <tr><th>Order</th><td>Enforces the order threads enter</td><td>Order left to chance and the system</td><td>You can control the order (producer-consumer)</td></tr>
  <tr><th>Cost and catches</th><td>Wastes CPU cycles; unreliable if compiler optimisation reorders the loop</td><td>Waiting threads do not burn the CPU</td><td>Not part of Pthreads: add <code>semaphore.h</code>. No ownership: any thread can unlock it. Can start at any non-negative value, so more powerful than a mutex</td></tr></tbody></table></div>
  <h3>Busy-wait vs mutex: run times</h3>
  <p class="small">π with n = 10<sup>8</sup> on two four-core processors (8 cores). Seconds; up to 8 threads, T<sub>serial</sub> / T<sub>parallel</sub> ≈ thread_count.</p>
  <div class="tbl-wrap"><table><thead><tr><th>Threads</th><th>1</th><th>2</th><th>4</th><th>8</th><th>16</th><th>32</th><th>64</th></tr></thead><tbody>
  <tr><th>Busy-wait</th><td>2.90</td><td>1.45</td><td>0.73</td><td>0.38</td><td>0.50</td><td>0.80</td><td><b>3.56</b></td></tr>
  <tr><th>Mutex</th><td>2.90</td><td>1.45</td><td>0.73</td><td>0.38</td><td>0.38</td><td>0.40</td><td>0.38</td></tr></tbody></table></div>
  <p class="small">With more threads than cores, busy-waiting falls apart: the thread whose turn it is may be suspended while others spin, burning their time slices. The slides add a smarter step: each thread adds into a private <code>my_sum</code> and enters the critical section <b>once, after the loop</b>.</p>
  <h3>Making threads wait for each other</h3>
  <div class="two">
    <div><h4>Producer-consumer</h4><p>A mutex cannot force order. In the slides' "send a message to the next thread" example, a thread may read before its message is written. A semaphore per thread fixes it: the receiver calls <code>sem_wait</code>, the sender <code>sem_post</code>s after writing.</p></div>
    <div><h4>Barrier</h4><p>No thread passes until all reach it. Used to <b>time the slowest thread</b> and for <b>debugging</b>. Build it with busy-waiting + a mutex (a shared counter; you need one counter per barrier instance), with semaphores, or with condition variables.</p></div>
    <div><h4>Condition variable</h4><p>A data object that lets a thread <b>suspend</b> until an event happens; another thread then <b>signals</b> it to wake up. Always paired with a mutex.</p></div>
    <div><h4>Read-write lock</h4><p>Two lock functions: lock for reading (many threads at once) or for writing (only one). Writers block while anyone reads; everyone blocks while someone writes.</p></div>
  </div>
  <h3>Read-write locks in numbers: a shared sorted linked list</h3>
  <p class="small">1000 initial keys, 100,000 operations (Member, Insert, Delete). Run times in seconds.</p>
  <div class="tbl-wrap"><table><thead><tr><th>99.9% Member</th><th>1 thread</th><th>2</th><th>4</th><th>8</th></tr></thead><tbody>
  <tr><th>Read-write lock</th><td>0.213</td><td>0.123</td><td>0.098</td><td>0.115</td></tr>
  <tr><th>One mutex for the whole list</th><td>0.211</td><td>0.450</td><td>0.385</td><td>0.457</td></tr>
  <tr><th>One mutex per node</th><td>1.680</td><td>5.700</td><td>3.450</td><td>2.700</td></tr></tbody></table></div>
  <div class="tbl-wrap"><table><thead><tr><th>80% Member, 10% Insert, 10% Delete</th><th>1 thread</th><th>2</th><th>4</th><th>8</th></tr></thead><tbody>
  <tr><th>Read-write lock</th><td>2.48</td><td>4.97</td><td>4.69</td><td>4.71</td></tr>
  <tr><th>One mutex for the whole list</th><td>2.50</td><td>5.13</td><td>5.04</td><td>5.11</td></tr>
  <tr><th>One mutex per node</th><td>12.00</td><td>29.60</td><td>17.00</td><td>12.00</td></tr></tbody></table></div>
  <p class="small"><b>My reading (not slide text):</b> when almost every operation only reads, the read-write lock is the only version that gets faster with more threads. Once 20% of operations write, readers get blocked often and it is barely better than one mutex. A mutex per node is always slowest, because every step along the list locks and unlocks.</p>
  <h3>Hidden traps</h3>
  <div class="two">
    <div><h4>False sharing</h4><p>Two threads on different cores update <b>different</b> variables that sit in the <b>same cache line</b>. Each write invalidates the whole line in the other cache, forcing memory accesses though nothing is truly shared. (Cache coherence and locality: Topic 3.)</p></div>
    <div><h4>Thread safety</h4><p>Code is thread safe if many threads can run it at once without problems. Example: tokenizing a string (<code>strtok</code>). A <code>static</code> variable in C is not thread safe, since one thread can overwrite another's data, even when the output happens to look correct.</p></div>
  </div>
'''
TERMS[7] = terms([
 ('Pthreads', 'POSIX threads: a standard C library API for multithreaded programming on Unix-like systems.'),
 ('pthread_create / pthread_join', 'Start a thread running a function with one void* argument / wait for that thread to finish.'),
 ('Global vs local variables', 'In Pthreads all threads see global variables; local variables are usually private to the thread running the function.'),
 ('Critical section', 'Code that updates a shared resource that only one thread at a time may update, so it runs effectively as serial code.'),
 ('Busy-waiting', 'A thread repeatedly tests a condition and does no useful work until it holds.'),
 ('Mutex', 'Mutual exclusion variable (pthread_mutex_t): a lock on a critical section.'),
 ('Semaphore', 'Unsigned int with sem_wait and sem_post, initialised to any non-negative value; no owner. From semaphore.h, not Pthreads.'),
 ('Producer-consumer synchronization', 'One thread must wait for another to produce something first; semaphores give that order.'),
 ('Barrier', 'A point where threads block until all threads have reached it.'),
 ('Condition variable', 'Lets a thread suspend until an event; another thread signals it awake. Always used with a mutex.'),
 ('Read-write lock', 'Many readers at the same time, or exactly one writer.'),
 ('False sharing', 'Different variables in one cache line make caches invalidate each other.'),
 ('Thread safe', 'Safe to run in many threads at once (static variables and strtok are not).'),
])
BOSS[7] = qa('In the π program, two threads give 3.1413692 for n = 10<sup>7</sup> while one thread gives 3.1415926. Explain, and give the fix.',
 '''<p>Both threads update the shared <code>sum</code>. <code>sum += x</code> is load, add, store, and when the steps interleave one thread's store overwrites the other's, so terms are lost (a <b>race condition</b>). Larger n means more collisions, so the error grows.</p>
 <p><b>Fix:</b> make the update a critical section. Best version from the slides: each thread adds into a private <code>my_sum</code>, then does one protected <code>sum += my_sum</code> after its loop, using a <b>mutex</b> (lock, add, unlock).</p>''', 1) + \
 qa('The busy-wait π program takes 0.38 s with 8 threads but 3.56 s with 64 threads on an 8-core machine. The mutex version stays at 0.38 s. Why?',
 '''<p>Busy-waiting forces threads to enter in rank order. With 64 threads on 8 cores, most threads are suspended. If the thread whose turn it is is not running, the running ones just spin in their <code>while</code> loops, wasting their time slices until the OS schedules the right thread. A mutex lets any waiting thread take the lock, and blocked threads do not use the CPU, so the time stays flat.</p>''', 2) + \
 qa('Mutex vs semaphore: give two differences, and say which you would use when thread i must not print until thread i−1 has written its message.',
 '''<ul><li>A semaphore can start at <b>any non-negative value</b>; a mutex is just locked or unlocked.</li><li>A semaphore has <b>no owner</b>: any thread can post it. A mutex is unlocked by the thread that locked it.</li>
 <li>Semaphores come from <code>semaphore.h</code>, not the Pthreads standard.</li></ul>
 <p>For the ordering problem use a <b>semaphore</b> (producer-consumer): thread i calls <code>sem_wait</code> on its semaphore, and thread i−1 calls <code>sem_post</code> after writing. A mutex cannot control order.</p>''', 3)

# ====================================================================== topic 8
VIS[8] = '''
  <h3>What MPI is for</h3>
  <p class="small">MPI is a <b>specification</b> of a message-passing library, agreed by the MPI Forum (over 40 organisations). It covers process creation and management, C and Fortran bindings, point-to-point and collective communication, and groups and communicators. <b>Goals:</b> practical, portable, efficient, flexible. <b>Reasons to use it:</b> standardization, portability, performance opportunities, functionality, availability.</p>
  <div class="two">
    <div><h4>Group</h4><p>An <b>ordered set of processes</b>. Each has a unique integer <b>rank</b> from 0 to N−1. Always tied to a communicator.</p></div>
    <div><h4>Communicator</h4><p>The group of processes that <b>may communicate</b> with each other. Every MPI message names one. <code>MPI_COMM_WORLD</code> holds all tasks. To the programmer, group and communicator are one, reached through a <b>handle</b>.</p></div>
    <div><h4>Rank (task ID)</h4><p>Assigned by the system at start-up, contiguous from 0. Used as the source and destination of messages, and to branch: if rank = 0 do this, if rank = 1 do that.</p></div>
  </div>
  <p class="small"><b>Why groups and communicators:</b> organise tasks into groups by function, run collective operations on a subset, build virtual topologies, and keep communication safe. MPI has over 40 routines for groups, communicators and topologies.</p>
  <h3>Making a sub-group: the typical steps</h3>
  <ol class="steps-h">
    <li><span>Get the global group handle from <code>MPI_COMM_WORLD</code> with <b>MPI_Comm_group</b>.</span></li>
    <li><span>Form a new group as a subset with <b>MPI_Group_incl</b>.</span></li>
    <li><span>Create a communicator for it with <b>MPI_Comm_create</b>.</span></li>
    <li><span>Find your new rank with <b>MPI_Comm_rank</b>.</span></li>
    <li><span>Communicate with any MPI routine.</span></li>
    <li><span>Optionally free them with <b>MPI_Comm_free</b> and <b>MPI_Group_free</b>.</span></li>
  </ol>
  <h3>Program structure and environment routines</h3>
<pre class="code"><code>#include "mpi.h"
MPI_Init(&amp;argc, &amp;argv);            /* start the MPI environment */
MPI_Comm_size(MPI_COMM_WORLD, &amp;size); /* how many processes? */
MPI_Comm_rank(MPI_COMM_WORLD, &amp;rank); /* which one am I? */
/* ... work and message passing ... */
MPI_Finalize();                       /* shut MPI down */</code></pre>
  <div class="tbl-wrap"><table><thead><tr><th>Routine</th><th>What it does</th></tr></thead><tbody>
  <tr><th>MPI_Init</th><td>Initialises the MPI execution environment</td></tr>
  <tr><th>MPI_Comm_size</th><td>Total number of processes in the communicator</td></tr>
  <tr><th>MPI_Comm_rank</th><td>Rank of the calling process in the communicator</td></tr>
  <tr><th>MPI_Get_processor_name</th><td>Processor name and its length (buffer at least MPI_MAX_PROCESSOR_NAME)</td></tr>
  <tr><th>MPI_Wtime</th><td>Elapsed wall-clock time in seconds (double)</td></tr>
  <tr><th>MPI_Wtick</th><td>Resolution of MPI_Wtime in seconds</td></tr>
  <tr><th>MPI_Finalize</th><td>Terminates the MPI execution environment</td></tr></tbody></table></div>
  <h3>Point-to-point: blocking vs non-blocking</h3>
  <p class="small">Exactly two tasks: one sends, the other posts a matching receive. They are rarely perfectly in sync, so MPI must store data in between: <b>buffering</b>. Kinds of send/receive: synchronous, blocking, non-blocking, buffered, combined send/receive, and "ready" send.</p>
  <div class="two">
    <div><h4>Blocking</h4><p>A send returns only when it is <b>safe to reuse the send buffer</b>. Safe does <b>not</b> mean received: the data may sit in a system buffer. It is <b>synchronous</b> if it handshakes with the receiver, <b>asynchronous</b> if a system buffer holds the data. A blocking receive returns only when the data has arrived and is ready.</p></div>
    <div><h4>Non-blocking</h4><p>Returns almost at once and just <b>requests</b> the operation; you cannot predict when it happens. Do not touch the buffer until a <b>wait</b> routine confirms it is done. Used to <b>overlap computation with communication</b>.</p></div>
  </div>
  <div class="tbl-wrap"><table><thead><tr><th></th><th>Call</th></tr></thead><tbody>
  <tr><th>Blocking send</th><td><code>MPI_Send(buffer, count, type, dest, tag, comm)</code></td></tr>
  <tr><th>Non-blocking send</th><td><code>MPI_Isend(buffer, count, type, dest, tag, comm, request)</code></td></tr>
  <tr><th>Blocking receive</th><td><code>MPI_Recv(buffer, count, type, source, tag, comm, status)</code></td></tr>
  <tr><th>Non-blocking receive</th><td><code>MPI_Irecv(buffer, count, type, source, tag, comm, request)</code></td></tr></tbody></table></div>
  <div class="two">
    <div><h4>Order: guaranteed</h4><p>Messages do not overtake each other. Two sends in a row to the same destination that match the same receive arrive in order; two receives in a row for the same message are satisfied in order. Does not apply when several threads communicate.</p></div>
    <div><h4>Fairness: not guaranteed</h4><p>Task 0 and task 1 both send messages that match task 2's one receive: only one completes. Preventing "operation starvation" is the programmer's job.</p></div>
  </div>
  <h3>Collective communication</h3>
  <p class="small">Must involve <b>every</b> process in the communicator; if even one task skips it, behaviour is unpredictable and the program may fail. Three types: <b>synchronization</b> (barrier), <b>data movement</b> (broadcast, scatter/gather, all-to-all) and <b>collective computation</b> (reductions: min, max, add, multiply…). The before/after values below are my own example with 4 processes.</p>
  <div class="tbl-wrap"><table><thead><tr><th>Routine</th><th>What it does</th><th>Before (P0, P1, P2, P3)</th><th>After</th></tr></thead><tbody>
  <tr><th>MPI_Barrier</th><td>Each task blocks until all reach the barrier</td><td>arrive at different times</td><td>all leave together</td></tr>
  <tr><th>MPI_Bcast</th><td>Root sends one message to all</td><td>A, –, –, –</td><td>A, A, A, A</td></tr>
  <tr><th>MPI_Scatter</th><td>Root sends a <b>distinct</b> piece to each</td><td>[A B C D], –, –, –</td><td>A, B, C, D</td></tr>
  <tr><th>MPI_Gather</th><td>Reverse of scatter: collect pieces at root</td><td>A, B, C, D</td><td>[A B C D] at P0</td></tr>
  <tr><th>MPI_Allgather</th><td>Concatenate everyone's piece at every task</td><td>A, B, C, D</td><td>[A B C D] at all</td></tr>
  <tr><th>MPI_Alltoall</th><td>Every task scatters to all, in rank order</td><td>P0 [a0 a1 a2 a3], P1 [b0 …] …</td><td>P0 [a0 b0 c0 d0], P1 [a1 b1 c1 d1] …</td></tr>
  <tr><th>MPI_Reduce</th><td>Apply an operation, result at root</td><td>1, 2, 3, 4 (sum)</td><td>10 at P0</td></tr>
  <tr><th>MPI_Allreduce</th><td>Reduce, result at all (= Reduce + Bcast)</td><td>1, 2, 3, 4 (sum)</td><td>10, 10, 10, 10</td></tr>
  <tr><th>MPI_Reduce_scatter</th><td>Element-wise reduce of a vector, then split the result (= Reduce + Scatter)</td><td>each holds [1 1 1 1]</td><td>4, 4, 4, 4</td></tr></tbody></table></div>
'''
TERMS[8] = terms([
 ('MPI', 'A specification of a message-passing library, agreed by the MPI Forum; not a language.'),
 ('Group', 'An ordered set of processes, each with a unique rank 0 to N−1.'),
 ('Communicator', 'The set of processes that may talk to each other; every message names one.'),
 ('MPI_COMM_WORLD', 'The default communicator holding all tasks.'),
 ('Handle', 'How the programmer reaches group and communicator objects held in system memory.'),
 ('Rank', 'A process\'s integer ID in a communicator (also "task ID").'),
 ('Buffering', 'Storing message data when sender and receiver are out of sync.'),
 ('Blocking send', 'Returns when the send buffer is safe to reuse (not necessarily received).'),
 ('Non-blocking send/receive', 'Returns at once; use a wait routine before touching the buffer. Overlaps computation and communication.'),
 ('Order / fairness', 'Messages never overtake each other / no fairness guarantee, so starvation is possible.'),
 ('Collective communication', 'An operation every process in the communicator must join.'),
 ('Reduction', 'Combine values from all tasks with an operation (sum, max…) into one result.'),
 ('MPI_Wtime', 'Wall-clock time in seconds, for timing code.'),
])
BOSS[8] = qa('A student changes their send buffer right after MPI_Isend returns, and the receiver gets garbage. Explain, and contrast it with MPI_Send.',
 '''<p><code>MPI_Isend</code> is <b>non-blocking</b>: it only asks MPI to send when it can and returns at once, so the data may not have been copied yet. Changing the buffer corrupts the message. They must call a <b>wait</b> routine first. <code>MPI_Send</code> is <b>blocking</b>: it returns only when the buffer is safe to reuse (although the data might still be in a system buffer, not yet received).</p>''', 1) + \
 qa('Which collective? (a) rank 0 reads a config value everyone needs; (b) rank 0 holds 1000 rows and each of 4 processes should work on 250; (c) every process needs the global maximum; (d) rank 0 must collect each process\'s 250 results.',
 '''<ul><li><b>(a)</b> MPI_Bcast.</li><li><b>(b)</b> MPI_Scatter (distinct pieces).</li><li><b>(c)</b> MPI_Allreduce with max (Reduce + Bcast).</li><li><b>(d)</b> MPI_Gather.</li></ul>''', 2) + \
 qa('Process 3 skips an MPI_Barrier that the other processes in MPI_COMM_WORLD call. What happens, and whose fault is it?',
 '''<p>Collectives must involve <b>every</b> process in the communicator. The others block at the barrier waiting for process 3, so the program can hang or fail ("unexpected behaviour, including program failure"). The slides make it the <b>programmer's</b> responsibility to ensure all processes take part.</p>''', 3)

# ====================================================================== topic 9
VIS[9] = '''
  <h3>From one core to thousands</h3>
  <ol class="tl">
    <li><b>Early 1980s</b><span>PC revolution: IBM PC (Intel 8088, MS-DOS), the first Macintosh with mouse and GUI. CPUs at about 1 MHz, one core.</span></li>
    <li><b>1990s</b><span>Real-time 3D graphics in games needs heavy CPU work, so demand grows for graphics hardware.</span></li>
    <li><b>1999</b><span>Nvidia launches the GeForce 256, the world's first GPU, to manipulate memory fast and create display images.</span></li>
    <li><b>2001</b><span>IBM POWER4, the first multicore microprocessor (two cores on one die): developed from 1996, introduced in 2001.</span></li>
    <li><b>2006 onward</b><span>GeForce 8 series and CUDA: GPUs start doing general computation, so GPU becomes <b>GPGPU</b>. Today's CPUs run at 1 to 4 GHz with 2 to 16+ cores.</span></li>
  </ol>
  <h3>Where GPUs fit: SIMD and data parallelism</h3>
  <p class="small">In Flynn's taxonomy (Topic 3) GPUs are one of three kinds of <b>SIMD</b>, beside vector architectures and SIMD extensions for multimedia. A PC is a <b>heterogeneous</b> CPU-GPU architecture (different processor types combined). <b>Key aspects of GPGPU programs:</b> heavy fine-grained data parallelism, a highly threaded model, scalability, intensive floating-point or integer work, and high throughput. Uses: engineering and maths, science and simulation, molecular modelling, AI, image and video processing, cryptography, networking.</p>
  <div class="two">
    <div><h4>CPU: multiple cores</h4><div class="tbl-wrap"><table><thead><tr><th>CPU</th><th>Cores</th><th>Performance</th></tr></thead><tbody>
      <tr><td>Intel i9</td><td>8 to 18</td><td>(blank on slide)</td></tr><tr><td>Intel i5</td><td>4</td><td>40 GFLOPs</td></tr><tr><td>Dual Xeon</td><td>16</td><td>345 GFLOPs</td></tr></tbody></table></div></div>
    <div><h4>GPU: hundreds of cores</h4><div class="tbl-wrap"><table><thead><tr><th>GPU</th><th>Cores</th><th>Performance</th></tr></thead><tbody>
      <tr><td>GeForce GTX 1080</td><td>2560</td><td>(blank on slide)</td></tr><tr><td>Tesla 20-series</td><td>448</td><td>1.03 TFLOPs</td></tr><tr><td>ATI Radeon series</td><td>1,536</td><td>2.7 TFLOPs</td></tr></tbody></table></div></div>
  </div>
  <h3>Execution model: software maps onto hardware</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Software</th><th>runs on</th><th>Hardware</th></tr></thead><tbody>
  <tr><th>Thread</th><td>&rarr;</td><td><b>SP</b>, Streaming Processor (scalar core)</td></tr>
  <tr><th>Thread block</th><td>&rarr;</td><td><b>SM</b>, Streaming Multiprocessor (many SPs plus shared memory)</td></tr>
  <tr><th>Grid of blocks</th><td>&rarr;</td><td><b>Device</b>, the whole GPU (many SMs)</td></tr></tbody></table></div>
  <h3>GPU memory: who can see what</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Memory</th><th>Location</th><th>Cached</th><th>Access</th><th>Scope</th><th>Lifetime</th></tr></thead><tbody>
  <tr><th>Register</th><td>On-chip</td><td>n/a</td><td>R/W</td><td>One thread</td><td>Thread</td></tr>
  <tr><th>Local</th><td>Off-chip</td><td>No</td><td>R/W</td><td>One thread</td><td>Thread</td></tr>
  <tr><th>Shared</th><td>On-chip</td><td>n/a</td><td>R/W</td><td>All threads in a block</td><td>Block</td></tr>
  <tr><th>Global</th><td>Off-chip</td><td>No</td><td>R/W</td><td>All threads and host</td><td>Application</td></tr>
  <tr><th>Constant</th><td>Off-chip</td><td>Yes</td><td>R</td><td>All threads and host</td><td>Application</td></tr>
  <tr><th>Texture</th><td>Off-chip</td><td>Yes</td><td>R</td><td>All threads and host</td><td>Application</td></tr></tbody></table></div>
  <p class="small">Memory hook (mine): the closer to the thread, the faster and the smaller its audience. Registers serve one thread, shared memory one block, global memory everyone including the CPU host.</p>
  <h3>Three ways to program a GPU</h3>
  <p class="small"><b>GPU computing</b> uses a parallel language and API; the older <b>GPGPU</b> route went through a graphics API and pipeline. Both suit data-parallel problems.</p>
  <div class="tbl-wrap"><table><thead><tr><th></th><th>OpenACC</th><th>OpenCL</th><th>CUDA</th></tr></thead><tbody>
  <tr><th>What</th><td>Programming standard of high-level <b>compiler directives</b>, similar to OpenMP</td><td><b>Framework</b> and API for heterogeneous platforms; languages based on C99 and C++11</td><td>Nvidia's parallel computing <b>platform and API</b>: direct access to the GPU's virtual instruction set</td></tr>
  <tr><th>Targets</th><td>CPU, GPU, FPGA, DSP, many-core</td><td>CPU, GPU, FPGA, DSP, many-core</td><td>Nvidia GPUs (with the CPU as host)</td></tr>
  <tr><th>Languages</th><td>Annotate C, C++, Fortran</td><td>Task- and data-based parallelism</td><td>C, C++, Fortran (slides: latest version CUDA 10)</td></tr></tbody></table></div>
  <h3>CUDA: the GPU as a co-processor</h3>
  <p class="small">The GPU is a <b>compute device</b> that is a co-processor to the CPU (<b>host</b>), has its own DRAM (<b>device memory</b>) and runs many threads in parallel. GPU threads are extremely lightweight with very little creation overhead, and a GPU needs <b>thousands</b> of threads for full efficiency. CUDA scales to hundreds of cores and thousands of threads.</p>
  <ol class="steps-h">
    <li><span><b>Copy</b> data from main memory to GPU memory.</span></li>
    <li><span>The <b>CPU launches</b> the GPU compute kernel.</span></li>
    <li><span>The GPU's CUDA cores <b>execute the kernel in parallel</b>.</span></li>
    <li><span><b>Copy the results</b> from GPU memory back to main memory.</span></li>
  </ol>
  <p class="small"><b>CUDA program skeleton</b> (slide order): declare variables, allocate host memory, allocate device memory, transfer host to device, launch <code>kernel&lt;&lt;&lt;num_blocks, num_threads_per_block&gt;&gt;&gt;(…)</code>, transfer device to host, free device memory, free host memory.</p>
  <div class="two">
    <div><h4>CPU: array increment</h4><pre class="code"><code>void CPU_increment(int *a, int N) {
  for (int i = 0; i &lt; N; i++)
    a[i] = a[i] + 1;
}
CPU_increment(a, N);</code></pre></div>
    <div><h4>CUDA: one thread per element</h4><pre class="code"><code>__global__ void GPU_increment(int *a, int N) {
  int i = threadIdx.x;
  if (i &lt; N) a[i] = a[i] + 1;
}
GPU_increment&lt;&lt;&lt;1, N&gt;&gt;&gt;(a, N);</code></pre></div>
  </div>
  <p class="small">The loop disappears: N threads each handle one index. <code>__global__</code> marks a <b>kernel</b>, a function that runs on the device but is called from host code such as <code>main()</code>. The <code>&lt;&lt;&lt;…&gt;&gt;&gt;</code> part is the <b>execution configuration</b>; calling it is a <b>kernel launch</b>. Hello world on the GPU is <code>cuda_hello&lt;&lt;&lt;1,1&gt;&gt;&gt;()</code>: one block of one thread.</p>
'''
TERMS[9] = terms([
 ('GPU', 'Graphics Processing Unit: a high-performance many-core processor with very high computation and data throughput.'),
 ('GPGPU', 'General Purpose computation on GPUs (since about 2006).'),
 ('Heterogeneous architecture', 'Combines different processor types, e.g. CPU plus GPU in a PC.'),
 ('SP / SM', 'Streaming Processor (one core, runs a thread) / Streaming Multiprocessor (group of SPs, runs a block).'),
 ('Thread block / grid', 'A group of threads sharing a block\'s shared memory / all the blocks of one kernel launch.'),
 ('Shared memory (GPU)', 'On-chip, readable and writable by all threads in one block, lives as long as the block.'),
 ('Global memory', 'Off-chip, seen by all threads and the host, lives for the whole application.'),
 ('Host / device', 'The CPU and its memory / the GPU and its own DRAM.'),
 ('Kernel', 'A function marked __global__ that runs on the GPU and is called from host code.'),
 ('Kernel launch', 'Calling a kernel with an execution configuration: kernel<<<blocks, threads per block>>>().'),
 ('OpenACC', 'Directive-based standard similar to OpenMP for CPUs, GPUs, FPGAs and DSPs.'),
 ('OpenCL', 'Framework and API for programs across heterogeneous platforms.'),
 ('CUDA', 'Nvidia\'s parallel computing platform and API for its GPUs.'),
])
BOSS[9] = qa('Why does a GPU beat a CPU on adding 1 to every element of a 10-million-element array, and what is the CUDA processing flow for it?',
 '''<p>Every element is independent and gets the same operation: fine-grained <b>data parallelism</b> (SIMD). A CPU has tens of cores; a GPU has hundreds to thousands of lightweight cores and wants thousands of threads, so each thread can take one element.</p>
 <ol><li>Copy the array from host memory to GPU memory.</li><li>The CPU launches the kernel.</li><li>The CUDA cores run it in parallel.</li><li>Copy the result back to host memory.</li></ol>''', 1) + \
 qa('In <code>cuda_hello&lt;&lt;&lt;1,1&gt;&gt;&gt;()</code>, what do <code>__global__</code> and <code>&lt;&lt;&lt;1,1&gt;&gt;&gt;</code> mean?',
 '''<p><code>__global__</code> marks a function that runs on the <b>device</b> (GPU) but can be called from host code: a <b>kernel</b>. <code>&lt;&lt;&lt;1,1&gt;&gt;&gt;</code> is the <b>execution configuration</b>: 1 block of 1 thread. Calling it this way is a <b>kernel launch</b>.</p>''', 2) + \
 qa('Threads in the same block need to share partial results quickly. Which GPU memory, and why not global memory?',
 '''<p><b>Shared memory</b>: on-chip, read/write, visible to all threads in the block, lifetime of the block. Global memory is visible to all, but it is <b>off-chip and not cached</b>, so much slower. Registers are faster still but private to one thread.</p>''', 3)

# ====================================================================== topic 10
VIS[10] = '''
  <h3>What OpenMP is</h3>
  <p class="small">An API for explicitly directing <b>multithreaded, shared-memory</b> parallelism (Open Multi-Processing). The underlying machine can be UMA or NUMA. It is <b>explicit, not automatic</b>: you control the parallelisation, which can be as simple as inserting directives into serial code or as complex as nested parallelism and locks.</p>
  <div class="two">
    <div><h4>Three components</h4><p><b>Compiler directives</b> (44), <b>runtime library routines</b> (35), <b>environment variables</b> (13). Versions on the slides: 5.0 (Nov 2018), 5.1 (Nov 2020).</p></div>
    <div><h4>Four goals</h4><p><b>Standardization</b> across shared-memory platforms; <b>lean and mean</b> (3 or 4 directives give significant parallelism); <b>ease of use</b> (parallelise incrementally, unlike message passing's all-or-nothing; coarse or fine grain); <b>portability</b> (C/C++ and Fortran; Unix, Linux, Windows).</p></div>
    <div><h4>Versus Pthreads and MPI</h4><p>Leaves work to the compiler and runtime system, needs compiler support, uses a high-level approach for simpler code, and allows <b>incremental parallelization</b> of existing serial code.</p></div>
  </div>
  <h3>Fork-join model</h3>
  <div class="cp"><figure>
    <div class="lane"><span>Master</span><span class="bar"><i class="a"></i><i class="a"></i><i class="a"></i><i class="a"></i><i class="a"></i><i class="a"></i><i class="a"></i><i class="a"></i></span></div>
    <div class="lane"><span>Team 1</span><span class="bar"><i class="z"></i><i class="z"></i><i class="b"></i><i class="b"></i><i class="z"></i><i class="z"></i><i class="b"></i><i class="z"></i></span></div>
    <div class="lane"><span>Team 2</span><span class="bar"><i class="z"></i><i class="z"></i><i class="b"></i><i class="b"></i><i class="z"></i><i class="z"></i><i class="b"></i><i class="z"></i></span></div>
    <div class="lane"><span>Team 3</span><span class="bar"><i class="z"></i><i class="z"></i><i class="b"></i><i class="b"></i><i class="z"></i><i class="z"></i><i class="b"></i><i class="z"></i></span></div>
    <figcaption>The <b>master thread</b> runs serially until a parallel region, <b>forks</b> a team, the team runs the region, then they synchronise and terminate (<b>join</b>), leaving only the master. The number of regions and threads is arbitrary. (Redrawn.)</figcaption></figure></div>
  <p class="small">Other features: <b>nested parallelism</b> and <b>dynamic threads</b> (implementations may or may not support them). OpenMP says nothing about parallel I/O, so threads writing one file is your problem.</p>
  <h3>The solution stack</h3>
  <div class="layers">
    <div class="l"><b>User layer</b><span>End user, application</span></div>
    <div class="l"><b>Programming layer</b><span>Directives and compiler, OpenMP library, environment variables</span></div>
    <div class="l"><b>System layer</b><span>OpenMP runtime library; OS support for shared memory and threading</span></div>
    <div class="l"><b>Hardware</b><span>Processors 1 to N on one shared address space</span></div>
  </div>
  <h3>The three parts in code</h3>
<pre class="code"><code>#include &lt;omp.h&gt;                                      /* runtime routines need this header */
#pragma omp parallel num_threads(thread_count)        /* sentinel  directive  [clauses] */
{                                                     /* structured block: run by every thread */
    int my_rank      = omp_get_thread_num();          /* runtime library routine */
    int thread_count = omp_get_num_threads();
}
/* shell: export OMP_NUM_THREADS=8                       environment variable */</code></pre>
  <p class="small">A <b>pragma</b> is a special preprocessor instruction. A <b>clause</b> modifies a directive. The <b>team</b> is the master plus the other threads (the slides call them slaves). Good practice: check for errors and compiler support. Fortran routines are not case sensitive; C/C++ ones are.</p>
  <h3>Clauses and variable scope</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Clause</th><th>Effect</th></tr></thead><tbody>
  <tr><th>if</th><td>Conditional parallelism (only one per parallel directive)</td></tr>
  <tr><th>num_threads</th><td>How many threads the directive creates</td></tr>
  <tr><th>shared(list)</th><td>All threads share one copy</td></tr>
  <tr><th>private(list)</th><td>Each thread gets its own copy; updates do not affect other threads</td></tr>
  <tr><th>firstprivate(list)</th><td>Private, but initialised with the value it had before the region</td></tr>
  <tr><th>lastprivate(list)</th><td>Private, and the original variable gets the final value when the region ends</td></tr>
  <tr><th>default(none) / default(shared)</th><td>Every variable's scope must be stated explicitly / variables are shared by default</td></tr>
  <tr><th>reduction(op: list)</th><td>Private copy per thread, combined with op into the shared variable at the end</td></tr></tbody></table></div>
  <p class="small"><b>Default scope:</b> variables declared before the parallel directive are <b>shared</b>; variables declared inside the block are <b>private</b>. The loop variable of a parallel for is private.</p>
  <h3>Reduction, from the trapezoidal rule</h3>
  <p class="small">The trapezoidal rule estimates the area under a curve. Using Foster's method: two task types (compute each trapezoid's area; add the areas). No communication while computing, but adding needs it. There are more trapezoids than cores, so each thread gets a contiguous block. Adding into a shared total is a critical section, and a <b>reduction</b> does it for you: the compiler splits iterations, each thread accumulates locally, and the results are combined automatically.</p>
  <p class="small"><b>Rules:</b> list variables must be named <b>scalars</b> (no arrays or structures) and shared in the enclosing context. Allowed forms: <code>x = x op expr</code>, <code>x = expr op x</code> (except subtraction), <code>x binop= expr</code>, <code>x++</code>, <code>++x</code>, <code>x--</code>, <code>--x</code>. Reductions on real numbers may not be associative, so floating-point results can differ slightly.</p>
  <h3>parallel for</h3>
  <div class="two">
    <div><h4>Rules</h4><p>Must be a <b>for</b> loop in <b>canonical form</b>: <code>for (init; test; incr)</code>. The index must be integer or pointer type, start/end/incr must be compatible and must not change during the loop, and only the increment expression may change the index.</p></div>
    <div><h4>Data dependences</h4><p>OpenMP compilers <b>do not check</b> for dependences. A loop where one iteration's result depends on another (<b>loop-carried dependence</b>) cannot in general be parallelised correctly. Look for variables updated by the loop body, or read/written in one iteration and written in another.</p></div>
  </div>
  <p class="small"><b>Sorting example:</b> bubble sort has a loop-carried dependence, so parallel for is not a universal fix. <b>Odd-even transposition sort</b> has more parallelism. Run times (s) for 1 to 4 threads: two <code>parallel for</code> directives 0.770, 0.453, 0.358, 0.305; two <code>for</code> directives inside one parallel region 0.732, 0.376, 0.294, 0.239. The <code>for</code> directive does <b>not</b> start a new team; it divides iterations among the existing team, which saves forking each phase.</p>
  <h3>Loop scheduling</h3>
  <p class="small">The <code>schedule</code> clause decides how iterations are divided among the team. The strips below are my own illustration with 4 threads (T0 to T3).</p>
  <div class="sched" aria-label="Illustration of static, dynamic and guided schedules">
    <div class="row"><b>static</b><span class="strip"><i class="t0" style="flex:1">T0</i><i class="t1" style="flex:1">T1</i><i class="t2" style="flex:1">T2</i><i class="t3" style="flex:1">T3</i><i class="t0" style="flex:1">T0</i><i class="t1" style="flex:1">T1</i><i class="t2" style="flex:1">T2</i><i class="t3" style="flex:1">T3</i></span></div>
    <div class="row"><b>dynamic</b><span class="strip"><i class="t2" style="flex:1">T2</i><i class="t0" style="flex:1">T0</i><i class="t3" style="flex:1">T3</i><i class="t0" style="flex:1">T0</i><i class="t1" style="flex:1">T1</i><i class="t0" style="flex:1">T0</i><i class="t2" style="flex:1">T2</i><i class="t3" style="flex:1">T3</i></span></div>
    <div class="row"><b>guided</b><span class="strip"><i class="t1" style="flex:8">T1</i><i class="t0" style="flex:4">T0</i><i class="t1" style="flex:2">T1</i><i class="t0" style="flex:1">T0</i><i class="t1" style="flex:.6"></i><i class="t0" style="flex:.4"></i></span></div>
  </div>
  <div class="tbl-wrap"><table><thead><tr><th>Type</th><th>How iterations are handed out</th></tr></thead><tbody>
  <tr><th>static</th><td>Chunks of size chunk assigned to threads <b>before</b> the loop, round-robin. No chunk given: split evenly and contiguously.</td></tr>
  <tr><th>dynamic</th><td>Chunks assigned at <b>run time</b>: a thread that finishes a chunk asks for another. Default chunk 1.</td></tr>
  <tr><th>guided</th><td>Like dynamic, but the block size <b>shrinks</b>: first block ∝ iterations / threads, later ones ∝ remaining iterations / threads. chunk = minimum block size (default 1). Compilers differ in how they implement it.</td></tr>
  <tr><th>runtime</th><td>Decided at run time by the <code>OMP_SCHEDULE</code> environment variable. Specifying a chunk size is illegal.</td></tr>
  <tr><th>auto</th><td>Left to the compiler and/or runtime system.</td></tr></tbody></table></div>
  <p class="small"><b>Guided example from the slides</b> (trapezoidal rule, iterations 1 to 9999, two threads): chunk sizes 5000, 2500, 1250, 625, 312, 156, 78, 39, 20, 10, 5, 2, 1, 1. Each is about half of what remains. <b>Which schedule?</b> Each iteration costs about the same: the default static split is likely best. Cost rises or falls linearly: static with small chunks. Cost unknown in advance: try options with <code>schedule(runtime)</code> and different <code>OMP_SCHEDULE</code> values.</p>
  <h3>Mutual exclusion and barriers</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Mechanism</th><th>Use it for</th><th>Speed</th></tr></thead><tbody>
  <tr><th>atomic</th><td>A critical section that is a <b>single C assignment</b></td><td>Potentially the fastest</td></tr>
  <tr><th>critical</th><td>Any block: mutually exclusive access by all threads</td><td>Next</td></tr>
  <tr><th>lock</th><td>When exclusion is needed for a <b>data structure</b> rather than a block of code (lock, then unlock)</td><td>Reserve for that case</td></tr></tbody></table></div>
  <p class="small"><b>Caveats:</b> do not mix kinds of mutual exclusion on one critical section (wrong results); there is no fairness guarantee (starvation); nesting exclusion constructs can deadlock. <b>Barrier</b> (<code>#pragma omp barrier</code>): every thread waits until the whole team arrives; all threads or none must execute it, in the same sequence of work-sharing and barrier regions. The producer-consumer example uses a shared message queue: enqueue is a critical section, only the owner dequeues, and a done function detects termination. False sharing and thread safety (Topic 7) apply here too.</p>
'''
TERMS[10] = terms([
 ('OpenMP', 'An API (directives, runtime routines, environment variables) for multithreaded shared-memory parallelism.'),
 ('Fork-join', 'The master forks a team at a parallel region; at the end the team joins and only the master continues.'),
 ('Pragma / directive', '#pragma omp directive [clauses]: a preprocessor instruction that needs compiler support.'),
 ('Clause', 'Modifies a directive, e.g. num_threads, private, reduction.'),
 ('Team', 'The threads running a parallel block: master plus the others.'),
 ('Incremental parallelization', 'Parallelise a serial program step by step instead of all at once.'),
 ('private / shared', 'Each thread has its own copy / all threads use one copy.'),
 ('firstprivate / lastprivate', 'Private copy initialised from before the region / final value copied out after it.'),
 ('Reduction', 'Repeatedly apply one binary operator to get a single result; private copies are combined at the end.'),
 ('Canonical form', 'for (init-expr; test-expr; incr-expr): the only loops parallel for accepts.'),
 ('Loop-carried dependence', 'One iteration uses a result of another, so the loop cannot simply be split.'),
 ('static / dynamic / guided', 'Chunks fixed before the loop / handed out on request / handed out with shrinking size.'),
 ('atomic vs critical', 'atomic protects one assignment and is fastest; critical protects any block.'),
])
BOSS[10] = qa('Explain the fork-join model and why OpenMP makes incremental parallelization easy compared with Pthreads or MPI.',
 '''<p>Every OpenMP program starts as one <b>master thread</b>. At a <code>#pragma omp parallel</code> region it <b>forks</b> a team; the team runs the block; at the end they synchronise and terminate (<b>join</b>), leaving the master. You can therefore take a serial program and add a pragma to one hot loop at a time, keeping the rest serial. With Pthreads you write the thread functions, create and join each thread yourself; message-passing libraries need an all-or-nothing rewrite.</p>''', 1) + \
 qa('Would <code>#pragma omp parallel for</code> work on <code>for (i = 1; i &lt; n; i++) a[i] = a[i-1] + b[i];</code>? Why, and does the compiler warn you?',
 '''<p>No. Iteration i reads <code>a[i-1]</code>, written by iteration i−1: a <b>loop-carried dependence</b>. If iterations are split across threads, a thread may read a[i−1] before it is computed. OpenMP compilers <b>do not check</b> for dependences, so you get no warning, just wrong results.</p>''', 2) + \
 qa('Loop iterations get more expensive as i grows, and you do not know the costs exactly. Which schedule options would you consider? And which mutual exclusion for <code>count++</code>?',
 '''<ul><li>Cost changes roughly linearly: the slides suggest <b>static with small chunks</b>, so each thread gets a mix of cheap and expensive iterations. <b>dynamic</b> or <b>guided</b> also balance load at run time.</li>
 <li>If the costs are really unknown, use <code>schedule(runtime)</code> and try different <code>OMP_SCHEDULE</code> values.</li>
 <li><code>count++</code> is a single assignment, so use <code>#pragma omp atomic</code>, potentially the fastest. (A reduction clause is even better if count is a loop total.)</li></ul>''', 3)

# ====================================================================== topic 11
VIS[11] = '''
  <h3>What virtualization means</h3>
  <p class="small">Running multiple operating systems on a single physical system that share its hardware: <b>one computer hosting the appearance of many</b>. Physical resources become a pool from which virtual resources are allocated, which improves IT throughput and cost and puts the underused power of multi-core machines to work. The idea is older and wider: virtual memory, virtual time (buffering), virtual hardware, desktops, disks, worlds.</p>
  <h3>Kinds of virtualization products</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Kind</th><th>How it works</th><th>Examples from the slides</th></tr></thead><tbody>
  <tr><th>Hosted (host OS / guest OS)</th><td>A virtualization package runs on top of a normal OS</td><td>VMware Server (small environments), Oracle VirtualBox (adjustable video memory, RDP, snappy)</td></tr>
  <tr><th>Hypervisor (bare metal)</th><td>Installed straight on the hardware; OSes go on top (VM zero)</td><td>VMware ESXi (32 MB footprint, managed via DCUI and remote APIs), Citrix Xen (fast from 4.0, template engine), Microsoft Hyper-V</td></tr>
  <tr><th>Emulation</th><td>Mimics a particular hardware type for an OS, whatever the host. <b>Slow</b></td><td>Bochs (x86 emulator), QEMU, MS Virtual PC and Virtual Server; e.g. SPARC Solaris on a non-SPARC machine</td></tr>
  <tr><th>Kernel-level</th><td>Each VM boots its own kernel (root file system)</td><td>KVM (modified QEMU using processor virtualization extensions), User Mode Linux (in Linux since 2.6)</td></tr>
  <tr><th>Shared kernel (OS-level, container-based)</th><td>Uses Unix/Linux's ability to share the kernel with other processes; <code>chroot</code></td><td>Solaris zones, OpenVZ</td></tr></tbody></table></div>
  <h3>The hypervisor</h3>
  <div class="two">
    <div><h4>What it is</h4><p>Also called a <b>virtual machine manager/monitor (VMM)</b>: a program that lets several OSes share one host. Each guest seems to own the processor, memory and other resources, but the hypervisor controls them, allocates what each needs in turn, and stops guests (virtual machines) from disrupting each other. A <b>VM</b> is an isolated runtime environment: guest OS plus applications.</p></div>
    <div><h4>Its roles</h4><p>Isolating and emulating resources: <b>CPU</b> (scheduling VMs), <b>memory</b> (managing it), <b>I/O</b> (emulating devices), <b>networking</b>, and <b>managing VMs</b>. The slide groups them: CPU and memory "push to hardware / pre-allocation", I/O "remove", networking and management "push to side".</p></div>
    <div><h4>Five benefits</h4><p><b>Cost</b> reduction through sharing; <b>isolation</b> (as if physically separate); <b>encapsulation</b> of a complete environment; <b>hardware independence</b>; <b>portability</b> (migrate VMs between hosts).</p></div>
  </div>
  <h3>Virtualization in the cloud: provisioning a VM</h3>
  <p class="small">Cloud computing goes one step further: you do not own the hardware, you rent virtual servers, choose their OS and software, start or stop them within minutes and pay only for use (Topic 2). The <b>management environment</b> (with the cloud management system at its heart) handles image management, provisioning, billing, accounting and metering; the <b>managed environment</b> is the customer pool of physical and virtual servers.</p>
  <ol class="steps-h">
    <li><span>The user logs on to the cloud portal and requests a VM.</span></li>
    <li><span>The request manager intercepts it and forwards it to the management environment.</span></li>
    <li><span>The management environment applies provisioning logic to create a VM from the available physical servers.</span></li>
    <li><span>External storage from a storage area network (SAN) is attached, in addition to local storage.</span></li>
    <li><span>The user is notified and takes full control, reaching the VM over the Internet through its public IP (e.g. SSH).</span></li>
  </ol>
  <h3>Docker: lighter than a VM</h3>
  <p class="small">Docker is an open-source project that automates deploying applications inside <b>software containers</b>, adding a layer of abstraction over operating-system-level virtualization on Linux. Like a shipping container, the box is always the same whatever is inside: "Build, Ship and Run Any App, Anywhere". Built on libvirt, LXC (Linux containers: isolated Linux systems on one host) and a <b>layered file system</b>.</p>
  <div class="vm2" aria-label="Docker containers compared with virtual machines">
    <figure><div class="r"><span>App A</span><span>App B</span></div><div class="r"><span>Bins/Libs</span><span>Bins/Libs</span></div><div class="r"><span class="k">Docker Engine</span></div><div class="r"><span class="hw">Host OS</span></div><div class="r"><span class="hw">Server</span></div><figcaption>Containers</figcaption></figure>
    <figure><div class="r"><span>App A</span><span>App B</span></div><div class="r"><span>Bins/Libs</span><span>Bins/Libs</span></div><div class="r"><span>Guest OS</span><span>Guest OS</span></div><div class="r"><span class="k">Hypervisor</span></div><div class="r"><span class="hw">Host OS</span></div><div class="r"><span class="hw">Server</span></div><figcaption>Virtual machines</figcaption></figure>
  </div>
  <p class="small">Redrawn from the slide. <b>My reading:</b> each VM carries a whole guest OS, while containers share the host's OS kernel through the Docker engine, so they are smaller and start faster.</p>
  <div class="two">
    <div><h4>Image</h4><p>A <b>persisted snapshot</b> that can be run. Commands: <code>images</code>, <code>run</code>, <code>tag</code>, <code>pull</code>, <code>rmi</code>. A <b>Dockerfile</b> builds images automatically and can be versioned in Git; Docker Hub is the public image repository and can build from Dockerfiles on GitHub.</p></div>
    <div><h4>Container</h4><p>A <b>runnable instance</b> of an image. Commands: <code>ps</code> (<code>-a</code> includes stopped), <code>top</code>, <code>start</code>, <code>stop</code>, <code>pause</code>, <code>rm</code>, and <code>commit</code> to turn a container's new state into a new image.</p></div>
  </div>
<pre class="code"><code>docker run ubuntu echo Hello World           # ad-hoc container from the ubuntu image
docker run -ti -v /hostLog:/log ubuntu       # mount a host folder as a volume
docker run -p 5000:5000 flask:v0             # publish container port 5000 on the host
docker run -ti --link containerName:alias ubuntu   # link to another container

FROM python:3-alpine                         # Dockerfile from the Flask demo
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]</code></pre>
  <p class="small"><b>History:</b> open source March 2013, Red Hat collaboration September 2013, JAX Innovation Award 2014; runs on many Linux distributions and clouds (EC2, Google Compute Engine), with Windows Server integration announced in October 2014. <b>Use cases:</b> development environments, integration-test environments, quick software evaluation, microservices, multi-tenancy, and one execution environment from dev to test to prod.</p>
  <h3>Kubernetes: containers at scale</h3>
  <p class="small">Apps are broken from a <b>monolith</b> into many containers. With tens to thousands of containers on many VMs, how do you deploy, scale, restart and manage them? A container cluster handles management, metrics, health checks, security, hardware abstraction, networking, scheduling, scaling, deployment, rollbacks, zero-downtime (blue-green) and service discovery. <b>Kubernetes ("K8s")</b> grew out of Google's internal Borg, was open-sourced around 2014, and is now the most popular container cluster.</p>
  <div class="two">
    <div><h4>Control plane (server)</h4><p>API server, scheduler, controllers, etcd (the store), cloud integration.</p></div>
    <div><h4>Nodes (clients)</h4><p>Kubelet, kube-proxy, cAdvisor, container runtime.</p></div>
    <div><h4>Talking to it</h4><p>Hit the REST API directly or use <b>kubectl</b>: <code>get</code>, <code>apply</code>, <code>create</code>, <code>delete</code>, <code>describe</code>, <code>expose</code>, <code>edit</code>, <code>patch</code>, <code>rollout status/undo</code>.</p></div>
  </div>
  <div class="tbl-wrap"><table><thead><tr><th>Object</th><th>What it is</th></tr></thead><tbody>
  <tr><th>Namespace</th><td>Divides a cluster into scoped "virtual clusters" (e.g. one per team with a resource quota). Defaults: default, kube-system, kube-public.</td></tr>
  <tr><th>Pod</th><td>The fundamental work unit: one or more containers that share storage and network (localhost) and always run on the same node.</td></tr>
  <tr><th>Label</th><td>Key/value tags (env: prod, release: canary), not unique, used by selectors to pick objects.</td></tr>
  <tr><th>Deployment</th><td>Higher-level object that manages pods: deployment, scaling, updates (for stateless apps; through ReplicaSets). Others: StatefulSets (databases), DaemonSets (agents), Jobs and CronJobs.</td></tr>
  <tr><th>Service</th><td>A stable endpoint that load-balances to healthy pods chosen by labels. Types: <b>ClusterIP</b> (cluster-internal IP), <b>NodePort</b> (each node's IP at a static port), <b>LoadBalancer</b> (external load balancer routing to NodePort and ClusterIP).</td></tr>
  <tr><th>ConfigMap / Secret</th><td>External config stored in etcd: hostnames and parameters / base64-encoded, encrypted passwords and credentials. Used as env vars or mounted volumes.</td></tr>
  <tr><th>Volume / PV / PVC</th><td>Storage tied to a pod's lifecycle / a persistent volume offered to the cluster / a claim that an app needs, e.g. 10 Gi, matched by a controller.</td></tr>
  <tr><th>Helm</th><td>A Kubernetes "package manager" (like apt-get): charts, e.g. <code>helm install stable/wordpress</code>.</td></tr></tbody></table></div>
'''
TERMS[11] = terms([
 ('Virtualization', 'Running multiple OSes on one physical system that share its hardware; one computer appears as many.'),
 ('Virtual machine (VM)', 'An isolated runtime environment: a guest OS and its applications.'),
 ('Hypervisor / VMM', 'Program that lets several OSes share one host, allocating resources and keeping guests apart.'),
 ('Bare-metal hypervisor', 'Installed directly on the hardware, e.g. VMware ESXi, Xen, Hyper-V.'),
 ('Emulation', 'Mimicking another hardware type for an OS (Bochs, QEMU). Slow.'),
 ('Shared-kernel virtualization', 'OS-level, container-based: processes share the host kernel (chroot, Solaris zones, OpenVZ).'),
 ('Docker', 'Open-source tool that deploys apps in containers using OS-level virtualization on Linux.'),
 ('Image / container', 'Persisted snapshot that can be run / a runnable instance of an image.'),
 ('Dockerfile', 'Build script that creates an image automatically.'),
 ('Kubernetes (K8s)', 'Container cluster manager from Google\'s Borg: control plane plus nodes.'),
 ('Pod', 'The basic Kubernetes unit: one or more containers sharing storage and network on one node.'),
 ('Deployment / Service', 'Manages and scales a set of pods / a stable, load-balanced endpoint for them.'),
 ('Namespace', 'A scoped "virtual cluster" inside one Kubernetes cluster.'),
])
BOSS[11] = qa('Compare a virtual machine and a Docker container using the slide\'s stack diagram. When would you still choose a VM?',
 '''<p><b>VM stack:</b> server, host OS, hypervisor, then each app gets its own <b>guest OS</b> and bins/libs. <b>Container stack:</b> server, host OS, Docker engine, then each app has only its bins/libs and shares the host kernel.</p>
 <p>So containers are lighter and quicker to start (my reading of the diagram). A VM is the choice when you need a <b>different OS</b> or full isolation as if on separate hardware, the isolation and encapsulation benefits on the slides. (When to choose which is my own reasoning; the slides do not state it.)</p>''', 1) + \
 qa('Walk through what happens when a user asks a public cloud for a new VM.',
 '''<ol><li>The user logs on to the cloud portal and requests a VM.</li><li>The request manager intercepts it and forwards it to the management environment.</li><li>Provisioning logic creates the VM on available physical servers.</li><li>External SAN storage is attached as well as local storage.</li><li>The user is notified and gains full control, reaching the VM by its public IP (e.g. SSH).</li></ol>''', 2) + \
 qa('A Flask app runs in 2 replica pods. Which Kubernetes objects keep it running and reachable from the internet, and why is a pod IP not enough?',
 '''<p>A <b>Deployment</b> (replicas: 2) creates and manages the pods, scales them and rolls out updates. Each pod gets an <b>ephemeral cluster-internal IP</b> that changes when pods are replaced, so clients need a <b>Service</b>: a stable endpoint that load-balances to healthy pods selected by <b>labels</b> (app: flask-helloworld). For internet access use type <b>LoadBalancer</b> (port 80 to targetPort 5000 in the slide example).</p>''', 3)
