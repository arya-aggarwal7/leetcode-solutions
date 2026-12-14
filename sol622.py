class MyCircularQueue(object):

    def __init__(self, k):

        self.k = k
        self.queue = [None]*k

        self.rear = -1
        self.front = -1
        
    def enQueue(self, value):

        if (self.rear+1)%self.k == self.front:
            return False

        if self.front == -1:
            self.front = 0

        self.rear = (self.rear+1)%self.k
        self.queue[self.rear] = value

        return True
        

    def deQueue(self):

        if self.front == -1:
            return False

        self.queue[self.front] = None

        if self.front == self.rear:
            self.front = -1
            self.rear = -1

        else:
            self.front = (self.front + 1) % self.k

        return True
        

    def Front(self):

        if self.front == -1:
            return -1

        else:
            return self.queue[self.front]
        

    def Rear(self):

        if self.rear == -1:
            return -1

        else:
            return self.queue[self.rear]
        

    def isEmpty(self):
        return self.front == -1 
        

    def isFull(self):

        return (self.rear+1)%self.k == self.front