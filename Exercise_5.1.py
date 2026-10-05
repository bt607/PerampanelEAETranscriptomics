#Exercise 5.1

import xml.etree.ElementTree as ET
import urllib.request

thefile= urllib.request.urlopen("http://uniprot.org/uniprot/P24941.xml")

document = ET.parse(thefile)
root = document.getroot()

ns = "{http://uniprot.org/uniprot}"
entry = root.find(ns+"entry")

#Determining all Reference Information------------------------------------------------
for ref in entry.findall(ns + "reference"):
    print("Reference", ref.attrib["key"])

    citation = ref.find(ns + "citation")
    scope = ref.find(ns + "scope")

    authorlist = citation.find(ns + "authorList")
    authors = []
    for author in authorlist:
        authors.append(author.attrib["name"])
    print("Authors:", ", ".join(authors))

    title = citation.find(ns + "title")
    if title is not None:
        print("Title:", title.text)

    journal = citation.attrib.get("name")
    if journal:
        print("Journal:", journal)

    year = citation.attrib.get("date")
    if year:
        print("Year:", year)

#Output Remaining Results--------------------------------------------------
    print("Scope:", scope.text)
    print()