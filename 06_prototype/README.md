# Prototype パターン
Prototypeはインスタンスをコピーして生成するクラス。
利用用途として多いのはクラスがたくさんありすぎて個別にインスタンスできない場合。
例えば、`Car`というクラスにはバスやスポーツカー等様々な`Car`クラスを生成できるが、
それらをいちいちimportして生成するのは管理が煩雑になるため、Prototypeパターンを使用する。
また、Powerpointで同じ図形をコピーするような動作を実現する際に、
まったく同じパラメータの別のインスタンスを生成する際にはこの方法が使用される。
その他、実際にコピーする処理と処理を実行する際のインターフェースを分離することで、
再利用性が高めることにつながる。

# 構成
Prototypeは`Client`,`Prototype`,`ConcreatePrototype`で構成される。
`Prototype`はインスタンスをコピーして新しいインスタンスを作成するためのメソッドを定義する。
`ConcreatePrototype`はインスタンスをコピーして新しいインスタンスを生成するための実際の実装を行う。
`Client`インスタンスをコピーするメソッドを実際に使用する。


```mermaid
classDiagram
    direction LR
    class Client {
    }
    class Prototype {
        +create_clone()
    }
    class ConcreatePrototype {
        +create_clone()
    }
    Client ..> Prototype: use
    Prototype <|-- ConcreatePrototype

```