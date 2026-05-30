# Additive Phylogeny Algorithm

## Overview

Additive Phylogeny is a mathematically exact algorithm for reconstructing a phylogenetic tree from an additive distance matrix.

A distance matrix is additive if it corresponds exactly to distances in a weighted tree.

---

## Key Idea

The algorithm reconstructs the tree recursively by:

* Removing one leaf at a time
* Computing its limb length
* Reducing the matrix
* Recursively reconstructing the smaller tree
* Reattaching the removed leaf at the correct position

---

## Core Concepts

### Limb Length

The limb length of a leaf j is:

* The weight of the edge connecting j to the tree
* Computed using all triples (i, j, k)

---

### Attachment Point

A leaf is reinserted by finding:

* Two nodes i and k such that the path constraint holds:

  D[i][k] = D[i][j] + D[j][k]

* A position x along the path between i and k

---

## Algorithm Steps

1. If only 2 nodes remain, return the edge between them
2. Choose leaf j
3. Compute limb length of j
4. Subtract limb length from row/column j
5. Find i and k such that:
   D[i][k] = D[i][j] + D[j][k]
6. Remove j from matrix
7. Recursively construct tree on reduced matrix
8. Insert j back between i and k at distance x
9. Return full tree

---

## Pseudocode

```
ADDITIVE-PHYLOGENY(D, n):

    if n == 2:
        return single edge tree

    j = last node

    limb = computeLimbLength(j)

    subtract limb from D[j][*]

    find i, k such that:
        D[i][k] = D[i][j] + D[j][k]

    x = D[i][j]

    remove j from D

    T = ADDITIVE-PHYLOGENY(D, n-1)

    insert j on path i → k at distance x

    return T
```

---

## Complexity

* Time: O(n³)
* Space: O(n²)

---

## Summary

Additive Phylogeny exactly reconstructs trees when the input distance matrix is additive, making it one of the most important theoretical phylogeny algorithms.
