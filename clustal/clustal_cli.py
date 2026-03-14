import sys
import json
from clustal_middle import input_validation,clustal_executer, set_dicts
from API_handler import PDB_retrieval, UNIPROT_retrieval

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(json.dumps({"status": "error", "message": "Missing arguments"}))
        sys.exit(1)
    
    input_file_path = sys.argv[1]
    output_format = sys.argv[2]

    try:
        # Reading the raw input provided

        with open(input_file_path, "r") as fd:
            string = fd.read()
        
        if not string.strip():
            raise ValueError("No input provided")
        
        # Recycling Flask logic
        inputType = input_validation(string, input_file_path)

        if inputType != "fasta":
            ids = list()
            with open(input_file_path, "r") as fd:
                for line in fd:
                    if line.strip():
                        ids.append(line.strip())

            if inputType == "PDB":
                PDB_retrieval(ids, input_file_path)
            elif inputType == "UniProt":
                UNIPROT_retrieval(ids, input_file_path)

        clustal_executer(input_file_path, output_format)
        outFile = input_file_path + ".out"

        with open(outFile, "r") as fd:
            full_alignment = fd.read()

        alignment_string = set_dicts(outFile, output_format)
    
        print(json.dumps({
            "status": "success",
            "alignment": full_alignment,
            "alignment_string": alignment_string,
            "outFile": outFile, 
            "outType": output_format
        }))

    except Exception as e:
        print(json.dumps({
            "status": "error",
            "message": str(e)
        }))
        sys.exit(1)