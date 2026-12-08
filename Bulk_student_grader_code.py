import time

m90 = 0
m75_90 = 0
m60_75 = 0
m_40 = 0
count = 0
total = 0
while count <= 20:
    marks = int(input("Enter student marks: "))
    total = total + marks
    count = count + 1
    if marks > 90:
        m90 = m90 + 1
    elif marks >= 75:
        m75_90 = m75_90 + 1
    elif marks >= 60:
        m60_75 = m60_75 + 1
    elif marks < 40:
        m_40 = m_40 + 1
average = total/20
print("total of student marks: ", total)
print("average of student marks: ", average)
print("number of student who got more than 90: ", m90)
print("number of student who got 75 to 90: ", m75_90)
print("number of student who got 60 to 90: ", m60_75)
print("number of student who got less than 40: ", m_40)
time.sleep(5)