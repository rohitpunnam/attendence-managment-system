# def selection_sort(a):
#     n = len(a)
#     for i in range(n):
#         min_index = i   # better name than 'min'
#         for j in range(i+1, n):
#             if a[j] < a[min_index]:
#                 min_index = j
#         # swap after finding the minimum
#         a[i], a[min_index] = a[min_index], a[i]
#     return a

# a = [64, 25, 12, 22, 11]
# print(selection_sort(a))
# ----------------------------------------------------------------------------------
# """"""bubble sort"""""""
# def bubble_sort(a):
#     n=len(a)
#     for i in range(n):
#         for j in range(0,n-i-1):
#             if a[j]>a[j+1]:
#                 a[j],a[j+1]=a[j+1],a[j]
#     return a    
# a=[64, 34, 25, 12, 22, 11, 90]
# print(bubble_sort(a))
# -----------------------------------------------------------------------------------
# """"""bubble sort best case"""""""
# def bubble_sort(a):
#     n=len(a)
#     for i in range(n):
#         swap = False
#         for j in range(0, n-i-1):
#             if a[j]>a[j+1]:
#                 a[j],a[j+1]=a[j+1],a[j]
#                 swap=True
#         if not swap:
#             break
#     return a
# a=[1,2,3,4,5]
# print(bubble_sort(a))
# -----------------------------------------------------------------------------------
# """"""insertion sort"""""""
# def insertion_sort(a):
#     n=len(a)
#     for i in range(1,n):
#         key=a[i]
#         j=i-1
#         while j>=0 and a[j]>key:
#             a[j+1]=a[j]
#             j=j-1
#         a[j+1]=key
#     return a
# a=[12,11,13,5,6]
# print(insertion_sort(a))
# -----------------------------------------------------------------------------------
# """"""merge sort"""""""
# def merge_sort(arr):
#     if len(arr) <= 1:
#         return arr

#     mid = len(arr) // 2
#     left = merge_sort(arr[:mid])   
#     right = merge_sort(arr[mid:])  

#     return merge(left, right)

# def merge(left, right):
#     result = []
#     i = j = 0

#     while i < len(left) and j < len(right):
#         if left[i] <= right[j]:
#             result.append(left[i])
#             i += 1
#         else:
#             result.append(right[j])
#             j += 1

    
#     result.extend(left[i:])
#     result.extend(right[j:])
#     return result


# a = [64, 25, 12, 22, 11]
# print(merge_sort(a))
# ------------------------------------------------------------------------------------
# """"quick sort"""""""
def quick_sort(arr):