# 01 - Introduction

> Summary of lecture 01 of Principles of Artificial Intelligence. Not official material.

## What "AI" means
Today the label "AI" is stuck on almost any program that acts automatically, and it is often used as a synonym for machine learning or deep learning. The field has gone through repeated cycles of hype and disappointment since it began.

The core question is what a machine would need in order to behave intelligently - which raises the harder question of what intelligence is. Turing sidestepped a definition with the *imitation game* (Turing test): if a judge cannot tell the machine from a human in conversation, call it intelligent.

> **Definition (strong AI).** Artificial *general* intelligence: one system that can handle many different problems, possibly with self-awareness. Related claim: the mind itself is a program (computational theory of mind).

> **Definition (weak AI).** Getting computers to solve specific problems that humans currently still do better.

The "general" part matters: a program that is superhuman at Go is useless outside its board. Searle's *Chinese room* argument attacks strong AI: simulating understanding is not the same as understanding, just as a simulated storm does not make anyone wet.

AI has always been the frontier of computing, and many everyday programming ideas came out of AI work and Lisp: conditionals (if/then/else), recursion, garbage collection, dynamic typing, first-class functions and closures, IDEs and time sharing.

## A short history
| Period | What happened |
|---|---|
| Roots | Logic from Aristotle to Boole and Frege; Hilbert's program; Gödel showed not all of mathematics can be formalised, but Turing machines and lambda calculus can mechanise deduction |
| 1943-1950 | First artificial neuron model computing logic; the Turing test paper |
| 1956 | Dartmouth summer project: the founding event, where the name "Artificial Intelligence" was coined |
| 1955-1970 | Early wins: Logic Theorist proves theorems, the perceptron, the ELIZA chatbot, the SHRDLU blocks world driven by natural language |
| ~1966-1973 | First AI winter: machine-translation funding stopped, the XOR critique of perceptrons, UK research funding cut |
| 1970s | Quiet progress: reverse-mode automatic differentiation and backpropagation; frames (later inheritance in OOP) |
| 1980s | Boom of expert systems and Lisp machines; Japan's fifth-generation project |
| 1987 | Bust: cheap general-purpose CPUs beat Lisp machines, expert systems prove brittle, hundreds of AI firms close |
| 2006-today | Deep learning: pretraining deep nets, AlexNet wins ImageNet in 2012, driven by big data and GPUs/TPUs |

### People and reports
| Name | Known for |
|---|---|
| John McCarthy | organised the Dartmouth project, named the field, created Lisp, proposed if/then/else and recursion for ALGOL 60 |
| McCulloch and Pitts (1943) | first mathematical model of a neuron |
| Marvin Minsky | built an early neural network, co-wrote the XOR critique of perceptrons, frames |
| Arthur Samuel | the term "machine learning" |
| Claude Shannon | information theory; like Simon, Nash and Solomonoff, a guest at Dartmouth |
| ALPAC report (1966) | ended the US money for machine translation |
| Lighthill report (1973) | led to the end of most AI research in the UK |
| Hinton, LeCun, Bengio | Turing Award for deep learning |

> **Note (why the winters came).** Too little computing power and memory; commonsense knowledge is extremely hard to encode (the *knowledge acquisition bottleneck*); and *Moravec's paradox* - abstract tasks like chess are easy for computers while a toddler's perception and movement are hard.

> **Mistake.** Trusting confident timelines. Early pioneers repeatedly predicted human-level AI "within a decade or two"; such predictions have kept missing.

Modern concerns include text generators used for fake news, deepfakes, and the safety of self-driving cars.

## Applications
- **Natural language processing:** dialogue systems, summarisation, translation, speech recognition and synthesis, web search, question answering, spam filters.
- **Computer vision:** object and face recognition, image classification and search, OCR, defect detection, tracking pedestrians and cars, medical imaging.
- **Games:** a classic benchmark area.

> **Example (chess, 1997).** Deep Blue beat the world champion using alpha-beta search on custom parallel hardware, looking about 6-8 moves deep, with an evaluation function partly tuned from thousands of games plus a hand-made opening book.

> **Example (Go, 2016).** Go branches far more than chess (about 250 vs 35 moves per position), so plain alpha-beta fails. AlphaGo combined *Monte Carlo Tree Search* (estimate a node's value from many random playouts) with deep networks that score positions and propose moves.

## Course map
**Part I - Search:** local search (numerical optimisation, training NNs), backtracking (puzzles, logic programming), graph search with BFS, DFS and A* (path-finding in games), adversarial search with minimax and alpha-beta (board games), evolutionary algorithms (e.g. neuroevolution).

**Part II - Learning:** supervised learning (e.g. speech recognition), unsupervised learning (e.g. clustering search results), and briefly reinforcement learning (e.g. robots sorting products). The practicals implement these ideas in Python.

## In one minute
- "AI" is an overloaded word; the field alternates between hype and winters.
- Strong AI = general (maybe conscious) intelligence; weak AI = solving specific hard tasks.
- The Turing test avoids defining intelligence by testing indistinguishability from a human.
- Founded at Dartmouth in 1956; winters caused by weak hardware, the commonsense bottleneck and overpromising.
- Deep learning took off after 2006/2012 thanks to data and GPUs.
- Games are a classic testbed: alpha-beta for chess, MCTS plus neural nets for Go.
- The course covers search first, then machine learning.
