# ros2_gazebo_swarm
基于ros2的多机器人gazebo仿真环境
本工程基于x-build管理
## 目录结构
```
├─config
│  └─rviz
├─install
│  └─multi_robot_demo
│      └─share
│          ├─ament_index
│          │  └─resource_index
│          │      ├─packages
│          │      ├─package_run_dependencies
│          │      └─parent_prefix_path
│          ├─colcon-core
│          │  └─packages
│          └─multi_robot_demo
│              ├─cmake
│              ├─config
│              │  └─rviz
│              ├─environment
│              ├─hook
│              ├─launch
│              │  └─__pycache__
│              └─worlds
├─launch
└─worlds
```
## 编译指令
{
    "name": "ros2_gazebo_swarm",
    "dockerfile": "turtlebot3",
    "dockerImage": "turtlebot3:latest",
    "context": "./code/ros2_gazebo_swarm",
    "resultDir": "./",
    "dockerBuildCmd": "exec ./start_simulation.sh"
}
