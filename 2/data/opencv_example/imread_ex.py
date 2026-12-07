# 09.28수업 opencv_기초 강의자료 웹캠에서 비디오 읽기

# https://docs.opencv.org/5.0/
import sys
import cv2
import numpy as np
from time import time

img = cv2.imread("D:/ai-engr-workspace/2/data/opencv_example/img/bab.png")

print(type(img)) # 타입 확인
print(img.shape) # 이미지 사이즈 확인
# BGR 원점 화소값 확인
print(img[0,0,0], img[0,0,1], img[0,0,2])
if img is None:
    sys.exit('파일을 찾을 수 없습니다.')


# 빈 배열 만들기
p2p_arr = np.zeros((img.shape[0], img.shape[1],3), np.uint8)

"""
# 파랑 img[y,x,0]
# 초록 img[y,x,1]
# 빨강 img[y,x,2]
"""

for h in range(img.shape[0]):
    for w in range(img.shape[1],3):
       b = img[0,0,0]
       g = img[0,0,1]
       r = img[0,0,2]







# 걸린 시간
start = time()
end = time()
print(f'{end - start} seconds')

start = time()
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
end = time()
print(f'opencv convert color: {end - start}seconds')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
end = time()

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray_resize  = cv2.resize(gray,(200,360)) #dsize(w,h)
img_resize = cv2.resize(img, dsize=(0,0), fx=0.5, fy=0.5)

cv2.imshow('display', img)
cv2.imshow('img-resize', img_resize)
cv2.imshow('gray-display', gray)
cv2.imshow('gray-resize', gray_resize)

cv2.waitKey(0)
cv2.destroyAllWindows()

import cv2
print(cv2.__version__)
print(cv2.getBuildInformation())


# 직접 해보기!!
# 코드로 만들어보기
# for문 2개 이미지 가져왔는거에서 새로운 수식
# 넘파이를 만들어서 해보기