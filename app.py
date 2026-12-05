from flask import Flask, jsonify, render_template


app = Flask(__name__)


me = {
    "name": "Аліна Блєднова",
    "initials": "АБ",
    "age": 19,
    "city": "Львів",
    "role": ".NET Developer та студентка Software Engineering",
    "summary": (
        "Розвиваюся у .NET та backend-розробці. Маю практичний досвід "
        "із C#, ASP.NET Core MVC, Entity Framework Core, SQL та вебтехнологіями."
    ),
    "github": "https://github.com/leonstar228",
    "education": "Навчаюся на спеціальності «Інженерія програмного забезпечення» у Львівській політехніці.",
    "skills": [
        "C#",
        "ASP.NET Core",
        "Entity Framework Core",
        "SQL",
        "HTML & CSS",
        "JavaScript",
        "React",
        "Python",
        "Git & GitHub",
        "Azure",
        "Docker",
        "Redis",
        "Keycloak",
        "Bootstrap",
        "Figma",
        "Java",
        "C++",
        "AI Tools",
    ],
}


projects = [
    {
        "id": 1,
        "title": "EduProcessManager",
        "type": "Дипломний проєкт і практика",
        "description": (
            "Платформа керування навчальним процесом із ролями, тестами, подіями, "
            "розкладом, навчальними матеріалами та автентифікацією."
        ),
        "technologies": ["ASP.NET Core MVC", "EF Core", "SQL Server"],
    },
    {
        "id": 2,
        "title": "Sonora",
        "type": "Командний Android-проєкт",
        "description": (
            "Музичний застосунок з автентифікацією, пошуком через Jamendo API, "
            "стримінгом, обраним, завантаженнями та офлайн-відтворенням."
        ),
        "technologies": ["Java", "Android SDK", "Room", "Jamendo API"],
    },
    {
        "id": 3,
        "title": "KitchenBattle",
        "type": "Командний вебпроєкт",
        "description": (
            "Платформа кулінарних змагань із рольовим доступом, оцінюванням рецептів, "
            "модерацією, рейтингами, статистикою та кешуванням."
        ),
        "technologies": ["ASP.NET Core", "Keycloak", "Redis", "SQLite", "Docker"],
    },
    {
        "id": 4,
        "title": "NFT Marketplace",
        "type": "Адаптивний frontend-проєкт",
        "description": (
            "Багатосторінковий NFT-маркетплейс за дизайном із Figma: каталог, "
            "деталі NFT, профілі авторів, рейтинги та підключення гаманця."
        ),
        "technologies": ["HTML", "CSS", "Figma"],
    },
    {
        "id": 5,
        "title": "E-Commerce Web Application",
        "type": "Full-stack командний проєкт",
        "description": (
            "Інтернет-магазин із каталогом товарів, взаємодією користувачів "
            "і повним циклом frontend- та backend-розробки."
        ),
        "technologies": ["Full-stack", "UI", "Teamwork"],
    },
]


@app.route("/")
def home():
    return render_template("index.html", me=me, projects=projects)


@app.route("/about")
def about():
    return render_template("about.html", me=me)


@app.route("/skills")
def skills():
    return render_template("skills.html", me=me)


@app.route("/project/<int:id>")
def project(id):
    selected_project = next((item for item in projects if item["id"] == id), None)
    if selected_project is None:
        return "Проєкт не знайдено", 404

    return render_template("project.html", me=me, project=selected_project)


@app.route("/api/me")
def api_me():
    return jsonify(me)


if __name__ == "__main__":
    app.run()
