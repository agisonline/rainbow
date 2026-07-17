import turtle

screen = turtle.Screen()
screen.bgcolor("black")

pen = turtle.Turtle()
pen.speed(0)
pen.width(3)

colors = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]

for i in range(200):
    pen.color(colors[i % 7])
    pen.forward(i * 2)
    pen.right(59)

turtle.done()
