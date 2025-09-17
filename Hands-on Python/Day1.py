#Q1
x=47.28
x += (0.15*x)
x /= 2
print("person cost is:" , str(x) + " $")

#Q2
A =input("Enter a first number: ")
B =input("Enter a second number: ")
c = eval(A) / eval(B)
print("The result of the division is:", c)

#Q3
word1 = "How" 
word2 = "do" 
word3 = "you" 
word4 = "like" 
word5 = "{}" 
word6 = "so" 
word7 = "far?"
x= word1 + " " + word2 + " " + word3 + " " + word4 + " " + word5 + " " + word6 + " " + word7
print(x)

#Q4
x = x.replace("?", "!")
print(x)

#Q5
x= input("Enter a word: ")
print("The length of the word is:", len(x))

#Q6
A=5
B=10
C=A+B
print("The sum of A and B is:", C)
C= A-B
print("The difference of A and B is:", C)
C= A*B
print("The product of A and B is:", C)
C= A/B
print("The division of A and B is:", C)