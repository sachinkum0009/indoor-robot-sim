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
    ld = LaunchDescription()

    ur_type_arg = LaunchConfiguration("ur_type")
    safety_limits_arg = LaunchConfiguration("safety_limits")
    safety_pos_margin_arg = LaunchConfiguration("safety_pos_margin")
    safety_k_position_arg = LaunchConfiguration("safety_k_position")
    controllers_file_arg = LaunchConfiguration("controllers_file")
    tf_prefix_arg = LaunchConfiguration("tf_prefix")
    activate_joint_controller_arg = LaunchConfiguration("activate_joint_controller")
    initial_joint_controller_arg = LaunchConfiguration("initial_joint_controller")
    description_file_arg = LaunchConfiguration("description_file")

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

    declare_safety_limits = DeclareLaunchArgument(
        "safety_limits",
        default_value="true",
        description="Enables the safety limits controller if true.",
    )

    declare_safety_position_margin = DeclareLaunchArgument(
        "safety_pos_margin",
        default_value="0.15",
        description="The margin to lower and upper limits in the safety controller.",
    )
    declare_safety_k_position = DeclareLaunchArgument(
        "safety_k_position",
        default_value="20",
        description="k-position factor in the safety controller.",
    )
    declare_controller_file = DeclareLaunchArgument(
        "controllers_file",
        default_value=PathJoinSubstitution(
            [FindPackageShare("ur_simulation_gz"), "config", "ur_controllers.yaml"]
        ),
        description="Absolute path to YAML file with the controllers configuration.",
    )
    declare_tf_prefix = DeclareLaunchArgument(
        "tf_prefix",
        default_value='""',
        description="Prefix of the joint names, useful for "
        "multi-robot setup. If changed than also joint names in the controllers' configuration "
        "have to be updated.",
    )

    declare_activate_joint_controller = DeclareLaunchArgument(
        "activate_joint_controller",
        default_value="true",
        description="Enable headless mode for robot control",
    )
    declare_initial_joint_controller = DeclareLaunchArgument(
        "initial_joint_controller",
        default_value="scaled_joint_trajectory_controller",
        description="Robot controller to start.",
    )
    declare_description_file = DeclareLaunchArgument(
        "description_file",
        default_value=PathJoinSubstitution(
            [FindPackageShare("ur_simulation_gz"), "urdf", "ur_gz.urdf.xacro"]
        ),
        description="URDF/XACRO description file (absolute path) with the robot.",
    )

    robot_description_content = Command(
        [
            PathJoinSubstitution([FindExecutable(name="xacro")]),
            " ",
            description_file_arg,
            " ",
            "safety_limits:=",
            safety_limits_arg,
            " ",
            "safety_pos_margin:=",
            safety_pos_margin_arg,
            " ",
            "safety_k_position:=",
            safety_k_position_arg,
            " ",
            "name:=",
            "ur",
            " ",
            "ur_type:=",
            ur_type_arg,
            " ",
            "tf_prefix:=",
            tf_prefix_arg,
            " ",
            "simulation_controllers:=",
            controllers_file_arg,
        ]
    )

    robot_description = {"robot_description": robot_description_content}

    robot_state_publisher_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        name="robot_state_publisher_manipulator",
        output="both",
        parameters=[{"use_sim_time": True}, robot_description],
    )

    joint_state_broadcaster_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[
            "joint_state_broadcaster",
            "--controller-manager",
            "/controller_manager",
        ],
    )

    initial_joint_controller_spawner_started = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[initial_joint_controller_arg, "-c", "/controller_manager"],
        condition=IfCondition(activate_joint_controller_arg),
    )
    initial_joint_controller_spawner_stopped = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[
            initial_joint_controller_arg,
            "-c",
            "/controller_manager",
            "--stopped",
        ],
        condition=UnlessCondition(activate_joint_controller_arg),
    )

    gz_spawn_entity = Node(
        package="ros_gz_sim",
        executable="create",
        output="screen",
        arguments=[
            "-string",
            robot_description_content,
            "-name",
            "ur",
            "-allow_renaming",
            "true",
            "-z",
            "1",
        ],
    )

    # declare arugment
    ld.add_action(declare_ur_type)
    ld.add_action(declare_safety_limits)
    ld.add_action(declare_safety_position_margin)
    ld.add_action(declare_safety_k_position)
    ld.add_action(declare_controller_file)
    ld.add_action(declare_tf_prefix)
    ld.add_action(declare_activate_joint_controller)
    ld.add_action(declare_initial_joint_controller)
    ld.add_action(declare_description_file)

    # add nodes
    ld.add_action(gz_spawn_entity)
    ld.add_action(robot_state_publisher_node)
    ld.add_action(joint_state_broadcaster_spawner)
    ld.add_action(initial_joint_controller_spawner_started)
    ld.add_action(initial_joint_controller_spawner_stopped)

    return ld
