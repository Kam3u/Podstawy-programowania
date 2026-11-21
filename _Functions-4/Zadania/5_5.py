# Program rysuje po dwa kwadraty, trójkąty i prostokąty w różnych miejscach ekranu za pomocą modułu figures.
import turtle
import figures

window = turtle.Screen()
window.bgcolor("lightgreen")
pen = turtle.Turtle()
pen.speed(5)

# Squares
figures.draw_square(pen, 60)
pen.penup()
pen.goto(-150, 100)
pen.pendown()
figures.draw_square(pen, 80)

# Triangles
pen.penup()
pen.goto(100, 100)
pen.pendown()
figures.draw_triangle(pen, 70)
pen.penup()
pen.goto(100, -100)
pen.pendown()
figures.draw_triangle(pen, 90)

# Rectangles
pen.penup()
pen.goto(-150, -100)
pen.pendown()
figures.draw_rectangle(pen, 100, 50)
pen.penup()
pen.goto(0, -150)
pen.pendown()
figures.draw_rectangle(pen, 120, 60)

pen.hideturtle()
window.mainloop()
