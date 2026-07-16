"""
name="黑马程序员"
message="学IT来：%s"%name
print(message)
class_num=57
avg_salary=18900
message="刘韩蒙认识的%s个人中，她的工资最高一个月%s元"%(class_num,avg_salary)
print(message)
name="传智播客"
stock_price=19.99
stock_code="003032"
stock_price_daily_growth_factor=1.2
growth_days=7
price_get=71.63

print(f"公司：{name},股票代码：{stock_code},当前股价{stock_price}")
print("每日增长系数是:%.2f,经过%d的增长后，股价达到了：%.2f"%(stock_price_daily_growth_factor,growth_days,price_get))


user_name=input()
user_password=input()
print("您好：%s，您是尊贵的%s用户，欢迎您的光临"%(user_name,user_password))"""


name1="itcast"
name2="itheima"
print(f"itcast==itheima的结果是：{name1==name2}")

num1=10
num2=20
print(f"10的类型是：{type(num1)}")



price=10
"""print("欢迎来到。。。")
age=int(input("请输入你的年龄："))
if age>=18:
    print(f"游玩补票{price}")
    print("祝刘韩蒙愉快")
else:
    print("您未成年，可免费游玩")
print("祝刘韩蒙愉快")
vip_level=int(input("请输入你的会员等级："))
print("欢迎来到")
high=int(input("请输入你的身高:"))
if high>=120:
    print(f"您的身高超出{high}游玩需要购票{price}")
    if vip_level>=3:
        print(f"您的会员等级超过{vip_level}游玩mianfei")
    else:
        print("xuyaogoupiao")

else:
    print(f"您的身高wei超出{high}游玩mianfei")
print("祝刘韩蒙愉快")
sum=0
i=1
while i<=100:
    sum+=i
    i+=1

print(sum)


import random
num=random.randint(1,100)
count=0
flag=True
while flag:
    guess_num=int(input("请输入你猜测的数字："))
    count += 1
    if guess_num==num:
        print("猜对了")
        flag=False
    else:
        if guess_num>num:
            print("猜大了")
        else:
            print("猜小了")
print(f"一共猜了{count}次")"""

i=1
while i<=100:
    print(f"今天是第{i}天，我要向刘吉姆表白")
    j=1
    while j<=10:
        print(f"送出第{j}朵玫瑰")
        j+=1
    i+=1
print("刘吉姆你真棒")







