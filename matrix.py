def matrix_power(matrix, power):
  while power:
    new_matrix = []
    size = len(matrix)
    for i in range(size):
      new_row = []
      for j in range(size):
        sum_value = 0
        for k in range(size):
          sum_value += matrix[i][k] * matrix[k][j]
        new_row.append(sum_value)
      new_matrix.append(new_row)
    matrix = new_matrix
    power -= 1
  return matrix