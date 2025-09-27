class employee:
    def __init__(self):
        print("employee created")
    def __del__(self):
        print("destructor called employee deleted")
    #def sum(self):
    #   print("Hii")
obj = employee()
del obj
#obj.sum()