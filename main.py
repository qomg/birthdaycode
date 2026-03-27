from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

# 星座数据表
ZODIAC_SIGNS = [
    {"name": "摩羯座", "symbol": "♑", "start": (1, 1), "end": (1, 19), "element": "土", "planet": "土星"},
    {"name": "水瓶座", "symbol": "♒", "start": (1, 20), "end": (2, 18), "element": "风", "planet": "天王星"},
    {"name": "双鱼座", "symbol": "♓", "start": (2, 19), "end": (3, 20), "element": "水", "planet": "海王星"},
    {"name": "白羊座", "symbol": "♈", "start": (3, 21), "end": (4, 19), "element": "火", "planet": "火星"},
    {"name": "金牛座", "symbol": "♉", "start": (4, 20), "end": (5, 20), "element": "土", "planet": "金星"},
    {"name": "双子座", "symbol": "♊", "start": (5, 21), "end": (6, 21), "element": "风", "planet": "水星"},
    {"name": "巨蟹座", "symbol": "♋", "start": (6, 22), "end": (7, 22), "element": "水", "planet": "月亮"},
    {"name": "狮子座", "symbol": "♌", "start": (7, 23), "end": (8, 22), "element": "火", "planet": "太阳"},
    {"name": "处女座", "symbol": "♍", "start": (8, 23), "end": (9, 22), "element": "土", "planet": "水星"},
    {"name": "天秤座", "symbol": "♎", "start": (9, 23), "end": (10, 23), "element": "风", "planet": "金星"},
    {"name": "天蝎座", "symbol": "♏", "start": (10, 24), "end": (11, 22), "element": "水", "planet": "冥王星"},
    {"name": "射手座", "symbol": "♐", "start": (11, 23), "end": (12, 21), "element": "火", "planet": "木星"},
    {"name": "摩羯座", "symbol": "♑", "start": (12, 22), "end": (12, 31), "element": "土", "planet": "土星"},
]

# 生日密码性格映射（简化示例）
LIFE_PATH_TRAITS = {
    1: {"traits": ["独立", "开创力"], "power": "天生的领导者，能独自开辟新局。", "luck": {"color": "红色", "number": 1, "gem": "红宝石", "direction": "东"}},
    2: {"traits": ["协调", "敏感"], "power": "擅长斡旋与合作，在人际场中游刃有余。", "luck": {"color": "蓝色", "number": 2, "gem": "珍珠", "direction": "西"}},
    3: {"traits": ["创造力", "表达力"], "power": "艺术与沟通的能量场，能感染他人。", "luck": {"color": "黄色", "number": 3, "gem": "黄水晶", "direction": "南"}},
    4: {"traits": ["务实", "稳重"], "power": "构筑稳固基础，是团队中的定海神针。", "luck": {"color": "绿色", "number": 4, "gem": "绿松石", "direction": "北"}},
    5: {"traits": ["自由", "探索"], "power": "适应变化，敢于打破常规。", "luck": {"color": "橙色", "number": 5, "gem": "玛瑙", "direction": "东南"}},
    6: {"traits": ["关怀", "责任"], "power": "在照顾他人中体现价值，家庭与社群的黏合剂。", "luck": {"color": "粉色", "number": 6, "gem": "玫瑰石英", "direction": "西南"}},
    7: {"traits": ["智慧", "内省"], "power": "深度思考者，擅长在复杂中找规律。", "luck": {"color": "银灰", "number": 7, "gem": "紫水晶", "direction": "西北"}},
    8: {"traits": ["成就", "掌控"], "power": "聚财与影响力的高手，目标驱动。", "luck": {"color": "金色", "number": 8, "gem": "黄玉", "direction": "东北"}},
    9: {"traits": ["博爱", "远见"], "power": "理想主义与人文关怀并存，能激励大群体。", "luck": {"color": "紫色", "number": 9, "gem": "青金石", "direction": "中"}},
}

def calc_life_path_number(y, m, d):
    def digit_sum(n):
        while n >= 10:
            n = sum(int(x) for x in str(n))
        return n
    total = sum([digit_sum(y), digit_sum(m), digit_sum(d)])
    return total if total <= 9 else digit_sum(total)

def get_zodiac(m, d):
    for sign in ZODIAC_SIGNS:
        start, end = sign["start"], sign["end"]
        if (m == start[0] and d >= start[1]) or (m == end[0] and d <= end[1]):
            return sign
    return ZODIAC_SIGNS[0]

@app.route("/api/birthday_password", methods=["GET"])
def birthday_password():
    date_str = request.args.get("birthdate")
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
    except Exception:
        return jsonify({"error": "Invalid date format, use YYYY-MM-DD"}), 400
    y, m, d = dt.year, dt.month, dt.day
    lp_num = calc_life_path_number(y, m, d)
    zodiac = get_zodiac(m, d)
    traits_data = LIFE_PATH_TRAITS.get(lp_num, {"traits": ["未知"], "power": "暂无解析", "luck": {}})
    
    result = {
        "zodiac_sign": f'{zodiac["name"]} {zodiac["symbol"]}',
        "zodiac_dates": f"{zodiac['start'][0]}/{zodiac['start'][1]} - {zodiac['end'][0]}/{zodiac['end'][1]}",
        "element": zodiac["element"],
        "ruling_planet": zodiac["planet"],
        "life_path_number": lp_num,
        "personality_traits": traits_data["traits"],
        "power_strength": traits_data["power"],
        "lucky_elements": traits_data["luck"],
        "advice_preview": f"生命路径数 {lp_num} 的能量正与当前星象交叠，适合在{', '.join(traits_data['traits'])}的方向多做尝试。"
    }
    return jsonify(result)

def life_path_num(y, m, d):
    def digit_sum(n):
        while n >= 10:
            n = sum(int(x) for x in str(n))
        return n
    return digit_sum(digit_sum(y) + digit_sum(m) + digit_sum(d))

@app.route("/api/birthday_match", methods=["GET"])
def birthday_match():
    try:
        d1 = datetime.strptime(request.args["date1"], "%Y-%m-%d")
        d2 = datetime.strptime(request.args["date2"], "%Y-%m-%d")
    except:
        return jsonify({"error": "日期格式错误，应为 YYYY-MM-DD"}), 400

    lp1, lp2 = life_path_num(d1.year, d1.month, d1.day), life_path_num(d2.year, d2.month, d2.day)
    sign1 = get_zodiac(d1.month, d1.day)
    sign2 = get_zodiac(d2.month, d2.day)

    # 简单关系映射
    relation_desc = ""
    diff = abs(lp1 - lp2)
    pair_sum = lp1 + lp2
    if lp1 == lp2:
        relation_desc = f"{lp1} 与 {lp2} 同频共振，思维与步调高度一致，但容易缺乏互补性。"
    elif diff == 5:
        relation_desc = f"{lp1} 与 {lp2} 差 5，是强互补组合，一方擅长的正是另一方需要的。"
    elif pair_sum == 10:
        relation_desc = f"{lp1} 与 {lp2} 相加为 10，是挑战与成长型关系，火花和摩擦共存。"
    elif diff == 1:
        relation_desc = f"{lp1} 与 {lp2} 相邻，相似又有微妙差异，容易互相吸引也偶有争执。"
    else:
        relation_desc = f"{lp1} 与 {lp2} 属中性偏和，需要靠沟通来保持节奏。"

    # 匹配度（简化公式，仅作示例）
    base = 70
    mod = 30 - (abs(pair_sum - 10) * 2) if abs(pair_sum - 10) <= 10 else 0
    score = min(100, base + mod)

    zodiac_interaction = (
        f"{sign1['name']}的{sign1['element']}象特质与{sign2['name']}的{sign2['element']}象特质"
        f"{'互补' if sign1['element'] != sign2['element'] else '共鸣'}。"
        f"{'月亮守护的感性' if sign1['planet']=='月亮' else ''}"
    )

    advice_list = [
        "在情绪波动时多倾听对方的节奏",
        "遇到价值观分歧时用换位思考来化解",
        "共同培养一个能静下来交流的兴趣，比如茶道或观星"
    ]

    soul_tag = "同频共振型" if lp1==lp2 else ("互补成长型" if diff==5 else "火花磨合型")

    return jsonify({
        "person1": {"zodiac": f"{sign1['name']} {sign1['symbol']}", "life_path": lp1},
        "person2": {"zodiac": f"{sign2['name']} {sign2['symbol']}", "life_path": lp2},
        "relation_desc": relation_desc,
        "compatibility_score": score,
        "zodiac_interaction": zodiac_interaction,
        "advice_list": advice_list,
        "soul_tag": soul_tag
    })

@app.route("/api/birthday_yearly", methods=["GET"])
def birthday_yearly():
    try:
        dt = datetime.strptime(request.args["birthdate"], "%Y-%m-%d")
        year = int(request.args["year"])
    except:
        return jsonify({"error": "参数错误"}), 400

    lp = life_path_num(dt.year, dt.month, dt.day)
    yearly_num = life_path_num(year, 0, 0)  # 简化：年份的数根
    final_num = (lp + yearly_num) % 9 or 9

    # 运势映射（示例）
    YEARLY_MAP = {
        1: {"keywords": ["开创","独立"], "opp": "事业新布局", "risk": "单打独斗", "boost": "红色、创业沙龙", "warn": "急躁"},
        2: {"keywords": ["协作","耐心"], "opp": "人脉合作", "risk": "过度依赖", "boost": "蓝色、团队项目", "warn": "犹豫"},
        7: {"keywords": ["沉淀","智慧"], "opp": "深造与思考", "risk": "自我封闭", "boost": "银灰、读书会", "warn": "孤僻"}
        # …其余数字可按需要扩展
    }
    info = YEARLY_MAP.get(final_num, {"keywords": ["平稳"], "opp": "维持现状", "risk": "惯性", "boost": "白色", "warn": "懈怠"})

    transit_note = f"{get_zodiac(dt.month, dt.day)['name']}在今年会受到木星换座的影响，在外拓和资源吸纳上更有利。"

    return jsonify({
        "base_life_path": lp,
        "yearly_path": final_num,
        "keywords": info["keywords"],
        "opportunity_area": info["opp"],
        "risk_area": info["risk"],
        "transit_note": transit_note,
        "month_hint": "3月或9月",
        "lucky_boost": info["boost"],
        "warning_word": info["warn"],
        "summary_sentence": f"今年是{final_num}数引导的沉淀与选择之年，用你的{info['keywords'][0]}去换未来的空间。"
    })

if __name__ == "__main__":
    app.run(debug=True)