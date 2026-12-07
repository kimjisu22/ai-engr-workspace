# 객체 지향언어 이해. 자바랑 비교 등
# 객체 지향: 객체를 정의하는것 부터 시작
# 예) 아침에 일어나서 학교를 가는 과정

# 절차 지향이면 함수로 호출을 하는데
# 일어난다(wakeup) --> 씻는다(wash) --> 밥먹는다(eat) --> 버스를 탄다(take bus) -->
# 요금지불(tag) --> 학교도착
# 함수를 만들어놓고 부르는것 한줄로 죽 적거나

# 근데 객체지향은
# 행위 정하고 어떤걸 클래스로 만들지 정한다.
# 객체 정의하고
# 1) 학생 클래스, 버스/지하철/택시 클래스, 학교/집 클래스 만들 수 있다.
# 2) 각 객체가 제공하는(수행하는) 기능을 구현(메서드)
# 3) 각 객체가 제공하는 기능들 간의 소통(메세지 전달) 객체간 협력 구현 가능
# std객체에서 bus객체의 메서드를 호출하는 것이 가능하다. (std객체에서 bus객체에 take할 수 있다는 말)
# 자바로 만드는건 스스로 하기

"""
자바로 하면
java, class name = file name
student.java
// 얘는 클래스라 껍데기라 프로그램이 아무것도 할 수 없음 그래서 객체를 생성해주어야 할 수 있음
public class Student {
    // 멤버 변수 정의 - null값인데
    public String stdName;
    public int grade;
    public static String stddSchoolName;

    // 생성자 만들기 - 오버로딩
    public Student(String StdName, int grade) {
        this.stdName = stdName;
        this.grade = grade;
    }

    //메서드 정의 - 멤버변수가 하는 행위를 메서드
    public String shoeInfo() {
        return stdName +...;
        }
    }
    // 객체 생성 -> ai모델을 수정하려면 상속을 받아서 수정을 하거나 해야함
    Student std1 = new Student('shin', 1);
"""

## python으로 바꾸기
# 클래스 멤버변수 없음
class Student:
    # 클래스 변수
    SchoolName = 'polytechnics'
    # 생성자
    def __init__(self, name, money):
        # 사용하고 싶은 멤버변수 적으면 됨
        self.name = name
        self.grade = 1
        self.money = money

    # 객체간의 통신을 위해서 버스 객체를 받음
    def takeBus(self, bus):
        bus.take(1500)
        self.money = self.money - 1500

    # 어번에는 지하철 타기
    def takeSubway(self, subway):
        subway.take(1500)
        self.money = self.money - 1500

    def showInfo(self):
        print(f'{self.name} 학생이 가진 돈은 현재 {self.money} 입니다.')

# 버스 클래스 만들기
class Bus:
    # 생성자
    def __init__(self, busNum):
        self.busNum = busNum
        self.numPassenger = 0
        self.money = 0

    def take(self, money):
        # 탈때마다 1명씩 추가
        self.numPassenger += 1
        self.money += money

    def showInfo(self):
        print(f'{self.busNum}번 버스의 승객은 {self.numPassenger}'
              f'이고, 현재 수입은 {self.money}입니다.')

# 지하철 클래스
class Subway:
    # 생성자
    def __init__(self, lineNum):
        self.lineNum = lineNum
        self.numPassenger = 0
        self.money = 0

    def take(self, money):
        # 탈때마다 1명씩 추가
        self.numPassenger += 1
        self.money += money

    def showInfo(self):
        print(f'{self.lineNum}번 버스의 승객은 {self.numPassenger}'
              f'이고, 현재 수입은 {self.money}입니다.')

# student 객체 만들기

std1 = Student('이승재' ,10000)
std2 = Student('홍승현' ,20000)
std3 = Student('김지수' , 30000)

bus420 = Bus(420)
subway1 = Subway(1)

# 메서드 호출 등 수행
std1.takeBus(bus420)
std2.takeBus(bus420)
std3.takeSubway(subway1)
std1.showInfo()
std2.showInfo()
std3.showInfo()
bus420.showInfo()
subway1.showInfo()

# 택시 클래스 하나 만들기 (생성자에서 택시 이름 등도 고민)
# 학생도 추가해보기.
# 학생, 버스,지하철 클래스에 추가 메서드도 추가해서 확인해보기.

