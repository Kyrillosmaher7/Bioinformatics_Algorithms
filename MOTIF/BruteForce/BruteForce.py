# THIS IS IMPLEMENTATION OF THE MOTIF PROBLEM USING BRUTE FORCE
# POSSIBLE COMBINATIONS (n-k+1)^t where n is the length of the sequence, n number os sequences and t is the length of the motif
# TIME COMPLEXITY IS O(kn^t) where 
# SPACE COMPLEXITY IS  





from itertools import product
import time


def hamming_distance(s1, s2):

    if len(s1) != len(s2):
        raise ValueError("Strings must have same length")

    distance = 0

    for i in range(len(s1)):
        if s1[i] != s2[i]:
            distance += 1

    return distance


def generate_kmers(sequence, k):

    kmers = []

    for i in range(len(sequence) - k + 1):
        kmers.append(sequence[i:i+k])

    return kmers


def brute_force_motif(sequences, k, max_mismatches=1):

    # Generate all k-mers for every sequence
    all_kmers = []

    for seq in sequences:
        all_kmers.append(generate_kmers(seq, k))

    # Try every possible combination
    for combination in product(*all_kmers):

        valid = True

        # Compare every pair
        for i in range(len(combination)):
            for j in range(i + 1, len(combination)):

                if hamming_distance(
                    combination[i],
                    combination[j]
                ) >= max_mismatches:

                    valid = False
                    break

            if not valid:
                break

        if valid:
            return combination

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
   result = brute_force_motif(dna, k , max_mismatches=4)
   time_end = time.time()
   print(f"Time taken: {time_end - time_start:.2f} seconds")
   print("Motif Combination:")
   if result:
     for motif in result:
            print(motif)
   else:
        print("No motif found")