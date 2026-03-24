import numpy as np

def get_len(P: dict):
    
    counter = 0

    for p_i in P.keys():
        counter += P[p_i]
    
    return counter

def get_entropy(charset: str, symbol_length: int):
    
    symbols_counter = {}
    entropy = 0

    for symbol_index in range(0, len(charset), symbol_length):

        symbol = charset[symbol_index : symbol_index + symbol_length]

        if symbol not in symbols_counter.keys():
            symbols_counter[symbol] = 1
        else:
            symbols_counter[symbol] += 1

    for symbol in symbols_counter.keys():

        p_i = symbols_counter[symbol] / get_len(symbols_counter)
        
        entropy += p_i * np.log2(1 / p_i)
    
    return symbols_counter, entropy