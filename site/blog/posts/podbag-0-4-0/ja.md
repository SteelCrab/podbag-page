---
title: "Podbag 0.4.0 リリース"
date: 2026-11-29
author: team
categories: [announcements]
tags: [release, desktop, training, images, networking]
summary: "Podbag Desktop が GPU で自分のウィンドウを描くようになり、フォームからコンテナを実行できます。Training モジュールは podbag.dev から届き、使っていないイメージは圧縮できます。"
image: card-ja.png
image_alt: "Podbag 0.4.0 リリース"
draft: false
---

Podbag 0.4.0 をリリースしました。Podbag Desktop の画面を新しくし、Training のモジュールは 27 個になりました。エンジンには、イメージ圧縮、ネットワークと DNS のオプション、管理された BuildKit が加わりました。

## 新しい Podbag Desktop

Podbag Desktop は、GPU で画面を自分で描くようになりました。Metal、Direct3D 12、Vulkan、OpenGL のどれかを使います。WebView で Web ページを表示する方式はやめました。理由は [GPUI と Tauri で作った同じ画面](/blog/gpui-tauri-desktop-ui/)と [Desktop を 2 回移植した記事](/blog/rust-ui-layer-vs-gpui/)にあります。

- ページ、ダイアログ、トレイ項目、設定は同じです。7 つの言語もそのままです。
- 設定、ログイン時の起動、アプリの質問への答えは 0.3.x から引き継がれます。
- **Linux。** アプリに WebKitGTK と libxdo は不要になりました。ウィンドウは Mesa か GPU ドライバーが描きます。
- **Windows。** インストーラーは WebView2 をダウンロードしなくなりました。インストール済みの 0.3.x をその場で置き換えます。フォルダー、ショートカット、ログイン時の起動はそのままです。
- **macOS。** ウィンドウに標準のタイトルバーがあります。ウィンドウを動かすときは、ツールバーではなくタイトルバーをドラッグします。
- スクリーンリーダーは、まだウィンドウを読み上げられません。

## Desktop でコンテナを実行する

**コンテナ**ページで**コンテナを実行**を選びます。**イメージ**ページからイメージを実行することもできます。フォームには、イメージ、名前、ポート、環境変数、ボリューム、コマンド、再起動ポリシー、自動削除のオプションを入れます。イメージがなければ Desktop が pull します。コンテナが起動すると、そのログを開きます。[Desktop でコンテナを管理する](/blog/gui-containers/)

![Podbag Desktop 0.4.0 のコンテナ実行フォーム。nginx:alpine、ポート 8080→80、読み取り専用のボリュームを入れたところ](desktop-run-ja.png "フォームからコンテナを実行します。")

Desktop にはほかにも次の機能が加わりました。

- **設定**を名前で検索します。
- エンジンのオプション、ネットワークと DNS の既定値、レジストリプロキシ、タスクの通知、Buildx ビルダーを設定します。
- macOS では、共有フォルダー、同期共有、VM のディスクを設定します。
- 自分専用のローカル Kind クラスターを作り、OpenShift Route を表示します。
- イメージのセキュリティを分析し、ローカルモデルを実行し、宣言型の拡張機能をインストールします。

## podbag.dev から届く Training

Training のモジュールは、[podbag.dev のカタログ](/training/)から届くようになりました。新しいモジュールは、podbag を更新しなくても表示されます。Desktop は、起動したとき、**Training** を開いたとき、**更新**を選んだときにカタログを更新します。`podbag lab list` もカタログを更新します。

- モジュールは 27 個です。コンテナ、イメージ、ボリューム、ネットワーク、ビルド、レジストリ、Compose などを扱います。
- 各ステップは Podbag Desktop でも TUI でもできます。各ガイドに両方のやり方があります。TUI で行うには `podbag lab start <id> --tui` を実行します。
- モジュールはデータファイルです。podbag はカタログの SHA-256 でファイルを検証し、モジュールファイルのコマンドを実行することはありません。
- オフラインでも、インストール済みのモジュールは残ります。終えたモジュールは、更新のあとも終えたままです。

![Podbag Desktop 0.4.0 の Training モジュール。各ステップに、Desktop で操作する場所とコマンドが表示されます](desktop-training-ja.png "ステップは Desktop でもコマンドでもできます。")

## 使っていないイメージを圧縮する

podbag は、どのコンテナも使っていないイメージを、ファイルごとに zstd で圧縮できます。既定ではオフです。私たちのテストでは、ストアが 725 MB から 337 MB になりました。[仕組みとコスト](/blog/idle-image-compression/)

- `podbag system compression idle` でオンにします。7 日間使われていないイメージが圧縮されます。
- `podbag system compress` はすぐに圧縮します。`podbag system decompress` は元に戻します。
- 圧縮されたイメージを使うコンテナは、先に展開します。遅くなるのは最初の起動だけです。python では 30 ms ではなく 1.4 秒でした。
- Podbag Desktop は、更新のあとに一度だけ確認します。**設定**にもスイッチがあります。

## ネットワークと DNS

- 実行中のコンテナにネットワークを接続したり、切断したりします。ブリッジネットワークで固定アドレスを設定します。コンテナは、組み込みの DNS サービスで互いの名前を見つけます。
- `podbag run` と `podbag create` は、Docker と同じく `--add-host NAME:IP`、`--dns`、`--dns-search`、`--dns-option` を受け付けます。`host-gateway` はホストを表します。Compose の `extra_hosts` と `dns` も有効になりました。
- macOS では、`-p 5353:53/udp` のような UDP ポートも、TCP ポートと同じく localhost で応答します。

## ビルドとランタイム

- `podbag build` と `docker build` は、レジストリごとに自分のログイン情報でプライベートなベースイメージを pull します。
- ネイティブの Linux では、`podbag build --buildkit` で管理された BuildKit を使えます。ビルドシークレット、SSH エージェント、キャッシュマウント、外部キャッシュ、マルチプラットフォームのエクスポートに対応します。
- 新しいイメージのコマンド: `podbag image history` と `podbag image import`。
- Linux のデバイス、DRM や NVIDIA の GPU、読み取り専用のルートファイルシステムを使えます。
- rootful の Linux エンジンでは、NFS とローカルの Unix ソケットのボリュームドライバーを使えます。コンテナのログを syslog か journald に送れます。
- 登録した SSH ワーカーで Swarm サービスのレプリカを実行します。

[Podbag 0.4.0 をダウンロード](https://github.com/SteelCrab/podbag/releases/tag/v0.4.0)

## CLI だけをインストールする

Linux と macOS では、Desktop なしで CLI だけを使えます。インストーラーは Intel Mac も含め、CPU に合ったビルドを選びます。ダウンロードしたファイルの SHA-256 チェックサムも検証します。

```sh
curl -fsSL https://podbag.dev/install.sh | PODBAG_VERSION=v0.4.0 sh
podbag --version
```

この CLI を後でアップデートするには、`podbag upgrade` を実行します。

[変更履歴](https://github.com/SteelCrab/podbag/blob/v0.4.0/CHANGELOG.md#v040-2026-11-28)
