import argparse
import sys
import os
from .divination import perform_divination
from .hexagram_db import HexagramDB
from .formatter import Formatter
from .analyzer import GuaAnalyzer
from .config import Config
from .history import History
from .interpreter import generate_interpretation, get_domain_advice_summary

# 朱熹《易学启蒙》解卦规则：根据变爻数量决定参考内容
# 爻位名称映射（索引 0~5 对应初爻到上爻）
YAO_POSITION_NAMES = ["初", "二", "三", "四", "五", "上"]

def get_yao_name(yao_val, pos_idx):
    """
    获取爻位全称，如"初九"、"六二"、"上九"等。
    阳爻(7/9)称"九"，阴爻(6/8)称"六"。
    """
    yin_yang = "九" if yao_val in (7, 9) else "六"
    pos_name = YAO_POSITION_NAMES[pos_idx]
    if pos_idx == 0:
        return f"初{yin_yang}"
    elif pos_idx == 5:
        return f"上{yin_yang}"
    else:
        return f"{yin_yang}{pos_name}"

def apply_zhu_xi_rules(ben_data, bian_data, ben_yao, bian_yao, moving_pos, formatter):
    """
    实现朱熹《易学启蒙》的七种解卦规则，返回解读文本。
    """
    n = len(moving_pos)
    lines = []

    if n == 0:
        # 规则一：六爻皆不变 → 参考本卦卦辞
        lines.append(f"无变爻 → 参考本卦【{ben_data['name']}】卦辞：")
        lines.append(f"  {ben_data['judgment']}")
        lines.append(f"  象曰：{ben_data['images']}")

    elif n == 1:
        # 规则二：一爻变 → 以本卦变爻爻辞为主
        pos = moving_pos[0]
        name = get_yao_name(ben_yao[pos], pos)
        lines.append(f"变爻：{name}")
        lines.append(f"本卦【{ben_data['name']}】{name}爻辞：")
        lines.append(f"  {ben_data['yao_texts'][pos]}")

    elif n == 2:
        # 规则三：二爻变 → 以本卦二变爻爻辞为主，以上爻为要
        sorted_pos = sorted(moving_pos)
        lines.append(f"变爻位置：{', '.join([get_yao_name(ben_yao[p], p) for p in sorted_pos])}")
        lines.append(f"本卦【{ben_data['name']}】变爻爻辞（以上爻为要）：")
        for pos in sorted_pos:
            name = get_yao_name(ben_yao[pos], pos)
            marker = " ← 主" if pos == sorted_pos[-1] else ""
            lines.append(f"  {name}：{ben_data['yao_texts'][pos]}{marker}")

    elif n == 3:
        # 规则四：三爻变 → 参考本卦与之卦卦辞，以本卦为主
        lines.append(f"三爻变动 → 参考本卦与之卦卦辞（以本卦为主）：")
        lines.append(f"本卦【{ben_data['name']}】卦辞：{ben_data['judgment']}")
        lines.append(f"之卦【{bian_data['name']}】卦辞：{bian_data['judgment']}")

    elif n == 4:
        # 规则五：四爻变 → 参考之卦中二不变爻爻辞，以下爻为主
        stable = [i for i in range(6) if i not in moving_pos]
        stable_sorted = sorted(stable)
        lines.append(f"四爻变动 → 参考之卦【{bian_data['name']}】不变爻爻辞（以下爻为主）：")
        for pos in stable_sorted:
            name = get_yao_name(bian_yao[pos], pos)
            marker = " ← 主" if pos == stable_sorted[0] else ""
            lines.append(f"  {name}：{bian_data['yao_texts'][pos]}{marker}")

    elif n == 5:
        # 规则六：五爻变 → 参考之卦中唯一不变爻爻辞
        stable = [i for i in range(6) if i not in moving_pos]
        pos = stable[0]
        name = get_yao_name(bian_yao[pos], pos)
        lines.append(f"五爻变动 → 参考之卦【{bian_data['name']}】唯一不变爻：")
        lines.append(f"  {name}：{bian_data['yao_texts'][pos]}")

    elif n == 6:
        # 规则七：六爻皆变 → 参考之卦卦辞（乾坤特殊：参考用九/用六）
        ben_binary = "".join(['1' if y in (7, 9) else '0' for y in ben_yao])
        if ben_binary == "111111":
            lines.append("六爻皆变（乾卦）→ 参考用九：")
            lines.append("  用九：见群龙无首，吉。")
        elif ben_binary == "000000":
            lines.append("六爻皆变（坤卦）→ 参考用六：")
            lines.append("  用六：利永贞。")
        else:
            lines.append(f"六爻皆变 → 参考之卦【{bian_data['name']}】卦辞：")
            lines.append(f"  {bian_data['judgment']}")

    return "\n".join(lines)

def parse_args():
    """
    解析命令行参数。
    """
    parser = argparse.ArgumentParser(description="大衍筮法 Python 模拟器 - 体验中国传统占卜的智慧")
    parser.add_argument("-m", "--manual", action="store_true", help="启用手动分堆模式 (交互式输入)")
    parser.add_argument("-v", "--verbose", action="store_true", help="详细模式：显示每一步蓍草的变化过程")
    parser.add_argument("-q", "--question", type=str, help="本次占卜所问之事")
    parser.add_argument("-s", "--random-source", type=str,
                        choices=["system", "secrets", "manual"],
                        help="随机源类型 (system=伪随机, secrets=系统熵源真随机, manual=手动分堆)")
    return parser.parse_args()

def main():
    """
    CLI 程序主入口。
    """
    args = parse_args()
    
    # 加载用户配置
    config = Config()
    
    # 初始化数据库、格式化器和历史记录
    db = HexagramDB()
    color_enabled = config.get("output.color", True)
    formatter = Formatter(color_enabled=color_enabled)
    history = History(config.get("history.log_file", None))
    
    # 1. 打印欢迎界面
    print("\n" + "=" * 40)
    print("      《大衍筮法》 Python 模拟器")
    print("=" * 40 + "\n")
    
    # 如果指定了问题，先打印问题
    if args.question:
        print(f"问：{args.question}\n")
    
    # 2. 执行演算 (十八变过程)
    # 优先级: -m(--manual) > -s(--random-source) > 配置文件 > 默认 system
    random_source = config.get("random.source", "system")
    if args.random_source:
        source = args.random_source
    elif args.manual:
        source = "manual"
    else:
        source = random_source
    ben_yao, bian_yao, moving_pos, process = perform_divination(source)
    
    # 3. 在数据库中查询演算结果 (本卦和之卦的数据)
    ben_data = db.lookup(ben_yao)
    bian_data = db.lookup(bian_yao)
    
    # 获取互卦和旁通卦
    hu_lines = GuaAnalyzer.get_hu_gua_lines(ben_yao)
    hu_data = db.lookup(hu_lines)
    pang_lines = GuaAnalyzer.get_pang_tong_lines(ben_yao)
    pang_data = db.lookup(pang_lines)
    
    # 4. 格式化并打印卦象结果
    # 打印本卦（带着色卦符）
    print(formatter.format_hexagram(ben_yao, ben_data['name'], "本卦", ben_data['symbol']))

    # 打印互卦和旁通卦（紧凑显示）
    print(f"\n{formatter.format_extra_gua(hu_data['name'], hu_data['symbol'], '【互卦】')} | "
          f"{formatter.format_extra_gua(pang_data['name'], pang_data['symbol'], '【旁通】')}")

    # 如果有变爻（动爻），打印之卦（变卦）
    if moving_pos:
        print(f"\n{formatter.format_hexagram(bian_yao, bian_data['name'], '之卦', bian_data['symbol'])}")
        
    # 如果开启了详细模式，打印详细演算步骤
    if args.verbose:
        print(formatter.format_process(process.steps))
        
    # 5. 输出解卦参考信息
    print("\n" + "-" * 40)
    
    # 深度意象与文化解读 (问题感知的全面解释)
    # 生成融合意象、白话解释、领域建议的综合解读
    full_interpretation = generate_interpretation(
        ben_yao=ben_yao,
        bian_yao=bian_yao,
        moving_pos=moving_pos,
        question=args.question or ""
    )
    print(formatter.format_full_interpretation(full_interpretation))

    # 朱熹七种解卦规则
    result_text = apply_zhu_xi_rules(ben_data, bian_data, ben_yao, bian_yao, moving_pos, formatter)
    print(result_text)
        
    print("-" * 40 + "\n")
    print("（结果仅供参考，不作为生活指导。）\n")

    # 6. 记录占卜历史
    history.log(
        question=args.question or "",
        ben_yao=ben_yao,
        bian_yao=bian_yao,
        moving_pos=moving_pos,
        ben_name=ben_data['name'],
        bian_name=bian_data['name']
    )

if __name__ == "__main__":
    main()
