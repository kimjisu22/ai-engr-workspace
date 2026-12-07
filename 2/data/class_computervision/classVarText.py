# 클래스 쓸 때가 있다 Account를 만들어보기 자료 클래스 변수 오른쪽

# 클래스
class Account:
    # 클래스 변수 -> 공유하는 변수
    cntAccounts = 0
    uniqAccountNum = 10000
    total = 0
    def __init__(self, name, alias, passwd):
        # 클래스 변수 -> 클래스변수.
        Account.cntAccounts += 1
        Account.uniqAccountNum += 1
        self.name = name
        self.alias = alias
        self.passwd = passwd
        self.numUniqAccount = Account.uniqAccountNum
        # 내가 가지고 있는 계좌 금액
        self.total = 0

    # 수입이 발생을 했다고 치면
    def income(self,money):
        Account.total += money
        self.total += money

user1 = Account('user1', '용돈', '1234')
user2 = Account('user1', '월급', '0000')
user3 = Account('이승재', '월급', '1111')

user1.income(1000000)
user2.income(20000000)
user3.income(30000000)

print(Account.cntAccounts)
print(Account.uniqAccountNum)
print(Account.total)
print(user1.total)
print(user3.total)
print(user3.total)

# 회사, 신입사원 등을 예시로 클래스 변수 관련 코드 하나 작성해보기.
# 위 코드에서 여러가지 테스트 해보기 등등...

# 다음 주는 상속 깃 이런데 받아서 하는거 보고 구조가 많이 다른지 보고 원래 내가 프로젝트 하고 있는 부분에서 클래스 구섣도 한 번 보기
# 트렌드가 절치지향에서 객체지향으로 넘어가고 있고 객체지향의 여러가지 장점중에 재사용성이 있다.
# 오버로딩 오버라이딩으로 모듈을 재생산하거나 쉽게 한다. c기준이면 새롭게 만들어야한다.
# 얘는 클래스 하나를 재정의되어있고 재사용하기 좋게 되어있다.
# 이 큰 틀을 눈으로 계속 익혀주기!