# indoor-robot-sim
ros2 pkg for simulating mobile, manipulator and drone in gazebo sim

## Build & Run
```bash
source /opt/ros/<distro>/setup.bash

colcon build --symlink-install

source install/setup.bash

# Run the simulation
ros2 launch robot_gazebo gz_sim.launch.py

# Spawn mobile robot
ros2 launch robot_gazebo spawn_mobile.launch.py

# Spawn manipulator robot
ros2 launch robot_gazebo spawn_manipulator.launch.py

# Start Moveit2
ros2 launch robot_gazebo moveit.launch.py

# Start Nav2
ros2 launch robot_gazebo nav2.launch.py
```


