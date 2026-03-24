from .hex_to_binary import hex_to_binary

def meta_data_maker(is_repeat: int, count_of_symbols: int, Mc):
    return hex_to_binary((is_repeat * 128 + count_of_symbols).to_bytes(Mc // 8))