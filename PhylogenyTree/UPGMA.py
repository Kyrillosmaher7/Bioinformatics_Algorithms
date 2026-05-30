from collections import defaultdict


def upgma(D):
    n = len(D)

    # Tree adjacency list
    tree = defaultdict(list)

    # Age of each node
    age = {}

    # Initial clusters
    clusters = {i: [i] for i in range(n)}

    # Cluster sizes
    cluster_size = {i: 1 for i in range(n)}

    # Current node ids
    active = list(range(n))

    # Leaves have age 0
    for i in range(n):
        age[i] = 0

    next_node = n

    while len(active) > 1:

        # Find closest clusters
        min_dist = float("inf")
        a = b = None

        for i in active:
            for j in active:
                if i < j and D[i][j] < min_dist:
                    min_dist = D[i][j]
                    a, b = i, j

        # Create new internal node
        m = next_node
        next_node += 1

        age[m] = min_dist / 2

        # Edge lengths
        tree[m].append((a, age[m] - age[a]))
        tree[a].append((m, age[m] - age[a]))

        tree[m].append((b, age[m] - age[b]))
        tree[b].append((m, age[m] - age[b]))

        # Compute distances from new cluster
        D[m] = {}

        for k in active:

            if k == a or k == b:
                continue

            dist = (
                cluster_size[a] * D[a][k]
                + cluster_size[b] * D[b][k]
            ) / (
                cluster_size[a] + cluster_size[b]
            )

            D[m][k] = dist
            D[k][m] = dist

        D[m][m] = 0

        # Update cluster information
        clusters[m] = clusters[a] + clusters[b]

        cluster_size[m] = (
            cluster_size[a]
            + cluster_size[b]
        )

        active.remove(a)
        active.remove(b)
        active.append(m)

    return tree


def print_tree(tree):

    for u in sorted(tree):

        for v, w in tree[u]:

            print(f"{u}->{v}:{w:.3f}")


if __name__ == "__main__":

    D = {
        0: {0:0, 1:20, 2:17, 3:11},
        1: {0:20, 1:0, 2:20, 3:13},
        2: {0:17, 1:20, 2:0, 3:10},
        3: {0:11, 1:13, 2:10, 3:0}
    }

    tree = upgma(D)

    print_tree(tree)