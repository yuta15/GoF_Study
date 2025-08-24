

class Banner:
    def __init__(self, string_value:str) -> None:
        self.string_value:str = string_value

    def show_with_paren(self):
        print(f"({self.string_value})")

    def show_with_aster(self):
        print(f"**{self.string_value}**")