import torch                                    # 파이토치 기본 라이브러리 (텐서 연산 및 신경망 기능 제공)
import torch.nn as nn                           # 신경망 레이어(Linear 등)들을 모아둔 모듈
import torch.nn.functional as F                 # 활성화 함수(Softmax 등)나 유용한 기능들이 들어있는 모듈
import torch.optim as optim                     # 최적화 알고리즘(Adam, SGD 등)을 모아둔 모듈
import matplotlib.pyplot as plt                 # 데이터를 시각화(이미지 출력)하기 위한 라이브러리
import torchvision.datasets as dsets            # mnist, fashin mnist 등 가지고 올 수 있음 # MNIST, FashionMNIST 같은 유명 오픈셋을 쉽게 다운로드하는 모듈
import torchvision.transforms as transforms     # dataset --> Tensor로 변경, to Image 이미지로 변경을 하거나... 그런 기능들이 있음 # 데이터를 텐서로 변환하거나 이미지 처리를 해주는 변환 모듈
                                                # dataset이 다운을 받으면 g?z?파일로 존재를 하는데 그거를 텐서나 이미지로 변환을 해줌...
import time                                     # 시간 측정을 위해 가져온 라이브러리 (현재 코드에선 미사용)
# 연산에 사용할 하드웨어 장치 지정 (NVIDIA GPU인 CUDA를 쓸 수 있으면 cuda, 없으면 CPU 사용)
# 현재 내 컴퓨터가 어떤 장치(cuda 혹은 cpu)를 쓰는지 콘솔에 출력
device = 'cuda' if torch.cuda.is_available() else 'cpu' 
print(device)
# FashionMNIST 학습용 데이터셋 다운로드 및 텐서 변환 설정
f_mnist_train = dsets.FashionMNIST(root='./data', train=True,
                       transform=transforms.ToTensor(), download=True)
# MNIST 학습용 데이터셋 다운로드 및 텐서 변환 설정
mnist_train = dsets.MNIST(root='./data', train=True,
                          transform=transforms.ToTensor(), download=True)
# MNIST 검증용(테스트) 데이터셋 다운로드 및 텐서 변환 설정
mnist_test = dsets.MNIST(root='./data', train=False,
                         transform=transforms.ToTensor(), download=True)
# DataLoader: 대용량 데이터를 메모리에 한 번에 다 올릴 수 없으니 배치 사이즈(100개)씩 쪼개서 넘겨주는 역할
#Dataloader
data_loader = torch.utils.data.DataLoader(mnist_train, # MNIST용 (섞어서 꺼냄)
                                          batch_size=100, shuffle=True) #찾아보기. 배치사이즈 크게 잡을수록 속도는 빠르다.
f_data_loader = torch.utils.data.DataLoader(f_mnist_train, # FashionMNIST용
                                          batch_size=100, shuffle=True)
# 텐서 형태의 데이터를 사람이 볼 수 있는 PIL 이미지 형식으로 바꾸는 변환기 정의
transform = transforms.ToPILImage()
# print(mnist_train)
# for i in range(5):
#     img = transform(mnist_train[i][0])
#     print(mnist_train[i][1])
#     print(img.size)
#     plt.imshow(img, cmap='gray')
#     plt.show()
###################################################################################
# model(x) = w*x +b <-  객체 생성 <- model에 x값 넣으면 저렇게 계싼해주는 녀석임
# (28, 28) --> 2차원 데이터로 표현 --> 1차원으로 계산하기 위해 28*28의 값을 사용하면 됨.
# (28, 28) --> 28x28 1차원 배열 데이터와 같습니다.
# 모델 생성 구간

# 선형 회귀(Linear) 레이어 생성: 입력 크기는 28*28(784개 픽셀), 출력 크기는 10(0~9 숫자 개수)
model = nn.Linear(28*28, 10)
# 계산해줘 쿠다야
# 생성한 모델을 GPU(CUDA) 메모리로 이동시켜 연산 속도를 높임
model = model.to(device)
# F.cross_entropy() 차이점...
# 손실 함수 정의: 다중 분류 문제이므로 CrossEntropyLoss 사용 (내부에 Softmax 계산 포함)
loss_fn = nn.CrossEntropyLoss() # softmax(wx+b)
# 최적화 도구 지정: Adam 알고리즘을 사용하며, 모델의 가중치(w, b)들을 학습률 0.001로 업데이트하도록 설정
optimizer = optim.Adam(model.parameters(), lr=0.001)

# 학습을 수행하는 함수 정의 (인자로 에포크 횟수를 받음)
def train(epoch):
    # data_loader에서 100개씩 묶인 이미지 데이터(data)와 정답 라벨(gt)을 꺼내서 반복
    for data, gt in data_loader:
        # data shape: 28x28 --> nn.Linear의 입력값과 동이랗게 맞춰줘야 함.
        data = data.view(-1, 28*28)
        # 연산을 위해 입력 데이터와 정답 데이터도 모두 GPU(CUDA)로 보냄
        data = data.to(device)
        gt = gt.to(device)
        # 이전 반복(루프)에서 계산되어 남아있던 기울기(gradient)를 0으로 초기화
        optimizer.zero_grad()
        # 모델에 데이터를 넣어서 예측값(y_hat)을 얻음
        y_hat = model(data)
        # 예측값과 실제 정답(gt)을 비교하여 오차(loss) 계산
        loss = loss_fn(y_hat, gt)
        # 역전파 수행: 오차를 바탕으로 각 가중치(w, b)들의 기울기(gradient)를 계산
        loss.backward()
        # 최적화 수행: 계산된 기울기를 바탕으로 모델의 가중치(w, b)들을 실제로 업데이트
        optimizer.step()
        # 하나의 에포크(전체 데이터 1회 학습)가 끝날 때마다 현재 오차(loss) 값을 출력
    print(f'epoch {epoch}, loss: {loss.item()}')
# train 함수를 실행하여 모델을 총 50번 반복 학습시킴
train(50)
# 학습이 완료된 모델 구조와 가중치 파일들을 'mnist_clf.pth'라는 이름으로 현재 폴더에 저장
torch.save(model,'mnist_clf.pth')

##########################################################################
# inference(추론) 및 검증 구간
# inference(추론) ->  보통 실행이라고 하지 않음. 이 분야에서는 학습/추론한다고 함. 정답이 없기 때문이다.
# 저장했던 모델 파일을 다시 불러옴 (weights_only=False는 가중치뿐만 아니라 모델 구조까지 통째로 로드한다는 의미)
model = torch.load('./mnist_clf.pth', weights_only=False)

for i in range(20 ):
    img = transform(mnist_test[i][0])
    print(mnist_test[i][1])
    plt.imshow(img, cmap='gray')
    plt.show()

    # [i] 인덱스, [0]: 이미지데이터, [1]: 라벨(GT)
    x_test = mnist_test[i][0]
    print(x_test.shape, x_test.dim, type(x_test))

    # 형태 변환을 해주어야 함.
    x_test = x_test.view(-1, 784)
    prediction = model(x_test)
    print(prediction) #
    prob = F.softmax(prediction, dim=1)
    print(prob)
    print(torch.argmax(prob, dim=1)) # list에서 가장 큰 값이 있는 인덱스를 반환하는 메서드
    print()

    # 총 데이터 1000개
    # total number of data: 1000
    # 1000개 중에 900개 맞추면 0.9라서 90%
    # correct: 900 --> 900/1000 --> 0.9 --> 90%
    # 맞추는거 확인하는 변수 correct
    correct = 0
    print(len(mnist_test))
    for i in range(len(mnist_test)):
        x_test = mnist_test[i][0]
        x_test = x_test.view(-1, 784)
        prediction =model(x_test)
        prob = F.softmax(prediction, dim=1)
        gt = mnist_test[i][1]
        if torch.argmax(prob, dim=1) == gt:
            correct += 1
    print(f'Accuracy: {(correct/len(mnist_test))*100}%')