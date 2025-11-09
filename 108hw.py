import turtle
turtle.Screen() . bgcolor("white")
turtle.Screen().setup(300 , 400)
polygon = turtle.Turtle()
nums=4
sidel = 50
angle = 360.0/nums  
for i in range(nums):
    polygon.forward(sidel)
    polygon.left(angle)
turtle.done()  