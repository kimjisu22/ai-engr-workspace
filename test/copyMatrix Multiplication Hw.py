a = [[1.0,0.5,2.0],[2.0,1.0,0.0],[0.0,2.0,1.0]]
b = [[0.5,2.0,1.0],[1.0,0.0,0.5],[2.0,1.0,0.0]]

# 빈 배열 생성
c = []

# 값을 담아줄 변수 초기화
result1 = 0
result2 = 0
result3 = 0
result4 = 0

# 1행 1열. 리스트의 길이 만큼 반복문을 돌리고 result1의 변수에 증감연산자를 사용하여 나온 값들을 더하고 리스트 c에 insert를 이용해 리스트의 0번째 위치에 값을 담아준다.
for i in range(len(a[0])):
    result1 += (a[0][i] * b[i][0])
c.insert(0,result1)

# 1행 2열. 리스트의 길이 만큼 반복문을 돌리고 result2의 변수에 증감연산자를 사용하여 나온 값들을 더하고 리스트 c에 append를 이용해 값을 추가한다.
for i in range(len(a[1])):
    result2 += (a[0][i] * b[i][1])
c.append(result2)

# 2행 1열. 리스트의 길이 만큼 반복문을 돌리고 result3의 변수에 증감연산자를 사용하여 나온 값들을 더하고 리스트 c에 append를 이용해 값을 추가한다.
for i in range(len(a[0])):
    result3 += (a[1][i] * b[i][0])
c.append(result3)

# 2행 2열. 리스트의 길이 만큼 반복문을 돌리고 result2의 변수에 증감연산자를 사용하여 나온 값들을 더하고 리스트 c에 append를 이용해 값을 추가한다.
for i in range(len(a[1])):
    result4 += (a[1][i] * b[i][1])
c.append(result4)

# 리스트 출력
print(c)