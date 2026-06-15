import random
import secrets

class Randomizer:
    """
    随机源抽象基类，定义了蓍草分堆的通用接口。
    """
    def get_split(self, total):
        """
        将 'total' 根蓍草分成左右两堆（分二）。
        每堆必须至少有 1 根蓍草。
        返回: (左堆根数, 右堆根数)
        """
        raise NotImplementedError

class SystemRandomizer(Randomizer):
    """
    系统伪随机实现，使用 Python 标准库的 random 模块。
    适用于日常测试和普通占卜场景。
    """
    def get_split(self, total):
        if total < 2:
            return total, 0 # 大衍筮法流程中不应出现此情况
        # 随机产生左手堆数量，范围在 [1, total-1]
        left = random.randint(1, total - 1)
        right = total - left
        return left, right

class SecretsRandomizer(Randomizer):
    """
    真随机实现，使用操作系统熵源（secrets 模块）。
    适用于对随机性要求较高的正式占卜场景。
    """
    def get_split(self, total):
        if total < 2:
            return total, 0
        # secrets.randbelow(n) 返回 [0, n) 之间的随机整数
        # 我们需要 [1, total-1]，即 [0, total-2] + 1
        left = secrets.randbelow(total - 1) + 1
        right = total - left
        return left, right

class ManualRandomizer(Randomizer):
    """
    手动输入模式，允许用户真实操作物理蓍草后输入分堆结果。
    完全模拟物理操作过程。
    """
    def __init__(self, input_callback=None):
        # 允许注入自定义的输入回调函数（如用于 GUI 或单元测试）
        self.input_callback = input_callback or self._default_input

    def _default_input(self, total, prompt):
        """
        默认的命令行输入处理。
        """
        while True:
            try:
                val = int(input(f"{prompt} (范围: 1-{total-1}): "))
                if 1 <= val <= total - 1:
                    return val
                print(f"输入错误：请输入 1 到 {total-1} 之间的整数。")
            except ValueError:
                print("输入错误：请输入有效的整数。")

    def get_split(self, total):
        # 模拟“分而为二”
        left = self.input_callback(total, "请输入左手堆的蓍草数量")
        right = total - left
        return left, right

def get_randomizer(source_type="system", manual_callback=None):
    """
    工厂函数，根据配置返回对应的随机源实例。
    """
    if source_type == "secrets":
        return SecretsRandomizer()
    elif source_type == "manual":
        return ManualRandomizer(manual_callback)
    else:
        return SystemRandomizer()
