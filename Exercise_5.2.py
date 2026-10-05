#Exercise 5.2

import xml.etree.ElementTree as ET

#for event, ele in ET.iterparse("12_Data1.mzXML"):
    #print(event, ele.tag, ele.attrib, ele.text)

ns = "{http://sashimi.sourceforge.net/schema_revision/mzXML_2.0}"

#Functions to count MS spectra, MS/MS spectra, and m/z values (respectively)-----------------------------
def count_spectra_1(filename):
    msLevel_1 = 0
    for event, ele in ET.iterparse(filename):
        if ele.tag == ns + "scan":
            if ele.attrib["msLevel"] == "1":
                msLevel_1 += 1
            ele.clear()
    return msLevel_1

def count_spectra_2(filename):
    msLevel_2 = 0
    for event, ele in ET.iterparse(filename):
        if ele.tag == ns + "scan":
            if ele.attrib["msLevel"] == "2":
                msLevel_2 += 1
            ele.clear()
    return  msLevel_2

def count_spectra_values(filename):
    mz_count = 0
    for event, ele in ET.iterparse(filename):
        if ele.tag == ns + "precursorMz":
            mz = float(ele.text)
            if mz >= 750 and mz<= 1000:
                mz_count += 1
            ele.clear()
    return mz_count

#Output results--------------------------------------------------------------------------
print("MS spectra:", count_spectra_1("12_Data1.mzXML"))
print("MS/MS spectra:", count_spectra_2("12_Data1.mzXML"))
print("MS/MS Spectra Count (values between 750 and 1000 Da):", count_spectra_values("12_Data1.mzXML"))