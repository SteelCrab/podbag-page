---
title: "Podbag Training · ブラウザーで Web サーバーを開く"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "Web サーバーはコンテナ内のポートで待ち受けます。"
image: gui-ports-en.png
image_alt: "ブラウザーで Web サーバーを開く"
outline: "実習の流れ"
draft: false
---

Web サーバーはコンテナ内のポートで待ち受けます。ポートを公開すると、ブラウザーはこのコンピューター上のアドレスで接続できます。このモジュールのアドレスは、このコンピューターからだけ開けます。

**所要時間** 10 分

![ブラウザーが 127.0.0.1:18080 を開くと、実習環境の Web サーバー lab-web のポート 8080 につながります](architecture-ja-light.svg)

## 初心者コース

[最初のコンテナを実行する](../container-basics/) → **ブラウザーで Web サーバーを開く** → [コンテナが変わってもファイルを残す](../volume-persistence/) → [Web サービスを入れ替えて片付ける](../web-service-lifecycle/)

## 実習を開始する

Podbag Desktop と CLI の 0.4.0 以降が必要です。

Podbag Desktop で **Training** を開き、**ブラウザーで Web サーバーを開く**を選びます。新しいモジュールは**更新**の後に表示されます。表示された開始コマンドをターミナルで実行します。

```sh
podbag lab start web-basics
```

`training $` プロンプトが表示されたら続けます。実習環境には専用のイメージ保存場所があり、最初は空です。

![実習を開始する](start-en.png)

Podbag Desktop の代わりに TUI で手順を進めるには、`--tui` を付けます。

```sh
podbag lab start web-basics --tui
```

TUI では、コマンドの手順で `:` を押すと Training シェルが開きます。`exit` と入力すると TUI に戻ります。`q` を押すと実習を終了します。

既定のポートがすでに使われている場合は、Training に表示されるポートを使います。コマンドとブラウザーのアドレスには同じポートが表示されます。

## イメージを取得する

コンテナはイメージから実行します。イメージにはプログラムとファイルが入っています。実習環境のイメージ保存場所は空なので、Web サーバーを実行する前にイメージを取得します。

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **Podbag Desktop で:** **実習コンテナ → docker.io/library/busybox:1.37.0 を取得**を選びます。
- **TUI で:** **イメージ**を開き、`p` を押して `docker.io/library/busybox:1.37.0` と入力し、`Enter` を押します。

`docker.io` は Docker Hub です。Podbag は `docker.io/library/busybox:1.37.0` が保存されたことを確認します。

![実習コンテナにある docker.io/library/busybox:1.37.0 を取得ボタン](gui-pull-en.png)

## Web サーバーを実行する

現在の手順のコマンドをコピーします。このコマンドは BusyBox を実行し、ファイル `/www/index.html` を配信します。前の手順で取得したイメージを使うので、もう一度ダウンロードはしません。

```sh
podbag run -d --name lab-web -p 127.0.0.1:18080:8080 docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && printf "%s\n" "Podbag Training" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

![Web サーバーを実行する](runWeb-en.png)

## Desktop でポートの対応を確認する

**実習コンテナ → lab-web → ポートを表示**を開きます。既定の対応は `127.0.0.1:18080 → 8080/tcp` です。最初のポートはこのコンピューターのポートです。2 つ目のポートはコンテナのポートです。

- **Podbag Desktop で:** **実習コンテナ → lab-web → ポートを表示**を選びます。
- **TUI で:** **コンテナ**で `lab-web` を選び、`Enter` を押します。

ターミナルでは、`podbag ps` の PORTS 列に同じ対応 `127.0.0.1:18080->8080/tcp` が表示されます。この手順は Desktop か TUI で完了します。

![Desktop でポートの対応を確認する](ports-en.png)

![Desktop でポートの対応を確認する](gui-ports-en.png)

## ブラウザーでページを開く

**ブラウザーで開く**を選びます。ページに **Podbag Training** と表示されます。Desktop は、ローカルのアドレスが HTTP 200 と期待どおりのテキストを返すことを確認します。

- **Podbag Desktop で:** **ブラウザーで開く**を選びます。
- **TUI で:** ブラウザーで `http://127.0.0.1:18080/` を開きます。ページが表示されたら `o` を押します。

![ブラウザーでページを開く](browser-en.png)

![ブラウザーでページを開く](web-browser-en.png)

## Web サーバーを停止する

`stop` は実行中のコンテナを止めます。コンテナは削除されず、`exited` の状態で残ります。コマンドを実行するか、Desktop または TUI で停止します。

```sh
podbag stop lab-web
```

- **Podbag Desktop で:** **実習コンテナ → lab-web → 停止**を選びます。停止ボタンは `lab-web` の行の右端にある □ アイコンです。
- **TUI で:** **コンテナ**で `lab-web` を選び、`x` を押します。

Podbag は `lab-web` が停止したことを確認します。

![Web サーバーを停止する手順に、Desktop での操作と podbag stop lab-web コマンドが表示されます](stop-en.png)

![実習コンテナで lab-web の行の右端にある停止ボタン](gui-stop-en.png)

## 停止したコンテナを削除する

同じターミナルで削除のコマンドを実行します。`lab-web` がなくなると、次の手順が表示されます。

```sh
podbag rm lab-web
```

- **Podbag Desktop で:** **実習コンテナ → lab-web → 削除**を選び、確認します。
- **TUI で:** **コンテナ**で `lab-web` を選び、`d` を押してから `y` を押します。

![停止したコンテナを削除する](remove-en.png)

## 実習を終了する

最後の手順に表示されるコマンドを実行します。実習環境が削除された後、Training に完了が記録されます。

```sh
exit
```

![実習を終了する](finish-en.png)

![Training にすべての手順が完了と表示されます](complete-en.png)

[次のモジュール · コンテナが変わってもファイルを残す](../volume-persistence/)
