from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.substitutions import FindPackageShare
from launch.substitutions import PathJoinSubstitution, LaunchConfiguration

def generate_launch_description():
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    
    declare_use_sim_time = DeclareLaunchArgument(
        'use_sim_time',
        default_value='true',
        description='Use simulation time'
    )
    
    # First: Launch Gazebo
    gz_sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare("robot_gazebo"), 
                "launch", 
                "gz_sim.launch.py"
            ])
        ),
        launch_arguments={'use_sim_time': use_sim_time}.items()
    )
    
    # Second: Spawn mobile robot after 5 seconds (increased delay)
    spawn_mobile = TimerAction(
        period=5.0,  # Increased from 3.0
        actions=[
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    PathJoinSubstitution([
                        FindPackageShare("robot_gazebo"), 
                        "launch", 
                        "spawn_mobile.launch.py"
                    ])
                ),
                launch_arguments={'use_sim_time': use_sim_time}.items()
            )
        ]
    )
    
    # Third: Spawn manipulator after 8 seconds (increased delay)
    spawn_manipulator = TimerAction(
        period=8.0,  # Increased from 5.0
        actions=[
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    PathJoinSubstitution([
                        FindPackageShare("robot_gazebo"), 
                        "launch", 
                        "spawn_manipulator.launch.py"
                    ])
                ),
                launch_arguments={'use_sim_time': use_sim_time}.items()
            )
        ]
    )
    
    return LaunchDescription([
        declare_use_sim_time,
        gz_sim,
        # spawn_mobile,
        spawn_manipulator
    ])