---
title: "Git のブランチが 10 本あっても、共通ファイルの保存は 1 回"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [git, sandboxes, storage]
summary: "各 300 MiB のブランチ 10 本で、追加のディスク使用量が 3,001.71 MiB から 442.20 MiB に減りました。初回の準備には 13.11 秒多くかかりました。"
image: benchmark.png
image_alt: "ディスク、ファイルメモリ、準備時間の比較"
draft: false
---

PODBAG は複数のコンテナイメージで同じファイルを一度だけ保存します。別々のブランチで並行して作業するときも、変更を個別に保ちながら、読み込むファイルをディスクとメモリで共有できるかを調べました。

## ブランチ間でファイルを共有する仕組み {#architecture}

Docker ではブランチごとに Git ワークツリーを作り、個別のコンテナにマウントしました。PODBAG では各ブランチのコミットを読み取り専用スナップショットに固定しました。内容と Git のファイルモードが一致するファイルは実体を共有します。変更は各サンドボックスの書き込み層に残ります。

![ワークツリー 10 個とファイルを共有するスナップショット 10 個の構成](architecture.png)

## ブランチ 10 本の測定結果 {#results}

各ブランチに共通ファイル 285 MiB と固有ファイル 15 MiB を置きました。ワークツリーのファイルデータは合計 3,000 MiB でした。スナップショットは共通の 285 MiB と固有の 150 MiB を合わせて 435 MiB でした。

| 項目 | Docker + Git worktree | PODBAG |
| --- | ---: | ---: |
| メタデータを含む追加ディスク (MiB) | {{n:3001.71}} | {{n:442.20}} |
| 対象ファイルのメモリ・PSS (MiB) | {{n:3000.0}} | {{n:434.8}} |
| 初回の準備 (秒) | {{n:4.83}} | {{n:17.94}} |
| 同じブランチの再準備 (秒) | {{n:6.79}} | {{n:0.05}} |

追加ディスクは 85.3%、対象ファイルのメモリは 85.5% 減りました。メモリは追跡ファイルのマッピングだけを対象に PSS を合計しました。PSS は共有ページを利用するプロセスに按分します。

Linux ARM64 の仮想マシン (4 vCPU、6 GiB、ext4) にリポジトリとイメージを事前配置しました。Docker 29.5.2 と PODBAG 0.5.2 ベースの開発版で初回と再準備を各 1 回計測しました。再準備の前にワークツリーとサンドボックスを削除し、スナップショットキャッシュは保持しました。

![ディスク、ファイルメモリ、準備時間の比較](benchmark.png)

別の 8 MiB のモデル実験では、10 件の合計トークン数は両方式とも入力 903、出力 163 でした。

## ブランチを選び変更を取り出す {#workflow}

Desktop の Git sandboxes で Browse からリポジトリを選び、ブランチを検索します。端末ではリポジトリ内で `podbag tui` を起動し、W を押します。Desktop の画面はデモデータ、TUI と CLI の画面は Linux エンジンの実行例です。

![Desktop の一覧](desktop.png)

![Desktop のブランチ検索](desktop-branches.png)

![TUI のブランチ選択](tui.png)

CLI では現在のコミットから開始できます。編集後に出力したパッチを元のコミットで検査します。実験で出力した 20 件はすべて検査を通過しました。

```sh
podbag sandbox create --name agent-a --image python:3.13-alpine --repo . --ref HEAD
podbag sandbox exec agent-a -- sh -c 'echo sandbox > /workspace/sandbox-note.txt'
podbag sandbox stop agent-a
podbag sandbox patch agent-a > agent-a.patch
git apply --check agent-a.patch
```

![CLI の実行例](cli.png)

[測定データ (JSON)](measurements.json) · [実装のプルリクエスト](https://github.com/SteelCrab/podbag/pull/320)
