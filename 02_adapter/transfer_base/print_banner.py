from transfer_base.banner import Banner
from transfer_base.print_interface import PrintInterface


class PrintBanner(PrintInterface):
    def __init__(self, string_value) -> None:
        self.banner = Banner(string_value)

    def print_week(self) -> None:
        self.banner.show_with_paren()

    def print_strong(self) -> None:
        self.banner.show_with_aster()