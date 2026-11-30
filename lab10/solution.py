import numpy as np

def make_table(rows, columns):
    return np.arange(rows * columns).reshape(rows, columns).tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    return np.array(matrix)[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    matrix_chngd = np.array(matrix).copy()
    matrix_chngd[row_start:row_stop, column_start:column_stop] = value
    return matrix_chngd.tolist()