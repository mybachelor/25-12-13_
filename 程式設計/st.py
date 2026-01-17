#模組
#import 檔案名
#import 模組名 as 模組別名
#模組名稱或別名.函示名稱(參數資料)
#模組名稱或別名.變數名稱
#內建模組
#sys模組，取得系統資訊

#import sys as s#sys模組，取得系統資訊

#print(s.platform)
#print(s.maxsize)


#自訂模組
#import appple.test as test
#ans=test.distance(1,2,3,4)
#anss=test.slop(1,1,5,5)
#print(ans,anss)

#sys表示模組的搜尋路徑
#import sys as s
#print(s.path)

#sys應用
import sys as s
s.path.append("apple")
print(s.path)


import apple.test as test
a=test.slop(1,2,3,4)
print(a)



















