#  -----1 -----
from turtle import *
speed(0)
bgcolor("black")
colors = ['white', 'yellow']
hideturtle()
for i in range(122):
    goto(0, 0)
    color(colors[i % 2])
    forward(130)
    left(3)
    circle(40)
    forward(130)
    right(180)
done()


# #  -----2-----
# from turtle import *
# from colorsys import *
# setpos(0, 80)
# speed(0)
# bgcolor('black')
# pensize(2)
# h = 0.71
# for i in range(150):
#     c = hsv_to_rgb(h, 1, 1)
#     color(c)
#     h += 0.004
#     circle(140 - 1, 90)
#     lt(90)
#     lt(20)
#     circle(140 - 1, 90)
#     lt(18)
#     hideturtle()
# done()
