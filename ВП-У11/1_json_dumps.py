import json

student = {
    "name": "Иван",
    "faculty_number": 121223001,
    "grades": [5.50, 6.00, 4.75],
    "active": True,
    "scholarship": None,
    "address": {"city": "София", "street": "бул. Климент Охридски 8"},
}

json_object = json.dumps(student, indent=4, ensure_ascii=False)

print("Python обект:", type(student))
print(student)
print()
print("JSON данни:", type(json_object))
print(json_object)
