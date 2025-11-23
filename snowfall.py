# -*- coding: utf-8 -*-
import simple_draw as sd

# Пригодятся функции
# sd.get_point()
# sd.snowflake()
# sd.sleep()
# sd.random_number()
# sd.user_want_exit()

# defining global coordinates
COUNT_NEW_SNOWFLAKES = 20  # number of new snowflakes
X_MAX = 1200  # max wight in pixels of the drawing window
Y_MAX = 700  # max high *in pixels of the drawing windows
sd.resolution = (X_MAX, Y_MAX)


def create_new_snowflakes_coords(count_snowflakes: int) -> list[(int, int, int)]:
    x = 0
    list_coords = []
    y_range_min = 620
    y_range_max = y_range_min + 100
    for _ in range(count_snowflakes):
        y = sd.random_number(y_range_min, y_range_max)
        list_coords.append([sd.random_number(10, 20), x, y])
        x += sd.random_number(10, 100)
        if x >= (X_MAX - 10):
            x = 0
            y_range_min = y_range_min + 50
            y_range_max = y_range_min + 150
    return list_coords


def draw_snowflakes(n: int, coords: list, color: tuple[int, int, int]) -> None:
    if n != 0:
        n -= 1
        sd.snowflake(center=sd.get_point(coords[n][1], coords[n][2]), length=coords[n][0], color=color)
        draw_snowflakes(n, coords, color)


def fall_snowflake(list_coord: list) -> list:
    ret_list = list_coord
    for i, snowflake in enumerate(ret_list):
        if snowflake[2] <= 3:
            ret_list.remove(snowflake)
            ret_list.extend(create_new_snowflakes_coords(1))
        else:
            ret_list[i][1] += sd.random_number(0, 10)
            ret_list[i][2] -= sd.random_number(20, 100)
    return ret_list


if __name__ == "__main__":
    # creating a coords of beginning snowflakes coordinates
    count_of_snow_flakes = COUNT_NEW_SNOWFLAKES
    list_snowflakes_coord = create_new_snowflakes_coords(count_of_snow_flakes)
    iteration = 0
    # behavior of snowfall
    while True:
        if iteration == 2:
            iteration = 0
            list_snowflakes_coord.extend(create_new_snowflakes_coords(COUNT_NEW_SNOWFLAKES))
            count_of_snow_flakes = len(list_snowflakes_coord)
        sd.start_drawing()
        draw_snowflakes(count_of_snow_flakes, list_snowflakes_coord, sd.COLOR_WHITE)
        sd.finish_drawing()
        sd.sleep(0.5)
        draw_snowflakes(count_of_snow_flakes, list_snowflakes_coord, sd.background_color)
        list_snowflakes_coord = fall_snowflake(list_snowflakes_coord)
        if sd.user_want_exit():
            break
        iteration += 1
    # sd.pause()
    # while True:
    #     sd.clear_screen()
    #     snowfall(count_snowflakes,list_snowflakes_coord)
    #     # sd.sleep(0.1)
#
#     # if sd.user_want_exit():
#     break


# подсказка! для ускорения отрисовки можно
#  - убрать clear_screen()
#  - в начале рисования всех снежинок вызвать sd.start_drawing()
#  - на старом месте снежинки отрисовать её же, но цветом sd.background_color
#  - сдвинуть снежинку
#  - отрисовать её цветом sd.COLOR_WHITE на новом месте
#  - после отрисовки всех снежинок, перед sleep(), вызвать sd.finish_drawing()


# 4) Усложненное задание (делать по желанию)
# - сделать рандомные отклонения вправо/влево при каждом шаге
# - сделать сугроб внизу экрана - если снежинка долетает до низа, оставлять её там,
#   и добавлять новую снежинку
# Результат решения см https://youtu.be/XBx0JtxHiLg
