from product import Product
from copy import deepcopy


class UnderLinePen(Product):
    def __init__(self, ulchar) -> None:
        self.ulchar = ulchar

    def use(self, strings:str):
        length = len(strings)
        ulchar_strings = self.ulchar * length
        print(strings)
        print(ulchar_strings)

    def create_clone(self):
        return deepcopy(self)