# THIS IS IMPLEMENTATION OF THE DISTANCE MATRIX PROBLEM
# THE PROBLEM IS TO FIND THE DISTANCE MATRIX OF A DNA SEQUENCES

def HammingDistance(p, q):
    distance = 0
    for i in range(len(p)):
        if p[i] != q[i]:
            distance += 1
    return distance

def DistanceMatrix(Dna):
    distance_matrix = []
    for i in range(len(Dna)):
        distance_matrix.append([])
        for j in range(len(Dna)):
            distance_matrix[i].append(HammingDistance(Dna[i], Dna[j]))
    return distance_matrix
if __name__ == "__main__":
    Dna = ["ATCCAGCT", "GGGCAACT", "ATGGATCT", "AAGCAACC", "TTGGAACT", "ATGCCATT", "ATGGCACT"]
    distance_matrix = DistanceMatrix(Dna)
    for row in distance_matrix:
        print(" ".join(map(str, row)))
