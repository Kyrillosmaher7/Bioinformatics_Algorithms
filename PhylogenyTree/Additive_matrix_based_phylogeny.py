from collections import defaultdict


class AdditivePhylogeny:
    def __init__(self):
        self.next_node = 0

    def limb_length(self, D, j):
        n = len(D)
        limb = float('inf')

        for i in range(n):
            if i == j:
                continue

            for k in range(n):
                if k == j or k == i:
                    continue

                value = (D[i][j] + D[j][k] - D[i][k]) / 2
                limb = min(limb, value)

        return int(limb)

    def find_path(self, tree, start, end):
        visited = set()

        def dfs(node, path):
            if node == end:
                return path

            visited.add(node)

            for neighbor, weight in tree[node]:
                if neighbor not in visited:
                    result = dfs(
                        neighbor,
                        path + [(neighbor, weight)]
                    )

                    if result:
                        return result

            return None

        return dfs(start, [(start, 0)])

    def insert_node_on_path(self, tree, start, end, distance):
        path = self.find_path(tree, start, end)

        travelled = 0

        for idx in range(len(path) - 1):

            current = path[idx][0]
            nxt = path[idx + 1][0]

            edge_weight = path[idx + 1][1]

            if travelled + edge_weight == distance:
                return nxt

            if travelled + edge_weight > distance:

                new_node = self.next_node
                self.next_node += 1

                dist_from_current = distance - travelled
                dist_to_next = edge_weight - dist_from_current

                self.remove_edge(tree, current, nxt)
                self.remove_edge(tree, nxt, current)

                tree[current].append(
                    (new_node, dist_from_current)
                )

                tree[new_node].append(
                    (current, dist_from_current)
                )

                tree[new_node].append(
                    (nxt, dist_to_next)
                )

                tree[nxt].append(
                    (new_node, dist_to_next)
                )

                return new_node

            travelled += edge_weight

        return end

    def remove_edge(self, tree, u, v):
        tree[u] = [
            (node, w)
            for node, w in tree[u]
            if node != v
        ]

    def additive_phylogeny(self, D, labels):

        n = len(D)

        if n == 2:

            tree = defaultdict(list)

            a = labels[0]
            b = labels[1]

            tree[a].append((b, D[0][1]))
            tree[b].append((a, D[0][1]))

            return tree

        j = n - 1

        limb = self.limb_length(D, j)

        D_prime = [row[:] for row in D]

        for i in range(n - 1):
            D_prime[i][j] -= limb
            D_prime[j][i] -= limb

        x = None
        i_leaf = None
        k_leaf = None

        for i in range(n - 1):
            for k in range(n - 1):

                if i == k:
                    continue

                if D_prime[i][k] == D_prime[i][j] + D_prime[j][k]:

                    i_leaf = i
                    k_leaf = k
                    x = D_prime[i][j]
                    break

            if x is not None:
                break

        reduced_D = []

        for r in range(n - 1):
            row = []

            for c in range(n - 1):
                row.append(D[r][c])

            reduced_D.append(row)

        tree = self.additive_phylogeny(
            reduced_D,
            labels[:-1]
        )

        i_node = labels[i_leaf]
        k_node = labels[k_leaf]
        leaf_j = labels[j]

        attachment = self.insert_node_on_path(
            tree,
            i_node,
            k_node,
            x
        )

        tree[attachment].append((leaf_j, limb))
        tree[leaf_j].append((attachment, limb))

        return tree


def print_tree(tree):

    for node in sorted(tree.keys()):

        for neighbor, weight in tree[node]:

            print(f"{node}->{neighbor}:{weight}")


if __name__ == "__main__":

    D = [
        [0, 13, 21, 22],
        [13, 0, 12, 13],
        [21, 12, 0, 13],
        [22, 13, 13, 0]
    ]

    solver = AdditivePhylogeny()

    solver.next_node = len(D)

    labels = list(range(len(D)))

    tree = solver.additive_phylogeny(
        D,
        labels
    )

    print_tree(tree)