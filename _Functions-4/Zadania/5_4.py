# Program rysuje kwadrat o zadanym boku z wykorzystaniem funkcji z modułu figures.
import turtle
import figures

window = turtle.Screen()
window.bgcolor("lightgreen")
pen = turtle.Turtle()
pen.speed(5)

figures.draw_square(pen, 100)

pen.hideturtle()
window.mainloop()
