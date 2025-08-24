from factory import Factory
from idcard import IdCard

class IdCardFactory(Factory):
    def __init__(self) -> None:
        self.owners:list[str] = []

    def create_product(self, owner: str) -> IdCard:
        return IdCard(owner=owner)

    def register_product(self, product: IdCard):
        owner = product.get_owner()
        self.owners.append(owner)
        print(f"{owner}を登録しました。")