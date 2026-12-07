def my_max(input_list):
    max = 0
    for val in input_list:
        if val > max:
            max = val
    return max

def prime_factorization(num):
    n=2
    prime_factor = []
    while num !=1:
        if num % 2 == 0:
            rtn_value = set(prime_factor)

            print(max(rtn_value))
            return my_max(rtn_value)


# 시험 3번문제
x = [1,2,3,4,5,6]
y = [2,4,6,8,10,12]
w = 0.2731
m = 6
cost = 0
for i in range(m):
    cost += (w*x[i]-y[i])**2
print(cost/m)