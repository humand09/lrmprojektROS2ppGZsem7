from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():

    return LaunchDescription([
        DeclareLaunchArgument(
            'device',
            default_value='/dev/video1'
        ),

        SetEnvironmentVariable('TURTLEBOT3_MODEL', 'burger'),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(
                    get_package_share_directory('turtlebot3_gazebo'),
                    'launch',
                    'empty_world.launch.py'
                )
            )
        ),

        Node(
            package='robot_interface',
            executable='camera',
            parameters=[{
                'device': LaunchConfiguration('device')
            }],
            output='screen'
        ),

        Node(
            package='robot_interface',
            executable='controller',
            output='screen',
            emulate_tty=True
        ),
    ])

