"""
IP - Initial Permutation
The first operation of DES encryption
Author:
"""

INITIAL_PERMUTATION = [
    [58, 50, 42, 34, 26, 18, 10, 2],
    [60, 52, 44, 36, 28, 20, 12, 4],
    [62, 54, 46, 38, 30, 22, 14, 6],
    [64, 56, 48, 40, 32, 24, 16, 8],
    [57, 49, 41, 33, 25, 17, 9, 1],
    [59, 51, 43, 35, 27, 19, 11, 3],
    [61, 53, 45, 37, 29, 21, 13, 5],
    [63, 55, 47, 39, 31, 23, 15, 7],
]


def permute(bits):
    """
    Use the lookup table to produce permuted bits
    pre-condition: input is a binary string of 64-bits
    :param bits: a String of 64 bits
    :return: permuted string of 64 bits
    """
    flat_table = [bit_pos for row in INITIAL_PERMUTATION for bit_pos in row]
    
    permuted_bits = ""
    
    for position in flat_table:
        permuted_bits += bits[position - 1]
        
    return permuted_bits


