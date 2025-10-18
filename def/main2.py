def calculation(a,b):
    result = a + b
    result2 = a * b
    return result,result2
if __name__ == "__main__":
    x = 5
    y = 7
    sum_result = calculation(x, y)
    print(f"The sum of {x} and {y} is {sum_result[0]}")
    print(f"The product of {x} and {y} is {sum_result[1]}")
    