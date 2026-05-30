def hamming_distance(s1, s2):
    distance = 0

    for i in range(len(s1)):
        if s1[i] != s2[i]:
            distance += 1

    return distance


def distance_matrix(dna):
    n = len(dna)

    matrix = [[0] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            matrix[i][j] = hamming_distance(dna[i], dna[j])

    return matrix


def recursive_distance_based_phylogeny(D, labels):

    # Base case
    if len(labels) == 2:
        return (labels[0], labels[1])

    # Step 1: Find neighboring leaves i and j
    min_distance = float("inf")
    min_i = -1
    min_j = -1

    for i in range(len(D)):
        for j in range(i + 1, len(D)):

            if D[i][j] < min_distance:
                min_distance = D[i][j]
                min_i = i
                min_j = j

    # Step 2: Compute parent m
    m = (labels[min_i], labels[min_j])

    # Step 3: Distances from m to remaining nodes
    remaining = []

    for k in range(len(D)):
        if k != min_i and k != min_j:
            remaining.append(k)

    new_distances = []

    for k in remaining:

        dmk = (
            D[min_i][k] +
            D[min_j][k]
        ) / 2

        new_distances.append(dmk)

    # Step 4: Remove i and j from matrix
    new_D = []

    for r in remaining:

        row = []

        for c in remaining:
            row.append(D[r][c])

        new_D.append(row)

    # Step 5: Add row/column for m

    # add new column
    for row_index in range(len(new_D)):
        new_D[row_index].append(new_distances[row_index])

    # add new row
    new_row = new_distances[:]
    new_row.append(0)

    new_D.append(new_row)

    # update labels
    new_labels = []

    for k in remaining:
        new_labels.append(labels[k])

    new_labels.append(m)

    # Step 6: Recursively construct tree
    return recursive_distance_based_phylogeny(
        new_D,
        new_labels
    )


if __name__ == "__main__":

    dna = [
        "ATCCAGCT",
        "GGGCAACT",
        "ATGGATCT",
        "AAGCAACC",
        "TTGGAACT",
        "ATGCCATT",
        "ATGGCACT"
    ]

    D = distance_matrix(dna)

    labels = []

    for i in range(len(dna)):
        labels.append(f"S{i}")

    tree = recursive_distance_based_phylogeny(
        D,
        labels
    )

    print(tree)