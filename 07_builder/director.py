from builder import Builder


class Director:
    """
    Builderを使用して文書を作成するクラス。
    """
    def __init__(self, builder:Builder) -> None:
        self.builder = builder
        self._init_run()

    def _init_run(self):
        self.builder.make_title("Greeting")
        self.builder.make_string("朝から昼にかけて")
        self.builder.make_items(["おはようございます。", "こんにちは。"])
        self.builder.make_string("夜に")
        self.builder.make_items(["こんばんは。","おやすみなさい", "さようなら"])
        self.builder.close()