import os
from pathlib import Path
MAX_RANGE = 425
def read_xyz(file_index):
    if 0 >= file_index or file_index > 425:
        raise AssertionError("file index out of range (1~425)")
    coord = []
    idx = str(file_index)
    if (10 <= file_index < 100):
        idx = "0" + idx
    elif (0 < file_index < 10):
        idx = "00" + idx
    p = "datasets/Silver_Nanoparticle_Data_Set/"
    path = Path(p + "000" + idx + ".xyz")
    with open(path, "r") as file:
        checksum = int(file.readline())
        file.readline()
        # print("the list of coordinations: ")
        while checksum > 0:
            line = file.readline()
            if line == "":
                break
            pos = line.split()[1:]
            # print(pos)
            coord.append([float(i) for i in pos])
            checksum -= 1

#     print("total number of atoms: {}".format(len(coord)))
    # print(coord[0][1])
    return coord

if __name__ == '__main__':
    idx = input("index of file: ")
    read_xyz(int(idx))