
class Matrix:
  def __init__(self, *rows):
    self.rows = rows
    self.number_of_columns = len(rows[0])
    self.number_of_rows = len(rows)
    pass

  def __repr__(self):
    return f"Matrix[{self.number_of_columns}x{self.number_of_rows}]{self.rows}"
  
def transpose(m):
  range_for_rows = range(m.number_of_rows)
  range_for_columns = range(m.number_of_columns)
  new_rows = [[None for x in range_for_rows] for x in range_for_columns]
  for i in range_for_columns:
    for j in range_for_rows:
      new_rows[i][j] = m.rows[j][i]
  return Matrix(*new_rows)
