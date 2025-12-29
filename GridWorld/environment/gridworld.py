from enum import Enum
import numpy as np

class StateTypes(Enum):
    START = -1
    TERMINAL = 10
    PIT = -10
    GENERAL = -1

class Actions(Enum):
    UP = 'up'
    DOWN = 'down'
    LEFT = 'left'
    RIGHT = 'right'

class GridWorld:
    def __init__(self, grid_size, pit_state, start_state):
        self._current_pos = start_state

        self.action_choices = [Actions.UP.value, Actions.DOWN.value, Actions.LEFT.value, Actions.RIGHT.value]
        self.action_probs = {
            Actions.UP.value: [0.7, 0.1, 0.1, 0.1],
            Actions.DOWN.value: [0.1, 0.7, 0.1, 0.1],
            Actions.LEFT.value: [0.1, 0.1, 0.7, 0.1],
            Actions.RIGHT.value: [0.1, 0.1, 0.1, 0.7]
        }
        self.action_methods = {
            Actions.UP.value: self._up,
            Actions.DOWN.value: self._down,
            Actions.LEFT.value: self._left,
            Actions.RIGHT.value: self._right
        }

        pit_row, pit_column = pit_state
        start_row, start_col = start_state

        self.grid = np.full((grid_size, grid_size), StateTypes.GENERAL.value)

        self.grid[start_row, start_col] = StateTypes.START.value
        self.grid[grid_size-1][grid_size-1] = StateTypes.TERMINAL.value
        self.grid[pit_row][pit_column] = StateTypes.PIT.value


    def move(self, action):
        probs = self.action_probs.get(action)
        if (probs is None):
            raise ValueError("Invalid action provided")

        st_action = np.random.choice(self.action_choices, p=probs)

        result = self.action_methods[st_action]()
        return result


    def _up(self):
        current_row, current_col = self._current_pos

        if (current_row == 0):
            return

        current_row -= 1
        self._current_pos = (current_row, current_col)

        return (self._current_pos, self.grid[self._current_pos])


    def _down(self):
        current_row, current_col = self._current_pos

        if (current_row == np.size(self.grid, axis=0)-1):
            return

        current_row += 1
        self._current_pos = (current_row, current_col)

        return (self._current_pos, self.grid[self._current_pos])


    def _left(self):
        current_row, current_col = self._current_pos

        if (current_col == 0):
            return

        current_col -= 1
        self._current_pos = (current_row, current_col)

        return (self._current_pos, self.grid[self._current_pos])


    def _right(self):
        current_row, current_col = self._current_pos

        if (current_col == np.size(self.grid, axis=1)-1):
            return

        current_col += 1
        self._current_pos = (current_row, current_col)

        return (self._current_pos, self.grid[self._current_pos])
