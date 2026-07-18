personality_types = {

    "العقل الاستراتيجي": {
        "needs": ["analysis", "planning"],
        "description": "شخص يفكر بعمق ويحب فهم الأمور قبل اتخاذ القرارات.",
        "strength": "التحليل والتخطيط.",
        "advice": "لا تجعل التفكير الكثير يؤخر خطواتك."
    },

    "صانع الفرص": {
        "needs": ["leadership", "courage"],
        "description": "شخص يحب المبادرة وتحويل الأفكار إلى خطوات.",
        "strength": "الجرأة واتخاذ القرار.",
        "advice": "وازن بين السرعة ودراسة التفاصيل."
    },

    "صاحب الرؤية": {
        "needs": ["creativity", "analysis"],
        "description": "شخص لديه خيال واسع ويبحث عن أفكار جديدة.",
        "strength": "الإبداع ورؤية الاحتمالات.",
        "advice": "ركز على إكمال أهم أفكارك."
    },

    "صانع العلاقات": {
        "needs": ["social", "empathy"],
        "description": "شخص يفهم الآخرين ويبني علاقات قوية.",
        "strength": "التواصل والتعاطف.",
        "advice": "لا تنسَ الاهتمام بنفسك."
    },

    "الحضور الهادئ": {
        "needs": ["balance", "empathy"],
        "description": "شخص متزن يستمع ويفكر قبل التصرف.",
        "strength": "الهدوء وفهم المواقف.",
        "advice": "حوّل أفكارك إلى قرارات."
    }

}


def get_personality(scores):

    best_name = None
    best_score = 0

    for name, data in personality_types.items():

        score = 0

        for trait in data["needs"]:
            score += scores.get(trait, 0)

        if score > best_score:
            best_score = score
            best_name = name

    return personality_types[best_name] | {
        "name": best_name
    }