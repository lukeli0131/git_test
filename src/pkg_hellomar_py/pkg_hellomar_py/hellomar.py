import rclpy
from rclpy.node import Node

"""
创建一个HelloMar节点，初始化时输出“hello mar”日志
"""
class HelloMarNode(Node):
    def __init__(self, name):
        super().__init__(name)
        
        # 1. 在初始化里，创建一个定时器
        # 参数1：0.5秒的周期
        # 参数2：时间到了之后，去执行 self.timer_callback 这个函数
        self.timer = self.create_timer(0.5, self.timer_callback)

    # 2. 定义你要周期执行的函数（回调函数）
    # 注意：这个函数里千万不要写死循环和长 sleep
    def timer_callback(self):
        # ROS2日志输出
        self.get_logger().info("Hello Mar")

def main(args=None):
    rclpy.init(args=args)
    
    # 此时 __init__ 会瞬间执行完毕，因为里面只有一个创建定时器的动作
    node = HelloMarNode("hellomar_node")
    
    try:
        # 3. spin 正式接管！
        # 它会在后台默默等待，只要定时器时间到了（0.5s），它就会去调用 timer_callback
        rclpy.spin(node) 
    except KeyboardInterrupt:
        print("已中断")
        pass
    finally:
        print("正在清理并退出...")
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
        print("已退出...")

if __name__ == '__main__':
    main()