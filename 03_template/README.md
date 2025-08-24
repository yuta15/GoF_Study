# Templateパターン
Templateパターンは、統一できるアルゴリズムや処理をテンプレート側に実装することで、
何度も同じ処理を書くことなく、オブジェクト毎に異なる結果を作り出すことができる。



## 構成
Adapterパターンは`AbstractClass`,`ConcreteClass`の2つの構成からなる。
`AbstractClass`はテンプレートメソッドを実装する部分。
`ConcreteClass`は`AbstractClass`で定義した抽象メソッドを具体的に実装する。

