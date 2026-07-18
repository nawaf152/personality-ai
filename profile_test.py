from report import create_report
from profile_generator import generate_profile


scores = {
    "analysis": 6,
    "planning": 5,
    "social": 3,
    "leadership": 2,
    "balance": 3
}


report = create_report(scores)

profile = generate_profile(report)


print("\n====", profile["title"], "====\n")

print(profile["summary"])

print("\nأبرز صفاتك:")
for item in profile["strengths"]:
    print("-", item)

print("\nطريقة تفكيرك:")
print(profile["thinking"])

print("\nفي العمل:")
print(profile["work"])

print("\nفي العلاقات:")
print(profile["relationships"])

print("\nنقطة التطوير:")
print(profile["development"])