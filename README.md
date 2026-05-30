

# 🧬 Bioinformatics Algorithms Repository

A structured collection of **core bioinformatics and dynamic programming algorithms implemented in Python**, designed for educational use and coursework practice.

This repository focuses on **algorithmic foundations in computational biology**, including sequence analysis, optimization problems, motif discovery, and phylogenetic tree reconstruction.

---

## 📚 Contents

### 📊 Distance & Sequence Analysis

* `DistanceMatrix/`
  Computes pairwise **Hamming distance matrix** for DNA sequences.

* `LongestSubSequence/`
  Implements **Longest Common Subsequence (LCS)** using dynamic programming.

* `MinimumEditDistance/`
  Computes **Levenshtein distance** with DP and backtracking.

---

### 💰 Dynamic Programming Optimization

* `DP-CoinChange/`
  Solves the **coin change problem** using dynamic programming with solution reconstruction.

---

### 🧬 Motif Finding

* `MOTIF/BruteForce/`
  Exhaustive motif search using brute force enumeration.

* `MOTIF/Greedy/`
  Greedy motif search heuristic.

* `MOTIF/MedianString/`
  Median string approach for motif discovery.

---

### 🌳 Phylogenetic Tree Reconstruction

* `PhylogenyTree/UPGMA.py`
  Hierarchical clustering using the **UPGMA algorithm**.

* `PhylogenyTree/Additive_matrix_based_phylogeny.py`
  Exact tree reconstruction using **Additive Phylogeny**.

* `PhylogenyTree/Recursive_distance_based_phylogeny.py`
  Recursive clustering-based phylogeny construction.

---

### 🧪 Genome Analysis

* `oriC-Problem/`
  Algorithms for predicting **origin of replication (oriC)** using brute force and optimized techniques.

---

## ⚙️ Features

* Clean educational implementations of classical bioinformatics algorithms
* Strong focus on:

  * Dynamic Programming
  * Graph-based phylogeny reconstruction
  * Pattern discovery in DNA sequences
* Modular structure for easy learning and extension
* Well-documented theoretical explanations per module

---

## 🧠 Algorithmic Topics Covered

* Dynamic Programming (LCS, Edit Distance, Coin Change)
* String Matching & Pattern Discovery
* Motif Finding Algorithms
* Hierarchical Clustering (UPGMA)
* Tree Reconstruction (Additive Phylogeny)
* Genome Analysis (oriC detection)

---

## 🛠️ Requirements

* Python 3.8+

No external dependencies required for core modules.

---

## ▶️ How to Run

Each module is self-contained. Run scripts directly:

```bash
python DistanceMatrix/main.py
python DP-CoinChange/main.py
python LongestSubSequence/main.py
python MinimumEditDistance/main.py
python PhylogenyTree/UPGMA.py
```

For other modules, navigate to the folder and run the corresponding script.

---

## 🎯 Purpose

This repository is intended for:

* 📖 Learning bioinformatics algorithms
* 🧠 Understanding dynamic programming in biology
* 🌳 Studying phylogenetic tree construction methods
* 🧪 Practicing computational biology problem-solving
* 🎓 Supporting university coursework and projects

---

## 📌 Notes

* This is an **educational algorithm repository**, not a production pipeline
* Each module is independently runnable and documented
* Future extensions may include:

  * Visualization of phylogenetic trees
  * Sequence alignment tools
  * Real genomic dataset integration

---

## 🤝 Contributing

Contributions are welcome for:

* New bioinformatics algorithms
* Optimization improvements
* Visualization tools
* Documentation enhancements

---

## 📄 License

MIT License
