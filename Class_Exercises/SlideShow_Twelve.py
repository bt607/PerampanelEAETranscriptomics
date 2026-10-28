#SlideShow Twelve

import xml.etree.ElementTree as ET#---------------------------------

# Parse the XML file and get the recipe element
document = ET.parse("recipe.xml")
root = document.getroot()

# What is the root?
print(root.tag)

# Get the (single) title element contained in the recipe element
ele = root.find('title')
print(ele.tag, ele.attrib, ele.text)

# All elements contained in the recipe element
for ele in root:
    print(ele.tag, ele.attrib, ele.text)

# Finds all ingredients contained in the recipe element
for ele in root.findall('ingredient'):
    print(ele.tag, ele.attrib, ele.text)

#Finds all steps contained in the root element-----------------------
# There are none!
for ele in root.findall('step'):
    print("!", ele.tag, ele.attrib, ele.text)

# Gets the instructions element
inst = root.find('instructions')
# Finds all steps contained in the instructions element
for ele in inst.findall('step'):
    print(ele.tag, ele.attrib, ele.text)

# Finds all steps contained at any depth in the recipe element
for ele in root.iter('step'):
    print(ele.tag, ele.attrib, ele.text)

import xml.etree.ElementTree as ET#----------------------------------

# Parse the XML file and get the recipe element
document = ET.parse("recipe.xml")
root = document.getroot()

ele = root.find('title')
print(ele.text)
for ele in root.findall('ingredient'):
    print(ele.attrib['amount'], ele.attrib['unit'], end=" ")
    print(ele.attrib.get('state',''), ele.text)

print("Instructions:")
ele = root.find('instructions')
for i,step in enumerate(ele.findall('step')):
    print(i+1, step.text)

import xml.etree.ElementTree as ET#---------------------------------

# Parse the XML file and get the recipe element
document = ET.parse("recipe.xml")
root = document.getroot()

ele = root.find('title')
title = ele.text
ingredients = []
for ele in root.findall('ingredient'):
    ingredients.append([ele.text, ele.attrib['amount'], ele.attrib['unit']])
    if ele.attrib.get('state'):
        ingredients[-1].append(ele.attrib['state'])

ele = root.find('instructions')
steps = []
for step in ele.findall('step'):
    steps.append(step.text)

print("====", title, "====")

print("Instructions:")
for i,inst in enumerate(steps):
    print(" ", i+1, inst)

print("Ingredients:")
for indg in sorted(ingredients):
    print(" ", " ".join(indg[1:]+indg[:1]))

import xml.etree.ElementTree as ET#------------------------------------

for event,ele in ET.iterparse("recipe.xml"):
    print(event, ele.tag, ele.attrib, ele.text)

for event,ele in ET.iterparse("recipe.xml"):
    if ele.tag == 'step':
        print(ele.text)
        ele.clear()

import xml.etree.ElementTree as ET#----------------------------------
import urllib.request

thefile = urllib.request.urlopen(
                         'http://www.uniprot.org/uniprot/Q9H400.xml')
document = ET.parse(thefile)
root = document.getroot()

print(root.tag, root.attrib, root.text)

for ele in root:
    print(ele.tag,ele.attrib,ele.text)

entry = root.find('entry')
print(entry)

ns = '{http://uniprot.org/uniprot}'
entry = root.find(ns+'entry')
print(entry)
print(entry.tag, entry.attrib, entry.text)