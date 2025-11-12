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
    ld = LaunchDescription()

    world_file_arg = LaunchConfiguration("world_file")
    gazebo_gui_arg = LaunchConfiguration("gazebo_gui")

    declare_world_file = DeclareLaunchArgument(
        "world_file",
        default_value=PathJoinSubstitution(
            [FindPackageShare("robot_gazebo"), "worlds", "demo_world.sdf"]
        ),
        description="Gazebo world file (absolute path or filename from the gazebosim worlds collection) containing a custom world.",
    )

    declare_gazebo_gui = DeclareLaunchArgument(
        "gazebo_gui", default_value="true", description="Start gazebo with GUI?"
    )

    # gz_launch_description = IncludeLaunchDescription(
    #     PythonLaunchDescriptionSource(
    #         [FindPackageShare("ur_simulation_gz"), "/launch/ur_sim_control.launch.py"]
    #     ),
    #     launch_arguments={
    #         "world_file": PathJoinSubstitution(
    #             [FindPackageShare("robot_gazebo"), "worlds", "demo_world.sdf"]
    #         ),
    #     }.items(),
    # )

    gz_launch_description = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [FindPackageShare("ros_gz_sim"), "/launch/gz_sim.launch.py"]
        ),
        launch_arguments={
            "gz_args": IfElseSubstitution(
                gazebo_gui_arg,
                if_value=[" -r -v 4 ", world_file_arg],
                else_value=[" -s -r -v 4 ", world_file_arg],
            )
        }.items(),
    )

    # Make the /clock topic available in ROS
    gz_sim_bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        arguments=[
            "/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock",
        ],
        output="screen",
    )

    set_env_vars_resources = AppendEnvironmentVariable(
        "GZ_SIM_RESOURCE_PATH",
        os.path.join(get_package_share_directory("turtlebot3_gazebo"), "models"),
    )

    ld.add_action(set_env_vars_resources)
    ld.add_action(declare_gazebo_gui)
    ld.add_action(declare_world_file)
    ld.add_action(gz_launch_description)
    ld.add_action(gz_sim_bridge)

    return ld
