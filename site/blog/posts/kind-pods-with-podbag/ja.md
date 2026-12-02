---
title: "containerdなしのKind: Podbagで30個のPodを444 MiBで動かす"
date: 2026-12-02
author: steelcrab
categories: [engineering, benchmarks]
tags: [kind, kubernetes, k3s, cri, containerd]
summary: "Kindクラスタで、ノードのcontainerdの代わりにPodbagがPodを動かすようにしました。30個のPodがあるノードのメモリは、749 MiBではなく444 MiBでした。さらにKubernetesの適合性テスト、1,000個のPod、8時間の障害テストを行いました。"
image: card-ja.png
image_alt: "containerdなしのKind: Podbagで30個のPodを444 MiBで動かす"
draft: false
---

Kindのノードはコンテナです。その中では、containerdがPodを動かします。Podbagには独自のCRIサーバー`podbag cri serve`があります。CRIは、kubeletがPodを起動するときに使うインターフェースです。そこで一つの疑問を確かめました。PodbagがKindノードのPodを動かすと、どうなるでしょうか。

まずメモリを測りました。次に、その結果が信頼できるかを試しました。この選択肢は今、podbagのmainブランチで試験的な設定になっていて、次のリリースに入ります。

## ノードの中で変わること

- **containerdの場合**: kubeletはcontainerdを呼び出します。各Podには、shimプロセスとpauseプロセス、そしてアプリケーションができます。
- **Podbagの場合**: kubeletは`podbag cri serve`を呼び出します。各Podにはアプリケーションだけができます。一つの小さなプロセスが、ノードのすべてのコンテナを見守ります。

そのため、Pod 1個で増えるプロセスは、containerdのノードでは3個、Podbagでは1個です。

## Kindクラスタのメモリ

ノートPC上のLinux VM · Ubuntu 26.04 · ARM64 · CPU 4個 · 3.8 GiB · kind v0.33.0 · `kindest/node` v1.35.8 · podbag 0.4.1 · Pod: `sleep`を実行する`busybox:1.36`

どちらの列でも、KindのノードはPodbagが動かしました。変えたのはノード内のランタイムだけです。クラスタを作り、Podを10個ずつ追加しました。各値は、システムがクラスタのために持っているメモリで、3回の中央値です。

| クラスタ | ノード内がcontainerd | ノード内がPodbag |
|---|---:|---:|
| ノード1個、Podなし | {{n:492.8}} MiB | {{n:386.8}} MiB |
| ノード1個、Pod 30個 | {{n:748.7}} MiB | {{n:444.2}} MiB |
| ノード3個、Podなし | {{n:711.4}} MiB | {{n:526.9}} MiB |
| ノード3個、Pod 30個 | {{n:970.8}} MiB | {{n:584.6}} MiB |
| Podを1個追加するごと | {{n:8.5}} MiB | {{n:1.9}} MiB |
| ワーカーノードを1個追加するごと | {{n:109}} MiB | {{n:70}} MiB |

1個のノードにPodが30個あるとき、クラスタのメモリは{{n:304.5}} MiB少なくなりました。その大部分はPodによるもので、Pod 1個は{{n:8.5}} MiBではなく{{n:1.9}} MiBでした。

## 信頼できるか

小さな数値だけでは足りません。ランタイムは正しく動く必要があり、何時間も正しく動き続ける必要があります。そこで、AWSに4ノードのk3sクラスタを2つ作りました。一方はk3sのcontainerdでPodを動かしました。もう一方は`podbag cri serve`で動かしました。マシンとk3sのバージョンは同じです。

8 × m7i-flex.large · x86_64 · 2 vCPU · 8 GiB · Ubuntu 26.04.1 LTS · Linux 7.0.0-1018-aws · k3s v1.37.2+k3s1 · containerd 2.3.7-k3s1 · Podbag: 2026-12-01のmainブランチのビルド、すべて[18aeb37](https://github.com/SteelCrab/podbag/commit/18aeb37cfd7baf673e0ffea88fff52e0ffa0dcbf)に含まれます

### 適合性テストと実際のアプリケーション

- **Kubernetes適合性テスト**: Podbagは462件中461件に合格しました。失敗した1件はAPIサーバーを確認するテストで、containerdのクラスタでも失敗しました。
- **CRIの検証** (critest v1.37.0): 117件が合格し、失敗は0件でした。
- **実際のアプリケーション**: 13件中13件のチェックに合格しました。対象は、ウェブアプリの展開、Redis、Podを再起動してもデータが残るボリュームを使うPostgreSQL、ConfigMap、Secret、ServiceのDNS、20個のPodのJob、ログ、CronJob、port-forwardです。負荷をかけたままのローリングアップデートでは、532件のリクエストのうち失敗は0件でした。

### 300個のPod、次に{{n:1000}}個のPod

4つのノードで300個のPodを起動し、削除しました。次に、Jobが短いPodを{{n:1000}}個、25個ずつ実行しました。下の表の「ランタイム」は、1個のノード上のコンテナランタイムのプロセスを指します。PSSはプロセスが持つメモリで、共有ページは一度だけ数えます。

| 測定項目 | containerd | Podbag |
|---|---:|---:|
| 300個のPodが準備完了 | {{n:21}} s | {{n:15}} s |
| 300個のPodを削除 | {{n:15}} s | {{n:14}} s |
| {{n:1000}}個の短いPodが完了 | {{n:138}} s | {{n:105}} s |
| ノードごとのランタイムのプロセス数、Pod 0 → 75個 | 3–9 → 153–159 | 2 → 2 |
| ノードごとのランタイムのメモリ (PSS)、Pod 0 → 75個 | 135–149 → 575–596 MiB | {{n:6.8}}–{{n:9.7}} → {{n:6.8}}–{{n:9.7}} MiB |
| ノードごとのランタイムが開いたファイル数、Pod 0 → 75個 | 61–181 → {{n:3012}}–{{n:3126}} | 22–37 → 402–407 |

どちらのクラスタでも、{{n:1000}}個のPodがすべて成功しました。テストの後、Podbagは何も残しませんでした。cgroup、マウント、ネットワーク名前空間、開いたファイルは、テスト前と同じでした。

### 障害を起こしながら8時間

各クラスタは8時間、Serviceを通してHTTPリクエストに応え、PostgreSQLに行を書き込みました。5分ごとに、スクリプトが1個のノードに障害を起こしました。合計93回です。内訳は、ウェブサーバーのプロセスの強制終了 (23)、ランタイムの強制終了 (16)、kubeletの再起動 (16)、コンテナを見守るプロセスの強制終了 (16)、ノードをサーバーから30秒切り離す (15)、ノードの再起動 (7) です。

| 測定項目 | containerd | Podbag |
|---|---:|---:|
| 送ったリクエスト | {{n:133440}} | {{n:132857}} |
| 失敗したリクエスト | {{n:0.27}}% | {{n:0.26}}% |
| 失敗したデータベース書き込み | {{n:2831}}件中27件 | {{n:2832}}件中19件 |
| ノードごとのランタイムのメモリ (PSS) | 132–193 MiB | {{n:7}}–{{n:9.5}} MiB |
| ノードごとのランタイムが開いたファイル数 | 60–181 | 27–32 |

最後に、4つのノードはすべて準備完了で、すべてのPodが動いていました。応答があったデータベース書き込みは、すべてテーブルにありました。Podbagのメモリと開いたファイルは、8時間で増えませんでした。

## 使い方

この選択肢は試験的で、初期設定はcontainerdのままです。

```sh
podbag kube create --runtime podbag
kubectl get nodes -o wide      # CONTAINER-RUNTIMEにpodbag://と表示されます
```

- Podbag DesktopとTUIでは、ローカルクラスタを作るときに**Pod ランタイム**で**Podbag（試験的）**を選びます。
- macOSではPodbag VMが、Linuxではrootで動くPodbagエンジンが必要です。
- ノードは標準のKindノードイメージを使います。Podbagは各ノードに小さなファイルを4つマウントするので、ノードイメージはビルドしません。
- リセットしても、この選択は残ります。

[GitHubでの変更](https://github.com/SteelCrab/podbag/pull/252) · [Kind](https://kind.sigs.k8s.io/) · [k3s](https://k3s.io/) · [critest](https://github.com/kubernetes-sigs/cri-tools) · [Kubernetes適合性テスト](https://github.com/cncf/k8s-conformance)
