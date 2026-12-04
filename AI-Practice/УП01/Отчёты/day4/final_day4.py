title = input("Введите название проекта: ")
author = input("Введите имя автора: ")
group = input("Введите учебную группу: ")
members = int(input("Введите количество участников: "))
status = input("Введите текущий статус проекта: ")

technologies = ["Python", "LangChain", "Docker"]

project = {
    "title": title,
    "author": author,
    "group": group,
    "members": members,
    "status": status,
    "technologies": technologies
}

print("\nКарточка проекта")
print("Название проекта:", project["title"])
print("Автор:", project["author"])
print("Количество участников:", project["members"])
print("Список технологий:", project["technologies"])
print("Первая технология:", project["technologies"][0])
print("Последняя технология:", project["technologies"][-1])
print("Всего технологий:", len(project["technologies"]))

# Добавление новой технологии
new_tech = input("\nВведите ещё одну технологию для добавления: ")
project["technologies"].append(new_tech)

check_tech = input("Введите название технологии для проверки: ")
if check_tech in project["technologies"]:
    print(f"Технология '{check_tech}' используется в проекте.")
else:
    print(f"Технологии '{check_tech}' нет в списке проекта.")

new_status = input("Введите новый статус проекта: ")
project["status"] = new_status