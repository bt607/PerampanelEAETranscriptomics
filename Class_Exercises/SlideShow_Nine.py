#SlideShow Nine

# Simple dictionary-------------------------------------------
d = {'a': 1, 'b': 2, 'acdef': 3}
print(d)

# Access value using its key
print(d['a'])

# Change value associated with a key
d['acdef'] = 5
print(d)
# Remove key and value
d.pop('acdef')
print(d)

# Add value by assigning to a dictionary key
d['newkey'] = 10
print(d)

# Initialize--------------------------------------------------
d = {'a': 1, 'b': 2, 'acdef': 5, 'newkey': 10}

# keys from d
print(d.keys())

# values from d
print(d.values())

# key-value pairs from d
print(d.items())

# Iterate through the keys of d
for k in d.keys():
    print(k)
print()

# Iterate through the key-value pairs of d
for k,v in d.items():
    print(k,"=",v)
print()

# Initialize-------------------------------------------------
d = {}

# Add some values, integer keys!
d[0] = 1
d[1] = 2
d[10] = 1000

# See how the dictionary looks
print(d)

# Test whether a key is in the dictionary
print("Is key 15 in d?",(15 in d))

# Access value with key 15 - error!
print("Value for key 15:",d[15])

# Make an empty set-----------------------------------------
s = set()
print(s)

# Add an element, and then a list of elements
s.add('a')
s.update(['b','c','d'])
print(s)

# Test for membership
print("e is in s",('e' in s))
print("e is not in s",('e' not in s))
print("c is in s",('c' in s))