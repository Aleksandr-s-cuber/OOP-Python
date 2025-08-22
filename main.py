# # Задача 1
# class Mentor:
#     def __init__(self, name, surname):
#         self.name = name
#         self.surname = surname
#         self.courses_attached = []
#
# class Lecturer(Mentor):
#     def __init__(self, name, surname):
#         super().__init__(name, surname)
#
#
# class Reviewer(Mentor):
#     def __init__(self, name, surname):
#         super().__init__(name, surname)
#
#
# class Student:
#     def __init__(self, name, surname, gender):
#         self.name = name
#         self.surname = surname
#         self.gender = gender
#         self.finished_courses = []
#         self.courses_in_progress = []
#         self.grades = {}
#
#
#     def rate_hw(self, student, course, grade):
#         if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
#             if course in student.grades:
#                 student.grades[course] += [grade]
#             else:
#                 student.grades[course] = [grade]
#         else:
#             return 'Ошибка'
#
#
#
#
# lecturer = Lecturer('Иван', 'Иванов')
# reviewer = Reviewer('Пётр', 'Петров')
#
# print(isinstance(lecturer, Mentor))
# print(isinstance(reviewer, Mentor))
# print(lecturer.courses_attached)
# print(reviewer.courses_attached)
#


# Задача 2


# class Student:
#     def __init__(self, name, surname, gender):
#         self.name = name
#         self.surname = surname
#         self.gender = gender
#         self.finished_courses = []
#         self.courses_in_progress = []
#         self.grades = {}
#
#     def rate_lecture(self, lecturer, course, grade):
#         if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
#             if course in lecturer.grades:
#                 lecturer.grades[course] += [grade]
#             else:
#                 lecturer.grades[course] = [grade]
#         else:
#             return 'Ошибка'
#
#
# class Mentor:
#     def __init__(self, name, surname):
#         self.name = name
#         self.surname = surname
#         self.courses_attached = []
#
#
# class Lecturer(Mentor):
#     def __init__(self, name, surname):
#         super().__init__(name, surname)
#         self.grades = {}  # Добавили атрибут grades
#
#
# class Reviewer(Mentor):
#     def __init__(self, name, surname):
#         super().__init__(name, surname)
#
#     def rate_hw(self, student, course, grade):
#         if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
#             if course in student.grades:
#                 student.grades[course] += [grade]
#             else:
#                 student.grades[course] = [grade]
#         else:
#             return 'Ошибка'
#
#
# # Пример использования
# best_student = Student('Ruoy', 'Eman', 'your_gender')
# best_student.finished_courses += ['Git']
# best_student.courses_in_progress += ['Python']
# best_student.grades['Git'] = [10, 10, 10, 10, 10]
# best_student.grades['Python'] = [10, 10]
#
# cool_mentor = Mentor('Some', 'Buddy')
# cool_mentor.courses_attached += ['Python']
#
# lecturer = Lecturer('Иван', 'Иванов')
# reviewer = Reviewer('Пётр', 'Петров')
# student = Student('Алёхина', 'Ольга', 'Ж')
#
# student.courses_in_progress += ['Python', 'Java']
# lecturer.courses_attached += ['Python', 'C++']
# reviewer.courses_attached += ['Python', 'C++']
#
# print(student.rate_lecture(lecturer, 'Python', 7))  # None
# print(student.rate_lecture(lecturer, 'Java', 8))  # Ошибка
# print(student.rate_lecture(lecturer, 'С++', 8))  # Ошибка
# print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка
#
# print(lecturer.grades)  # {'Python': [7]}
# reviewer.rate_hw(student, 'Python', 9)
# print(student.grades)


#Задача 3



# class Student:
#     def __init__(self, name, surname, gender):
#         self.name = name
#         self.surname = surname
#         self.gender = gender
#         self.finished_courses = []
#         self.courses_in_progress = []
#         self.grades = {}
#
#     def rate_lecture(self, lecturer, course, grade):
#         if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
#             if course in lecturer.grades:
#                 lecturer.grades[course] += [grade]
#             else:
#                 lecturer.grades[course] = [grade]
#         else:
#             return 'Ошибка'
#
#     def __str__(self):
#         courses_in_progress_string = ", ".join(self.courses_in_progress)
#         finished_courses_string = ", ".join(self.finished_courses)
#         average_grade = self.get_average_grade()
#
#         return (f"Имя: {self.name}\n"
#                 f"Фамилия: {self.surname}\n"
#                 f"Средняя оценка за домашние задания: {average_grade:.1f}\n"  # Форматирование до 1 знака после запятой
#                 f"Курсы в процессе изучения: {courses_in_progress_string}\n"
#                 f"Пройденные курсы: {finished_courses_string}")
#
#     def get_average_grade(self):
#         all_grades = []
#         for course_grades in self.grades.values():
#             all_grades.extend(course_grades)
#         if not all_grades:
#             return 0
#         return sum(all_grades) / len(all_grades)
#
#     def __lt__(self, other):
#         if not isinstance(other, Student):
#             raise TypeError("Операнд справа должен быть типа Student")
#         return self.get_average_grade() < other.get_average_grade()
#
#     def __le__(self, other):
#         if not isinstance(other, Student):
#             raise TypeError("Операнд справа должен быть типа Student")
#         return self.get_average_grade() <= other.get_average_grade()
#
#     def __eq__(self, other):
#         if not isinstance(other, Student):
#             raise TypeError("Операнд справа должен быть типа Student")
#         return self.get_average_grade() == other.get_average_grade()
#
#     def __ne__(self, other):
#         if not isinstance(other, Student):
#             raise TypeError("Операнд справа должен быть типа Student")
#         return self.get_average_grade() != other.get_average_grade()
#
#     def __gt__(self, other):
#         if not isinstance(other, Student):
#             raise TypeError("Операнд справа должен быть типа Student")
#         return self.get_average_grade() > other.get_average_grade()
#
#     def __ge__(self, other):
#         if not isinstance(other, Student):
#             raise TypeError("Операнд справа должен быть типа Student")
#         return self.get_average_grade() >= other.get_average_grade()
#
#
# class Mentor:
#     def __init__(self, name, surname):
#         self.name = name
#         self.surname = surname
#         self.courses_attached = []
#
#     def __str__(self):
#         return f"Имя: {self.name}\nФамилия: {self.surname}"
#
#
# class Lecturer(Mentor):
#     def __init__(self, name, surname):
#         super().__init__(name, surname)
#         self.grades = {}  # Добавили атрибут grades
#
#     def __str__(self):
#         average_grade = self.get_average_grade()
#         return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {average_grade:.1f}"  # Форматирование до 1 знака после запятой
#
#     def get_average_grade(self):
#         all_grades = []
#         for course_grades in self.grades.values():
#             all_grades.extend(course_grades)
#         if not all_grades:
#             return 0
#         return sum(all_grades) / len(all_grades)
#
#     def __lt__(self, other):
#         if not isinstance(other, Lecturer):
#             raise TypeError("Операнд справа должен быть типа Lecturer")
#         return self.get_average_grade() < other.get_average_grade()
#
#     def __le__(self, other):
#         if not isinstance(other, Lecturer):
#             raise TypeError("Операнд справа должен быть типа Lecturer")
#         return self.get_average_grade() <= other.get_average_grade()
#
#     def __eq__(self, other):
#         if not isinstance(other, Lecturer):
#             raise TypeError("Операнд справа должен быть типа Lecturer")
#         return self.get_average_grade() == other.get_average_grade()
#
#     def __ne__(self, other):
#         if not isinstance(other, Lecturer):
#             raise TypeError("Операнд справа должен быть типа Lecturer")
#         return self.get_average_grade() != other.get_average_grade()
#
#     def __gt__(self, other):
#         if not isinstance(other, Lecturer):
#             raise TypeError("Операнд справа должен быть типа Lecturer")
#         return self.get_average_grade() > other.get_average_grade()
#
#     def __ge__(self, other):
#         if not isinstance(other, Lecturer):
#             raise TypeError("Операнд справа должен быть типа Lecturer")
#         return self.get_average_grade() >= other.get_average_grade()
#
#
# class Reviewer(Mentor):  # Добавлен класс Reviewer
#     def __init__(self, name, surname):
#         super().__init__(name, surname)
#
#     def rate_hw(self, student, course, grade):
#         if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
#             if course in student.grades:
#                 student.grades[course] += [grade]
#             else:
#                 student.grades[course] = [grade]
#         else:
#             return 'Ошибка'
#
#
# # Пример использования
# student1 = Student("Руой", "Эман", "your_gender")
# student1.courses_in_progress = ["Python", "Git"]
# student1.finished_courses = ["Введение в программирование"]
# student1.grades = {"Python": [10, 10, 10], "Git": [9, 9, 9]}
#
# student2 = Student("Some", "Buddy", "your_gender")
# student2.courses_in_progress = ["Python", "Git"]
# student2.finished_courses = ["Введение в программирование"]
# student2.grades = {"Python": [7, 8, 9], "Git": [9, 9, 10]}
#
# lecturer1 = Lecturer("Some", "One")
# lecturer1.courses_attached = ["Python"]
# lecturer1.grades = {"Python": [9, 10, 9]}
#
# lecturer2 = Lecturer("Another", "Person")
# lecturer2.courses_attached = ["Python"]
# lecturer2.grades = {"Python": [8, 8, 7]}
#
# reviewer1 = Reviewer("Some", "Reviewer")
# reviewer1.courses_attached = ["Python"]
#
# print(student1)
# print(student2)
# print(lecturer1)
# print(lecturer2)
# print(reviewer1)  # Вывод для проверяющего
#
# print(f"Студент 1 < Студент 2: {student1 < student2}")
# print(f"Лектор 1 > Лектор 2: {lecturer1 > lecturer2}")


# Задача 4

# class Student:
#     def __init__(self, name, surname, gender):
#         self.name = name
#         self.surname = surname
#         self.gender = gender
#         self.finished_courses = []
#         self.courses_in_progress = []
#         self.grades = {}
#
#     def rate_lecture(self, lecturer, course, grade):
#         if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
#             if course in lecturer.grades:
#                 lecturer.grades[course] += [grade]
#             else:
#                 lecturer.grades[course] = [grade]
#         else:
#             return 'Ошибка'
#
#     def __str__(self):
#         courses_in_progress_string = ", ".join(self.courses_in_progress)
#         finished_courses_string = ", ".join(self.finished_courses)
#         average_grade = self.get_average_grade()
#
#         return (f"Имя: {self.name}\n"
#                 f"Фамилия: {self.surname}\n"
#                 f"Средняя оценка за домашние задания: {average_grade:.1f}\n"  # Форматирование до 1 знака после запятой
#                 f"Курсы в процессе изучения: {courses_in_progress_string}\n"
#                 f"Пройденные курсы: {finished_courses_string}")
#
#     def get_average_grade(self):
#         all_grades = []
#         for course_grades in self.grades.values():
#             all_grades.extend(course_grades)
#         if not all_grades:
#             return 0
#         return sum(all_grades) / len(all_grades)
#
#     def __lt__(self, other):
#         if not isinstance(other, Student):
#             raise TypeError("Операнд справа должен быть типа Student")
#         return self.get_average_grade() < other.get_average_grade()
#
#     def __le__(self, other):
#         if not isinstance(other, Student):
#             raise TypeError("Операнд справа должен быть типа Student")
#         return self.get_average_grade() <= other.get_average_grade()
#
#     def __eq__(self, other):
#         if not isinstance(other, Student):
#             raise TypeError("Операнд справа должен быть типа Student")
#         return self.get_average_grade() == other.get_average_grade()
#
#     def __ne__(self, other):
#         if not isinstance(other, Student):
#             raise TypeError("Операнд справа должен быть типа Student")
#         return self.get_average_grade() != other.get_average_grade()
#
#     def __gt__(self, other):
#         if not isinstance(other, Student):
#             raise TypeError("Операнд справа должен быть типа Student")
#         return self.get_average_grade() > other.get_average_grade()
#
#     def __ge__(self, other):
#         if not isinstance(other, Student):
#             raise TypeError("Операнд справа должен быть типа Student")
#         return self.get_average_grade() >= other.get_average_grade()
#
#
# class Mentor:
#     def __init__(self, name, surname):
#         self.name = name
#         self.surname = surname
#         self.courses_attached = []
#
#     def __str__(self):
#         return f"Имя: {self.name}\nФамилия: {self.surname}"
#
#
# class Lecturer(Mentor):
#     def __init__(self, name, surname):
#         super().__init__(name, surname)
#         self.grades = {}  # Добавили атрибут grades
#
#     def __str__(self):
#         average_grade = self.get_average_grade()
#         return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {average_grade:.1f}"  # Форматирование до 1 знака после запятой
#
#     def get_average_grade(self):
#         all_grades = []
#         for course_grades in self.grades.values():
#             all_grades.extend(course_grades)
#         if not all_grades:
#             return 0
#         return sum(all_grades) / len(all_grades)
#
#     def __lt__(self, other):
#         if not isinstance(other, Lecturer):
#             raise TypeError("Операнд справа должен быть типа Lecturer")
#         return self.get_average_grade() < other.get_average_grade()
#
#     def __le__(self, other):
#         if not isinstance(other, Lecturer):
#             raise TypeError("Операнд справа должен быть типа Lecturer")
#         return self.get_average_grade() <= other.get_average_grade()
#
#     def __eq__(self, other):
#         if not isinstance(other, Lecturer):
#             raise TypeError("Операнд справа должен быть типа Lecturer")
#         return self.get_average_grade() == other.get_average_grade()
#
#     def __ne__(self, other):
#         if not isinstance(other, Lecturer):
#             raise TypeError("Операнд справа должен быть типа Lecturer")
#         return self.get_average_grade() != other.get_average_grade()
#
#     def __gt__(self, other):
#         if not isinstance(other, Lecturer):
#             raise TypeError("Операнд справа должен быть типа Lecturer")
#         return self.get_average_grade() > other.get_average_grade()
#
#     def __ge__(self, other):
#         if not isinstance(other, Lecturer):
#             raise TypeError("Операнд справа должен быть типа Lecturer")
#         return self.get_average_grade() >= other.get_average_grade()
#
#
# class Reviewer(Mentor):  # Добавлен класс Reviewer
#     def __init__(self, name, surname):
#         super().__init__(name, surname)
#
#     def rate_hw(self, student, course, grade):
#         if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
#             if course in student.grades:
#                 student.grades[course] += [grade]
#             else:
#                 student.grades[course] = [grade]
#         else:
#             return 'Ошибка'
#
#     def __str__(self):
#         return super().__str__()  # Используем __str__ от Mentor
#
# def calculate_average_hw_grade(students, course):
#     """
#     Подсчитывает средний балл за домашние задания по всем студентам в рамках конкретного курса.
#     """
#     all_grades = []
#     for student in students:
#         if course in student.grades:
#             all_grades.extend(student.grades[course])
#     if not all_grades:
#         return 0
#     return sum(all_grades) / len(all_grades)
#
#
# def calculate_average_lecture_grade(lecturers, course):
#     """
#     Подсчитывает средний балл за лекции всех преподавателей в рамках курса.
#     """
#     all_grades = []
#     for lecturer in lecturers:
#         if course in lecturer.grades:
#             all_grades.extend(lecturer.grades[course])
#     if not all_grades:
#         return 0
#     return sum(all_grades) / len(all_grades)
#
#
#
# student1 = Student("Руой", "Эман", "your_gender")
# student1.courses_in_progress = ["Python", "Git"]
# student1.finished_courses = ["Введение в программирование"]
# student1.grades = {"Python": [10, 10, 10], "Git": [9, 9, 9]}
#
# student2 = Student("Some", "Buddy", "your_gender")
# student2.courses_in_progress = ["Python", "Git"]
# student2.finished_courses = ["Введение в программирование"]
# student2.grades = {"Python": [7, 8, 9], "Git": [9, 9, 10]}
#
# student3 = Student("Alice", "Wonderland", "female")
# student3.courses_in_progress = ["Python"]
# student3.grades = {"Python": [8, 9, 8]}
#
# student4 = Student("Bob", "The Builder", "male")
# student4.courses_in_progress = ["Python"]
# student4.grades = {"Python": [9, 10, 9]}
#
#
# lecturer1 = Lecturer("Some", "One")
# lecturer1.courses_attached = ["Python"]
# lecturer1.grades = {"Python": [9, 10, 9]}
#
# lecturer2 = Lecturer("Another", "Person")
# lecturer2.courses_attached = ["Python"]
# lecturer2.grades = {"Python": [8, 8, 7]}
#
# lecturer3 = Lecturer("John", "Doe")
# lecturer3.courses_attached = ["Python"]
# lecturer3.grades = {"Python": [10, 9, 10]}
#
# lecturer4 = Lecturer("Jane", "Smith")
# lecturer4.courses_attached = ["Python"]
# lecturer4.grades = {"Python": [9, 8, 9]}
#
# reviewer1 = Reviewer("Some", "Reviewer")
# reviewer1.courses_attached = ["Python"]
#
# reviewer2 = Reviewer("Another", "Reviewer")
# reviewer2.courses_attached = ["Python", "Git"]
#
#
# student1.rate_lecture(lecturer1, "Python", 10)
# reviewer1.rate_hw(student1, "Python", 9)
# reviewer2.rate_hw(student2, "Python", 8)
#
#
#
# print("Students:")
# print(student1)
# print(student2)
# print(student3)
# print(student4)
#
# print("\nLecturers:")
# print(lecturer1)
# print(lecturer2)
# print(lecturer3)
# print(lecturer4)
#
# print("\nReviewers:")
# print(reviewer1)
# print(reviewer2)
#
#
# # Сравнение студентов и лекторов
# print(f"\nСтудент 1 < Студент 2: {student1 < student2}")
# print(f"Лектор 1 > Лектор 2: {lecturer1 > lecturer2}")
#
# # Вызов функций для подсчета средних оценок
# students_list = [student1, student2, student3, student4]
# lecturers_list = [lecturer1, lecturer2, lecturer3, lecturer4]
#
# average_hw_grade_python = calculate_average_hw_grade(students_list, "Python")
# average_lecture_grade_python = calculate_average_lecture_grade(lecturers_list, "Python")
#
# print(f"\nСредний балл за домашние задания по Python: {average_hw_grade_python:.1f}")
# print(f"Средний балл за лекции по Python: {average_lecture_grade_python:.1f}")