Podbag 0.5.0 のエンジン設定と互換性をまとめます。API の全項目と追加の使用例は[英語の完全版](https://podbag.dev/docs/reference/)で確認できます。

## コマンドを探す {#commands}

[CLI ガイド](/docs/cli/)に公開コマンドと主なオプションがあります。詳細はインストールしたバージョンの `podbag <command> --help` を参照します。VM の操作は `podbag vm --help` に表示されます。

## コーディング作業用サンドボックス {#coding-task-sandboxes}

`podbag sandbox create --name <name> --image <image> --workspace <dir>` は、ディレクトリを新しいコンテナの `/workspace` にコピーします。作業ごとにサンドボックスを一つ作ります。`podbag sandbox exec <name> -- <command>` はそこでコマンドを実行し、その終了コードを返します。`--network` を付けない限り、サンドボックスにはネットワークがありません。既定ではすべてのケーパビリティを外し、CPU 1 個、メモリ 1 GiB、プロセス 256 個を割り当てます。コピーには隠しファイルも含まれるため、秘密の情報はディレクトリの外に置きます。`sandbox stop` はファイルを残します。`sandbox export` はファイルを tar アーカイブとして書き出します。`sandbox rm` はサンドボックスを削除します。元のディレクトリは変わりません。

## コンテナの実行方式 {#how-containers-run}

最初のコンテナを実行すると、ユーザーごとの keeper がログと終了処理を管理します。最後のコンテナが停止してから、標準では 10 秒後に keeper も終了します。Linux の名前空間でコンテナを隔離します。root 権限なしではユーザー名前空間も使います。

`--restart` は `no`、`always`、`unless-stopped`、`on-failure[:回数]` を指定できます。ヘルスチェックは `--health-cmd` と実行間隔、制限時間、再試行で設定します。`--no-healthcheck` でイメージ既定のチェックも無効になります。再起動ポリシーとヘルスチェックは別の機能です。

`podbag logs` にローカルログが残ります。`--log-driver=syslog` または `--log-driver=journald` は新しいログも転送します。転送先はエンジンのホストや VM から到達できる必要があります。

## イメージの保存と圧縮 {#images}

内容が同じファイルは複数イメージで共有します。対応する root Linux では EROFS と composefs でファイルを表示し、ほかの環境ではハードリンクツリーを使います。`podbag system verify` でファイルのハッシュを検査します。

自動圧縮は初期状態で無効です。`podbag system compression idle --after 7d` で有効にします。コンテナが参照するイメージは除外します。`system compress` で圧縮し、`system decompress <image>` で事前に展開できます。圧縮イメージから最初にコンテナを作るときは展開時間が加わります。

## レジストリ {#registries}

`podbag login <host>` と `logout` は Docker CLI と認証情報を共有します。パスワードやトークンは `--password-stdin` でも渡せます。`pull` で取得し、アップロード時はレジストリを含む名前を `tag` で付けて `push` します。

### レジストリプロキシ {#registry-proxies}

Linux と macOS でローカル Podbag を選び、設定のレジストリプロキシを開きます。エンジン環境を使う、直接接続する、HTTP(S) プロキシを指定する設定があります。URL に認証情報は含めません。macOS では VM からプロキシに接続できる必要があります。コンテナ内のアプリと BuildKit のプロキシは個別に設定します。

## イメージのビルド {#builds}

`podbag build -t app:1 .` は現在のディレクトリの Dockerfile を使います。`.dockerignore` で入力ファイルを除外します。`--target` でステージを選び、`--no-cache` でキャッシュを使わずにビルドします。Linux の `--buildkit` は複数プラットフォーム、OCI やローカルへの出力、シークレット、SSH 転送、外部キャッシュに対応します。`commit` はコンテナの変更をイメージに保存し、`export` はファイルを tar に保存します。

## 診断 {#checks}

`podbag info` は、エンジンのバージョン、状態別のコンテナ数、イメージ数、ストレージ、システムリソースを表示します。`podbag info --json` は同じ内容を Docker API の `GET /info` と同じ形式で出力します。`podbag check` はホストがコンテナを実行できるか確認します。`podbag check-image <image>` は CPU や C ライブラリが合わないプログラムを調べます。壊れたファイルを使う未使用イメージは `system verify --fix` で削除し、取得または読み込みをやり直します。

## ボリュームとドライバー {#volumes}

`-v name:/dir` は名前付き、`-v /dir` は匿名ボリューム、`-v ./src:/dir:ro` は読み取り専用フォルダーを接続します。`--tmpfs` はメモリ上の領域を使います。空のローカルボリュームへの初回コピーは `nocopy` で無効にできます。停止済みのコンテナでも参照があれば削除できません。

カーネルが NFS クライアントに対応する root Linux では、`volume create --opt type=nfs` で NFS を使えます。信頼できる Docker v1 ボリュームドライバーを Unix ソケットで登録し、`volume create --driver` で選ぶこともできます。

## リソース制限とセキュリティ {#limits-and-security}

`--memory`、`--cpus`、`--pids-limit` は Linux cgroup で制限します。root 権限なしでは systemd ユーザーセッションの委譲が必要です。`--read-only`、`--cap-drop`、`--security-opt no-new-privileges` で権限を制限できます。`--privileged` は隔離を緩めるため、必要なコンテナにだけ使います。デバイスと GPU には Linux の root 権限と対応ドライバーが必要です。`--device-cgroup-rule 'c 189:* rmw'` は種類と番号でデバイスを許可します。たとえば後から接続する USB デバイスに使います。root で動く Linux エンジンが必要です。

## 実行中のコンテナの確認と変更 {#watch-and-change-containers}

`stats` で CPU、メモリ、ネットワーク、ディスクを調べ、`top` でプロセスを表示します。`pause` と `unpause` で一時停止と再開を行います。`rename` で名前を変更し、`update` で対応する制限や再起動ポリシーを変更します。

## ネットワーク {#networks}

既定ブリッジ、`host`、`none`、名前付きブリッジを選べます。同じブリッジでは名前とエイリアスで通信できます。`-p` で TCP または UDP を公開します。自分のコンピューターだけに公開するにはホスト IP を `127.0.0.1` にします。`--add-host`、`--dns`、`--dns-search` で名前解決を設定します。`host-gateway` はホスト側のゲートウェイです。

### デスクトップのネットワーク設定 {#desktop-network-settings}

ローカル Podbag の **設定 → ネットワーク** で既定の IPv4・IPv6 サブネットと組み込み DNS を設定します。サブネット設定は既定ブリッジの初回作成時に適用されます。DNS フィルターは A または AAAA の問い合わせを絞り込みます。変更は対象コンテナの次回起動から反映され、明示した DNS サーバーは組み込み DNS を経由しません。

## Docker Engine API と Compose {#docker-api}

`podbag system service` が Unix ソケットで API 1.47 を提供します。1.24 以降のクライアントをサポートします。接続がない場合、標準ではサービスだけが 60 秒で終了します。`--timeout 0` で無効にできます。`system docker use` で Docker コンテキストを切り替え、`system docker restore` で戻します。`DOCKER_HOST` が優先します。Windows の Docker CLI からは WSL エンジンのソケットに接続できません。

Linux と macOS では、`podbag compose` が Docker コンテキストを変えずに Podbag のソケットに対して Docker Compose を実行します。先に Docker CLI と Compose プラグインを入れます。`up`、`down`、`ps`、`logs`、`exec`、`run`、`build` が使え、プロジェクトのネットワーク、ボリューム、ヘルスチェック、再起動ポリシーも動きます。ファイルのコピーは `docker cp` を使います。Docker プラグイン、ホスト PID モード、ポート範囲には制限があります。デプロイの前に、実際の Compose ファイルが使う機能を確認します。

### buildx {#buildx}

`docker-container` ドライバーで BuildKit を実行します。`--load` で結果をローカルエンジンに読み込みます。Linux で管理された BuildKit を使う場合は `podbag system service --buildkit` を起動します。出力、キャッシュ、プラットフォームはビルダーによって異なります。

## GUI と TUI のエンジン {#tui-and-gui}

両方とも Docker API のクライアントです。Podbag、Docker、Podman、Kiri、Docker コンテキスト、カスタムソケットを選べます。操作前に接続先を確認します。[GUI ガイド](/docs/gui/) · [TUI ガイド](/docs/tui/)

### エンジン間と Kubernetes 間の移行 {#migrate-between-engines-or-kubernetes-clusters}

エンジン間ではタグ付きイメージ、ローカルボリューム、停止済みコンテナをコピーします。コピー先の同名リソースを確認します。クラスター間でサポートするのは単独の Pod、Service、Deployment、ファイルシステム PVC です。OpenShift Route はコピー先で再作成します。

### ローカル開発クラスター {#local-development-cluster}

Desktop のパッケージには Kind が含まれます。ホストに `kubectl` を入れ、macOS では Docker CLI も入れます。Desktop では **Kubernetes** を開き、**クラスターを追加** を選びます。TUI では `F6` を押します。CLI では `podbag kube create` を実行します。Kubernetes のバージョンとノード数を選びます。API はループバックで待ち受け、Podbag が専用の kubeconfig を管理します。macOS では Podbag VM が既定のエンジンです。**Pod ランタイム** の既定は containerd です。**Podbag（試験的）** は `podbag cri serve` で Pod を実行します。macOS では Podbag VM、Linux では root で動く Podbag エンジンが必要です。作成のたびに約 560 MB のシステムイメージをダウンロードします。リセットや削除でクラスターのデータが消えます。

### イメージのセキュリティ分析 {#image-security-analysis}

Trivy を入れて **セキュリティ → イメージをスキャン** を開きます。選んだイメージの一時アーカイブをローカルの Trivy に渡します。初回とデータベース更新時はネット接続が必要です。終了時に一時ファイルを削除します。

### デスクトップ拡張機能 {#desktop-extensions}

UTF-8 の JSON マニフェストをインストールします。バージョン 1 は `apiVersion`、`id`、`name`、`version`、`description`、`content` を使います。見出し、文章、一覧、コードを表示できます。リソース件数を表示する `engineSummary` には別の許可が必要です。

### ローカルモデル {#local-models}

Ollama を入れてモデルページでランナーを開始します。モデルを取得してフォームに入力します。ランナーはループバックで動きます。アンロードでメモリを解放し、停止すると実行中の処理も終了します。

## Swarm モード {#swarm-mode}

`podbag swarm init` でマネージャーを作成します。`podbag service create` と `podbag service scale` はレプリカをコンテナとして実行します。Podbag と Docker Engine のノードは、同じ Swarm にマネージャーまたはワーカーとして参加できます。ワーカーが止まると、そのタスクはほかのノードで開始します。残りは `podbag node`、`podbag stack`、`podbag secret`、`podbag config` で管理します。ホストをまたぐサービスネットワークとイングレスルーティングメッシュには、root で動く Linux ノードが必要です。`podbag swarm worker-add` で SSH を使って Linux ワーカーを登録することもできます。

## Kubernetes ノードランタイム {#kubernetes}

root Linux で `podbag cri serve` を起動し、kubelet を CRI Unix ソケットに接続します。CNI が Pod ネットワークを構成します。Pod やコンテナのライフサイクル、`kubectl logs`、`exec`、`attach -it`、ヘルスチェック、統計に対応します。`hostUsers: false` の Pod は、Linux 6.15 以降で専用のユーザー名前空間を使います。seccomp、AppArmor、SELinux のプロファイル、`Bidirectional` マウント、イメージボリューム、runc や crun などの RuntimeClass ハンドラー、CRIU のチェックポイントも動きます。一部の Pod のチェックポイントと OCI チェックポイントイメージには対応していません。

## macOS の Linux VM {#macos}

Apple silicon は `linux/arm64`、Intel は `linux/amd64` のイメージを使います。`podbag vm start`、`stop`、`restart`、`status` で操作します。`vm set` で CPU、メモリ、待機時間、共有フォルダーを設定します。`vm storage` でディスクを確認し、`grow` と `move` で拡張または移動します。最後のコンテナが終わって 60 秒後に VM の電源が切れます。そのとき Podbag Desktop と TUI には **スリープモード** と表示され、次のコンテナコマンドで VM がまた起動します。Docker Desktop のようにイベントを監視するだけのアプリでは、VM は起動したままになりません。

### 同期フォルダー {#synchronized-shares}

VM と共有済みのフォルダーの下にプロジェクトを置きます。設定または `podbag vm sync add` で追加し、`podbag-sync-<name>` ボリュームで使います。両側で異なる変更をすると競合になります。置換や削除された通常ファイルは、宛先の `.podbag-sync-recovery/` に残ります。

## Windows の WSL 2 {#windows-experimental}

実験的対応です。Podbag は専用 WSL 2 ディストリビューション内で Linux エンジンを実行します。Windows のパスを WSL のパスに変換します。イメージとボリュームはディストリビューションに保存します。CPU とメモリは `.wslconfig` で WSL 全体に設定します。`podbag vm rm` でディストリビューションとデータが消えます。

## 更新 {#update-podbag}

`podbag upgrade --check` で新しいリリースを確認し、`podbag upgrade` でチェックサムを検証して更新します。リリースパッケージを使った Desktop は設定から更新できます。macOS で実行中の VM は次回起動から新しいエンジンを使います。

## Linux の動作条件 {#requirements-on-linux}

Linux 5.12 以上と cgroup v2 が必要です。root の composefs には Linux 6.5 以上と EROFS が必要です。一般ユーザーでは `uidmap` の `newuidmap` と `newgidmap`、従属 UID と GID の範囲を確認します。root 権限なしのブリッジには `passt` の `pasta` が必要です。

## AppArmor {#apparmor}

Ubuntu 24.04 以降では AppArmor が一般ユーザーの名前空間作成を制限することがあります。`podbag check --apparmor-profile` で実行ファイルに対応するプロファイルを生成します。公式インストールスクリプトは必要な環境に適用します。実行ファイルのパスが変わったら、プロファイルを確認します。
