import random
import turtle
from turtle import Turtle, Screen

turtle.colormode(255)
tim = Turtle()
tim.speed("fastest")
tim.shape("turtle")
tim.color("green")
# for triangle in range(3):
#     tim.rt(120)
#     tim.forward(100)
# tim.color("yellow")
# for square in range(4):
#     tim.rt(90)
#     tim.forward(100)
# tim.color("silver")
# for square in range(5):
#     tim.rt(72)
#     tim.forward(100)
# tim.color("maroon")
# for square in range(6):
#     tim.rt(60)
#     tim.forward(100)
# tim.color("navy")
# for square in range(7):
#     tim.rt(51.42857)
#     tim.forward(100)
# tim.color("beige")
# for square in range(8):
#     tim.rt(45)
#     tim.forward(100)
# tim.color("blueviolet")
# for square in range(9):
#     tim.rt(40)
#     tim.forward(100)
# tim.color("darkmagenta")
# for square in range(10):
#     tim.rt(36)
#     tim.forward(100)
x = 0
# tim.pensize(1)
full_circle = 36
direction = 0

while full_circle >= 0:
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    tim.color(r, g, b)
    tim.setheading(direction * 10)
    tim.circle(100)
    full_circle -= 1
    direction += 1







screen = Screen()
screen.exitonclick()

