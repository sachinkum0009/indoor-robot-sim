#ifndef PICK_PLACE_BT_MOVE_GROUP_SERVER_HPP
#define PICK_PLACE_BT_MOVE_GROUP_SERVER_HPP

#include <memory>
#include <rclcpp/rclcpp.hpp>
#include <moveit/move_group_interface/move_group_interface.hpp>
#include <rai_interfaces/srv/manipulator_move_to.hpp>

#include <geometry_msgs/msg/pose_stamped.hpp>
#include <std_srvs/srv/trigger.hpp>

namespace move_group_server
{
    class MoveGroupService
    {
    public:
        MoveGroupService(std::shared_ptr<rclcpp::Node> node);
        ~MoveGroupService();
        void handle_move_to_service(const std::shared_ptr<rai_interfaces::srv::ManipulatorMoveTo::Request> request,
                            std::shared_ptr<rai_interfaces::srv::ManipulatorMoveTo::Response> response);
        geometry_msgs::msg::PoseStamped get_current_pose();
        std::vector<double> get_current_joint_values();
        bool wait_for_current_state(double timeout_seconds);
        std::shared_ptr<moveit::planning_interface::MoveGroupInterface> move_group_;
    private:
        std::shared_ptr<rclcpp::Node> node_;
        rclcpp::Service<rai_interfaces::srv::ManipulatorMoveTo>::SharedPtr move_to_service_;
    };
} // namespace move_group_server


#endif  // PICK_PLACE_BT_MOVE_GROUP_SERVER_HPP