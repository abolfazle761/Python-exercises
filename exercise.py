#_____________________🙌🏻🙌🏻🙌🏻________________________

# exercise method 01 split()
#exercice 01
"""sentence = input().split()
print(sentence)

#exercice 02
number = input().split()
result =  list(map(int,number))
a = sum(result)
print(a)

#exercise 03
Data = input().split(",")
Name, Family, Age, City = Data
print(f"Name: {Name} \nFamily: {Family} \nAge: {Age} \nCity: {City}")

#exercise 04
word = input().split()
lengh = 0
for words in word:
    if len(words) > 4:
        lengh +=1
print(lengh)

#exercise 05
words_data = input().split("-",3)
name, family, age, information = words_data
print(f"Name: {name} \nFamily: {family} \nAge: {age} \nadditional informatino: {information}")

#_____________________🙌🏻🙌🏻🙌🏻________________________

# exercise method 02 .join()
# exercise 01
words = ["I", "love", "Python"]
result = " ".join(words)
print(result)

# exercise 02
numbers = [10, 20, 30, 40, 50]
num = ",".join(map(str,numbers))
print(num)

#exercise 03
sentence = input().split()
words1 = sentence[::-1]
result1 = " ".join(words1)
print(result1)

#exercise 04
words2 = input().split()
space = " ".join(words2)
print(space)

#exercise 05
text = input().split(",")
merge = " | ".join(text)
print(merge)

#_____________________🙌🏻🙌🏻🙌🏻________________________

# exercise method 03 replace()
# exercise 01
text = input()
print(text.replace("java","python"))

# exercise 02
phone = input()
print(phone.replace("-",""))

#exercise 03
words = input()
print(words.replace("apple","orange",2))

#exercise 04
word = input()
print(word.replace("-"," "))

#exercise 05
sentence = input().split(",")
sentence[1] = sentence[1].replace("java","python")
result = " | ".join(sentence)
print(result)

#_____________________🙌🏻🙌🏻🙌🏻________________________

# exercise method 04 strip()
# exercise 01
text = input()
print(text.strip())

# exercise 02
text = input()
print(text.lstrip())

#exercise 03
text = input()
print(text.strip("*"))

#exercise 04
word = input()
result = word.strip()
list1 = result.split("-")
output = " ".join(list1)
print(output)

#exercise 05
input_text = input()
result = input_text.strip().strip("#")
final = result.replace("-"," ")
print(final)

#_____________________🙌🏻🙌🏻🙌🏻________________________

# exercise method 05 find()
# exercise 01
text = input()
print(text.find("Python"))

# exercise 02
text = input()
if text.find("Java") != -1:
    print("found")
else:
    print("not found")

#exercise 03
text = input()
print(text.find("apple",1))

#exercise 04
text = input()
print(text.rfind("Python"))

#exercise 05
input_text = input()
result = input_text.find("@")
if result != -1:
    print(result)
else:
    print("invalid email")

#____________________🎌🗼🎌____________________

# 😍10 practice examples about methods learned

# exercise 01
text0 = input()
result0 = text0.strip()
sorting = result0.split()
final0 = " ".join(sorting)
print(final0)

# exercise 02
text1 = input()
print(text1.replace("bad","good"))

# exercise 03
text2 = input()
result1 = text2.find("Python")
if result1 != -1:
    print(result1)
else:
    print("Not Found")

# exercise 04
text3 = input()
total = text3.strip("-").strip().split("-")
result2 = " ".join(total)
print(result2)

# exercise 05
text4 = input()
result = text4.find("cat")
counter = 0
while result != -1:
    counter +=1
    result = text4.find("cat", result + 3)
print(counter)
print(text4.replace("cat","dog"))

# exercise 06
text5 = input()
position = text5.rfind(".")

if position != -1:
    print(text5[position + 1:])
else:
    print("Not Extension")

# exercise 07
input_email = input()
result4 = input_email.find("@")
username = input_email[:result4]
domain = input_email[result4:]
print("*" * len(username) + domain)

# exercise 08
text6 = input()
result5 = text6.strip("-").strip().split("-")
answer = " ".join(result5).replace("java","python")
print(answer)

# exercise 09
text7 = input()
result6 = text7.find("Python")
answer = text7.find("Python" , result6 + 6)
if answer != -1:
    print(answer)
else:
    print("Not Found")

# exercise 10
text8 = input()
result8 = text8.strip("-").strip().replace("java","python").split("-")
text8 = result8[2]
answer2 = text8.find("@")
answer3 = " | ".join(result8)
print(answer2)
print(answer3)

#_____________________🙌🏻🙌🏻🙌🏻________________________

# exercise method 06 count()
# exercise 01
text1 = input()
print(text1.count("a"))

# exercise 02
text2 = input()
word1 = input()
print(text2.count(word1))

# exercise 03
text3 = input()
print(text3.count("a"))
print(text3.count("e"))

# exercise 04
sentence4 = input()
print(sentence4.count("bad"))
print(sentence4.replace("bad","good"))

# exercise 05
text5 = input()
result = text5.count("Python")
if result != 0:
    print(result)
else:
    print("Not Found")

#_____________________🙌🏻🙌🏻🙌🏻________________________

# exercise method 07 startswith() , endswith()
# exercise 01
file_name = input()
if file_name.startswith("project") and file_name.endswith(".py"):
    print("Valid Python File")
else:
    print("invalid file")

# exercise 02
address = input().strip()
if address.startswith("https://") and address.endswith(".com"):
    print("Valid URL")
else:
    print("Invalid URL")

# exercise 03
text3 = input().strip()

if not text3.startswith("Python")  :
    text3 = "Python " + text3

text3 = text3.replace("Java","Python")
print(text3.count("Python"))
print(text3)

# exercise 04
user_email = input().strip("-")
result = user_email.split("-")
if result[0].startswith("admin") and result[1].endswith(".com"):
    print("Valid Admin")
else:
    print("Invalid Admin")

# exercise 05
text5 = input().strip()
if not text5.startswith("Python"):
    text5 = "Python " + text5
result5 = text5.replace("bad","good")
print(result5.count("good"))
print(text5.startswith("Python"))
print(result5)

#_____________________🙌🏻🙌🏻🙌🏻________________________

# exercise method 08 isalpha()
# exercise 01
text1 = input()
if text1.isalpha():
    print("Only Letters")
else:
    print("Not Only Letters")

# exercise 02
text2 = input()
sentence2 = text2.split()
count2 = 0
for result2 in sentence2:
    if result2.isalpha():
        count2 += 1

print(count2)

# exercise 03
while True:
    text3 = input()
    if text3.isalpha() != True:
        print("Invalid")
    else:
        print("Accepted")
        break

# exercise 04
text4 = input()
count4 = 0
for char4 in text4:
    if char4.isalpha() == True:
        count4 += 1
print(count4)

# exercise 05
text5 = input()
count5 = 0
valid = True

if len(text5) < 5:
    valid = False

for char5 in text5:
    if char5.isalpha():
        count5 += 1
    elif char5.isdigit():
        continue
    else:
        valid = False

if count5 < 1:
    valid = False

if valid:
    print("Valid Username")
else:
    print("Invalid Username")

#_____________________🙌🏻🙌🏻🙌🏻________________________

# exercise method 09 isdigit()
# exercise 01
text1 = input()
if  text1.isdigit():
    print("Only Numbers")
else:
    print("Not Only Numbers")

# exercise 02
text2 = input().split()
count2 = 0
for char2 in text2:
    if  char2.isdigit():
        count2 += 1
print(count2)

# exercise 03
while True:
    text3 = input()
    if text3.isdigit():
        print("Accepted")
        break
    else:
        print("Invalid")

# exercise 04
text4 = input()
count4 = 0
for char4 in text4:
    if char4.isdigit() == True:
        count4 += 1
print(count4)

# exercise 05
password5 = input()
valid = True
if len(password5) < 6:
    valid = False
for char5 in password5:
    if not char5.isdigit():
        valid = False
if valid:
    print("Valid Password")
else:
    print("Invalid Password")

#_____________________🙌🏻🙌🏻🙌🏻________________________

# exercise method 010 isalnum()
# exercise 01
text1 = input()
if text1.isalnum():
    print("Valid")
else:
    print("Invalid")

# exercise 02
text2 = input().split()
count2 = 0
for char2 in text2:
    if char2.isalnum():
        count2 += 1
print(count2)

# exercise 03
text3 = input().strip()
if text3.isalnum():
    print(text3)
else:
    print("Invalid Code")

# exercise 04
text4 = input()
if len(text4) >= 8 and text4.isalnum():
    print("Accepted")
else:
    print("Rejected")

# exercise 05
text5 = input().split()
count5 = 0
for words in text5:
    if len(words) >= 5 and words.isalnum():
        count5 += 1
print(count5)

#____________________🎌🗼🎌____________________

# 😍10 practice examples about methods learned
# exercise 01
text1 = input()
print(text1.count("#"))

# exercise 02
text2 = input().strip()
text2 = text2.split()
print(" ".join(text2))

# exercise 03
text3 = input()
if text3.endswith(".png") or text3.endswith(".jpg") or text3.endswith(".gif"):
    print("Image File")
else:
    print("Not Image")

# exercise 04
text4 = input()
position4 = text4.rfind("\\")
a = text4[position4 + 1:]
print(a)

# exercise 05
text5 = input()
count5 = 0
text5 = text5.split()
for char in text5:
    if char.isdigit() and len(char) >= 3:
        count5 += 1
print(count5)

# exercise 06
text6 = input()
text6 = text6.split()
count6 = 0
seen = []
for char6 in text6:
    if text6.count(char6) > 1 and char6 not in seen:
        count6 += 1
        seen.append(char6)
print(count6)

# exercise 07
email7 = input()
finder7 = email7.find("@")
findern = email7.rfind(".")
if email7.startswith("@") or email7.endswith(".") or finder7 == -1 or findern == -1 or finder7 > findern or email7.count("@") != 1:
    print("Invalid email")
else:
    print("Valid email")

# exercise 08
word = input()
words = 0
letters = 0
number = 0
spilt8 = word.split()
for char in spilt8:
    words +=1
    if char.isalpha():
        letters +=1
    if char.isdigit():
        number +=1

print("words :", words)
print("letters :",letters)
print("number :", number)

# exercise 09
code_product = input()
split_product = code_product.split()
product_good = 0
for char9 in split_product:
    if char9.isalnum() and char9.startswith("PR") and len(char9) >= 6 :
        product_good +=1
print(product_good)

# exercise 10
message = input()
spilt_message = message.split()
Words = 0
Numbers = 0
Errors = message.count("ERROR")
Warning = "Normal Message"
for char10 in spilt_message:
    Words +=1
    if char10.isdigit():
        Numbers +=1
if message.startswith("ALERT"):
    Warning = "Warning Message"
print("Words :", Words)
print("Numbers :", Numbers)
print("Errors :", Errors)
print(Warning)

#_____________________🙌🏻🙌🏻🙌🏻________________________

# exercise method 011 islower()
# exercise 01
message = input()
if message.islower():
    print("Lowercase Message")
else:
    print("Mixed or Upercase Message")

# exercise 02
words = input()
split_words = words.split()
count_lower_case = 0
for char in split_words:
    if char.islower():
        count_lower_case += 1
print(count_lower_case)

# exercise 03
file_name = input()
dot = file_name.rfind(".")
name = file_name[0:dot] # برش اسلیکینگ
if name.islower():
    print("Valid Filename")
else:
    print("Invalid Filename")

# exercise 04
user_name_game = input()
if len(user_name_game) >= 5 and user_name_game.isalnum() and user_name_game.islower():
    print("Username Accepted")
else:
    print("Username Rejected")

# exercise 05
report_logging_system = input()
split_report = report_logging_system.split()
total_message = 0
lower_case_message = 0
for char in split_report:
    total_message += 1
    if char.islower():
        lower_case_message += 1
print("Total Messages: ", total_message)
print("Lowercase Message: ", lower_case_message)

#_____________________🙌🏻🙌🏻🙌🏻________________________

# exercise method 012 isupper()
# exercise 01
announcement_title = input()
if announcement_title.isupper():
    print("Official Announcement")
else:
    print("Regular Announcement")

# exercise 02
a_few_codes = input()
split_codes = a_few_codes.split()
count = 0
for code in split_codes:
    if code.isupper():
        count += 1
print(count)

# exercise 03
organizational_code = input()
dash = organizational_code.find("-")
code_review = organizational_code[0:dash]
if code_review.isupper():
    print("Valid Department")
else:
    print("Invalid Department")
# exercise 04
store_discount_code = input()
if len(store_discount_code) >= 6 and store_discount_code.isalnum() and store_discount_code.isupper():
    print("Discount Accepted")
else:
    print("Discount Rejected")

# exercise 05
servers_report = input()
split_report = servers_report.split()
total_words = 0
uppercase_words = 0
lowercase_words = 0
for report in split_report:
    total_words += 1
    if report.isupper():
        uppercase_words += 1
    if report.islower():
        lowercase_words += 1
print("Total Words:", total_words)
print("Uppercase Words:", uppercase_words)
print("Lowercase Words:", lowercase_words)

#_____________________🙌🏻🙌🏻🙌🏻________________________

# exercise method 013 isspace()
# exercise 01
detecting_an_empty_message = input()
if detecting_an_empty_message.isspace():
    print("Empty Message")
else:
    print("Non-Empty Message")

# exercise 02
text = input()
count = 0
for char in text:
    if char.isspace():
        count += 1
print(count)

# exercise 03
password = input()
if password.isspace():
    print("Invalid Password")
else:
    print("Password Received")

# exercise 04
blank_line_report = input()
if blank_line_report.isspace():
    print("Blank Line")
else:
    print("Contains Text")

# exercise 05
numbers_of_times = int(input())
count = 0
for string in range(numbers_of_times):
    text = input()

    if text.isspace():
        count += 1
print(count)

#_____________________🙌🏻🙌🏻🙌🏻________________________

# exercise method 014 istitle()
# exercise 01
name_book = input()
if name_book.istitle():
    print("Valid Book Title")
else:
    print("Invalid Book Title")

# exercise 02
title_count = input()
split_title = title_count.split("|")
count = 0
for title in split_title:
    if title.istitle():
        count += 1
print(count)

# exercise 03
file_report = input()
dot = file_report.find(".")
skiling = file_report[0:dot]
if skiling.istitle():
    print("Valid File Name")
else:
    print("Invalid File Name")

# exercise 04
username = input()
if len(username) >= 5 and username.isalnum() and username.istitle():
    print("Username Accepted")
else:
    print("Username Rejected")

# exercise 05
publication_system = int(input())
valid_titles = 0
invalid_titles = 0
for title in range(publication_system):
    titles = input()

    if titles.istitle():
        valid_titles += 1
    else:
        invalid_titles += 1
print("Total Titles:", publication_system)
print("Valid Titles:", valid_titles)
print("Invalid Titles:", invalid_titles)"""

#_____________________🙌🏻🙌🏻🙌🏻________________________

# exercise method 015 isnumeric()
# exercise 01
number_code = input()
if number_code.isnumeric():
    print("Valid Numeric Code")
else:
    print("Invalid Numeric Code")

# exercise 02
counting_numbers = input()
split_numbers = counting_numbers.split()
count = 0
for char in split_numbers:
    if char.isnumeric():
        count +=1
print(count)

# exercise 03
case_number = input()
if len(case_number) == 8 and case_number.isnumeric():
    print("Valid Case Number")
else:
    print("Invalid Case Number")

# exercise 04
warehouse_codes = input()
split_codes = warehouse_codes.split("-")
count = 0
for code in split_codes:
    if len(code) >= 3 and code.isnumeric():
        count += 1
print(count)

# exercise 05
order_registration_system = int(input())
numeric_inputs = 0
non_numeric_inputs = 0
for i in range(order_registration_system):
    order = input()
    if order.isnumeric():
        numeric_inputs += 1
    else:
        non_numeric_inputs += 1
print("Title Inputs:", order_registration_system)
print("Numeric Inputs:",numeric_inputs)
print("Non-Numeric Inputs:", non_numeric_inputs)
