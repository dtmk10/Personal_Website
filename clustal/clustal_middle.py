import os
from typing import TextIO
import regex as re
import API_handler
import subprocess
import time
from Bio import AlignIO

def is_binary(data : bytes | str) -> bool:
    """
    Test if the given bytes (for strings being false) are in binary
    """
    if isinstance(data, str):
        return False
    return bool(data.translate(None, bytearray({7,8,9,10,12,13,27} | set(range(0x20, 0x100)) - {0x7f})))

class OutTypes:
    fasta = "fasta"
    clustal = "clustal"
    msf = "msf"
    phylip = "phylip"
    selex = "selex"
    stockholm = "stockholm"
    vienna = "vienna"

    def get_out_extension(outType : str):
        if outType == "fasta":
            return outType[0:2]
        return outType[0:3]


def input_validation(string : str, filename : str) -> str:
    with open(filename, "w") as fd:
            is_first_line = True
            input_type = None
            listLines = string.splitlines()
            for line in listLines:
                line = line.strip()
                if line == "" and is_first_line:
                    continue
                if is_first_line:
                    is_first_line = False
                    if re.match(r"^>", line):
                        input_type = "fasta"
                        # Directly for clustal
                    elif re.match(r"^[0-9]", line):
                        input_type = "PDB"
                        # Use of API of PDB to obtain the FASTA
                    elif re.match(r"^[A-Z]", line):
                        input_type = "UniProt"
                        # Use fo API of UniProt to obtain the FASTA
                    else:
                        raise TypeError("Input file does not match with FASTA, Uniprot IDs or PDB IDs")
                else:
                    if input_type == "fasta":
                        if not re.match(r"^[>A-Za-z*-]", line):
                            raise TypeError("Error: Format Collision")

                    elif input_type == "PDB":
                        if not re.match(r"^[0-9]", line):
                            raise TypeError("Error: Format Collision")
                            
                    elif input_type == "UniProt":
                        if not re.match(r"^[A-Z]", line):
                            raise TypeError("Error: Format Collision")
                
                
                fd.write(line + "\n")
            return input_type

def clustal_executer(inputPath : str, output_format : OutTypes = OutTypes.fasta): # Can input a class object for the ouput formats
    clustal = [
        "clustalo",
        "-i", inputPath,
        f"--outfmt={output_format}",
        "-o", inputPath + ".out",
        "-t", "Protein",
        "--force" # Temp
    ] # Forced protein
    result = subprocess.run(
        clustal,
        capture_output=True,
        text=True,
        check=True
    )
    
    return result

def cleanup_old_files(directory, max_age_s = 3600):
    hour = time.time()
    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)
        if os.stat(file_path).st_mtime < hour - max_age_s:
            try:
                os.remove(file_path)
            except OSError:
                pass

def set_dicts(outfilename : str, outType : OutTypes[object]):
    alignment = AlignIO.read(outfilename, outType)
    
    return [{"id": r.id, "seq": str(r.seq)} for r in alignment]