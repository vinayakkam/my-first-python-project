import os#Importing all modules I can
from math import *
from sys import*
from datetime import*
from random import*
Func={'Single operand functions ':'log ,**2 ,pow ,sqrt ,sin ,cos ,tan ,cot ,sec ,cosec ,asin(inverse) ,acos(inverse) ,atan(inverse) ,acot(inverse) ,asec(inverse) ,acosec(inverse) ,fact ,sumation ',
          'Double operand functions ':'+ ,* ,- ,/ ,% ','Triple operands functions (simple) ':'+ ,* ,- ,/ ','Triple operands functions (complex) ':'+* ,*+ ,(+)* ,(+)/ ,(-)/ ,(-)*,(*)/ ,(/)+ ,(/)- ,+(/) ,-(/) '}
def sec (n):#Boring old functions which do a lot
    if(n!=90):
        act=(1/cos(radians(n)))
        return print('The secant of ',n,' : ','%.4f'%act)
    else:
        print('The secant of ',n,' : ∞')
def cosec (n):
    try:
        act=(1/sin(radians(n)))
        return print('The cosecant of ',n,' : ','%.4f'%act)
    except ZeroDivisionError:
        print('The cosecant of ',n,' : ∞')
def cot (n):
    try:
        act=(1/tan(radians(n)))
        return print('The cotangent of ',n,' : ','%.4f'%act)
    except ZeroDivisionError:
        print('The cotangent of ',n,' : ∞ ')
def acot (n):
    try:
        act=degrees(atan(1/n))
        return print('The cotangent inverse of ',n,' : ','%.4f'%act)
    except ZeroDivisionError:
        print('The cotangent inverse of ',n,' : 90')
def asec (n):
    if n==00:
        print('The secant inverse of ∞ : 90')
    else:
        act=degrees(acos(1/n))
        return print('The secant inverse of ',n,' : ','%.4f'%act)
def acosec (n):
    if n==00:
        print('The cosecant inverse of ∞ : 0')
    else:
        act=degrees(acos(1/n))
        return print('The cosecant inverse of ',n,' : ','%.4f'%act)
def sumation (n):
    s=0
    for i in range (n+1):
        s=s+i
    return s
def fact (n):
    if n==0:
        return 1
    else:
        return n*fact(n-1)
b=randint(0,21)#flash text generator
if b==0:
    numbu='23 + 49 - 19 = 53'
elif b==1:
    numbu='45 + 45 = 90'
elif b==2:
    numbu='(20 + 78 - 8)/20 = 40'
elif b==3:
    numbu='Random is '+ str(randint(1,1000))
elif b==4:
    numbu='Not defined'
elif b==5:
    numbu='Your number is defined'
elif b==6:
    numbu='Be good'
elif b==7:
    numbu='Do your best'
elif b==8:
    numbu='Math it is'
elif b==9:
    numbu='Math indeed'
elif b==10:
    numbu='Leave feedback when done'
elif b==11:
    numbu='Your feedback matters'
elif b==12:
    numbu='You matter'
elif b==13:
    numbu='Enhance yourself'
elif b==14:
    numbu='You are special'
elif b==15:
    numbu='This is a hobby'
elif b==16:
    numbu='Mathematical'
elif b==17:
    numbu='Radian'
elif b==18:
    numbu='Degree'
elif b==19:
    numbu='XYZ are axes'
elif b==20:
    numbu='Zero was invented by Aryabhata'
elif b==21:
    numbu='Mathematics is the music of reason'
print('Available functions:-')
print('Single operand functions : log ,**2 ,pow ,sqrt ,sin ,cos ,tan ,cot ,sec ,cosec ,asin(inverse) ,acos(inverse) ,atan(inverse) ,acot(inverse) ,asec(inverse) ,acosec(inverse) ,fact ,sumation,e^x ,degrees ,radians')
print('Double operand functions : + ,* ,- ,/ ,% ')
print('Triple operands functions (simple) : + ,* ,- ,/ ')
print('Triple operands functions (complex) : +* ,*+ ,(+)* ,(+)/ ,(-)/ ,(-)*,(*)/ ,(/)+ ,(/)- ,+(/) ,-(/) ')
print('============================\nThis is a complex calculator\n============================')#Beautification that took a long time
print(numbu)#splash text
while True:
    n=int(input('Enter number of operands involved (Enter 0 to exit) : '))
    if(n==0):
        op=input('Do you want to end your experience (y/n):')#Pls dont quit
        if op=='y':
            break
        elif op=='n':
            print('^_^ Continuing the experience ^_^')#JK no problem
            continue
        else:
            print('Invalid arguement')
            break
    elif n==1:
        a=int(input('Enter the operand :'))
        o=input('Enter the operation to be conducted : ')#Important part1
        if o=='log':
            l=log(a,10)
            print("The log of ",a," to base 10 : ","%.4f"%l)
        elif o=='**2':
            s= a**2
            print("The Square of ",a," : ",s)
        elif o=='pow':
            m=int(input('Enter the value of power : '))
            p=pow(a,m)
            print("The value of ",a,"**",m," : ",p)
        elif o=='sqrt':
            s=sqrt(a)
            print('The square root of ',a,' : ','%.3f'%s)
        elif o=='sin':
            si=sin(radians(a))
            print('The sine of ',a,' : ','%.4f'%si)
        elif o=='cos':
            co=cos(radians(a))
            print('The cosine of ',a,' : ','%.4f'%co)
        elif o=='tan':
            ta=tan(radians(a))
            print('The tangent of ',a,' : ','%.4f'%ta)
        elif o=='cot':
            ct=cot(a)
        elif o=='sec':
            sc=sec(a)
        elif o=='cosec':
            cs=cosec(a)
        elif o=='asin':
            asi=degrees(asin(a))
            print('The sine inverse of ',a,' : ','%.4f'%asi)
        elif o=='acos':
            aco=degrees(acos(a))
            print('The cosine inverse of ',a,' : ','%.4f'%aco)
        elif o=='atan':
            ata=degrees(atan(a))
            print('The tangent inverse of ',a,' : ','%.4f'%ata)
        elif o=='acot':
            act=acot(a)
        elif o=='acosec':
            act=acosec(a)
        elif o=='asec':
            act=asec(a)
        elif o=='sumation':
            s=sumation(a)
            print('The sumation of ',a,' terms : ',s)
        elif o=='fact':
            f=fact(a)
            print('The factorial of ',a,' : ',f)
        elif o=='e^x':
            e=exp(a)
            print('e^%d : %.4f'%(a,e))
        elif o=='degrees':
            print('Degree conversion of ',a,' : ',degrees(a))
        elif o=='radians':
            print('Radian conversion of ',a,' : ',radians(a))
        else:
            print('Invalid operation')
    elif n==2:
        a=int(input('Enter the 1st operand :'))
        b=int(input('Enter the 2nd operand :'))
        o=input('Enter the operation to be conducted : ')#Important part2
        if o=='+':
            print('The sum of ',a,' and ',b,' = ',a+b)
        elif o=='-':
            print('The difference of ',a,' and ',b,' = ',a-b)
        elif o=='*':
            print('The product of ',a,' and ',b,' = ',a*b)
        elif o=='/':
            print('The quotient of ',a,' and ',b,' = ',a/b)
        elif o=='%':
            print('The remainder ',a,' and ',b,' = ',a%b)
        else:
            print('Invalid operation')
    
    elif n==3:
        a=int(input('Enter the 1st operand :'))
        b=int(input('Enter the 2nd operand :'))
        c=int(input('Enter the 3rd operand :'))
        p=input('Enter the  type of operation to be conducted (simple/complex): ')#Important part3
        if p=='simple':
            o=input('Enter the operation to be conducted : ')
            if o=='+':
                print('The sum of ',a,' , ',b,' and ',c,' = ',a+b+c)
            elif o=='-':
                print('The difference of ',a,' , ',b,' and ',c,' = ',a-b-c)
            elif o=='*':
                print('The product of ',a,' , ',b,' and ',c,' = ',a*b*c)
            elif o=='/':
                print('The quotient of ',a,' , ',b,' and ',c,' = ',(a/b)/c)
            else:
                print('Invalid operation')
        elif p=='complex':
            o=input('Enter the operation to be conducted : ')
            if o=='+*':
                print(a,'+',b,'*',c,'=',a+b*c)
            elif o=='*+':
                print(a,'*',b,'+',c,'=',a*b+c)
            elif o=='(+)*':
                print('(',a,'+',b,') * ',c,'=',(a+b)*c)
            elif o=='(+)/':
                print('(',a,'+',b,') / ',c,'=',(a+b)/c)
            elif o=='(-)*':
                print('(',a,'-',b,') * ',c,'=',(a-b)*c)
            elif o=='(-)/':
                print('(',a,'-',b,') / ',c,'=',(a-b)/c)
            elif o=='-*':
                print(a,'-',b,'*',c,'=',a-b*c)
            elif o=='*-':
                print(a,'*',b,'-',c,'=',a*b-c)
            elif o=='(*)/':
                print('(',a,'*',b,') / ',c,'=',(a*b)/c)
            elif o=='(/)-':
                print('(',a,'/',b,') - ',c,'=',(a/b)-c)
            elif o=='(/)+':
                print('(',a,'-',b,') + ',c,'=',(a/b)+c)
            elif o=='-(/)':
                print(a,'-(',b,' / ',c,') =',a-(b/c))
            elif o=='+(/)':
                print(a,'+(',b,' / ',c,') =',a+(b/c))
print('Pls leave feedback or suggestions so that I can improve this project')
print('Hopefully you enjoyed using it,Thank you')
def gather_feedback():
    name = input("Enter your name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    print("Enter your feedback below. Press Enter twice to finish:")
    feedback_lines = []
    while True:
        line = input()
        if line == "":
            break
        feedback_lines.append(line)
    
    feedback = "\n".join(feedback_lines).strip()
    
    if not feedback:
        print("Feedback cannot be empty.")
        return

    feedback_dir = "feedback"
    os.makedirs(feedback_dir, exist_ok=True)

    filename = f"{name.replace(' ', '_')}_feedback.txt"
    filepath = os.path.join(feedback_dir, filename)

    try:
        with open(filepath, "a") as file:
            file.write(f"Time: {datetime.now()}\n")
            file.write(f"Name: {name}\n")
            file.write("Feedback:\n")
            file.write(feedback + "\n")
            file.write("-" * 40 + "\n")
        print(f"Feedback saved to {filepath}")
    except Exception as e:
        print(f"An error occurred: {e}")

gather_feedback()
#nothing here ^_^