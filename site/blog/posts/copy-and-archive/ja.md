---
title: "Podbag Training · ファイルをコピーし、イメージをアーカイブで移す"
date: 2026-11-26
author: team
categories: [how-to]
tags: [cli, containers, docker, images, training]
summary: "実行中のコンテナにファイルをコピーし、別のファイルを取り出します。イメージをファイルに保存し、もう一度読み込みます。"
outline: "実習の流れ"
draft: false
---

コンテナの中にファイルを入れたいときや、中からファイルを取り出したいときがあります。イメージを別のコンピューターに移すために、1 つのファイルにしたいときもあります。このモジュールでは、`docker cp` でファイルをコピーします。また、`podbag save` と `podbag load` でイメージを保存して読み込みます。

**所要時間** 10〜15 分。

![docker cp が note.txt をコンテナ app にコピーし、reply.txt を取り出します。podbag save と load が busybox.tar を使って busybox イメージを移します](architecture-ja-light.svg)

## モジュールを開始する

Podbag Desktop と CLI の 0.4.0 以降が必要です。Docker CLI も必要です。podbag には専用の `cp` コマンドがないので、コピーの手順では `docker cp` を使います。実習環境は、`docker` をお使いの Docker の環境ではなく、実習環境のエンジンに向けます。Docker CLI の手順は Linux と macOS で動きます。Windows の Podbag Desktop には、このモジュールは表示されません。

Podbag Desktop で **Training** を開き、**ファイルをコピーし、イメージをアーカイブで移す**を選びます。新しいモジュールは**更新**の後に表示されます。ターミナルで次のコマンドを実行しても開始できます。

```sh
podbag lab start copy-and-archive
```

`training $` プロンプトが表示されたら続けます。実習環境は、実習用のディレクトリに `note.txt` というファイルを置きます。このファイルには `Hello from note.txt` の 1 行があります。

Podbag Desktop の代わりに TUI で手順を進めるには、`--tui` を付けます。

```sh
podbag lab start copy-and-archive --tui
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

## コンテナをバックグラウンドで実行する

`app` という名前のコンテナを実行します。このコンテナは `/reply.txt` を書いてから待機します。

```sh
podbag run -d --name app docker.io/library/busybox:1.37.0 sh -c 'echo "Hello from app" > /reply.txt && exec sleep 3600'
```

Podbag は `app` が実行中であることを確認します。

## メモをコンテナにコピーする

`docker cp` は、このフォルダーから `CONTAINER:PATH` にコピーします。`/` で終わるパスはフォルダーなので、ファイルの名前は変わりません。

```sh
docker cp note.txt app:/tmp/
```

コンテナは動き続けます。Podbag は、コマンドが成功し、`app` がまだ実行中であることを確認します。

## コンテナの中でメモを読む

```sh
podbag exec app cat /tmp/note.txt
```

ターミナルに `Hello from note.txt` と表示されます。Podbag はこの出力を確認します。

## コンテナからファイルを取り出す

ファイルを取り出すには、順番を逆にします。先に `CONTAINER:PATH`、次にこのフォルダー内の保存先を書きます。

```sh
docker cp app:/reply.txt reply.txt
```

Podbag は、実習用のディレクトリに `reply.txt` があることを確認します。

## イメージをアーカイブに保存する

`save` は、イメージを名前と設定と一緒に 1 つの tar ファイルに書き出します。`-o` はファイル名を指定します。

```sh
podbag save -o busybox.tar docker.io/library/busybox:1.37.0
```

Podbag は、実習用のディレクトリに `busybox.tar` があることを確認します。

## コンテナとイメージを削除する

`app` はまだ実行中なので、`-f` で停止してから削除します。次に、イメージを削除します。

```sh
podbag rm -f app
podbag rmi docker.io/library/busybox:1.37.0
```

- **Podbag Desktop で:** **実習コンテナ → app → 削除**を選び、確認します。
- **TUI で:** **コンテナ**で `app` を選び、`d` を押してから `y` を押します。
- **Podbag Desktop で:** **実習コンテナ → イメージ docker.io/library/busybox:1.37.0 を削除**を選び、確認します。
- **TUI で:** **イメージ**で `docker.io/library/busybox:1.37.0` を選び、`d` を押してから `y` を押します。

Podbag は、コンテナが消えたことを確認し、次にイメージが消えたことを確認します。

## アーカイブからイメージを読み込む

`load` はアーカイブを読み、イメージを名前と一緒にもう一度保存します。

```sh
podbag load -i busybox.tar
```

podbag は `Loaded image: docker.io/library/busybox:1.37.0` と表示します。Podbag はイメージが戻ったことを確認します。別のコンピューターでも、`podbag load`（または `docker load`）で同じファイルを読み込めます。

## 片付けて終了する

読み込んだイメージは残したままでかまいません。同じターミナルで実習を終了します。

```sh
exit
```

一時的な実習環境が、そのファイルと読み込んだイメージと一緒に削除されます。Training にモジュールの完了が表示されます。
