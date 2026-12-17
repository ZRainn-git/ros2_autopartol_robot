import rclpy
from rclpy.node import Node

from tf2_ros import TransformListener,Buffer # Type of static coord broadcaster
from tf_transformations import euler_from_quaternion  # quaternion to euler
import math # turn angles in to radians
from rclpy.time import Time
from rclpy.duration import Duration

class TFBroadcaster(Node):
    def __init__(self):
        super().__init__('tf_listener')
        self.buffer = Buffer()
        self.Listener_ = TransformListener(self.buffer,self)
        self.timer_ = self.create_timer(1.0,self.get_transform)

    def get_transform(self):
        '''
        checks frame relations in live
        '''
        try:
            result = self.buffer.lookup_transform('map','base_footprint',rclpy.time.Time(seconds=0),Duration(seconds=1.0))
            transform = result.transform
            self.get_logger().info(f'translation {transform.translation}')
            self.get_logger().info(f'rotation {transform.rotation}')
            rotation_euler = euler_from_quaternion([
                transform.rotation.x,
                transform.rotation.y,
                transform.rotation.z,
                transform.rotation.w])
            self.get_logger().info(f'RPY {rotation_euler}')
        except Exception as e:
            self.get_logger().warn(f'cannot obtain, reason:{str(e)}')


def main():
    rclpy.init()
    node = TFBroadcaster()
    rclpy.spin(node)
    rclpy.shutdown()