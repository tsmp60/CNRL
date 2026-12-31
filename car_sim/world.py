# [#] -> wall/block cell
# [.] -> open cell 
# [S] -> start position
# [G] -> Goal position

import math 


# 14 row, 20 columns = 280 cells
DEFAULT_LAYOUT = (
    '####################',
    '#S...#.............#',
    '#....#.............#',
    '#....#.............#',
    '#....#.............#',
    '#..................#',
    '#.............#....#',
    '#.............#....#',
    '#.............#....#',
    '#.............#....#',
    '#..................#',
    '#..................#',
    '#..............G...#',
    '####################',
)

class GridWorld:
    def __init__(self, layout):
        if not layout:
            raise ValueError("The map cannot be empty")

        expected_width = len(layout[0])
        if any(len(row_text) != expected_width for row_text in layout):
            raise ValueError("Every map row must have the same width.")

        
        self.rows = len(layout)
        self.columns = expected_width
        self.grid = []
        self.start_cell = None
        self.goal_cell = None

        for row_index, row_text in enumerate(layout):
            numeric_row = []

            for column_index, symbol in enumerate(row_text):
                cell = (row_index, column_index)

                if symbol == '#':
                    numeric_row.append(1)
                elif symbol in '.SG':
                    numeric_row.append(0)
                else:
                    raise ValueError(f"Unknown map symbol: {symbol}")

                if symbol == 'S':
                    if self.start_cell is not None:
                        raise ValueError("The map has more then one start")
                    self.start_cell = cell

                if symbol == 'G':
                    if self.goal_cell is not None:
                        raise ValueError("The map has more then one goal.")
                    self.goal_cell = cell

            self.grid.append(numeric_row)

        if self.start_cell is None:
            raise ValueError("The map needs one start cell marked S")
        
        if self.goal_cell is None:
            raise ValueError("The map needs one goal cell marked G")

    def is_walkable(self, cell):
        row, column = cell

        inside_map = (
            0 <= row < self.rows
            and 0 <= column < self.columns
        )
        if not inside_map:
            return False

        return self.grid[row][column] == 0


    def cell_to_position(self, cell):
        row, column = cell 
        position_x = column + 0.5
        position_y = row + 0.5
        return position_x, position_y

    def position_to_cell(self, position_x, position_y):
        row = math.floor(position_y)
        column = math.floor(position_x)
        return row, column

        