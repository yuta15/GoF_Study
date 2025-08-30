from product import Product
from copy import deepcopy


class MessageBox(Product):
    def __init__(self, decochar) -> None:
        self.decochar = decochar

    def use(self, strings:str):
        length = len(strings)
        decochar_len = length + 4
        decochar_strings = self.decochar * decochar_len
        print(decochar_strings)
        print(f"{self.decochar} {strings} {self.decochar}")
        print(decochar_strings)

    def create_clone(self):
        return deepcopy(self)