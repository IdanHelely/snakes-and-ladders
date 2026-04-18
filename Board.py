from Cell import Cell


class Board:

    def __init__(self, board_width=5, board_height=5,
                 snakes_ladders={'L': {3: 9, 5: 11, 6: 24}, 'S': {20: 4, 16: 2, 18: 10}}):
        self.__check_init(board_width, board_height, snakes_ladders)
        self.board_width = board_width
        self.board_height = board_height
        self.snakes_ladders = snakes_ladders
        self.__size = self.board_width * self.board_height
        self.__create_grid()
        self.__current_cell = self.__grid

    def __check_init(self, board_width, board_height, snakes_ladders):
        type_errors_array = [
            {"condition": type(board_width) is int, "msg": "incorrect type of board width"},
            {"condition": type(board_height) is int, "msg": "incorrect type of board height"},
            {"condition": isinstance(snakes_ladders, dict), "msg": "snakes_ladders is not a dictionary"}, ]
        for err in type_errors_array:
            condition, msg = err.values()
            if not condition:
                raise TypeError(msg)

        value_error_array = [
            {"condition": board_width > 4, "msg": "board width must be larger then 4"},
            {"condition": board_width <= board_height,
             "msg": "board height must either be equal to or larger then board width"},
            {"condition": "S" in snakes_ladders and "L" in snakes_ladders,
             "msg": "snake_ladders is missing either ladders or snakes key"},
        ]

        for err in value_error_array:
            condition, msg = err.values()
            if not condition:
                raise ValueError(msg)
        self.__check_snakes_end_point(snakes_ladders)

    @staticmethod
    def __check_snakes_end_point(snakes_ladders):
        def get_cell_type(cell_name):
            return "ladder" if cell_name == "L" else "snake"

        for cell_type, spacial_cell in snakes_ladders.items():
            for cell in spacial_cell:
                cell_pointer = spacial_cell[cell]
                other_cells = snakes_ladders["L" if cell_type == "S" else "S"]
                if cell_pointer in spacial_cell:
                    raise ValueError(
                        f'the {get_cell_type(cell_type)} {cell} is pointing to a {get_cell_type(cell_type)}')
                elif cell_pointer in [*other_cells.keys(), *other_cells.values()]:
                    raise ValueError(
                        f'the {get_cell_type(cell_type)} {cell} is pointing to a {get_cell_type("L" if cell_type == "S" else "S")}')

    def __create_grid(self):
        # creates the grid itself
        cells = {}
        for index in range(self.__size, 0, -1):
            # goes over the grid backwards
            cell_type = self.__get_cell_type(index)
            # checks if the cell has been created before
            if index not in cells:
                cells[index] = Cell(index, cell_type)
            current_cell = cells.get(index)
            # update the leap and the cell
            prev_cell = cells.get(index + 1, None)
            if prev_cell is not None:
                current_cell.update_next(prev_cell)
            if cell_type != "R":
                leap_index = self.snakes_ladders[cell_type][index]
                if leap_index not in cells:
                    cells[leap_index] = Cell(leap_index, self.__get_cell_type(leap_index))
                current_cell.update_leap(cells[leap_index])
        self.__grid = cells.get(1)

    def __get_cell_type(self, cell_index):
        for ladder_type in ("L", "S"):
            if cell_index in self.snakes_ladders[ladder_type]:
                return ladder_type
        return "R"

    def __iter__(self):
        self.__current_cell = self.__grid
        return self

    def __next__(self):
        if self.__current_cell is None:
            raise StopIteration
        return_val = self.__current_cell
        self.__current_cell = self.__current_cell.next

        return return_val

    def __repr__(self):
        board_repr = ""
        ladder_snake_positions = {}  # Dictionary to map ladders and snakes to their destinations

        # Collect ladder and snake positions
        for cell in self:
            if cell.cell_type in {"L", "S"}:
                ladder_snake_positions[cell.position] = (
                    cell.leap.position,
                    cell.cell_type,
                )

        for row in range(self.board_height):
            row_repr = ""
            for col in range(self.board_width):
                cell_num = row * self.board_width + col + 1
                if cell_num in ladder_snake_positions:
                    target, cell_type = ladder_snake_positions[cell_num]
                    if cell_type == "L":
                        row_repr += f"[L{cell_num:02d}->{target:02d}]"
                    elif cell_type == "S":
                        row_repr += f"[S{cell_num:02d}->{target:02d}]"
                else:
                    row_repr += f"[{cell_num:02d}]"
            board_repr = row_repr + "\n" + board_repr  # Reverse row order to mimic game style
        return board_repr

    def get_grid(self):
        return self.__grid

    def reset_position(self):
        self.__current_cell = self.__grid

    def __len__(self):
        return self.__size
