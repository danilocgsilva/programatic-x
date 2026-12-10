import platform
from programatic_x.LongType import LongType
from programatic_x.LinuxLongType import LinuxLongType


class LongTypeFactory:
    @staticmethod
    def create() -> object:
        """
        Returns the appropriate LongType implementation for the current OS.

        Returns:
            LontTypeInterface: Windows uses pynput-based LongType;
                               Linux and other platforms use xdotool-based LinuxLongType.
        """
        if platform.system().lower() == "windows":
            return LongType()
        return LinuxLongType()
