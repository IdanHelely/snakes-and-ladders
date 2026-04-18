from CellUpdateError import CellUpdateError


class Cell:

    def __init__(self, position, cell_type="R"):
        self.__check_init(position, cell_type)
        self.position = position
        self.cell_type = cell_type
        self.next = None
        self.leap = None

    @staticmethod
    def __check_init(position, cell_type):
        if type(cell_type) is not str:
            raise TypeError(f"the cell type {cell_type} is not of type string")
        if type(position) is not int:
            raise TypeError(f"the position {position} is not of type int")

        if not cell_type in ("R", "L", "S"):
            raise ValueError(f'the cell type {cell_type} is not one of ("R","L", "S")')
        if position < 0:
            raise TypeError(f"the position {position} cannot be negative")

    def update_next(self, next_cell):
        if not isinstance(next_cell, Cell) or self.next is not None:
            raise CellUpdateError()
        if next_cell.position != self.position + 1:
            raise ValueError(f"the next cell {next_cell} does not come after the current cell {self.position}")
        self.next = next_cell

    def update_leap(self, leap):
        if self.cell_type == "R" or self.leap is not None or not isinstance(leap, Cell):
            raise CellUpdateError()
        if self.cell_type == "L" and self.position > leap.position:
            raise ValueError("the leap cannot be less then the position if the cell type is L")
        if self.cell_type == "S" and self.position < leap.position:
            raise ValueError("the leap cannot exceed the position if the cell type is S")
        self.leap = leap

    def __eq__(self, other):

        if not other or self.position is None or other.position is None:
            return False
        return self.position == other.position

    def __repr__(self):
        extra = self.leap.position if self.cell_type != "R" and self.leap is not None else ""
        return f"{self.position}:{self.cell_type}->{extra}"