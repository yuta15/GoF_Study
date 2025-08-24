from product import Product


class IdCard(Product):
    def __init__(self, owner) -> None:
        print(f"{owner}のカードを作ります。")
        self.owner = owner

    def use(self):
        print(f"{self.owner}のカードを使います。")

    def get_owner(self):
        return self.owner