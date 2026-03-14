import urllib.request
import urllib.parse
import sys

def UNIPROT_retrieval(uniprot_IDs: list, filename: str) -> str:
    IDsjoined = ",".join(uniprot_IDs)
    url = "https://rest.uniprot.org/uniprotkb/accessions"
    
    # In pure Python, we encode parameters manually
    params = urllib.parse.urlencode({
        "accessions": IDsjoined,
        "format": "fasta"
    })
    full_url = f"{url}?{params}"
    
    try:
        # urllib.request.urlopen replaces requests.get
        with urllib.request.urlopen(full_url) as response:
            if response.getcode() == 200:
                combined_fasta = response.read().decode('utf-8')
                
                with open(filename, "w") as fd:
                    fd.write(combined_fasta)
                    
                return combined_fasta
            else:
                raise ConnectionError(f"Error when making the request to UNIPROT, status code: {response.getcode()}")
    except Exception as e:
        raise ConnectionError(f"Failed to connect to UNIPROT: {str(e)}")
    
def PDB_retrieval(PDB_IDs: list, filename: str) -> str:
    IDsjoined = ",".join(PDB_IDs)
    url = f"https://www.rcsb.org/fasta/entry/{IDsjoined}"
    
    try:
        with urllib.request.urlopen(url) as response:
            if response.getcode() == 200:
                combined_fasta = response.read().decode('utf-8')
                
                with open(filename, "w") as fd:
                    fd.write(combined_fasta)
                    
                return combined_fasta
            else:
                raise ConnectionError(f"Error when making the request to PDB, status code: {response.getcode()}")
    except Exception as e:
        raise ConnectionError(f"Failed to connect to PDB: {str(e)}")