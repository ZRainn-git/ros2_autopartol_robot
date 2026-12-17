from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator
import rclpy

def main():
    rclpy.init()
    nav = BasicNavigator() #Node
    init_pose = PoseStamped() #Create init_pose
    init_pose.header.frame_id = 'map'  #Giving value of id
    init_pose.header.stamp = nav.get_clock().now().to_msg() #Giving value of time
    init_pose.pose.position.x = 0.0  #setting pose and orientation
    init_pose.pose.position.y = 0.0
    init_pose.pose.orientation.w = 1.0
    nav.setInitialPose(init_pose) #sub in pose varibles
    nav.waitUntilNav2Active() #wait until nav comes active
    rclpy.spin(nav)
    rclpy.shutdown()


