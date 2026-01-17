#檔案储存
# #檔案操作流程
#開啟模式
#讀取模式(輸出)r
#寫入模式(記住)w
#讀寫模式r+

#檔案物件.read()
#一行一行讀取
#for 變數 in 檔案物件

#JSON格式
#讀取到的資料=json.load()


#檔案物件.write(字串)


#import json
#json.dump(要寫入的資料.檔案物件)

#with open(檔案入徑.mode=開啟模式) as檔案物件:






#寫入，沒有檔案沒關係
#file=open("data.text",mode="w",encoding="utf-8")#開啟#確保中文，如下面的外星人encoding="utf-8"
#file.write("i am a happy man\nyou are gay\n我是一個外星人")#寫入
#file.close()#關閉
with open("data.text",mode="w",encoding="utf-8") as file:
    file.write("1\n2\n2\n2\n2\n2\n2\n2\n2\n2\n2\n2\n2\n2")

#讀取，是讀已經有的檔案
sum=0
with open("data.text",mode="r",encoding="utf-8") as file:
     for b in file:
        sum+=int(b)

print(sum)

#json 檔案
import json
with open("config.json",mode="r",) as file:
    data=json.load(file)
print(data)
data["name"]="new name"

with open("config.json",mode="w",) as file:
    data=json.dump(file)

print("name",data["name"])
print("gender",data["gender"])



















