# Autonomous Patrol Robot Based on ROS 2 and Navigation 2

## 1. Project Overview

This project implements an autonomous patrol robot in a simulation environment using ROS 2 and Navigation 2 (Nav2).

The robot autonomously navigates between multiple predefined waypoints in a continuous patrol loop. Upon reaching each waypoint, the robot announces its arrival through text-to-speech (TTS), captures a real-time image using its onboard camera, and saves the image locally.

### Key Features

- Autonomous multi-waypoint navigation.
- Continuous patrol execution.
- Configurable initial pose and target waypoints.
- Automatic robot localization.
- Text-to-speech voice announcements.
- Camera image acquisition and local image storage.
- Custom ROS 2 service interfaces.
- Gazebo simulation and visualization in RViz2.

### Package Structure

The ROS 2 packages included in this project are:

| Package | Description |
|---|---|
| `bot_description` | Robot description files, URDF/Xacro models, and simulation configurations. |
| `bot_navigation2` | Robot localization and autonomous navigation configurations. |
| `bot_application` | Python-based robot navigation applications. |
| `autopartol_interfaces` | Custom service interfaces for autonomous patrol operations. |
| `autopartol_robot` | Implementation of the autonomous patrol application, including navigation, speech synthesis, and image acquisition. |

## 2. Development Environment

- Operating System: Ubuntu 22.04 (WSL2)
- ROS Distribution: ROS 2 Humble
- Programming Language: Python 3
- Simulation: Gazebo
- Visualization: RViz2
- Navigation: Navigation 2
- Mapping: SLAM Toolbox
- Motion Control: ros2_control
- Computer Vision: OpenCV and cv_bridge
- Speech Synthesis: eSpeak NG

## 3. Installation

This project uses SLAM Toolbox for mapping, Navigation 2 for autonomous navigation, Gazebo for simulation, and ros2_control for motion control.

Install the following dependencies before building the project.

### 3.1 SLAM and Navigation

```bash
sudo apt install ros-$ROS_DISTRO-nav2-bringup \
                 ros-$ROS_DISTRO-slam-toolbox
```

### 3.2 Simulation and Motion Control

```bash
sudo apt install ros-$ROS_DISTRO-robot-state-publisher \
                 ros-$ROS_DISTRO-joint-state-publisher \
                 ros-$ROS_DISTRO-gazebo-ros-pkgs \
                 ros-$ROS_DISTRO-gazebo-ros2-control \
                 ros-$ROS_DISTRO-ros2-controllers \
                 ros-$ROS_DISTRO-xacro
```

### 3.3 Speech Synthesis

```bash
sudo apt install python3-pip -y
sudo apt install espeak-ng -y
sudo pip3 install espeakng
```

### 3.4 Coordinate Transformations

```bash
sudo apt install ros-$ROS_DISTRO-tf-transformations
sudo pip3 install transforms3d
```

### 3.5 Computer Vision and Image Processing

```bash
sudo apt install python3-opencv \
                 ros-$ROS_DISTRO-cv-bridge
```

## 4. Build and Run

### 4.1 Build the Workspace

Navigate to the root directory of the ROS 2 workspace and build the packages:

```bash
colcon build
source install/setup.bash
```

### 4.2 Launch the Gazebo Simulation

Open a terminal and run:

```bash
source install/setup.bash
ros2 launch bot_description gazebo_sim.launch.py
```

### 4.3 Launch the Navigation System

Open a new terminal and run:

```bash
source install/setup.bash
ros2 launch bot_navigation2 navigation2.launch.py
```

### 4.4 Launch the Autonomous Patrol Application

Open another terminal and run:

```bash
source install/setup.bash
ros2 launch autopartol_robot autopartol.launch.py
```

## 5. System Workflow

The autonomous patrol application follows the workflow below:

```text
Initialize Robot Pose
        |
        v
Wait for Nav2 Activation
        |
        v
Load Target Waypoints
        |
        v
Navigate to Target Waypoint
        |
        v
Announce Arrival
        |
        v
Capture Camera Image
        |
        v
Save Image Locally
        |
        v
Navigate to Next Waypoint
        |
        v
Repeat Patrol Cycle
```

## 6. Demonstration

Simulation demonstration videos and screenshots will be added to this repository.

## 7. Authors & Acknowledgments

- **Rain(Yanzhi) Zhao** — Project implementation, configuration, integration, debugging, and testing. [Github](https://github.com/ZRainn-git)
- **FishROS** — Original tutorial, reference implementation, and educational resources.

This project was developed as part of my independent study of ROS 2 and autonomous robotic systems, following the FishROS ROS 2 tutorials.

The original tutorial and reference implementation are credited to FishROS. This repository documents my own implementation, learning process, and practical experience in robot simulation, autonomous navigation, and application development.
