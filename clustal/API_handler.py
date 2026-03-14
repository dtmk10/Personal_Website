import requests
import sys

def UNIPROT_retrieval(uniprot_IDs : list, filename : str) -> str:
    
    IDsjoined = ",".join(uniprot_IDs)

    url = "https://rest.uniprot.org/uniprotkb/accessions"
    params = {
        "accessions": IDsjoined,
        "format": "fasta"
    }

    response : requests.Response = requests.get(url, params)

    if response.status_code == 200:
        combined_fasta = response.text

        with open(filename, "w") as fd:
            fd.write(combined_fasta)

        return combined_fasta
    else:
        raise ConnectionError(f"Error when making the request to UNIPROT, status code: {response.status_code}")
    
def PDB_retrieval(PDB_IDs : list, filename : str) -> str:
    
    IDsjoined = ",".join(PDB_IDs)

    url = f"https://www.rcsb.org/fasta/entry/{IDsjoined}"

    response : requests.Response = requests.get(url)

    if response.status_code == 200:
        combined_fasta = response.text

        with open(filename, "w") as fd:
            fd.write(combined_fasta)

        return combined_fasta
    else:
        raise ConnectionError(f"Error when making the request to PDB, status code: {response.status_code}")