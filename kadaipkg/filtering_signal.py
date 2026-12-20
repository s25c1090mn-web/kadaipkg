import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
class Listener(Node):
    def __init__(self):
        super().__init__("listener")
        self.latest_data = None
        self.sub = self.create_subscription(Float32, "countup", self.cb, 10)
        self.filtered = 0.0
        self.alpha = 0.2
        self.timer = self.create_timer(1.0, self.filter)
    def cb(self, msg):
        self.latest_data = msg.data
    def filter(self):
        if self.latest_data is None:
         return
        self.filtered = (self.alpha * self.latest_data+ (1 - self.alpha) * self.filtered)     
        self.get_logger().info("raw data: %10.4f | filtered data: %10.4f"% (self.latest_data, self.filtered)
        )
def main():
     rclpy.init()
     listener = Listener()  
     rclpy.spin(listener)  
     listener.destroy_node()
     rclpy.shutdown()
if __name__ == "__main__":
    main()