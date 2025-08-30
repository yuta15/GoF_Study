# Builderパターン
同様のプロセスで構築される多様なパラメータの複雑な構造物を作り上げるときに使用するパターン。
構築プロセスを`Director`に持たせ、`builder`をインターフェースとして機能させることで、
特定の具象builderに依存させることなく、同様の手順で複雑な構造物を作り上げることができる。
なお、`Director`は必須ではなく、mainから直接実行手順を指定することも可能。

# 構成
`Builder`はインスタンスを作成するための インターフェース
`ConcreteBuilder`は`Builder`で定義したメソッドの具体的な実装を担当する。
`Director`は`Builer`のインスタンスを生成し実行手順に責任を持つ
`Client`は利用者。

```mermaid
classDiagram
    direction LR
    class Builder {
        +build_part1()
        +build_part2()
        +build_part3()
    }
    class Director{
        +builder
        +construct()
    }
    class Client {
    }
    class ConcreteBuilder{
        +build_part1()
        +build_part2()
        +build_part3()
    }
    Client ..> Director: Use
    Client ..> ConcreteBuilder: Use
    Builder <|-- ConcreteBuilder
    Director o-- Builder
```