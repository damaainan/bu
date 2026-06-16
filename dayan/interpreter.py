"""
《周易》占卜解读引擎 — 问题分类、意象化解读、领域感知解卦

职责：
1. 将用户问题自动分类到领域（事业/财运/感情/健康/出行/学业/诉讼/家宅）
2. 结合卦象结果（本卦、变卦、动爻、位理分析）生成结构化解读
3. 输出包含：卦辞爻辞 + 意象分析 + 通俗解释 + 领域建议

设计原则：
- 不取代原有 analyzer.py 的位理分析（当位、得中、相应等），而是增强它
- 问题分类采用关键词匹配 + 权重打分，简单可靠
- 解读输出分段结构化，便于 formatter 展示
"""

import re
from typing import List, Dict, Optional, Tuple
from .analyzer import GuaAnalyzer
from .imagery import (
    HEXAGRAM_IMAGERY, TRIGRAM_IMAGERY, POSITIONAL_IMAGERY,
    get_domain_guidance, get_plain_explanation
)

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

# ── 领域定义 ──────────────────────────────────────────
DOMAINS = [
    "career",      # 事业/工作/创业
    "finance",     # 财运/投资/股票
    "relationship", # 感情/婚姻
    "health",      # 健康/疾病
    "travel",      # 出行/旅行
    "study",       # 学业/考试
    "dispute",     # 诉讼/纠纷
    "family",      # 家宅/家庭
]

DOMAIN_NAMES = {
    "career": "事业工作",
    "finance": "财运投资",
    "relationship": "感情婚姻",
    "health": "健康疾病",
    "travel": "出行旅行",
    "study": "学业考试",
    "dispute": "诉讼纠纷",
    "family": "家宅家庭",
}

# ── 问题分类关键词表 ──────────────────────────────────
# 每个领域有一组关键词，命中越多得分越高
DOMAIN_KEYWORDS: Dict[str, List[str]] = {
    "career": [
        "工作", "事业", "创业", "职场", "老板", "上司", "同事", "升职", "加薪",
        "跳槽", "辞职", "面试", "招聘", "求职", "生意", "公司", "项目", "合作",
        "谈判", "客户", "业绩", "年终", "考核", "转行", "兼职", "副业", "退休",
        "业", "工", "office", "job", "career", "work", "business", "职业",
    ],
    "finance": [
        "股票", "基金", "理财", "投资", "炒股", "财运", "赚钱", "破财", "债务",
        "房价", "楼市", "黄金", "期货", "保险", "赌博", "中奖", "彩票", "融资",
        "涨", "跌", "牛市", "熊市", "割肉", "止损", "加仓", "减仓", "开户",
        "钱", "财", "富", "money", "stock", "finance", "invest",
    ],
    "relationship": [
        "感情", "婚姻", "恋爱", "分手", "复合", "相亲", "结婚", "离婚", "出轨",
        "暧昧", "对象", "男朋友", "女朋友", "未婚夫", "未婚妻", "配偶", "夫妻",
        "表白", "追求", "约会", "同居", "嫁", "娶", "外遇", "小三", "姻缘",
        "桃花", "单身", "伴侣", "relationship", "love", "marry",
    ],
    "health": [
        "健康", "生病", "疾病", "医院", "手术", "吃药", "体检", "治疗", "康复",
        "失眠", "头痛", "发烧", "感冒", "癌症", "慢性病", "血压", "血糖",
        "怀孕", "生育", "流产", "坐月子", "养生", "锻炼", "减肥", "健身",
        "病", "痛", "药", "health", "disease", "sick", "doctor",
    ],
    "travel": [
        "出行", "旅行", "旅游", "出差", "搬家", "搬迁", "移民", "签证",
        "飞机", "火车", "自驾", "航班", "酒店", "机票", "旅途", "方向",
        "出门", "远行", "方位", "travel", "trip", "move", "flight",
    ],
    "study": [
        "考试", "学习", "考研", "高考", "留学", "毕业", "论文", "答辩",
        "成绩", "录取", "学位", "培训", "上课", "读书", "知识", "技能",
        "复习", "备考", "exam", "study", "learn", "school", "大学",
    ],
    "dispute": [
        "官司", "诉讼", "纠纷", "打官司", "律师", "法院", "合同", "违约",
        "争议", "投诉", "仲裁", "调解", "和解", "赔偿", "判刑", "坐牢",
        "报警", "举报", "争议", "lawsuit", "legal", "court", "dispute",
    ],
    "family": [
        "家宅", "家庭", "父母", "孩子", "子女", "买房", "租房", "装修",
        "风水", "邻居", "亲戚", "家庭关系", "孝顺", "遗产", "分家",
        "家人", "home", "family", "house", "parent", "child",
    ],
}


def classify_question(question: str) -> List[str]:
    """
    根据问题文本自动分类到 0~N 个领域。
    返回按匹配强度排序的领域列表（如 ['career', 'finance']）。
    空问题或无法匹配时返回空列表。
    """
    if not question or not question.strip():
        return []

    text = question.strip().lower()

    scored: List[Tuple[str, int]] = []
    for domain, keywords in DOMAIN_KEYWORDS.items():
        score = 0
        for kw in keywords:
            # 匹配中文或英文关键词
            if kw.lower() in text:
                score += 1
        if score > 0:
            scored.append((domain, score))

    # 按得分降序排列
    scored.sort(key=lambda x: -x[1])
    return [d for d, _ in scored]


TRIGRAM_SYMBOLS = {
    "乾": "☰", "坤": "☷", "震": "☳", "巽": "☴",
    "坎": "☵", "离": "☲", "艮": "☶", "兑": "☱",
}

_TRIGRAM_MAP = {
    "111": "乾", "000": "坤", "100": "震", "011": "巽",
    "010": "坎", "101": "离", "001": "艮", "110": "兑",
}

def get_trigram_name(binary_upper: str) -> str:
    """根据三爻二进制字符串返回八卦名称。"""
    return _TRIGRAM_MAP.get(binary_upper, "未知")


def split_trigrams(binary_str: str) -> Tuple[str, str]:
    """
    将六爻二进制拆分为上卦和下卦的三爻二进制。
    binary_str: 从初爻（索引0）到上爻（索引5），如 "111111"
    返回 (上卦二进制, 下卦二进制)
    """
    lower = binary_str[:3]  # 初、二、三爻
    upper = binary_str[3:]  # 四、五、上爻
    return upper, lower


def get_trigram_imagery_text(trigram_name: str) -> str:
    """获取八卦的简要意象描述，带正确的 Unicode 符号。"""
    data = TRIGRAM_IMAGERY.get(trigram_name, {})
    symbol = TRIGRAM_SYMBOLS.get(trigram_name, "☰")
    parts = []
    if data.get("natural"):
        symbol = f"{COLORS.get('MAGENTA', '')}{symbol}{COLORS['RESET']}"
        parts.append(f" {symbol} {trigram_name}为{data['natural'].split('、')[0]}")
    if data.get("character"):
        parts.append(f"其性{data['character'].split('、')[0]}")
    return "，".join(parts)


def get_hexagram_imagery(binary_str: str) -> Optional[Dict]:
    """
    根据二进制字符串获取六十四卦意象数据。
    """
    return HEXAGRAM_IMAGERY.get(binary_str)


def generate_interpretation(
    ben_yao: List[int],
    bian_yao: List[int],
    moving_pos: List[int],
    question: str = "",
) -> Dict:
    """
    生成完整的结构化解读。

    返回格式:
    {
        "ben_name": "乾为天",
        "bian_name": "天风姤",
        "moving_count": 1,
        "domains": ["career"],
        "domain_names": ["事业工作"],
        "imagery": {
            "combined": "...",
            "nature": "...",
            "human_affairs": "...",
            "core_quality": "...",
        },
        "position_analysis": [...],  # 来自 GuaAnalyzer
        "moving_analysis": [...],    # 动爻详解
        "plain_explanation": "...",  # 通俗解释
        "domain_advice": {...},      # 各领域建议
        "process_imagery": "...",    # 本卦之变的过程意象
    }
    """
    ben_binary = GuaAnalyzer.get_binary_str(ben_yao)
    bian_binary = GuaAnalyzer.get_binary_str(bian_yao)

    # 获取卦名和意象
    from .hexagram_db import HexagramDB
    db = HexagramDB()
    ben_data = db.lookup_by_binary(ben_binary)
    bian_data = db.lookup_by_binary(bian_binary)

    ben_imagery = get_hexagram_imagery(ben_binary)
    bian_imagery = get_hexagram_imagery(bian_binary)

    # 问题分类
    domains = classify_question(question)
    domain_names = [DOMAIN_NAMES.get(d, d) for d in domains]

    # 位理分析
    position_evals = GuaAnalyzer.analyze_positions(ben_yao)
    cheng_relations = GuaAnalyzer.analyze_cheng_cheng(ben_yao)

    # 动爻详解
    ya_pos = ["初", "二", "三", "四", "五", "上"]
    moving_analysis = []
    for pos_idx in moving_pos:
        yao_val = ben_yao[pos_idx]
        yin_yang = "九" if yao_val in (7, 9) else "六"
        if pos_idx == 0:
            yao_name = f"初{yin_yang}"
        elif pos_idx == 5:
            yao_name = f"上{yin_yang}"
        else:
            yao_name = f"{yin_yang}{ya_pos[pos_idx]}"

        pe = position_evals[pos_idx] if pos_idx < len(position_evals) else {}
        pos_img = POSITIONAL_IMAGERY.get(pos_idx, {})

        entry = {
            "yao_name": yao_name,
            "yao_value": yao_val,
            "position": pos_img.get("meaning", ""),
            "position_advice": pos_img.get("advice", ""),
            "dang_wei": pe.get("dang_wei", False),
            "de_zhong": pe.get("de_zhong", False),
            "xiang_ying": pe.get("xiang_ying", False),
        }
        moving_analysis.append(entry)

    # 通俗解释：优先用意象库中的白话解释，否则用卦辞
    plain_explanation = get_plain_explanation(ben_binary)
    if not plain_explanation or plain_explanation == "暂无详细解读。":
        plain_explanation = f"本卦{ben_data['name']}，{ben_data['judgment']}"

    # 领域建议：动态生成
    domain_advice = get_domain_guidance(ben_binary, domains)

    # 上下卦意象
    upper_bin, lower_bin = split_trigrams(ben_binary)
    upper_name = get_trigram_name(upper_bin)
    lower_name = get_trigram_name(lower_bin)
    upper_imagery = get_trigram_imagery_text(upper_name)
    lower_imagery = get_trigram_imagery_text(lower_name)

    # 过程意象：本卦到变卦的含义
    process_imagery = ""
    if moving_pos and bian_data:
        if ben_imagery and bian_imagery:
            process_imagery = (
                f"本卦{ben_data['name']} → 之卦{bian_data['name']}："
                f"从「{ben_imagery.get('core_quality', '')}」"
                f"转向「{bian_imagery.get('core_quality', '')}」"
            )

    # 综合解读
    result = {
        "ben_name": ben_data["name"],
        "ben_symbol": ben_data.get("symbol", ""),
        "bian_name": bian_data["name"],
        "bian_symbol": bian_data.get("symbol", ""),
        "moving_count": len(moving_pos),
        "moving_positions": moving_pos,
        "domains": domains,
        "domain_names": domain_names,
        "trigram_upper": {"name": upper_name, "imagery": upper_imagery},
        "trigram_lower": {"name": lower_name, "imagery": lower_imagery},
        "imagery": {
            "combined": ben_imagery.get("combined_imagery", "") if ben_imagery else "",
            "nature": ben_imagery.get("nature_image", "") if ben_imagery else "",
            "human_affairs": ben_imagery.get("human_affairs", "") if ben_imagery else "",
            "core_quality": ben_imagery.get("core_quality", "") if ben_imagery else "",
        } if ben_imagery else {},
        "position_analysis": position_evals,
        "moving_analysis": moving_analysis,
        "plain_explanation": plain_explanation,
        "domain_advice": domain_advice,
        "process_imagery": process_imagery,
    }

    return result


def get_domain_advice_summary(domain_advice: Dict[str, str]) -> List[str]:
    """
    将领域建议格式化为易读的文本列表。
    """
    lines = []
    for domain, advice in domain_advice.items():
        name = DOMAIN_NAMES.get(domain, domain)
        lines.append(f"  【{name}】{advice}")
    return lines
