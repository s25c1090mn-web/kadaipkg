#!/usr/bin/python3
# SPDX-FileCopyrightText: 2026 Sakuya Fukui
# SPDX-License-Identifier: BSD-3-Clause
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
         Node(
            package='kadaipkg',
            executable='send_signal',
            output='screen',
        ),
        Node(
            package='kadaipkg',
            executable='filtering_signal',
            output='screen',
        ),
    ])