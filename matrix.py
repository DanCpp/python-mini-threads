def matrix_power(matrix: list[list[float]], power: int) -> list[list[float]]:
  assert matrix and len(matrix) == len(matrix[0]), "Matrix must be non-empty and square."
  while power:
    new_matrix: list[list[float]] = []
    size: int = len(matrix)
    for i in range(size):
      new_row: list[float] = []
      for j in range(size):
        sum_value: float = 0
        for k in range(size):
          sum_value += matrix[i][k] * matrix[k][j]
        new_row.append(sum_value)
      new_matrix.append(new_row)
    matrix = new_matrix
    power -= 1
  return matrix