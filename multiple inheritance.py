class daddy():
    def skill1(self):
        print("driving")

class mom():
    def skill2(self):
        print("cooking")

class babu(daddy,mom):
    def skill3(self):
        print("coding")

b=babu()
b.skill1()
b.skill2()
b.skill3()