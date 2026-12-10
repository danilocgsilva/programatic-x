import subprocess
from programatic_x.interfaces.LontTypeInterface import LontTypeInterface


class LinuxWaylandLongType(LontTypeInterface):
    def type(
        self,
        text_to_type: str,
        milliseconds: int = 1,
        shift_enter: bool = False,
    ):
        text_to_type = text_to_type.replace('\r\n', '\n').replace('\r', '\n')

        if not shift_enter:
            subprocess.run(
                ['ydotool', 'type', '--key-delay', str(milliseconds), '--file', '-'],
                input=text_to_type,
                text=True,
                check=True,
            )
            return

        for segment in text_to_type.split('\n'):
            if segment:
                subprocess.run(
                    ['ydotool', 'type', '--key-delay', str(milliseconds), '--file', '-'],
                    input=segment,
                    text=True,
                    check=True,
                )
            subprocess.run(['ydotool', 'key', '42:1', '28:1', '28:0', '42:0'], stdin=subprocess.DEVNULL, check=True)
