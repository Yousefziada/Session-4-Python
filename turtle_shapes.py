"""Shared turtle-drawing utilities.

These helpers centralize the turtle setup and shape-drawing logic that was
previously duplicated across ``house_turtle.py`` and ``bonus.ipynb``.

Every ``draw_*`` function takes an existing ``turtle.Turtle`` instance so the
caller controls turtle creation and screen lifecycle. Use :func:`make_turtle`
to create a ready-to-use turtle and :func:`move_to` to reposition it without
drawing.
"""

import turtle


def make_turtle(speed=1):
    """Create a turtle with the given drawing speed.

    Args:
        speed (int): Turtle drawing speed (1 slowest, 10 fast, 0 fastest).

    Returns:
        turtle.Turtle: A configured turtle instance.
    """
    t = turtle.Turtle()
    t.speed(speed)
    return t


def move_to(t, x, y):
    """Move the turtle to ``(x, y)`` without drawing a line.

    Args:
        t (turtle.Turtle): The turtle to move.
        x (float): Target x coordinate.
        y (float): Target y coordinate.
    """
    t.penup()
    t.goto(x, y)
    t.pendown()


def draw_square(t, side_length):
    """Draw a square with the given side length.

    Args:
        t (turtle.Turtle): The turtle used to draw.
        side_length (float): The length of each side of the square.
    """
    for _ in range(4):
        t.forward(side_length)
        t.left(90)


def draw_circle(t, radius):
    """Draw a circle with the given radius.

    Args:
        t (turtle.Turtle): The turtle used to draw.
        radius (float): The radius of the circle.
    """
    t.circle(radius)


def draw_rectangle(t, length, width):
    """Draw a rectangle with the given length and width.

    Args:
        t (turtle.Turtle): The turtle used to draw.
        length (float): The length of the rectangle.
        width (float): The width of the rectangle.
    """
    for _ in range(2):
        t.forward(length)
        t.left(90)
        t.forward(width)
        t.left(90)


def draw_star(t, size=50):
    """Draw a five-pointed star.

    Args:
        t (turtle.Turtle): The turtle used to draw.
        size (float): The length of each stroke of the star.
    """
    for _ in range(5):
        t.forward(size)
        t.right(144)
