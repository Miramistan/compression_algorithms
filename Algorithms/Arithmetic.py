from supplements import *
import numpy as np

def arithmetic_encoding(charset: str, P: dict, Ms = 8):

    number_of_symbols = 0
    numbers_distribution = []
    numbers_place = {}
    left_border = 0
    right_border = 1
    overall_size = right_border - left_border

    for symbol in P.keys():
        numbers_distribution.append(number_of_symbols)
        number_of_symbols += P[symbol]
        numbers_place[symbol] = len(numbers_distribution) - 1

    numbers_distribution.append(number_of_symbols)

    for symbol_index in range(0, len(charset), Ms):

        size = right_border - left_border
        
        left_border *= number_of_symbols
        right_border = left_border + size * numbers_distribution[numbers_place[charset[symbol_index : symbol_index + 8]] + 1]
        left_border += size * numbers_distribution[numbers_place[charset[symbol_index : symbol_index + 8]]]

        left_border *= number_of_symbols
        right_border *= number_of_symbols

        overall_size *= number_of_symbols

    number_searchable = np.double(left_border + 1) / np.double(overall_size**2)
    right_border_double = np.double(right_border) / np.double(overall_size**2)

    if number_searchable == right_border_double:
        return f'Совпало, неприятно. Чиселко: {number_searchable}'
    else:
        return np.double(left_border + 1) / np.double(overall_size**2)