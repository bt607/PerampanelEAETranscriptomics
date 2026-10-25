#Exercise 7.2

#import os.path --> SKIPPED
from Bio import Entrez
#from Bio.Blast import NCBIWWW --> SKIPPED
from Bio.Blast import NCBIXML

#Email Address for NCBI------------------------------------
Entrez.email = 'bt607@georgetown.edu'

#Search NCBI for Human LIME1 Refseq proteins [SKIP]---------
#handle = Entrez.esearch(
    #db="protein",
    #term="Homo sapiens [Organism] AND LIME1 [Gene Name] AND REFSEQ")

#Read *PROVIDED* ESearch results----------------------------
handle = open("search_results_LIME1.xml", "rb")
result = Entrez.read(handle)
handle.close()

print(result["Count"])
print(result["IdList"])

#Join protein IDs into a string-----------------------------
idlist = '\n'.join(result["IdList"])

#Run BLAST and save results [SKIP]--------------------------
#if not os.path.exists("blast_result_LIME1.xml"):
    #result_handle = NCBIWWW.qblast(
        #"blastp",
        #"refseq_protein",
        #idlist,
        #entrez_query="Mus musculus [Organism]",
        #expect=1e-3)
    #blast_results=result_handle.read()
    #result_handle.close()

    #save_file = open("blast_result_LIME1.xml", "w")
    #save_file.write(blast_results)
    #save_file.close()

#Read BLAST results from *PROVIDED* file----------------------
result_handle = open("blast_results_LIME1.xml")
for blast_result in NCBIXML.parse(result_handle):
    # E-values go from smallest to largest
    for desc in blast_result.descriptions:
        if desc.e <= 1e-5:
            print('****Alignment****')
            print('query:', blast_result.query)
            print('sequence:', desc.title)
            print('e value:', desc.e)
            break
result_handle.close()