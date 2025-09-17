# name = "mohamed"
# index = 0
# for index in range(len(name)):
#     char = name[index]
#     print(char,index)

#Lab2
#Q1
word = "This is javascript"
i = "i"
PositionOfI = []
for index in range(len(word)):
    if word[index].lower() == i.lower():
        PositionOfI.append(index)
print(PositionOfI)

#Q2
num = int(input("Enter a number: "))
table = []
for x in range(1, num + 1):
    value = []  
    for y in range(1, x + 1): 
        value.append(x * y)
    table.append(value)
print(table)

#Q3
names = input("Enter names in List: ")
result = {}
names = [name.replace('"', '')
              .replace("'", '')
              .replace('[', '')
              .replace(']', '')
              .strip()
              for name in names.split(",")]
for name in names:
    if not name:
        continue
    key = name[0].lower()
    for i in range(1, len(name) + 1):
        key = name[:i].lower()
        if key not in result:
            break
    if key not in result:
        result[key] = []
    if name not in result[key]:
        result[key].append(name)
sorted_result = dict(sorted(result.items()))
print(sorted_result)