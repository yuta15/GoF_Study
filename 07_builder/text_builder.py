from builder import Builder


class TextBuilder(Builder):
    """
    Textをbuildするびるだー
    """
    def __init__(self) -> None:
        self.string_buffer:list[str] = []

    def make_title(self, title: str):
        self.string_buffer.append("===================================================================\n")
        self.string_buffer.append(f"『{title}』\n")
        self.string_buffer.append("\n")

    def make_string(self, strings: str):
        self.string_buffer.append(f"■ {strings}\n")
        self.string_buffer.append("\n")

    def make_items(self, items: list[str]):
        for item in items:
            self.string_buffer.append(f"- {item}\n")
        self.string_buffer.append("\n")

    def close(self):
        self.string_buffer.append("===================================================================\n")

    def get_string(self):
        return ''.join(self.string_buffer)