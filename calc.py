print("Scientific calculator is starting")
exp = input("enter expression to calculate: ")
l1 = []
num = ""
for ch in exp:
    if ch.isdigit():
        num += ch
    else:
        if num:
            l1.append(int(num))
            num = ""
        l1.append(ch)
if num:
    l1.append(int(num))
i = 0
while i < len(l1):
    if l1[i] == "*":
        result = l1[i-1] * l1[i+1]
        l1[i-1:i+2] = [result]
        i = 0
    elif l1[i] == "/":
        result = l1[i-1] / l1[i+1]
        l1[i-1:i+2] = [result]
        i = 0
    else:
        i += 1
i = 0
while i < len(l1):
    if l1[i] == "+":
        result = l1[i-1] + l1[i+1]
        l1[i-1:i+2] = [result]
        i = 0
    elif l1[i] == "-":
        result = l1[i-1] - l1[i+1]
        l1[i-1:i+2] = [result]
        i = 0
    else:
        i += 1
print("result is:", l1[0])
