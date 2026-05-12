from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/tel", methods=["GET", "POST"])
def register():
    res = []

    if request.method == "POST":
        foydalanuvchi_nomi = request.form["foydalanuvchi_nomi"]
        telefon = request.form["telefon"]
        yosh = request.form["yosh"]

        if (
            len(foydalanuvchi_nomi) > 4
            and "+" in telefon
            and len(telefon) >= 11
            and yosh.isdigit()
            and 18 <= int(yosh) <= 99
        ):
            res = [foydalanuvchi_nomi, telefon, yosh]
        else:
            res = ["Ma'lumotlar noto'g'ri kiritildi"]

    return render_template("telefon.html", res=res)





if __name__ == "__main__":
    app.run(debug=True)

