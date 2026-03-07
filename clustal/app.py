from flask import Flask, request, render_template
import subprocess
from clustal_middle import input_validation,clustal_executer,is_binary, OutTypes
import regex as re
from API_handler import PDB_retrieval, UNIPROT_retrieval

# Creating the app for flask for it to look inside the folder that is located the app.py
app = Flask(__name__, template_folder=".")

@app.route('/')
def show_form():
    # Considering it is now working on the same folder as the py
    return render_template("index.html")


@app.route("/clustalo", methods = ["GET", "POST"])
def clustal():
    if request.method == "POST":
        queryBody = request.form.get("mainInput")
        string = None
        if queryBody:
            string = queryBody
        # In the case of the entry point not being available, this will start the interpretation of the file
        else:
            file = request.files.get("fileInput")
            
            if not file or file.filename == "":
                return "Error: Nothing was uploaded"
            
            # Deleting whitespaces and saving it:
            string = file.read().decode("utf-8")
            print(repr(string))
    
        if string == None:
            return "No argument provided"
        try:
            inputType = input_validation(string)

            if inputType != "fasta":
                ids = list()
                with open("input.txt", "r") as fd:
                    for line in fd:
                        ids.append(line.strip("\n"))

                if inputType == "PDB":
                    PDB_retrieval(ids)
                elif inputType == "UniProt":
                    UNIPROT_retrieval(ids)

            print(request.form.get("output"))
            clustal_executer("input.txt", request.form.get("outOption"))
            
        except TypeError:
            return "Error: Collision of filetypes"
        except subprocess.CalledProcessError as e:
            return e.stderr
        except ConnectionError as e:
            return e.strerror
        
        with open("input.txt.out", "r") as fd:
            string = fd.read(1024)

        return string
    
if __name__=='__main__':
    app.run(debug=True)