from report import create_report


scores = {
    "analysis": 6,
    "planning": 5,
    "social": 3,
    "leadership": 2,
    "balance": 3
}


result = create_report(scores)


print("ملخص الشخصية:")
print(result["summary"])

print("\nأقوى الصفات:")

for item in result["top_traits"]:
    print(
        item["name"],
        "-",
        item["score"],
        "%"
    )