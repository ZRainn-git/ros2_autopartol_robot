from unittest import result

from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator
import rclpy

def main():
    rclpy.init()
    nav = BasicNavigator() #Node
    nav.waitUntilNav2Active() #wait until nav comes active

    goal_poses = [] #record multiple goal poses, to nav to

    goal_pose = PoseStamped() #Create init_pose
    goal_pose.header.frame_id = 'map'  #Giving value of id
    goal_pose.header.stamp = nav.get_clock().now().to_msg() #Giving value of time
    goal_pose.pose.position.x = 2.0  #setting pose and orientation
    goal_pose.pose.position.y = 1.0
    goal_pose.pose.orientation.w = 1.0
    goal_poses.append(goal_pose)

    goal_pose = PoseStamped() #Create init_pose
    goal_pose.header.frame_id = 'map'  #Giving value of id
    goal_pose.header.stamp = nav.get_clock().now().to_msg() #Giving value of time
    goal_pose.pose.position.x = 0.0  #setting pose and orientation
    goal_pose.pose.position.y = 1.0
    goal_pose.pose.orientation.w = 1.0
    goal_poses.append(goal_pose)

    goal_pose = PoseStamped() #Create init_pose
    goal_pose.header.frame_id = 'map'  #Giving value of id
    goal_pose.header.stamp = nav.get_clock().now().to_msg() #Giving value of time
    goal_pose.pose.position.x = 0.0  #setting pose and orientation
    goal_pose.pose.position.y = 0.0
    goal_pose.pose.orientation.w = 1.0
    goal_poses.append(goal_pose)

    nav.followWaypoints(goal_poses)
    while not nav.isTaskComplete():
        feedback = nav.getFeedback()
        nav.get_logger().info(f'Current Waypoint: {feedback.current_waypoint}')
        #nav.cancelTask()
    result = nav.getResult()
    nav.get_logger().info(f'Nav Result: {result}')



    #rclpy.spin(nav)
    #rclpy.shutdown() #spin is included in goToPose
