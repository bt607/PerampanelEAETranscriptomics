#SlideShow Three

# There are many useful functions built into Python-------------------------
aString = 'abcdefghijkl'
anInteger = 10
aFloat = 3.456
integerString = '17'
floatString = '1.234'

# Conversion
print("anInteger: before", anInteger, "after", float(anInteger))
print("aFloat: before", aFloat, "after", int(aFloat))
print("integerString: before", integerString, "after", int(integerString))
print("floatString: before", floatString, "after", float(floatString))

# Errors
print("floatString: before", floatString, "after", int(floatString))
print("aString: before", aString, "after", int(aString))
print("aString: before", aString, "after", float(aString))
print("floatString + 1:", floatString + 1)
print("integerString + 1:", integerString + 1)

# Figure out the internal representation
print(type(anInteger), repr(anInteger), anInteger)
print(type(aFloat), repr(aFloat), aFloat)
print(type(integerString), repr(integerString), integerString)
print(type(floatString), repr(floatString), floatString)

# There are many useful functions built into Python----------------------
aString = 'abcdefghijkl'

anInteger = 10
aFloat = 3.456
negativeInteger = -5
negativeFloat = -7.9999

# Math
print("Absolute value:", abs(negativeInteger))
print("Absolute value:", abs(negativeFloat))
print("Min", min(anInteger,aFloat,negativeInteger,negativeFloat))
print("Max", max(anInteger,aFloat,negativeInteger,negativeFloat))

# String length
print(len(aString))

# Complicated expressions!
print("Also known as 1.0:",abs(-3)*(1/float('3.0')))
print("Also known as 5:",int(float('1.23456'))*5)

# String methods are very useful!--------------------------------------
seq = 'gcatgacgttattacgactctgtgtggcgtctgctggg'

# A few important string methods
print("The number of 'a' symbols:",seq.count('a'))
print("The sequence in uppercase:",seq.upper())
print("Does it end with tggg:",seq.endswith('tggg'))
print("Does it start with atg:",seq.startswith('atg'))
print("What position is tggg in:",seq.find('tggg'))
print("After conversion to uppercase?",seq.upper().find('TGGG'))

# Name and describe a small task (no execution!)----------------------
def helloworld():
    print("Hello world")

# Functions may be parameterized by arguments
def hello(to):
    print("Hello",to)

# Functions can return values
def bytwo(x):
    y = 2*x
    return y

# Functions can be parameterized by more than one argument
def rectangle_area(length,height):
    return length*height

# Function execution must occur after its definition
helloworld()
helloworld()
hello("Georgetown")
hello("everyone")
helloworld()

print(bytwo(2), bytwo('abcdef'), bytwo(1.23456))
x = 3
y = 4
z = 5
print(bytwo(x), bytwo(y), bytwo(z))
print(rectangle_area(x,y))