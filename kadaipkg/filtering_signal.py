import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import matplotlib.pyplot as plt
from collections import deque
import time
class Listener(Node):
    def __init__(self):
        super().__init__("listener")
        self.previous_time = None
        self.gap_threshold = 0.5
        self.filtered = 0.0
        self.alpha = 0.4
        self.start_time = time.time()
        self.t = deque(maxlen=100)
        self.raw_data = deque(maxlen=100)
        self.filtered_data = deque(maxlen=100)
        self.sub = self.create_subscription(Float32, "countup", self.cb, 10)
        plt.ion()
        self.fig, self.ax = plt.subplots(figsize=(10, 6))
        self.raw_line, = self.ax.plot([], [], label="raw_signal")
        self.filtered_line, = self.ax.plot([], [], label="filtered_signal,α=0.4")
        self.ax.set_xlabel("Time [s]")
        self.ax.set_ylabel("Signal")
        self.ax.grid()
        self.fig.subplots_adjust(left=0.1,bottom=0.15,right=0.78,top=0.9)
        self.fig.legend(handles=[self.raw_line, self.filtered_line],loc="upper right",bbox_to_anchor=(0.98, 0.95))
        self.fig.canvas.draw()

    def cb(self, msg):
        raw = msg.data
        current_time = time.time() - self.start_time
        self.filtered = (self.alpha * raw + (1 - self.alpha) * self.filtered)
        if (self.previous_time is not None and current_time - self.previous_time > self.gap_threshold):
            self.t.append(current_time)
            self.raw_data.append(float("nan"))
            self.filtered_data.append(float("nan"))
        self.t.append(current_time)
        self.raw_data.append(raw)
        self.filtered_data.append(self.filtered)
        self.previous_time = current_time
        self.update_graph()

    def update_graph(self):
        self.raw_line.set_data(self.t, self.raw_data)
        self.filtered_line.set_data(self.t, self.filtered_data)
        self.ax.relim()
        self.ax.autoscale_view()
        self.fig.canvas.draw_idle()
        self.fig.canvas.flush_events()

def main(self):
    rclpy.init()
    self.get_logger().info(f"raw data: {self.raw_data:.4f} | filtered data: {self.filtered:.4f}")
    listener = Listener()
    try:
        rclpy.spin(listener)
    except KeyboardInterrupt:
        pass
    finally:
        listener.destroy_node()
        plt.close("all")
        rclpy.shutdown()
if __name__ == "__main__":
    main()
