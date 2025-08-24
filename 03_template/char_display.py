from display import Display


class CharDisplay(Display):
    def __init__(self, string) -> None:
        super().__init__(string)

    def open(self):
        print("<<")

    def close(self):
        print(">>")

    def print2(self):
        print(self.string)