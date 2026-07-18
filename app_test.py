from questions import questions
from personalities import get_personality


def calculate_result(user_answers):

    scores = {}

    for question, answer in zip(questions, user_answers):

        selected = question["options"][answer]

        for trait, value in selected["traits"].items():
            scores[trait] = scores.get(trait, 0) + value

    return scores



# إجابات مستخدم تجريبية
answers = [
    "B",
    "A",
    "C",
    "B",
    "D"
]


scores = calculate_result(answers)

personality = get_personality(scores)


print("\n--- نتيجة التحليل ---\n")

print("شخصيتك:", personality["name"])
print()
print("الوصف:")
print(personality["description"])

print()
print("نقطة القوة:")
print(personality["strength"])

print()
print("النصيحة:")
print(personality["advice"])

print()
print("الدرجات:")
print(scores)