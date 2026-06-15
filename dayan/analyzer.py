from typing import List, Dict, Optional, Tuple

class GuaAnalyzer:
    """
    根据《易经》的“象、数、理”对卦象进行深度分析。
    包含：当位、得中、相应、互卦、旁通卦等逻辑。
    """
    
    @staticmethod
    def get_binary_str(yao_list: List[int]) -> str:
        """
        将得数列表 (6/7/8/9) 转换为二进制字符串 (1=阳, 0=阴)。
        """
        return "".join(['1' if y in [7, 9] else '0' for y in yao_list])

    @staticmethod
    def analyze_positions(yao_list: List[int]) -> List[Dict]:
        """
        分析六爻的位属性：当位、得中、相应。
        """
        # 转换阴阳 (1=阳, 0=阴)
        lines = [1 if y in [7, 9] else 0 for y in yao_list]
        evaluations = []
        
        for i in range(6):
            yin_yang = lines[i]
            position = i + 1  # 1(初), 2, 3, 4, 5, 6(上)
            
            # 1. 当位：奇数位应为阳，偶数位应为阴
            is_dang_wei = (position % 2 == 1 and yin_yang == 1) or \
                          (position % 2 == 0 and yin_yang == 0)
            
            # 2. 得中：第二爻（下卦中位）和第五爻（上卦中位）
            is_de_zhong = (position == 2 or position == 5)
            
            # 3. 相应：初与四、二与五、三与上（阴阳相反则相应）
            is_xiang_ying = False
            if i < 3:
                if lines[i] != lines[i+3]:
                    is_xiang_ying = True
            else:
                if lines[i] != lines[i-3]:
                    is_xiang_ying = True
                    
            evaluations.append({
                "index": i,
                "name": ["初", "二", "三", "四", "五", "上"][i],
                "yin_yang": "阳" if yin_yang == 1 else "阴",
                "dang_wei": is_dang_wei,
                "de_zhong": is_de_zhong,
                "xiang_ying": is_xiang_ying
            })
            
        return evaluations

    @staticmethod
    def get_hu_gua_lines(yao_list: List[int]) -> List[int]:
        """
        提取互卦：二三四爻为下互，三四五爻为上互。
        返回二进制表示的得数列表 (仅含 7 和 8)。
        """
        # 互卦不再区分老少，仅取阴阳
        lines = [7 if y in [7, 9] else 8 for y in yao_list]
        
        # 下互卦: 索引 1, 2, 3
        lower_hu = [lines[1], lines[2], lines[3]]
        # 上互卦: 索引 2, 3, 4
        upper_hu = [lines[2], lines[3], lines[4]]
        
        return lower_hu + upper_hu

    @staticmethod
    def get_pang_tong_lines(yao_list: List[int]) -> List[int]:
        """
        旁通卦：所有爻阴阳全反转。
        """
        return [8 if y in [7, 9] else 7 for y in yao_list]

    @staticmethod
    def analyze_cheng_cheng(yao_list: List[int]) -> List[Dict]:
        """
        分析六爻的承/乘关系（相邻爻之间的阴阳上下关系）。
        承：阴爻在阳爻之下（柔顺刚，吉）
        乘：阴爻在阳爻之上（以下凌上，凶）
        """
        lines = [1 if y in (7, 9) else 0 for y in yao_list]
        relations = []
        for i in range(5):
            lower = lines[i]
            upper = lines[i + 1]
            rel = None
            if lower == 0 and upper == 1:
                rel = "承"  # 阴承阳，吉
            elif lower == 1 and upper == 0:
                rel = "乘"  # 阴乘阳（阴在阳上），不吉
            relations.append({
                "lower_idx": i,
                "upper_idx": i + 1,
                "lower_name": ["初", "二", "三", "四", "五", "上"][i],
                "upper_name": ["初", "二", "三", "四", "五", "上"][i + 1],
                "relation": rel
            })
        return relations

    @staticmethod
    def get_zong_gua_lines(yao_list: List[int]) -> List[int]:
        """
        综卦（反卦）：将卦旋转180度（上下颠倒）。
        即索引反转：[0,1,2,3,4,5] → [5,4,3,2,1,0]
        返回转换后的得数列表（仅含 7 和 8）。
        """
        lines = [7 if y in (7, 9) else 8 for y in yao_list]
        return list(reversed(lines))

    @staticmethod
    def get_interpretation(yao_list: List[int], moving_pos: List[int]) -> str:
        """
        综合分析意向，返回一段解读文本。
        """
        evals = GuaAnalyzer.analyze_positions(yao_list)
        interpretations = []
        
        for idx in moving_pos:
            pos = evals[idx]
            yao_name = f"{pos['name']}{'九' if yao_list[idx] in [7, 9] else '六'}"
            if idx == 0: yao_name = f"初{'九' if yao_list[idx] in [7, 9] else '六'}"
            if idx == 5: yao_name = f"上{'九' if yao_list[idx] in [7, 9] else '六'}"
            
            res = f"【{yao_name} 意向分析】"
            if pos["dang_wei"] and pos["de_zhong"]:
                res += "位正且得中，根基稳固，行事合乎时宜。"
            elif pos["de_zhong"]:
                res += "虽位不正，但持守中道，能够调节偏差。"
            elif pos["dang_wei"]:
                res += "居位得正，具备行事的正当性。"
            else:
                res += "位不正且失中，处境较为被动，需谨慎自守。"
                
            if pos["xiang_ying"]:
                res += " 与对应爻阴阳相应，有外援或内部呼应。"
            else:
                res += " 独立无应，需依靠自身力量突破。"
            
            # 承乘关系分析
            cheng_cheng = GuaAnalyzer.analyze_cheng_cheng(yao_list)
            for cc in cheng_cheng:
                if cc["lower_idx"] == idx and cc["relation"]:
                    if cc["relation"] == "承":
                        res += f' 与上爻（{cc["upper_name"]}）构成「承」关系，柔顺刚，吉。'
                    else:
                        res += f' 与上爻（{cc["upper_name"]}）构成「乘」关系，以下凌上，宜谦抑。'
                if cc["upper_idx"] == idx and cc["relation"]:
                    if cc["relation"] == "乘":
                        res += f' 与下爻（{cc["lower_name"]}）构成「乘」关系，阴凌阳，需防失和。'
                    else:
                        res += f' 与下爻（{cc["lower_name"]}）构成「承」关系，刚柔相济。'

            interpretations.append(res)
            
        return "\n".join(interpretations)
