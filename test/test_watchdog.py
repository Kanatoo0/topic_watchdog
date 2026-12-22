
# Copyright (c) 2026 Kanato
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.duration import Duration
from std_msgs.msg import Empty

from topic_watchdog.watchdog_node import TopicWatchdog


def test_watchdog_status_transitions():
    """Test all four watchdog status transitions."""
    rclpy.init()
    node = TopicWatchdog()

    try:
        # 1. No heartbeat received
        node.check_timeout()
        assert node.current_status == 'WAITING'

        # 2. Heartbeat received
        node.heartbeat_callback(Empty())
        node.check_timeout()
        assert node.current_status == 'OK'

        # 3. Heartbeat timeout
        node.last_received_time = (
            node.get_clock().now() - Duration(seconds=5.0)
        )
        node.check_timeout()
        assert node.current_status == 'TIMEOUT'

        # 4. Heartbeat received again
        node.heartbeat_callback(Empty())
        node.check_timeout()
        assert node.current_status == 'OK'

    finally:
        node.destroy_node()
        rclpy.shutdown()
