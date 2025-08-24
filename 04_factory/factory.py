from abc import ABC, abstractmethod

from product import Product


class Factory(ABC):

    @abstractmethod
    def create_product(self, owner:str) -> Product:...

    @abstractmethod
    def register_product(self, product:Product):...

    def create(self, owner):
        product = self.create_product(owner)
        self.register_product(product)
        return product