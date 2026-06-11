class father :
    def property(self):
        print(" He has a house")
    def land(self):
        print(" He has a land")

class son(father):
    def study(self):
        print(" He is studying in college")

class daughter(father): 
    def dance(self):
        print(" She is learning dance")

class grandson(son , daughter):
    def play(self):
        print(" He play games ")

# Creating objects

grandson1 = grandson()
print("Grandson:")
grandson1.property()

grandson1.land()
grandson1.study()
grandson1.dance()
grandson1.play()
