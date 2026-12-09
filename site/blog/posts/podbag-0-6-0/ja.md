---
title: "Podbag 0.6.0"
date: 2026-12-09
author: team
categories: [announcements]
tags: [release, git, sandboxes, terraform, desktop, tui]
summary: "Git ブランチごとにサンドボックスを作成し、AWS プロバイダーを共有して Terraform を実行できます。Windows と Linux のアイドル時はエンジンがスリープします。"
image: card-ja.png
image_alt: "Podbag 0.6.0"
draft: false
---

複数のコーディングエージェントが同じ Git の作業ツリーを編集すると、変更が競合することがあります。Podbag 0.6.0 では、Git スナップショットのサンドボックス、Terraform の操作、Windows と Linux のエンジンのスリープモードが追加されました。

## Git スナップショットでブランチごとの作業環境を用意する {#git-sandboxes}

ローカルのブランチやコミットからサンドボックスを作成できます。内容と Git のファイルモードが同じ追跡ファイルはスナップショット間でストレージを共有し、それぞれの作業環境に独自の変更が残ります。

Desktop の **Git サンドボックス** で **新しいサンドボックス** を選び、リポジトリとブランチまたはコミットを指定します。TUI では `W` を押します。選んだ作業環境の MCP 設定をコピーし、コーディングエージェントに接続することもできます。

![ブランチを選択した Podbag Desktop の Git サンドボックス画面](/images/git-sandboxes/desktop.png "サンプルの作業環境を使った開発プレビュー。")

Git リポジトリから HEAD の作業環境を作り、ファイルを変更して Git パッチに書き出せます。

```sh
podbag sandbox create --name agent-a --image python:3.13-alpine --repo . --ref HEAD
podbag sandbox exec agent-a -- sh -c 'echo sandbox > /workspace/sandbox-note.txt'
podbag sandbox stop agent-a
podbag sandbox patch agent-a > agent-a.patch
git apply --check agent-a.patch
```

元のベースコミットでパッチを確認して適用します。書き出しのためにリポジトリを保持してください。スナップショットには選んだコミットの追跡ファイルが含まれます。未コミットの作業やサブモジュールには `--workspace` によるディレクトリのサンドボックスを利用できます。

Linux ARM64 で各 300 MiB のブランチを 10 個用意した開発ビルドの公開ベンチマークでは、スナップショットの追加ディスク使用量は {{n:442.20}} MiB でした。ストレージ、メモリ、作成時間の測定結果は [10 ブランチのベンチマーク](/blog/git-sandbox-worktree-benchmark/) に掲載しています。

## AWS ミラーを共有する Terraform {#terraform}

Podbag はエンジンの中で Terraform 1.10.0 を実行します。同じバージョンの AWS プロバイダーを指定したプロジェクトは、共有ローカルミラーの検証済みファイルを再利用できます。Terraform ビューにはプロジェクトのファイルサイズの合計とミラーのディスク割り当て量が表示されます。

![Podbag Desktop の Terraform コマンドとミラーのディスク使用量](terraform-mirror.png "サンプルのミラーデータを使った開発プレビュー。")

Terraform のプロジェクトフォルダーで次のコマンドを実行するか、Desktop の **Terraform** を開きます。Podbag の TUI では `T` を押します。

```sh
podbag terraform init --aws-version 5.0.0
podbag terraform validate
podbag terraform plan
```

[Terraform プロバイダーミラーのベンチマーク](/blog/terraform-aws-provider-mirrors/) を読む。

## スリープモードと Windows TUI {#platforms}

- Windows の WSL ベースのエンジンと Linux のオンデマンドサービスは、アイドル時にスリープし、次のコンテナコマンドで起動します。実行中のワークロードがある間はエンジンが動作し続けます。
- Windows Console Host に対応したグリフで、TUI のアイコン、枠線、キー表示を描画します。

## 更新とダウンロード {#downloads}

0.5.0 以降の 2 つのリリースでも更新機能が改善されました。

- 0.5.1 から `podbag upgrade` は CLI とインストール済み Desktop のバージョンをまとめて確認し、利用できる更新をインストールします。
- 0.5.2 では x86-64 と ARM64 向けの [NixOS flake サポート](https://github.com/SteelCrab/podbag/blob/v0.6.0/docs/usage.md#nixos) が追加されました。Desktop は新しいバージョンがあるときに更新の操作を表示します。

インストール済みの Podbag を更新します。

```sh
podbag upgrade
podbag --version
```

Linux CLI はビルドごとにファイル名が分かれています。glibc 版は Debian 12 でビルドされ、musl 版は静的にリンクされています。

| Linux ビルド | x86-64 | ARM64 |
| --- | --- | --- |
| glibc | [podbag-x86_64-linux-glibc](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-x86_64-linux-glibc) | [podbag-aarch64-linux-glibc](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-aarch64-linux-glibc) |
| 静的 musl | [podbag-x86_64-linux-musl](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-x86_64-linux-musl) | [podbag-aarch64-linux-musl](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-aarch64-linux-musl) |

どちらも [SHA256SUMS](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/SHA256SUMS) で検証できます。[crates.io](https://crates.io/crates/podbag/0.6.0) からは `cargo install podbag --version 0.6.0 --locked` で CLI をインストールできます。

[Podbag 0.6.0 をダウンロード](https://github.com/SteelCrab/podbag/releases/tag/v0.6.0) · [変更履歴](https://github.com/SteelCrab/podbag/blob/v0.6.0/CHANGELOG.md#v060-2026-12-09)
