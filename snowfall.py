# -*- coding: utf-8 -*-
"""
    To run this code, you need to install the simple_draw library by entering the following command in the terminal:
        pip install simple_draw

    This module implements a snowfall animation with dynamic text rendering.

    It manages the generation, movement, and rendering of snowflakes using the
    simple_draw library, while interacting with a Text object to display
    messages during the animation.
"""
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


def create_new_snowflakes_coords(count_snowflakes: int) -> list[int]:
    """
    Generates a list of random coordinates and sizes for new snowflakes.

    :param count_snowflakes: The number of new snowflakes to generate.
    :return: A list of lists, where each inner list contains [size, x, y].
    """
    list_coords = []
    for _ in range(count_snowflakes):
        x = sd.random_number(X_SPAWN_DELTA, X_MAX - X_SPAWN_DELTA)
        y = sd.random_number(Y_MAX - Y_SPAWN_DELTA, Y_MAX)
        list_coords.append([sd.random_number(MIN_SIZEOF_SNOWFLAKES, MAX_SIZEOF_SNOWFLAKES), x, y])
    return list_coords


def draw_snowflakes(count_snowflakes: int, coords: list, color: tuple[int, int, int]) -> None:
    """
    Recursively draws snowflakes on the screen.

    Iterates through the list of coordinates and renders each snowflake
    using the simple_draw library.

    :param count_snowflakes: The number of snowflakes to draw (used for recursion depth).
    :param coords: A list of snowflake data [size, x, y].
    :param color: The RGB color tuple for the snowflakes.
    """
    if count_snowflakes != 0:
        count_snowflakes -= 1
        sd.snowflake(center=sd.get_point(coords[count_snowflakes][1], coords[count_snowflakes][2]),
                     length=coords[count_snowflakes][0], color=color)
        draw_snowflakes(count_snowflakes, coords, color)


def fall_snowflake(list_coord: list) -> list:
    """
    Updates the coordinates of snowflakes to simulate falling physics.

    Modifies the X and Y coordinates to create a falling and drifting effect.
    If a snowflake falls below the screen, it resets its position to the top
    with new random coordinates.

    :param list_coord: The current list of snowflake coordinates.
    :return: The updated list of snowflake coordinates.
    """
    ret_list = list_coord
    for i in range(len(ret_list)):
        if ret_list[i][2] > MAX_Y_FALLS:
            ret_list[i][1] += sd.random_number(X_LEFT_SHIFTING, X_RIGHT_SHIFTING)
            ret_list[i][2] -= sd.random_number(MIN_Y_FALLS, MAX_Y_FALLS)
        else:
            ret_list[i][2] = ret_list[i][0]
    return ret_list


def snowfall(entry_snowflakes_coord: list[int] | None, time_in_snowflakes: int) -> list[int]:
    """
    Runs the main animation loop for the snowfall effect.

    Handles the clearing of the screen, text rendering, snowflake generation,
    and the physics simulation loop. The loop continues until a specific number
    of new snowflakes have been added.

    :param entry_snowflakes_coord: The initial list of snowflake coordinates (or None to start fresh).
    :param time_in_snowflakes: A threshold for how many new snowflakes to spawn before returning.
                               Acts as a duration timer for this animation phase.
    :return: The final list of snowflake coordinates when the loop ends.
    """
    global show_text
    iteration = 0
    if entry_snowflakes_coord is None or not isinstance(entry_snowflakes_coord, list):
        snowflakes_coord = create_new_snowflakes_coords(COUNT_NEW_SNOWFLAKES)
    else:
        snowflakes_coord = entry_snowflakes_coord
    old_list_snowflakes_coord_len = len(snowflakes_coord)
    list_snowflakes_coord_len = 0
    show_text.show()

    while list_snowflakes_coord_len < time_in_snowflakes:
        sd.clear_screen()
        sd.start_drawing()
        show_text.show()
        if iteration == 2:
            iteration = 0
            snowflakes_coord.extend(create_new_snowflakes_coords(COUNT_NEW_SNOWFLAKES))
        draw_snowflakes(len(snowflakes_coord), snowflakes_coord, sd.COLOR_WHITE)
        sd.finish_drawing()
        sd.sleep(1 / FALLING_SPEED)
        snowflakes_coord = fall_snowflake(snowflakes_coord)
        if sd.user_want_exit():
            break
        iteration += 1
        list_snowflakes_coord_len = len(snowflakes_coord) - old_list_snowflakes_coord_len
    return snowflakes_coord


if __name__ == "__main__":
    show_text = Text("Let it snow...", X_MAX, Y_MAX, sd.COLOR_YELLOW, sd.background_color)
    list_snowflakes_coord = snowfall(entry_snowflakes_coord=None, time_in_snowflakes=50)
    show_text.append_text('Happy New\nYear,\nFriends!')
    list_snowflakes_coord = snowfall(entry_snowflakes_coord=list_snowflakes_coord, time_in_snowflakes=50)

    show_text.text = "Let it snow...\nFeliz año nuevo,\nAmigos!"
    list_snowflakes_coord = snowfall(entry_snowflakes_coord=list_snowflakes_coord, time_in_snowflakes=50)
    show_text.hide_text()
    show_text.text = "Let it snow...\nС Новым Годом,\n Друзья!"
    list_snowflakes_coord = snowfall(entry_snowflakes_coord=list_snowflakes_coord, time_in_snowflakes=0)
    sd.pause()
    sd.user_want_exit()
