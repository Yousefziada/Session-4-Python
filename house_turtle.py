import turtle

from turtle_shapes import (
    draw_circle,
    draw_rectangle,
    draw_square,
    draw_star,
    move_to,
)

def draw_house(body_side_length, circular_window_radius, rectangular_door_length, rectangular_door_width):
    """
    Draws a house with a square body, two circular windows, and a rectangular door,
    surrounded by stars above the square representing the house, using the previously defined functions.
    
    Args:
        body_side_length (float): Side length of the square body of the house.
        circular_window_radius (float): Radius of the circular windows.
        rectangular_door_length (float): Length of the rectangular door.
        rectangular_door_width (float): Width of the rectangular door.
    """

    # Create the turtle screen
    screen = turtle.Screen()
    screen.title("House with Stars")
    
    # Create a turtle object
    t = turtle.Turtle()
    t.speed(3)  # Set drawing speed

    # Draw the house body
    move_to(t, -body_side_length / 2, -body_side_length / 2)
    draw_square(t, body_side_length)

    # Draw the first circular window (left)
    move_to(t, -body_side_length / 4, body_side_length / 4 - circular_window_radius)
    draw_circle(t, circular_window_radius)

    # Draw the second circular window (right)
    move_to(t, body_side_length / 4, body_side_length / 4 - circular_window_radius)
    draw_circle(t, circular_window_radius)

    # Draw the rectangular door
    move_to(t, -rectangular_door_length / 2, -body_side_length / 2)
    draw_rectangle(t, rectangular_door_length, rectangular_door_width)

    # Draw stars above the house
    star_positions = [(-150, 150), (-50, 180), (50, 180), (150, 150), (0, 220)]
    for x, y in star_positions:
        move_to(t, x, y)
        draw_star(t)

    # Wait for the user to close the window
    screen.mainloop()

# Example usage
draw_house(200, 30, 50, 80)
