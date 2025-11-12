from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    IncludeLaunchDescription,
    OpaqueFunction,
    RegisterEventHandler,
)
from launch.conditions import IfCondition, UnlessCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch.substitutions import (
    Command,
    FindExecutable,
    LaunchConfiguration,
    PathJoinSubstitution,
    IfElseSubstitution,
)


def generate_launch_description():
    move_to_server_node = Node(
        package="robot_control",
        executable="move_to_server.py",
        exec_name="move_to_server",
    )

    ld = LaunchDescription()
    ld.add_action(move_to_server_node)
    return ld
