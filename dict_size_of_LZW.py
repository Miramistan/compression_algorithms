from Algorithms import *
import gc

start = 8 * 8
end = 32 * 8
step = 8 * 8

files_to_test = ["black_white_image.txt", "colorful_image.txt",
                 "grayscale_image.txt", "assets/warandpeace.txt", 
                 "assets/enwik9.pmd", "assets/r.saver64.exe"]

ascii_symbols = [
    '\x00', '\x01', '\x02', '\x03', '\x04', '\x05', '\x06', '\x07', '\x08', '\t', '\n', '\x0b', '\x0c', '\r', '\x0e', '\x0f',
    '\x10', '\x11', '\x12', '\x13', '\x14', '\x15', '\x16', '\x17', '\x18', '\x19', '\x1a', '\x1b', '\x1c', '\x1d', '\x1e', '\x1f',
    ' ', '!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/',
    '0', '1', '2', '3', '4', '5', '6', '7', '8', '9', ':', ';', '<', '=', '>', '?',
    '@', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O',
    'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', '[', '\\', ']', '^', '_',
    '`', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o',
    'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', '{', '|', '}', '~', '\x7f'
]
ascii_symbols = [bytes([i]) for i in range(len(ascii_symbols))]

for dict_size in range(start, end, step):

    entropies_dict = {}
    print()
    print(dict_size)

    for file_test in files_to_test:
        with open("Лаба 1 сем 4/" + file_test, 'rb') as file:
            
            if file_test != "assets/enwik9.pmd":
                data = file.read()
            else:
                data = file.read(10**7)

            file_size = len(data)
            result = LZW_encoding(hex_to_binary(data), dict_size, 8, ascii_symbols)


        print(file_test, len(result), file_size)
        print(result[:50])

        gc.collect()