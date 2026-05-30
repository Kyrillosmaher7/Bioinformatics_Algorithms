# Recursive Distance-Based Phylogeny

## Overview

Recursive Distance-Based Phylogeny is a general framework for constructing a phylogenetic tree from a distance matrix by repeatedly merging the closest pair of taxa and reducing the problem size.

It is a greedy, hierarchical strategy that builds the tree step by step.

---

## Key Idea

At each step:

* Find the two closest taxa (i, j)
* Merge them into a single internal node m
* Update the distance matrix
* Recurse on the reduced matrix
* Attach i and j to m in the final tree

---

## Important Assumption

This method assumes that:

* Closest pairs represent true evolutionary neighbors
* Distances approximately reflect tree structure

It does NOT guarantee correctness for arbitrary matrices.

---

## Algorithm Steps

1. Compute pairwise distance matrix
2. Find the closest pair (i, j)
3. Create a new internal node m
4. Compute distances from m to all other nodes
5. Remove i and j from the matrix
6. Add m into the matrix
7. Recursively repeat until one node remains
8. Build tree by attaching i and j under m

---

## Pseudocode

```
RECURSIVE-PHYLOGENY(D, labels):

    if number of labels == 2:
        return tree connecting the two labels

    (i, j) = closest pair in D

    m = merge(i, j)

    for each k ≠ i, j:
        D[m][k] = average(D[i][k], D[j][k])

    remove i and j from D
    add m to D

    T = RECURSIVE-PHYLOGENY(D, updated labels)

    attach i and j under m in T

    return T
```

---

## Complexity

* Time: O(n³)
* Space: O(n²)

---

## Summary

This method is a heuristic hierarchical clustering approach and is not guaranteed to reconstruct exact evolutionary trees.
