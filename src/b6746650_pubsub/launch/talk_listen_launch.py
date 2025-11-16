from launch import LaunchDescription
from launch_ros.actions import Node
def generate_launch_description():
    return LaunchDescription([
    Node(
        package='b6746650_pubsub',
        executable='b6746650_talker',
        output='screen'
    ),
    Node(
        package='b6746650_pubsub',
        executable='b6746650_listener',
        output='screen'
    )       
])