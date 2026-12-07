# 1. 리스트 내장 함수 중 pop()함수를 구현하시오.
# pop()함수에 인자를 넣지 않고 실행하면 리스트의 제일 마지막 요소를 반환하고 리스트의 마지막 원소를 삭제한다.
# pop(1)과 같이 인자에 인덱스를 넣으면 인덱스에 해당하는 값을 리스트에서 가져와서 반환하고 해당 원소를 삭제한 리스트를 업데이트 해야한다.
# 구현조건
# 함수명: impl_pop
# 파라미터: Index(리스트의 특정 인덱스 값을 인자로 받음), input_list(처리할 리스트)
# 1) 입력: input_list = [1,2,3,5,6,9]
# -> 9,[1,2,3,5,6]
# 2) 출력: print(impl_pop(3), print(input_list))
# -> 5,[1,2,3,6]
# 3. 리스트의 인덱스 값이 넘는 값이 들어오면 "-1"을 출력
input_list = [1, 2, 3, 5, 6, 9]
Index = []
def impl_pop():

    for i in range(len(input_list)):
        Index = int(input("input_list=[1,2,3,5,6,9] 삭제할 인덱스값을 입력하세요: "))

        if Index == input_list[i]:
            print(input_list.remove)

        else:
            print(-1)

print(impl_pop()), print(input_list)
