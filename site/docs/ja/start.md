このガイドは Podbag 0.6.1 に対応しています。まずコンテナを一つ実行して、停止してみましょう。

## 操作方法を選ぶ {#choose}

| 操作方法 | 操作する場所 | できること |
|---|---|---|
| [デスクトップ (GUI)](/docs/gui/) | Podbag のウィンドウ | ボタンやフォームでコンテナを管理します。 |
| [コマンドライン (CLI)](/docs/cli/) | システムのターミナル | コマンドを実行し、作業を自動化します。 |
| [ターミナル UI (TUI)](/docs/tui/) | `podbag tui` | キーボードやマウスでコンテナを実行・管理します。 |

**イメージ**にはアプリの実行に必要なファイルが入っています。**コンテナ**はイメージから作る実行環境です。**ボリューム**のファイルはコンテナを削除しても残ります。**ネットワーク**を使うとコンテナ同士が通信できます。

## インストールする {#install}

- **Linux** では[インストールページ](/#install)から、ディストリビューションに合ったパッケージを取得します。Debian と Ubuntu は `.deb`、Fedora は `.rpm`、Arch Linux は `.pkg.tar.zst` です。Arch のパッケージは `sudo pacman -U <ファイル>` でインストールします。NixOS では、[NixOS](/docs/reference/#nixos) の説明に従ってリポジトリの flake を追加します。エンジンには Linux 5.12 以上と cgroup v2 が必要です。インストール後に `podbag check` で動作条件を確認します。
- **macOS** では Apple silicon のみに対応しています。DMG をダウンロードし、アプリを「アプリケーション」フォルダに移します。Intel Mac では [Podbag 0.6.0](https://github.com/SteelCrab/podbag/releases/tag/v0.6.0) の CLI または Desktop を使います。初回起動がブロックされたら、システム設定の「プライバシーとセキュリティ」で Podbag の「このまま開く」を選びます。コンテナは Linux 仮想マシンで動きます。
- **Windows** は実験的対応です。管理者の PowerShell で `wsl --install` を実行し、再起動します。CPU に合った MSI または実行ファイルを取得します。ファイルを `podbag.exe` に改名した場合は、そのフォルダで `.\podbag.exe --version` を実行します。

Linux と macOS で CLI のみを入れるには、次のコマンドを実行します。デスクトップアプリからは **設定 → ターミナルコマンド** で追加できます。

```sh
curl -fsSL https://podbag.dev/install.sh | sh
podbag --version
```

インストールスクリプトは Bash、Zsh、Fish の Tab 補完も設定します。Linux の Desktop パッケージと macOS の **設定 → ターミナルコマンド** でも設定されます。ほかのシェルでは `podbag completions --help` を実行します。

## 最初のコンテナを実行する {#first-container}

**GUI** では **コンテナ → コンテナを実行** を開きます。イメージに `nginx:alpine`、名前に `podbag-web` を指定します。ホストの `8080` をコンテナの `80` に割り当てます。起動後に詳細でポートを確認し、ブラウザーで [localhost:8080](http://localhost:8080/) を開きます。確認が終わったら停止して削除します。

**CLI** では次のコマンドを実行します。公開ポートはこのコンピューターからのみアクセスできます。

```sh
podbag run -d --name podbag-web -p 127.0.0.1:8080:80 nginx:alpine
podbag ps
curl -I http://localhost:8080/
podbag logs podbag-web
```

ページとログを確認してから、例のコンテナを停止して削除します。

```sh
podbag stop podbag-web
podbag rm podbag-web
```

**TUI** では `podbag tui` を開き、`R` で **コンテナを実行** を開きます。イメージに `nginx:alpine`、名前に `podbag-web` を入力します。**ポート** にホストのポート `8080` とコンテナのポート `80` を入力します。新しいコンテナはログの画面で開きます。`Esc` を押して `podbag-web` を選び、`Enter` で詳細を開きます。`x` で停止、`d` で削除します。`?` でキー一覧が表示されます。

## 同じリソースを表示する {#engine}

GUI と TUI の上部で選択中のエンジンを確認します。`podbag ps` は Podbag エンジンを参照します。アプリで Docker など別のエンジンに接続している場合、そのエンジンのリソースが表示されます。`podbag engine status` でアプリの接続先を確認します。`podbag info` では Podbag エンジンのバージョン、コンテナとイメージの数、ストレージを確認できます。

`docker` コマンドの接続先は `podbag system docker status` で確認します。[CLI ガイド](/docs/cli/#docker)に切り替えと復元方法があります。`podbag compose` は、この接続先を変えずに Podbag で Compose プロジェクトを実行します。Docker Compose プラグインがない場合は、Podbag に組み込まれた Compose コマンドを使います。

## 次に試すこと {#next}

- ホストのポートが使用中なら別の番号に変え、新しいアドレスを開きます。
- コンテナがすぐに終了する場合は、`podbag ps -a` で状態を、`podbag logs <名前>` で出力を確認します。
- [コンテナの基礎](/blog/container-basics/)では、普段のリソースと分かれた環境で練習できます。
