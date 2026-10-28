#SlideShow Seventeen Part Two

import os.path
from Bio.Blast import NCBIWWW

#NCBI Blast------------------------------------------------
result_handle = NCBIWWW.qblast("blastn", "nr", "8332116")
blast_results = result_handle.read()
print(blast_results)

import os.path#-------------------------------------------
from Bio.Blast import NCBIWWW

if not os.path.exists("blastn-nr-8332116.xml"):
    result_handle = NCBIWWW.qblast("blastn", "nr", "8332116")
    blast_results = result_handle.read()
    result_handle.close()

    save_file = open("blastn-nr-8332116.xml", "w")
    save_file.write(blast_results)
    save_file.close()

#NCBI Blast Parsing-------------------------------
from Bio.Blast import NCBIXML

result_handle = open("blastn-nr-8332116.xml")
for blast_result in NCBIXML.parse(result_handle):
    # E-values go from smallest to largest
    for desc in blast_result.descriptions:
        if desc.e < 1e-5:
            print('****Alignment****')
            print('query:', blast_result.query)
            print('sequence:', desc.title)
            print('e value:', desc.e)
            break