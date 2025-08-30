# Factory method パターン
Templateパターンの応用で、特定のクラスのインスタンスを生成するFactoryを実装する方法。
Templateパターンと同様に同じ手順を抽象クラスに記載することで、
同じ処理を何度も書くことなくインスタンスを生成することが可能にする。
また、詳細な部分をサブクラスに実装することで汎用性を高めることができる。

# 構成
Factory method パターンはTemplateパターンを使用した`Factory`と、インスタンス化されるクラスである`Product`の大きく二つに分類される。
`Factory`と`Product`にはそれぞれ抽象化クラスとそれを継承した具象クラスが作成される。
以下の図ではそれぞれ、`Factories`と`Products`として記載。
`Factory`と`ConcreteFactory`はTemplateパターンで実装される。

```mermaid
classDiagram
    namespace Factories{
        class Factory {
            +method1()
            +method2()
            +method3()
            +インスタンス化メソッド()
        }
        class ConcreteFactory {
            +method1()
            +method2()
            +method3()
        }
    }
    namespace Products{
        class Product {
            +product_method1()
            +product_method2()
            +product_method3()
        }
        class ConcreteProduct {
            +product_method1()
            +product_method2()
            +product_method3()
        }
    }
    Factory <|-- ConcreteFactory
    Product <|-- ConcreteProduct
```

`Factory`と`Product`は以下の図のようにそれぞれ`Framework`と`Concrete(具象)`にわけられる。
`Concrete`ではそれぞれ具体的な実装を行う。
また、`Factory`はインスタンス対象のProductへ依存している。
`Factory`が`Product`へ依存、`ConcreteFactory`が`ConcreteProduct`へ依存。

```mermaid
classDiagram
    direction LR
    namespace Framework{
        class Factory {
            +method1()
            +method2()
            +method3()
            +インスタンス化メソッド()
        }
        class Product {
            +product_method1()
            +product_method2()
            +product_method3()
        }
    }
    namespace Concrete{
        class ConcreteFactory {
            +method1()
            +method2()
            +method3()
        }
        class ConcreteProduct {
            +product_method1()
            +product_method2()
            +product_method3()
        }
    }
    Factory <|-- ConcreteFactory
    Product <|-- ConcreteProduct
    Factory ..> Product
    ConcreteFactory ..> ConcreteProduct
```