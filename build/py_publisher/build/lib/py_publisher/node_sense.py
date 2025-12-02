import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import Int8
import threading

class Movement(Node):
    def __init__(self):
        super().__init__('mov_generator')

        self.left_touch = 0
        self.right_touch = 0
        
        self.checkCounter = 0;

        self.subscriberL = self.create_subscription(Int8, '/jillbot/lefttouch', self.left_callback, 10)
        self.subscriberR = self.create_subscription(Int8, '/jillbot/rtouch', self.right_callback, 10)

        self.publisher_ = self.create_publisher(Twist, '/jillbot/cmd_vel', 10)

        timer_period = 0.1
        self.timer = self.create_timer(timer_period, self.timer_callback)
        
        self.lock = threading.Lock()

    def left_callback(self, msg):
        #self.get_logger().info(f'Left Sensor Data: {msg.data}')
        self.left_touch = msg.data

    def right_callback(self, msg):
        #self.get_logger().info(f'Right Sensor Data: {msg.data}')
        self.right_touch = msg.data   

    def timer_callback(self):
        self.lock.acquire()
        twist = Twist()
        
        twist.linear.x = 0.6
        twist.linear.y = 0.0
        twist.linear.z = 0.0

        twist.angular.x = 0.0
        twist.angular.y = 0.0
        twist.angular.z = 0.0
        
        if self.checkCounter > 25:
            twist.linear.x = -1.5
            self.checkCounter = 0
            self.publisher_.publish(twist)

        elif self.left_touch or self.right_touch:
            #twist.linear.x = -3.0
            #self.publisher_.publish(twist)

            if self.right_touch:
                # self.lock.acquire()
                # self.get_logger().info('Left Sensor Triggered, Backing up and Rotating Left')
                twist.linear.x = -2.0
                twist.angular.z = -0.7
                self.publisher_.publish(twist)
                #self.lock.release()

            elif self.left_touch:
                # self.lock.acquire()
                # self.get_logger().info('Left Sensor Triggered, Backing up and Rotating Right')
                twist.linear.x = -1.25
                twist.angular.z = 0.7
                self.publisher_.publish(twist)
                # self.lock.release()
            
            self.checkCounter += 1

            if self.checkCounter > 25:
                twist.linear.x = -3.0
                twist.angular.z = -1.0
                self.publisher_.publish(twist)
        else:
            self.publisher_.publish(twist)
            self.get_logger().info('Publishing normal forward command.')
            #self.lock.release()
        
        self.lock.release()

def main(args=None):
    rclpy.init(args=args)
    move_pub = Movement()

    rclpy.spin(move_pub)

    move_pub.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()




