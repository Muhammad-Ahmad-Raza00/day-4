import pandas as pd
students = {
    "name": ["ali", "ahmad", "hamza", "usman", "zain"],
    "math": [78, 85, 90, 88, 95],
    "english": [80, 82, 91, 84, 89],
    "science": [75, 87, 93, 86, 92]
}
data = pd.DataFrame(students)
print("dataset loaded successfully")
print(data)