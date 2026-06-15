from typing import List, Tuple, Dict, Optional, Callable
from .randomizer import Randomizer, get_randomizer

class DivinationProcess:
    """
    记录占卜过程中的每一个步骤，用于详细模式下的输出。
    """
    def __init__(self):
        self.steps = []

    def record(self, yao_idx, change_idx, initial, left, right, gua_yi, left_rem, right_rem, take_away, final):
        """
        记录单次“变”的详细数据。
        """
        self.steps.append({
            "yao_idx": yao_idx,      # 哪一爻 (1-6)
            "change_idx": change_idx, # 第几变 (1-3)
            "initial": initial,      # 初始蓍草数
            "left": left,            # 左手堆数量
            "right": right,          # 右手堆数量
            "gua_yi": gua_yi,        # 挂一的数量 (通常为1)
            "left_rem": left_rem,    # 左堆揲四余数
            "right_rem": right_rem,  # 右堆揲四余数
            "take_away": take_away,  # 本变取走的蓍草总数
            "final": final           # 本变后剩余蓍草数
        })

def one_yao(randomizer: Randomizer, yao_idx: int, process: Optional[DivinationProcess] = None) -> int:
    """
    通过“三变”生成一个爻（得数为 6, 7, 8, 或 9）。
    """
    # 大衍之数五十，其用四十有九
    remaining = 49
    for i in range(3):
        initial_remaining = remaining
        # 1. 分而为二：随机分为左右两堆，象征天、地
        left, right = randomizer.get_split(remaining)
        
        # 2. 挂一以象三：从右堆取出一根，挂在左手小指间，象征人
        gua_yi = 1
        right_after_gua = right - gua_yi
        
        # 3. 揲之以四：左右堆分别以四根为一组进行排列，象征四季
        left_rem = left % 4
        if left_rem == 0: left_rem = 4 # 若整除，则余数取4
        
        right_rem = right_after_gua % 4
        if right_rem == 0: right_rem = 4 # 同上
        
        # 4. 归奇于扐：将挂一及两堆的余数合在一起，放在一旁
        take_away = gua_yi + left_rem + right_rem
        remaining -= take_away
        
        if process:
            process.record(yao_idx, i + 1, initial_remaining, left, right, gua_yi, left_rem, right_rem, take_away, remaining)
            
    # 三变之后，剩余蓍草数除以4，得到 6/7/8/9
    return remaining // 4

def perform_divination(random_source: str = "system", manual_callback: Optional[Callable] = None) -> Tuple[List[int], List[int], List[int], DivinationProcess]:
    """
    执行完整的“十有八变”演算过程，生成本卦和变卦。
    返回: (本卦爻列表, 变卦爻列表, 动爻位置列表, 演算过程记录)
    """
    randomizer = get_randomizer(random_source, manual_callback)
    ben_gua = []
    process = DivinationProcess()
    
    # 连续生成六个爻，顺序为从下往上（初爻到上爻）
    for i in range(6):
        yao = one_yao(randomizer, i + 1, process)
        ben_gua.append(yao)
        
    # 计算变卦和动爻位置
    # 变卦规则：6(老阴)→7, 9(老阳)→8, 7/8 不变
    BIAN_MAP = {6: 7, 7: 7, 8: 8, 9: 8}
    bian_gua = [BIAN_MAP[y] for y in ben_gua]
    moving_positions = [i for i, y in enumerate(ben_gua) if y in (6, 9)]
            
    return ben_gua, bian_gua, moving_positions, process
