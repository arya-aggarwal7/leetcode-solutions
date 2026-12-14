
class MyCircularDeque(object):

    def __init__(self, k):
        self.k = k
        self.dequeue = [None] * k

        self.front = -1
        self.rear = -1

    def insertFront(self, value):
        if self.isFull():
            return False

        if self.isEmpty():
            self.front = 0
            self.rear = 0

        else:
            self.front = (self.front - 1) % self.k

        self.dequeue[self.front] = value

        return True

    def insertLast(self, value):
        if self.isFull():
            return False

        if self.isEmpty():
            self.front = 0
            self.rear = 0

        else:
            self.rear = (self.rear + 1) % self.k

        self.dequeue[self.rear] = value

        return True

    def deleteFront(self):
        if self.isEmpty():
            return False

        self.dequeue[self.front] = None

        if self.front == self.rear:
            self.front = -1
            self.rear = -1

        else:
            self.front = (self.front + 1) % self.k

        return True

    def deleteLast(self):
        if self.isEmpty():
            return False

        self.dequeue[self.rear] = None

        if self.front == self.rear:
            self.front = -1
            self.rear = -1

        else:
            self.rear = (self.rear - 1) % self.k

        return True

    def getFront(self):
        if self.isEmpty():
            return -1

        return self.dequeue[self.front]

    def getRear(self):
        if self.isEmpty():
            return -1

        return self.dequeue[self.rear]

    def isEmpty(self):
        return self.front == -1

    def isFull(self):
        return (self.rear + 1) % self.k == self.front
