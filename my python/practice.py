# # def prime(num):
# #     for i in range(2,num):
# #         if num%i==0:
# #             print("not prime")
# #             return 
# #     print("is prime")
# # prime(4)

# # # num=int(input("enter the number: "))
# # # for i in range(2,num):

# # #     if num%i==0:
# # #         print("is not prime")
# # #         break
# # # else:
# # #     print("is prime")

# # num=int(input("enter the number: "))
# # n=len(str(num))
# # sum=0
# # temp=num
# # while temp>0:
# #     rem=temp%10
# #     sum+=rem**n
# #     temp=temp//10
# # print(sum)

# # if sum==num:
# #     print("is armstrong")
# # else:
# #     print("is not armstrong")

# # def armstrong(num):
# #     n=len(str(num))
# #     sum=0
# #     temp=num
# #     while temp>0:
# #         rem=temp%10
# #         sum+=rem**n
# #         temp=temp//10
# #     if sum==num:
# #         print("is armstrong")   
# #     else:
# #         print("is not armstrong")
# # armstrong(153)

# # num=int(input("enter the number: "))    
# # a,b=0,1
# # for i in range(num):
# #     print(a,end=" ")
# #     a,b=b,a+b

# # def fibonacci(n):
# #     a,b=0,1
# #     for i in range(n):
# #         print(a,end=" ")
# #         a,b=b,a+b
# # fibonacci(7)
# # a,b=map(int,input("enter the numbers: ").split())

# # gcd=1
# # while b!=0:
# #     gcd=a%b
# #     a,b=b,gcd
# # print("gcd is",a)
# # def gcd(a,b):
# #     if b==0:
# #         return a
# #     else:
# #         return gcd(b,a%b)
# # print(gcd(12,33))

# # list
# # a=[12,4]
# # sum=0
# # for i in a:
# #     sum+=i
# # print(sum)
# a=[12,3,4,5,3]
# print(a[::-1])

# a=[12,2,3,3,4,5,5,6,4,5,3,4,5,6,7,8,9]
# b=[]
# for i in a:
#     if i not in b:
#         b.append(i)
# print(b)

# a=[1,2,3,4,5]

# a.insert(3,10)
# a.reverse()
# a.sort()
# print(a)
# s="hello world"
# # s.title()
# # s.strip()
# s=s.startswith("h",0,5)

# print(s)
# s=input("enter the string: ")
# s=s.lower()
# count=0
# for i in s:
#     if i in"aeiou":
#         count+=1
# print(f"no of vowles{count}")
