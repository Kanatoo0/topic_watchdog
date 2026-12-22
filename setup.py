
# Copyright (c) 2026 Kanato
# SPDX-License-Identifier: BSD-3-Clause

from setuptools import find_packages, setup

package_name = 'topic_watchdog'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Kanato',
    maintainer_email='s25c1002xk@chibatech.ac.jp',
    description='A ROS 2 topic communication watchdog.',
    license='BSD-3-Clause',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'topic_watchdog_node = topic_watchdog.watchdog_node:main',
        ],
    },
)
