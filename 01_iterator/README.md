# Iteratorパターン
イテレータパターンは、特定のデータクラスの配列を走査する際に使用するパターン。
特定のデータクラスに対する、ポインター的な役割を外部のクラスに持たせ、
ユーザーがクラス内部の実装を意識することなく、データの配列を処理することができる。


## 構成
IteratorパターンはAggregateとIteraterからなる構成となっている。
構成要素は`Aggregate`、`Iterator`、`データクラス`の3つ。
`データクラス`はデータそのものをあらわすクラス。
`Aggregate`は`データクラス`を集約する役割のクラスを指す。`データクラス`の配列に関する操作等も記述される。また、イテレータを生成する。
`Iterator`は`Aggregate`のループ処理に関して責任を持つ。
ループ処理を実行するにあたっての必要な処理などを記述する。

`Aggregate`は`Iterator`と`データクラス`に依存している。


```mermaid
classDiagram
    direction LR
    class 集約されるデータクラス {
        +field1
        +field2
        +field3
    }
    class Aggregate {
        +Aggregate共通のメソッド1()
        +Aggregate共通のメソッド2()
        +Aggregate共通のメソッド3()
        +iteratorメソッド()
    }
    class Iterator {
        +has_next()
        +next()
    }
    class 集約した具象Aggregate {
        +list 集約した集約されるデータクラス
        +Aggregate共通のメソッド1()
        +Aggregate共通のメソッド2()
        +Aggregate共通のメソッド3()
        +iteratorメソッド()
    }
    class 具象Iterator {
        +集約した具象Aggregate
        +index
        +has_next()
        +next()
    }
    Aggregate <|-- 集約した具象Aggregate
    Iterator <|-- 具象Iterator
    集約した具象Aggregate o-- 集約されるデータクラス
    Aggregate ..> Iterator
    集約した具象Aggregate ..> 具象Iterator
```
# 例

`Iterater`で`__next__`を定義することで、ループが可能になる。

```
class BookShelfIterator(Iterator):
    def __init__(self, book_shelf:Aggregate):
        self.bookshelf:Aggregate = book_shelf
        self.index: int = 0

    def __next__(self) -> dict:
        if self.index >= self.bookshelf.get_length():
            raise StopIteration
        book = self.bookshelf.get_book(self.index)
        self.index += 1
        return book.to_dict()
```

`__iter__`で`BookShelfIterator`を返すようにオーバーライドする。
```
class BookShelf:
    def __init__(self):
        self.books:list[Book] = []
        self.last: int = 0

    def get_book(self, index) -> Book:
        return self.books[index]

    def append_book(self, book:Book)->None:
        self.books.append(book)
        self.last += 1

    def get_length(self):
        return self.last

    def __iter__(self):
        return BookShelfIterator(self)
```


### [備考]: __iter__と__next
Pythonでは`for i in data:`が実行されると、`iter(data)`が呼び出される。
これにより`data.__iter__`が呼び出される。
ループ毎に`next(data)`が呼び出されることにより、`data.__next__`が実行される。
要素が終了したら`StopIteration`を送出することで、ループが終了する。