import random
import time


# 6번 함수 만들기
def solution_1(input_data):
    # split 메서드는 특정 문자를 기준으로 짤라 리스트로 반환
    split_data = input_data.split('-')
    #split_data => ['2026', '04', '09']
    year = int(split_data[0][2:])
    month = int(split_data[1])
    day = int(split_data[2])
    return year,month,day

# 7번 함수 만들기
# 배열에서 홀수만 반환하는 함수
def solution_2(input_data):
    # 함수의 반환이 홀수들의 모음
    # 홀수만 담을 수 있는 공간이 필요함
    odd_list = []
    for idx in range(len(input_data)):
        if input_data[idx] % 2 == 0:
            odd_list.append(input_data[idx])
    return odd_list
    # 종종 정해져 있는 반복 숫자이기 때문에 하드코딩 ==> 지양
    # 파이썬은 가능한거
    # for num in input_data:

# 8번 함수 만들기
def solution_3(fruits, price, fruit_counts):
    total = 0
    fruit_dic = dict(zip(fruits, price))
    # fruits_counts = {"apple": 3,"banana": 1, "cherry":2}
    # zip_dict = {"apple": 4000, "banana": 3000, "cherry": 5000}
    for key in fruit_dic.keys():
        total += fruit_dic[key] * fruit_counts[key]
    return total
# 9번함수만들기
def solution_4(input_data):
    neg_sum = 0 # +=
    pos_sum = 0 # list로 정의를 하면 append.
        # for v in input_data:
        #     if v < 0:
        #         neg_sum += v
        #
        #     elif v > 0:
        #         pos_sum += v
        # 리스트 컨프리헨션..
        neg_sum = sum([v for v in input_data if v < 0])
        pos_sum = sum([v for v in input_data if v > 0])

        #filter <-- 안배웠으니 나중에 해보세요...
        pos_sum = sum(list(filter(lambda x: x > 0, input_data)))
        neg_sum = sum(list(filter(lambda x: x < 0, input_data)))
        return abs(neg_sum) - abs(pos_sum)
# 10번
# dictionary type --> 키에 해당하는 값을 읽을 수 있는지
# 키가 없는 상태에서 += 와 같은 연산이 불가..
def solution_5(input_data):
    char_count = {}
    for s in input_data:
        if s.isalpha(): #알파벳 여부 체크(, <- 아님)
            if s in char_count:
                # 있는지를 체크하지 않는거는
                # Null + 1
                char_count[s] += char_count[s]
            else:

# 11번 최댓값과 최소값의 인덱스를 반환하는 함수
# 정렬을 하라고 하는게 아님.
# v[i] > v[i+1]:
# 변수를 하나 두고, 이 변수가 리스트 전체를 체크하면서 더 큰 값이 있는지만 확인
def solution_6(input_data):
    rtn_value = [float('-inf'), -1] # value, index반환하기 위해 리스트로
    # max(input_data) , min(input_data) # 이게 제일빠르나 반복문 쓸 수 있는지 확인하려고 문제 냄
    for idx, num in enumerate(input_data):
      if num >= rtn_value[0]:
          rtn_value[0] = num
          rtn_value[1] = idx
    return tuple(rtn_value)

# 12번
# 소수: 약수가 1과 자기 자신인 수
# 2, 3, 5, 7, 11, 13...
def is_prime(num):
    if num < 2:
        return False
    if num == 2:
        return True

    # 1과 자기 자신을 제외한 나머지 모든 수(2~n-1) 중 하나라도
    # 나누어 떨어지면 소수가 아님.
    for i in range(2, num):
        if num % i == 0:
            return False
        else:
            return True

def solution_7(input_data1, input_data2):
    # [2,3,4,5,6,7]
    # [2,3,4,6,9]
    # # 2중 for 문으로 동일한 값을 먼저 저장
    # common_data = []
    # for i in input_data1:
    #     for j in input_data2:
    #         if i == j:
    #             common_data.append(i)
    # set + bit 연산자..
    # 중복여부까지 파악해야 한다면...
    common_list = set(input_data1) & set(input_data2)
    result = []
    for num in common_list:
        if is_prime(num):
            result.append(num)
    return result

# 13번
def solution_8():
    n = 15
    # 한글로 명시되어 있는 작업 지시서를 보고
    # 코드로 만들어 낼 수 있는지를 확인
    exp_num_list = []
    # 1. 1~15 숫자 중에 소수를 판단해야 함.
    primes = [i for i in range(2, n + 1) if is_prime(i)]
    # 위에랑 아래랑 같은 코드
    # temp_list = []
    # for i in range(2, n+1):
    #     if is_prime(i):
    #         temp_list.append(i)

    # 2.르장드르 공식 적용
    for p in primes:
        temp_n = n
        sum_exp = 0
        while temp_n >= p:
            sum_exp += temp_n // p
            temp_n //= p
        exp_num_list.append(sum_exp)
    return exp_num_list, (exp_num_list)

# 14번 피보나치 수열
def solution_9(n):
    # 초기 값
    fibonacci = [0,1]

    if n == 0:
        return [0]
    elif n == 1:
        return [0,1]

    for i in range(2, n+1):
        next_fibo = fibonacci[i-1] + fibonacci[i-2]
        fibonacci.append(next_fibo)

    return fibonacci
# 15번
# 계산복잡도: 0(N) --> example: 이중 for ->
def solution_10(in_list, M, K):
    result = 0
    # solution6이 제일 큰값에 해당하는 인덱스
    max_val1, max_idx1 = solution_6(in_list)
    # 삭제하지 말고 for 문 돌면서 다음 max 값 찾아볼 것
    in_list.remove(max_val1)
    max_val2, max_idx2 = solution_6(in_list)
    count = 0
    for i in range(M):
        if count != K:
            result += max_val1
            count += 1
        else:
            result += max_val2
            # 이렇게 해야 반복문에서 제일 큰 값을 K번만큼 더해질 수 있음
            count = 0
    return result
# 15번
# 계산복잡도: 0(1)
def solution_11(in_list, M, K):
    result = 0
    # 오름차순으로 정렬. (reverse --> 내림차순 정렬)
    in_list.sort(reverse=True)
    max_num1 = in_list[0]
    max_num2 = in_list[1]

    # maxval1=6, maxval2=5
    #6665 6665 66(M이 10이다 일때 66)
    total_loop = M // (K+1)
    add_rest = M % (K+1)
    mul_val = (max_num1 * K) + max_num2 # 6665
    result = (mul_val * total_loop) + (max_num1 * add_rest)
    # 연산의 우선순위로 인해 결과가 다르게 도출 될 수 있어
    # 괄호를 항상 넣는 습관을 가집시다.
    # 사칙연산의 우선 순위는 다들 잘 알고 있음
    # num**(1/2)
    # (num ** 1)/2

    return result


# 1번
from unittest import result
import time
if __name__ == "__main__":

# 1번 문제 변수를 지정할 수 있고, 기초 출력 확인
    # # 변수명으로 str <-- 지양해주세요.
    # str_val = "Hello World"
    # print(str_val)
    #
    # 2번 문제. 입력을 받을 수 있는지
    # input 메서드로 반환되는 자료형은 문자열
    # 연산을 할 경우 반드시 형변환 해주어야 함
    # num1 = int(input("Enter first number: "))
    # num2 = int(input("Enter second number: "))
    # 연산자 중에 몫 연산자 알고 있는지.
    # 자료형 중 튜플에 대해 이해하고 있는지.
    # 나누기를 할 경우, 소수점 발생 시 다시 int로 형변환 (//)
    # result =(num1 + num2, num1 * num2, num1 // num2)
    #

    # 3번 문제 빈리스트 만들고 append 메서드를 아는지
    # 입력을 세 번 받을껀지.. ==> 반복문 사용할건지
    # num1 = int(input("Enter first number: "))
    # num2 = int(input("Enter second number: "))
    # num3 = int(input("Enter third number: "))
    # result.append(num1)
    # result.append(num2)
    #
    # for i in range(3):
    #     num = int(input("Enter number: "))
    #     result.append(num)

    # 4번문제 Slicing 가능 여부
    # text = "pythonProgramming"
    # print(text[:])

    # 5번 문제 딕셔너리 자료형으로부터 특정 키에 해당하는 값을 가지고 올 수 있는지
    # dict = {key:value, key1:value1}
    # value ==> dict['key']
    # 나이 + 1 --> 형변환 하면 되는데
    # info = {'name': 'Alice', 'age': '20', 'city': 'Daegu'}
    # name = info['name']
    # age = info['age']
    # # 문자열 내장 함수 사용(. <-- 찍어보고 메서드 좀 보라구요..)
    # print(f'{name} -> {name.lower()}')
    # print(f'{age} -> {int(age) + 1}')

    # 6번 문제 문자열 분리, 슬라이싱, 등등
    # input_str = '2026-04-09'
    # result = solution_1(input_str)
    # print(f'today is{result[0]}, {result[1]}, {result[2]}')

    # 7번 문제
    # random.seed(100)
    # input_list = [random.randint(1,3000) for _ in range(10)]
    # print(solution_1(input_list))

    # 8번 문제
    # fruits = ("apple", "banana", "cherry")
    # price = (4000, 3000, 5000)
    # # example
    # fruit_counts = {}
    # # fruits_counts = {"apple": 3,"banana": 1, "cherry":2}
    # # zip_dict = {"apple": 4000, "banana": 3000, "cherry": 5000}
    # for fruit in fruits:
    #     count = int(input(f'{fruits}: '))
    #     fruit_counts[fruits] = count

    # 9번 문제
    # 주어진 리스트에서 양수, 음수를 구분할 수 있나?
    # 리스트 중첩으로 처리할 수 있고,
    # lamda --> 처리할 수 있나?
    # input_data: 문제에서 주어진 리스트

#15번
    start = time.time()
    print(solution_10(in_list, 90000000, 3))
    end = time.time()
    print(f'수행시간이 {end-start} 초 걸렸습니다')
    start = time.time()
    print(solution_11(in_list, 90000000, 3))
    end = time.time()
    print(f'수행시간이 {end-start} 초 걸렸습니다')



























