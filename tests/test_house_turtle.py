"""Unit tests for the drawing helpers in ``house_turtle``.

The turtle graphics calls are exercised against a mock turtle so the tests
run headlessly without opening a real graphics window.
"""

from unittest.mock import MagicMock, call, patch

import house_turtle


def test_draw_square_moves_and_turns_four_times():
    t = MagicMock()

    house_turtle.draw_square(t, 50)

    assert t.forward.call_args_list == [call(50)] * 4
    assert t.left.call_args_list == [call(90)] * 4


def test_draw_circle_uses_radius():
    t = MagicMock()

    house_turtle.draw_circle(t, 30)

    t.circle.assert_called_once_with(30)


def test_draw_rectangle_alternates_length_and_width():
    t = MagicMock()

    house_turtle.draw_rectangle(t, 50, 80)

    assert t.forward.call_args_list == [call(50), call(80), call(50), call(80)]
    assert t.left.call_args_list == [call(90)] * 4


def test_draw_star_makes_five_points():
    t = MagicMock()

    house_turtle.draw_star(t)

    assert t.forward.call_args_list == [call(50)] * 5
    assert t.right.call_args_list == [call(144)] * 5


@patch("house_turtle.turtle")
def test_draw_house_sets_up_screen_and_draws_components(mock_turtle):
    screen = MagicMock()
    t = MagicMock()
    mock_turtle.Screen.return_value = screen
    mock_turtle.Turtle.return_value = t

    house_turtle.draw_house(200, 30, 50, 80)

    mock_turtle.Screen.assert_called_once_with()
    screen.title.assert_called_once_with("House with Stars")
    mock_turtle.Turtle.assert_called_once_with()
    screen.mainloop.assert_called_once_with()

    # Square body (4 sides) + rectangular door (2 sides) => 6 calls of forward(200/50/80),
    # plus five stars (5 forwards each) and two circular windows.
    assert t.circle.call_args_list == [call(30), call(30)]
    assert t.forward.call_args_list.count(call(200)) == 4  # square body
    assert call(50) in t.forward.call_args_list  # door length
    assert t.forward.call_args_list.count(call(50)) >= 1


@patch("house_turtle.turtle")
def test_draw_house_draws_five_stars(mock_turtle):
    t = MagicMock()
    mock_turtle.Screen.return_value = MagicMock()
    mock_turtle.Turtle.return_value = t

    house_turtle.draw_house(200, 30, 50, 80)

    # Each star advances forward(50) five times; five stars => 25 such calls.
    star_forward_calls = [c for c in t.forward.call_args_list if c == call(50)]
    # 25 from the five stars + 2 from the door length (drawn twice by draw_rectangle).
    assert len(star_forward_calls) == 27
    # Five stars * five turns of 144 degrees each.
    assert t.right.call_args_list.count(call(144)) == 25
