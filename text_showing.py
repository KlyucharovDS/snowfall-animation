# -*- coding: utf-8 -*-
from typing import Final
import simple_draw as sd

class Text:
    _LETTER_HEIGHT = 50
    _LETTER_WIDTH = 30
    _LETTER_SPACING = 15
    _LINE_SPACING = 80

    def __init__(self, text: str, wigth: int, high: int,
                 text_color: tuple((int, int, int)), background_color: tuple((int, int, int))) -> None:
        self.text = text
        self._max_wight: Final[int] = wigth
        self._max_high: Final[int] = high
        self._text_color: tuple[int, int, int] = text_color
        self._background_color: Final[tuple[int, int, int]] = background_color

    @property
    def text(self) -> list([str,str,str]):
        return self._text.copy()

    @text.setter
    def text(self, text: str) -> None:
        self._text: list(str) = text.splitlines()

    @property
    def text_color(self) -> tuple((int, int, int)):
        return self._text_color

    @text_color.setter
    def text_color(self, text_color: tuple((int, int, int))) -> None:
        self._text_color = text_color

    @staticmethod
    def _draw_vector_letter(char: str, start_x: int, start_y: int, color: tuple):
        """
        The method is draw one character using vectoring lines.
        Coordinates are set relatively to start_x, start_y with scale from 0 to 1.
        """
        w = Text._LETTER_WIDTH
        h = Text._LETTER_HEIGHT

        # A-Z characters
        patterns = {
            # CAPITAL letters
            'A': [[(0, 0), (0.5, 1), (1, 0)], [(0.25, 0.4), (0.75, 0.4)]],
            'B': [[(0, 0), (0, 1), (0.7, 1), (0.8, 0.9), (0.8, 0.6), (0.7, 0.5), (0, 0.5)],
                  [(0, 0.5), (0.7, 0.5), (0.9, 0.4), (0.9, 0.1), (0.7, 0), (0, 0)]],
            'C': [[(1, 0.8), (1, 1), (0, 1), (0, 0), (1, 0), (1, 0.2)]],
            'D': [[(0, 0), (0, 1), (0.6, 1), (1, 0.5), (0.6, 0), (0, 0)]],
            'E': [[(1, 0), (0, 0), (0, 1), (1, 1)], [(0, 0.5), (0.8, 0.5)]],
            'F': [[(0, 0), (0, 1), (1, 1)], [(0, 0.5), (0.8, 0.5)]],
            'G': [[(1, 1), (0, 1), (0, 0), (1, 0), (1, 0.5), (0.5, 0.5)]],
            'H': [[(0, 0), (0, 1)], [(1, 0), (1, 1)], [(0, 0.5), (1, 0.5)]],
            'I': [[(0.5, 0), (0.5, 1)], [(0.2, 1), (0.8, 1)], [(0.2, 0), (0.8, 0)]],
            'J': [[(0.2, 1), (0.8, 1)], [(0.5, 1), (0.5, 0.2), (0.3, 0), (0, 0.2)]],
            'K': [[(0, 0), (0, 1)], [(1, 1), (0, 0.5), (1, 0)]],
            'L': [[(0, 1), (0, 0), (1, 0)]],
            'M': [[(0, 0), (0, 1), (0.5, 0), (1, 1), (1, 0)]],
            'N': [[(0, 0), (0, 1), (1, 0), (1, 1)]],
            'O': [[(0, 0), (0, 1), (1, 1), (1, 0), (0, 0)]],
            'P': [[(0, 0), (0, 1), (1, 1), (1, 0.5), (0, 0.5)]],
            'Q': [[(0, 0), (0, 1), (1, 1), (1, 0), (0, 0)], [(0.6, 0.3), (1, -0.1)]],
            'R': [[(0, 0), (0, 1), (1, 1), (1, 0.5), (0, 0.5)], [(0.3, 0.5), (1, 0)]],
            'S': [[(1, 1), (0, 1), (0, 0.5), (1, 0.5), (1, 0), (0, 0)]],
            'T': [[(0.5, 0), (0.5, 1)], [(0, 1), (1, 1)]],
            'U': [[(0, 1), (0, 0), (1, 0), (1, 1)]],
            'V': [[(0, 1), (0.5, 0), (1, 1)]],
            'W': [[(0, 1), (0.2, 0), (0.5, 0.6), (0.8, 0), (1, 1)]],
            'X': [[(0, 0), (1, 1)], [(0, 1), (1, 0)]],
            'Y': [[(0, 1), (0.5, 0.5)], [(1, 1), (0.5, 0.5)], [(0.5, 0.5), (0.5, 0)]],
            'Z': [[(0, 1), (1, 1), (0, 0), (1, 0)]],

            # lowercase letters
            'a': [[(1, 0), (1, 0.6), (0, 0.6), (0, 0), (1, 0.3)]],
            'b': [[(0, 1), (0, 0), (1, 0), (1, 0.6), (0, 0.6)]],
            'c': [[(1, 0.6), (0, 0.6), (0, 0), (1, 0)]],
            'd': [[(1, 1), (1, 0), (0, 0), (0, 0.6), (1, 0.6)]],
            'e': [[(1, 0), (0, 0), (0, 0.6), (1, 0.6), (1, 0.3), (0, 0.3)]],
            'f': [[(0.5, 0), (0.5, 1), (1, 1)], [(0.2, 0.6), (0.8, 0.6)]],
            'g': [[(1, 0.6), (0, 0.6), (0, 0), (1, 0), (1, -0.3), (0, -0.3)]],
            'h': [[(0, 1), (0, 0)], [(0, 0.6), (1, 0.6), (1, 0)]],
            'i': [[(0.5, 0), (0.5, 0.6)], [(0.5, 0.8), (0.5, 0.9)]],
            'j': [[(0.5, 0.6), (0.5, -0.3), (0, -0.3)], [(0.5, 0.8), (0.5, 0.9)]],
            'k': [[(0, 1), (0, 0)], [(1, 0.6), (0, 0.3), (1, 0)]],
            'l': [[(0.5, 1), (0.5, 0), (0.7, 0)]],
            'm': [[(0, 0), (0, 0.6), (0.5, 0.6), (0.5, 0)], [(0.5, 0.6), (1, 0.6), (1, 0)]],
            'n': [[(0, 0), (0, 0.6), (1, 0.6), (1, 0)]],
            'o': [[(0, 0), (0, 0.6), (1, 0.6), (1, 0), (0, 0)]],
            'p': [[(0, -0.3), (0, 0.6), (1, 0.6), (1, 0), (0, 0)]],
            'q': [[(1, -0.3), (1, 0.6), (0, 0.6), (0, 0), (1, 0)]],
            'r': [[(0, 0), (0, 0.6), (1, 0.6)]],
            's': [[(1, 0.6), (0, 0.6), (0, 0.3), (1, 0.3), (1, 0), (0, 0)]],
            't': [[(0.5, 1), (0.5, 0), (1, 0)], [(0.2, 0.6), (0.8, 0.6)]],
            'u': [[(0, 0.6), (0, 0), (1, 0), (1, 0.6)]],
            'v': [[(0, 0.6), (0.5, 0), (1, 0.6)]],
            'w': [[(0, 0.6), (0.2, 0), (0.5, 0.4), (0.8, 0), (1, 0.6)]],
            'x': [[(0, 0), (1, 0.6)], [(0, 0.6), (1, 0)]],
            'y': [[(0, 0.6), (0.5, 0)], [(1, 0.6), (0.5, 0), (0.1, -0.4)]],
            'z': [[(0, 0.6), (1, 0.6), (0, 0), (1, 0)]],

            # Digits and symbols
            '0': [[(0, 0), (0, 1), (1, 1), (1, 0), (0, 0)], [(0, 0), (1, 1)]],  # zero
            '1': [[(0.3, 0.7), (0.5, 1), (0.5, 0)], [(0.3, 0), (0.7, 0)]],
            '2': [[(0, 1), (1, 1), (1, 0.5), (0, 0), (1, 0)]],
            '3': [[(0, 1), (1, 1), (0.5, 0.5), (1, 0), (0, 0)]],
            '4': [[(0.8, 0), (0.8, 1)], [(0, 1), (0, 0.5), (1, 0.5)]],
            '5': [[(1, 1), (0, 1), (0, 0.5), (1, 0.5), (1, 0), (0, 0)]],
            '6': [[(1, 1), (0, 0.5), (0, 0), (1, 0), (1, 0.5), (0, 0.5)]],
            '7': [[(0, 1), (1, 1), (0.4, 0)]],
            '8': [[(0, 0.5), (0, 1), (1, 1), (1, 0.5), (0, 0.5), (0, 0), (1, 0), (1, 0.5)]],
            '9': [[(1, 0.5), (0, 0.5), (0, 1), (1, 1), (1, 0), (0, 0)]],
            '!': [[(0.5, 0.3), (0.5, 1)], [(0.5, 0), (0.5, 0.1)]],
            '?': [[(0, 0.7), (0.2, 1), (0.8, 1), (0.8, 0.5), (0.5, 0.5), (0.5, 0.3)], [(0.5, 0), (0.5, 0.1)]],
            '.': [[(0.4, 0), (0.6, 0), (0.6, 0.2), (0.4, 0.2), (0.4, 0)]],  # dot
            ',': [[(0.5, 0.2), (0.5, 0), (0.3, -0.2)]],
            "'": [[(0.5, 1), (0.5, 0.8), (0.3, 0.6)]],
            '-': [[(0, 0.5), (1, 0.5)]],
            ' ': []  # space
        }

        strokes = patterns.get(char, [])

        # When there isn't character in the dictionary, then draw "square" (instead error)
        if not strokes and char != ' ':
            strokes = [[(0, 0), (0, 1), (1, 1), (1, 0), (0, 0)]]

        for stroke in strokes:
            points = []
            for nx, ny in stroke:
                px = start_x + int(nx * w)
                py = start_y + int(ny * h)
                points.append(sd.get_point(px, py))

            if len(points) > 1:
                sd.lines(points, color=color, closed=False, width=3)

    def _draw_string_custom(self, curr_line: str, x: int, y: int, color: tuple) -> None:
        current_x = x
        for char in curr_line:
            self._draw_vector_letter(char, current_x, y, color)
            current_x += Text._LETTER_WIDTH + Text._LETTER_SPACING

    def show(self) -> None:
        line_space = 0
        for line in self._text:
            total_width_line = (len(line) * Text._LETTER_WIDTH) + ((len(line) - 1) * Text._LETTER_SPACING)
            x_start = (self._max_wight - total_width_line) // 2
            y_start = (self._max_high // 2 + 50) - line_space
            self._draw_string_custom(line, x_start, y_start, self._text_color)
            line_space += Text._LINE_SPACING

    def hide_text(self)-> None:
        curr_text_color = self.text_color
        self.text_color = self._background_color
        self.show()
        self.text_color = curr_text_color
