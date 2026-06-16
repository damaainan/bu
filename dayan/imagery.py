"""
意象数据库 — 八卦万物类象、六十四卦意象、爻位意象

数据来源：《周易》说卦传、doc/02.md 整理
提供：直观意象 + 通俗白话 + 领域应用指引
"""

from typing import Dict, List, Optional

# ═══════════════════════════════════════════════════════
# 一、八卦万物类象（八经卦基本意象）
# ═══════════════════════════════════════════════════════

TRIGRAM_IMAGERY: Dict[str, Dict[str, str]] = {
    "乾": {
        "natural": "天、寒、冰、马、金、玉、珠",
        "human_body": "首、肺、骨、鼻、大肠",
        "character": "刚健、果决、威严、首创",
        "direction": "西北",
        "season": "冬末春初",
    },
    "坤": {
        "natural": "地、土、牛、布、釜",
        "human_body": "腹、脾、胃、肉、臀",
        "character": "柔顺、包容、厚重、承载",
        "direction": "西南",
        "season": "夏秋之交",
    },
    "震": {
        "natural": "雷、龙、树木、竹、芦苇",
        "human_body": "足、肝、神经、声音",
        "character": "奋起、震动、生机勃发",
        "direction": "东方",
        "season": "春",
    },
    "巽": {
        "natural": "风、木、绳直、白、长",
        "human_body": "股、呼吸系统、毛发",
        "character": "顺从、进入、散布、渗透",
        "direction": "东南",
        "season": "春末夏初",
    },
    "坎": {
        "natural": "水、雨、月、沟渎、血、酒",
        "human_body": "耳、肾、血液、泌尿系统",
        "character": "险陷、流动、智慧深沉",
        "direction": "北方",
        "season": "冬",
    },
    "离": {
        "natural": "火、日、电、雉、龟",
        "human_body": "目、心、血液、精神",
        "character": "光明、文明、依附、美丽",
        "direction": "南方",
        "season": "夏",
    },
    "艮": {
        "natural": "山、石、径路、门阙、果蓏",
        "human_body": "手、背、关节、皮肤",
        "character": "静止、阻碍、稳重、知止",
        "direction": "东北",
        "season": "冬末春初",
    },
    "兑": {
        "natural": "泽、湖泊、羊、口舌、金",
        "human_body": "口、舌、肺",
        "character": "喜悦、沟通、缺损、讲习",
        "direction": "西方",
        "season": "秋",
    },
}

# ═══════════════════════════════════════════════════════
# 二、爻位意象（六爻位置的传统意涵）
# ═══════════════════════════════════════════════════════

POSITIONAL_IMAGERY: Dict[int, Dict[str, str]] = {
    0: {
        "name": "初爻",
        "meaning": "事物萌芽阶段，基础未固",
        "advice": "宜积蓄力量，不宜冒进；潜龙勿用，养精蓄锐",
    },
    1: {
        "name": "二爻",
        "meaning": "崭露头角，地方臣位，已具基础",
        "advice": "可有所作为，宜展现才华，但需守中持正",
    },
    2: {
        "name": "三爻",
        "meaning": "多凶之位，下卦之顶，进退两难",
        "advice": "需小心谨慎，三思而行；宜勤勉戒惧",
    },
    3: {
        "name": "四爻",
        "meaning": "近君之位，上卦之始，伴君伴虎",
        "advice": "谨慎行事，不可张扬；宜柔顺守正",
    },
    4: {
        "name": "五爻",
        "meaning": "天子尊位，事业巅峰，中正之位",
        "advice": "大吉之位，宜施展抱负；但需居安思危",
    },
    5: {
        "name": "上爻",
        "meaning": "物极必反，事情终了，过犹不及",
        "advice": "宜见好就收，急流勇退；反思总结",
    },
}

# ═══════════════════════════════════════════════════════
# 三、六十四卦复合意象
# 键：六爻二进制（初爻→上爻，1=阳，0=阴）
# ═══════════════════════════════════════════════════════

HEXAGRAM_IMAGERY: Dict[str, Dict[str, str]] = {
    "111111": {
        "combined_imagery": "两重天叠加，刚健不息",
        "nature_image": "天外有天，浩渺无垠",
        "human_affairs": "君临天下，自强不息；过于刚硬易折",
        "core_quality": "创造、主动、领导、纯阳至刚",
    },
    "000000": {
        "combined_imagery": "大地厚重，柔顺载物",
        "nature_image": "大地无垠，承载万物",
        "human_affairs": "柔顺包容，以静制动；厚德载物，顺势而行",
        "core_quality": "包容、柔顺、承载、厚德",
    },
    "100010": {
        "combined_imagery": "云雷交作，雨尚未降",
        "nature_image": "乌云密布，雷声隆隆，万物待生",
        "human_affairs": "创业艰难，万事开头；虽有希望，需耐心等待",
        "core_quality": "始生、艰难、待机、草创",
    },
    "010001": {
        "combined_imagery": "山泉流出，未知所向",
        "nature_image": "泉出山间，涓涓细流",
        "human_affairs": "蒙昧未明，童稚求学；启蒙发智，果行育德",
        "core_quality": "蒙昧、启蒙、教育、养正",
    },
    "010111": {
        "combined_imagery": "天与水违行，方向相反",
        "nature_image": "天高水远，两不相交",
        "human_affairs": "争讼纠纷，各执一词；宜和解不宜强争",
        "core_quality": "争辩、诉讼、冲突、适可而止",
    },
    "010010": {
        "combined_imagery": "双重险陷，一波未平一波又起",
        "nature_image": "水流不息，深渊重重",
        "human_affairs": "重重险阻，习于险难；内有诚信，可涉大川",
        "core_quality": "险陷、习险、守信、处变不惊",
    },
    "000010": {
        "combined_imagery": "水流大地，亲附于土",
        "nature_image": "水行地中，浸润万物",
        "human_affairs": "亲附团结，和睦相处；择善而从，不宁方来",
        "core_quality": "亲比、团结、归附、和睦",
    },
    "111011": {
        "combined_imagery": "风行天上，密云不雨",
        "nature_image": "风起云涌，雨在酝酿",
        "human_affairs": "小有积蓄，未至丰裕；密云不雨，自我西郊",
        "core_quality": "小蓄、积蓄、未成、以待其雨",
    },
    "110111": {
        "combined_imagery": "上天下泽，尊卑有序",
        "nature_image": "天映湖中，上下分明",
        "human_affairs": "如履薄冰，谨慎践行；以柔悦之道事刚健之君",
        "core_quality": "实践、礼节、小心、循规蹈矩",
    },
    "111000": {
        "combined_imagery": "天地交，阴阳相通",
        "nature_image": "天地交融，化生万物",
        "human_affairs": "通泰安和，上下同心；国泰民安，万事亨通",
        "core_quality": "通泰、交流、融合、上下交泰",
    },
    "000111": {
        "combined_imagery": "天地不交，阴阳隔绝",
        "nature_image": "天地各行其道，互不相通",
        "human_affairs": "闭塞不通，上下离心；君子退守，小人当道",
        "core_quality": "闭塞、隔阂、否塞、君子固穷",
    },
    "101111": {
        "combined_imagery": "天与火，光明上升，与天同辉",
        "nature_image": "日升于天，普照大地",
        "human_affairs": "志同道合，团结协作；光明正大，天下为公",
        "core_quality": "大同、合作、公开、光明磊落",
    },
    "111101": {
        "combined_imagery": "火在天上，普照万物",
        "nature_image": "太阳普照，万物具足",
        "human_affairs": "丰收富有，蒸蒸日上；遏恶扬善，顺天休命",
        "core_quality": "富有、丰收、顺天、大全其有",
    },
    "001111": {
        "combined_imagery": "天下有山，山高逼近于天，天退避之",
        "nature_image": "山高耸立，天似远去",
        "human_affairs": "退隐避世，明哲保身；小人道长，君子道消",
        "core_quality": "退避、隐退、避开、识时务",
    },
    "100111": {
        "combined_imagery": "天下雷行，万物不敢妄为",
        "nature_image": "晴空霹雳，突如其来",
        "human_affairs": "不妄为、不妄求；意外之灾，非己之过",
        "core_quality": "真实无伪、顺其自然、灾自外来",
    },
    "100001": {
        "combined_imagery": "山下有雷，万物萌生",
        "nature_image": "春雷初动，山中草木复苏",
        "human_affairs": "颐养身心，自求口实；慎言语，节饮食",
        "core_quality": "颐养、养生、口中求食、自养养人",
    },
    "011110": {
        "combined_imagery": "泽灭木，大为过甚",
        "nature_image": "洪水滔天，淹没树木",
        "human_affairs": "大为过度，担承过重；独立不惧，遁世无闷",
        "core_quality": "太过、过度、非常、独立不惧",
    },
    "010010": {  # 坎为水 — same as above, already defined; but we need unique keys
        "combined_imagery": "双坎重叠，险陷相连",
        "nature_image": "水流不息，深渊重重",
        "human_affairs": "重重险阻，习于险难；内有诚信，可涉大川",
        "core_quality": "险陷、习险、守信、处变不惊",
    },
    "101101": {
        "combined_imagery": "光明重耀，日月相推",
        "nature_image": "日月悬天，光明普照",
        "human_affairs": "文明昌盛，依附正道；外明内暗，需守柔顺",
        "core_quality": "光明、依附、文明、柔顺中正",
    },
    "001001": {
        "combined_imagery": "两山对峙，静止不动",
        "nature_image": "群山连绵，各止其所",
        "human_affairs": "知止不殆，思不出其位；该行则行，该止则止",
        "core_quality": "静止、停止、止于至善、知止",
    },
    "110110": {
        "combined_imagery": "两泽相连，互相滋润",
        "nature_image": "湖泊相连，水波荡漾",
        "human_affairs": "喜悦和乐，朋友讲习；以悦使民，民忘其劳",
        "core_quality": "喜悦、说话、交流、朋友讲习",
    },
    "011011": {
        "combined_imagery": "风行相继，无所不入",
        "nature_image": "清风相随，无孔不入",
        "human_affairs": "申命行事，顺从天命；谦逊柔顺，坚定执行",
        "core_quality": "柔顺、入微、渗透、奉命行事",
    },
    "100100": {
        "combined_imagery": "雷声相继，震动不止",
        "nature_image": "惊雷滚滚，惊天动地",
        "human_affairs": "惊恐震动，临危不乱；反身修德，转危为安",
        "core_quality": "震动、惊惧、反省、临危不乱",
    },
    "001110": {
        "combined_imagery": "山上有泽，山泽通气",
        "nature_image": "泽水浸润，山体蕴秀",
        "human_affairs": "感应互通，男女交感；以虚受人，感而遂通",
        "core_quality": "感应、感动、感情、男女相感",
    },
    "011100": {
        "combined_imagery": "雷风相薄，相辅相成",
        "nature_image": "雷助风势，风行雷厉",
        "human_affairs": "恒久不变，夫妇之道；君子以立不易方",
        "core_quality": "恒久、长久、稳定、不易其道",
    },
    "001111": {  # 天山遁
        "combined_imagery": "天下有山，山高天退",
        "nature_image": "山高耸立，天似远去",
        "human_affairs": "退隐避世，明哲保身；小人道长，君子道消",
        "core_quality": "退避、隐退、避开、识时务",
    },
    "111110": {
        "combined_imagery": "泽上于天，决而将下",
        "nature_image": "云聚将雨，大雨将至",
        "human_affairs": "决断果敢，铲除小人；施禄及下，居德则忌",
        "core_quality": "决断、果断、决裂、扬于王庭",
    },
    "000110": {
        "combined_imagery": "泽上于地，水泽汇聚",
        "nature_image": "水泽汇聚，杂草丛生",
        "human_affairs": "聚集荟萃，志同道合；除戎器，戒不虞",
        "core_quality": "聚集、荟萃、精英、整军戒备",
    },
    "011001": {
        "combined_imagery": "山下有风，回旋腐朽",
        "nature_image": "山风停滞，物腐生虫",
        "human_affairs": "积弊日久，惑乱败坏；振民育德，除旧布新",
        "core_quality": "败坏、蛊惑、整治、振民育德",
    },
    "110001": {
        "combined_imagery": "山下有泽，山压泽上",
        "nature_image": "山高泽深，损下益上",
        "human_affairs": "减损自己，利益他人；损所当损，惩忿窒欲",
        "core_quality": "减损、损下益上、自我克制",
    },
    "100011": {
        "combined_imagery": "风雷相激，互相增益",
        "nature_image": "风催雷势，雷助风威",
        "human_affairs": "增益，损上益下，民悦无疆；见善则迁，有过则改",
        "core_quality": "增益、利益、迁善改过、利有攸往",
    },
    "111110": {  # 泽天夬
        "combined_imagery": "泽水蒸腾于天，将决为雨",
        "nature_image": "云聚将雨，大雨将至",
        "human_affairs": "决断果敢，铲除小人；施禄及下，居德则忌",
        "core_quality": "决断、果断、决裂",
    },
    "011111": {
        "combined_imagery": "天下有风，风行天下",
        "nature_image": "风行大地，无所不入",
        "human_affairs": "不期而遇，邂逅相逢；一阴始生，暗藏危机",
        "core_quality": "相遇、偶然、阴始生、女壮勿娶",
    },
    "000110": {  # 泽地萃 — already defined
        "combined_imagery": "泽水汇聚于地，萃聚之象",
        "nature_image": "水泽汇聚，杂草丛生",
        "human_affairs": "聚集荟萃，志同道合；除戎器，戒不虞",
        "core_quality": "聚集、荟萃、精英、整军戒备",
    },
    "011010": {
        "combined_imagery": "木上有水，以木桶取井中水",
        "nature_image": "水井养人，取之不竭",
        "human_affairs": "公共资源，需修缮维护；养而不穷，利泽众生",
        "core_quality": "养人、公共、取用、修旧利民",
    },
    "101110": {
        "combined_imagery": "泽中有火，水火相克",
        "nature_image": "泽水灭火，或火烤泽干",
        "human_affairs": "彻底改革，革去旧弊；治历明时，顺天应人",
        "core_quality": "变革、革新、颠覆、顺天应时",
    },
    "011101": {
        "combined_imagery": "木上有火，烹饪之器",
        "nature_image": "薪火相传，烹煮食物",
        "human_affairs": "革新鼎故，取新弃旧；养贤用能，正位凝命",
        "core_quality": "鼎新、改革、养贤、权力象征",
    },
    "100100": {  # 震为雷 — already defined
        "combined_imagery": "双雷叠加，震动惊醒",
        "nature_image": "惊雷滚滚，惊天动地",
        "human_affairs": "惊恐震动，临危不乱；反身修德，转危为安",
        "core_quality": "震动、惊惧、反省",
    },
    "001001": {  # 艮为山 — already defined
        "combined_imagery": "两山相对，各止其所",
        "nature_image": "群山连绵，各止其所",
        "human_affairs": "知止不殆，思不出其位",
        "core_quality": "静止、知止、稳重",
    },
    "001011": {
        "combined_imagery": "山上有木，草木渐长",
        "nature_image": "山间林木，年久渐高",
        "human_affairs": "循序渐进，不可急躁；女归吉，渐入佳境",
        "core_quality": "渐进、徐行、居贤德善俗",
    },
    "110110": {  # 兑为泽 — already defined
        "combined_imagery": "两泽相连，相互滋润",
        "nature_image": "湖泊相连，水波荡漾",
        "human_affairs": "喜悦和乐，朋友讲习",
        "core_quality": "喜悦、讲习、交流",
    },
    "010110": {
        "combined_imagery": "泽无水，枯竭困穷",
        "nature_image": "泽水干涸，鱼虾困死",
        "human_affairs": "困窘艰难，受困受围；致命遂志，守死善道",
        "core_quality": "困穷、窘迫、围困、守志不移",
    },
    "011011": {  # 巽为风
        "combined_imagery": "风随风行，无所不入",
        "nature_image": "清风相随，无孔不入",
        "human_affairs": "谦逊柔顺，坚定执行；申命行事，顺从天命",
        "core_quality": "柔顺、入微、渗透、奉命",
    },
    "010101": {
        "combined_imagery": "火在水上，不相交济",
        "nature_image": "水火不交，不能煮食",
        "human_affairs": "未完成，事未就绪；前途有期，需谨慎审度",
        "core_quality": "未成、未遂、将济未济、待时而动",
    },
    "101010": {
        "combined_imagery": "水在火上，烹饪已成",
        "nature_image": "水火相交，煮熟食物",
        "human_affairs": "大功告成，时运亨通；初吉终乱，守成更难",
        "core_quality": "完成、成功、守成、初吉终乱",
    },
    "101011": {
        "combined_imagery": "风自火出，家庭炊烟",
        "nature_image": "灶火生风，家庭炊烟",
        "human_affairs": "家庭和睦，各司其职；女正位乎内，男正位乎外",
        "core_quality": "家庭、家人、各安其位",
    },
    "110101": {
        "combined_imagery": "上火下泽，方向相违",
        "nature_image": "水火不相交，各行其道",
        "human_affairs": "乖离矛盾，意见分歧；小事可成，大事难合",
        "core_quality": "乖离、分歧、异中求同",
    },
    "001101": {
        "combined_imagery": "山上有火，行而不留",
        "nature_image": "野火蔓延，居无定所",
        "human_affairs": "旅行在外，客居他乡；人生如寄，过客匆匆",
        "core_quality": "旅行、客居、羁旅、漂泊",
    },
    "011011": {
        "combined_imagery": "风行水上，涣然离散",
        "nature_image": "风推波浪，水流四散",
        "human_affairs": "涣散分离，人心离散；立庙合众，凝聚人心",
        "core_quality": "涣散、离散、整合、聚合",
    },
    "110010": {
        "combined_imagery": "泽上有水，有所节制",
        "nature_image": "水库蓄水，调节流量",
        "human_affairs": "节制有度，不使过溢；制度规范，适可而止",
        "core_quality": "节制、约束、限度、适中而行",
    },
    "110011": {
        "combined_imagery": "泽上有风，感通万物",
        "nature_image": "风拂湖面，波光粼粼",
        "human_affairs": "诚信感化，发自内心；信及豚鱼，利涉大川",
        "core_quality": "诚信、信服、感化、守信",
    },
    "100001": {
        "combined_imagery": "山下有雷，颐养之象",
        "nature_image": "春雷始动，万物复苏",
        "human_affairs": "颐养身心，慎言语节饮食；自食其力",
        "core_quality": "颐养、养生、自求口实",
    },
    "011110": {
        "combined_imagery": "泽灭木，太过之象",
        "nature_image": "洪水滔天，淹没树木",
        "human_affairs": "担承过重，非常之时；独立不惧，遁世无闷",
        "core_quality": "太过、过甚、独立不惧",
    },
    "010010": {
        "combined_imagery": "险上加险，习坎重险",
        "nature_image": "水流不息，深渊重重",
        "human_affairs": "重重险阻，习于险难",
        "core_quality": "习险、守信、处变不惊",
    },
    "101101": {
        "combined_imagery": "明两作，日月相推",
        "nature_image": "日月悬天，光明普照",
        "human_affairs": "文明昌盛，依附正道",
        "core_quality": "光明、依附、文明、柔顺",
    },
    "000001": {
        "combined_imagery": "山附于地，剥蚀根基",
        "nature_image": "山石剥落，风化侵蚀",
        "human_affairs": "小人当道，君子剥落；顺而止之，厚下安宅",
        "core_quality": "剥落、侵蚀、小人道长",
    },
    "100000": {
        "combined_imagery": "雷在地中，一阳初生",
        "nature_image": "冬至阳生，春雷萌动",
        "human_affairs": "回复生机，重新开始；迷途知返，七日来复",
        "core_quality": "复归、重来、循环、一阳来复",
    },
    "100111": {
        "combined_imagery": "天下雷行，万物敬畏",
        "nature_image": "晴空霹雳，突如其来",
        "human_affairs": "不妄为、顺其自然；意外之灾，非己之过",
        "core_quality": "真实无伪、顺其自然",
    },
    "111001": {
        "combined_imagery": "天在山中，高山蕴藏天德",
        "nature_image": "山藏天光，蓄势待发",
        "human_affairs": "大积蓄，藏器待时；多识前言往行，以畜其德",
        "core_quality": "大畜、储备、藏器、蓄德",
    },
    "101001": {
        "combined_imagery": "山下有火，文饰之美",
        "nature_image": "夕阳落山，余晖万道",
        "human_affairs": "装饰美观，注重外表；明庶政，无敢折狱",
        "core_quality": "装饰、文饰、美而不实",
    },
    "000101": {
        "combined_imagery": "明出地上，旭日东升",
        "nature_image": "朝阳升起，万物明朗",
        "human_affairs": "晋升发展，前途光明；自昭明德，柔进上行",
        "core_quality": "前进、晋升、发展、明德",
    },
    "101000": {
        "combined_imagery": "明入地中，光明沉没",
        "nature_image": "日落西山，光明被掩",
        "human_affairs": "黑暗时期，贤人受难；韬光养晦，忍耐等待",
        "core_quality": "晦暗、受伤、隐忍、藏锋",
    },
    "101011": {
        "combined_imagery": "风自火出，家和之象",
        "nature_image": "灶火生风，家庭炊烟",
        "human_affairs": "家庭和睦，各司其职",
        "core_quality": "家庭、和睦、各安其位",
    },
    "110101": {
        "combined_imagery": "上火下泽，二女同居",
        "nature_image": "火炎上，泽润下，各行其道",
        "human_affairs": "乖离分歧，求同存异",
        "core_quality": "分歧、异中求同",
    },
    "001101": {
        "combined_imagery": "山上有火，旅人匆匆",
        "nature_image": "野火蔓延，居无定所",
        "human_affairs": "旅行在外，客居他乡",
        "core_quality": "旅行、客居、漂泊",
    },
    "011011": {
        "combined_imagery": "随巽入微，风行草偃",
        "nature_image": "风过大地，草皆俯伏",
        "human_affairs": "深入民间，申命行事",
        "core_quality": "深入、顺从、执行",
    },
    "110110": {
        "combined_imagery": "两泽并流，讲习之乐",
        "nature_image": "两泽相连，互相滋润",
        "human_affairs": "朋友讲习，以悦使民",
        "core_quality": "喜悦、讲学、交流",
    },
    "010110": {
        "combined_imagery": "泽中无水，困穷之极",
        "nature_image": "泽水干涸，困兽犹斗",
        "human_affairs": "困穷守志，致命遂志",
        "core_quality": "困穷、守志、坚贞",
    },
    "011011": {
        "combined_imagery": "巽风入微，无孔不入",
        "nature_image": "清风吹拂，草皆俯伏",
        "human_affairs": "谦逊行事，坚定执行",
        "core_quality": "谦逊、渗透、执行",
    },
    "010101": {
        "combined_imagery": "火在水上，未成之象",
        "nature_image": "水火不交，不能煮食",
        "human_affairs": "事未成，需待时审度",
        "core_quality": "未成、待时、将济",
    },
    "001000": {
        "combined_imagery": "地中有山，高而能下",
        "nature_image": "山在地下，高能下",
        "human_affairs": "谦虚退让，内高外卑",
        "core_quality": "谦虚、退让、卑以自牧",
    },
    "010000": {
        "combined_imagery": "地中有水，藏众之象",
        "nature_image": "地下水汇聚，润泽万物",
        "human_affairs": "军队出征，统众作战",
        "core_quality": "军队、统帅、师出有名",
    },
    "000100": {
        "combined_imagery": "雷出地奋，奋发有声",
        "nature_image": "雷行大地，生机勃发",
        "human_affairs": "欢愉豫乐，顺势而动",
        "core_quality": "喜悦、豫乐、准备",
    },
    "110100": {
        "combined_imagery": "泽上有雷，阴阳感应",
        "nature_image": "春雷震动，泽水兴波",
        "human_affairs": "少女归嫁，婚嫁之事",
        "core_quality": "婚嫁、随嫁、名位不当",
    },
    "101100": {
        "combined_imagery": "雷电皆至，光明盛大",
        "nature_image": "雷电交加，气势盛大",
        "human_affairs": "盛大丰盈，如日中天；盛极必衰",
        "core_quality": "丰盛、盛大、盛极则衰",
    },
    "111100": {
        "combined_imagery": "雷在天上，声势浩大",
        "nature_image": "雷霆万钧，声威远播",
        "human_affairs": "壮盛之时，不可妄动；守正为宜",
        "core_quality": "壮大、强壮、守正",
    },
    "100011": {
        "combined_imagery": "风雷益，互相增益",
        "nature_image": "风催雷势，雷助风威",
        "human_affairs": "增益互利，迁善改过",
        "core_quality": "增益、互利、迁善",
    },
    "010100": {
        "combined_imagery": "雷雨作，解散万物之困",
        "nature_image": "春雨沛然，万物复苏",
        "human_affairs": "困难解除，涣然冰释",
        "core_quality": "解除、消散、赦免",
    },
    "100101": {
        "combined_imagery": "雷电合章，威明并用",
        "nature_image": "电闪雷鸣，气势威赫",
        "human_affairs": "刑狱诉讼，铲除阻碍",
        "core_quality": "刑罚、决狱、以威明断",
    },
    "101001": {
        "combined_imagery": "山下有火，贲饰之美",
        "nature_image": "夕阳余晖，万道金光",
        "human_affairs": "文饰美观，重表轻里",
        "core_quality": "装饰、文饰、美饰",
    },
    "000001": {
        "combined_imagery": "山附于地，剥落之象",
        "nature_image": "山石风化，层层剥落",
        "human_affairs": "小人剥君子，厚下安宅",
        "core_quality": "剥落、侵蚀、厚下",
    },
    "100000": {
        "combined_imagery": "一阳复始，生机初现",
        "nature_image": "冬至一阳生，春雷萌动",
        "human_affairs": "迷途知返，重新开始",
        "core_quality": "复归、重生、循环",
    },
    "100111": {
        "combined_imagery": "雷行天下，万物无妄",
        "nature_image": "晴空霹雳，意外之变",
        "human_affairs": "不妄为、顺天命",
        "core_quality": "真实、无妄、顺天",
    },
    "111001": {
        "combined_imagery": "天在山中，蓄德之象",
        "nature_image": "高山藏天，蓄势待发",
        "human_affairs": "积蓄力量，藏器待时",
        "core_quality": "大蓄、储备、蓄德",
    },
    "101001": {
        "combined_imagery": "山下有火，贲如濡如",
        "nature_image": "山间霞光，文采斐然",
        "human_affairs": "装饰美化，文质彬彬",
        "core_quality": "文饰、美化、礼仪",
    },
    "010000": {
        "combined_imagery": "地中有水，容民畜众",
        "nature_image": "地下水脉，滋养万物",
        "human_affairs": "聚众行军，师出有名",
        "core_quality": "师众、统率、军旅",
    },
    "000100": {
        "combined_imagery": "雷出地奋，作乐崇德",
        "nature_image": "春雷惊醒万物",
        "human_affairs": "欢庆豫备，利建侯行师",
        "core_quality": "豫乐、预备、欢庆",
    },
    "001100": {
        "combined_imagery": "山上有雷，小过之象",
        "nature_image": "雷击山石，回音微弱",
        "human_affairs": "小有过失，未至大错",
        "core_quality": "小过、微失、可小事不可大事",
    },
    "011100": {
        "combined_imagery": "雷风相与，恒久之道",
        "nature_image": "雷厉风行，相得益彰",
        "human_affairs": "恒守其道，不易其方",
        "core_quality": "恒久、稳定、守常",
    },
    "110100": {
        "combined_imagery": "泽上有雷，归妹不永",
        "nature_image": "春雷入泽，水波荡漾",
        "human_affairs": "婚嫁之事，名位不当",
        "core_quality": "婚嫁、不永、所归",
    },
    "111100": {
        "combined_imagery": "雷在天上，大壮之极",
        "nature_image": "雷霆万钧，势不可挡",
        "human_affairs": "壮盛守正，非礼勿履",
        "core_quality": "大壮、守正、勿用壮",
    },
    "101100": {
        "combined_imagery": "雷电皆至，丰盛光耀",
        "nature_image": "雷电交加，气势盛大",
        "human_affairs": "丰盛盈满，宜日中则昃",
        "core_quality": "丰盛、盛大、日中则昃",
    },
    "000110": {
        "combined_imagery": "泽上于地，萃聚精英",
        "nature_image": "水泽汇聚，物华天宝",
        "human_affairs": "精英荟萃，团结戒备",
        "core_quality": "萃聚、团结、戒备",
    },
    "100110": {
        "combined_imagery": "泽中有雷，随时而动",
        "nature_image": "雷入泽中，蛰伏待机",
        "human_affairs": "顺应时势，择善而从",
        "core_quality": "随时、顺从、择善",
    },
    "001110": {
        "combined_imagery": "山上有泽，感通天下",
        "nature_image": "湖光山色，相映成趣",
        "human_affairs": "感而遂通，以虚受人",
        "core_quality": "感应、感通、虚心",
    },
    "010001": {
        "combined_imagery": "山下出泉，启蒙之象",
        "nature_image": "山泉破土，涓涓细流",
        "human_affairs": "启蒙教育，果行育德",
        "core_quality": "启蒙、教育、养正",
    },
    "001100": {
        "combined_imagery": "山上有雷，小过宜下",
        "nature_image": "雷在山顶，声震而微",
        "human_affairs": "可小事不可大事，宜下不宜上",
        "core_quality": "小过、微过、慎行",
    },
    "010011": {
        "combined_imagery": "风行水上，涣散之象",
        "nature_image": "风吹水面，波浪四散",
        "human_affairs": "涣散之时，立庙聚心",
        "core_quality": "涣散、离散、聚合",
    },
    "110011": {
        "combined_imagery": "泽上有风，中孚信及",
        "nature_image": "风拂湖面，波纹自生",
        "human_affairs": "诚信感化，信及豚鱼",
        "core_quality": "诚信、信服、中正",
    },
}


_TRIGRAM_NAMES = {
    "111": "乾", "000": "坤", "100": "震", "011": "巽",
    "010": "坎", "101": "离", "001": "艮", "110": "兑",
}

def get_fallback_imagery(binary_str: str) -> Dict[str, str]:
    """
    当 HEXAGRAM_IMAGERY 中找不到某卦时，根据二进制卦象生成基本意象数据。
    使用上下卦的基本类象组合。
    """
    upper_bin = binary_str[3:]
    lower_bin = binary_str[:3]
    upper_name = _TRIGRAM_NAMES.get(upper_bin, "?")
    lower_name = _TRIGRAM_NAMES.get(lower_bin, "?")

    upper_info = TRIGRAM_IMAGERY.get(upper_name, {})
    lower_info = TRIGRAM_IMAGERY.get(lower_name, {})

    return {
        "combined_imagery": f"上卦{upper_name}（{upper_info.get('character', '')}）+ 下卦{lower_name}（{lower_info.get('character', '')}）",
        "nature_image": f"上{upper_name}下{lower_name}交互作用之象",
        "human_affairs": "综合上下卦特性进行判断。宜结合具体问题分析。",
        "core_quality": f"{upper_info.get('character', '')}、{lower_info.get('character', '')}",
    }


def get_domain_guidance(hexagram_key: str, domains: List[str]) -> Dict[str, str]:
    """
    根据卦象和领域，动态生成领域应用建议。
    如果 HEXAGRAM_IMAGERY 中有预置的 domain_guidance，优先使用。
    否则根据卦象的核心品质和意涵自动生成合理的建议。

    返回 dict[领域名] -> 建议文本
    """
    entry = HEXAGRAM_IMAGERY.get(hexagram_key, {})
    if not entry:
        entry = get_fallback_imagery(hexagram_key)
    core = entry.get("core_quality", "")
    judgment_meaning = entry.get("human_affairs", "")

    guidance = {}

    for domain in domains:
        if domain == "career":
            if "刚健" in core or "创造" in core or "领导" in core:
                guidance[domain] = "事业上有领导力和创造力，适合开拓进取。但需注意刚柔并济，避免独断专行。"
            elif "柔顺" in core or "包容" in core:
                guidance[domain] = "事业宜以柔克刚，善于配合与协调。适合辅助性、服务性角色。"
            elif "险陷" in core or "艰难" in core:
                guidance[domain] = "当前事业面临挑战，需耐心应对，不可冒进。待机而动。"
            elif "喜悦" in core or "交流" in core:
                guidance[domain] = "职场人际关系和谐，适合沟通协调类工作。注意不要过于乐观。"
            elif "启蒙" in core or "教育" in core:
                guidance[domain] = "适合学习新技能、接受新知识。事业上宜以谦逊态度请教他人。"
            elif "变革" in core or "鼎新" in core:
                guidance[domain] = "工作面临变革或转型，宜主动求变而非被动应对。"
            elif "恒久" in core:
                guidance[domain] = "事业发展宜持之以恒，不可半途而废。稳定比速度更重要。"
            elif "困穷" in core:
                guidance[domain] = "事业上暂时遭遇困境，宜坚守本职，不轻举妄动。困境中积累力量。"
            elif "晋升" in core or "晋" in core:
                guidance[domain] = "事业有晋升之机，前途光明。宜积极表现，把握机会。"
            elif "遁" in core or "退避" in core:
                guidance[domain] = "当前形势不利，宜暂退避让，保存实力。不是进取的时机。"
            elif "讼" in core or "争辩" in core:
                guidance[domain] = "职场可能有纠纷或竞争，宜以理服人，避免激化矛盾。"
            elif "谦" in core:
                guidance[domain] = "事业上谦虚使人进步，宜低调行事。谦受益，满招损。"
            elif "豫" in core or "准备" in core:
                guidance[domain] = "宜做好充分准备再行动。谋定而后动，可获成功。"
            elif "剥" in core:
                guidance[domain] = "事业呈衰退之势，宜巩固基础，收缩战线。守成为主。"
            elif "复" in core or "重来" in core:
                guidance[domain] = "事业出现转机，有重新开始的机会。宜把握周期规律。"
            elif "节" in core:
                guidance[domain] = "工作宜有节制和规划，不可过度劳累。适度才是长久之道。"
            elif "旅" in core:
                guidance[domain] = "事业可能涉及出差、外派或变动。宜灵活适应新环境。"
            elif "家" in core:
                guidance[domain] = "工作与家庭需要平衡。团队内部和谐是关键。"
            else:
                guidance[domain] = f"卦象核心品质为「{core}」，事业上宜顺应此势，发挥所长。"

        elif domain == "finance":
            if "创造" in core or "刚健" in core:
                guidance[domain] = "财运旺盛，适合主动投资。但阳盛则衰，见好即收，不宜贪多。"
            elif "险陷" in core:
                guidance[domain] = "财务上存在风险，宜保守理财，避免高风险投资。"
            elif "柔顺" in core or "包容" in core:
                guidance[domain] = "财运稳定但偏保守，适合长线理财而非短线投机。"
            elif "积蓄" in core or "小蓄" in core:
                guidance[domain] = "宜积少成多，量入为出。目前不宜大额投资，先积蓄力量。"
            elif "富有" in core:
                guidance[domain] = "财运亨通，投资有利。但要顺天休命，不可贪婪。"
            elif "节" in core or "节制" in core:
                guidance[domain] = "财务上宜节制开支，做好预算。节俭可致富。"
            elif "损" in core:
                guidance[domain] = "可能有破财之象，但损中有益。必要支出不可省。"
            elif "益" in core:
                guidance[domain] = "财运增益，利于投资和合作。损上益下，共享收益。"
            elif "困" in core:
                guidance[domain] = "财务紧张的时期，宜节流开源。守志以待时机。"
            elif "大蓄" in core:
                guidance[domain] = "适合长期投资和储蓄。厚积薄发。"
            elif "丰" in core:
                guidance[domain] = "财运丰盛，但盛极有衰。宜在高峰时落袋为安。"
            elif "晋" in core:
                guidance[domain] = "财运稳中有升，适合逐步加仓。"
            elif "讼" in core:
                guidance[domain] = "财务可能有纠纷，注意合同和账目清晰。"
            else:
                guidance[domain] = f"卦象为「{core}」，财运宜稳中求进，根据卦象整体趋势判断。"

        elif domain == "relationship":
            if "感应" in core or "咸" in core:
                guidance[domain] = "感情上有良好感应，心有灵犀。宜真诚交流，以心换心。"
            elif "婚嫁" in core:
                guidance[domain] = "感情发展到谈婚论嫁的阶段。注意名位是否恰当。"
            elif "刚健" in core or "创造" in core:
                guidance[domain] = "感情中你较为主动，但注意不要让对方感到压力。刚柔相济。"
            elif "柔顺" in core:
                guidance[domain] = "感情中宜温柔以待，包容对方。但也要守住自己的原则。"
            elif "恒久" in core:
                guidance[domain] = "感情贵在恒久，不宜朝三暮四。长久之道在于守常。"
            elif "家人" in core:
                guidance[domain] = "家庭和睦，各尽其责。感情稳定，注重家庭生活。"
            elif "睽" in core or "分歧" in core:
                guidance[domain] = "感情上存在分歧，但可以异中求同。小事吉，大事需商量。"
            elif "悦" in core:
                guidance[domain] = "感情中充满喜悦，沟通顺畅。适合表达爱意。"
            elif "困" in core:
                guidance[domain] = "感情陷入困境，宜坦诚沟通，不可逃避。"
            elif "遁" in core:
                guidance[domain] = "感情上可能需要一些空间和距离，暂时退让。"
            elif "归妹" in core:
                guidance[domain] = "感情进展较快，但需确认双方是否真心。嫁娶需谨慎。"
            elif "损" in core:
                guidance[domain] = "感情中需要互相包容和退让。有舍才有得。"
            elif "益" in core:
                guidance[domain] = "感情生活越来越好，相互增益。宜共同成长。"
            else:
                guidance[domain] = f"卦象核心为「{core}」，感情上宜真诚沟通，顺其自然。"

        elif domain == "health":
            if "刚健" in core:
                guidance[domain] = "身体健康，精力充沛。注意劳逸结合，防止过劳。"
            elif "柔顺" in core:
                guidance[domain] = "身体状态平稳，但需要注意脾胃、腹部相关的问题。"
            elif "险陷" in core or "坎" in core:
                guidance[domain] = "需注意肾脏、泌尿系统、血液相关的健康问题。多加保养。"
            elif "颐养" in core:
                guidance[domain] = "养生之道在于饮食有节，作息有常。宜多关注身心健康。"
            elif "震动" in core:
                guidance[domain] = "注意肝脏、神经系统。情绪波动可能影响健康。"
            elif "明" in core or "离" in core:
                guidance[domain] = "注意心脏、眼睛、血液循环。宜保持心情开朗。"
            elif "蒙" in core:
                guidance[domain] = "身体处于亚健康状态，需要系统检查。宜早发现早调理。"
            elif "困" in core:
                guidance[domain] = "身体可能有慢性问题需要重视。宜及时就医，不要拖延。"
            elif "复" in core:
                guidance[domain] = "身体正在恢复中，阳气渐生。宜顺势调理，巩固效果。"
            elif "剥" in core:
                guidance[domain] = "身体有消耗过度之象，宜放慢节奏，注意保养。"
            elif "大过" in core:
                guidance[domain] = "可能过度劳累，需注意休息。过犹不及。"
            elif "小过" in core:
                guidance[domain] = "可能有小病小痛，但无大碍。注意调节即可。"
            elif "鼎" in core:
                guidance[domain] = "身体需要新陈代谢，更新换代。宜排毒养生。"
            else:
                guidance[domain] = f"卦象核心为「{core}」，健康上宜保持规律生活，适度运动。"

        elif domain == "travel":
            if "旅" in core:
                guidance[domain] = "出行运势平顺，但需注意安全。旅程可能较长或变化较多。"
            elif "需" in core:
                guidance[domain] = "出行宜等待合适时机，不宜仓促上路。"
            elif "险陷" in core:
                guidance[domain] = "出行有一定风险，需提前做好准备。注意天气和路况。"
            elif "刚健" in core:
                guidance[domain] = "出行顺利，方向有利。适合开拓性旅行。"
            elif "蒙" in core:
                guidance[domain] = "对目的地不太熟悉，需多做攻略。谨慎为上。"
            elif "艮" in core or "止" in core:
                guidance[domain] = "宜静不宜动，出行可能有阻碍。建议推迟。"
            elif "随" in core:
                guidance[domain] = "宜结伴同行，跟随熟悉路线。"
            elif "复" in core:
                guidance[domain] = "可能是故地重游，或返回之前去过的地方。"
            else:
                guidance[domain] = f"卦象核心为「{core}」，出行宜以安全为先，做好充分准备。"

        elif domain == "study":
            if "启蒙" in core or "蒙" in core:
                guidance[domain] = "学习运势佳，宜虚心求教。但需主动求知。"
            elif "明" in core or "离" in core:
                guidance[domain] = "学业光明，智慧增长。适合深入研究。"
            elif "刚健" in core:
                guidance[domain] = "学习能力强，但忌骄傲。宜持续用功。"
            elif "恒" in core:
                guidance[domain] = "学业贵在有恒，不可三天打鱼两天晒网。"
            elif "升" in core:
                guidance[domain] = "学业步步高升，成绩会越来越好。"
            elif "观" in core:
                guidance[domain] = "宜多观察、多思考。善于从他人处学习。"
            elif "晋" in core:
                guidance[domain] = "学业进步明显，宜再接再厉。"
            elif "谦" in core:
                guidance[domain] = "谦逊使人进步。宜虚心向学，不耻下问。"
            elif "乾" in core:
                guidance[domain] = "学业上自强不息，有很好的学习能力和进取心。"
            else:
                guidance[domain] = f"卦象核心为「{core}」，学习上宜坚持不懈，循序渐进。"

        elif domain == "dispute":
            if "讼" in core:
                guidance[domain] = "纠纷中宜以理服人，中吉终凶。能和解就和解。"
            elif "刚健" in core:
                guidance[domain] = "你有理有据，但不宜过分强硬。适可而止。"
            elif "柔顺" in core:
                guidance[domain] = "宜以柔克刚，以退为进。诉讼不宜持久。"
            elif "险陷" in core:
                guidance[domain] = "纠纷存在风险，宜谨慎应对。必要时寻求专业帮助。"
            elif "明" in core:
                guidance[domain] = "事情终会水落石出。宜用光明正大的方式解决。"
            elif "困" in core:
                guidance[domain] = "纠纷让你陷入困境，宜寻求调解。"
            elif "噬嗑" in core or "刑" in core:
                guidance[domain] = "需要法律手段解决障碍。以威明断。"
            elif "比" in core:
                guidance[domain] = "宜寻求和解与亲附。团结他人。"
            elif "师" in core:
                guidance[domain] = "纠纷升级为对抗，宜师出有名。"
            else:
                guidance[domain] = f"卦象核心为「{core}」，纠纷处理宜冷静理智，以和为贵。"

        elif domain == "family":
            if "家人" in core:
                guidance[domain] = "家庭和睦，家人关系融洽。各司其职，家和万事兴。"
            elif "咸" in core or "感应" in core:
                guidance[domain] = "家人之间心意相通，情感融洽。"
            elif "恒" in core:
                guidance[domain] = "家庭生活稳定长久，宜保持传统美德。"
            elif "损" in core:
                guidance[domain] = "家庭需要互相包容体谅，有舍才有得。"
            elif "益" in core:
                guidance[domain] = "家庭受益，日子越过越好。宜增益彼此。"
            elif "复" in core:
                guidance[domain] = "家庭关系有修复的机会，宜珍惜。"
            elif "泰" in core:
                guidance[domain] = "家庭安泰，万事亨通。上下同心。"
            elif "否" in core:
                guidance[domain] = "家庭沟通不畅，需要打破隔阂。"
            elif "剥" in core:
                guidance[domain] = "需要厚下安宅，巩固家庭根基。"
            elif "节" in core:
                guidance[domain] = "家庭生活宜有节制和计划。"
            else:
                guidance[domain] = f"卦象核心为「{core}」，家庭生活宜以和为贵，互敬互爱。"

    return guidance


def get_plain_explanation(hexagram_key: str) -> str:
    """
    根据卦象数据生成通俗白话解释。
    """
    entry = HEXAGRAM_IMAGERY.get(hexagram_key, {})
    if not entry:
        entry = get_fallback_imagery(hexagram_key)
    core = entry.get("core_quality", "")
    human = entry.get("human_affairs", "")

    # 根据核心品质生成通俗解释
    explanations = {
        "刚健": "此卦能量充沛，代表主动进取、自强不息的精神。得此卦者当前处于积极向上的状态，宜发挥领导力和创造力，但谨记刚极易折，需保持谦逊。",
        "创造": "此卦能量充沛，代表主动进取、自强不息的精神。得此卦者当前处于积极向上的状态，宜发挥领导力和创造力，但谨记刚极易折，需保持谦逊。",
        "柔顺": "此卦代表柔顺与包容的力量。得此卦者当前宜以柔克刚，顺势而为。不争不抢，反而能得。厚德载物，积累才是关键。",
        "险陷": "此卦暗示当前处于风险或困境之中。但险中亦有智慧，宜沉稳应对，不可慌乱。诚信守正，终能渡过难关。",
        "始生": "此卦如万物初生，艰难但充满希望。得此卦者正处在新的开始阶段，虽有阻力，但前景光明。耐心是一切的关键。",
        "启蒙": "此卦代表蒙昧初开，求学启蒙之象。得此卦者宜虚心学习，向有经验的人请教。不懂就问，不可自以为是。",
        "需待": "此卦暗示时机未到，需要耐心等待。云行雨施，时机成熟自会降临。目前不宜急躁冒进。",
        "争辩": "此卦代表争议与诉讼。得此卦者当前可能卷入纠纷，宜以理服人。但需知中吉终凶，能和解则和解。",
        "退避": "此卦暗示当前形势对己不利，宜暂时退让。退一步海阔天空，保存实力以待时机。",
        "聚集": "此卦代表人才或资源的汇聚。得此卦者宜团结众人，集思广益。但聚集之后需有制度管理。",
        "晋升": "此卦如旭日东升，前途光明。得此卦者处于上升期，宜把握机遇，展现才华。",
        "变革": "此卦象征变革与更新。得此卦者当前可能面临重大变化，宜顺应时势，主动求变。不破不立。",
        "恒久": "此卦代表持之以恒的力量。得此卦者在当前事务上宜坚持到底，不可半途而废。稳定胜过速度。",
        "困穷": "此卦代表困境与考验。得此卦者当前处境艰难，但困中守志，坚守原则，终有转机。",
        "感应": "此卦代表心与心的感通。得此卦者当前人际关系和谐，宜以真诚之心待人，自然得到回应。",
        "丰盛": "此卦代表丰盛盈满的状态。得此卦者当前如日中天，运势旺盛。但盛极必衰，宜居安思危。",
        "完成": "此卦代表事情已经完成。得此卦者当前状态圆满，但初吉终乱，守成比创业更难。",
        "未成": "此卦代表事情尚未完成。得此卦者正处于将成未成的关键时刻，需谨慎审度，不可功亏一篑。",
        "小过": "此卦代表小的过失或偏差。得此卦者有小问题但无大碍，及时调整即可。大事不可为，小事可成。",
        "大过": "此卦代表过度或非常之举。得此卦者当前负担过重，或面临非常局面，需要超常的勇气和智慧。",
    }

    # 尝试匹配核心品质中的关键词
    for kw, explanation in explanations.items():
        if kw in core:
            return explanation

    # 如果没有精确匹配，从 human_affairs 综合生成
    if "吉" in human or "亨" in human or "利" in human:
        return f"此卦整体偏吉，象征「{core}」。得此卦者当前形势有利，宜顺势而为，积极行动。同时保持警惕，防微杜渐。"
    elif "凶" in human or "厉" in human or "悔" in human or "吝" in human:
        return f"此卦带有警示之意，象征「{core}」。得此卦者当前需谨慎行事，不宜冒进。困境是暂时的，坚守正道可化险为夷。"
    else:
        return f"此卦的核心品质为「{core}」。{human}得此卦者宜根据卦象提示调整自己的行动方向。"
