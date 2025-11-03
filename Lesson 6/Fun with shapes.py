import turtle

# Create a turtle window
screen = turtle.Screen()
screen.title("Dharani's Square Design")

# Set background color
screen.bgcolor("lightblue")   # You can change to any color: "yellow", "pink", "black", etc.

# Create turtle
pen = turtle.Turtle()
pen.pensize(3)          # Thickness of line
pen.color("darkblue")   # Square border color
pen.speed(3)            # Speed

# Draw a square
for _ in range(4):
    pen.forward(100)    # Move forward
    pen.right(90)       # Turn 90 degrees

# Hide turtle cursor
pen.hideturtle()

# Keep window open
turtle.done()
