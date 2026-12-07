import copy
import re
from decimal import Decimal, InvalidOperation


def _format_years(years: int) -> str:
    n = abs(years) % 100
    last_digit = n % 10
    if 11 <= n <= 19:
        word = "років"
    elif last_digit == 1:
        word = "рік"
    elif 2 <= last_digit <= 4:
        word = "роки"
    else:
        word = "років"
    return f"{years} {word}"


class AgeDescriptor:
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name, None)

    def __set__(self, instance, value):
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError("Вік має бути цілим числом.")
        if value < 14 or value > 120:
            raise ValueError("Вік має бути в межах від 14 до 120 років.")
        setattr(instance, self.private_name, value)


class EmailDescriptor:
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name, None)

    def __set__(self, instance, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Email має бути непорожнім рядком.")
        email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not re.match(email_pattern, value.strip()):
            raise ValueError("Некоректний формат email.")
        setattr(instance, self.private_name, value.strip().lower())


class AverageGradeDescriptor:
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name, None)

    def __set__(self, instance, value):
        if isinstance(value, bool):
            raise ValueError("Середній бал не може бути булевим значенням.")
        try:
            grade = Decimal(str(value))
        except InvalidOperation:
            raise ValueError("Середній бал має бути числом.")
        if not grade.is_finite() or grade < Decimal("0") or grade > Decimal("100"):
            raise ValueError("Середній бал має бути в межах від 0 до 100.")
        setattr(instance, self.private_name, grade)


class HourlyRateDescriptor:
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name, None)

    def __set__(self, instance, value):
        if isinstance(value, bool):
            raise ValueError("Погодинна ставка не може бути булевим значенням.")
        try:
            rate = Decimal(str(value))
        except InvalidOperation:
            raise ValueError("Погодинна ставка має бути числом.")
        if not rate.is_finite() or rate <= Decimal("0"):
            raise ValueError("Погодинна ставка має бути додатнім числом.")
        setattr(instance, self.private_name, rate)


class Person:
    age = AgeDescriptor()
    email = EmailDescriptor()

    def __init__(self, first_name: str, last_name: str, age: int, email: str):
        self.first_name = self._validate_name(first_name, "Ім'я")
        self.last_name = self._validate_name(last_name, "Прізвище")
        self.age = age
        self.email = email

    @staticmethod
    def _validate_name(value: str, field_name: str) -> str:
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field_name} має бути непорожнім рядком.")
        return value.strip()

    def __str__(self):
        return f"{self.first_name} {self.last_name}, Вік: {self.age}, Email: {self.email}"


class Student(Person):
    average_grade = AverageGradeDescriptor()

    def __init__(self, first_name: str, last_name: str, age: int, email: str, average_grade, number_group, courses=None):
        super().__init__(first_name, last_name, age, email)
        self.average_grade = average_grade
        self.number_group = number_group
        self.courses = list(courses) if courses is not None else []

    def grade_category(self):
        if self.average_grade is None:
            return "Середній бал не встановлено"

        if self.average_grade >= Decimal("90"):
            return "Відмінник"
        elif self.average_grade >= Decimal("75"):
            return "Добрий"
        elif self.average_grade >= Decimal("60"):
            return "Задовільний"
        elif self.average_grade >= Decimal("50"):
            return "Посередній"
        else:
            return "Незадовільний"

    def __str__(self):
        courses_str = ", ".join(self.courses) if self.courses else "Немає курсів"
        return (
            f"{super().__str__()}, Середній бал: {self.average_grade}, "
            f"Категорія: {self.grade_category()}, Група: {self.number_group}, "
            f"Курси: {courses_str}"
        )

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade < other.average_grade

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade <= other.average_grade

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade == other.average_grade


class Teacher(Person):
    hourly_rate = HourlyRateDescriptor()

    def __init__(self, first_name: str, last_name: str, age: int, email: str, hourly_rate, experience_years, specialization=None):
        super().__init__(first_name, last_name, age, email)

        if isinstance(hourly_rate, str):
            hourly_rate = hourly_rate.strip().replace(",", ".")
            if not hourly_rate:
                raise ValueError("Погодинна ставка не може бути порожнім рядком.")
        self.hourly_rate = hourly_rate

        if isinstance(experience_years, bool) or not isinstance(experience_years, int):
            raise ValueError("Досвід має бути цілим числом.")
        if experience_years < 0:
            raise ValueError("Досвід не може бути від'ємним.")
        self.experience_years = experience_years

        if specialization is None:
            self.specialization = "Не вказано"
        else:
            self.specialization = self._validate_name(specialization, "Спеціалізація")

    def __str__(self):
        experience_str = _format_years(self.experience_years)
        return (
            f"{super().__str__()}, Погодинна ставка: {self.hourly_rate}, "
            f"Досвід: {experience_str}, Спеціалізація: {self.specialization}"
        )

    def __lt__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience_years < other.experience_years

    def __le__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience_years <= other.experience_years

    def __eq__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience_years == other.experience_years


class Administrator(Person):
    def __init__(self, first_name: str, last_name: str, age: int, email: str, position, access_level):
        super().__init__(first_name, last_name, age, email)
        self.position = self._validate_name(position, "Посада")
        self.access_level = self._validate_name(access_level, "Рівень доступу")

    def __str__(self):
        return f"{super().__str__()}, Посада: {self.position}, Рівень доступу: {self.access_level}"


class Prototype:
    def clone(self):
        return copy.deepcopy(self)


class CourseTemplate(Prototype):
    def __init__(self, title: str, hours: int, topics=None):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Назва курсу має бути непорожнім рядком.")
        if isinstance(hours, bool) or not isinstance(hours, int) or hours <= 0:
            raise ValueError("Кількість годин має бути додатним цілим числом.")
        self.title = title.strip()
        self.hours = hours
        self.topics = list(topics) if topics is not None else []

    def __str__(self):
        topics_str = ", ".join(self.topics) if self.topics else "Без тем"
        return f"Курс '{self.title}' ({self.hours} год.): {topics_str}"


class StudyPlan(Prototype):
    def __init__(self, name: str, courses=None):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва навчального плану має бути непорожнім рядком.")
        self.name = name.strip()
        self.courses = list(courses) if courses is not None else []

    def __str__(self):
        titles = [c.title if hasattr(c, "title") else str(c) for c in self.courses]
        courses_str = ", ".join(titles) if titles else "Порожній план"
        return f"План '{self.name}': [{courses_str}]"


class StudyGroup(Prototype):
    def __init__(self, group_name: str, study_plan=None, students=None, teacher=None):
        if not isinstance(group_name, str) or not group_name.strip():
            raise ValueError("Назва групи має бути непорожнім рядком.")
        self.group_name = group_name.strip()
        self.study_plan = study_plan
        self.students = list(students) if students is not None else []
        self.teacher = teacher

    def __str__(self):
        students_str = (
            ", ".join(f"{s.first_name} {s.last_name}" for s in self.students)
            if self.students
            else "Немає студентів"
        )
        plan_str = self.study_plan.name if self.study_plan else "Без плану"
        teacher_str = f"{self.teacher.first_name} {self.teacher.last_name}" if self.teacher else "Без викладача"
        return (
            f"Група {self.group_name} | План: {plan_str} | "
            f"Викладач: {teacher_str} | Студенти: {students_str}"
        )
        
if __name__ == "__main__":
    print("=== 1. Студенти та порівняння за середнім балом ===")
    s1 = Student("Олена", "Ткаченко", 19, "olena@example.com", "92.5", "PY-101", ["Python"])
    s2 = Student("Максим", "Бондар", 21, "max@example.com", "78", "PY-101", ["Python"])
    s3 = Student("Ірина", "Козак", 20, "iryna@example.com", "92.5", "PY-101", ["Python"])

    print(s1)
    print(s2)
    print("s2 < s1:", s2 < s1)
    print("s2 <= s1:", s2 <= s1)
    print("s1 == s3:", s1 == s3)

    print("\n=== 2. Викладачі, відмінювання років та порівняння за досвідом ===")
    t1 = Teacher("Ігор", "Мельник", 34, "igor@example.com", "650,50", 1, "Python")
    t2 = Teacher("Наталія", "Савченко", 29, "nataliia@example.com", 500, 3)
    t3 = Teacher("Олег", "Сидоренко", 42, "oleh@example.com", 800, 6, "Data Science")

    print(t1)
    print(t2)
    print(t3)
    print("t1 < t2:", t1 < t2)
    print("t2 <= t3:", t2 <= t3)
    print("t1 == t3:", t1 == t3)

    print("\n=== 3. Адміністратор ===")
    admin = Administrator("Анна", "Ковальчук", 28, "anna@example.com", "Керівник відділу", "full_access")
    print(admin)

    print("\n=== 4. Prototype: незалежність копій ===")
    course_proto = CourseTemplate("Python Base", 40, ["Змінні", "Цикли"])
    course_copy = course_proto.clone()
    course_copy.topics.append("Функції")

    plan_proto = StudyPlan("Backend Developer", [course_proto])
    plan_copy = plan_proto.clone()
    plan_copy.courses.append(CourseTemplate("Git & Docker", 16, ["Git", "Compose"]))

    group_proto = StudyGroup("PY-101", study_plan=plan_proto, students=[s1], teacher=t1)
    group_copy = group_proto.clone()
    group_copy.group_name = "PY-102"
    group_copy.students.append(s2)

    print("Оригінал курсу:", course_proto)
    print("Клон курсу:    ", course_copy)
    print("Оригінал плану:", plan_proto)
    print("Клон плану:    ", plan_copy)
    print("Оригінал групи:", group_proto)
    print("Клон групи:    ", group_copy)

    print("\n=== 5. Перевірка помилок валідації ===")
    for label, fn in [
        ("Вік менше 14", lambda: Person("Тест", "Тест", 12, "a@b.ua")),
        ("Вік як bool", lambda: Person("Тест", "Тест", True, "a@b.ua")),
        ("Некоректний email", lambda: Person("Тест", "Тест", 20, "не_пошта")),
        ("Бал > 100", lambda: Student("Тест", "Тест", 20, "a@b.ua", 105, "G1")),
        ("Ставка <= 0", lambda: Teacher("Тест", "Тест", 25, "a@b.ua", 0, 2)),
    ]:
        try:
            fn()
        except ValueError as err:
            print(f"{label} -> спіймано ValueError: {err}")