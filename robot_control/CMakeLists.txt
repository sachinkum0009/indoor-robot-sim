cmake_minimum_required(VERSION 3.8)
project(robot_control)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(ament_index_cpp REQUIRED)
find_package(rclcpp REQUIRED)
find_package(rclpy REQUIRED)
find_package(std_msgs REQUIRED)
find_package(std_srvs REQUIRED)
find_package(moveit_ros_planning REQUIRED)
find_package(moveit_ros_planning_interface REQUIRED)
find_package(rai_interfaces REQUIRED)
find_package(robot_gazebo REQUIRED)
find_package(tf2_ros REQUIRED)

set (REQUIRED_PACKAGES
  rclcpp
  std_msgs
  std_srvs
  moveit_ros_planning
  moveit_ros_planning_interface
  rai_interfaces 
  tf2_ros
)

# add include directory for headers
include_directories(${CMAKE_CURRENT_SOURCE_DIR}/include)

add_executable(move_group_server_node src/move_group_server.cpp)
ament_target_dependencies(move_group_server_node ${REQUIRED_PACKAGES})

install(TARGETS
  move_group_server_node
  DESTINATION lib/${PROJECT_NAME}
)

add_library(robot_lib src/robot_lib.cpp)
add_library(robot_control::robot_lib ALIAS robot_lib)
target_compile_features(robot_lib PUBLIC c_std_99 cxx_std_17)  # Require C99 and C++17
target_include_directories(robot_lib PUBLIC
  $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
  $<INSTALL_INTERFACE:include/${PROJECT_NAME}>)
ament_target_dependencies(
  robot_lib
  ${REQUIRED_PACKAGES}
)

# Causes the visibility macros to use dllexport rather than dllimport,
# which is appropriate when building the dll but not consuming it.
target_compile_definitions(robot_lib PRIVATE "ROBOT_CONTROL_BUILDING_LIBRARY")

install(
  DIRECTORY include/
  DESTINATION include/${PROJECT_NAME}
)
install(
  TARGETS robot_lib
  EXPORT export_${PROJECT_NAME}
  ARCHIVE DESTINATION lib
  LIBRARY DESTINATION lib
  RUNTIME DESTINATION bin
)

add_executable(robot_node src/robot_node.cpp)
target_include_directories(robot_node PUBLIC
  $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
  $<INSTALL_INTERFACE:include/${PROJECT_NAME}>
)
target_link_libraries(robot_node robot_lib robot_gazebo::demo_lib)

install(TARGETS robot_node
  DESTINATION lib/${PROJECT_NAME})

install(PROGRAMS scripts/move_to_server.py
  DESTINATION lib/${PROJECT_NAME})

install(
  DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  # the following line skips the linter which checks for copyrights
  # comment the line when a copyright and license is added to all source files
  set(ament_cmake_copyright_FOUND TRUE)
  # the following line skips cpplint (only works in a git repo)
  # comment the line when this package is in a git repo and when
  # a copyright and license is added to all source files
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_export_include_directories(
  "include/${PROJECT_NAME}"
)
ament_export_libraries(
  robot_lib
)
ament_export_targets(
  export_${PROJECT_NAME}
)

ament_package()
