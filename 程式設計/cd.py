#lesson4
v=2**(1/3)
print(v)
#說列表
grades=[80,100,150,130,50,60]
print(grades)
grades[2]=55
print(grades)




#一般的輸出
#print(grades)
#指定輸出，列表中的第幾個數字
print(grades[0])
print(grades[0:2])
#變空白
list=[12,23,34,45,56]
list[0:3]=[]
print(list)
#串接
list=list+[78,90]
print(list)
#告訴我列表的長度
print(len(list))
#放兩個列表
breaking=[[0,1],[1,2],[3,4],[4,5],[6,7]]
breaking[2:5]=[]
breaking=breaking+[99,88]
breaking=breaking+[3,4],[4,5],[6,7]
print(breaking)
