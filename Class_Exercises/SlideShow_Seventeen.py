#SlideShow Seventeen

from Bio import Entrez, SeqIO
Entrez.email = 'bt607@georgetown.edu'

handle = Entrez.einfo()
result = Entrez.read(handle)
print(result["DbList"])

handle = Entrez.einfo(db='pubmed')
result = Entrez.read(handle)

print(result["DbInfo"][0]["Description"])
print(result["DbInfo"][0]["Count"])
print(result["DbInfo"][0].keys())

#ESearch----------------------------------------------------
from Bio import Entrez, SeqIO
Entrez.email = 'bt607@georgetown.edu'

handle = Entrez.esearch(db="pubmed", term="BRCA1")
result = Entrez.read(handle)
print(result["Count"])
print(result["IdList"])

handle = Entrez.esearch(db="nucleotide",
         term="Cypripedioideae[Orgn] AND matK[Gene]")
result = Entrez.read(handle)
print(result["Count"])
print(result["IdList"])

#EFetch----------------------------------------------------
from Bio import Entrez, SeqIO
Entrez.email = 'netid@georgetown.edu'

handle = Entrez.efetch(db="nucleotide",
                       id="186972394,187372713",
                       rettype="gb")
print(handle.read())

handle = Entrez.esearch(db="nucleotide",
         term="Cypripedioideae[Orgn] AND matK[Gene]")
result = Entrez.read(handle)
idlist = ','.join(result["IdList"])
handle = Entrez.efetch(db="nucleotide",
                       id=idlist,
                       rettype="gb")
for r in SeqIO.parse(handle, "genbank"):
    print(r.id, r.description)

#ESearch and EFetch using ESearch History--------------------
from Bio import Entrez, SeqIO
Entrez.email = 'netid@georgetown.edu'

#Searching the Database: You choose the database and specific terms
handle = Entrez.esearch(db="nucleotide", term="Cypripedioideae[Orgn]",
                        usehistory="y")
#Reads response returned by NCBI and converts into Python data structures (gives back IDs)
result = Entrez.read(handle)
#Closes the response handle
handle.close()
#Stores total number of matching nucleotide records
count          = int(result["Count"])
#Tells NCBI which temp search session contains results
session_cookie = result["WebEnv"]
#Stores QueryKey, which identifies particular search results within sesson
query_key      = result["QueryKey"]

print(count, session_cookie, query_key)

# Get the results in chunks of 100
chunk_size = 100
for chunk_start in range(0,count,chunk_size) :
#Entrez.efetch() retrieves actual nucleotide records found by earlier search
    handle = Entrez.efetch(db="nucleotide", rettype="gb",
                           retstart=chunk_start, retmax=chunk_size,
                           webenv=session_cookie, query_key=query_key)
#SeqIO.parse(handle, "genbank") reads downloaded GenBank records one at a time
    for r in SeqIO.parse(handle,"genbank"):
        print(r.id, r.description)
    handle.close()