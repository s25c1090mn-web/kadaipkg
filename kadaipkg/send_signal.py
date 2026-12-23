#!/usr/bin/python3
# SPDX-FileCopyrightText: 2026 Sakuya Fukui
# SPDX-License-Identifier: BSD-3-Clause
import math

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class Talker(Node):                 # 変更: Nodeクラスを継承したクラスを作成
    def __init__(self):             # オブジェクトができたときに呼ばれる
        super().__init__('signal_publisher')  # Nodeのオブジェクトとしての初期化
        self.pub = self.create_publisher(Float32, 'signal_filter', 10)
        self.create_timer(0.01, self.cb)
        self.t = 0

    def cb(self):  # タイマーで定期的に呼ばれるコールバック関数
        msg = Float32()  # メッセージの「オブジェクト」
        msg.data = (10.0 * math.sin(self.t / 2.0) + 5.0 * math.cos(15.0 * math.sin(self.t)))
        # 疑似入力信号を受け取る
        self.pub.publish(msg)
        # pubの持つpublishでメッセージ送信（パブリッシュ）
        self.t += 1


def main():
    rclpy.init()
    node = Talker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
