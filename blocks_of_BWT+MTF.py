from Algorithms.BWT import BWT_encoding, BWT_permutations_stupid_decoding
from Algorithms.MTF import MTF_encoding, MTF_decoding
from Algorithms.supplements import *
import matplotlib.pyplot as plt

start = 8 * 1024
end = 32 * 1024
step = 8 * 1024

files_to_test = ["black_white_image.txt", "colorful_image.txt",
                 "grayscale_image.txt", "assets/warandpeace.txt", 
                 "assets/enwik9.pmd", "assets/r.saver64.exe"]

for block_size in range(start, end, step):

    entropies_dict = {}
    print()
    print(block_size)

    for file_test in files_to_test:
        with open("Лаба 1 сем 4/" + file_test, 'rb') as file:
            
            result = 0
            file_size = 0

            while True:
                
                block = file.read(block_size)
                if not block:
                    break

                file_size += len(block) * 8
                result += len(BWT_encoding(hex_to_binary(block)))


        print(file_test, result, file_size)
