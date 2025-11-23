# -*- coding: utf-8 -*-
"""
    To run this code, you need to install the simple_draw library by entering the following command in the terminal:
        pip install simple_draw
"""
import simple_draw as sd

COUNT_NEW_SNOWFLAKES = 3
MAX_SNOWFLAKES_TO_PAUSE = 150
X_MAX = 1200
Y_MAX = 600

X_LEFT_SHIFTING = -30
X_RIGHT_SHIFTING = 30
MIN_Y_FALLS = 20
MAX_Y_FALLS = 50
sd.resolution = (X_MAX, Y_MAX)

X_SPAWN_DELTA = 10
Y_SPAWN_DELTA = 80

MIN_SIZEOF_SNOWFLAKES = 10
MAX_SIZEOF_SNOWFLAKES = 20

FALLING_SPEED = 4  # 1 - 10, where 1- is the minimum of speed and 10 - is the maximum of speed

# --- Константы для текста ---
TEXT_COLOR = sd.COLOR_YELLOW
LETTER_HEIGHT = 50
LETTER_WIDTH = 30
LETTER_SPACING = 15  # Расстояние между буквами
LINE_SPACING = 80    # Расстояние между строками

def create_new_snowflakes_coords(count_snowflakes: int) -> list[(int, int, int)]:
    list_coords = []
    for _ in range(count_snowflakes):
        x = sd.random_number(X_SPAWN_DELTA, X_MAX - X_SPAWN_DELTA)
        y = sd.random_number(Y_MAX - Y_SPAWN_DELTA, Y_MAX)
        list_coords.append([sd.random_number(MIN_SIZEOF_SNOWFLAKES, MAX_SIZEOF_SNOWFLAKES), x, y])
    return list_coords


def draw_snowflakes(count_snowflakes: int, coords: list, color: tuple[int, int, int]) -> None:
    if count_snowflakes != 0:
        count_snowflakes -= 1
        sd.snowflake(center=sd.get_point(coords[count_snowflakes][1], coords[count_snowflakes][2]),
                     length=coords[count_snowflakes][0], color=color)
        draw_snowflakes(count_snowflakes, coords, color)


def fall_snowflake(list_coord: list) -> list:
    ret_list = list_coord
    for i in range(len(ret_list)):
        if ret_list[i][2] > MAX_Y_FALLS:
            ret_list[i][1] += sd.random_number(X_LEFT_SHIFTING, X_RIGHT_SHIFTING)
            ret_list[i][2] -= sd.random_number(MIN_Y_FALLS, MAX_Y_FALLS)
        else:
            ret_list[i][2] = ret_list[i][0]
    return ret_list


# ------------------- Inscription --------------------------
def draw_vector_letter(char: str, start_x: int, start_y: int, color: tuple)-> None:
    w = LETTER_WIDTH
    h = LETTER_HEIGHT

    patterns = {
        'H': [
            [(0, 0), (0, 1)],
            [(1, 0), (1, 1)],
            [(0, 0.5), (1, 0.5)]
        ],
        'A': [
            [(0, 0), (0.5, 1), (1, 0)],
            [(0.25, 0.4), (0.75, 0.4)]
        ],
        'P': [
            [(0, 0), (0, 1), (1, 1), (1, 0.5), (0, 0.5)]
        ],
        'Y': [
            [(0, 1), (0.5, 0.5)],
            [(1, 1), (0.5, 0.5)],
            [(0.5, 0.5), (0.5, 0)]
        ],
        'N': [
            [(0, 0), (0, 1), (1, 0), (1, 1)]
        ],
        'E': [
            [(1, 0), (0, 0), (0, 1), (1, 1)],
            [(0, 0.5), (1, 0.5)]
        ],
        'W': [
            [(0, 1), (0.2, 0), (0.5, 0.8), (0.8, 0), (1, 1)]
        ],
        'R': [
            [(0, 0), (0, 1), (1, 1), (1, 0.5), (0, 0.5)],
            [(0.2, 0.5), (1, 0)]
        ],
        '!': [
            [(0.5, 0.3), (0.5, 1)],
            [(0.5, 0), (0.5, 0.1)]
        ],
        ' ': []
    }

    strokes = patterns.get(char.upper(), [])

    for stroke in strokes:
        points = []
        for nx, ny in stroke:
            px = start_x + int(nx * w)
            py = start_y + int(ny * h)
            points.append(sd.get_point(px, py))

        if len(points) > 1:
            sd.lines(points, color=color, closed=False, width=3)


def draw_string_custom(text: str, x: int, y: int, color: tuple)-> None:
    current_x = x
    for char in text:
        draw_vector_letter(char, current_x, y, color)
        current_x += LETTER_WIDTH + LETTER_SPACING


def show_happy_new_year() -> None:

    line_1 = "HAPPY NEW"
    total_width_line2 = (len(line_1) * LETTER_WIDTH) + ((len(line_1) - 1) * LETTER_SPACING)
    x1_start = (X_MAX - total_width_line2) // 2
    y1_start = Y_MAX // 2 + 50
    draw_string_custom(line_1, x1_start, y1_start, TEXT_COLOR)

    line_2 = "YEAR!"
    total_width_line2 = (len(line_2) * LETTER_WIDTH) + ((len(line_2) - 1) * LETTER_SPACING)
    x2_start = (X_MAX - total_width_line2) // 2
    y2_start = y1_start - LINE_SPACING
    draw_string_custom(line_2, x2_start, y2_start, TEXT_COLOR)
#-----------------------------------------------------------


if __name__ == "__main__":
    list_snowflakes_coord = create_new_snowflakes_coords(COUNT_NEW_SNOWFLAKES)
    iteration = 0
    while len(list_snowflakes_coord) < MAX_SNOWFLAKES_TO_PAUSE:
        sd.clear_screen()
        show_happy_new_year() # need to finish this procedure!
        sd.start_drawing()
        if iteration == 2:
            iteration = 0
            list_snowflakes_coord.extend(create_new_snowflakes_coords(COUNT_NEW_SNOWFLAKES))
        draw_snowflakes(len(list_snowflakes_coord), list_snowflakes_coord, sd.COLOR_WHITE)
        sd.finish_drawing()
        sd.sleep(1 / FALLING_SPEED)
        list_snowflakes_coord = fall_snowflake(list_snowflakes_coord)
        if sd.user_want_exit():
            break
        iteration += 1
    sd.pause()
