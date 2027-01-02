import rclpy

from rclpy.executors import MultiThreadedExecutor

from py_package.node import ExamplePublisher


def main(args=None):

    # ROS Init
    rclpy.init(args=args)

    # Create the node
    node = ExamplePublisher()

    executor = MultiThreadedExecutor()
    executor.add_node(node)

    try:
        executor.spin()
    finally:
        # Cleanup
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()