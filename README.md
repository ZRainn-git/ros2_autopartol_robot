# Autonomous Patrol Robot Based on ROS 2 and Navigation 2

## 1. Project Overview

This project implements an autonomous patrol robot in a simulation environment using ROS 2 and Navigation 2 (Nav2).

The robot autonomously navigates between multiple predefined waypoints in a continuous patrol loop. Upon reaching each waypoint, the robot announces its arrival through text-to-speech (TTS), captures a real-time image using its onboard camera, and saves the image locally.

The ROS 2 packages included in this project are:

- `fishbot_description`: Robot description files and simulation configurations.
- `fishbot_navigation2`: Robot navigation configurations.
- `fishbot_application`: Python-based robot navigation applications.
- `fishbot_application_cpp`: C++-based robot navigation applications.
- `autopatrol_interfaces`: Custom interfaces for autonomous patrol operations.
- `autopatrol_robot`: Implementation of the autonomous patrol application.

## 2. Getting Started

### Development Environment

- Operating System: Ubuntu 22.04
- ROS Distribution: ROS 2 Humble

### 2.1 Installation

This project uses SLAM Toolbox for mapping, Navigation 2 for autonomous navigation, Gazebo for simulation, and ros2_control for motion control.

Install the following dependencies before building the project.

**1. Install SLAM and Navigation 2**

```bash
sudo apt install ros-$ROS_DISTRO-nav2-bringup ros-$ROS_DISTRO-slam-toolbox
```

**2. Install simulation-related packages**

```bash
sudo apt install ros-$ROS_DISTRO-robot-state-publisher ros-$ROS_DISTRO-joint-state-publisher ros-$ROS_DISTRO-gazebo-ros-pkgs ros-$ROS_DISTRO-ros2-controllers ros-$ROS_DISTRO-xacro
```

**3. Install speech synthesis and supporting dependencies**

```bash
sudo apt install python3-pip -y
sudo apt install espeak-ng -y
sudo pip3 install espeakng
sudo apt install ros-$ROS_DISTRO-tf-transformations
sudo pip3 install transforms3d
```

### 2.2 Build and Run

After installing the required dependencies, use `colcon` to build the ROS 2 workspace.

**Build the workspace**

```bash
colcon build
```

**Launch the Gazebo simulation**

```bash
source install/setup.bash
ros2 launch fishbot_description gazebo_sim.launch.py
```

**Launch the navigation system**

```bash
source install/setup.bash
ros2 launch fishbot_navigation2 navigation2.launch.py
```

**Launch the autonomous patrol application**

```bash
source install/setup.bash
ros2 launch autopatrol_robot autopatrol.launch.py
```

## 3. Authors & Acknowledgments

- **Rain(Yanzhi) Zhao** — Project implementation, configuration, integration, debugging, and testing. [Github](https://github.com/ZRainn-git)
- **FishROS** — Original tutorial, reference implementation, and educational resources.

This project was developed as part of my independent study of ROS 2 and autonomous robotic systems, following the FishROS ROS 2 tutorials.

The original tutorial and reference implementation are credited to FishROS. This repository documents my own implementation, learning process, and practical experience in robot simulation, autonomous navigation, and application development.
