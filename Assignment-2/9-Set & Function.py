def get_unique_elements(my_list):
    unique_set = set(my_list)
    return unique_set

numbers = [1, 2, 2, 3, 4, 4, 5]
result = get_unique_elements(numbers)
print(result)