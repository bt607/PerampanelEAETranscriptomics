#SlideShow Eight

# Simple list of integers----------------------------------------
l = [1,2,3,4,5]
print("List of ints:",l)

# Simple list of mixed types
l = ['a',1,'b',1.5]
print("Mixed list:",l)

# First item of the list
print("First item:",l[0])

# Last item of the list
print("Last item:",l[-1])

# Assign a (new) value to the first item...
l[0] = True
print("New first item:",l)

# Test the value of the last item...
if l[-1] == 'b':
    print("Last item is 'b'!")

# Initialize--------------------------------------------------------
l = [True, 1, 'b', 1.5]
print("List:",l)

# Insert a new value at position 1
l.insert(1,'fdjasklfjal')
print("List:",l)

# Append a new value (to the end)
l.append('100.0')
print("List:",l)

# How many items on the list?
print("Numbers of items:",len(l))

# Remove item by value
l.remove('100.0')
# Remove item by index / last item
l.pop(0)
l.pop()

# Iterate through the list, one at a time...
for item in l:
     print("Item:",item)

# Initialize--------------------------------------------------------
l = [True, 'fdjasklfjal', 1, 'b', 1.5, '100.0']
print("Here is the list:",l)

# Select sub-lists
first_three = l[0:3]
print("List with first three items:",first_three)

last_two = l[-2:]
print("List with last two items:",last_two)

# Assign to sub-lists
l[0:3] = [1,2]
print("First three items replaced with two items:",l)

# Out of range access
print("The tenth item of the list is:",l[10])

# Demonstrating split: string -> list------------------------------
s='a,b,c,d,e'
print(s.split(','))

# Leave argument empty for whitespace split
s = 'The quick brown fox jumped over'
print(s.split())

# One-or-more spaces count as one
s = 'The quick        brown     fox'
print(s.split())

# New-lines and tabs count as whitespace
s = '''The quick
	brown
  fox'''

# Extract all the lines, then words
for line in s.splitlines():
    for word in line.split():
        print(word)

# Convert a string to a list
print(list('abcdef'))

# Initialize------------------------------------------------------
s='a,b,c,d,e'

# String to list
l = s.split(',')
print(l)

# Join with "."
print('.'.join(l))

# Join with a space
print(' '.join(l))

# Join with nothing!
print(''.join(l))

# Initialize and print-------------------------------------------
s = 'a b c d e'
l = s.split()
print(l)

# Simple and compact
print('Directly:')
for c in l:
    print(c)
print()

# Ugh! Don't do this!
print('By index:')
for i in range(0,len(l)):
    print(l[i])
print()

# Sometimes this is most clear
print('No list variable!')
for c in s.split():
    print(c)
print()

# Initialize----------------------------------------------------
s = 'The quick brown fox jumped over'
l = s.split()

# Let's print out the phrase:
for word in l:
    print(word)
print()

# Words sorted!
for word in sorted(l):
    print(word)
print()

# Words reversed!
for word in reversed(l):
    print(word)
print()