
#برنامه‌ای بنویسید که یک جمله دریافت کند و تعداد تکرار هر کلمه را بشمارد.   

sentence = input("Enter text: ")

words = sentence.split()

count = {}

for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1

print("Result:", count)

#ماره دانشجویان دو رویداد مجزا را تحلیل کنید و با استفاده از عملگرهای & و | افراد مشترک را بیابید


event1 = {101, 102, 103, 104, 105}
event2 = {103, 104, 105, 106, 107}

common = event1 & event2

all_students = event1 | event2

print("Common:", common)

print("All students:", all_students)


#سیستم مدیریت نمرات؛ نام دانشجو کلید اصلی و دیکشنری دروس مقدار آن است.


students = {
    "Ali": {"Math": 18, "Python": 20, "English": 16},
    "Reza": {"Math": 15, "Python": 17, "English": 19},
    "Sara": {"Math": 20, "Python": 19, "English": 18}
}

for name, grades in students.items():

    total = 0

    for subject, score in grades.items():
        total += score

    average = total / len(grades)

    print(name, "Average:", average)
