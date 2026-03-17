from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():

    pkg_path = get_package_share_directory('robot_description')

    urdf_file = os.path.join(
        pkg_path,
        'urdf',
        'robot.urdf'
    )

    with open(urdf_file, 'r') as file:
        robot_desc = file.read()

    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_desc}]
    )

    return LaunchDescription([
        robot_state_publisher_node
    ])
