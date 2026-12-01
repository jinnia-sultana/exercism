def is_triangle(sides):
    a,b,c = sides
    if a>0 and b>0 and c>0:
        if a+b>c and b+c>a and c+a>b:
            return True
        else:
            return False
    else:
        return False

def equilateral(sides):
    a,b,c = sides
    lol= is_triangle(sides)
    if lol==True:
        if a==b==c:
            return True
        else:
            return False

    else:
        return False

def isosceles(sides):
    a,b,c = sides
    lol= is_triangle(sides)
    if lol==True:
        if a==b or b==c or c==a:
            return True
        else:
            return False

    else:
        return False

def scalene(sides):
    a,b,c = sides
    lol= is_triangle(sides)
    if lol==True:
        if a != b and b != c and a != c:
            return True
        else:
            return False

    else:
        return False
