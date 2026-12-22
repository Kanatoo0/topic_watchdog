
# Copyright (c) 2026 Kanato
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import Empty, String


class TopicWatchdog(Node):
    """Monitor a ROS 2 topic and detect communication timeouts."""

    def __init__(self):
        super().__init__('topic_watchdog_node')

        self.declare_parameter('heartbeat_topic', '/heartbeat')
        self.declare_parameter('status_topic', '/watchdog/status')
        self.declare_parameter('timeout_sec', 3.0)
        self.declare_parameter('check_rate', 2.0)

        heartbeat_topic = self.get_parameter(
            'heartbeat_topic').value
        status_topic = self.get_parameter(
            'status_topic').value
        self.timeout_sec = float(
            self.get_parameter('timeout_sec').value)
        check_rate = float(
            self.get_parameter('check_rate').value)

        if self.timeout_sec <= 0.0 or check_rate <= 0.0:
            raise ValueError(
                'timeout_sec and check_rate must be positive'
            )

        self.last_received_time = None
        self.current_status = None

        self.subscription = self.create_subscription(
            Empty,
            heartbeat_topic,
            self.heartbeat_callback,
            10
        )

        self.publisher = self.create_publisher(
            String,
            status_topic,
            10
        )

        self.timer = self.create_timer(
            1.0 / check_rate,
            self.check_timeout
        )

        self.get_logger().info(
            f'Monitoring {heartbeat_topic} '
            f'(timeout: {self.timeout_sec} sec)'
        )

    def heartbeat_callback(self, msg):
        """Update the last received heartbeat time."""
        self.last_received_time = self.get_clock().now()

    def check_timeout(self):
        """Check the heartbeat interval and publish the status."""
        if self.last_received_time is None:
            status = 'WAITING'
        else:
            elapsed = (
                self.get_clock().now() - self.last_received_time
            ).nanoseconds / 1e9

            if elapsed >= self.timeout_sec:
                status = 'TIMEOUT'
            else:
                status = 'OK'

        if status != self.current_status:
            message = String()
            message.data = status
            self.publisher.publish(message)

            self.current_status = status
            self.get_logger().info(f'Status: {status}')


def main(args=None):
    """Start the topic watchdog node."""
    rclpy.init(args=args)
    node = TopicWatchdog()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
