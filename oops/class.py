class student:
    college_name='abc'
     
      #parameterized constructors
    def __init__(self, name, marks):
        self.name= name #obj attr
        self.marks=marks
    def welcome(self):
        print('welcome', self.name)
    def get_marks(self):
        return self.marks

s1= student('sai', 97)
s1.welcome()
print(s1.get_marks())

        