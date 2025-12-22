from enum import Enum
import numpy as np

class StateTypes(Enum):
    START = -1
    TERMINAL = 10
    PIT = -10
    GENERAL = -1

class GridWorld:
    def __init__(self, grid_size, pit_state, start_state):
        self._current_pos = start_state

        pit_row, pit_column = pit_state
        start_row, start_col = start_state

        self.grid = np.full((grid_size, grid_size), StateTypes.GENERAL.value)

        self.grid[start_row, start_col] = StateTypes.START.value
        self.grid[grid_size-1][grid_size-1] = StateTypes.TERMINAL.value
        self.grid[pit_row][pit_column] = StateTypes.PIT.value


