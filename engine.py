personalities = {
    "العقل الاستراتيجي": {
        "description": "أنت شخص يميل إلى التحليل والتخطيط وفهم الأمور قبل اتخاذ القرار.",
        "strength": "التفكير المنظم ورؤية التفاصيل.",
        "advice": "لا تجعل البحث عن الخيار المثالي يؤخرك عن البدء."
    },

    "صانع الفرص": {
        "description": "أنت شخص يحب المبادرة ويرى الفرص ويتحرك عندما يحتاج الموقف إلى قرار.",
        "strength": "الشجاعة والتأثير.",
        "advice": "وازن بين سرعة القرار ودراسة التفاصيل."
    },

    "صاحب الرؤية": {
        "description": "لديك خيال واسع وتميل إلى الأفكار الجديدة والطرق المختلفة.",
        "strength": "الإبداع والابتكار.",
        "advice": "ركز على تحويل أفكارك إلى نتائج."
    },

    "صانع العلاقات": {
        "description": "تهتم بالناس وتعرف كيف تبني علاقات وتفهم الآخرين.",
        "strength": "التواصل والتعاطف.",
        "advice": "اهتم بنفسك كما تهتم بالآخرين."
    }
}


answer_points = {
    "A": {
        "creativity": 2,
        "courage": 2
    },

    "B": {
        "analysis": 3,
        "planning": 2
    },

    "C": {
        "social": 2,
        "empathy": 2
    },

    "D": {
        "planning": 3,
        "leadership": 1
    }
}


def analyze_personality(answers):

    scores = {}

    for answer in answers:
        for trait, value in answer_points[answer].items():
            scores[trait] = scores.get(trait, 0) + value


    if scores.get("analysis", 0) + scores.get("planning", 0) >= 5:
        result = "العقل الاستراتيجي"

    elif scores.get("leadership", 0) + scores.get("courage", 0) >= 5:
        result = "صانع الفرص"

    elif scores.get("social", 0) + scores.get("empathy", 0) >= 5:
        result = "صانع العلاقات"

    else:
        result = "صاحب الرؤية"


    return {
        "personality": result,
        **personalities[result],
        "scores": scores
    }