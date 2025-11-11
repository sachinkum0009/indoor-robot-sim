from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    ld = LaunchDescription()
    gz_launch_description = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [FindPackageShare("ur_simulation_gz"), "/launch/ur_sim_control.launch.py"]
        ),
        launch_arguments={
            "world_file": PathJoinSubstitution(
                [FindPackageShare("robot_gazebo"), "worlds", "demo_world.sdf"]
            ),
        }.items(),
    )
    ld.add_action(gz_launch_description)

    return ld
