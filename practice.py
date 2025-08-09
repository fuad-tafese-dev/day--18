
from turtle import Turtle, Screen
import turtle
turtle.colormode(255)
import random
direction = [0, 90, 180, 270]
timmy = Turtle()
timmy.speed(0)
timmy.pensize(1)
# timmy.penup()
# timmy.hideturtle()
# timmy.goto(x=-300, y=0)
# timmy.showturtle()
timmy.shape("classic")
# shape_side = 1
# while shape_side <= 50:
#     r = random.randint(0, 255)
#     g = random.randint(0, 255)
#     b = random.randint(0, 255)
#     timmy.color(r, g, b)
#     for shape in range(shape_side):
#         timmy.fd(100)
#         timmy.rt(360 / shape_side)
#     shape_side += 1

# for _ in range(50):
#     r = random.randint(0, 255)
#     g = random.randint(0, 255)
#     b = random.randint(0, 255)
#     timmy.color(r, g, b)
#     timmy.fd(20)
#     timmy.setheading(random.choice(direction))

angle = 0
while angle <= 360:
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    timmy.color(r, g, b)
    timmy.setheading(angle)
    timmy.circle(100)
    angle += 5

screen = Screen()
screen.exitonclick()


'''
import random
from turtle import Turtle, Screen
colours = ["CornflowerBlue", "DarkOrchid", "IndianRed", "DeepSkyBlue",
           "LightSeaGreen", "wheat", "SlateGray", "SeaGreen", "blue", "red",
           "green", "orange", "purple"]
tim = Turtle()
angle = 360
first_shape = 3
while angle > 36:
    angle  = 360 / first_shape
    tim.color(random.choice(colours))
    for _ in range(first_shape):
        tim.fd(100)
        tim.rt(angle)
    first_shape += 1

'''