# -*- coding: utf-8 -*-
import simple_draw as sd

# Пригодятся функции
# sd.get_point()
# sd.snowflake()
# sd.sleep()
# sd.random_number()
# sd.user_want_exit()

# TODO здесь ваш код
N = 20
x_max = 1200
y_max = 600
sd.resolution = (x_max, y_max)


def init_list_coord(N):
    x = 0
    list = []
    y_range_min = 620
    y_range_max = y_range_min + 100
    for _ in range(N):
        y = sd.random_number(y_range_min, y_range_max)
        list.append([sd.random_number(10, 20), x, y])
        x += sd.random_number(10, 100)
        if x >= (x_max - 10):
            x = 0
            y_range_min = y_range_min + 50
            y_range_max = y_range_min + 150
    return list


def draw_snowflakes(N, list, color):
    if N == 0:
        None
    else:
        N -= 1
        point = sd.get_point(list[N][1], list[N][2])
        sd.snowflake(center=point, length=list[N][0], color=color)
        draw_snowflakes(N, list, color)


def fall_snowflake(list):
    for i in range(0, len(list)):
        if list[i][2] <= 0:
            list = init_list_coord(len(list))
        else:
            list[i][1] += sd.random_number(0, 10)
            list[i][2] -= sd.random_number(5, 20)
    return list

if __name__ == "__main__":
    # создание списков начальных координат
    list_coord = init_list_coord(N)
    # падение снежинок
    while True:
        sd.start_drawing()
        draw_snowflakes(N, list_coord, sd.COLOR_WHITE)
        sd.finish_drawing()
        sd.sleep(0.05)
        draw_snowflakes(N, list_coord, sd.background_color)
        list_coord = fall_snowflake(list_coord)
    sd.pause()
    # while True:
    #     sd.clear_screen()
    #     snowfall(N,list_coord)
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
# - сделать сугоб внизу экрана - если снежинка долетает до низа, оставлять её там,
#   и добавлять новую снежинку
# Результат решения см https://youtu.be/XBx0JtxHiLg
