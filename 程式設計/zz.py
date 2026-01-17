#類別有三要素#可以把變數和函式寫在一起

class test:
    x=3#設定變數

    def var():
        print("hello")#設定函式
     
print(test.x+3)

test.var()


#變化
class alteration:
    app=open("alter.text",mode="w",encoding="utf-8")
    app.write("23,2,41,45,66,99,5,2")
    app.close()
    app = open("alter.text", mode="r", encoding="utf-8")
    content = app.read()
    app.close()
    sum=0
    def qqq(content):
        for b in content:
            sum=sum+b
    print(sum)


     
    

















