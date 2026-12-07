import torch

print(torch.cuda.is_available())
print(torch.cuda.device_count())
import time
start = time.time()
a = torch.rand(20000,20000)
b = torch.rand(20000,20000)
c = a.matmul(b)
end = time.time()
print(f'CPU time: {end - start} seconds')

use_gpu = torch.cuda.is_available()
start = time.time()
if use_gpu:
    a = a.cuda()
    b = b.cuda()
    a.matmul(b)
end = time.time()
print(f'GPU time: {end - start} seconds')

# 평균, max, argmax...
a = torch.FloatTensor([[1,4],[5,2]])
b = torch.FloatTensor([4,5,6,7])
# print(a.mean(dim=0))
# print(a.mean(dim=1))
# print(a.sum(dim=0))
# print(a.sum(dim=1))

print(a.min(dim=0))
print(a.max(dim=1))
print(a.argmax())

#  shape 변경, 2x2x2 --> 4x2 -> 1x2x4
# 2x2x3 만들기
t = torch.FloatTensor([
    [
        [1 ,2 ,3],
        [4, 5, 6]
    ],
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
])
print(t.shape) # torch.size([2,2,3]) ==> 3d tensor
# 2d tensor ==> [4x3]
# view (reshape: numpy)
t2 = t.view([-1, 3]) # -1의 의미: 알아서 너가 계산해서 잘 정리해줘.(나는 뒤에 3만 맞추어주고 너 스스로 계산해줘 로우는 상관없고 컬럼만 맞춰주면 돼)
t3 = t.view([-1, 1, 3])
# mx1x3에서 1,3은 반드시 지키고 나머지는 알아서 계산
# 원본은 2x2x2(위에 t 원소 12개) ==> mx1x3 ==> "4"x1x3(4를 알아서 계산함)
print(t)
print(t2)
print(t2.shape)

# squeeze: nx1 --> n으로 만드는거. (제거) 하나의 차수를 제거해주는 역할을 함
t = torch.FloatTensor([[0], [1], [2], [3]])
print(t)
t_sq = t.squeeze()
print(t_sq)
# 스퀴즈는 제거 언스퀴즈는??몰라  스택은 쌓는거. dim를 헷갈려 하지 말고 이해하면 됨

# 뷰는 ?랑 같은거다?? 기억하라는데...

