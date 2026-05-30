
---

# 📘 oriC Problem (Origin of Replication)

This module implements solutions for the **oriC (Origin of Replication) problem**, a fundamental task in computational biology used to identify the starting point of DNA replication in a genome.

---

## 🧬 Problem

Given a DNA sequence (genome), the goal is to identify the **origin of replication (oriC)** — a region where DNA replication begins.

Biologically, this region often contains:

* Repeated patterns (k-mers)
* Low mutation variability
* High frequency of specific substrings

---

## 🧠 Key Idea

The origin of replication is typically identified by finding:

* **Frequent k-mers**
* **Clumps of repeated patterns**
* **Regions with minimal mismatch variations**

Two approaches are commonly used:

1. Brute Force search
2. Optimized pattern counting / hashing methods

---

## 📊 Problem Variants

### 1. Brute Force Approach

* Generate all k-mers in the genome
* Count occurrences of each k-mer
* Identify most frequent patterns

### 2. Optimized Approach

* Use sliding window or hashing
* Track frequency counts efficiently
* Reduce redundant recomputation

---

## 📌 Pseudocode (Brute Force)

```text id="oric1"
ORI-C-BRUTE-FORCE(genome, k):

    patterns = empty map

    for i from 0 to length(genome) - k:
        kmer = genome[i : i + k]

        if kmer not in patterns:
            patterns[kmer] = 0

        patterns[kmer] += 1

    return k-mers with maximum frequency
```

---

## 📌 Pseudocode (Optimized)

```text id="oric2"
ORI-C-OPTIMIZED(genome, k):

    initialize frequency map

    compute frequency of first window

    slide window through genome:

        remove outgoing character
        add incoming character

        update frequency map

    return most frequent k-mers
```

---

## 🧠 Complexity

### Brute Force

* Time Complexity: **O(n · k)**
* Space Complexity: **O(n)**

### Optimized Approach

* Time Complexity: **O(n)**
* Space Complexity: **O(n)**

---

## 🔬 Biological Significance

The oriC region is crucial because:

* It marks the **starting point of DNA replication**
* It is highly conserved in many organisms
* It is used in genome annotation and bacterial analysis

---

## 📌 Notes

* Brute force is simple but inefficient for large genomes
* Optimized methods are required for real genomic datasets
* This problem introduces key bioinformatics concepts:

  * Pattern discovery
  * Frequency analysis
  * Sliding window optimization

---
