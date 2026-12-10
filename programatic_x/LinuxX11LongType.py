import subprocess
from time import sleep
from programatic_x.interfaces.LontTypeInterface import LontTypeInterface


class LinuxX11LongType(LontTypeInterface):
    def type(
        self,
        text_to_type: str,
        milliseconds: int = 1,
        shift_enter: bool = False,
    ):
        delay_ms = milliseconds
        text_to_type = text_to_type.replace('\r\n', '\n').replace('\r', '\n')

        for s in text_to_type:
            if shift_enter and s == '\n':
                subprocess.run(
                    ['xdotool', 'key', '--clearmodifiers', 'shift+Return'],
                    check=True,
                )
            elif ord(s) > 127:
                subprocess.run(
                    ['xdotool', 'key', '--clearmodifiers', f'U{ord(s):04X}'],
                    check=True,
                )
            else:
                subprocess.run(
                    ['xdotool', 'type', '--clearmodifiers', '--delay', '0', '--', s],
                    check=True,
                )
            sleep(delay_ms / 1000)
