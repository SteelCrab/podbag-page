---
title: "Podbag Training · コンテナの中でコマンドを実行する"
date: 2026-11-26
author: team
categories: [how-to]
tags: [cli, containers, exec, training]
summary: "コンテナをバックグラウンドで実行します。podbag exec で変数を表示し、ファイルを一覧表示し、ファイルを書いて読み返します。"
outline: "実習の流れ"
draft: false
---

`podbag exec` は、すでに実行中のコンテナの中で、もう 1 つコマンドを実行します。コンテナの中を見たり、設定を読んだり、ファイルを変更したりできます。このモジュールでは、何もしないコンテナを起動し、`exec` でその中を操作します。

**所要時間** 10 分。

![ターミナルが変数 GREETING=hello を付けてコンテナ app を実行し、podbag exec でその中のコマンドを実行します](architecture-ja-light.svg)

## モジュールを開始する

Podbag Desktop で **Training** を開き、**コンテナの中でコマンドを実行する**を選びます。新しいモジュールは**更新**の後に表示されます。ターミナルで次のコマンドを実行しても開始できます。

```sh
podbag lab start container-exec
```

Podbag 0.4.0 以降が必要です。`training $` プロンプトが表示されたら続けます。

Podbag Desktop の代わりに TUI で手順を進めるには、`--tui` を付けます。

```sh
podbag lab start container-exec --tui
```

TUI では、コマンドの手順で `:` を押すと Training シェルが開きます。`exit` と入力すると TUI に戻ります。`q` を押すと実習を終了します。

## イメージを取得する

実習環境は空のイメージ保存場所で始まります。このモジュールのコンテナは `docker.io/library/busybox:1.37.0` から実行するので、先にイメージを取得します。

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **Podbag Desktop で:** **実習コンテナ → docker.io/library/busybox:1.37.0 を取得**を選びます。
- **TUI で:** **イメージ**を開き、`p` を押して `docker.io/library/busybox:1.37.0` と入力し、`Enter` を押します。

Podbag はイメージが保存されたことを確認します。

## 環境変数を付けてコンテナを実行する

環境変数は、名前と値の組です。プログラムはこの値を読めます。`-e` オプションはコンテナに環境変数を渡します。コンテナは `sleep 3600` を実行するので、1 時間動き続け、ほかには何もしません。`-d` オプションはコンテナをバックグラウンドで実行します。

```sh
podbag run -d --name app -e GREETING=hello docker.io/library/busybox:1.37.0 sleep 3600
```

Podbag は `app` が実行中であることを確認します。

## コンテナを調べる

`podbag inspect` は、コンテナの詳細を JSON で表示します。イメージ、コマンド、状態、アドレスがわかります。

```sh
podbag inspect app
```

Podbag は出力に `"status": "running"` があることを確認します。

## コンテナの中で変数を表示する

`exec` は `app` の中で `printenv GREETING` を実行します。このコマンドは、`-e` で渡した変数を読めます。

```sh
podbag exec app printenv GREETING
```

出力は `hello` です。Podbag はこの出力を確認します。

## 1 つのコマンドだけに変数を渡す

`exec` にも `-e` オプションがあります。この変数は、この 1 つのコマンドだけのものです。コンテナ自体は変わりません。

```sh
podbag exec -e MODE=debug app printenv MODE
```

出力は `debug` です。この後に `podbag exec app printenv MODE` を実行しても、何も表示されません。`MODE` はあのコマンドだけのものだったからです。

## コンテナ内のファイルを一覧表示する

コンテナには専用のファイルがあります。`ls /etc` は、このコンピューターではなく、コンテナ内のフォルダー `/etc` を一覧表示します。

```sh
podbag exec app ls /etc
```

Podbag は一覧に `hosts` の行があることを確認します。Podbag はこのファイルを書き込み、コンテナどうしが名前で相手を見つけられるようにします。

## シェルコマンドでファイルを書く

`>` や `&&` などのシェル記号は、コンテナの中で動く必要があります。そのため、`sh -c` の後にシングルクォートで囲んで書きます。このコマンドは `/tmp/note.txt` に 1 行書き、`/tmp` を一覧表示します。

```sh
podbag exec app sh -c 'echo "Written by exec" > /tmp/note.txt && ls /tmp'
```

Podbag は一覧に `note.txt` の行があることを確認します。

## ファイルを読み返す

`exec` は毎回新しいコマンドですが、同じコンテナの中で動きます。前の手順のファイルはまだ残っています。

```sh
podbag exec app cat /tmp/note.txt
```

出力は `Written by exec` です。Podbag はこの出力を確認します。

## 別のフォルダーでコマンドを実行する

`-w` オプションは、コマンドを開始するフォルダーを指定します。ここでは、フォルダー名のない `ls` が `/tmp` を一覧表示します。

```sh
podbag exec -w /tmp app ls
```

Podbag は一覧に `note.txt` の行があることを確認します。

自分でコンテナのシェルを開くには、`podbag exec -it app sh` を使います。`exit` と入力すると抜けます。Training はこのコマンドを確認しません。

## 片付けて終了する

`app` はまだ実行中です。`rm -f` はコンテナを停止して削除します。`/tmp/note.txt` を含むファイルも一緒に消えます。

- **Podbag Desktop で:** **実習コンテナ → app → 削除**を選び、確認します。
- **TUI で:** **コンテナ**で `app` を選び、`d` を押してから `y` を押します。

```sh
podbag rm -f app
exit
```

一時的な実習用のリソースが削除されます。Training にモジュールの完了が表示されます。
