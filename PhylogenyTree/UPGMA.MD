# UPGMA (Unweighted Pair Group Method with Arithmetic Mean)

## Overview

UPGMA is a hierarchical clustering algorithm used to construct a rooted phylogenetic tree.

It assumes a **constant molecular clock**, meaning all lineages evolve at the same rate.

---

## Key Idea

* Start with each taxon as a separate cluster
* Repeatedly merge the closest clusters
* Update distances using weighted averages
* Assign node height based on distance / 2

---

## Biological Assumption

UPGMA assumes:

* Evolution rate is constant across all branches
* Tree is ultrametric (all leaves equally distant from root)

If this assumption fails, results may be incorrect.

---

## Algorithm Steps

1. Initialize each sequence as a cluster
2. Compute pairwise distance matrix
3. Find closest clusters i and j
4. Merge i and j into a new cluster m
5. Set height of m = D(i, j) / 2
6. Compute distances:

   * weighted average of distances to other clusters
7. Remove i and j
8. Add m
9. Repeat until one cluster remains

---

## Pseudocode

```
UPGMA(D):

    initialize each node as a cluster

    while more than one cluster exists:

        (i, j) = closest clusters

        m = merge(i, j)

        height[m] = D(i, j) / 2

        for each cluster k:
            D[m][k] =
                (|Ci|*D[i][k] + |Cj|*D[j][k]) /
                (|Ci| + |Cj|)

        remove i and j from D
        add m to D

    return final tree
```

---

## Complexity

* Time: O(n³)
* Space: O(n²)

---

## Summary

UPGMA is a fast and intuitive clustering method, but only produces correct phylogenies when evolutionary rates are constant across all lineages.

