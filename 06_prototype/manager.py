from product import Product


class Manager:
    def __init__(self) -> None:
        self.show_case = {}

    def register(self, name:str, product:Product):
        self.show_case[name] = product

    def create(self, name):
        p = self.show_case.get(name)
        if p:
            return p.create_clone()
        else:
            return None