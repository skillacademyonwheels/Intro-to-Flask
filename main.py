from flask import Flask,request,render_template
from datetime import datetime

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def home():
    return render_template("index.html")

@app.route("/calculate", methods=["GET","POST"])
def calculate_age():
    try:
        birth_year = int(request.form.get("birth_year"))
        current_year = datetime.now().year

        if birth_year > current_year or birth_year < 1900:
            return render_template("index.html", error = "Please Enter a Valid Year")
        age= current_year - birth_year

        return render_template("index.html",age=age)
    except ValueError:
        return render_template("index.html", error = "Please Enter a valid Number")
if __name__ == "__main__":
 app.run(debug=True)