---
title: "Podbag Training · ログを使って Web サーバーを復旧する"
date: 2026-11-25
author: team
categories: [how-to]
tags: [cli, containers, desktop, logs, training]
summary: "起動時のログで足りない設定を見つけます。その後、復旧したサービスが応答することを確認します。"
image: logs-step-en.png
image_alt: "Training に起動ログを読むコマンドが表示されます"
outline: "実習の流れ"
draft: false
---

Web サーバーは、起動スクリプトが必須の設定を確認した時点で終了することがあります。このモジュールでは、コンテナのログで足りない設定を見つけます。修正の結果はブラウザーで確認します。

**所要時間** 10〜15 分。このモジュールは [Web サービスを入れ替えて片付ける](../web-service-lifecycle/)の続きです。

![1 つ目の lab-web は SITE_TITLE がないので終了し、ログにその理由が出ます。2 つ目の lab-web は設定を受け取り、127.0.0.1:18082 で配信します](architecture-ja-light.svg)

## モジュールを開始する

Podbag Desktop と CLI の 0.4.0 以降が必要です。

Podbag Desktop で **Training** を開き、**ログを使って Web サーバーを復旧する**を選びます。新しいモジュールは**更新**の後に表示されます。表示された開始コマンドをターミナルで実行します。

```sh
podbag lab start web-service-recovery
```

`training $` プロンプトが表示されたら続けます。実習環境には専用のイメージ保存場所があり、最初は空です。

![Training に復旧の手順と開始コマンドが表示されます](start-en.png)

Podbag Desktop の代わりに TUI で手順を進めるには、`--tui` を付けます。

```sh
podbag lab start web-service-recovery --tui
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

## サーバーを実行して失敗を調べる

Training からコマンドをコピーします。サーバーはバックグラウンドで起動し、環境変数 `SITE_TITLE` を確認します。このコマンドではこの設定がないので、起動スクリプトはコード `1` で終了します。

```sh
podbag run -d --name lab-web --network none docker.io/library/busybox:1.37.0 sh -c 'if [ -z "$SITE_TITLE" ]; then echo "SITE_TITLE is required" >&2; exit 1; fi; mkdir -p /www && printf "%s\n" "$SITE_TITLE" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

**実習コンテナ → lab-web** を開きます。コンテナの詳細で `Exited (1)` を探します。このコンテナを開くと、Training はログの手順に進みます。

- **Podbag Desktop で:** **実習コンテナ → lab-web**を選びます。
- **TUI で:** **コンテナ**で `lab-web` を選び、`Enter` を押します。

ターミナルでは、`podbag ps -a` の STATUS 列に `Exited (1)` が表示されます。この手順は Desktop か TUI で完了します。

![実習コンテナの詳細に、コード 1 で終了した lab-web が表示されます](failed-en.png)

## 起動ログを読む

同じターミナルに戻ります。プロセスに必要な設定がログでわかります。

```sh
podbag logs lab-web
```

- **Podbag Desktop で:** **実習コンテナ → lab-web → ログ**を選びます。
- **TUI で:** **コンテナ**で `lab-web` を選び、`l` を押します。

![終了したコンテナを調べた後、Training でログのコマンドが強調されます](logs-step-en.png)

![ターミナルに SITE_TITLE is required と表示されます](terminal-logs-en.png)

## 足りない設定を渡す

同じ名前をもう一度使うため、失敗したコンテナを削除します。次に、Training に表示されるコマンドを実行します。`-e` オプションは、新しいコンテナの中に `SITE_TITLE` を設定します。既定の `18082` がすでに使われている場合は、Training に表示されるポートを使います。

```sh
podbag rm lab-web
```

- **Podbag Desktop で:** **実習コンテナ → lab-web → 削除**を選び、確認します。
- **TUI で:** **コンテナ**で `lab-web` を選び、`d` を押してから `y` を押します。

```sh
podbag run -d --name lab-web -p 127.0.0.1:18082:8080 -e 'SITE_TITLE=Recovered Podbag site' docker.io/library/busybox:1.37.0 sh -c 'if [ -z "$SITE_TITLE" ]; then echo "SITE_TITLE is required" >&2; exit 1; fi; mkdir -p /www && printf "%s\n" "$SITE_TITLE" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

## 修正したサーバーを確認する

**実習コンテナ → lab-web → ポートを表示**に移動します。**ブラウザーで開く**を選びます。ページに **Recovered Podbag site** と表示されます。Podbag は、HTTP 200 の応答と期待どおりのタイトルを確認します。

- **Podbag Desktop で:** **実習コンテナ → lab-web → ポートを表示**を選びます。
- **TUI で:** **コンテナ**で `lab-web` を選び、`Enter` を押します。
- **Podbag Desktop で:** **ブラウザーで開く**を選びます。
- **TUI で:** ブラウザーで `http://127.0.0.1:18082/` を開きます。ページが表示されたら `o` を押します。

ターミナルでは、`podbag ps` の PORTS 列に同じ対応 `127.0.0.1:18082->8080/tcp` が表示されます。この手順は Desktop か TUI で完了します。

![実行中のサーバーの詳細に、localhost のアドレスとブラウザーのボタンが表示されます](ports-en.png)

![復旧したページに Recovered Podbag site と表示されます](page-en.png)

## 片付けて終了する

`podbag stop lab-web`、または Desktop か TUI で `lab-web` を停止します。同じターミナルでコンテナを削除し、実習を終了します。

- **Podbag Desktop で:** **実習コンテナ → lab-web → 停止**を選びます。停止ボタンは `lab-web` の行の右端にある □ アイコンです。
- **TUI で:** **コンテナ**で `lab-web` を選び、`x` を押します。
- **Podbag Desktop で:** **実習コンテナ → lab-web → 削除**を選び、確認します。
- **TUI で:** **コンテナ**で `lab-web` を選び、`d` を押してから `y` を押します。

```sh
podbag stop lab-web
podbag rm lab-web
exit
```

一時的な実習用のリソースが削除されます。Training にモジュールの完了が表示されます。

![Training に復旧の実習の完了が記録されます](complete-en.png)

[次の Training モジュール · 2 つのコンテナを名前でつなぐ](../container-network/)
