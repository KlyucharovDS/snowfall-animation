# -*- coding: utf-8 -*-
from typing import Final
import simple_draw as sd

Color = tuple[int, int, int]


class Text:
    """
    A class to represent and render vector-based text.
    This class handles multi-line text rendering using vector graphics, supports
    multiple languages (English, Spanish, Russian), and provides functionality
    for automatic centering and color management.
    """

    _LETTER_HEIGHT = 50
    _LETTER_WIDTH = 30
    _LETTER_SPACING = 15
    _LINE_SPACING = 80

    def __init__(self, text: str, width: int, high: int,
                 text_color: tuple[int, int, int], background_color: tuple[int, int, int]) -> None:
        """
        Initializes the Text object.
        :param text: The initial string content to display.
        :param width: The maximum width of the screen/area (used for centering).
        :param high: The maximum height of the screen/area.
        :param text_color: The RGB color tuple for the text.
        :param background_color: The RGB color tuple for the background (used for hiding text).
        """
        self.text = text
        self._max_wight: Final[int] = width
        self._max_high: Final[int] = high
        self._text_color: Color = text_color
        self._background_color: Final[Color] = background_color

    @property
    def text(self) -> list[str]:
        """
        Gets a copy of the current text lines.

        :return: A list of strings representing the text lines.
        """
        return self._text.copy()

    @text.setter
    def text(self, text: str) -> None:
        """
        Sets the text content.
        Splits the input string into lines based on newline characters.
        :param text: The new string content.
        """
        self._text: list[str] = text.splitlines()

    def append_text(self, text: str) -> None:
        """
        Appends new text to the existing content.
        The input string is split into lines before being added to the internal list.
        :param text: The string to append.
        """
        self._text.extend(text.splitlines())

    @property
    def text_color(self) -> tuple[int, int, int]:
        """
        Gets the current color of the text.
        :return: An RGB tuple representing the color.
        """
        return self._text_color

    @text_color.setter
    def text_color(self, text_color: tuple[int, int, int]) -> None:
        """
        Sets a new color for the text.

        :param text_color: An RGB tuple representing the new color.
        """
        self._text_color = text_color

    @staticmethod
    def _draw_vector_letter(char: str, start_x: int, start_y: int, color: tuple[int, int, int]) -> None:
        """
        Draws a single character using vector lines.

        Coordinates are defined relatively to start_x and start_y with a scale
        from 0 to 1, which is then multiplied by the defined letter width and height.

        :param char: The character to draw.
        :param start_x: The X-coordinate of the character's bottom-left corner.
        :param start_y: The Y-coordinate of the character's bottom-left corner.
        :param color: The RGB color tuple for the character lines.
        """
        w = Text._LETTER_WIDTH
        h = Text._LETTER_HEIGHT

        # addition simbols for Spanish letters

        acute_upper = [[(0.5, 1.1), (0.8, 1.3)]]
        acute_lower = [[(0.5, 0.7), (0.8, 0.9)]]

        # Tilde ~
        # "wave" for Ñ letter
        tilde_upper = [[(0.2, 1.1), (0.4, 1.25), (0.6, 1.1), (0.8, 1.25)]]
        # "wave" for ñ letter
        tilde_lower = [[(0.2, 0.7), (0.4, 0.85), (0.6, 0.7), (0.8, 0.85)]]

        # Diaeresis/Umlaut
        umlaut_lower = [[(0.3, 0.7), (0.3, 0.8)], [(0.7, 0.7), (0.7, 0.8)]]
        umlaut_upper = [[(0.3, 1.1), (0.3, 1.2)], [(0.7, 1.1), (0.7, 1.2)]]

        shape_E = [[(1, 0), (0, 0), (0, 1), (1, 1)], [(0, 0.5), (0.8, 0.5)]]
        shape_I = [[(0.5, 0), (0.5, 1)], [(0.2, 1), (0.8, 1)], [(0.2, 0), (0.8, 0)]]
        shape_N = [[(0, 0), (0, 1), (1, 0), (1, 1)]]
        shape_O = [[(0, 0), (0, 1), (1, 1), (1, 0), (0, 0)]]
        shape_U = [[(0, 1), (0, 0), (1, 0), (1, 1)]]
        shape_a = [[(1, 0), (1, 0.6), (0, 0.6), (0, 0), (1, 0.3)]]
        shape_e = [[(1, 0), (0, 0), (0, 0.6), (1, 0.6), (1, 0.3), (0, 0.3)]]
        shape_n = [[(0, 0), (0, 0.6), (1, 0.6), (1, 0)]]
        shape_i = [[(0.5, 0), (0.5, 0.6)], [(0.5, 0.8), (0.5, 0.9)]]
        shape_u = [[(0, 0.6), (0, 0), (1, 0), (1, 0.6)]]
        shape_o = [[(0, 0), (0, 0.6), (1, 0.6), (1, 0), (0, 0)]]

        # A-Z characters
        patterns = {
            # English CAPITAL letters
            'A': shape_a,
            'B': [[(0, 0), (0, 1), (0.7, 1), (0.8, 0.9), (0.8, 0.6), (0.7, 0.5), (0, 0.5)],
                  [(0, 0.5), (0.7, 0.5), (0.9, 0.4), (0.9, 0.1), (0.7, 0), (0, 0)]],
            'C': [[(1, 0.8), (1, 1), (0, 1), (0, 0), (1, 0), (1, 0.2)]],
            'D': [[(0, 0), (0, 1), (0.6, 1), (1, 0.5), (0.6, 0), (0, 0)]],
            'E': shape_E,
            'F': [[(0, 0), (0, 1), (1, 1)], [(0, 0.5), (0.8, 0.5)]],
            'G': [[(1, 1), (0, 1), (0, 0), (1, 0), (1, 0.5), (0.5, 0.5)]],
            'H': [[(0, 0), (0, 1)], [(1, 0), (1, 1)], [(0, 0.5), (1, 0.5)]],
            'I': shape_I,
            'J': [[(0.2, 1), (0.8, 1)], [(0.5, 1), (0.5, 0.2), (0.3, 0), (0, 0.2)]],
            'K': [[(0, 0), (0, 1)], [(1, 1), (0, 0.5), (1, 0)]],
            'L': [[(0, 1), (0, 0), (1, 0)]],
            'M': [[(0, 0), (0, 1), (0.5, 0), (1, 1), (1, 0)]],
            'N': shape_N,
            'O': shape_O,
            'P': [[(0, 0), (0, 1), (1, 1), (1, 0.5), (0, 0.5)]],
            'Q': [[(0, 0), (0, 1), (1, 1), (1, 0), (0, 0)], [(0.6, 0.3), (1, -0.1)]],
            'R': [[(0, 0), (0, 1), (1, 1), (1, 0.5), (0, 0.5)], [(0.3, 0.5), (1, 0)]],
            'S': [[(1, 1), (0, 1), (0, 0.5), (1, 0.5), (1, 0), (0, 0)]],
            'T': [[(0.5, 0), (0.5, 1)], [(0, 1), (1, 1)]],
            'U': shape_U,
            'V': [[(0, 1), (0.5, 0), (1, 1)]],
            'W': [[(0, 1), (0.2, 0), (0.5, 0.6), (0.8, 0), (1, 1)]],
            'X': [[(0, 0), (1, 1)], [(0, 1), (1, 0)]],
            'Y': [[(0, 1), (0.5, 0.5)], [(1, 1), (0.5, 0.5)], [(0.5, 0.5), (0.5, 0)]],
            'Z': [[(0, 1), (1, 1), (0, 0), (1, 0)]],

            # English lowercase letters
            'a': shape_a,
            'b': [[(0, 1), (0, 0), (1, 0), (1, 0.6), (0, 0.6)]],
            'c': [[(1, 0.6), (0, 0.6), (0, 0), (1, 0)]],
            'd': [[(1, 1), (1, 0), (0, 0), (0, 0.6), (1, 0.6)]],
            'e': shape_e,
            'f': [[(0.5, 0), (0.5, 1), (1, 1)], [(0.2, 0.6), (0.8, 0.6)]],
            'g': [[(1, 0.6), (0, 0.6), (0, 0), (1, 0), (1, 0.6), (1, 0), (1, -0.3), (0, -0.3)]],
            'h': [[(0, 1), (0, 0)], [(0, 0.6), (1, 0.6), (1, 0)]],
            'i': shape_i,
            'j': [[(0.5, 0.6), (0.5, -0.3), (0, -0.3)], [(0.5, 0.8), (0.5, 0.9)]],
            'k': [[(0, 1), (0, 0)], [(1, 0.6), (0, 0.3), (1, 0)]],
            'l': [[(0.5, 1), (0.5, 0), (0.7, 0)]],
            'm': [[(0, 0), (0, 0.6), (0.5, 0.6), (0.5, 0)], [(0.5, 0.6), (1, 0.6), (1, 0)]],
            'n': shape_n,
            'o': shape_o,
            'p': [[(0, -0.1), (0, 0.6), (0.7, 0.6), (0.7, 0.2), (0, 0.2)]],
            'q': [[(1, -0.3), (1, 0.6), (0, 0.6), (0, 0), (1, 0)]],
            'r': [[(0, 0), (0, 0.6), (1, 0.6)]],
            's': [[(1, 0.6), (0, 0.6), (0, 0.3), (1, 0.3), (1, 0), (0, 0)]],
            't': [[(0.5, 1), (0.5, 0), (1, 0)], [(0.2, 0.6), (0.8, 0.6)]],
            'u': shape_u,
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
            '.': [[(0.45, 0), (0.55, 0), (0.55, 0.1), (0.45, 0.1), (0.45, 0)]],  # dot
            ',': [[(0.5, 0.2), (0.5, 0), (0.3, -0.2)]],
            "'": [[(0.5, 1), (0.5, 0.8), (0.3, 0.6)]],
            '-': [[(0, 0.5), (1, 0.5)]],
            ' ': [],  # space

            # Russian UPPERCASE letters
            'А': [[(0, 0), (0.5, 1), (1, 0)], [(0.25, 0.4), (0.75, 0.4)]],
            'Б': [[(0, 1), (0.8, 1)], [(0, 1), (0, 0)], [(0, 0.5), (0.8, 0.5), (0.8, 0), (0, 0)]],
            'В': [[(0, 0), (0, 1), (0.7, 1), (0.8, 0.9), (0.8, 0.6), (0.7, 0.5), (0, 0.5)],
                  [(0, 0.5), (0.7, 0.5), (0.9, 0.4), (0.9, 0.1), (0.7, 0), (0, 0)]],
            'Г': [[(0, 0), (0, 1), (0.8, 1)]],
            'Д': [[(0.2, 0.2), (0.2, 1), (0.8, 1), (0.8, 0.2), (0.2, 0.2), (0.8, 0.2)],
                  [(0.2, 0.2), (0, 0.2), (0, 0)],
                  [(0.8, 0.2), (1, 0.2), (1, 0)]],
            'Е': [[(1, 0), (0, 0), (0, 1), (1, 1)], [(0, 0.5), (0.8, 0.5)]],
            'Ё': [[(1, 0), (0, 0), (0, 1), (1, 1)], [(0, 0.5), (0.8, 0.5)],
                  [(0.3, 1.1), (0.3, 1.2)], [(0.7, 1.1), (0.7, 1.2)]],
            'Ж': [[(0, 0), (1, 1)], [(1, 0), (0, 1)], [(0.5, 0), (0.5, 1)]],
            'З': [[(0, 1), (0.8, 1), (1, 0.8), (0.5, 0.5), (1, 0.2), (0.8, 0), (0, 0)]],
            'И': [[(0, 0), (0, 1)], [(0, 0), (1, 1)], [(1, 0), (1, 1)]],
            'Й': [[(0, 0), (0, 1)], [(0, 0), (1, 1)], [(1, 0), (1, 1)],
                  [(0.2, 1.2), (0.5, 1.1), (0.8, 1.2)]],
            'К': [[(0, 0), (0, 1)], [(1, 1), (0, 0.5), (1, 0)]],
            'Л': [[(0, 0), (0.5, 1), (1, 0)]],
            'М': [[(0, 0), (0, 1), (0.5, 0), (1, 1), (1, 0)]],
            'Н': [[(0, 0), (0, 1)], [(1, 0), (1, 1)], [(0, 0.5), (1, 0.5)]],
            'О': [[(0, 0), (0, 1), (1, 1), (1, 0), (0, 0)]],
            'П': [[(0, 0), (0, 1), (1, 1), (1, 0)]],
            'Р': [[(0, 0), (0, 1), (1, 1), (1, 0.5), (0, 0.5)]],
            'С': [[(1, 0.8), (1, 1), (0, 1), (0, 0), (1, 0), (1, 0.2)]],
            'Т': [[(0.5, 0), (0.5, 1)], [(0, 1), (1, 1)]],
            'У': [[(0, 1), (0.5, 0.5)], [(1, 1), (0.2, 0)]],
            'Ф': [[(0.5, 1), (0.5, 0)], [(0, 0.8), (0.5, 1), (1, 0.8), (1, 0.2), (0.5, 0), (0, 0.2), (0, 0.8)]],
            'Х': [[(0, 0), (1, 1)], [(0, 1), (1, 0)]],
            'Ц': [[(0, 1), (0, 0), (0.9, 0), (0.9, 1)], [(0.9, 0), (1, -0.2)]],
            'Ч': [[(0, 1), (0, 0.5), (1, 0.5), (1, 1)], [(1, 0.5), (1, 0)]],
            'Ш': [[(0, 1), (0, 0), (1, 0), (1, 1)], [(0.5, 0), (0.5, 1)]],
            'Щ': [[(0, 1), (0, 0), (0.9, 0), (0.9, 1)], [(0.45, 0), (0.45, 1)],
                  [(0.9, 0), (1, -0.2)]],
            'Ъ': [[(0, 1), (0.6, 1)], [(0.3, 1), (0.3, 0)],
                  [(0.3, 0.5), (0.8, 0.5), (0.8, 0), (0.3, 0)]],
            'Ы': [[(0, 1), (0, 0)], [(0, 0.5), (0.5, 0.5), (0.5, 0), (0, 0)],
                  [(0.8, 1), (0.8, 0)]],
            'Ь': [[(0, 1), (0, 0)], [(0, 0.5), (0.6, 0.5), (0.6, 0), (0, 0)]],
            'Э': [[(0, 1), (1, 1), (1, 0), (0, 0)], [(0, 0.5), (1, 0.5)]],
            'Ю': [[(0, 1), (0, 0)], [(0, 0.5), (0.4, 0.5)],
                  [(0.4, 0), (0.4, 1), (1, 1), (1, 0), (0.4, 0)]],
            'Я': [[(1, 0), (1, 1)], [(1, 1), (0, 1), (0, 0.5), (1, 0.5)], [(0.5, 0.5), (0, 0)]],

            # Russian lowercase letters
            'а': [[(1, 0), (1, 0.6), (0, 0.6), (0, 0), (1, 0.3)]],
            'б': [[(0, 1), (0, 0.6), (0.6, 0.6), (0.6, 0), (0, 0)], [(0, 1), (0.5, 1)]],
            'в': [[(0, 0.6), (0, 0), (0.5, 0), (0.5, 0.3), (0, 0.3), (0.5, 0.6), (0, 0.6)]],
            'г': [[(0, 0), (0, 0.6), (0.6, 0.6)]],
            'д': [[(0.2, 0), (0.2, 0.6), (0.8, 0.6), (0.8, 0), (0.2, 0.0), (0.8, 0.0)],
                  [(0.2, 0), (0, 0), (0, -0.3)],
                  [(0.8, 0), (1, 0), (1, -0.3)]],

            'е': [[(1, 0.1), (0, 0.1), (0, 0.6), (1, 0.6), (1, 0.3), (0, 0.3)]],
            'ё': [[(1, 0.1), (0, 0.1), (0, 0.6), (1, 0.6), (1, 0.3), (0, 0.3)],
                  [(0.3, 0.8), (0.3, 0.9)], [(0.7, 0.8), (0.7, 0.9)]],
            'ж': [[(0, 0), (1, 0.6)], [(1, 0), (0, 0.6)], [(0.5, 0), (0.5, 0.6)]],
            'з': [[(0, 0.6), (0.6, 0.6), (0.6, 0.3), (0.3, 0.3)], [(0.6, 0.3), (0.6, 0), (0, 0)]],
            'и': [[(0, 0.6), (0, 0)], [(0, 0), (1, 0.6)], [(1, 0), (1, 0.6)]],
            'й': [[(0, 0.6), (0, 0)], [(0, 0), (1, 0.6)], [(1, 0), (1, 0.6)],
                  [(0.2, 0.8), (0.5, 0.7), (0.8, 0.8)]],
            'к': [[(0, 0), (0, 0.6)], [(1, 0.6), (0, 0.3), (1, 0)]],
            'л': [[(0, 0), (0.5, 0.6), (1, 0)]],
            'м': [[(0, 0), (0, 0.6), (0.5, 0), (1, 0.6), (1, 0)]],
            'н': [[(0, 0), (0, 0.6)], [(1, 0), (1, 0.6)], [(0, 0.3), (1, 0.3)]],
            'о': [[(0, 0), (0, 0.6), (1, 0.6), (1, 0), (0, 0)]],
            'п': [[(0, 0), (0, 0.6), (1, 0.6), (1, 0)]],
            'р': [[(0, -0.1), (0, 0.6), (0.7, 0.6), (0.7, 0.2), (0, 0.2)]],
            'с': [[(1, 0.5), (1, 0.6), (0, 0.6), (0, 0), (1, 0), (1, 0.1)]],
            'т': [[(0, 0.6), (1, 0.6)], [(0.5, 0), (0.5, 0.6)]],
            'у': [[(0, 0.6), (0.5, 0)], [(1, 0.6), (0.5, 0), (0.1, -0.4)]],
            'ф': [[(0.5, 0.7), (0.5, -0.2)], [(0.1, 0.3), (0.5, 0.6), (0.9, 0.3), (0.5, 0), (0.1, 0.3)]],
            'х': [[(0, 0), (1, 0.6)], [(0, 0.6), (1, 0)]],
            'ц': [[(0, 0.6), (0, 0), (0.9, 0), (0.9, 0.6)], [(0.9, 0), (1, -0.2)]],
            'ч': [[(0, 0.6), (0, 0.3), (1, 0.3), (1, 0.6)], [(1, 0.3), (1, 0)]],
            'ш': [[(0, 0.6), (0, 0), (1, 0), (1, 0.6)], [(0.5, 0), (0.5, 0.6)]],
            'щ': [[(0, 0.6), (0, 0), (0.9, 0), (0.9, 0.6)], [(0.45, 0), (0.45, 0.6)], [(0.9, 0), (1, -0.2)]],
            'ъ': [[(0, 0.6), (0.3, 0.6)], [(0.3, 0.6), (0.3, 0)],
                  [(0.3, 0.3), (0.7, 0.3), (0.7, 0), (0.3, 0)]],
            'ы': [[(0, 0.6), (0, 0)], [(0, 0.3), (0.4, 0.3), (0.4, 0), (0, 0)], [(0.7, 0.6), (0.7, 0)]],
            'ь': [[(0, 0.6), (0, 0)], [(0, 0.3), (0.5, 0.3), (0.5, 0), (0, 0)]],
            'э': [[(0, 0.6), (1, 0.6), (1, 0), (0, 0)], [(0, 0.3), (1, 0.3)]],
            'ю': [[(0, 0.6), (0, 0)], [(0, 0.3), (0.4, 0.3)],
                  [(0.4, 0), (0.4, 0.6), (1, 0.6), (1, 0), (0.4, 0)]],
            'я': [[(1, 0), (1, 0.6)], [(1, 0.6), (0.2, 0.6), (0.2, 0.3), (1, 0.3)], [(0.5, 0.3), (0, 0)]],

            # Spanish UPPERCASE letters
            'Á': shape_a + acute_upper,
            'É': shape_E + acute_upper,
            'Í': shape_I + acute_upper,
            'Ó': shape_O + acute_upper,
            'Ú': shape_U + acute_upper,
            'Ü': shape_U + umlaut_upper,
            'Ñ': shape_N + tilde_upper,

            # Spanish lowercase letters
            'á': shape_a + acute_lower,
            'é': shape_e + acute_lower,
            'í': shape_i + acute_lower,
            'ó': shape_o + acute_lower,
            'ú': shape_u + acute_lower,
            'ü': shape_u + umlaut_lower,
            'ñ': shape_n + tilde_lower,

            # Перевернутые знаки препинания
            # ¡ Inverted Exclamation
            '¡': [[(0.5, 0.9), (0.5, 1.0)],
                  [(0.5, 0.7), (0.5, -0.2)]],

            # ¿ Inverted Question
            '¿': [[(0.5, 0.9), (0.5, 1.0)],  # Точка (наверху)
                  [(0.5, 0.7), (0.5, 0.3), (0.8, 0.3), (0.8, -0.2), (0.2, -0.2)]]  # Крюк висит вниз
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

    def _draw_string_custom(self, curr_line: str, x: int, y: int, color: tuple[int, int, int]) -> None:
        """
        Draws a specific line of text starting at the given coordinates.
        Iterates through the string and renders each character using vector graphics,
        applying the defined letter spacing.
        :param curr_line: The string of text to draw.
        :param x: The starting X-coordinate.
        :param y: The starting Y-coordinate.
        :param color: The RGB color tuple for the text line.
        """
        current_x = x
        for char in curr_line:
            self._draw_vector_letter(char, current_x, y, color)
            current_x += Text._LETTER_WIDTH + Text._LETTER_SPACING

    def show(self) -> None:
        """
        Renders the complete text on the screen.
        Calculates the centering for each line based on the maximum screen width
        and draws the text line by line.
        """
        line_space = 0
        for line in self._text:
            total_width_line = (len(line) * Text._LETTER_WIDTH) + ((len(line) - 1) * Text._LETTER_SPACING)
            x_start = (self._max_wight - total_width_line) // 2
            y_start = (self._max_high // 2 + 50) - line_space
            self._draw_string_custom(line, x_start, y_start, self._text_color)
            line_space += Text._LINE_SPACING

    def hide_text(self) -> None:
        """
        Hides the text by redrawing it using the background color.

        Temporarily changes the text color to the background color, draws the text,
        and then restores the original text color.
        """
        curr_text_color = self.text_color
        self.text_color = self._background_color
        self.show()
        self.text_color = curr_text_color
