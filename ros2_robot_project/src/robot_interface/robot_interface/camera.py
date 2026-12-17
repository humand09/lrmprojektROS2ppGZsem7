import cv2
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Image
from cv_bridge import CvBridge

class Camera(Node):
    def __init__(self):
        super().__init__('camera_driver')
        device = self.declare_parameter('device', '/dev/video1').value
        self.cap = cv2.VideoCapture(device, cv2.CAP_V4L2)
        self.pub = self.create_publisher(Image, '/camera/image_raw', qos_profile_sensor_data)
        self.bridge = CvBridge()
        self.create_timer(0.05, self.tick)
        if not self.cap.isOpened():
            self.get_logger().warning('Camera unavailable; mouse mode remains available. Restart with correct device.')
    def tick(self):
        if not self.cap.isOpened():
            return
        ok, frame = self.cap.read()
        if ok:
            msg = self.bridge.cv2_to_imgmsg(frame, 'bgr8')
            msg.header.stamp = self.get_clock().now().to_msg()
            msg.header.frame_id = 'camera'
            self.pub.publish(msg)

def main():
    rclpy.init()
    node = Camera()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.cap.release()
        node.destroy_node()
        if rclpy.ok(): rclpy.shutdown()
