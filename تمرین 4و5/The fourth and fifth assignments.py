# tamrin 4

class Student:
    def __init__(self, family):
        self.family = family
        self.grades = []

    def add_grade(self, lesson, score, units):
        self.grades.append({
            "lesson": lesson,
            "score": score,
            "units": units
        })

    def calculate_average(self):
        total_scores = sum(
            grade["score"] * grade["units"]
            for grade in self.grades
        )

        total_units = sum(
            grade["units"]
            for grade in self.grades
        )

        return total_scores / total_units


students = []


def add_student():
    family = input("نام خانوادگی دانشجو: ")
    student = Student(family)

    count = int(input("تعداد درس‌ها: "))

    for i in range(count):
        print(f"\nدرس شماره {i + 1}")

        lesson = input("نام درس: ")
        score = float(input("نمره: "))
        units = int(input("تعداد واحد: "))

        if not 0 <= score <= 20 or units <= 0:
            print("نمره یا تعداد واحد نامعتبر است!")
            return

        student.add_grade(lesson, score, units)

    students.append(student)
    print("\nاطلاعات دانشجو با موفقیت ثبت شد.")


def show_students():
    if not students:
        print("هنوز دانشجویی ثبت نشده است.")
        return

    for student in students:
        print(
            f"نام خانوادگی: {student.family} | "
            f"معدل: {student.calculate_average():.2f}"
        )


def sort_students():
    sorted_students = sorted(
        students,
        key=lambda s: s.calculate_average(),
        reverse=True
    )

    print("\nلیست دانشجویان بر اساس معدل:")

    for student in sorted_students:
        print(
            student.family,
            "معدل:",
            round(student.calculate_average(), 2)
        )


def show_min_max():
    if not students:
        print("دانشجویی ثبت نشده است.")
        return

    highest = max(students, key=lambda s: s.calculate_average())
    lowest = min(students, key=lambda s: s.calculate_average())

    print("\nبیشترین معدل:")
    print(highest.family, highest.calculate_average())

    print("\nکمترین معدل:")
    print(lowest.family, lowest.calculate_average())


def show_probation():
    probation_students = [
        student for student in students
        if student.calculate_average() < 12
    ]

    print("\nدانشجویان مشروط‌شده:")

    if not probation_students:
        print("هیچ دانشجویی مشروط نشده است.")
        return

    for student in probation_students:
        print(
            student.family,
            "معدل:",
            round(student.calculate_average(), 2)
        )


while True:
    print("\n========== مدیریت نمرات دانشجویان ==========")
    print("1. ثبت دانشجوی جدید")
    print("2. نمایش تمام دانشجویان")
    print("3. مرتب‌سازی بر اساس معدل")
    print("4. نمایش بیشترین و کمترین معدل")
    print("5. نمایش دانشجویان مشروط")
    print("6. خروج")

    choice = input("\nانتخاب شما: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_students()

    elif choice == "3":
        sort_students()

    elif choice == "4":
        show_min_max()

    elif choice == "5":
        show_probation()

    elif choice == "6":
        print("برنامه با موفقیت پایان یافت.")
        break

    else:
        print("گزینه انتخاب‌شده معتبر نیست!")

# tamrin 5

from datetime import datetime
from collections import defaultdict

# اطلاعات ورود کاربران
login_data = [
    {"user_id": 101, "login_time": "2026-11-29 08:00:00"},
    {"user_id": 101, "login_time": "2026-11-29 10:30:00"},
    {"user_id": 101, "login_time": "2026-11-29 14:00:00"},
    {"user_id": 101, "login_time": "2026-11-29 18:00:00"},

    {"user_id": 102, "login_time": "2026-11-29 09:00:00"},

    {"user_id": 103, "login_time": "2026-11-29 08:30:00"},
    {"user_id": 103, "login_time": "2026-11-29 12:00:00"},

    {"user_id": 104, "login_time": "2026-11-29 07:00:00"},
    {"user_id": 104, "login_time": "2026-11-29 08:00:00"},
    {"user_id": 104, "login_time": "2026-11-29 09:00:00"},
    {"user_id": 104, "login_time": "2026-11-29 10:00:00"},
    {"user_id": 104, "login_time": "2026-11-29 11:00:00"},

    {"user_id": 101, "login_time": "2026-11-30 09:00:00"},
    {"user_id": 102, "login_time": "2026-11-30 10:00:00"},
    {"user_id": 102, "login_time": "2026-11-30 11:00:00"},
]


# تبدیل تاریخ و ساعت به datetime
for record in login_data:
    record["login_time"] = datetime.strptime(
        record["login_time"],
        "%Y-%m-%d %H:%M:%S"
    )


# دسته بندی ورودها بر اساس روز و کاربر
daily_logins = defaultdict(lambda: defaultdict(list))

for record in login_data:
    day = record["login_time"].date()
    user = record["user_id"]

    daily_logins[day][user].append(record["login_time"])


# تحلیل اطلاعات هر روز
for day, users in sorted(daily_logins.items()):

    print("\n================================")
    print("تاریخ:", day)
    print("================================")

    # تعداد کاربران منحصر به فرد
    unique_users = len(users)

    print("\nتعداد کاربران منحصر به فرد:", unique_users)

    # تعداد ورود هر کاربر
    print("\nتعداد ورود هر کاربر:")

    for user, times in sorted(users.items()):
        print(f"کاربر {user}: {len(times)} بار ورود")

    # کاربران با یک بار ورود
    print("\nکاربرانی که فقط یک بار وارد شدند:")

    once_users = [
        user for user, times in users.items()
        if len(times) == 1
    ]

    if once_users:
        print(once_users)
    else:
        print("موردی وجود ندارد.")

    # کاربران با بیش از 3 بار ورود
    print("\nکاربران با بیش از 3 بار ورود:")

    frequent_users = {
        user: sorted(times)
        for user, times in users.items()
        if len(times) > 3
    }

    if not frequent_users:
        print("موردی وجود ندارد.")

    # محاسبه فاصله زمانی بین ورودها
    for user, times in frequent_users.items():

        print(f"\nکاربر {user}:")

        for i in range(len(times) - 1):

            difference = times[i + 1] - times[i]

            print(
                f"ورود {i + 1} تا ورود {i + 2}: "
                f"{difference}"
            )