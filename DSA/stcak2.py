class stack():
    def __init__(self):
        self.values= list()
    def push(self,x):
        self.values.append(x)
    def pop(self):
        if len(self.values)>0:
            return self.values.pop()
        else:
            return None
    def top(self):
        if len(self.values)>0:
            return self.values[len(self.values)-1]
        else:
            return None 
    def __str__(self):
        return str(self.values)
    

my_stack=stack()
my_stack.push(2)
my_stack.push(3)
my_stack.push(4)
print(my_stack)
print(my_stack.pop())
print(my_stack.top())