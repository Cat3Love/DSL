def linear_search(account_list, target_id):
    for i in range(len(account_list)):
        if account_list[i] == target_id:
            return i
    return -1

def binary_search(account_list, target_id):
    account_list.sort()
    low = 0
    high = len(account_list) - 1

    while low <= high:
        mid = (low + high) // 2
        if account_list[mid]==target_id:
            return mid
        elif account_list[mid] < target_id:
            low = mid+1
        else:
            high = mid -1
    return -1

account_ids = [1243,6574,5432,7643,7675,3231,9687]

search_id = int(input("Enter the Account ID to search:"))

linear_result = linear_search(account_ids, search_id)
if linear_result != -1:
    print(f"[Linear Search]Account ID {search_id} found at index {linear_result} ")
else:
    print(f"[Linear Search] Account ID {search_id} not found.")

binary_result = binary_search(account_ids.copy(), search_id)
if binary_result != -1:
    print(f"[Binary Search] Account ID {search_id} found at index {binary_result}")
else:
    print(f"[Binary Search] Account ID {search_id} not found in sorted list")
    