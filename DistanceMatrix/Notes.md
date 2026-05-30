

# 📘 Distance Matrix

This module computes the pairwise distance matrix for a set of DNA sequences using **Hamming distance**.
It serves as a preprocessing step for phylogenetic reconstruction algorithms such as **UPGMA**, **Additive Phylogeny**, and **recursive clustering methods**.

---

## 🧬 Problem

Given a collection of DNA sequences of equal length, compute a matrix where each entry `(i, j)` represents the **Hamming distance** between sequence `i` and sequence `j`.

This matrix quantifies the evolutionary or similarity distance between all pairs of sequences.

---

## 📊 Output

The output is an `n × n` symmetric matrix:

* Diagonal entries are 0 (distance of a sequence to itself)
* Matrix is symmetric: `D[i][j] = D[j][i]`

---


## ⚙️ Algorithm Idea

1. Take a list of DNA sequences
2. Compare every pair of sequences
3. Count mismatched positions using Hamming distance
4. Store results in a square matrix

---

## 📌 Pseudocode

```text
HammingDistance(p, q):
    count = 0
    for i from 0 to length(p):
        if p[i] != q[i]:
            count += 1
    return count


DistanceMatrix(DNA):

    n = number of sequences
    create matrix D[n][n]

    for i from 0 to n:
        for j from 0 to n:
            D[i][j] = HammingDistance(DNA[i], DNA[j])

    return D
```

---

## 🧠 Complexity

* Time Complexity: **O(n² · k)**
  where:

  * n = number of sequences
  * k = length of each sequence

* Space Complexity: **O(n²)** (distance matrix storage)

---

## 🔬 Notes

* This module is commonly used as a **preprocessing step** for phylogenetic tree construction.
* Works only on sequences of equal length (required for Hamming distance).
* The resulting matrix is not necessarily additive or ultrametric.
* It is used as input for:

  * UPGMA (hierarchical clustering)
  * Additive Phylogeny
  * Neighbor-based reconstruction methods

---
