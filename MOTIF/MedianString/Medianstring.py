# MEDIAN STRING SEARCH (BRUTE FORCE)
# Time Complexity: O(4^k * t * (n-k+1) * k)
# Space Complexity: O(4^k)


from itertools import product


def hamming_distance(s1, s2):

    distance = 0

    for i in range(len(s1)):
        if s1[i] != s2[i]:
            distance += 1

    return distance


def total_distance(motif, dna, k):

    total = 0

    for seq in dna:

        min_dist = float('inf')

        for i in range(len(seq) - k + 1):

            kmer = seq[i:i+k]

            dist = hamming_distance(motif, kmer)

            min_dist = min(min_dist, dist)

        total += min_dist

    return total


def generate_all_kmers(k):

    alphabet = ['A', 'C', 'G', 'T']

    return [
        ''.join(p)
        for p in product(alphabet, repeat=k)
    ]


def median_string_search(dna, t, n, k):

    best_word = "A" * k
    best_distance = float('inf')

    all_kmers = generate_all_kmers(k)

    for s in all_kmers:

        distance = total_distance(s, dna, k)

        if distance < best_distance:

            best_distance = distance
            best_word = s

    return best_word, best_distance


if __name__ == "__main__":

    dna = [

        # Exact motif
        "CTAGCGATTACAGGTT",

        # One mismatch
        "TTCGAGATTACTAAC",

        # Motif in middle
        "GGGGATTACATTTTT",

        # Two mutations nearby
        "AACCGATGACAGGGA",

        # Motif shifted
        "TTTTTGATTACACCCC",

        # Noisy sequence
        "CGAGCGATTACCGTAA",

        # Another approximate occurrence
        "AGTCGACTTACAGGTA"
    ]

    t = len(dna)
    n = max(len(seq) for seq in dna)

    k = 7

    motif, distance = median_string_search(
        dna,
        t,
        n,
        k
    )

    print("Median String:", motif)
    print("Total Distance:", distance)