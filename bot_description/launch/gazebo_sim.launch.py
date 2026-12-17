import launch
import launch_ros
from ament_index_python.packages import get_package_share_directory
import os

import launch_ros.parameter_descriptions

def generate_launch_description():
    # obtain pkg share path
    urdf_package_path = get_package_share_directory('bot_description')

    default_xacro_path = os.path.join(urdf_package_path, 'urdf','rainbot/rain_bot.urdf.xacro')
    #default_rviz_path = os.path.join(urdf_package_path, 'config','display_robot_model.rviz')
    default_gazebo_world_path = os.path.join(urdf_package_path, 'world','custom_room.world')
    # declear a varable for urdf for editing
    action_declear_arg_mode_path = launch.actions.DeclareLaunchArgument(
        name='model',
        default_value=str(default_xacro_path),
        description='loaded model file path'
    )
    # obtain content based on path, and upload to robot_state_publisher
    command_result = launch.substitutions.Command(['xacro ',launch.substitutions.LaunchConfiguration('model')])
    robot_description_value = launch_ros.parameter_descriptions.ParameterValue(command_result, value_type=str)

    # assign the content to parameters
    action_robot_state_publisher = launch_ros.actions.Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description':robot_description_value}]
    )

    action_launch_gazebo = launch.actions.IncludeLaunchDescription(
        launch.launch_description_sources.PythonLaunchDescriptionSource(
            [get_package_share_directory('gazebo_ros'),'/launch','/gazebo.launch.py']
        ), launch_arguments=[('world',default_gazebo_world_path),('verbose','true')]
    )

    action_spawn_entity = launch_ros.actions.Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-topic','/robot_description','-entity','rainbot','-x', '0.0',
        '-y', '0.0',
        '-z', '0.3','-timeout', '120'],
        output='screen'
    )
    # action_rviz_node = launch_ros.actions.Node(
    #     package='rviz2',
    #     executable='rviz2',
    #     arguments=('-d' , default_rviz_path)
    # )

    action_spawn_controllers = launch_ros.actions.Node(
        package='controller_manager',
        executable='spawner',
        arguments=[
            'rainbot_joint_state_broadcaster',
            'rainbot_diff_drive_controller',
            '--controller-manager-timeout', '120'
        ],
        output='screen'
    )
    return launch.LaunchDescription([
        action_declear_arg_mode_path,
        action_robot_state_publisher,
        action_launch_gazebo,
        action_spawn_entity,
        action_spawn_controllers,
                # action_rviz_node
    ])