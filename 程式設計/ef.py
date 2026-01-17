#lesson5
ab=[50,70]

#拆開字a p p l e
a1=set("apple")
print(a1)

#集合(沒有順序in and not in )
a2=set("delightful")
print(a2)
print("d" in a2)

# 交集 差集  反交集
dd={1,2,3,4,90,80,70}
dd1={1,2,6,7,8,9,10}
dd3=dd&dd1#交集

aa={90,70}
bb={1,2,3,4}
cc=aa|bb#聯集

alpha={1,2,3,4,5,6,7,8,9,10}
beta={1,2,3}
total=alpha-beta#差集

q1={1,2,3,4,11,12,13,14,15,16,17,18,19}
q2={1,2,3,4,5,6,7,8,9,10,11,12}
q3=q1^q2#反交集

print(q3)

#字典(中括號)
a3={"trees":"樹木","delightful":"高興地"}
print(a3["delightful"])
a4={"overlook":"眺望","impair":"削弱"}
print("overlook" in a4)

#字典del
a5={"apple":"蘋果","banana":"香蕉"}
del a5["apple"]

#用集合帶入字典.
a6={x:x**2 for x in [1,2,3,4,5,6,7,8,9,10]}
print(a6)
