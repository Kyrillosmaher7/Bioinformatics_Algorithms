
from collections import Counter


def profile_matrix(motifs, k):

    profile = {
        'A': [0] * k,
        'C': [0] * k,
        'G': [0] * k,
        'T': [0] * k
    }

    t = len(motifs)

    for j in range(k):

        column = [motif[j] for motif in motifs]
        counts = Counter(column)

        for nucleotide in "ACGT":
            profile[nucleotide][j] = counts[nucleotide] / t

    return profile



def probability(kmer, profile):

    prob = 1

    for i, nucleotide in enumerate(kmer):
        prob *= profile[nucleotide][i]

    return prob



def most_probable_kmer(text, k, profile):

    best_kmer = text[:k]
    best_prob = -1

    for i in range(len(text) - k + 1):

        kmer = text[i:i+k]
        prob = probability(kmer, profile)

        if prob > best_prob:
            best_prob = prob
            best_kmer = kmer

    return best_kmer



def score(motifs, k):

    total_score = 0

    for j in range(k):

        column = [motif[j] for motif in motifs]
        counts = Counter(column)

        max_count = max(counts.values())

        total_score += len(motifs) - max_count

    return total_score



def greedy_motif_search(dna, k, t):

    best_motifs = [seq[:k] for seq in dna]

    first_sequence = dna[0]

    for i in range(len(first_sequence) - k + 1):

        motifs = [first_sequence[i:i+k]]

        for j in range(1, t):

            profile = profile_matrix(motifs, k)

            next_motif = most_probable_kmer(
                dna[j],
                k,
                profile
            )

            motifs.append(next_motif)

        if score(motifs, k) < score(best_motifs, k):
            best_motifs = motifs

    return best_motifs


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

    result = greedy_motif_search(dna, k, t)

    print("Best Motifs:")

    for motif in result:
        print(motif)