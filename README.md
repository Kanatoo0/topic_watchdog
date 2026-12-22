# topic_watchdog

## 概要

`topic_watchdog` は、ROS 2のトピック通信が正常に行われているかを監視するパッケージです。

指定したトピックからハートビートメッセージを受信し、一定時間メッセージが届かなくなった場合にタイムアウトを検出します。

通信状態を別のトピックに配信することで、他のROS 2ノードから通信状態を確認できます。

## 主な機能

本パッケージでは、以下の4つの状態を管理します。

| 状態 | 説明 |
|---|---|
| WAITING | ハートビートをまだ受信していない状態 |
| OK | ハートビートを正常に受信している状態 |
| TIMEOUT | 設定した時間以上ハートビートを受信していない状態 |
| OK（復帰） | TIMEOUT後に再び受信を確認した状態 |

状態に変化があった場合のみ、ステータスメッセージを配信します。

## 動作環境

- Ubuntu 24.04 LTS
- ROS 2 Jazzy
- Python 3
- rclpy
- std_msgs

## パッケージの構成

```text
topic_watchdog/
├── .github/
│   └── workflows/
│       └── ros2.yml
├── resource/
│   └── topic_watchdog
├── test/
│   ├── test_copyright.py
│   ├── test_flake8.py
│   ├── test_pep257.py
│   └── test_watchdog.py
├── topic_watchdog/
│   ├── __init__.py
│   └── watchdog_node.py
├── LICENSE
├── package.xml
├── setup.cfg
├── setup.py
└── README.md
```

## インストール・ビルド方法

ROS 2 Jazzyがインストールされている環境で実行します。

### 1. ワークスペースの作成

```bash
mkdir -p ~/ros2_watchdog_ws/src
cd ~/ros2_watchdog_ws/src
```

### 2. リポジトリの取得

```bash
git clone https://github.com/Kanatoo0/topic_watchdog.git
```

### 3. ビルド

```bash
cd ~/ros2_watchdog_ws
source /opt/ros/jazzy/setup.bash
colcon build --packages-select topic_watchdog
```

### 4. 環境設定

```bash
source install/setup.bash
```

## 実行方法

### 1. watchdogノードの起動

```bash
ros2 run topic_watchdog topic_watchdog_node
```

起動すると、監視対象のトピックとタイムアウト時間が表示されます。

```text
Monitoring /heartbeat (timeout: 3.0 sec)
Status: WAITING
```

### 2. ハートビートの送信

別のターミナルを開き、以下を実行します。

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_watchdog_ws/install/setup.bash

ros2 topic pub -r 1 /heartbeat std_msgs/msg/Empty "{}"
```

1秒間隔でハートビートが送信されます。

watchdogノード側で `OK` と表示されれば正常です。

### 3. タイムアウトの確認

ハートビート送信側で `Ctrl + C` を押して送信を停止します。

約3秒後に `TIMEOUT` が表示されます。

再びハートビートを送信すると `OK` に復帰します。

## ノード情報

### topic_watchdog_node

ROS 2のトピックを監視し、通信状態を判定するノードです。

| 項目 | 内容 |
|---|---|
| ノード名 | topic_watchdog_node |
| 実行ファイル名 | topic_watchdog_node |
| 機能 | ハートビートの受信監視とタイムアウト検出 |

## トピック情報

### Subscribe

| トピック名 | メッセージ型 | 説明 |
|---|---|---|
| /heartbeat | std_msgs/msg/Empty | 監視対象のハートビート |

### Publish

| トピック名 | メッセージ型 | 説明 |
|---|---|---|
| /watchdog/status | std_msgs/msg/String | 通信状態を配信 |

## パラメータ

| パラメータ名 | 初期値 | 説明 |
|---|---|---|
| heartbeat_topic | /heartbeat | 監視対象のトピック名 |
| status_topic | /watchdog/status | 状態を配信するトピック名 |
| timeout_sec | 3.0 | タイムアウトと判定する時間（秒） |
| check_rate | 2.0 | 状態を確認する頻度（Hz） |

パラメータを変更して起動する場合は、以下のように実行します。

```bash
ros2 run topic_watchdog topic_watchdog_node --ros-args -p timeout_sec:=5.0
```

この例では、タイムアウト時間を5秒に変更できます。

## テスト方法

以下のコマンドでパッケージのビルドとテストを実行できます。

```bash
cd ~/ros2_watchdog_ws

colcon build --packages-select topic_watchdog
source install/setup.bash

colcon test --packages-select topic_watchdog
colcon test-result --verbose
```

テストでは、WAITING、OK、TIMEOUT、TIMEOUTからOKへの復帰を確認します。

また、GitHub Actionsを利用して、GitHubへのプッシュやプルリクエスト時に自動ビルド・テストを実行します。

## ライセンス

このパッケージはBSD 3-Clause Licenseのもとで公開しています。

## 作者

Copyright (c) 2026 Kanato Aketagawa
