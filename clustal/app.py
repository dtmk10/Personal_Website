from flask import Flask, request, render_template
import os
from clustal.clustal_middle import clustal_reader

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

            if not file or file == "":
                return "Error: Nothing was uploaded"
            
            # Deleting whitespaces and saving it:
            string = file.read().decode("utf-8")

        if string == None:
            return "No argument provided"

        # Idea: in the direct file reading, saving it directly
        path = os.path.join(".", "input.txt")
        with open(path, "w") as f:
            f.write(string)

        return queryBody
    
if __name__=='__main__':
    app.run(debug=True)