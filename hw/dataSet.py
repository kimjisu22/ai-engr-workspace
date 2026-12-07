import torch
from sklearn.datasets import fetch_california_housing
def split_train_test():
    torch.manual_seed(1)

    housing = fetch_california_housing()
    housing_target = housing.target
    print(housing.data.shape)

    cal_tensor = torch.FloatTensor(housing.data)
    #cal_tensor1 = torch.from_numpy(housing.data)

    print("cal_tensor: ", cal_tensor)
    #print("cal_tensor1: ", cal_tensor1)

    print(cal_tensor.size())
    print(cal_tensor.dim())



    #2번. 70%/30% train_x, train_y, test_x, test_y 에 넣기
    #shuffle 수행

    housing_shuffle_idx = torch.randperm(len(cal_tensor))
    sort_housing = cal_tensor[housing_shuffle_idx]
    sort_housing_target = housing_target[housing_shuffle_idx]

    seven = int(len(sort_housing)*0.7) #14447
    print(seven)

    train_x=cal_tensor[:seven]
    train_y=sort_housing_target[:seven]
    test_x=cal_tensor[seven:]
    test_y=sort_housing_target[seven:]


    #3번 kfold

    five = int(len(sort_housing)*0.2)


    x_fold1 = sort_housing[:five, :]
    x_fold2 = sort_housing[five:five*2, :]
    x_fold3 = sort_housing[five*2:five*3, :]
    x_fold4 = sort_housing[five*3:five*4, :]
    x_fold5 = sort_housing[five*4:five*5, :]

    print("x_fold1: ",x_fold1.size(), x_fold1)
    print("x_fold2: ",x_fold2.size(), x_fold2)
    print("x_fold3: ",x_fold3.size(), x_fold3)
    print("x_fold4: ",x_fold4.size(), x_fold4)
    print("x_fold5: ",x_fold5.size(), x_fold5)

    # ... 위에서 작성하신 코드 이어서 ...

    # fold들을 리스트에 담아놔야 for문을 돌리기 편합니다.
    folds_x = [x_fold1, x_fold2, x_fold3, x_fold4, x_fold5]

    # 최종적으로 5묶음의 세트를 담을 리스트


    for i in range(5):
    # 1. 검증 데이터(Validation)는 i번째 폴드 하나
        val_x = folds_x[i]

        # 2. 학습 데이터(Train)는 i번째를 제외한 나머지 4개를 합쳐야 함
        train_folds_list = []
        for j in range(5):
            if i != j:  # 검증용으로 쓴 i번째가 아닐 때만 추가
                train_folds_list.append(folds_x[j])

    # 3. 리스트에 모인 텐서들을 torch.cat으로 하나로 합침
                train_x_combined = torch.cat(train_folds_list, dim=0)

    # 4. (학습용, 검증용) 한 쌍을 묶어서 리스트에 저장
                folds_x.append([train_x_combined, val_x])
                print(f"Fold {i + 1} -> 검증셋: {val_x.size()}, 학습셋: {train_x_combined.size()}")
                print(val_x[:1, :])
                print(train_x_combined[:1, :])

    # # 확인용 출력
    # for idx, (train_x_combined, val_x) in enumerate(folds_x):
    #     print(f"{idx + 1}번째 세트: 학습데이터 크기 {train_x_combined.size()}, 검증데이터 크기 {val_x.size()}")

split_train_test()
















#a = cal_tensor[: , :]
#train_x 70%면 14447행
# train_x 70%면 14447행
#
# test_x 30%면 6000얼마행
#
#
# train_x 70% train_x[0:len(shuffle)*0.7 ,:7]
# train_y 70% train_y[:len(shuffle)*0.7]
#
# test_x  30%
# test_y 30%
#
