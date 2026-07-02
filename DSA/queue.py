from collections import deque
class queue:
    def __init__(self):
        self.queue=deque()
    def insert(self,value):
        self.queue.append(value)
    def delete(self):
        if len(self.queue)>0:
            return self.queue.popleft()
        else:
             return None
        
    def __str__(self):
        return str(self.queue)
    

my_queue=queue()
my_queue.insert(100)
my_queue.insert(200)
my_queue.insert(300)
print(my_queue)
my_queue.delete()
print(my_queue)