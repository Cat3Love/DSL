salaries = [54000.50, 78000.785,34000.0,57000.25,26000.90,86000.10]

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[j]<arr[min_idx]:
                min_idx=j
        arr[i], arr[min_idx] = arr[min_idx],arr[i]
    return arr

def bubble_sort(arr):
    n  = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
    return arr

# Selection sort result
selection_sorted = selection_sort(salaries.copy())
print("Salaries sorted using selection sort (ascending):")
print(selection_sorted)
print("Top 5 highest salaries (selection sort):")
print(selection_sorted[-5:][::-1]) # Top 5 highest in descending order

print("\n" + "-" * 50 + "\n")

# Bubble sort result
bubble_sorted = bubble_sort(salaries.copy())
print("Salaries sorted using bubble sort (ascending):")
print(bubble_sorted)
print("Top 5 highest salaries (bubble sort):")
print(bubble_sorted[-5:][::-1]) # Top 5 highest in descending order
