# -*- coding: utf-8 -*-
"""
    To run this code, you need to install the simple_draw library by entering the following command in the terminal:
        pip install simple_draw
"""
from typing import Final
import simple_draw as sd
from text_showing import Text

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

if __name__ == "__main__":
    list_snowflakes_coord = create_new_snowflakes_coords(COUNT_NEW_SNOWFLAKES)
    iteration = 0
    show_text = Text("Happy New\nYear\n My Friends!", X_MAX, Y_MAX)

    while len(list_snowflakes_coord) < MAX_SNOWFLAKES_TO_PAUSE:
        sd.clear_screen()
        sd.start_drawing()
        show_text.show()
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
