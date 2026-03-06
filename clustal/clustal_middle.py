import os
from typing import TextIO
import regex as re
import API_handler

def is_binary(data : bytes | str) -> bool:
    """
    Test if the given bytes (for strings being false) are in binary
    """
    if isinstance(data, str):
        return False
    return bool(data.translate(None, bytearray({7,8,9,10,12,13,27} | set(range(0x20, 0x100)) - {0x7f})))


def clustal_reader(inputPath : str):

    if is_binary(open(inputPath).read(1024)):
        raise TypeError("Input file is binary, please insert a plain text file")
    
    with open(inputPath, "r") as cl:
        for line in cl:
            #Discarding empty lines
            if line == "":
                continue
            # There are three cases to have take into account line starts with ">", "[0-9]" and "[A-Z]"
            # Corresponding to FASTA, PDB and Uniprot respectively
            line = line.strip()

            if re.match(r"^>", line):
                pass 
                # Directly for clustal
            elif re.match(r"^[0-9]", line):
                print("This is a PDB")
                # Use of API of PDB to obtain the FASTA
            elif re.match(r"^[A-Z]", line):
                print("This is a UniProt")
                # Use fo API of UniProt to obtain the FASTA
            else:
                raise TypeError("Input file does not match with FASTA, Uniprot IDs or PDB IDs")
            
    
    pass

