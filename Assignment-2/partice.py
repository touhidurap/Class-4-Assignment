
def double_list(numbers):
    result = []
    for x in numbers:
        result.append(x * 2)
    return result

my_list = [1, 2, 3, 4, 5]
new_list = double_list(my_list)
print(new_list)  