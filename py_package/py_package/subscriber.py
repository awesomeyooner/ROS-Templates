import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_system_default

from std_msgs.msg import String


class ExampleSubscriber(Node):

    def __init__(self):
        super().__init__("subscriber_node")
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.listener_callback,
            qos_profile_system_default
        )
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg: String):
        self.get_logger().info('I heard: "%s"' % msg.data)


def main(args=None):
    rclpy.init(args=args)

    example_subscriber = ExampleSubscriber()

    rclpy.spin(example_subscriber)

    example_subscriber.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()