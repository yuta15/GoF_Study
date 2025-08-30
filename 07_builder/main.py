from director import Director
from html_builder import HtmlBuilder
from text_builder import TextBuilder


html_builder = HtmlBuilder()
Director(html_builder)

text_builder = TextBuilder()
Director(text_builder)
print(text_builder.get_string())