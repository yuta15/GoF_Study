from builder import Builder


class HtmlBuilder(Builder):
    """
    Htmlのビルダー
    """
    def __init__(self) -> None:
        self.file_name:str = ""

    def _writer(self, string:str):
        with open(self.file_name, mode='a') as f:
            f.write(string)

    def make_title(self, title: str):
        self.file_name = f"{title}.html"
        write_string = f"<html><head><title>{title}</title></head><body>"
        self._writer(write_string)
        self._writer(f"<h1>{title}</h1>")

    def make_string(self, strings: str):
        self._writer(f"<p>{strings}</p>")

    def make_items(self, items: list[str]):
        self._writer(f"<ul>")
        for item in items:
            self._writer(f"<li>{item}</li>")
        self._writer(f"</ul>")

    def close(self):
        self._writer("</body></html>")