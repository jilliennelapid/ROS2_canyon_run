import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class PublisherNode(Node):
    # Constructor: Creates the Node 
    def __init__(self):
        super().__init__('publisher_node')
        
        # Parameter for the Name of the Robot
        ## Get the passed in name and assign it to the Robot
        self.declare_parameter("name", "default_robot")
        self.name = self.get_parameter("name").get_parameter_value().string_value
        # Added a timer to keep publishing the robot to /roboSpwaner
        timer_period = 0.5
        self.timer = self.create_timer(timer_period, self.send_name)

        # Create the publisher to publish the Node onto the /roboSpawner topic
        self.publisher_ = self.create_publisher(String, '/roboSpawner', 10)
        
        # Start the publish process
        self.send_name()

    # Function to Publish Node and Log it
    def send_name(self):
        msg = String()
        msg.data = self.name
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing %s to /roboSpawner' % msg.data)

def main(args=None):
    rclpy.init(args=args)
    robo_publisher = PublisherNode()
    
    # Destroys the Node after a single successful publish
    rclpy.spin(robo_publisher)
    robo_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
