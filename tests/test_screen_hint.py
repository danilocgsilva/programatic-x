from unittest.mock import patch

from programatic_x.ScreenHint import ScreenHint


def test_blink_region_shows_region_four_times():
    region = {"left": 10, "top": 20, "width": 30, "height": 40}

    with patch.object(ScreenHint, "showRectangularRegion") as show_region:
        ScreenHint.blinkRegion(region)

    assert show_region.call_count == 4
    show_region.assert_called_with(region)
