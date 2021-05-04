from utils.Read_xyz import read_xyz
from utils.ILS import get_distance_matrix
import numpy as np

def distance_matrix(ind):
    coords = read_xyz(ind)
    distances = get_distance_matrix(np.array(coords))
    return distances




if __name__ == '__main__':
    m = distance_matrix(1)
    print(f'{np.median(m.reshape(-1))}, {m.mean()}, {m.std()}')
