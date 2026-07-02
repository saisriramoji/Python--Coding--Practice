class student:
    def __init__(self, name, marks,):
        self.name=name
        self.marks=marks
    
    def hello(self):
        print("hello")

    def get_avg(self):
        sum=0
        for val in self.marks:
            sum+=val
        print("hi", self.name, "your avg score is: ", sum/3)



s1=student("tony",[89, 66, 99])
s1.get_avg()

s1.name="iroman"
s1.get_avg()

s1.hello()