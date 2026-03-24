from Algorithms import *
import gc

files_to_test = ["black_white_image.txt", "colorful_image.txt",
                 "grayscale_image.txt", "assets/warandpeace.txt", 
                 "assets/enwik9.pmd", "assets/r.saver64.exe"]

def Huffman_nadstroika(data, P):
    codes = Huffman_encoding(hex_to_binary(data), P)

    result = ''

    for symbol in data:
        result += codes[symbol]

    return result


for file_test in files_to_test:
    with open("Лаба 1 сем 4/" + file_test, 'rb') as file:
        
        if file_test != "assets/enwik9.pmd":
            data = file.read()
        else:
            data = file.read(10**7)

        P, H = get_entropy(data, 8)

        file_size = len(data)
        result = len(Huffman_nadstroika(data, P))


    print(file_test, result, file_size)

    gc.collect()