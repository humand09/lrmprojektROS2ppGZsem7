import time
import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Image
from geometry_msgs.msg import Twist
from cv_bridge import CvBridge
from .logic import direction

class Controller(Node):
    def __init__(self):
        super().__init__('robot_controller')
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.bridge = CvBridge()
        self.create_subscription(Image, '/camera/image_raw', self.receive, qos_profile_sensor_data)
        self.frame = None
        self.last_frame = 0.0
        self.mode = 'MOUSE'
        self.command = 0
        self.until = 0.0
        self.height = 480
        self.dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
        self.window = 'Robot interface'
        cv2.namedWindow(self.window, cv2.WINDOW_AUTOSIZE)
        cv2.setMouseCallback(self.window, self.click)
        self.create_timer(0.05, self.tick)
    def receive(self, msg):
        self.frame = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        self.last_frame = time.monotonic()
    def click(self, event, x, y, flags, data):
        if event == cv2.EVENT_LBUTTONDOWN and self.mode == 'MOUSE':
            self.command = direction(y, self.height)
            self.until = time.monotonic() + 1.0
        elif event == cv2.EVENT_RBUTTONDOWN:
            self.mode = 'MOUSE'
            self.command = 0
    def publish(self, sign):
        msg = Twist()
        msg.linear.x = float(sign) * 0.12
        self.pub.publish(msg)
    def tick(self):
        now = time.monotonic()
        fresh = self.frame is not None and now - self.last_frame < 0.5
        image = cv2.resize(self.frame, (640,480)) if fresh else np.full((480,640,3), 45, np.uint8)
        sign = self.command if now < self.until else 0
        if self.mode == 'ARUCO':
            sign = 0
            if fresh:
                corners, ids, _ = cv2.aruco.detectMarkers(image, self.dictionary)
                if ids is not None:
                    cv2.aruco.drawDetectedMarkers(image, corners, ids)
                    for i, marker_id in enumerate(ids.flatten()):
                        if marker_id == 0:
                            x,y = corners[i].reshape(4,2).mean(axis=0)
                            sign = direction(y,480,20)
                            cv2.circle(image,(int(x),int(y)),6,(0,255,255),-1)
                            break
        cv2.line(image,(0,240),(639,240),(0,255,255),2)
        for text, pos in [(f'{self.mode} | M mouse / A ArUco / SPACE stop / Q quit',(10,25)),('FORWARD',(10,65)),('BACKWARD',(10,450)),(f'v = {sign*0.12:+.2f} m/s | camera: {"OK" if fresh else "OFF"}',(10,475))]:
            cv2.putText(image,text,pos,cv2.FONT_HERSHEY_SIMPLEX,0.5,(255,255,255),1,cv2.LINE_AA)
        cv2.imshow(self.window,image)
        key = cv2.waitKey(1) & 255
        if key in (ord('m'),ord('a'),32):
            self.mode = 'ARUCO' if key == ord('a') else 'MOUSE'
            self.command = sign = 0
            self.until = 0
        if key in (ord('q'),27):
            self.publish(0)
            raise KeyboardInterrupt
        self.publish(sign)

def main():
    rclpy.init()
    node = Controller()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if rclpy.ok(): node.publish(0)
        cv2.destroyAllWindows()
        node.destroy_node()
        if rclpy.ok(): rclpy.shutdown()
