torreA=[3,2,1]
torreB=[]
torreC=[]

continuar=True
while continuar:
    print("-------------")
    print(torreA)
    print(torreB)
    print(torreC)
    
    if torreA:
        if not torreC or torreC[-1]>torreA[-1]:
            torreC.append(torreA.pop())
            print("-------------")
            print(torreA)
            print(torreB)
            print(torreC)
    if torreA: 
        if not torreB or torreB[-1]>torreA[-1]:
            torreB.append(torreA.pop())
            print("-------------")
            print(torreA)
            print(torreB)
            print(torreC)
    if torreA and torreA[-1]>torreB[-1] and torreA[-1]>torreC[-1]:
        if torreB[-1]>torreC[-1]:
            torreB.append(torreC.pop())
            print("-------------")
            print(torreA)
            print(torreB)
            print(torreC)
    #if len(torreC)<3:
    #    torreA.append(torreB.pop())
    #    print("-------------")
    #    print(torreA)
    #    print(torreB)
    #    print(torreC)
    input()

print("------------- Final")
print(torreA)
print(torreB)
print(torreC)
