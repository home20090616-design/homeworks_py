# set1={1,2,3,4,5,6}            #1masala
# set2={4,5,6,7,8,9}
# a = 0
# b = 0
# sets=set1.intersection(set2)
# for i in sets:
#     a=a+i
# sets1=set1.difference(set2)
# for j in sets1:
#     b=b+j
# jami= a - b
# print(jami)


# set1={'olma', 'anor', 'youtube', 'instagram', 'gilos'}            #2 masala
# set2={'youtube', 'gilos', 'anor', 'BMW', 'Tesla', 'Nissan'}
# set3={'gilos', 'olma', 'instagram', 'Tesla', 'Nissan'}
# a1=set1.intersection(set2)
# sets=set1.difference(set3)
# print(sets)


# set1 = {1, 2, 3, 4, 5, 6}     #3 masala
# set2 = {4, 5, 6, 7, 8, 9}
# farq = set1.symmetric_difference(set2)
# royxat = list(farq)
# royxat.sort()
# royxat.reverse()
# for son in royxat:
#     print(son, end=" ")



# ali = {"Toshkent", "Samarqand", "Buxoro", "Andijon"}      #4 masala
# vali = {"Toshkent", "Farg'ona", "Buxoro", "Xiva"}

# umumiy = ali.intersection(vali)
# faqat_ali = ali.difference(vali)
# print("Ikkala do'st ham borgan shaharlar:")
# for shahar in umumiy:
#     print(shahar)
# print("Faqat Ali borgan shaharlar:")
# for shahar in faqat_ali:
#     print(shahar)



# soz1 = input("1-so'zni kiriting: ")       #5 masala
# soz2 = input("2-so'zni kiriting: ")

# s1 = set(soz1)
# s2 = set(soz2)

# if len(soz1) == len(soz2) and len(s1.difference(s2)) == 0 and len(s2.difference(s1)) == 0:
#     print("Anagram")
# else:
#     print("Anagram emas")



# set1 = {4, 5, 6, 7, 8, 9}     #6 masala
# set2 = {5, 6, 7, 10, 11}

# umumiy_bolmagan = set1.symmetric_difference(set2)
# umumiy = set1.intersection(set2)

# yigindi1 = 0
# for son in umumiy_bolmagan:
#     yigindi1 = yigindi1 + son

# yigindi2 = 0
# for son in umumiy:
#     yigindi2 = yigindi2 + son

# print(yigindi1 - yigindi2)