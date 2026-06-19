# # list reverse  without slicing 
# # a=[1,2,3,4,5]
# # new_list=[]
# # for i in range(len(a)-1,-1,-1):
# #     new_list.append(a[i])
# # print(new_list)

# a=[1,2,2,3,4,4,5]
# new_list=[]
# for i in a:
#     if i not in new_list:
#         new_list.append(i)
# print(new_list)
# methods in list 


a=[1,2,3,4,4,5,5]
new_list=[]
new_list=[i for i in a if i not in new_list]
print(new_list)