import unittest
from dayan.divination import one_yao
from dayan.randomizer import SystemRandomizer

class TestDivination(unittest.TestCase):
    """
    针对大衍筮法核心演算过程的单元测试。
    """
    def test_yao_distribution(self):
        """
        验证单爻生成 (one_yao) 的概率分布是否符合理论预期。
        理论分布概率 (基于大衍筮法算法逻辑)：
        6 (老阴): 1/16 (0.0625)
        7 (少阳): 5/16 (0.3125)
        8 (少阴): 7/16 (0.4375)
        9 (老阳): 3/16 (0.1875)
        """
        randomizer = SystemRandomizer()
        counts = {6: 0, 7: 0, 8: 0, 9: 0}
        n = 10000 # 运行 10000 次测试以获取稳定的统计分布
        for _ in range(n):
            yao = one_yao(randomizer, 1)
            counts[yao] += 1
            
        print(f"\n运行 {n} 次测试后的概率分布情况：")
        for k in sorted(counts.keys()):
            freq = counts[k] / n
            print(f"  爻得数 {k}: {freq:.4f}")
            
        # 基于理论概率大小的断言检查：
        # 频率排序应为：8 > 7 > 9 > 6
        self.assertGreater(counts[8], counts[7])
        self.assertGreater(counts[7], counts[9])
        self.assertGreater(counts[9], counts[6])

if __name__ == "__main__":
    unittest.main()
