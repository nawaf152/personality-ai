def generate_profile(report):

    personality_text = report["summary"]

    top = report["top_traits"]

    main_strengths = []

    for item in top:
        main_strengths.append(
            f"{item['name']} ({item['score']}%)"
        )


    profile = {

        "title": "تحليلك الشخصي",

        "summary": personality_text,


        "strengths": main_strengths,


        "thinking": 
        "تميل إلى اتخاذ قراراتك بناءً على طريقتك الخاصة في فهم المواقف وتحليلها.",


        "work":
        "غالباً تنجح أكثر في البيئات التي تسمح لك باستخدام نقاط قوتك وتحويل أفكارك إلى نتائج.",


        "relationships":
        "أسلوبك في التعامل مع الآخرين يعكس الطريقة التي تفهم بها نفسك ومن حولك.",


        "development":
        "كل شخصية لديها جوانب قوية وجوانب يمكن تطويرها، والتوازن هو مفتاح النمو."

    }


    return profile