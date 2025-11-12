from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    IncludeLaunchDescription,
    OpaqueFunction,
)
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    ur_type_arg = LaunchConfiguration("ur_type")
    moveit_launch_file_arg = LaunchConfiguration("moveit_launch_file")

    declare_ur_type = DeclareLaunchArgument(
        "ur_type",
        description="Type/series of used UR robot.",
        choices=[
            "ur3",
            "ur5",
            "ur10",
            "ur3e",
            "ur5e",
            "ur7e",
            "ur10e",
            "ur12e",
            "ur16e",
            "ur8long",
            "ur15",
            "ur18",
            "ur20",
            "ur30",
        ],
        default_value="ur5e",
    )

    declare_moveit_launch_file = DeclareLaunchArgument(
        "moveit_launch_file",
        default_value=PathJoinSubstitution(
            [
                FindPackageShare("ur_moveit_config"),
                "launch",
                "ur_moveit.launch.py",
            ]
        ),
        description="Absolute path for MoveIt launch file, part of a config package with robot SRDF/XACRO files. Usually the argument "
        "is not set, it enables use of a custom moveit config.",
    )

    ur_moveit_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(moveit_launch_file_arg),
        launch_arguments={
            "ur_type": ur_type_arg,
            "use_sim_time": "true",
            "launch_rviz": "true",
        }.items(),
    )

    ld = LaunchDescription()

    ld.add_action(declare_ur_type)
    ld.add_action(declare_moveit_launch_file)

    ld.add_action(ur_moveit_launch)
    return ld
