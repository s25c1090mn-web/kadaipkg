#!/usr/bin/python3
# SPDX-FileCopyrightText: 2026 Sakuya FUkui
# SPDX-License-Identifier: BSD-3-Clause
import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'kadaipkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
    ('share/ament_index/resource_index/packages',
        ['resource/' + package_name]),
    ('share/' + package_name, ['package.xml']),
    (os.path.join('share', package_name, 'launch'),
        glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='SakuyaFukui',
    maintainer_email='s25c1090mn@chibatech.ac.jp',
    description='Package for signal filtering',
    license='BSD-3-Clause',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
         'send_signal = kadaipkg.send_signal:main',
         'filtering_signal = kadaipkg.filtering_signal:main',
        ],
    },
)
