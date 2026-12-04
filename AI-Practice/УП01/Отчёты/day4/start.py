# Задание 1
tech = ["Python", "Docker", "Git"]
print(tech)
print(tech[0])
print(tech[-1])

# Задание 2
grades = [5, 4, 5, 4]
print(grades[1])
print(len(grades))

# Задание 3
subjects = ["Математика", "Физика", "Информатика", "История"]
subjects[2] = "Программирование"
print(subjects)

# Задание 4
langs = ["Python", "JavaScript"]
langs.append("C++")
print(langs)

# Задание 5
langs_insert = ['Python', 'C++']
langs_insert.insert(1, "Java")
print(langs_insert)

# Задание 6
tools = ["VS Code", "Git", "Docker", "Postman", "Linux"]
tools.remove("Postman")
print(tools)
tools.pop(1)
print(tools)

# Задание 7
it_stack = ["Python", "SQL", "Git", "Linux", "Docker"]
user_tech = input("Введите название технологии: ")
print(user_tech in it_stack)

# Задание 8
allowed_ext = ['.txt', '.csv', '.json']
ext = input("Введите расширение файла (например, .txt): ")
if ext in allowed_ext:
    print("Расширение разрешено")
else:
    print("Расширение запрещено")

# Задание 9
student = {
    "name": "Иван",
    "group": "1ИИ-1-11",
    "age": 18
}
print(student["name"])
print(student["group"])
print(student["age"])

# Задание 10
student["age"] = 19
student["speciality"] = "Информационные системы и программирование"
print(student)

# Задание 11
student["city"] = "Москва"
student.pop("city")
print(student)

# Задание 12
s_name = input("Введите имя: ")
s_group = input("Введите группу: ")
s_age = int(input("Введите возраст: "))
s_spec = input("Введите специальность: ")

student_form = {
    "name": s_name,
    "group": s_group,
    "age": s_age,
    "speciality": s_spec
}
print(student_form)

# Задание 13
new_group = input("Введите новую группу: ")
student_form["group"] = new_group
print(student_form)

# Задание 14
student_skills = {
    "name": "Анна",
    "group": "1ИИ-1-11",
    "skills": ["Python", "Git", "AI"]
}
print(student_skills["name"])
print(student_skills["skills"])
print(student_skills["skills"][0])
print(student_skills["skills"][-1])

# Задание 15
student_skills["skills"].append("Linux")
print(student_skills)

# Задание 16
languages = ["Python", "Java", "C++"]
print(languages[2])
languages.append("Go")
languages.remove("Python")
print(languages)

# Задание 17
student_err = {
    "name": "Анна",
    "age": 18,
    "group": "1ИИ-1-11"
}
print(student_err["name"])
student_err["age"] = 19
student_err["city"] = "Москва" 
print(student_err)

# Задание 18
dev_tools = ["Git", "Docker", "VS Code", "PyCharm"]
tool_input = input("Введите название инструмента: ")
if tool_input in dev_tools:
    print("Инструмент уже есть в списке.")
else:
    dev_tools.append(tool_input)
    print("Обновлённый список:", dev_tools)

# Задание 19
project = {
    "title": input("Название проекта: "),
    "author": input("Имя автора: "),
    "members": int(input("Количество участников: ")),
    "status": input("Статус проекта: ")
}
print("Название:", project["title"])
print("Автор:", project["author"])
print("Участников:", project["members"])
print("Статус:", project["status"])

# Задание 20
project["technologies"] = ["Python", "FastAPI", "PostgreSQL"]
print("Проект:", project["title"])
print("Все технологии:", project["technologies"])
print("Первая технология:", project["technologies"][0])
