# table.py

def row_sums(matrix):
    if not matrix:
        return []
    result = []
    for row in matrix:
        result.append(sum(row))
    return result

def column_sums(matrix):
    if not matrix:
        return []
    columns_count = len(matrix[0])
    result = []
    for col in range(columns_count):
        col_sum = 0
        for row in matrix:
            col_sum += row[col]
        result.append(col_sum)
    return result
