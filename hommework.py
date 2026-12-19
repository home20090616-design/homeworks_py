# a = int(input())          #1 masala
# b = int(input())
# sonlar =[]
# for i in range (a,b):
#     if i%2==0:
#         sonlar.append(i)
# print(sonlar)

# t=(1,2,3,4,5,6,7,8,9,10)              # 2 masala
# for i in t:
#     if i==4 or i==7:
#         print(i,end=" ")


# list1 = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]    #3masala
# vaqtincha_list = list(list1[0])
# vaqtincha_list.append(100)
# list1[0] = tuple(vaqtincha_list)
# print(list1)



# s = input()                           # 4 masala
# t = tuple(s)
# print(t)




# a = [[1, 2, 3], [4, 5, 6], [10, 11, 12], [7, 8, 9]]       #5 masala
# katta = a[0]
# for i in a:
#     if sum(i) > sum(katta):
#         katta = i

# print(katta)


# a = [1, 2, 3, 4]          #6 masala
# s = "emp"
# b = a.copy()
# a.clear()
# for i in range(len(b)):
#     a.append(s + f"{b[i]}")
# print(a)