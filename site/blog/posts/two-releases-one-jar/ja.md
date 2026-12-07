---
title: "2回のリリースで同じJARは何回保存されるのか"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [Spring PetClinic, Docker, Podman, Podbag]
summary: "Spring PetClinicの8つのサービスを2回デプロイしました。Docker、Podman、Podbagが同じJavaライブラリをどう保存するのか、1分42秒の動画でたどります。"
image: /images/petclinic-intro-ja.jpg
image_alt: "Spring PetClinicの比較動画を再生（英語音声・日本語字幕）"
---

顧客サービスと来院記録サービスは、どちらも `spring-core-6.2.1.jar` を読み込みます。2回目のリリース用にイメージを再ビルドすると、レイヤーは変わりましたが、ライブラリの中身は同じでした。ディスクに残るコピーはいくつでしょうか。

[![Spring PetClinicの比較動画を再生（英語音声・日本語字幕）](/images/petclinic-intro-ja.jpg)](/media/petclinic-intro-ja.mp4)

## ディスク使用量に差が出た理由

このLinux環境で両方のリリースを保存すると、Dockerは2,970 MiB、Podmanは1,783 MiB、composefsを使うPodbagは903 MiBを使用しました。Podbagは異なるレイヤーにある同一内容のファイルを一度だけ保存します。両サービスがJARの同じ箇所を読むときは、Linuxがメモリに保持したページも共有できます。

0:43からディスク使用量、0:58からコンテナ100個を動かしたときのエンジンプロセスのメモリ使用量を比較します。1:10からは、両サービスが同じJARを読む経路をたどります。

[ベンチマークの条件と結果を読む](https://github.com/SteelCrab/podbag/blob/931804aa3e911cce12b0328d7c26d29c7f854f84/docs/benchmarks-msa.md#results)
