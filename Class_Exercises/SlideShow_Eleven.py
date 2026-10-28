#SlideShow Eleven

import sys#---------------------------------------------------

if len(sys.argv) < 2:
    print("There is a problem!", file=sys.stderr)
    sys.exit(1)

filename = sys.argv[1]

print(sys.argv[0])

more_data = open(filename,'r').read()

print(more_data, file=sys.stdout)

# Import important modules------------------------------------
import os
import os.path
import sys

# Check for command-line argument
if len(sys.argv) < 2:
    print("There is a problem!", file=sys.stderr)
    sys.exit(1)

# Get the filename
filename = sys.argv[1]

# Get the current working directory
cwd = os.getcwd()
print(cwd)

# Turn a filename into a full path
abspath = os.path.abspath(filename)
print(abspath)

# make the home directory path--------------------------------
homedir = '/home/student'
print(homedir)

# Check if the file is there
if os.path.exists(filename):
    print(filename,"is there")
else:
    print(filename,"does not exist")

# Check if the file is in the current working directory
new_filename = os.path.join(cwd,filename)
if os.path.exists(new_filename):
    print(new_filename,"is there")
else:
    print(new_filename, "does not exist")

# Check if the file is in home directory
new_filename = os.path.join(homedir,filename)
if os.path.exists(new_filename):
    print(new_filename,"is there")
else:
    print(new_filename, "does not exist")

import zipfile#--------------------------------------------------
import sys

zipfilename = sys.argv[2]

zf = zipfile.ZipFile(zipfilename)

for filename in zf.namelist():
    if filename.startswith("A2"):
        print(filename)
print()

ncoref = zipfile.Path(zf, 'M3.txt').open()
for line in ncoref:
    print(line.rstrip())
print()

thedata = zf.read('M3.txt')
print(thedata.decode())

import gzip#-------------------------------------------------
zf = gzip.open('sprot_chunk.dat.gz','rt')

for i,line in enumerate(zf):
    print(line.rstrip())
    if i > 10:
        break
zf.close()

import math#------------------------------------------------
print(math.floor(2.5))
print(math.ceil(2.5))

import random
print(random.random())
print(random.randint(0,10)) #inclusive of 0 and 10!

import io#--------------------------------------------------
import urllib.request

url = 'https://edwardslab.bmcb.georgetown.edu/' + \
      'teaching/binf5240/2025/data/standard.code'
print("The URL:",url)
handle = urllib.request.urlopen(url)

for line in io.TextIOWrapper(handle):
    print(line.rstrip())
handle.close()

filename = 'standard.code'
print("The File:",filename)
handle = open(filename)

for line in handle:
    print(line.rstrip())
handle.close()

import csv#----------------------------------------------------
f = open('data.csv')
rows = csv.reader(f) # No headers
# Iterate through the rows
for r in rows:
   # access r as a list of values
   print(r[0],r[1],r[2])
f.close()

import csv#--------------------------------------------------
f = open('data2.txt')
# Headers, and tab-separated-values
rows = csv.DictReader(f,dialect='excel-tab')
# Iterate through the rows
for r in rows:
    # access r as a dictionary - headers are keys
    print(r['TUMOUR'],r['R00884'])
f.close()