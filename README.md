## kadaipkg
 ロボットシステム学課題2
## 概要
 疑似的な入力信号とその信号をローパスフィルタに通した前後の信号をリアルタイムで時間波形表示するROS2パッケージです。

 以下は今回用いたローパスフィルタの式とαの値です。
 
$$
\begin{aligned}
y[n] &= \alpha x[n] + (1-\alpha)y[n-1] \\
\alpha &= 0.4
\end{aligned}
$$

### ノード
- send_signal
  - 疑似入力信号を0.01秒ごとに送信する。
- filtering_signal
  - 受信した信号にローパスフィルタを適用し、
    フィルタ適用前後の信号をリアルタイムで表示する。
### トピック
- /signal_filter
  - メッセージ型: std_msgs/msg/Float32
  - Publisher: send_signal
  - Subscriber: filtering_signal

## 動作環境
 - Ubuntu 24.04 LTS / ROS 2 Jazzy
   
### 必要なライブラリ
ノードを実行するにあたり以下のパッケージをインストールする必要があります。
- python3-matplotlib
```bash
$ sudo apt update
$ sudo apt install python3-matplotlib
```

## インストール手順
```bash
$ cd ~/ros2_ws/src
$ git clone https://github.com/s25c1090mn-web/kadaipkg.git
$ cd ~/ros2_ws
$ colcon build --packages-select kadaipkg
$ source install/setup.bash
```

## 実行方法と出力例
以下の方法でノードを起動します。
```bash
$ ros2 launch kadaipkg talk_listener.launch.py
```
出力例の画像は、リアルタイムで表示される時間波形を切り取ったものです。
![出力例](image/Output_waveform.png)


## ライセンス
- このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されています。
- © 2026 Sakuya Fukui
