#!/usr/bin/env python3

import time

import rclpy
from rclpy.node import Node
from moveit.planning import MoveItPy
from moveit.core.robot_state import RobotState
from moveit_configs_utils import MoveItConfigsBuilder
from ament_index_python.packages import get_package_share_directory

from rai_interfaces.srv import ManipulatorMoveTo
from geometry_msgs.msg import PoseStamped


class MoveToServer(Node):
    def __init__(self):
        super().__init__("move_to_server")
        self.move_to_server = self.create_service(
            ManipulatorMoveTo, "manipulator_move_to", self.move_to_server_cb
        )
        self.get_logger().info("move to server is ready")

        # UR_CONFIG = (
        #     MoveItConfigsBuilder(robot_name="ur_robot", package_name="ur_moveit_config")
        #     .robot_description_semantic("srdf/ur.srdf.xacro", {"name": "ur5"})
        #     .to_dict()
        # )

        # UR_CONFIG = {
        #     **UR_CONFIG,
        #     "planning_scene_monitor": {
        #         "name": "planning_scene_monitor",
        #         "robot_description": "robot_description",
        #         "joint_state_topic": "/joint_states",
        #         "attached_collision_object_topic": "/moveit_cpp/planning_scene_monitor",
        #         "publish_planning_scene_topic": "/moveit_cpp/publish_planning_scene",
        #         "monitored_planning_scene_topic": "/moveit_cpp/monitored_planning_scene",
        #         "wait_for_initial_state_timeout": 10.0,
        #     },
        #     "planning_pipelines": {"pipeline_names": ["ompl"]},
        #     "plan_request_params": {
        #         "planning_attempts": 1,
        #         "planning_pipeline": "ompl",
        #         "max_velocity_scaling_factor": 0.2,
        #         "max_acceleration_scaling_factor": 0.2,
        #     },
        #     "ompl": {
        #         "planning_plugins": ["ompl_interface/OMPLPlanner"],
        #         "request_adapters": [
        #             "default_planning_request_adapters/ResolveConstraintFrames",
        #             "default_planning_request_adapters/ValidateWorkspaceBounds",
        #             "default_planning_request_adapters/CheckStartStateBounds",
        #             "default_planning_request_adapters/CheckStartStateCollision",
        #         ],
        #         "response_adapters": [
        #             "default_planning_response_adapters/AddTimeOptimalParameterization",
        #             "default_planning_response_adapters/ValidateSolution",
        #             "default_planning_response_adapters/DisplayMotionPath",
        #         ],
        #         "start_state_max_bounds_error": 0.1,
        #     },
        # }
        # UR_CONFIG.update({"use_sim_time": True})

        # self.robot = MoveItPy(node_name="moveit_py", config_dict=UR_CONFIG)
        # self.robot_arm = self.robot.get_planning_component("ur_manipulator")

    def move_to_server_cb(
        self, req: ManipulatorMoveTo.Request, res: ManipulatorMoveTo.Response
    ) -> ManipulatorMoveTo.Response:
        self.get_logger().info(
            f"Received req: x: {req.target_pose.pose.position.x}, y: {req.target_pose.pose.position.y}, z: {req.target_pose.pose.position.z}"
        )
        # pose_goal = PoseStamped()
        # pose_goal.header.frame_id = "base_link"
        # pose_goal = req.target_pose.pose
        # self.robot_arm.set_start_state_to_current_state()
        # # self.robot_arm.set_goal_state(configuration_name="test_configuration") # home, up, test_configuration

        # # wrist_3_joint
        # self.robot_arm.set_goal_state(pose_stamped_msg=pose_goal, pose_link="tool0")

        # plan_result = self.robot_arm.plan()
        # if plan_result:
        #     robot_trajectory = plan_result.trajectory
        #     self.get_logger().info("Planning successful, executing trajectory...")
        #     execution_result = self.robot.execute(robot_trajectory, controllers=[])

        #     if execution_result:
        #         self.get_logger().info("Trajectory execution completed successfully")
        #         res.success = True
        #     else:
        #         self.get_logger().error("Trajectory execution failed")
        #         res.success = False
        # else:
        #     self.get_logger().error("Planning failed")
        #     res.success = False
        time.sleep(3.0)

        res.success = True

        return res


def main(args=None):
    rclpy.init(args=args)
    node = MoveToServer()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
