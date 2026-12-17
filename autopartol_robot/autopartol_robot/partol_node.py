import rclpy
from geometry_msgs.msg import PoseStamped, Pose
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
from tf2_ros import TransformListener,Buffer
from tf_transformations import euler_from_quaternion,quaternion_from_euler
from rclpy.node import Node
import math
import rclpy.time
from rclpy.duration import Duration
from autopartol_interfaces.srv import SpeechText
from sensor_msgs.msg import Image #msg interface
from cv_bridge import CvBridge #translate image formate
import cv2 #save image

class PartolNode(BasicNavigator):
    def __init__(self, node_name='partol_node'):
        super().__init__(node_name)
        #declear parameters
        self.declare_parameter('initial_point',[0.0, 0.0, 0.0]) #inital point
        self.declare_parameter('target_point',[0.0, 0.0, 0.0, 1.0, 1.0, 1.57]) #target point
        self.declare_parameter('image_save_path','') #default to local dir
        #create varables
        self.inital_point_ = self.get_parameter('initial_point').value
        self.target_point_ = self.get_parameter('target_point').value
        self.image_save_path_ = self.get_parameter('image_save_path').value
        #define buffer and listener
        self.buffer = Buffer()
        self.Listener_ = TransformListener(self.buffer,self)
        #define audio service client
        self.speech_client_ = self.create_client(SpeechText,'speech_text')
        #define subscriber to subscribe to image
        self.cv_bridge_ = CvBridge()
        self.latest_img_ = None
        self.img_sub_ = self.create_subscription(Image,'/camera_sensor/image_raw',self.img_callback,1)

    def img_callback(self,msg):
        self.latest_img_ = msg

    def record_img(self):
        if self.latest_img_ is not None:
            pose = self.get_current_pose()
            cv_image = self.cv_bridge_.imgmsg_to_cv2(self.latest_img_) #bgr formate (sim runs rgb)
            cv2.imwrite(f'{self.image_save_path_}img_{pose.translation.x:3.2f}_{pose.translation.y:3.2f}.png',
                cv_image)


    def get_pose_by_xyyaw(self,x,y,yaw):
        '''
        return a PoseStamped subject
        '''
        pose = PoseStamped()
        pose.header.frame_id = 'map'
        pose.pose.position.x = x
        pose.pose.position.y = y
        # quat in order of xyzw
        quat = quaternion_from_euler(0,0,yaw)
        pose.pose.orientation.x = quat[0]
        pose.pose.orientation.y = quat[1]
        pose.pose.orientation.z = quat[2]
        pose.pose.orientation.w = quat[3]
        return pose


    def init_robot_pose(self):
        '''
        initalize robot posture
        '''
        #obtain newest initial point values
        self.inital_point_ = self.get_parameter('initial_point').value 
        #input inital point in get pose function to obtain pose and assign to set pose
        init_pose = self.get_pose_by_xyyaw(self.inital_point_[0],self.inital_point_
        [1],self.inital_point_[2])  
        self.setInitialPose(init_pose) #sub in pose varibles
        self.waitUntilNav2Active() #wait until nav avilable


    def get_target_points(self):
        '''
        get target point from parameters
        '''
        points = []
        #obtain newest target point values
        self.target_points_ = self.get_parameter('target_point').value
        for index in range(int(len(self.target_points_)/3)):
            x = self.target_point_[index*3]
            y = self.target_point_[index*3+1]
            yaw = self.target_point_[index*3+2]
            points.append([x,y,yaw])
            self.get_logger().info(f'obtained target point{index}->{x},{y},{yaw}')
        return points


    def nav_to_pose(self,target_point):
        '''
        navitage to target point
        '''
        self.goToPose(target_point)
        while not self.isTaskComplete():
            feedback = self.getFeedback()
            self.get_logger().info(f'Distance Remaining: {feedback.distance_remaining}')
            #nav.cancelTask()
        result = self.getResult()
        self.get_logger().info(f'Nav Result: {result}')


    def get_current_pose(self):
        '''
        obtain current robot location
        '''
        while rclpy.ok():
            try:
                result = self.buffer.lookup_transform('map','base_footprint',
                            rclpy.time.Time(seconds=0),Duration(seconds=1.0))
                transform = result.transform
                # self.get_logger().info(f'translation {transform.translation}')
                # self.get_logger().info(f'rotation {transform.rotation}')
                # rotation_euler = euler_from_quaternion([
                #     transform.rotation.x,
                #     transform.rotation.y,
                #     transform.rotation.z,
                #     transform.rotation.w])
                # self.get_logger().info(f'RPY {rotation_euler}')
                return transform
            except Exception as e:
                self.get_logger().warn(f'cannot obtain, reason:{str(e)}')

    def speech_text(self,text):
        '''
        call service to generate voice
        '''
        while not self.speech_client_.wait_for_service(timeout_sec=1.0):
            self.get_logger().info(f'waiting for audio service to come online')
        request = SpeechText.Request()
        request.text = text
        future = self.speech_client_.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        if future.result() is not None:
            response = future.result()
            if response.result:
                self.get_logger().info('audio generated')
            else:
                self.get_logger().warn('audio generated failed')
        else:
            self.get_logger().info('service response failed')




def main():
    rclpy.init()
    partol = PartolNode() #Node
    partol.speech_text('initializeing position')
    partol.init_robot_pose()
    partol.speech_text('initialized position')

    while rclpy.ok():
        points = partol.get_target_points()
        for point in points:
            x,y,yaw = point[0],point[1],point[2]
            target_pose = partol.get_pose_by_xyyaw(x,y,yaw)
            partol.speech_text(f'going to {x},{y} target point')
            partol.nav_to_pose(target_pose)
            partol.speech_text(f'arrived at {x},{y} target point, recording image')
            partol.record_img()
            partol.speech_text(f'recorded image at{x},{y}')


    rclpy.shutdown()