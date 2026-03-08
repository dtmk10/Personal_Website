from flask import Flask, request, render_template, send_file, session
import subprocess
from clustal_middle import input_validation,clustal_executer,is_binary, OutTypes, cleanup_old_files, set_dicts
import regex as re
import uuid
import os
from API_handler import PDB_retrieval, UNIPROT_retrieval

# Creating the app for flask for it to look inside the folder that is located the app.py
app = Flask(__name__, template_folder=".")
app.secret_key = os.environ.get("FLASK_SECRET_KEY")
TEMP_DIR = os.path.join(os.getcwd(), "temp")
if not os.path.exists(TEMP_DIR):
    os.makedirs(TEMP_DIR)

@app.route('/')
def show_form():
    # Considering it is now working on the same folder as the py
    return render_template("index.html")


@app.route("/clustalo", methods = ["GET", "POST"])
def clustal():
    cleanup_old_files(TEMP_DIR)

    if request.method == "POST":
        queryBody = request.form.get("mainInput")
        string = None
        job_id = str(uuid.uuid4())
        inputFile = os.path.join(TEMP_DIR, f"input_{job_id}.txt")

        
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
            inputType = input_validation(string, inputFile)
            print(inputType)

            if inputType != "fasta":
                ids = list()
                with open(inputFile, "r") as fd:
                    for line in fd:
                        ids.append(line.strip("\n"))

                if inputType == "PDB":
                    PDB_retrieval(ids, inputFile)
                elif inputType == "UniProt":
                    UNIPROT_retrieval(ids, inputFile)

            out = request.form.get("outOption")

            session["outType"] = out

            clustal_executer(inputFile, out)
            
        except TypeError:
            return "Error: Collision of filetypes"
        except subprocess.CalledProcessError as e:
            return e.stderr
        except ConnectionError as e:
            return e.strerror
        
        outFile = inputFile + ".out"



        with open(outFile, "r") as fd:
            full_alignment = fd.read()
        
        session["output"] = outFile

        return render_template("clustal_out.html", alignment=full_alignment, alignment_string= set_dicts(outFile, out), out_type = out.capitalize())
    
@app.route("/clustalo/download", methods = ["GET"])
def clustal_out_download():
    file = session.get("output")
    if not file:
        return "Session expired. Please run the alignment again"
    outFormat = session.get("outType")
    extension = OutTypes.get_out_extension(outFormat)

    if os.path.exists(file):
        return send_file(
            file, as_attachment=True, download_name= "clustalo_results." + extension
        )
    
if __name__=='__main__':
    app.run(debug=True)