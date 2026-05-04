import turtle
s = turtle.Turtle()
r = turtle.Screen()
colors = ["red","purple","blue","green","orange","yellow"]
r.bgcolor("black")
s.speed("fastest")
s.hideturtle()
while True:
    for x in range(200):
        s.pencolor(colors[x%len(colors)])
        s.width(x/100 + 1)
        s.forward(x)
        s.left(59)
    s.right(239)
    for x in range(200, 0, -1):
        s.pencolor("black")
        s.width(x/100 + 7)
        s.forward(x)
        s.right(59)