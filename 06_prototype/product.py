from abc import ABC, abstractmethod


class Product(ABC):
    @abstractmethod
    def use(self, strings):...
    @abstractmethod
    def create_clone(self) -> 'Product':...