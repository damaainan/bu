from typing import List, Dict, Tuple
import os
import sys

# ANSI 终端颜色代码，用于丰富输出效果
COLORS = {
    "RESET": "\033[0m",
    "BOLD": "\033[1m",
    "YIN": "\033[36m",    # 青色 (少阴)
    "YANG": "\033[37m",   # 白色 (少阳)
    "OLD_YIN": "\033[33m", # 黄色 (老阴)
    "OLD_YANG": "\033[31m" # 红色 (老阳)
}

class Formatter:
    """
    格式化输出类，负责将卦象、演算过程转换为易读的文本。
    """
    def __init__(self, color_enabled: bool = True):
        # 是否启用 ANSI 颜色输出
        self.color_enabled = color_enabled

    def _color(self, text: str, color_key: str) -> str:
        """
        根据配置为文本添加 ANSI 颜色代码。
        """
        if not self.color_enabled:
            return text
        return f"{COLORS.get(color_key, '')}{text}{COLORS['RESET']}"

    def get_yao_symbol(self, yao: int) -> str:
        """
        获取带有特殊标记的爻符号。
        6: 老阴 (- -×), 7: 少阳 (———), 8: 少阴 (- -), 9: 老阳 (—○—)
        """
        if yao == 6:
            return self._color("- -×", "OLD_YIN")
        elif yao == 7:
            return self._color("———", "YANG")
        elif yao == 8:
            return self._color("- -", "YIN")
        elif yao == 9:
            return self._color("—○—", "OLD_YANG")
        return "???"

    def get_simple_symbol(self, yao: int) -> str:
        """
        获取简洁的二进制爻符号。
        """
        if yao in [6, 8]:
            return "- -"
        elif yao in [7, 9]:
            return "———"
        return "???"

    def format_hexagram(self, yao_list: List[int], name: str = "", label: str = "") -> str:
        """
        格式化整个卦象（从下往上绘制）。
        yao_list: 爻的得数列表。
        name: 卦名。
        label: 标签（如“本卦”、“之卦”）。
        """
        lines = []
        if name or label:
            lines.append(f" {name} ({label})" if label else f" {name}")
        
        # 卦象绘制顺序：从上爻（索引 5）到初爻（索引 0）
        yao_labels = ["初", "二", "三", "四", "五", "上"]
        for i in range(5, -1, -1):
            yao = yao_list[i]
            symbol = self.get_yao_symbol(yao)
            # 命名规则：阳爻称“九”，阴爻称“六”
            prefix = "九" if yao in [7, 9] else "六"
            # 特殊位置命名：初爻、上爻在后，二三四五在前
            line_name = f"{yao_labels[i]}{prefix}" if i == 0 or i == 5 else f"{prefix}{yao_labels[i]}"
            lines.append(f"{symbol.ljust(15)} {line_name}")
            
        return "\n".join(lines)

    def format_process(self, process_steps: List[Dict]) -> str:
        """
        将演算过程记录格式化为详细的推演文本。
        """
        lines = ["\n[ 详细推演过程 ]"]
        current_yao = -1
        for step in process_steps:
            if step['yao_idx'] != current_yao:
                current_yao = step['yao_idx']
                lines.append(f"\n【第 {current_yao} 爻】")
            
            # 展示每一变的蓍草变化
            lines.append(
                f"第 {step['change_idx']} 变: {step['initial']} 根 -> 分二: 左{step['left']} 右{step['right']} -> "
                f"挂一 1 -> 揲四: 左余{step['left_rem']} 右余{step['right_rem']} -> "
                f"归奇 {step['take_away']} -> 剩余 {step['final']}"
            )
            
        return "\n".join(lines)

    def format_analysis(self, interpretation: str) -> str:
        """
        格式化“象、数、理”分析文本。
        """
        if not interpretation:
            return ""
        return f"\n[ 深度意向分析 ]\n{interpretation}"

    def format_extra_gua(self, name: str, symbol: str, label: str) -> str:
        """
        格式化展示互卦、旁通卦等。
        """
        # 避免在某些终端编码下因 Unicode 卦符报错
        try:
            # 尝试编码为当前环境编码，如果失败则不显示 symbol
            symbol.encode(sys.stdout.encoding or 'utf-8')
            return f"{label}：{symbol} {name}"
        except (UnicodeEncodeError, AttributeError):
            return f"{label}：{name}"
