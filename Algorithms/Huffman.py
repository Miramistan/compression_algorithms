class Node:
    def __init__(self, count, symbol):
        self.left = None
        self.right = None
        self.parent = None
        self.symbol = symbol
        self.count = count
    def __lt__(self, other):
        return self.count < other.count
    
    
def tree_traversal(cur_node: Node, symbols_codes: dict) -> dict:

    if cur_node.parent != None:

        #print(cur_node.left, cur_node.symbol)
        #print(cur_node.right, cur_node.symbol)

        checkist = True if cur_node.parent.left == cur_node else False

        symbols_codes[cur_node.symbol] = symbols_codes[cur_node.parent.symbol] + ('0' if checkist else '1')


    if cur_node.left != None:
        symbols_codes_1 = tree_traversal(cur_node.left, symbols_codes)
    else:
        symbols_codes_1 = {}

    if cur_node.right != None:
        symbols_codes_2 = tree_traversal(cur_node.right, symbols_codes)
    else:
        symbols_codes_2 = {}
        
    
    symbols_codes_result = {}
    #symbols_codes_result = {**symbols_codes, **symbols_codes_1, **symbols_codes_2}

    for symbol_code in symbols_codes.keys():
        symbols_codes_result[symbol_code] = symbols_codes[symbol_code]

    for symbol_code in symbols_codes_1.keys():
        symbols_codes_result[symbol_code] = symbols_codes_1[symbol_code]

    for symbol_code in symbols_codes_2.keys():
        symbols_codes_result[symbol_code] = symbols_codes_2[symbol_code]

    #print(symbols_codes_result, symbols_codes_1, symbols_codes_2)

    return symbols_codes_result


def Huffman_encoding(charset: str, P: dict):

    sorted_symbols = sorted([Node(P[symbol], symbol) for symbol in P.keys()])

    while len(sorted_symbols) > 1:

        left_node = sorted_symbols[0]
        right_node = sorted_symbols[1]
        
        their_count = left_node.count + right_node.count
        their_symbol = left_node.symbol + right_node.symbol
        their_parent = Node(their_count, their_symbol)
        their_parent.left = left_node
        their_parent.right = right_node

        left_node.parent = their_parent
        right_node.parent = their_parent

        if len(sorted_symbols) > 1:
            sorted_symbols.pop(0)
            sorted_symbols.pop(0)
        sorted_symbols.append(their_parent)
        sorted_symbols.sort()

    #print(their_parent.symbol)
    #print(sorted_symbols)

    symbols_codes = tree_traversal(their_parent, {their_parent.symbol: ''})

    memorize_to_delete = []

    for symbol in symbols_codes.keys():
        if len(symbol) > 1:
            memorize_to_delete.append(symbol)
    
    for symbol in memorize_to_delete:
        symbols_codes.pop(symbol)

    return symbols_codes


