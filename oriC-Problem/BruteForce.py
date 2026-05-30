def COUNT(text, pattern):
    count = 0
    k = len(pattern)
    
    for i in range(len(text) - k + 1):
        if text[i:i+k] == pattern:
            count += 1
            
    return count

# Time complexity: O(|Text|- k]) where n is the length of the text and k is the length of the pattern.
def FREQUENTWORDS(text, k):
    COUNT_list = []
    
    # Count occurrences of each k-mer in text
    for i in range(len(text) - k + 1):
        pattern = text[i:i+k]
        COUNT_list.append(COUNT(text, pattern))
    
    # Find maximum count
    maxCount = max(COUNT_list)
    
    # Collect patterns with max count
    output = []
    for i in range(len(text) - k + 1):
        if COUNT_list[i] == maxCount:
            output.append(text[i:i+k])
    
    # Remove duplicates
    output = list(set(output))
    
    #  Return result
    return output


# Example usage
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