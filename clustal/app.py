from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/clustalo", methods = ["GET", "POST"])
def clustal():
    if request.method == "POST":
        queryBody = request.form.get("mainInput")
        file = request.form.get("fileInput")

        return queryBody
    
if __name__=='__main__':
    app.run()