import os
import platform
from programatic_x.LongType import LongType
from programatic_x.LinuxX11LongType import LinuxX11LongType
from programatic_x.LinuxWaylandLongType import LinuxWaylandLongType


class LongTypeFactory:
    @staticmethod
    def create(display_server: str = None) -> object:
        """
        Returns the appropriate LongType implementation for the current OS.

        Args:
            display_server: Force 'x11' or 'wayland' on Linux. If None, auto-detects
                            via $XDG_SESSION_TYPE. Ignored on Windows.

        Returns:
            LontTypeInterface: Windows → LongType (pynput);
                               Linux x11 → LinuxX11LongType (xdotool);
                               Linux wayland → LinuxWaylandLongType (ydotool).
        """
        if platform.system().lower() == "windows":
            return LongType()

        session = display_server or os.environ.get("XDG_SESSION_TYPE", "wayland")
        if session.lower() == "x11":
            return LinuxX11LongType()
        return LinuxWaylandLongType()
