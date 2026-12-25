# num1 = float(input('计算三个整数的平均数。请输入第一个整数：'))
# num2 = float(input('请输入第二个整数：'))
# num3 = float(input('请输入第三个整数:'))
# print(f'这三个整数的平均数为：{(num1+num2+num3)/3}')
# num1 = float(input('请输入梯形的上底:'))
# num2 = float(input('请输入梯形的下底:'))
# num3 = float(input('请输入梯形的高:'))
# print(f'梯形的面积为：{(num1+num2)*num3/2:.2f}')
# from tkinter.font import names
# #完成账号登录功能的实现，正确的账号密码为13032301499/360735
# name = float(input('请输入您的账号：'))
# num = float(input('请输入您的密码：'))
# if name == float(13032301499) and num == float(360735):
#      print('恭喜您成功登录')
# else: #条件不成立时，执行的操作
#      print('您的账号或者密码有误，请重新输入')
#
# #任意输入三个整数，判断这三个整数能否构成三角形，能得话是等腰三角形、等边三角形还是普通三角形
# a = float(input('请输入第一条边的边长：'))
# b = float(input('请输入第二条边的边长：'))
# c = float(input('请输入第三条边的边长：'))
# if a+b > c and a+c > b and b+c > a:
#     if a == b == c:
#         print(f'{a},{b},{c}构成等边三角形')
#     elif a == b or b == c or c == a:
#         print(f'{a},{b},{c}构成等腰三角形')
#     elif a**2 + b**2 == c**2 or b**2 + c**2 ==a**2 or a**2 + c**2 ==b**2:
#         print(f'{a},{b},{c}构成直角三角形')
#     else:
#         print(f'{a},{b},{c}构成普通三角形')
# else:
#     print('这三条边不能构成三角形')
#
# #北京居民阶梯电价：
# # 第一档：≤2880 度，0.4883 元 / 度
# # 第二档：2880＜电量 ≤4800 度，0.5383 元 / 度
# # 第三档：＞4800 度，0.7883 元 / 度
# t1,t2 = 2880,4800
# p1,p2,p3 = 0.4883,0.5383,0.7883
# num = float(input('请输入您这个月的用电量'))
# if num<=t1:
#     print(f'您该月的电费为：{num*p1:.2f}')
# elif num<=t2:
#     print(f'您该月的电费为：{t1*p1+(num-t1)*p2:.2f}')
# else:
#     print(f'您该月的电费为：{t1*p1+(t2-t1)*p2+(num-t2)*p3:.2f}')
#
# #工作计划安排日程安排查看
# day = input('请输入星期几（1-7）：')
# match day:#match为模式匹配，输入的值在后续程序中逐个匹配
#     case "1":
#         print('周一：会议日')
#     case "2":
#         print('周二：联系客户日')
#     case "3":
#         print('周三：拜访客户日')
#     case "4":
#         print('周四：客户信息更新日')
#     case "5":
#         print('周五：挖取软件市场需求日')
#     case "6" | "7 ":#|表示or的意思
#         print('周末：休息')
#     case _:#_表示else的意思
#         print('输入错误')
#
# # 案例：基于match...case 实现一个简易的计算器，可以实现 + - * / 运算，用户输入需要运算的两个数以及运算符之后，就可以进行计算。
# num1 = float(input("请输入第一个数："))
# num2 = float(input("请输入第二个数："))
# oper = input("请输入运算符(+ - * /)：")
# #
# match oper:
#     case "+":
#         print(f"{num1} + {num2} = {num1 + num2}")
#     case "-":
#         print(f"{num1} - {num2} = {num1 - num2}")
#     case "*":
#         print(f"{num1} * {num2} = {num1 * num2}")
#     case "/"if num2 != 0:#if条件成立才匹配这个case
#         print(f"{num1} / {num2} = {num1 / num2}")
#     case _:
#         print("操作不支持!!!")
#
# print("====游戏角色控制系统====")
# print("操作指令：上/w/W、下/s/S、左/a/A、右/d/D、跳/空格、攻击/j/J、退出/esc/ESC")
#
# while True:
#     cmd = input("请输入操作指令：")
#     match cmd:
#         case "上" | "w" | "W":
#             print("角色向上移动")
#         case "下" | "s" | "S":
#             print("角色向下移动")
#         case "左" | "a" | "A":
#             print("角色向左移动")
#         case "右" | "d" | "D":
#             print("角色向右移动")
#         case "跳" | " ":
#             print("角色跳跃")
#         case "攻击" | "j" | "J":
#             print("角色发动攻击")
#         case "退出" | "esc" | "ESC":
#             print("角色退出游戏")
#             break
#         case _:
#             print("无效指令，请重新输入！")
from logging import lastResort

# x = 9
# if x > 5:
#     print("A")
# if x > 10:
#     print("B")
# else:
#     print("C")#输出的结果为A,C

#while语句案例  计算1--100所有偶数之和
# total = 0
# i = 1
# while i <= 100:
#     if i % 2 == 0: #偶数
#        total += i
#     i = i + 1
# print(f"1--100的所有偶数之和为：{total}")

# for 元素 in 待处理数据集
#     循环体代码（对元素进行处理）
#else
#    循环结束时执行的代码
# for语句案例：1、计算1--100之间所有奇数之和   2、计算100--500之间所有3的倍数的数字之和
#range(end)->获取一个从0开始，到end结束的数字序列，(不包含end本身） range(5)获取的数据就是0，1，2，3，4，
#range(start,end)->获取一个从start开始，到end结束的数字序列，(不包含end本身） range(2,5)获取的数据就是2，3，4，
#range(start,end,step)->获取一个从start开始，到end结束的数字序列，(不包含end本身）step为步长 range(2,11,3)获取的数据就是2,5,8
#原始
# total = 0
# for i in range(1,101):
#     if i % 2 == 1:
#         total += i
# print(f"1--100之间所有奇数之和为{total}")

#简化
# total = 0
# for i in range(1,101,2):
#         total += i
# print(f"1--100之间所有奇数之和为{total}")

# total =0
# for i in range(100,501):
#     if i % 3 == 0:
#          total += i
# print("100--500之间所有3的倍数的数字之和为",total)

#嵌套循环
#案例1打印一个长度为10,宽度为5的长方形(*代替长度）
# m = int(input("请输入长方形的长度："))
# n = int(input("请输入长方形的宽度："))
# for i in range(n):
#     for k in range(m):#先完成嵌套里面的循环,再完成外面的循环
#         print("*",end=' ')#end表示的是每一次输出以什么结束,默认的是\n,表示换行
#     print()#起换行的作用
#嵌套循环案例：打印99乘法表
# for i in range(1,10):#外层循环-控制行
#     for j in range(1,i+1):#内层循环-控制列
#         print(f"{j}✖{i} = {j*i}", end=' \t')#\t表示的是制表符
#     print()
#作业1：根据输入的直角边的边长，打印等腰直角三角形
# n = int(input("请输入边长："))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print("*",end=" ")
#     print()
#作业2：根据输入的数字，打印对应的数字金字塔
# n = int(input("请输入数字："))
# for i in range(1,n+1): # 外层循环：控制一共多少行，i代表当前行数
#     for j in range(1,i+1): # 内层循环：控制每行打印的数字，从1打印到i
#         print(j,end=" ")#内层循环j从 1 到i，控制一行输出 1~i
#     print() # 一行全部打印结束，执行换行

#作业：根据输入的用户名和密码执行登录操作,具体要求如下
#    1,正确的用户名和密码为admin/666888、zhangsan/123456、lisi/888888
#    2,输入用户名和密码进行登录，直到登录成功，程序结束运行；如果登录失败，则继续输入用户名和密码进行登录
#    3，输入的用户名和密码不能为空
#    4，登录成功：输出“登录成功，进入官网首页”
#    5，登录失败：数车“用户名或密码错误，请重新输入”
# while True:
#     #接收输入的用户名和密码
#     username = input("请输入正确的用户名：")
#     password = input("请输入正确的用户密码:")
#     #输入的用户名和密码不能为空
#     if username == "" or password == "":
#         print("输入的用户名和密码不能为空，请重新输入")
#         continue #代表的是结束当前循环，直接进入下一轮循环
#     if (username == "admin" and password == "666888") or \
#        (username == "zhangsan" and password == "123456") or \
#        (username == "lisi" and password == "888888"):#当一行代码太长，想拆成多行书写，但逻辑上还是同一行语句，就在行末尾写 \，叫行续接符。
#         print("登录成功，进入官网首页")
#         break #跳出循环
#     else:
#         print("用户名或密码错误，请重新输入")

#案例作业：猜数字游戏
#1、系统随机生成一个数字
#2、用户根据提示猜数字，并将所猜的数字输入系统
#3、如果猜错、系统给出提示是猜大了还是猜小了，然后继续输入猜的数字
#4、如果猜对，系统自动退出，结束游戏
# import random
# random_num = random.randint(1,100)
# while True:
#     num = int(input("请输入您猜的数字："))
#     if num > random_num:
#         print("您输入的数字太大了！")
#     elif num < random_num:
#         print("您输入的数字太小了！")
#     else:
#         print("恭喜您猜对了！好厉害！！！")
#         break
# print(f"随机生成的数字是：{random_num}")

#作业：1--1000之间所有的5的倍数的数字之和（含1000）
# total = 0
# for i in range(1,1001):
#     if i % 5 == 0:
#         total += i
# print("1--1000之间所有的5的倍数的数字之和为：",total)

#作业：统计字符串“jgfouiwlbdbbcbnabshldcbubyerolslbvasblhdjfgqkjhbvkjlhefalbdbxkajshdblqiakeubbglfibwcbbwbiub"中有多少个l、b、y


# 列表元素的查看、修改、删除
# 查看 s[0] 修改 s[0] = "A" 删除 del s[0]

#列表list切片
# s = ["A","B","C","D","E","F","G","H","I","J"]
# print(s[0:6:1]) #[开始索引：结束索引：步长]，0和1可以省略简化为[：6]，因为默认是从头开始索引，步长为1，6前面的：不能省略，不然就变成索引第五个元素了[0:-4]也是一样的，反向索引
# append 在列表的尾部追加元素 s.append(66)表示在列表的末尾增加元素“66”
# insert 在指定索引之前，插入该元素s.insert(4,8) 表示的是在第4个元素之前插入元素“8”
# remove 移除列表中第一个匹配到的值 s.remove(8) 表示的是删除列表中匹配到的第一个元素“8”，后续匹配到的“8”不删除
# pop 删除列表中指定索引位置的元素（如果未指定索引，默认删除最后一个）s.pop(2) 代表删除2号位置所处的元素
# sort 对列表当中的元素进行排序 （列表元素的数据类型一致，才可以排序）s.sort
#  reverse 反转列表元素

#案例：将用户输入的10个数字，存储到一个列表中，并进行排序，输出其中的最小值、最大值、平均值

#定义列表
# num_list = []
# #将用户输入的数字存入列表
# for i in range(10):
#     num = int(input("请输入一个有效的数字"))
#     num_list.append(num)
# print("数字列表:",num_list)
# #排序
# num_list.sort()
# print("排序后的数字列表为：",num_list)
# print("列表中的最小值为：",num_list[0]) #min()获取最小值
# print("列表中的最大值为：",num_list[9]) #max()获取最大值
# print("列表的平均值为：",sum(num_list)/len(num_list))#sum() 表示求和 len() 表示获取元素的个数（列表的长度）

#案例2：合并两个列表中的元素，并对合并的结果进行去重处理
# num_list1 = [11,23,45,67,89,87,567,234,56,435,45,99,2]
# num_list2 = [999,879,765,546,567,234,5756,324,88,66,9,54,4]
# #合并列表
# for num in num_list2:
#     num_list1.append(num)
# print("合并后的原始列表为：",num_list1)
# #合并列表(简化）
# num_list3 = [*num_list1,*num_list2]#将列表这一类容器解开成一个一个独立的元素
# num_list = num_list1+num_list2 #也是合并列表
# #去重处理
# new_list= []#去重复记录后的列表
# for num in num_list1:
#     if num not in new_list:
#         new_list.append(num)
# print("去重复记录后的列表为：",new_list)

#生成1--20的平方数列表
# s = []
# for i in range(1,21):
#     s.append(i**2)
# print("1--20的平方数列表为：",s)
# #方式2：列表推导式-->按照一定的规则快速生成一个列表的方发--> 语法格式:[要插入的值 for i  in 序列/列表]
# s1 = [i**2 for i in range(1,21)]
#从一个列表中提取所有的偶数并计算其平方，组成一个新的列表
# num_list = [1,2,3,4,5,6,7,8,9,10]
# new_list = [i**2 for i in num_list if i%2==0]
# print(new_list)
# t1 = (1,2,3,4,5,6,7,8,9,10)
# print(type(t1))
# print(t1[0])
# print(t1[0:9:2])
#tuple组包与解包
#组包
# t1 = (5,6,3,9,12,45,66,89,30)
# #解包
# a,b,c,d,e,f,g,h,i, = t1 #基础解包（变量数量与容器的元素个数一致）
# print(a,b,c,d,e,f,g,h,i)
# first,second,*other,last = t1
# print(first,second)
# print(other)
# print(last)
#
# *other,last2,last1 = t1
# print(other)
# print(last2)
# print(last1)
#案例a = 100， b = 200，c = 300，现将3个变量进行交换，将a,b,c的值分别赋值给c,a,b
# a = 100
# b = 200
# c = 300
# c,a,b = a,b,c
# print(a,b,c)