---
title: "Terraform のミラー3個で AWS プロバイダーを1個だけ保存する"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [aws, terraform, storage]
summary: "3プロジェクトの通常のミラーはディスクを 985.77 MiB 使用しました。個別のパスをハードリンクで結ぶと 328.64 MiB になりました。"
image: architecture.png
image_alt: "AWS 内のソウルと東京の VPC、および AWS 外の実行環境とプロバイダー用ボリューム。"
draft: false
---

PODBAG はコンテナイメージをファイル単位で管理します。複数のイメージに内容が同じファイルがあるとき、ストアはそのファイルを一度だけ保存できます。この仕組みを Terraform の運用にも活かせるのではないかと考えました。

ソウルと東京でデプロイ先が異なっても、実行環境のプラットフォームと AWS プロバイダーのバージョンが同じなら、使うバイナリは同じです。プロジェクトごとにミラーのパスを残し、同じファイルを参照させたらどうでしょうか。ディスクのコピーが一つになり、OS も RAM に読み込んだページを再利用できるはずです。そこで三つのプロジェクトで、ディスク使用量、ファイルの常駐ページ、Terraform プロセスのメモリを個別に測定しました。

## ファイルの配置

開発用ソウル、本番用ソウル、本番用東京を独立したルートとします。各ルートは VPC と受信・送信ルールのないアプリ用セキュリティグループを1個ずつ作ります。AWS の外では1種類の公式 Terraform イメージを使います。登録時にロックファイルでパッケージを検証し、ファイルのハッシュを計算して各ミラーにハードリンクを作ります。利用側はボリュームを読み取り専用でマウントします。

![AWS 内のソウルと東京の VPC、および AWS 外の実行環境とプロバイダー用ボリューム。](architecture.svg)

## ディスク、ファイルキャッシュ、プロセスメモリ

Apple M5 上で Docker と PODBAG にそれぞれ 5 vCPU、6 GiB の Linux ARM64 VM を割り当てました。Terraform 1.10.0 と AWS プロバイダー 5.0.0 を使用しました。対象ファイルのキャッシュだけを破棄して各ルートを順に初期化し、inode ごとに常駐ページを数えました。通常のコピーでは 328.56、657.12、985.69 MiB と増え、リンク方式では 328.56 MiB のままでした。

| Linux ミラー | ディスク · MiB | キャッシュ · MiB | plan 最大 RSS · MiB |
| --- | ---: | ---: | ---: |
| Docker | {{n:985.77}} | {{n:985.69}} | {{n:401.11}} |
| PODBAG | {{n:985.77}} | {{n:985.69}} | {{n:434.85}} |
| PODBAG · hard links | {{n:328.64}} | {{n:328.56}} | {{n:432.81}} |

RSS は各ルートのプロセスツリーで観測した最大値の中央値です。キャッシュと RSS は一部重複します。リンクを使っても plan は約 433 MiB を使用しました。個別のパスが不要なら共有ミラーでも1個にまとめられます。同じ種類のファイルシステムなら Docker でもハードリンクを利用できます。

macOS 版 Terraform の3個のミラーは 1,166.39 MiB、plan の最大 RSS の中央値は 399.97 MiB でした。コピー直後にファイルはすでにメモリにありました。AWS CLI は Terraform プロバイダーを使いません。インストール容量は 199.64 MiB、VPC 照会後の常駐ページは 31.94 MiB、照会時の最大 RSS の中央値は 127.48 MiB でした。

## AWS での作成と削除

各方式でルートごとに VPC とアプリ用セキュリティグループを作成し、削除しました。表は各ルート1回、合計3回の値です。Terraform は init、plan、apply、destroy を含みます。AWS CLI は直接の作成・削除コマンドを計測しました。確認用の照会とダウンロードは除外しました。

| 方式 | 作成 · 秒 | 削除 · 秒 | 合計 · 秒 |
| --- | ---: | ---: | ---: |
| AWS CLI | {{n:10.23}} | {{n:5.73}} | {{n:15.96}} |
| Terraform CLI | {{n:13.46}} | {{n:13.94}} | {{n:39.24}} |
| Docker | {{n:13.20}} | {{n:13.34}} | {{n:32.20}} |
| PODBAG | {{n:12.75}} | {{n:12.62}} | {{n:29.76}} |
| PODBAG · hard links | {{n:14.05}} | {{n:13.65}} | {{n:32.41}} |

15個の VPC と15個のアプリ用セキュリティグループをすべて削除しました。両リージョンで対象 VPC のルートテーブル、ネットワーク ACL、セキュリティグループ、ネットワークインターフェイスの残数はいずれも0でした。

## 実行方法

まずオフラインで検証します。チーム向けの例はルート別の S3 状態キー、ロック、KMS 暗号化、アカウント検証、短期のロール認証情報を使います。実測にはローカル状態を使ったため、S3 の処理時間は含みません。

```sh
cd dev/bench/terraform-aws
export TF_MIRROR_VOLUME=tf-aws-example
./prepare.sh "$TF_MIRROR_VOLUME"
podbag run --rm --network none -v "$PWD:/lab:ro" -v "$TF_MIRROR_VOLUME:/store:ro" \
  --entrypoint /bin/sh docker.io/hashicorp/terraform:1.10.0 /lab/tests/offline.sh
```

[実行例](https://github.com/SteelCrab/podbag/tree/224a143299256bd42378c750e1054140868bcdb3/dev/bench/terraform-aws) · [測定データ](https://github.com/SteelCrab/podbag/blob/224a143299256bd42378c750e1054140868bcdb3/dev/bench/terraform-aws/measurements.json) · [AWS セキュリティ指針](https://docs.aws.amazon.com/prescriptive-guidance/latest/terraform-aws-provider-best-practices/security.html) · [AWS 構成図アイコン](https://aws.amazon.com/architecture/icons/)
