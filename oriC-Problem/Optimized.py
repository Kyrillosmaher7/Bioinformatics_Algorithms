# Time complexity: O(n) where n is the length of the text and k is the length of the k-mer


def FREQUENTWORDS(text, k):
    count_dict = {}
    max_count = 0
    # Count occurrences of each k-mer in text
    for i in range(len(text) - k + 1):
        pattern = text[i:i+k]
        if pattern in count_dict:
            count_dict[pattern] += 1
        else:
            count_dict[pattern] = 1
        if count_dict[pattern] > max_count:
            max_count = count_dict[pattern]
    
    # Collect patterns with max count
    output = [pattern for pattern, count in count_dict.items() if count == max_count]
    
    return output

# Example usage
vibrio_cholerae = """
atcaatgatcaacgtaagcttctaagcATGATCAAGgtgctcacacagtttatccacaacctgagtggatgacatcaagatag
gtcgttgtatctccttcctctcgtactctcatgaccacggaaagATGATCAAGagaggatgatttcttggccatatcgcaatg
aatacttgtgacttgtgcttccaattgacatcttcagcgccatattgcgctggccaaggtgacggagcgggattacgaaagca
tgatcatggctgttgttctgtttatcttgttttgactgagacttgttaggatagacggtttttcatcactgactagccaaagc
cttactctgcctgacatcgaccgtaaattgataatgaatttacatgcttccgcgacgatttacctCTTGATCATcgatccgat
tgaagatcttcaattgttaattctcttgcctcgactcatagccatgatgagctCTTGATCATgtttccttaaccctctatttt
ttacggaagaATGATCAAGctgctgctCTTGATCATcgtttc
"""
k =9
result = FREQUENTWORDS(vibrio_cholerae.upper(), k)
print(result)