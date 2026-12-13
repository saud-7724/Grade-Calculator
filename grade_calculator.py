grade = int(input("أدخل الدرجة: "))

if grade == 69 or grade == 79 or grade == 94:
    grade += 1
    print("تمت إضافة درجة بونص")

if grade < 0 or grade > 100:
    print("درجة غير صحيحة")

elif grade <= 59:
    print("راسب")

elif grade <= 70:
    print("جيد")

elif grade <= 80:
    print("جيد جداً")

elif grade <= 95:
    print("ممتاز")

else:
    print("ممتاز مرتفع")

print("الدرجة النهائية:", grade)
