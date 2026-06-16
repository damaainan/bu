from typing import List, Dict, Tuple
import os
import sys

# ANSI 终端颜色代码
COLORS = {
    "RESET": "\033[0m",
    "BOLD": "\033[1m",
    "YIN": "\033[36m",     # 青色 (少阴)
    "YANG": "\033[37m",    # 白色 (少阳)
    "OLD_YIN": "\033[33m", # 黄色 (老阴)
    "OLD_YANG": "\033[31m",# 红色 (老阳)
    "GREEN": "\033[32m",   # 绿色 (吉/得位/得中)
    "RED": "\033[31m",     # 红色 (凶/失位)
    "CYAN": "\033[36m",    # 青色 (中性)
    "YELLOW": "\033[33m",  # 黄色 (警示)
    "MAGENTA": "\033[35m", # 品红 (卦符)
    "WHITE": "\033[37m",   # 白色 (默认)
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

    def format_hexagram(self, yao_list: List[int], name: str = "", label: str = "",
                         symbol: str = "") -> str:
        """
        格式化整个卦象（从下往上绘制）。
        yao_list: 爻的得数列表。
        name: 卦名（如"乾为天"）。
        label: 标签（如"本卦"、"之卦"）。
        symbol: Unicode 卦符（如"䷀"），会被着色并添加左右空格。
        """
        lines = []
        if name:
            # 有 Unicode 卦符时：着色并左右加空格；无卦符时：普通名称
            sym_display = ""
            if symbol:
                try:
                    symbol.encode(sys.stdout.encoding or 'utf-8')
                    sym_display = self._color(f" {symbol} ", "MAGENTA")
                except (UnicodeEncodeError, AttributeError):
                    sym_display = f" {symbol} " if symbol else ""
            name_part = f"{sym_display} {name}" if sym_display else f" {name}"
            label_part = f" ({label})" if label else ""
            lines.append(f"{name_part}{label_part}")

        # 卦象绘制顺序：从上爻（索引 5）到初爻（索引 0）
        yao_labels = ["初", "二", "三", "四", "五", "上"]
        for i in range(5, -1, -1):
            yao = yao_list[i]
            sym = self.get_yao_symbol(yao)
            # 命名规则：阳爻称"九"，阴爻称"六"
            prefix = "九" if yao in [7, 9] else "六"
            line_name = f"{yao_labels[i]}{prefix}" if i == 0 or i == 5 else f"{prefix}{yao_labels[i]}"
            lines.append(f"  {sym.ljust(12)} {line_name}")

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
        """格式化展示互卦、旁通卦等，卦符着色。"""
        try:
            symbol.encode(sys.stdout.encoding or 'utf-8')
            colored_sym = self._color(symbol, "MAGENTA")
            return f"{label}：{colored_sym} {name}"
        except (UnicodeEncodeError, AttributeError):
            return f"{label}：{name}"

    def format_full_interpretation(self, interpretation: dict) -> str:
        """
        格式化综合解读（意象 + 白话 + 领域建议）。
        interpretation: generate_interpretation() 返回的结构化字典。
        """
        lines = []
        if not interpretation:
            return ""

        # ── 1. 上下卦意象 ──
        upper = interpretation.get("trigram_upper", {})
        lower = interpretation.get("trigram_lower", {})
        if upper and lower:
            lines.append(f"\n[ 卦象构成 ]")
            lines.append(f"  上卦 {upper.get('name', '?')}：{upper.get('imagery', '')}")
            lines.append(f"  下卦 {lower.get('name', '?')}：{lower.get('imagery', '')}")

        # ── 2. 意象解读 ──
        imagery = interpretation.get("imagery", {})
        if imagery:
            lines.append(f"\n[ 意象解读 ]")
            if imagery.get("combined"):
                lines.append(f"  ▸ 组合意象：{imagery['combined']}")
            if imagery.get("nature"):
                lines.append(f"  ▸ 自然之象：{imagery['nature']}")
            if imagery.get("human_affairs"):
                lines.append(f"  ▸ 人事之象：{imagery['human_affairs']}")
            if imagery.get("core_quality"):
                lines.append(f"  ▸ 核心品质：{imagery['core_quality']}")

        # ── 3. 动爻意象分析（着色状态）──
        moving = interpretation.get("moving_analysis", [])
        if moving:
            lines.append(f"\n[ 动爻详解 ]")
            for m in moving:
                parts = [f"  ▸ {m.get('yao_name', '?')}"]
                # 得位/失位：绿色/红色
                if m.get("dang_wei"):
                    dang = self._color(" ✔ 得位", "GREEN")
                else:
                    dang = self._color(" ✘ 失位", "RED")
                # 得中/失中：绿色/红色
                if m.get("de_zhong"):
                    zhong = self._color(" ✔ 得中", "GREEN")
                else:
                    zhong = self._color(" ✘ 失中", "RED")
                # 相应/无应：绿色/黄色
                if m.get("xiang_ying"):
                    ying = self._color(" ✔ 相应", "GREEN")
                else:
                    ying = self._color(" — 无应", "YELLOW")
                parts.append(f"[{dang}|{zhong}|{ying}]")
                if m.get("position"):
                    parts.append(f"　位象：{m['position']}")
                if m.get("position_advice"):
                    parts.append(f"　建议：{m['position_advice']}")
                lines.append(" ".join(parts))

        # ── 4. 本卦之变过程意象 ──
        if interpretation.get("process_imagery"):
            lines.append(f"\n[ 变化趋势 ]")
            lines.append(f"  {interpretation['process_imagery']}")

        # ── 5. 通俗解释 ──
        if interpretation.get("plain_explanation"):
            lines.append(f"\n[ 白话解读 ]")
            lines.append(f"  {interpretation['plain_explanation']}")

        # ── 6. 领域定向建议 ──
        domain_advice = interpretation.get("domain_advice", {})
        domain_names = interpretation.get("domain_names", [])
        if domain_advice and domain_names:
            lines.append(f"\n[ 领域建议 ]")
            for domain, advice in domain_advice.items():
                dname = ""
                for i, d in enumerate(interpretation.get("domains", [])):
                    if d == domain and i < len(domain_names):
                        dname = domain_names[i]
                        break
                if not dname:
                    dname = domain
                lines.append(f"  【{dname}】{advice}")
        elif interpretation.get("domains"):
            lines.append(f"\n[ 领域分类 ]")
            lines.append(f"  问题未明确分类，以下为通用卦象参考")

        return "\n".join(lines)
