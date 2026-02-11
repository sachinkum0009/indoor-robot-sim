#include "robot_control/move_group_server.hpp"

namespace move_group_server
{
    MoveGroupService::MoveGroupService(std::shared_ptr<rclcpp::Node> node)
        : node_(node)
    {
        move_group_ = std::make_shared<moveit::planning_interface::MoveGroupInterface>(node_, "ur_manipulator");
        move_group_->setMaxVelocityScalingFactor(1.0);
        move_group_->setMaxAccelerationScalingFactor(1.0);
        auto goal_position_tolerance = move_group_->getGoalPositionTolerance();
        auto goal_orientation_tolerance = move_group_->getGoalOrientationTolerance();
        auto end_effector = move_group_->getEndEffector();
        auto planning_frame = move_group_->getPlanningFrame();
        RCLCPP_INFO(node->get_logger(), "Goal position tolerance is %f", goal_position_tolerance);
        RCLCPP_INFO(node->get_logger(), "Goal orientation tolerance is %f", goal_orientation_tolerance);
        RCLCPP_INFO(node_->get_logger(), "End effector is %s", end_effector.c_str());
        RCLCPP_INFO(node_->get_logger(), "Planning frame is %s", planning_frame.c_str());
        move_to_service_ = node_->create_service<rai_interfaces::srv::ManipulatorMoveTo>("manipulator_move_to", std::bind(&MoveGroupService::handle_move_to_service, this, std::placeholders::_1, std::placeholders::_2));
        RCLCPP_INFO(node_->get_logger(), "MoveGroupService initialized.");
    }

    MoveGroupService::~MoveGroupService()
    {
        RCLCPP_INFO(node_->get_logger(), "MoveGroupService shutting down.");
    }

    
    void MoveGroupService::handle_move_to_service(const std::shared_ptr<rai_interfaces::srv::ManipulatorMoveTo::Request> request,
                                    std::shared_ptr<rai_interfaces::srv::ManipulatorMoveTo::Response> response)
    {
        if (request->initial_gripper_state) {
            RCLCPP_INFO(node_->get_logger(), "Opened the gripper.");
        }
        RCLCPP_INFO(node_->get_logger(), "Manipulator move to service request: x=%f, y=%f, z=%f, wx=%f, wy=%f, wz=%f, w=%f", 
                request->target_pose.pose.position.x,
                request->target_pose.pose.position.y,
                request->target_pose.pose.position.z,
                request->target_pose.pose.orientation.x,
                request->target_pose.pose.orientation.y,
                request->target_pose.pose.orientation.z,
                request->target_pose.pose.orientation.w
        );
        move_group_->clearPoseTarget();
        move_group_->setPoseTarget(request->target_pose);
        moveit::planning_interface::MoveGroupInterface::Plan my_plan;
        bool success = (move_group_->plan(my_plan) == moveit::core::MoveItErrorCode::SUCCESS);

        if (success)
        {
            RCLCPP_INFO(node_->get_logger(), "Plan created successfully");
            move_group_->execute(my_plan);
            response->success = true;
        }
        else 
        {
            RCLCPP_ERROR(node_->get_logger(), "Failed to plan trajectory");
            response->success = false;
        }
        if (request->final_gripper_state) {
            RCLCPP_INFO(node_->get_logger(), "Closed the gripper.");
        }

        RCLCPP_INFO(node_->get_logger(), "MoveTo request handled successfully.");

    }

    geometry_msgs::msg::PoseStamped MoveGroupService::get_current_pose()
    {
        return move_group_->getCurrentPose("J6");
    }

    std::vector<double> MoveGroupService::get_current_joint_values() {
        return move_group_->getCurrentJointValues();
    }

} // namespace move_group_server

int main(int argc, char **argv)
{
    rclcpp::init(argc, argv);
    auto node = std::make_shared<rclcpp::Node>("move_group_server_node",
                                               rclcpp::NodeOptions().automatically_declare_parameters_from_overrides(true));
    
    // Create a ROS logger
    auto const logger = rclcpp::get_logger("move_group_server_node");

    auto move_group_service = std::make_shared<move_group_server::MoveGroupService>(node);

    // Wait a bit for the robot state to be available
    rclcpp::sleep_for(std::chrono::seconds(2));

    auto pose = move_group_service->get_current_pose();
    RCLCPP_INFO(logger, "Pose value is x: %f", pose.pose.position.x);
    RCLCPP_INFO(logger, "Pose value is y: %f", pose.pose.position.y);
    RCLCPP_INFO(logger, "Pose value is z: %f", pose.pose.position.z);
    RCLCPP_INFO(logger, "Pose value is wx: %f", pose.pose.orientation.x);
    RCLCPP_INFO(logger, "Pose value is wy: %f", pose.pose.orientation.y);
    RCLCPP_INFO(logger, "Pose value is wz: %f", pose.pose.orientation.z);
    RCLCPP_INFO(logger, "Pose value is w: %f", pose.pose.orientation.w);

    RCLCPP_INFO(logger, "MoveGroup server is ready and waiting for service calls...");
    
    // Keep the node alive to serve requests
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
}