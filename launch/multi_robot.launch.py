#!/usr/bin/env python3
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import ExecuteProcess, DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    # 获取功能包共享目录路径
    pkg_multi_robot_demo = get_package_share_directory('multi_robot_demo')
    pkg_gazebo_ros = get_package_share_directory('gazebo_ros')
    
    # 声明启动参数
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    
    # 定义机器人列表：名称和初始位姿
    robots = [
        {'name': 'robot1', 'x': '0.0', 'y': '0.0', 'z': '0.1', 'yaw': '0.0'},
        {'name': 'robot2', 'x': '2.0', 'y': '0.0', 'z': '0.1', 'yaw': '1.57'},
        {'name': 'robot3', 'x': '-2.0', 'y': '0.0', 'z': '0.1', 'yaw': '-1.57'}
    ]
    
    ld = LaunchDescription()
    
    # 启动Gazebo
    gazebo_server = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_gazebo_ros, 'launch', 'gzserver.launch.py')
        ),
        launch_arguments={'world': os.path.join(pkg_multi_robot_demo, 'worlds', 'empty.world')}.items()
    )
    
    gazebo_client = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_gazebo_ros, 'launch', 'gzclient.launch.py')
        )
    )
    
    ld.add_action(gazebo_server)
    ld.add_action(gazebo_client)
    
    # 为每个机器人生成节点
    for robot in robots:
        # robot_state_publisher节点
        robot_state_publisher = Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name=f"{robot['name']}_robot_state_publisher",
            namespace=robot['name'],
            output='screen',
            parameters=[{
                'use_sim_time': use_sim_time,
                'robot_description': f"$(xacro /opt/ros/humble/share/turtlebot3_description/urdf/turtlebot3_burger.urdf.xacro)",
                'frame_prefix': f"{robot['name']}/",
            }]
        )
        ld.add_action(robot_state_publisher)
        
        # 在Gazebo中生成机器人实体
        spawn_entity = Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            name=f"{robot['name']}_spawn_entity",
            output='screen',
            arguments=[
                '-entity', robot['name'],
                '-x', robot['x'], '-y', robot['y'], '-z', robot['z'], '-Y', robot['yaw'],
                '-topic', f'/{robot["name"]}/robot_description'
            ]
        )
        ld.add_action(spawn_entity)
    
    return ld