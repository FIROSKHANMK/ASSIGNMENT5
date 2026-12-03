#class EvenNumber:
#    def __init__(self, start=2):
#        self.start = start

#    def even_numbers(self, n):
#        current = self.start
#        for i in range(n):
#           yield current
#            current += 2



#x= EvenNumber()

#for i in x.even_numbers(10):
#    print(i)

#def main(x):
#    def sub():
#        print("hello")
#        x()
        
#    return sub





#@main
#def xyz():
#    print("my name is firos")

#xyz()

#import re
#x="hello my name is firos and my mail is firoz@gmail.com hi i am akhil and my mail is akhil@gmail.com"
#p=r'[a-z0-9]+@[a-z]+.com'
#a=re.findall(p,x)
#print(a)

#import re
#x="my name is firoz and my number 9865432690 my name is akhil my number is 8753456780"
#p=r'[0-9]{10}'
#a=re.findall(p,x)
#print(a)

import re
x='my name is firoz and i am from kozhikode,my name is akhil and i am from kannur'
p=r'akhil'
a=re.sub(p,'rahul',x)
print(a)

