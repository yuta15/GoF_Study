from display import Display


class StringDisplay(Display):
    def __init__(self, string) -> None:
        super().__init__(string)

    def open(self):
        print("+==========================+")

    def close(self):
        print("+==========================+")

    def print2(self):
        display_str = f"{self.string}"
        if len(display_str) < 26:
            shortage = 26 - len(display_str)
            display_str = f"{self.string}{" "*shortage}"
        print(f"|{display_str}|")