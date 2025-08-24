from class_base.banner import Banner
from class_base.print_interface import PrintInterface


class PrintBanner(Banner, PrintInterface):
    def __init__(self, string_value: str) -> None:
        super().__init__(string_value)

    def print_week(self) -> None:
        super().show_with_paren()

    def print_strong(self) -> None:
        super().show_with_aster()