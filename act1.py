import turtle
turtle.Screen().bgcolor("lightblue")
turtle.Screen(). setup(300, 400)
t=turtle.Turtle()
side=6
length=70
angle=360/side
for i in range(side):
    t.forward(length)
    t.right(angle)
turtle.done()