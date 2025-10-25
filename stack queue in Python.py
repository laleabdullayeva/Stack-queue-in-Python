#tack<int>	yaradın.	10,	20,	30	ədədlərini	əlavə	edin.	Ən	yuxarı	elementi	çap	edin,birini	çıxarın	və	ölçüsünü göstərin.
from collections import deque
'''stack=deque()
stack.append(10)
stack.append(20)
stack.append(30)
print("en yuxari element:",stack[-1])
stack.pop()
print("olcusu:",len(stack))
#:Bir neçə elementli std::stack<double>yaradın.Boşalana qədər çıxarın	və	hər	elementi çap edin.
stack=deque()
stack.append(1.1)
stack.append(2.2)
stack.append(3.1)
stack.append(4.1)
while len(stack) > 0:
    element=stack.pop()
    print(element)
#Sözü	daxil edin,	hər	simvolu	stack-a	əlavə edin və tərsinə çap  edin.
a=input("soz daxil edin:")
stack=deque()
for i in a:
    stack.append(i)
ters=""
while len(stack)>0:
    ters+=stack.pop()
print("ters soz:",ters)
#Yığın	boş	deyilsə,top()elementini	iki	dəfə çap edin (yığından silmədən).	
stack=deque([10,20,30,45])
if len(stack)>0:
    top=stack[-1]
    print(top)
    print(top)
#	Yığ ının	elementlərinin	cəmini	tapın,	amma	yığ ın	sonunda	dəyişməməlidir.
stack=deque([10,20,30,45])
sum=sum(stack)
print("cem:",sum)
#Yığ ındakı	tək	ədədlərin	sayını	tapın.	
stack=deque([10,21,30,45,51,60,77,8])
count=0
for i in stack:
    if i%2==1:
        count+=1
print(count)
#	Orijinal yığını	dəyişdirmədən	eyni	nüsxəsini	yaradın.
stack=deque([10,21,30,45,51,60,77,8])
new=deque()
for i in stack:
    new.append(i)
print(new)
#Müsbət ədədi	səkkizlik	say	sisteminə	çevirin.
a=int(input("ededi yaz:"))
stack=deque()
num=a
while num>0:
    t=num%8
    stack.append(t)
    num=num//8
eded=""
while len(stack)>0:
    eded+=str(stack.pop())
print(eded)
#Yığındakı maksimum ədədi	tapın.
stack=deque([10,21,30,45,51,60,77,8])
print(max(stack))
#	"A",	"B",	"C"	elementlərini	əlavə	edin,	front	və	back	göstərin,	birini	çıxarın	və	ölçüsünü çap	edin.
stack=deque()
stack.append("A")
stack.append("B")
stack.append("C")
print("front:",stack[0])
print("back:",stack[-1])
stack.pop()
print("olcu:",len(stack))
#	Növbəni	boşalana	qədər	çıxarın	və	elementləri	çap	edin.	
queue = deque(["A", "B", "C"])
while len(queue) > 0:
    element = queue.popleft()  
    print(element)
#	Növbədə	olan	elementlərin ədədi	ortasını	tapın.
queue = deque([10,20,24,26,35,643,2354])
sum=sum(queue)
count=len(queue)
print("ededi orta:", sum/count)
#:	Növbənin	ilk	3	elementini	çıxarın	və	qalanları	çap	edin.	
queue = deque([10,20,24,26,35,643,2354])
for i in range(3):
    queue.popleft()
print(queue)
#Növbədən	yalnız	cüt ədədləri	çıxarın	və	çap	edin.	
queue = deque([10,20,24,26,35,643,2354])
new=deque()
for i in queue:
    if i%2==0:
        new.append(i)
print(new)
#Növbədə	5	ədədinin	neçə	dəfə	təkrarlanmasını	tapın.	
queue = deque([5, 10, 5, 7, 5, 5, 12])
say = queue.count(5)
print("5 ədədinin sayı:", say)
#	Stack	istifadə	edərək	növbəni	tərsinə	çevirin.	
queue = deque([10,20,24,26,35,643,2354])
stack=deque()
while len(queue)>0:
    element=queue.popleft()
    stack.append(element)
while len(stack)>0:
        element=stack.pop()
        queue.append(element)
print(queue)
#:	Növbənin	ilk	elementini	çıxarın	və	onun	ən	böyük	olub-olmadığ ını	yoxlayın.
queue = deque([10, 20, 5, 30, 25])
first = queue.popleft()
print("Çıxarılan element:", first)
max_in_queue = max(queue) if len(queue) > 0 else None
if max_in_queue is None:
    print("Queue boşdur, müqayisə edilə bilməz")
elif first > max_in_queue:
    print(first, "ən böyük elementdir")
else:
    print(first, "ən böyük element deyil")
#Q1	və	Q2	növbələrini	birləşdirib	Q3-ə	əlavə	edin.	
Q1 = deque([1, 2, 3])
Q2 = deque([4, 5, 6])
Q3 = deque([7, 8])
for x in Q1:
    Q3.append(x)
for x in Q2:
    Q3.append(x)
print("Q3 birləşdirilmiş:", Q3)'''
#:	Iki	stack	istifadə	edərək	push	(enqueue)	əməliyyatını	nü mayiş	etdirin
stack1 = []  
stack2 = []  
def enqueue(x):
    stack1.append(x)  
def dequeue():
    if not stack2:           
        while stack1:        
            stack2.append(stack1.pop())
    if stack2:
        return stack2.pop()
    else:
        return None
enqueue(10)
enqueue(20)
enqueue(30)
print(dequeue())  
print(dequeue())  