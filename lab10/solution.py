import numpy as np

def make_table(rows, columns):
    return np.arange(rows * columns).reshape(rows, columns).tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    return np.array(matrix)[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    matrix_chngd = np.array(matrix).copy()
    matrix_chngd[row_start:row_stop, column_start:column_stop] = value
    return matrix_chngd.tolist()
def matrix_vector_product(matrix, vector):
    return (np.array(matrix) @ np.array(vector)).tolist()

def matrix_multiply(left, right):
    return (np.array(left) @ np.array(right)).tolist()

def transpose_matrix(matrix):
    return np.array(matrix).T.tolist()

def solve_system(matrix, vector):
    return np.round(np.linalg.solve(np.array(matrix), np.array(vector)), 6).tolist()

def tensor_channel_mean(tensor):
    return np.mean(np.array(tensor), axis=-1).tolist()

def point_distance(first, second):
    return round(float(np.linalg.norm(np.array(second) - np.array(first))), 6)