from fastapi import FastAPI

app = FastAPI()

students = [
    {"Name": "Srushti", "Age": 19, "Skill": "Python"},
    {"Name": "Priya", "Age": 19, "Skill": "Python"},
    {"Name": "Anjali", "Age": 18, "Skill": "Python"},
    {"Name": "Rohan", "Age": 20, "Skill": "Java"},
    {"Name": "Meera", "Age": 19, "Skill": "Java"},
    {"Name": "Aarav", "Age": 21, "Skill": "Python"},
    {"Name": "Riya", "Age": 21, "Skill": "HTML"},
    {"Name": "Sneha", "Age": 22, "Skill": "CSS"},
    {"Name": "Kabir", "Age": 23, "Skill": "SQL"},
    {"Name": "Arjun", "Age": 24, "Skill": "JavaScript"},
    {"Name": "Ishita", "Age": 25, "Skill": "React"},
    {"Name": "Vihaan", "Age": 26, "Skill": "Node.js"},
    {"Name": "Ananya", "Age": 27, "Skill": "C++"},
    {"Name": "Diya", "Age": 28, "Skill": "TypeScript"},
    {"Name": "Kavya", "Age": 29, "Skill": "Tailwind CSS"},
]

@app.get("/")
def home():
    return {"message": "Hello Srushti, your Resume API is running!"}

@app.get("/students")
def get_students():
    return students

@app.get("/students/{name}")
def get_one_student(name: str):
    for s in students:
        if s["Name"] == name:
            return s
    return {"message": "Student not found"}

@app.get("/students/skill/{skill}")
def get_by_skill(skill: str):
    result = []
    for s in students:
        if s["Skill"] == skill:
            result.append(s)
    return result

@app.post("/students")
def add_student(student: dict):
    students.append(student)
    return student

@app.delete("/students/{name}")
def delete_student(name: str):
    for s in students:
        if s["Name"] == name:
            students.remove(s)
            return {"message": f"{name} deleted"}
    return {"message": "Student not found"}

@app.put("/students/{name}")
def update_student(name: str, new_data: dict):
    for s in students:
        if s["Name"] == name:
            s.update(new_data)
            return s
    return {"message": "Student not found"}

@app.get("/students/count")
def count_students():
    return {"total_students": len(students)} 

@app.get("/skills")
def get_all_skills():
    skills = []
    for s in students:
        if s["skill"] not in skills:
            skills.append(s["skill"])
    return {"skills": skills}
    
@app.get("/students/average-age")
def average_age():
    total = 0
    for s in students:
        total = total + s["age"]
    avg = total / len(students)
    return {"average_age": avg}

@app.get("/students/oldest")
def oldest_student():
    oldest = students[0]
    for s in students:
        if s["age"] > oldest["age"]:
            oldest = s
    return oldest   
    
@app.get("/students/youngest")
def youngest_student():
    youngest = students[0]
    for s in students:
        if s["age"] < youngest["age"]:
            youngest = s
    return youngest

@app.get("/students/age/{age}")
def get_students_by_age(age: int):
    result = []
    for s in students:
        if s["age"] == age:
            result.append(s)
    return result
    
@app.get("/students/older-than/{age}")
def get_older_than(age: int):
    result = []
    for s in students:
        if s["age"] > age:
            result.append(s)
    return result
    
@app.get("/students/younger-than/{age}")
def get_younger_than(age: int):
    result = []
    for s in students:
        if s["age"] < age:
            result.append(s)
    return result

@app.get("/students/skill/{skill}/count")
def count_by_skill(skill: str):
    count = 0
    for s in students:
        if skill in s["skills"]:
            count = count + 1
    return {"skill": skill, "count": count}
