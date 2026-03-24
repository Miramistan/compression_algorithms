from .supplements import *
from math import log2, ceil


def shift_matrix_making(charset: str, Ms: int):

    matrix_BWT = []

    for shift in range(0, len(charset), Ms):

        charset_shifted = ''

        for symbol_index in range(0, len(charset), Ms):
            charset_shifted += charset[(symbol_index + shift) % len(charset) : (symbol_index + shift) % len(charset) + Ms]

        matrix_BWT.append(charset_shifted)
    
    return matrix_BWT

def BWT_encoding(charset: str, Ms = 8):

    matrix_shift = shift_matrix_making(charset, Ms)

    matrix_shift[0] += matrix_shift[0][0 : Ms]

    matrix_shift.sort()

    for row in matrix_shift:
        if len(row) != len(matrix_shift[0]):
            original_row_number = matrix_shift.index(row)
            matrix_shift[original_row_number] = matrix_shift[original_row_number][:-Ms]
            break

    last_column_shift = ''.join([row[-Ms:] for row in matrix_shift])

    len_last_column = len(last_column_shift)

    bytes_to_original_row_number = ceil(log2(original_row_number))
    bytes_to_len_last_column = ceil(log2(len_last_column))

    return hex_to_binary(bytes_to_original_row_number.to_bytes(1)) + \
        hex_to_binary(bytes_to_len_last_column.to_bytes(1)) + \
        hex_to_binary(original_row_number.to_bytes(bytes_to_original_row_number)) + \
        hex_to_binary(len_last_column.to_bytes(bytes_to_len_last_column)) + last_column_shift

def straight_matrix_demaking(charset: str, Ms: int):

    matrix_BWT = [charset[symbol_index : symbol_index + Ms] for symbol_index in \
                  range(0, len(charset), Ms)]

    first_column = sorted(matrix_BWT)

    for row in range(len(matrix_BWT)):
        matrix_BWT[row] = first_column[row] + matrix_BWT[row]

    while len(matrix_BWT[0]) != len(charset):

        max_len = len(matrix_BWT[0])

        round_number = 0

        for row in range(len(matrix_BWT)):
            if round_number == 0:
                searchable_symbol = matrix_BWT[row][-Ms:]
            else:
                searchable_symbol = matrix_BWT[row][((round_number - 1) * Ms) % max_len: \
                                                    ((round_number - 1) * Ms + Ms) % max_len]


            for row_search in range(len(matrix_BWT)):

                searched_symbol = matrix_BWT[row_search][round_number * Ms : round_number * Ms + Ms]
                
                if searched_symbol == searchable_symbol and \
                    len(matrix_BWT[row_search]) < max_len + 1:

                    if max_len >= 2 * Ms:
                        insertable_symbol = matrix_BWT[row][max_len - 2 * Ms : max_len - Ms]
                    else:
                        insertable_symbol = matrix_BWT[row][-Ms:]

                    matrix_BWT[row_search] = matrix_BWT[row_search][: max_len - Ms] + \
                        insertable_symbol + matrix_BWT[row_search][max_len - Ms :]
                    break
        
        round_number += 1
        #pprint([binary_to_hex(row) for row in matrix_BWT])
    
    return matrix_BWT

def BWT_straight_stupid_decoding(charset: str, Ms = 8):

    original_row_number = int.from_bytes(binary_to_hex(charset[:Ms]))

    matrix_shift = straight_matrix_demaking(charset[Ms:], Ms)

    matrix_shift.sort()

    return ''.join(matrix_shift[original_row_number])


def counting_sort(matrix: list):
    
    counting_list = [0] * 256
    for i in range(len(matrix)):
        counting_list[int.from_bytes(bytearray(matrix[i], 'utf-8'))] += 1
        

    k = 0
    matrix_sorted = [0] * len(matrix)
    for key in range(len(counting_list)):
        while counting_list[key] != 0:
            matrix_sorted[k] = key
            k += 1
            counting_list[key] -= 1
    
    return matrix_sorted

def shift_matrix_demaking(charset: str, Ms: int):

    matrix_BWT = [charset[symbol_index : symbol_index + Ms] for symbol_index in range(0, len(charset), Ms)]

    matrix_BWT.sort()

    while len(matrix_BWT[0]) != len(charset):

        for symbol_index in range(0, len(charset), Ms):
            matrix_BWT[int(symbol_index / Ms)] = charset[symbol_index : symbol_index + Ms] + matrix_BWT[int(symbol_index / Ms)]

        matrix_BWT.sort()
    
    return matrix_BWT

def BWT_permutations_stupid_decoding(charset: str, Ms = 8):

    original_row_number = int.from_bytes(binary_to_hex(charset[:Ms]))

    matrix_shift = shift_matrix_demaking(charset[Ms:], Ms)

    matrix_shift.sort()

    return ''.join(matrix_shift[original_row_number])