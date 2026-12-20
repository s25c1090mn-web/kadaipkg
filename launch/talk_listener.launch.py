#!/usr/bin/python3
# SPDX-FileCopyrightText: 2026 Sakuya FUkui
# SPDX-License-Identifier: BSD-3-Clause
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='kadaipkg',
            executable='talker',
            name='talker',
            output='screen',
        ),
        Node(
            package='kadaipkg',
            executable='listener',
            name='listener',
            output='screen',
        ),
    ])