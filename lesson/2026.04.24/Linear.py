import torch
import random
import numpy as np
import matplotlib.pyplot as plt

# 함수 작성 시 comment를 다는 습관을 가지자.
###############################################
#함수명: get_data
#input: None
#output/return: train_x, train_y (Type: Torch Tensor)
# 선형 방정식 y = ax+b를 바탕으로 (a:gradient, b:intercept)
# 오차를 포함한 x, y 데이터 생성 후 생성된 데이터 반환
###############################################
def get_data(): # 함수 입력데이터는 없어서 ()
    random.seed(424) # 랜덤
    # 선형 방정식 계수(Confficient) 임의 지정 #선형방정식의 a와 b를 정하자
    grad = 2.3 #기울기
    intercept = 0.88

    # 오차범위: 10% # 랜덤하게 나올 수 있는 점들 생성
    gap = 0.1

    # number of Data: 20 데이터 20개 정도
    num_data_points = 20

    # 각각의 오차들이 들어갈 배열 만들기
    x_values = []
    y_values = []

    # x,y data생성
    for i in range(num_data_points):
        # 1X값 [1,20]중에서 랜덤으로 하나 추룰
        x = random.uniform(1,20) #1과 20사이에 랜덤하게 가지고 와서

        #2. 직선방정식 + 랜덤 오차
        # x값 가지고 오고 곱한거에 10으로 곱해주면
        linear_eq = grad * x + intercept
        noise = random.uniform(1-gap,1+gap)
        y = linear_eq * noise

        x_values.append(x)
        y_values.append(y)

        # list => numpy => torch tensor
        train_x = torch.from_numpy(np.array(x_values)).view(num_data_points,1) #
        train_y = torch.from_numpy(np.array(y_values))

        return train_x, train_y

        #get weight함수 만들기
    ###############################################
    # 함수명: get_weights
    # input: None
    # output/return: 학습 파라미터인 w(weights), b(bias)
    # 선형 방정식 y = ax+b를 바탕으로 (a:gradient, b:intercept)
    # 학습 파라미터를 랜덤으로 하나 지정
    # requires_grad = True 셋팅(w,b 모두) p.4cost w 미분하는거라
    ###############################################
    def get_weights():
        w = torch.randn(1) # w, b는 랜덤으로 처리
        b = torch.randn(1)

        w.requires_grad = True
        b.requires_grad = True

        return w, b #손실가설함수 p.8 여기까지 작성을함

    ###############################################
    # 함수명: simple_network
    # input: train_x
    # output/return: 학습 파라미터인 w(weights), b(bias)가 반영된 예측 값 #학습파라미터가 곱해지고 더해진
    # H(train_x) = w*train_x + b
    # torch.matmul 사용? 뭘 사용할지 결정해서 코드 작성해보세요. #
    ###############################################
    def simple_network(x): #카멜: simpleNetwork, trainX, lossFunc
        y_pred = torch.matmul(x.float(), w.float()) + b
        return  y_pred

    # 과제2: loss/cost function등등에 대해 주석 작성해보기
    def loss_func(y_pred, y):
        loss = torch.mean((y_pred-y).pow(2).sum()) #8쪽 cost식 보고 코드 짜보기 딥러닝수학시간에 했음
        #8쪽 loss랑 for 두 줄 반드시 넣어주기 이유는
        #누적 미분 방지
        for param in [w,b]:
            if param.grad is not None: # 미분한번이라도 했으면
                param.grad.data.zero_() # 초기화해라
        loss.backward()
        return loss.data

    def param_update(lr): # 6페이지 마지막 식
        w.data = w.data - lr * w.grad.data
        b.data = b.data - lr * b.grad.data

    if __name__ == '__main__':
        # 1. 학습 데이터 준비
        train_x, train_y = get_data()
        print(train_x.shape)
        print(train_y.shape)
        # 2. 학습 파라메터 셋팅
        w, b = get_weights()
        print(w.shape, b.shape)
        print(w, b)
        # epoch을 돌면서 수행할 함수
        # 과제1: 네임스페이스를 자동으로 찾아가는 방식이 안되도록 함수 작성해볼 것
        # 최대한 지역변수와 return 값을 활용해서 함수 작성해볼 것
        # simple_network(train_x)
        # 3.하이퍼파라메터 셋팅
        learning_rate = 1e-6 # 10^6 10의 마이너스 6승
        num_epochs = 1000

        # 그래프 그릴 때 필요한 값 저장
        loss_x = []
        loss_y = []

        #4. 지정된 epoch만큼 돌면서 경사타고 내려오는 거 구현
        for epoch in range(num_epochs+1):
            # 가설함수 "예측 값"
            # 우리는 데이터를 20개만 사용했기 때문에 20x1사이즈의 데이터를 예측
            y_pred = simple_network(train_x)

            # loss값 계산 및 미분
            loss = loss_func(y_pred, train_y)
            if epoch % 50 == 0:
                print(f'Current Loss: {loss}')
            loss_x.append(epoch)
            loss_y.append(loss)

            #학습 파라미터 갱신
            param_update(learning_rate)

        # 5. 결과물 시각화
        print(w,b)
        plt.figure()
        # 데이터 분포와 추론된 모델의 파라미터로 그은 선
        plt.plot(train_x.detech().numpy(), train_y.detach().numpy(), 'ro', label='Data')
        plt.plot(train_x.detech().numpy(), y_pred.detach().numpy(),'b', label='Prediction')
        plt.legend()
        plt.title("Linear Regression")
        plt.show()

        plt.figure()
        # loss값이 안정적으로 잘 떨어지는지 확인
        # learning_rate를 더 작게할지 크게할지 결정 가능
        plt.plot(loss_x, loss_y)
        plt.title("Loss")
        plt.xlabel("Epoch")
        plt.ylabel("Loss")
        plt.show()
        # epoch 을 돌면서 수행할 함수
        # simple_network(train_x, w, b)

