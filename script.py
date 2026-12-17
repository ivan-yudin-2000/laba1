a=input()
stack=[]
alf={'(':')' , '[':']' , '{':'}'}
def f(a):
    k=0
    for i in a:
        k+=1
        if i in '{[(':
            stack.append(i)
        elif i in ')}]' and not stack:
            print(k)
            return False
            break
        elif i in ')}]' and stack:
            if alf[stack.pop()]==i:
                pass
            else:
                print(k)
                return False
                break
        else:
            pass
    if not stack:
        return True
    else:
        print(k)
        return False


if f(a):
    print('Success')

