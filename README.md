# 🧩 Principles of Artificial Intelligence — Course Materials

<p align="center">
  <img alt="University: ELTE" src="https://img.shields.io/badge/University-ELTE-1F4E79?style=for-the-badge">
  <img alt="Program: MSc Autonomous Systems and Intelligent Robots (EIT Digital)" src="https://img.shields.io/badge/Program-MSc%20Autonomous%20Systems%20and%20Intelligent%20Robots%20%28EIT%20Digital%29-1F4E79?style=for-the-badge">
  <img alt="Semester: 1" src="https://img.shields.io/badge/Semester-1-6A1B9A?style=for-the-badge">
  <img alt="Summaries: 24" src="https://img.shields.io/badge/Summaries-24-B26A00?style=for-the-badge">
  <img alt="Status: Completed" src="https://img.shields.io/badge/Status-Completed-2E7D32?style=for-the-badge">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&amp;logo=python&amp;logoColor=white">
  <img alt="NumPy" src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&amp;logo=numpy&amp;logoColor=white">
  <img alt="pandas" src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&amp;logo=pandas&amp;logoColor=white">
  <img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-E8730C?style=for-the-badge&amp;logo=scikitlearn&amp;logoColor=white">
  <img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&amp;logo=pytorch&amp;logoColor=white">
  <img alt="TensorFlow" src="https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&amp;logo=tensorflow&amp;logoColor=white">
  <img alt="Keras" src="https://img.shields.io/badge/Keras-D00000?style=for-the-badge&amp;logo=keras&amp;logoColor=white">
  <img alt="spaCy" src="https://img.shields.io/badge/spaCy-09A3D5?style=for-the-badge&amp;logo=spacy&amp;logoColor=white">
  <img alt="Matplotlib" src="https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge">
  <img alt="Jupyter" src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&amp;logo=jupyter&amp;logoColor=white">
</p>

> **Lecture summaries, practice summaries, homework and exam practice for the course Principles of Artificial Intelligence, sorted class by class.** Made for students who take this course now, prepare for the exam, or want to learn the topic on their own.

---

## 📖 Table of Contents

- [📚 About the Course](#-about-the-course)
- [🧠 Topics Covered](#-topics-covered)
- [📅 Class by Class](#-class-by-class)
- [📂 Repository Structure](#-repository-structure)
- [🚀 Getting Started](#-getting-started)
- [📌 Notes](#-notes)
- [🔗 External Resources](#-external-resources)
- [📜 Disclaimer](#-disclaimer)
- [🌟 Star This Repo](#-star-this-repo)

---

## 📚 About the Course

| Detail | Info |
|---|---|
| **🏫 University** | Eötvös Loránd University (ELTE), Budapest |
| **🎓 Program** | MSc Autonomous Systems and Intelligent Robots (EIT Digital) |
| **📆 Semester** | 1 |
| **📘 Lectures** | 13 summaries (PDF and Markdown) |
| **📝 Practices** | 11 summaries (PDF and Markdown) |
| **🏠 Homework** | 3 files in [`homework/`](homework) |
| **🧾 Exams** | 6 files in [`exams/`](exams) |
| **🧰 Tools** | Python, NumPy, pandas, scikit-learn, PyTorch, TensorFlow, Keras, spaCy, Matplotlib, Jupyter |

Semester 1 course of the MSc on the foundations of artificial intelligence. The first half is about search: how to describe a problem as states and steps, and how to solve it with local search, backtracking, graph search, game trees and evolutionary algorithms. The second half is about learning from data: neural networks, machine learning experiments, text processing with word embeddings and recurrent networks, and unsupervised learning.

🎯 In this course we learned to turn a problem into a search or a learning task, choose a fitting algorithm, write it in Python and test how good it is.

---

## 🧠 Topics Covered

- **State-space model** — states, operators, start and goal, and the problem as a graph
- **Local search** — hill climbing, tabu search and simulated annealing
- **Backtracking** — depth-first solutions, n-queens and how to cut dead ends early
- **Graph search** — breadth-first, depth-first, uniform-cost and A* with heuristics
- **Two-player games** — game trees, minimax and alpha-beta pruning
- **Evolutionary algorithms** — selection, recombination, mutation and replacement
- **Neural networks** — layers, activations, loss functions and gradient descent, in NumPy and TensorFlow
- **Machine learning experiments** — data exploration, cross-validation, confusion matrix and tuning
- **Text processing** — bag of words, TF-IDF, word embeddings, GRU and LSTM networks
- **Unsupervised learning** — k-means, topic models, PCA and autoencoders

---

## 📅 Class by Class

The number of a class is also the number at the start of the file names, so every file with `01-` belongs to class 1.

| Class | Lecture | Practice |
|:---:|---|---|
| **01** | [Introduction](<lectures/01-introduction.pdf>) | [Introduction: Python Basics](<practices/01-introduction.pdf>) |
| **02** | [State-Space Model](<lectures/02-state-space-model.pdf>) | [State-Space Model: Advanced Python](<practices/02-state-space-model.pdf>) |
| **03** | [Local Search](<lectures/03-local-search.pdf>) | [Local Search: the Sliding Puzzle](<practices/03-local-search.pdf>) |
| **04** | [Backtracking](<lectures/04-backtracking.pdf>) | [Backtracking: the N-Queens Puzzle](<practices/04-backtracking.pdf>) |
| **05** | [Graph Search](<lectures/05-graph-search.pdf>) | [Graph Search: the Cat in the Labyrinth](<practices/05-graph-search.pdf>) |
| **06** | [Two-Player Games](<lectures/06-two-player-games.pdf>) | [Two-Player Games: Minimax and Alpha-Beta](<practices/06-two-player-games.pdf>) |
| **07** | [Evolutionary Algorithms](<lectures/07-evolutionary-algorithms.pdf>) | [Evolutionary Algorithms: 8 Queens by Evolution](<practices/07-evolutionary-algorithms.pdf>) |
| **08** | [Introduction to Neural Networks](<lectures/08-introduction-to-neural-networks.pdf>) | – |
| **09** | [Neural Networks in TensorFlow](<lectures/09-neural-networks-in-tensorflow.pdf>) | [Neural Networks in TensorFlow](<practices/09-neural-networks-in-tensorflow.pdf>) |
| **10** | [Machine Learning Experiments](<lectures/10-machine-learning-experiments.pdf>) | [Machine Learning Experiments](<practices/10-machine-learning-experiments.pdf>) |
| **11** | [NLP: Document Classification and Embeddings](<lectures/11-nlp-document-classification-and-embeddings.pdf>) | [NLP: Document Classification and Embeddings](<practices/11-nlp-document-classification-and-embeddings.pdf>) |
| **12** | [NLP with RNNs](<lectures/12-nlp-with-rnns.pdf>) | [NLP with RNNs: Song Lyrics](<practices/12-nlp-with-rnns.pdf>) |
| **13** | [Unsupervised Learning](<lectures/13-unsupervised-learning.pdf>) | – |

---

## 📂 Repository Structure

Click a name to open it. ✅ is in this repository, 🔒 is not included.

<details>
<summary><b>Open the file tree</b> (61 lines)</summary>

<pre>
<b>Principles of Artificial Intelligence/</b>
│
├── ✅ <a href="README.md">README.md</a>
│
├── <b>lectures/</b>  <i>13 summaries (PDF + md) + notes and code</i>
│   ├── ✅ <a href="lectures/01-introduction.pdf">01-introduction</a>  (<a href="lectures/01-introduction.md">md</a>)
│   ├── ✅ <a href="lectures/01-introduction-notes.pdf">01-introduction-notes.pdf</a>
│   ├── ✅ <a href="lectures/02-state-space-model.pdf">02-state-space-model</a>  (<a href="lectures/02-state-space-model.md">md</a>)
│   ├── ✅ <a href="lectures/02-state-space-model-notes.pdf">02-state-space-model-notes.pdf</a>
│   ├── ✅ <a href="lectures/03-local-search.pdf">03-local-search</a>  (<a href="lectures/03-local-search.md">md</a>)
│   ├── ✅ <a href="lectures/03-local-search-notes.pdf">03-local-search-notes.pdf</a>
│   ├── ✅ <a href="lectures/03-local-search-queens.py">03-local-search-queens.py</a>
│   ├── ✅ <a href="lectures/04-backtracking.pdf">04-backtracking</a>  (<a href="lectures/04-backtracking.md">md</a>)
│   ├── ✅ <a href="lectures/04-backtracking-coloring.py">04-backtracking-coloring.py</a>
│   ├── ✅ <a href="lectures/04-backtracking-notes.pdf">04-backtracking-notes.pdf</a>
│   ├── ✅ <a href="lectures/05-graph-search.pdf">05-graph-search</a>  (<a href="lectures/05-graph-search.md">md</a>)
│   ├── ✅ <a href="lectures/05-graph-search-notes.pdf">05-graph-search-notes.pdf</a>
│   ├── ✅ <a href="lectures/06-two-player-games.pdf">06-two-player-games</a>  (<a href="lectures/06-two-player-games.md">md</a>)
│   ├── ✅ <a href="lectures/06-two-player-games-notes.pdf">06-two-player-games-notes.pdf</a>
│   ├── ✅ <a href="lectures/07-evolutionary-algorithms.pdf">07-evolutionary-algorithms</a>  (<a href="lectures/07-evolutionary-algorithms.md">md</a>)
│   ├── ✅ <a href="lectures/07-evolutionary-algorithms-notes.pdf">07-evolutionary-algorithms-notes.pdf</a>
│   ├── ✅ <a href="lectures/07-evolutionary-algorithms-sat.py">07-evolutionary-algorithms-sat.py</a>
│   ├── ✅ <a href="lectures/08-introduction-to-neural-networks.pdf">08-introduction-to-neural-networks</a>  (<a href="lectures/08-introduction-to-neural-networks.md">md</a>)
│   ├── ✅ <a href="lectures/09-neural-networks-in-tensorflow.pdf">09-neural-networks-in-tensorflow</a>  (<a href="lectures/09-neural-networks-in-tensorflow.md">md</a>)
│   ├── ✅ <a href="lectures/10-machine-learning-experiments.pdf">10-machine-learning-experiments</a>  (<a href="lectures/10-machine-learning-experiments.md">md</a>)
│   ├── ✅ <a href="lectures/11-nlp-document-classification-and-embeddings.pdf">11-nlp-document-classification-and-embeddings</a>  (<a href="lectures/11-nlp-document-classification-and-embeddings.md">md</a>)
│   ├── ✅ <a href="lectures/12-nlp-with-rnns.pdf">12-nlp-with-rnns</a>  (<a href="lectures/12-nlp-with-rnns.md">md</a>)
│   └── ✅ <a href="lectures/13-unsupervised-learning.pdf">13-unsupervised-learning</a>  (<a href="lectures/13-unsupervised-learning.md">md</a>)
│
├── <b>practices/</b>  <i>11 summaries (PDF + md) + notes and code</i>
│   ├── ✅ <a href="practices/01-introduction.pdf">01-introduction</a>  (<a href="practices/01-introduction.md">md</a>)
│   ├── ✅ <a href="practices/02-state-space-model.pdf">02-state-space-model</a>  (<a href="practices/02-state-space-model.md">md</a>)
│   ├── ✅ <a href="practices/03-local-search.pdf">03-local-search</a>  (<a href="practices/03-local-search.md">md</a>)
│   ├── ✅ <a href="practices/03-to-07-search-exercises">03-to-07-search-exercises/</a>  <i>41 files</i>
│   ├── ✅ <a href="practices/04-backtracking.pdf">04-backtracking</a>  (<a href="practices/04-backtracking.md">md</a>)
│   ├── ✅ <a href="practices/04-backtracking-maze-by-hand-start-m-goal-d-notes.pdf">04-backtracking-maze-by-hand-start-m-goal-d-notes.pdf</a>
│   ├── ✅ <a href="practices/04-backtracking-maze-by-hand-start-p-goal-a-notes.pdf">04-backtracking-maze-by-hand-start-p-goal-a-notes.pdf</a>
│   ├── ✅ <a href="practices/05-graph-search.pdf">05-graph-search</a>  (<a href="practices/05-graph-search.md">md</a>)
│   ├── ✅ <a href="practices/06-two-player-games.pdf">06-two-player-games</a>  (<a href="practices/06-two-player-games.md">md</a>)
│   ├── ✅ <a href="practices/07-evolutionary-algorithms.pdf">07-evolutionary-algorithms</a>  (<a href="practices/07-evolutionary-algorithms.md">md</a>)
│   ├── ✅ <a href="practices/09-neural-networks-in-tensorflow.pdf">09-neural-networks-in-tensorflow</a>  (<a href="practices/09-neural-networks-in-tensorflow.md">md</a>)
│   ├── ✅ <a href="practices/10-machine-learning-experiments.pdf">10-machine-learning-experiments</a>  (<a href="practices/10-machine-learning-experiments.md">md</a>)
│   ├── ✅ <a href="practices/11-nlp-document-classification-and-embeddings.pdf">11-nlp-document-classification-and-embeddings</a>  (<a href="practices/11-nlp-document-classification-and-embeddings.md">md</a>)
│   └── ✅ <a href="practices/12-nlp-with-rnns.pdf">12-nlp-with-rnns</a>  (<a href="practices/12-nlp-with-rnns.md">md</a>)
│
├── <b>homework/</b>  <i>homework and projects</i>
│   └── ✅ <a href="homework/assignment-cuisine-classification">assignment-cuisine-classification/</a>
│       ├── ✅ <a href="homework/assignment-cuisine-classification/assignment.ipynb">assignment.ipynb</a>
│       └── ✅ <a href="homework/assignment-cuisine-classification/data">data/</a>
│           ├── ✅ <a href="homework/assignment-cuisine-classification/data/test.json">test.json</a>
│           └── ✅ <a href="homework/assignment-cuisine-classification/data/train.json">train.json</a>
│
├── <b>exams/</b>  <i>question bank, multiple-choice guide and short summaries</i>
│   ├── ✅ <a href="exams/lecture-quizzes-02-to-13-2022-with-answers.pdf">lecture-quizzes-02-to-13-2022-with-answers.pdf</a>
│   ├── ✅ <a href="exams/multiple-choice-study-guide.pdf">multiple-choice-study-guide.pdf</a>
│   ├── ✅ <a href="exams/possible-exam-questions-2020-06-with-answers.pdf">possible-exam-questions-2020-06-with-answers.pdf</a>
│   ├── ✅ <a href="exams/question-bank-210-questions.pdf">question-bank-210-questions.pdf</a>
│   ├── ✅ <a href="exams/short-summary-lectures-01-to-07-and-13.pdf">short-summary-lectures-01-to-07-and-13.pdf</a>
│   └── ✅ <a href="exams/theory-in-2-hours.pdf">theory-in-2-hours.pdf</a>
│
└── 🔒 university/  <i>slides and sheets from the university, not included</i>
</pre>

</details>

---

## 🚀 Getting Started

```bash
# 1. The small examples need only Python
python lectures/04-backtracking-coloring.py
python lectures/07-evolutionary-algorithms-sat.py

# 2. The search exercises open a window (install pixi first: https://pixi.sh). Start them from their own folder
cd practices/03-to-07-search-exercises
pixi install
pixi run python 04_sliding_exercise.py
pixi run python 06_graph_search_exercise.py
cd ../..

# 3. The cuisine classification notebook
pip install notebook numpy scipy pandas matplotlib scikit-learn torch
cd homework/assignment-cuisine-classification
jupyter notebook assignment.ipynb
```

---

## 📌 Notes

The numbers in the exercise files are one higher than the class numbers: `04_sliding` belongs to class 03 (local search), `05_nqueens` to class 04 (backtracking), `06_graph_search` to class 05, `07_minimax` to class 06 and `08_evolution` to class 07.

---

## 🔗 External Resources

| Resource | What it is good for |
|---|---|
| [Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu/) | Website of the standard AI book, with code for the search algorithms |
| [Introduction to A* (Red Blob Games)](https://www.redblobgames.com/pathfinding/a-star/introduction.html) | Interactive pictures of breadth-first search, Dijkstra and A* |
| [TensorFlow Playground](https://playground.tensorflow.org/) | Train a small neural network in the browser |
| [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html) | SVM, cross-validation, tuning and clustering with examples |
| [Advanced NLP with spaCy](https://course.spacy.io/en/) | Free course on text processing and word vectors |

---

## 📜 Disclaimer

This repository is for learning only. It is a student project, not an official page of ELTE, and not connected to it.

- Slides, exercise sheets, official solutions and exam papers belong to the university and their authors.
- There can be mistakes. Check important things with the official course material.
- Use this material to learn, not to submit it as homework.

---

## 🌟 Star This Repo

If these materials help you, please give this repository a ⭐. It costs one click and helps other students to find it.

Found a mistake? Open an issue, every correction is welcome.

---

<p align="center">
  Made with 🧩 by <a href="https://github.com/ELUCKTRON">ELUCKTRON</a> for computer science students
</p>
