


class Singleton:
    _singleton = None

    def _gen_instance(self):
        print("インスタンス化しました。")

    @classmethod
    def get_instance(cls):
        if cls._singleton == None:
            Singleton()
        return cls._singleton