from .supplements import *

def MTF_encoding(charset: str):
    
    alphabet = {}
    symbols_queue = []
    result = ''

    for symbol in charset:
        if symbol not in symbols_queue:
            symbols_queue.append(symbol)
    
    symbols_queue.sort()

    for symbol_index, symbol in enumerate(symbols_queue):
        alphabet[symbol_index] = symbol

    for symbol in charset:
        
        symbol_index = symbols_queue.index(symbol)
        result += alphabet[symbol_index]

        symbols_queue.pop(symbol_index)
        symbols_queue.insert(0, symbol)
    
    return result

def MTF_decoding(charset: str):

    alphabet = {}
    symbols_queue = []
    result = ''

    for symbol in charset:
        if symbol not in symbols_queue:
            symbols_queue.append(symbol)
    
    symbols_queue.sort()

    for symbol_index, symbol in enumerate(symbols_queue):
        alphabet[symbol] = symbol_index

    for symbol in charset:
        
        result += symbols_queue[alphabet[symbol]]

        symbols_queue.remove(result[-1])
        symbols_queue.insert(0, result[-1])


    return result