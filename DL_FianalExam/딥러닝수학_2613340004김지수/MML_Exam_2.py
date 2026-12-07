# 입력층에 있는 Weight들이 출력 층의 Error에 미치는 영향을 계산하기 위해서 Chain-Rule을 이용한 Backpropagation을 수행하여야 한다.
# 다음과 같은 신경망이 주어졌을 때 Backpropagation에 의해 업데이트 되는 Weight들을 구하는 코드를 작성하고, "MML_Exam_2.py"로 저장하여 제출하시오.
# (실제 코드 작성 시에는 W1=0.2, W2=0.23, W3=0.38, W4 = 0.35, W5 = 0.42, W6 = 0.32, W7=0.64 W8=0.6으로 셋팅 후 계산 결과를 도출하시오.
# 조건1: Weight 5,6,7,8 이 Total Error에 미치는 영향을 구하는 코드만 작성하시오.(Backpropagation 1단계)
# 조건2: Forward phase에서 계산되어지는 값은 미리 계산해놓고 z3, z4를 W5, w6, w7,w8로 편미분한 값도 미리 계산해놓는다.
# 조건3: Sigmoid함수는 별도로 만들어서 사용하며, Learning Pate값은 0.5로 셋팅한다.

import numpy as np

w1= 0.2
w2 = 0.23
w3 = 0.38
w4 = 0.35
w5 = 0.42
w6 = 0.32
w7 = 0.64
w8 = 0.6
x1,x2 = 0.1, 0.2
def sigmoid(val):
    1 * (1+e^(-x1))

lr = 8.5



z3 = w5 * h1 + w6 *h2
dz3_w5 = h1
dz3_w6 = h2
z4 = w7*h1 + w8*h2
dz4_w7*h1 + w8 *h2
dz4_w7 = h1
dz4_w8 = h2
o1 = sigmoid(z3)
o2 = sigmoid(z4)

Eo1 = 0.5*(target_o1 - o1)**2
Eo2 = 0.5*(target_o2 - o2)**2
Etotal = Eo1 + Eo2

print(z1,z2,h1,h2,z3,z5,o1,o2,Etotal)

def backpropagation_1(weight, d_weight, target, output):

if __name__ == '__main__':
    print(backpropagation_1(w5, dz3_w5, target_o1, o1))
    print(backpropagation_1(w6,dz3_w6, target_o1, o1))