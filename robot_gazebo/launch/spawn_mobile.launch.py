import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import (
    AppendEnvironmentVariable,
    DeclareLaunchArgument,
    IncludeLaunchDescription,
    OpaqueFunction,
    RegisterEventHandler,
)
from launch.conditions import IfCondition, UnlessCondition
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import (
    Command,
    FindExecutable,
    LaunchConfiguration,
    PathJoinSubstitution,
    IfElseSubstitution,
)
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    x_pose_arg = LaunchConfiguration("x_pose")
    y_pose_arg = LaunchConfiguration("y_pose")

    declare_x_pose = DeclareLaunchArgument(
        "x_pose", default_value="0.0", description="x position"
    )
    declare_y_pose = DeclareLaunchArgument(
        "y_pose", default_value="0.0", description="y position"
    )

    launch_file_dir = os.path.join(
        get_package_share_directory("turtlebot3_gazebo"), "launch"
    )
    set_env_vars_resources = AppendEnvironmentVariable(
        "GZ_SIM_RESOURCE_PATH",
        os.path.join(get_package_share_directory("turtlebot3_gazebo"), "models"),
    )
    spawn_turtlebot_cmd = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(launch_file_dir, 'spawn_turtlebot3.launch.py')
        ),
        launch_arguments={
            'x_pose': x_pose_arg,
            'y_pose': y_pose_arg
        }.items()
    )

    robot_state_publisher_cmd = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(launch_file_dir, 'robot_state_publisher.launch.py')
        ),
        launch_arguments={'use_sim_time': 'true'}.items()
    )

    ld = LaunchDescription()
    ld.add_action(declare_x_pose)
    ld.add_action(declare_y_pose)

    ld.add_action(set_env_vars_resources)
    ld.add_action(spawn_turtlebot_cmd)
    # ld.add_action(robot_state_publisher_cmd)

    return ld
