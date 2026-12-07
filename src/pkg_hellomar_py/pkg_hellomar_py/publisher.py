import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class TalkerNode(Node):
    def __init__(self, name):
        super().__init__(name)
        
        # 1. 创建发布者 (话题名为 'chatter'，队列长度为 10)
        self.publisher_ = self.create_publisher(String, 'chatter', 10)
        
        # 2. 创建定时器，每 0.5 秒触发一次 timer_callback
        self.timer = self.create_timer(0.5, self.timer_callback)

    def timer_callback(self):
        # 3. 构造消息并发布
        msg = String()
        msg.data = 'Hello World from Publisher!'
        
        self.publisher_.publish(msg)
        self.get_logger().info(f'发布: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)
    # 注意这里的节点名字叫 'talker_node'
    node = TalkerNode("talker_node")
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        print("发布者正在清理并退出...")
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == '__main__':
    main()