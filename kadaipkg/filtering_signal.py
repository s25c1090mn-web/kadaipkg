#!/usr/bin/python3
# SPDX-FileCopyrightText: 2026 Sakuya Fukui
# SPDX-License-Identifier: BSD-3-Clause
from collections import deque
import time

import matplotlib.pyplot as plt
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class Listener(Node):

    def __init__(self):
        super().__init__('signal_filter')

        self.previous_time = None
        self.gap_threshold = 0.5
        self.filtered = 0.0
        self.alpha = 0.4
        self.start_time = time.time()
        self.t = deque(maxlen=100)
        self.raw_data = deque(maxlen=100)
        self.filtered_data = deque(maxlen=100)
        self.sub = self.create_subscription(Float32, 'filtering_signal', self.cb, 10)
        plt.ion()
        self.fig, self.ax = plt.subplots(figsize=(10, 6))
        self.raw_line, = self.ax.plot([], [], label='raw_signal')
        self.filtered_line, = self.ax.plot([], [], label=f'filtered_signal, α={self.alpha}')
        self.ax.set_xlabel('Time [s]')
        self.ax.set_ylabel('Signal')
        self.ax.grid()
        self.fig.subplots_adjust(left=0.1, bottom=0.15, right=0.78, top=0.9)
        self.fig.legend(handles=[self.raw_line, self.filtered_line],
                        loc='upper right', bbox_to_anchor=(0.98, 0.95))
        self.fig.canvas.draw()

    def cb(self, msg):
        raw = msg.data
        current_time = time.time() - self.start_time
        self.filtered = (self.alpha * raw + (1 - self.alpha) * self.filtered)
        if (
            self.previous_time is not None
            and current_time - self.previous_time > self.gap_threshold
        ):
            self.t.append(current_time)
            self.raw_data.append(float('nan'))
            self.filtered_data.append(float('nan'))
        self.t.append(current_time)
        self.raw_data.append(raw)
        self.filtered_data.append(self.filtered)
        self.previous_time = current_time
        self.get_logger().info(
            'raw data: %10.4f | filtered data: %10.4f'
            % (raw, self.filtered))
        self.update_graph()

    def update_graph(self):
        self.raw_line.set_data(self.t, self.raw_data)
        self.filtered_line.set_data(self.t, self.filtered_data)
        self.ax.relim()
        self.ax.autoscale_view()
        self.fig.canvas.draw_idle()
        self.fig.canvas.flush_events()


def main():
    rclpy.init()
    listener = Listener()
    try:
        rclpy.spin(listener)
    except KeyboardInterrupt:
        pass
    finally:
        listener.destroy_node()
        plt.close('all')
        rclpy.shutdown()


if __name__ == '__main__':
    main()
