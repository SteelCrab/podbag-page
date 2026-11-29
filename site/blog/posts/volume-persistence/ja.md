---
title: "Podbag Training · コンテナが変わってもファイルを残す"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "ボリュームは、コンテナを削除しても残るファイルを保存します。"
image: read-en.png
image_alt: "コンテナが変わってもファイルを残す"
outline: "実習の流れ"
draft: false
---

ボリュームは、コンテナを削除しても残るファイルを保存します。アニメーションを見てから、`app-a` と `app-b` で同じ流れを試します。

**所要時間** 15 分

![app-a がボリューム training-data に note.txt を書き、app-b がそれを読みます。両方のコンテナを削除してもボリュームは残ります](architecture-ja-light.svg)

## 初心者コース

[最初のコンテナを実行する](../container-basics/) → [ブラウザーで Web サーバーを開く](../web-basics/) → **コンテナが変わってもファイルを残す** → [Web サービスを入れ替えて片付ける](../web-service-lifecycle/)

[![コンテナを入れ替えてもボリュームは残ります](volume-life.webp)](volume-life.mp4)

## 実習を開始する

Podbag Desktop と CLI の 0.4.0 以降が必要です。

Podbag Desktop で **Training** を開き、**コンテナが変わってもファイルを残す**を選びます。新しいモジュールは**更新**の後に表示されます。表示された開始コマンドをターミナルで実行します。

```sh
podbag lab start volume-persistence
```

`training $` プロンプトが表示されたら続けます。実習環境には専用のイメージ保存場所があり、最初は空です。

![実習を開始する](start-en.png)

Podbag Desktop の代わりに TUI で手順を進めるには、`--tui` を付けます。

```sh
podbag lab start volume-persistence --tui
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

![実習コンテナにある docker.io/library/busybox:1.37.0 を取得ボタン](gui-pull-en.png)

## ボリュームを作成する

実習環境に、名前付きボリューム `training-data` を作成します。

```sh
podbag volume create training-data
```

- **Podbag Desktop で:** **実習ボリューム → ボリューム training-data を作成**を選びます。
- **TUI で:** **ボリューム**を開き、`v` を押して `training-data` と入力し、`Enter` を押します。

![ボリュームを作成する](create-en.png)

## app-a からファイルを書く

`-v training-data:/data` はボリュームをコンテナにつなぎます。このコマンドは `note.txt` を書き、`app-a` は終了します。

```sh
podbag run --name app-a --network none -v training-data:/data docker.io/library/busybox:1.37.0 sh -c 'printf "%s\n" "hello from app-a" > /data/note.txt'
```

![app-a からファイルを書く](write-en.png)

## app-a を削除する

停止したコンテナを削除します。ボリュームは実習環境に残ります。

```sh
podbag rm app-a
```

- **Podbag Desktop で:** **実習コンテナ → app-a → 削除**を選び、確認します。
- **TUI で:** **コンテナ**で `app-a` を選び、`d` を押してから `y` を押します。

![app-a を削除する](removeWriter-en.png)

## app-b でファイルを読む

`app-b` は同じボリュームをマウントします。末尾の `:ro` で読み取り専用になります。ターミナルに `hello from app-a` と表示されます。

```sh
podbag run --name app-b --network none -v training-data:/data:ro docker.io/library/busybox:1.37.0 cat /data/note.txt
```

![app-b でファイルを読む](read-en.png)

![app-b でファイルを読む](terminal-read-en.png)

## app-b を削除する

ボリュームを削除する前に、2 つ目のコンテナを削除してボリュームを解放します。

```sh
podbag rm app-b
```

- **Podbag Desktop で:** **実習コンテナ → app-b → 削除**を選び、確認します。
- **TUI で:** **コンテナ**で `app-b` を選び、`d` を押してから `y` を押します。

![app-b を削除する](removeReader-en.png)

## ボリュームの詳細を開く

`volume inspect` は、名前やマウント先など、ボリュームの詳細を表示します。コマンドを実行するか、Desktop または TUI でボリュームを開きます。

```sh
podbag volume inspect training-data
```

- **Podbag Desktop で:** **実習ボリューム → training-data**を選びます。
- **TUI で:** **ボリューム**で `training-data` を選び、`Enter` を押します。

Podbag は詳細に `training-data` があることを確認します。

![ボリュームの詳細を開く](inspect-en.png)

![ボリュームの詳細を開く](gui-inspect-en.png)

## ボリュームを削除する

`volume rm` はボリュームとその中のファイルを削除します。コマンドを実行するか、Desktop または TUI で削除します。Desktop では、確認画面に `training-data` が表示されていることを確かめます。

```sh
podbag volume rm training-data
```

- **Podbag Desktop で:** **実習ボリューム → training-data → 削除**を選び、確認します。
- **TUI で:** **ボリューム**で `training-data` を選び、`d` を押してから `y` を押します。

Podbag は `training-data` がなくなったことを確認します。

![ボリュームを削除する](delete-en.png)

![ボリュームを削除する](gui-delete-en.png)

## ボリュームの一覧を確認する

同じターミナルに戻ります。ボリュームの一覧に `training-data` はもうありません。

```sh
podbag volume ls
```

![ボリュームの一覧を確認する](checkVolumes-en.png)

## 実習を終了する

最後の手順に表示されるコマンドを実行します。実習環境が削除された後、Training に完了が記録されます。

```sh
exit
```

![実習を終了する](finish-en.png)

![Training にすべての手順が完了と表示されます](complete-en.png)

[次のモジュール · Web サービスを入れ替えて片付ける](../web-service-lifecycle/)
