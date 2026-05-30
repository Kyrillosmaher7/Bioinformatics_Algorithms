# THIS IS IMPLEMENTATION OF THE MOTIF PROBLEM USING BRUTE FORCE
# POSSIBLE COMBINATIONS O(t⋅(n−k+1)2⋅k) where n is the length of the sequence, n number os sequences and t is the length of the motif
# TIME COMPLEXITY IS O(kn^t) where 
# SPACE COMPLEXITY IS 


import time


def Hamming_distance(s1, s2):
    """Calculate the Hamming distance between two strings."""
    if len(s1) != len(s2):
        raise ValueError("Strings must be of the same length")
    distance = 0
    for i in range(len(s1)):
        if s1[i] != s2[i]:
            distance += 1
    return distance

def generate_kmers(sequence, k):
    """Generate all possible kmers of length k from the given sequence."""
    kmers = set()
    for i in range(len(sequence) - k + 1):
        kmers.add(sequence[i:i+k])
    return kmers

def motif(sequences, k, max_mismatches=1):
    """Find the longest common motif of length k in the given sequences. 
       ,We Search for Approximate matches of the motif in the sequences, allowing for a certain number of mismatches.
    Args:
        sequences: List of strings representing the sequences.
        k: Length of the motif to find.
        max_mismatches: Maximum number of mismatches allowed.
    Returns: 
        The longest common motif of length k found in the sequences, or None if no such motif exists.
    """
    all_kmers = [
        list(generate_kmers(seq, k))
        for seq in sequences
    ]

    for kmer in all_kmers[0]:

        valid = True

        for seq_kmers in all_kmers[1:]:

            found = False

            for other_kmer in seq_kmers:

                if Hamming_distance(kmer, other_kmer) <= max_mismatches:
                    found = True
                    break

            if not found:
                valid = False
                break

        if valid:
            return kmer

    return None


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

    time_start = time.time()
    result = motif(dna, k, max_mismatches=4)
    time_end = time.time()

    print(f"Time taken: {time_end - time_start:.6f} seconds")

    print("Motif Found:")

    if result:
        print(result)
    else:
        print("No motif found")