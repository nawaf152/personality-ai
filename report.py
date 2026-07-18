from traits import traits


def create_report(scores):

    all_scores = {}

    for trait in traits:
        all_scores[trait] = scores.get(trait, 0)


    total = sum(all_scores.values())

    if total == 0:
        total = 1


    percentages = {}

    for key, value in all_scores.items():
        percentages[key] = round((value / total) * 100)


    sorted_traits = sorted(
        percentages.items(),
        key=lambda x: x[1],
        reverse=True
    )


    top_traits = sorted_traits[:3]


    report = {
        "top_traits": []
    }


    for trait, percent in top_traits:

        report["top_traits"].append({
            "name": traits[trait]["name"],
            "score": percent,
            "description": traits[trait]["description"]
        })


    strongest = top_traits[0][0]


    summaries = {

        "analysis": "تميل إلى فهم الأمور بعمق وتحليل التفاصيل قبل اتخاذ القرار.",

        "creativity": "لديك فضول تجاه الأفكار الجديدة وتحب اكتشاف طرق مختلفة.",

        "social": "تهتم بالتواصل وبناء علاقات قوية مع الآخرين.",

        "balance": "تميل إلى الهدوء والحفاظ على التوازن في المواقف.",

        "leadership": "لديك ميل للمبادرة وتحمل المسؤولية.",

        "planning": "تحب التنظيم وتحويل الأفكار إلى خطوات واضحة.",

        "empathy": "تهتم بفهم الآخرين ومراعاة مشاعرهم.",

        "courage": "تحب التجربة ولا تخشى خوض التحديات."
    }


    report["summary"] = summaries.get(
        strongest,
        "لديك مزيج متنوع من الصفات الشخصية."
    )


    report["percentages"] = percentages


    return report