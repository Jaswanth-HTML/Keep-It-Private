class My_class:
    __privateVar = 7;

    def __privMeth(self):
        print("I'm in the class My_class.")

    def Hello(self):
        print("The private variable is {}".format(My_class.__privateVar))
    
foo = My_class()
foo.Hello()

try:
    foo.__privMeth
except:
    print("Could not print the __privMeth method because it is private")