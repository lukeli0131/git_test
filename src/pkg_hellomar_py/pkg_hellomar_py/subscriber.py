import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class ListenerNode(Node):
    def __init__(self, name):
        super().__init__(name)
        
        # 1. 创建订阅者 (订阅的话题名必须也是 'chatter')
        # 收到消息后，去执行 listener_callback
        self.subscription = self.create_subscription(
            String, 
            'chatter', 
            self.listener_callback, 
            10)

    def listener_callback(self, msg):
        # 2. 收到消息后，把内容打印出来
        self.get_logger().info(f'收到: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)
    # 注意这里的节点名字叫 'listener_node'
    node = ListenerNode("listener_node")
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        print("订阅者正在清理并退出...")
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == '__main__':
    main()