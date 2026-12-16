Podbag 0.6.1 の公開コマンドを作業別に説明します。表のコマンドの前に `podbag` を付けます。`<名前>` などは実際の値に置き換えます。引数とオプションの全一覧は、インストール済みのバージョンのヘルプで確認します。

```sh
podbag --help
podbag run --help
podbag engine list --help
podbag vm --help
```

## コンテナを実行・管理する {#containers}

| コマンド | 操作 |
|---|---|
| `run`, `create` | コンテナを実行するか、起動せずに作成します。 |
| `start`, `stop`, `restart` | コンテナを開始、停止、再起動します。`start -a` は出力に接続します。`stop -t` と `restart -t` は待機時間を指定します。 |
| `ps`, `inspect`, `logs` | 一覧、構成 JSON、出力を表示します。`ps -a` は停止済みも表示し、`ps -q` は ID だけを出力します。`logs -f` は新しい出力に追従します。 |
| `exec` | 実行中のコンテナでコマンドを実行します。`-it` で対話型シェルを開きます。`-u`、`-w`、`-e` でユーザー、作業ディレクトリ、環境変数を指定します。 |
| `stats`, `top` | CPU、メモリ、ネットワーク、ディスクの使用量やプロセスを表示します。`stats --no-stream` は一度だけ出力します。 |
| `pause`, `unpause`, `rename` | プロセスを一時停止または再開するか、コンテナの名前を変えます。 |
| `update` | CPU、メモリ、スワップ、プロセス制限、ブロック I/O の重み、再起動ポリシーを変更します。 |
| `kill`, `rm` | `kill -s <signal>` でシグナルを送り、`rm` でコンテナを削除します。`rm -v` は接続された匿名ボリュームも削除します。 |

`run` と `create` のオプションはイメージ名の前に置きます。

| 作業 | オプション |
|---|---|
| 名前と実行方法 | `--name`、`-d`、`-i`、`-t`、`--rm`、`--rootfs`。 |
| コマンドの環境 | `--entrypoint`、`-e`、`-w`、`-u`、`--hostname`。 |
| ファイル | `-v` でボリュームやホストパスをマウントします。`--tmpfs` でメモリ上のファイルシステムを使います。`--read-only` でルートファイルシステムを読み取り専用にします。 |
| リソースと権限 | `-m`、`--cpus`、`--pids-limit`、`--cap-add`、`--cap-drop`、`--security-opt`、`--privileged`、`--device`、`--device-cgroup-rule`、`--gpus`。デバイスと GPU には Linux の root 権限とドライバーが必要です。 |
| ネットワーク | `-p`、`--network`、`--network-alias`、`--ip`、`--ip6`、`--add-host`、`--dns`、`--dns-search`、`--dns-option`。 |
| 再起動とヘルスチェック | `--restart`、`--health-cmd`、`--health-interval`、`--health-timeout`、`--health-retries`、`--health-start-period`、`--health-start-interval`、`--no-healthcheck`。 |
| ログ | `--log-driver` で `json-file`、`syslog`、`journald` を選びます。`--log-opt` でドライバーの設定やタグを指定します。 |

```sh
podbag run --rm alpine echo hello
podbag run -d --name podbag-worker -m 128m --cpus 0.5 alpine sleep 300
podbag exec podbag-worker uname -a
podbag stats --no-stream podbag-worker
podbag stop podbag-worker
podbag rm podbag-worker
```

[再起動とヘルスチェック](/docs/reference/#how-containers-run) · [リソース制限とセキュリティ](/docs/reference/#limits-and-security)

## イメージ、レジストリ、ビルド {#images}

| コマンド | 操作 |
|---|---|
| `search`, `pull`, `images`, `rmi` | イメージを検索、取得し、ローカルのイメージを一覧表示または削除します。 |
| `login`, `logout`, `tag`, `push` | レジストリにログインまたはログアウトし、名前とタグを付けてアップロードします。パスワードは入力画面か `--password-stdin` で渡します。 |
| `save`, `load` | イメージとレイヤーを保存または復元します。`save -o` または `load -i` でファイルを指定します。 |
| `image import`, `image history` | ルートファイルシステムの tar を取り込むか、イメージの履歴を表示します。`history --no-trunc` は完全な ID とコマンドを表示します。 |
| `build` | Dockerfile からビルドします。`-t`、`-f`、`--build-arg`、`--target`、`--no-cache`、`--pull`、`--label`、`--network`、`--quiet` などを指定できます。 |
| `commit`, `diff`, `export` | コンテナの変更をイメージに保存するか、変更ファイルを表示します。`export -o` でファイルシステムを tar に保存します。マウントしたボリュームは別管理です。 |

Dockerfile があるディレクトリで実行します。ローカルや OCI への出力、複数プラットフォーム、シークレット、SSH 転送、外部キャッシュは Linux の `build --buildkit` のオプションを確認します。

```sh
podbag build -t my-app:1 .
podbag save -o my-app.tar my-app:1
podbag load -i my-app.tar
podbag image history my-app:1
```

[ビルドと BuildKit](/docs/reference/#builds) · [レジストリ](/docs/reference/#registries)

## ボリュームとネットワーク {#storage}

- `volume create`、`volume ls`、`volume inspect`、`volume rm` で作成、一覧表示、詳細確認、削除を行います。NFS または設定済みのドライバーには `create --driver` と `--opt` を使います。
- `network create`、`network ls`、`network inspect`、`network rm` でブリッジを管理します。`--subnet`、`--ipv6`、`--subnet6`、`--label` で設定します。
- `network connect` と `network disconnect` で追加ブリッジに接続または切断します。必要ならエイリアスや固定 IP を指定します。作成時に複数接続するには `run --network` を繰り返します。
- `-v podbag-data:/data` で名前付きボリューム、`-v ./src:/work:ro` で読み取り専用のホストディレクトリをマウントします。`-p 127.0.0.1:8080:80/tcp` でこのコンピューターだけに TCP ポートを公開します。UDP では `/udp` を使います。

[ボリュームドライバー](/docs/reference/#volumes) · [ネットワークと DNS](/docs/reference/#networks)

## Docker CLI、Compose、buildx {#docker}

Linux と macOS では、`compose` が Podbag のソケットに対して Compose プロジェクトを実行します。`docker` のコンテキストは変わりません。`docker compose version` が動く場合は、Docker Compose プラグインを使います。それ以外の場合は、組み込みのコマンド `version`、`config`、`build`、`up`、`down`、`ps`、`logs`、`exec`、`run` を使います。これらは必要に応じて Linux のサービスまたは macOS の VM を起動します。Docker が入っていても組み込みのコマンドを使うには、`PODBAG_COMPOSE_PROVIDER=native` を設定します。一つのプロジェクトでは、最後まで同じプロバイダーを使います。

```sh
# Compose コマンドは compose.yaml のあるプロジェクトで実行します。
export PODBAG_COMPOSE_PROVIDER=native
podbag compose config --services
podbag compose up -d --build
podbag compose ps
podbag compose logs
podbag compose down
```

`up -d --build` は、先に各サービスの Dockerfile からビルドします。オーバーライドファイルには `-f`、変数には `--env-file`、任意のサービスには `--profile` を使います。出力に接続する `up` などで Docker プラグインを必須にするには、`PODBAG_COMPOSE_PROVIDER=docker` を設定します。Linux でプラグインを使う場合は、別のターミナルで `podbag system service --timeout 0` を実行するか、その systemd ソケットを有効にします。macOS では Podbag VM がソケットを提供します。

`system service` は Unix ソケットで Docker Engine API を提供します。`--socket` でパスを設定します。既定の Linux サービスは、エンジンの処理がない状態が 60 秒続くとスリープし、次のコマンドで再び起動します。変更するには `PODBAG_ENGINE_IDLE` を秒単位で設定します（`0` でスリープしません）。`--timeout` を明示すると、開いている接続がない時間を数えます。`--print-units` で systemd のソケット起動用ユニットを出力します。Linux では `--buildkit` で BuildKit を有効にします。`system dial-stdio` は標準入出力をソケットに接続します。

```sh
podbag system docker status
podbag system docker use
docker ps
podbag system docker restore
```

`system docker use` は `docker` のコンテキストを Podbag に切り替えます。`restore` で元に戻します。`DOCKER_HOST` が設定されたシェルではそのアドレスが優先されます。一度だけ接続先を変えるには `docker --host <socket>` を使います。

ファイルのコピーには `docker cp` を使います。アーカイブ、Compose、Docker CLI ビルド、buildx は API の対応範囲とドライバー要件を確認します。[Docker 互換性](/docs/reference/#docker-api) · [Compose の詳細](/docs/reference/#docker-compose) · [buildx の設定](/docs/reference/#buildx)

## エンジン切り替えと移行 {#engines}

| コマンド | 操作 |
|---|---|
| `engine choices`, `engine local`, `engine status`, `engine use` | エンジン候補とローカル接続先を一覧表示します。GUI と TUI が共有するエンジンを確認または変更します。 |
| `engine list`, `engine inspect`, `engine events` | 一覧、詳細、イベントを JSON で読み取ります。`--target docker` などで一度だけ接続先を指定します。 |
| `engine action`, `engine rename`, `engine remove`, `engine prune` | コンテナの開始、停止、再起動、一時停止、再開、名前変更を行います。リソースを削除できます。一括整理には `--force` が必要です。 |
| `engine create-volume`, `engine exec`, `engine logs`, `engine stats`, `engine top` | ボリュームを作成し、コンテナでコマンドを実行します。ログ、使用量、プロセスを参照します。 |
| `engine pull`, `engine search` | 選んだエンジンで取得または検索します。`pull --registry` で短い名前をレジストリプリセットで補完します。 |
| `import list`, `import images` | ソースエンジンのタグ付きイメージを表示し、選んだタグをコピーします。 |
| `migrate` | `--from` と `--to` でコピー元と先のエンジンを指定します。イメージ、ボリューム、停止したコンテナをコピーします。 |

```sh
podbag engine --target docker list container
podbag migrate --from docker --to podbag image alpine:latest
```

## コーディング作業用サンドボックス {#sandbox}

`sandbox` は、専用の書き込み可能なワークスペースを持つコンテナでコマンドを実行します。ワークスペースは、ディレクトリのコピーか、ローカル Git リポジトリのコミットです。作業ごとにサンドボックスを一つ作ります。`--network` を付けない限り、サンドボックスにはネットワークがありません。すべてのケーパビリティを外します。既定の制限は CPU 1 個、メモリ 1 GiB、プロセス 256 個です。

| コマンド | 操作 |
|---|---|
| `sandbox create` | `--workspace` でディレクトリを新しいサンドボックスの `/workspace` にコピーします。または、`--repo` と `--ref`（既定は `HEAD`）でコミットから開始します。`--name` と `--image` を指定します。制限は `--cpus`、`--memory`、`--pids-limit` で変えます。 |
| `sandbox branches`, `sandbox list` | リポジトリの現在のブランチとローカルブランチを一覧表示するか、サンドボックスと固定されたリビジョンを一覧表示します。スクリプトには `--json` を付けます。 |
| `sandbox exec` | ワークスペースでコマンドを実行します。Podbag はその終了コードを返します。標準入力を渡すには `--interactive` を使います。 |
| `sandbox stop`, `sandbox start` | ファイルを残したままサンドボックスを停止するか、再び開始します。 |
| `sandbox patch` | Git サンドボックスの追加、変更、削除を Git パッチとして標準出力に書き出します。 |
| `sandbox export`, `sandbox rm` | ワークスペースを tar アーカイブとして標準出力に書き出すか、サンドボックスを削除します。元のディレクトリやリポジトリは変わりません。 |
| `sandbox mcp` | サンドボックスのツールを stdio の MCP でコーディングエージェントに提供します。一つのワークスペースには `--sandbox <名前>`、エージェントにリポジトリでワークスペースを作らせるには `--repo <パス>` を使います。`--check` で先に対象を検証します。 |

```sh
podbag sandbox create --name agent-tests --image node:22 --workspace .
podbag sandbox exec agent-tests -- npm test
podbag sandbox stop agent-tests
podbag sandbox export agent-tests > agent-tests.tar
podbag sandbox rm agent-tests
```

チェックアウトを切り替えずにブランチで作業するには、リポジトリから開始します。

```sh
podbag sandbox branches --repo .
podbag sandbox create --name agent-git --image node:22 --repo . --ref main
podbag sandbox exec agent-git -- npm test
podbag sandbox patch agent-git > agent-git.patch
podbag sandbox rm agent-git
git apply --check agent-git.patch
```

同じコミットから作ったサンドボックスは、同じファイルを一度だけ保存します。エンジンには Git が必要です。macOS では Podbag VM が Git を提供します。ディレクトリのコピーには隠しファイルも含まれるため、秘密の情報はディレクトリの外に置きます。[サンドボックスの詳細](/docs/reference/#coding-task-sandboxes) · [Git サンドボックスと MCP](/docs/reference/#sandboxes-from-git-commits)

## Swarm {#swarm}

| コマンド | 操作 |
|---|---|
| `swarm init`, `swarm join`, `swarm join-token`, `swarm leave` | マネージャーを作成するか、Docker Engine または Podbag のマネージャーに参加します。ワーカーまたはマネージャーのトークンを表示するか、Swarm から抜けます。マネージャーには `leave --force` が必要です。 |
| `swarm unlock`, `swarm unlock-key`, `swarm ca`, `swarm update` | 再起動したマネージャーのロックを解除します。鍵と CA を表示またはローテーションするか、クラスターの設定を更新します。 |
| `service`, `node`, `stack`, `secret`, `config` | サービスとそのタスク、ノード、スタック、シークレット、コンフィグを管理します。オプションは `--help` を付けて確認します。 |
| `swarm worker-add` | 信頼できる SSH 鍵とホスト鍵で Linux ワーカーを登録します。 |

```sh
podbag swarm init
podbag service create --name web --replicas 1 nginx:alpine
podbag service scale web=3
podbag service ls
podbag swarm leave --force
```

ホストをまたぐサービスネットワークとイングレスルーティングメッシュには、root で動く Linux ノードが必要です。[Swarm モード](/docs/reference/#swarm-mode)

## Kubernetes、Terraform、Training、設定 {#tools}

| コマンド | 操作 |
|---|---|
| `kube status`, `kube create`, `kube reset`, `kube delete` | Desktop と TUI も使うローカルの Kind クラスターを管理します。`create --nodes` でノード数を指定します。`create --runtime podbag` では Podbag が Pod を実行します（試験的）。リセットと削除はクラスターのワークロードとデータを消します。 |
| `kube contexts`, `kube counts`, `kube list`, `kube inspect`, `kube migrate` | `kubectl` でコンテキストとリソースを確認します。単独の Pod、Service、Deployment、ファイルシステムの PVC をコピーします。対応コマンドで `--context`、`--namespace`、`-A` を指定できます。 |
| `terraform init`, `terraform validate`, `terraform plan` | 現在のディレクトリ、または `--project` で指定したディレクトリで Terraform を実行します。`--aws-version`（既定は `5.0.0`）で、共有の読み取り専用ローカルミラーにある AWS プロバイダーのバージョンを選びます。プロジェクトの通常のプロバイダーインストールを使うには `--aws-version ''` を指定します。 |
| `cri serve` | Linux で root として kubelet 用の CRI Unix ソケットを提供します。ソケット、CNI の設定と実行ファイルのパス、cgroup ドライバー、RuntimeClass ハンドラーを指定できます。 |
| `lab list`, `lab install`, `lab start`, `lab remove` | Training の一覧を同期し、モジュールを導入し、別環境で開始するか進捗ごと削除します。対応課題では `start --tui` で TUI を開きます。 |
| `tutorial install`, `tutorial status`, `tutorial run`, `tutorial session`, `tutorial remove` | ボリュームと HTTP のチュートリアルを導入、確認、実行、自動化、削除します。`run --input` は JSON ファイルまたは標準入力を読みます。`session` は行ごとの JSON 操作を受け付けます。 |
| `settings show`, `settings language`, `settings theme`, `settings sidebar` | ダッシュボードの設定を表示し、言語、テーマ、TUI のサイドバーを変更します。 |
| `settings startup status`, `settings startup enable`, `settings startup disable` | ログイン時に Desktop を起動する設定を確認または変更します。 |
| `settings registry list`, `settings registry show`, `settings registry host` | レジストリのプリセットとアカウントを一覧表示するか、変更可能なプリセットのホストを設定します。 |
| `tui` | ターミナルのダッシュボードを開きます。`--engine`、`--settings`、`--no-mouse` を指定できます。 |

[ローカルクラスター](/docs/reference/#local-development-cluster) · [Kubernetes](/docs/reference/#kubernetes) · [Terraform](/docs/reference/#terraform-projects) · [TUI のショートカット](/docs/tui/#keys)

## 診断、ストレージ、更新、仮想マシン {#system}

| コマンド | 操作 |
|---|---|
| `info` | エンジンのバージョン、状態別のコンテナ数、イメージ数、ストレージ、システムリソースを表示します。`info --json` は Docker 互換のレポートを出力します。 |
| `check`, `check-image` | ホストの動作条件やイメージ内プログラムの CPU と C ライブラリの互換性を確認します。Linux で `check --apparmor-profile` を使うとプロファイルが出力されます。 |
| `completions` | `bash`、`zsh`、`fish`、`powershell` などのシェル用の Tab 補完ルールを出力します。 |
| `system df`, `system prune`, `system verify` | ディスク使用量を表示し、未使用イメージを削除し、保存ファイルのハッシュを検査します。`verify --fix` は破損ファイルを使う未使用イメージを削除します。その後、再取得または再読み込みします。 |
| `system compression`, `system compress`, `system decompress` | 自動圧縮の読み取りと変更、圧縮と事前展開を行います。`compression --after` で未使用期間を指定します。 |
| `system config show`, `system config check`, `system config apply` | `config.toml` を JSON で表示し、標準入力から設定を検証するか、検証済みの編集を保存します。 |
| `system registry-proxy`, `system network-settings` | レジストリプロキシ、既定ブリッジ、組み込み DNS を確認または変更します。 |
| `upgrade` | CLI と、インストール済みの Podbag Desktop を同じリリースから更新します。更新が必要な部分だけをダウンロードします。`--check` で新しいバージョンを確認し、スクリプトには `--json` を付けます。`--version` でバージョンを選びます。 |
| `vm start`, `vm stop`, `vm restart`, `vm status` | macOS と Windows の Linux 環境を操作します。`status --json` は JSON で出力します。Windows では、Podbag の WSL ディストリビューションが 60 秒間使われないとスリープし、次のエンジンコマンドで起動します。 |
| `vm logs`, `vm resources`, `vm set` (macOS) | コンソールログを見たり、CPU、メモリ、待機時の終了、共有パスを確認・設定したりします。 |
| `vm sync list`, `vm sync add`, `vm sync now`, `vm sync remove` (macOS) | 同期フォルダーを一覧表示、追加、即時同期、削除します。 |
| `vm storage`, `vm storage grow`, `vm storage move` (macOS) | 仮想ディスクを確認、拡張、移動します。 |
| `vm rm` (Windows) | Podbag の WSL ディストリビューションとそのデータを削除します。 |

[ストレージと圧縮](/docs/reference/#images) · [macOS VM](/docs/reference/#macos) · [Windows WSL](/docs/reference/#windows-experimental) · [更新](/docs/reference/#update-podbag)
