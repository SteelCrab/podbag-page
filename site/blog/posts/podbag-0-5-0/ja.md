---
title: "Podbag 0.5.0"
date: 2026-12-05
author: team
categories: [announcements]
tags: [release, kubernetes, compose, tui, desktop]
summary: "podbag コマンドで Compose と Swarm を実行できます。Desktop、CLI、TUI からローカル Kubernetes クラスターを作り、コーディング作業ごとに専用のサンドボックスを使えます。"
image: card-ja.png
image_alt: "Podbag 0.5.0"
draft: false
---

Podbag 0.5.0 をリリースしました。`podbag` コマンドで Compose と Swarm を実行できるようになりました。Desktop からローカル Kubernetes クラスターを作れます。ターミナルのダッシュボードでも、Desktop と同じ操作ができます。Desktop はイメージのレイヤーごとの変更を表示します。Kubernetes ランタイムにも多くの機能が加わりました。

## podbag コマンドで Compose と Swarm

- `podbag compose` は、Linux と macOS で Podbag に対して Docker Compose を実行します。`docker` のコンテキストは変わりません。先に Docker CLI と Compose プラグインを入れます。
- `podbag swarm init` は Swarm のマネージャーを作ります。`podbag service create` と `podbag service scale` は、レプリカをコンテナとして実行します。`node`、`stack`、`secret`、`config` も使えます。
- Podbag と Docker Engine のノードは、同じ Swarm でマネージャーにもワーカーにもなれます。ワーカーが止まると、そのタスクはほかのノードで開始します。

```sh
podbag compose up -d
podbag swarm init
podbag service create --name web --replicas 3 nginx:alpine
```

[Compose と Swarm のコマンド](/docs/cli/#swarm)

## Desktop、CLI、TUI からローカル Kubernetes

**Kubernetes** ページを開くと、クラスターの一覧が表示されるようになりました。ローカルクラスターと kubeconfig のコンテキストが並びます。各クラスターには**接続済み**または**接続できません**と表示されます。**クラスターを追加**を選ぶと、ローカルの Kind クラスターを作れます。Desktop のパッケージには Kind が含まれます。macOS では、クラスターは Podbag VM で動きます。

![Podbag Desktop 0.5.0 の Kubernetes ページ。クラスター一覧に各クラスターの状態と「クラスターを追加」ボタンがあります](desktop-clusters-ja.png "すべてのクラスターと状態を 1 ページで確認できます。")

- CLI では `podbag kube status`、`create`、`reset`、`delete` を使います。TUI では `F6` を押します。3 つとも同じクラスターを管理します。
- ダイアログを閉じても作成は続きます。結果を見るには、ダイアログをもう一度開きます。
- 試験的な機能: Pod ランタイムに **Podbag** を選ぶか、`podbag kube create --runtime podbag` を実行します。すると標準の Kind ノードで、containerd の代わりに `podbag cri serve` が Pod を実行します。

## コーディング作業ごとのサンドボックス

`podbag sandbox` は、フォルダーを新しいコンテナにコピーします。コーディングエージェントは、あなたのファイルに触れずに、そこでテストを実行できます。サンドボックスには既定でネットワークがありません。CPU 1 個、メモリ 1 GiB、プロセス 256 個が割り当てられます。

```sh
podbag sandbox create --name agent-tests --image node:22 --workspace .
podbag sandbox exec agent-tests -- npm test
podbag sandbox export agent-tests > agent-tests.tar
podbag sandbox rm agent-tests
```

[サンドボックスの仕組み](/docs/reference/#coding-task-sandboxes)

## レイヤーごとのファイルを見る

Desktop の**イメージ**には、各イメージが一度だけ表示されます。名前とタグは横に並びます。イメージを開くと、新しいタブが 2 つあります。

- **ファイル**: ファイルを選ぶと、そのサイズ、ファイルを共有するイメージ、ファイルを追加したレイヤーが表示されます。
- **レイヤー**: レイヤーを選ぶと、そのレイヤーが追加または変更したファイルが表示されます。

![Podbag Desktop 0.5.0 のイメージの「レイヤー」タブ。選んだレイヤーと、そのレイヤーが追加または変更したファイル](desktop-layers-ja.png "各レイヤーが追加または変更したファイル。")

## ターミナルのダッシュボードで Desktop と同じ操作

`podbag tui` の見た目が新しくなりました。幅の広いターミナルでは、一覧の横にリソースの数と選んだ項目の詳細が表示されます。

- `R` を押すとコンテナを実行します。イメージ一覧では、`I` でイメージのタグ、ファイル、レイヤーを表示し、`S` で Trivy でスキャンします。
- `F10`、`F11`、`F12` で、モデル、拡張機能、ビルダーを開きます。`V` で Podbag VM を開始または停止します。
- `F8` で Training のカタログを一覧表示して検索します。ダッシュボードのボタンとメニューでマウスのクリックが使えます。

![podbag tui 0.5.0 のイメージ一覧。選んだイメージの操作、タグ、サイズが表示されています](tui-images-ja.png "選んだイメージの横に操作が並びます。")

## Kubernetes ランタイム

`podbag cri serve` に、足りなかった機能のほとんどが加わりました。

- `kubectl attach -it` と `kubectl run -it`、WebSocket での exec と attach。
- `hostUsers: false` の Pod は、Linux 6.15 以降で専用のユーザー名前空間を使います。
- seccomp の `Localhost` プロファイル、AppArmor、SELinux。
- `Bidirectional` マウントとイメージボリューム。
- runc や crun などの RuntimeClass ハンドラー。
- CRIU によるチェックポイントと、そこからの復元。

## ランタイムと macOS

- `--device-cgroup-rule` は、種類と番号でデバイスを許可します。NVIDIA の CDI ファイルも使えます。
- `podbag info` は、エンジンとそのコンテナ、イメージを表示します。`podbag completions` はシェルの Tab 補完を作ります。インストーラーは Bash、Zsh、Fish に補完を設定します。
- macOS では、Docker Desktop のようにイベントを監視するだけのアプリで VM が起動したままになることはなくなりました。待機中の VM には**スリープモード**と表示され、次のコンテナコマンドで起動します。
- macOS では、VM は Mac が使っていないネットワークを選びます。VM の既定値は Mac の CPU とメモリに合わせて決まります。
- Desktop と TUI はロシア語に対応しました。このサイトもロシア語に対応しています。

## 0.4.1 の変更点

0.4.1 は 11月30日に記事なしでリリースしました。

- モジュールのタイトル、ステップ名、コマンドで **Training** を検索できます。
- 練習セッション中は、サイドバーの **Training** の横に**進行中**と表示されます。モジュールのカードには現在のステップが表示されます。
- **実習コンテナ**と**実習ボリューム**は、サイドバーの **Training** の下に移りました。

[Podbag 0.5.0 をダウンロード](https://github.com/SteelCrab/podbag/releases/tag/v0.5.0)

## CLI だけをインストールする

Linux と macOS では、Desktop なしで CLI だけを使えます。インストーラーは CPU に合ったビルドを選びます。ダウンロードしたファイルの SHA-256 チェックサムも検証します。

```sh
curl -fsSL https://podbag.dev/install.sh | PODBAG_VERSION=v0.5.0 sh
podbag --version
```

この CLI を後でアップデートするには、`podbag upgrade` を実行します。

[変更履歴](https://github.com/SteelCrab/podbag/blob/v0.5.0/CHANGELOG.md#v050-2026-12-04)
