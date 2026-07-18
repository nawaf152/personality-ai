from engine import analyze_personality

# إجابات مستخدم تجريبية
answers = [
    "B",
    "B",
    "D",
    "B",
    "C"
]

result = analyze_personality(answers)

print("الشخصية:", result["personality"])
print()
print("الوصف:", result["description"])
print()
print("نقطة القوة:", result["strength"])
print()
print("النصيحة:", result["advice"])
print()
print("الدرجات:", result["scores"])