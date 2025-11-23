# -*- coding: utf-8 -*-
import simple_draw as sd

# Пригодятся функции
# sd.get_point()
# sd.snowflake()
# sd.sleep()
# sd.random_number()
# sd.user_want_exit()

# defining global coordinates
COUNT_NEW_SNOWFLAKES = 5  # number of new snowflakes
X_MAX = 1200  # max wight in pixels of the drawing window
Y_MAX = 700  # max high in pixels of the drawing windows
sd.resolution = (X_MAX, Y_MAX)


def create_new_snowflakes_coords(count_snowflakes: int) -> list[(int, int, int)]:
    list_coords = []
    x_range_min = 10
    x_range_max = X_MAX - 10
    y_range_min = Y_MAX - 80
    y_range_max = y_range_min + 80
    for _ in range(count_snowflakes):
        x = sd.random_number(x_range_min, x_range_max)
        y = sd.random_number(y_range_min, y_range_max)
        list_coords.append([sd.random_number(10, 20), x, y])
    return list_coords


def draw_snowflakes(count_snowflakes: int, coords: list, color: tuple[int, int, int]) -> None:
    if count_snowflakes != 0:
        count_snowflakes -= 1
        sd.snowflake(center=sd.get_point(coords[count_snowflakes][1], coords[count_snowflakes][2]),
                     length=coords[count_snowflakes][0], color=color)
        draw_snowflakes(count_snowflakes, coords, color)


def fall_snowflake(list_coord: list) -> list:
    ret_list = list_coord
    i = 0
    while i < len(ret_list):
        if ret_list[i][2] < 100:
            ret_list.remove(ret_list[i])
            ret_list.extend(create_new_snowflakes_coords(1))
        else:
            ret_list[i][1] += sd.random_number(-30, 30)
            ret_list[i][2] -= sd.random_number(20, 100)
            i += 1
    return ret_list


if __name__ == "__main__":
    # creating a coords of beginning snowflakes coordinates
    count_of_snow_flakes = COUNT_NEW_SNOWFLAKES
    list_snowflakes_coord = create_new_snowflakes_coords(count_of_snow_flakes)
    iteration = 0
    sd.start_drawing()
    # behavior of snowfall
    while True:
        if iteration == 10:
            iteration = 0
            list_snowflakes_coord.extend(create_new_snowflakes_coords(COUNT_NEW_SNOWFLAKES))
        count_of_snow_flakes = len(list_snowflakes_coord)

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
