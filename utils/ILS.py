import numpy as np

'''
High efficiency distance calculator for batched data.
Notice that distance is symmetrical, we avoid duplicated work in this code, hence imporve efficiency.
'''
def get_distance_matrix(point_set):
    count = 0
    point_set = point_set.reshape((point_set.shape[0], -1))
    def dis_func(x):
        nonlocal count
        count = count + 1
        # input = np.tile(x, (point_set.shape[0], 1))
        input = point_set[count:, ...]
        output = np.linalg.norm(input - x, axis=1)
        return np.concatenate((np.zeros(count), output))

    output = np.apply_along_axis(dis_func, axis=1, arr=point_set)

#     print(f'input number of entry: {point_set.shape[0]}; output matrix size: {output.shape}')
    return output.T + output

'''
Impelementation of Iterative Label Spreading
parameters:
    point_set: The matrix of points to be clustered. The first dimension must be index for entries of data
    initial_set: The matrix of points initially labeled. The first dimension must be index for entries of data
return:
    [((a, b), c)]
    A sequnece of points that indicates the order to be labeled. Each tuple has form ((a, b), c), where
    a is the newly labeled, b is the closest labeled point to a, and c is distance.
'''
def ILS(point_set, initial_set):
    distance_matrix = get_distance_matrix(np.concatenate((point_set, initial_set)))
    unlabel_index = [x for x in range(0, point_set.shape[0])]
    label_index = [x for x in range(point_set.shape[0], point_set.shape[0]+initial_set.shape[0])]
    output = []
    while len(unlabel_index) != 0:
        # min_dis = distance_matrix[unlabel_index[0], label_index[0]]
        range_matrix = distance_matrix[np.array(label_index)[:, None], np.array(unlabel_index)]
        min_ind = np.unravel_index(np.argmin(range_matrix), range_matrix.shape)
        min_value = range_matrix[min_ind]
        c = unlabel_index.pop(min_ind[1])
        label_index.append(c)
        output.append((c, label_index[min_ind[0]], min_value))
    print(f'ILS result length: {len(output)}')
    return np.array(output)


if __name__ == '__main__':
    easy_one = np.random.random((5, 2))
    toy_unlabeled = np.random.random((424, 13))  # 15 entries with shape 5x10x10
    # (get_distance_matrix(easy_one))
    # output = ILS(easy_one, np.random.random((1, 2)))
    # print(f'label sequence length: {len(output)}')
    sequence = ILS(easy_one[1:, ...], easy_one[:1, ...])
    order = sequence[:, 0].reshape(-1).astype('int') + 1
    order = np.insert(order, 0, 0)
    reorder_X = easy_one[order]
    print(reorder_X)