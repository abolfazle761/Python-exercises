#     exercise method split()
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

# exercise method .join()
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
print(merge)"""

#_____________________🙌🏻🙌🏻🙌🏻________________________

# exercise method replace()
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