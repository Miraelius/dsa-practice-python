class Queue:
    def __init__(self):
        self.items = []
    def is_empty(self):
        return len(self.items) == 0
    def enqueue(self, item):
        self.items.insert(0,item)
    def dequeue(self):
        if self.is_empty():
            return None
        return self.items.pop()
    def size(self):
        return len(self.items)

def hot_potato(name_list,num):
    queue = Queue()
    for name in name_list:
        queue.enqueue(name)
    while queue.size() > 1:
        for i in range(num):
            #swap first index with last
            queue.enqueue(queue.dequeue())
        queue.dequeue()
        #return last remanining item
    return queue.dequeue()
print(hot_potato(["Bill", "David", "Susan", "Jane", "Kent",
"Brad"], 7))