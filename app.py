from flask import Flask, render_template, request, redirect
from file_handler import load_students, save_students

app = Flask(__name__)


@app.route("/")
def home():

    students = load_students()

    return render_template(
        "index.html",
        students=students
    )



# ADD STUDENT
@app.route("/add", methods=["POST"])
def add_student():

    students = load_students()

    student = {

        "id": request.form["id"],
        "name": request.form["name"],
        "age": request.form["age"],
        "course": request.form["course"],
        "marks": request.form["marks"]

    }


    students.append(student)

    save_students(students)

    return redirect("/")





# SEARCH
@app.route("/search")
def search():

    keyword = request.args.get("keyword")


    students = load_students()


    result = []


    for s in students:

        if keyword.lower() in str(s["id"]).lower() or keyword.lower() in s["name"].lower():

            result.append(s)



    return render_template(
        "index.html",
        students=result
    )






# DELETE
@app.route("/delete/<string:id>")
def delete_student(id):


    students = load_students()


    new_students = []


    for s in students:

        if str(s["id"]) != str(id):

            new_students.append(s)



    save_students(new_students)


    return redirect("/")






# UPDATE
@app.route("/update/<string:id>", methods=["POST"])
def update_student(id):


    students = load_students()


    for s in students:


        if str(s["id"]) == str(id):


            s["name"] = request.form["name"]

            s["age"] = request.form["age"]

            s["course"] = request.form["course"]

            s["marks"] = request.form["marks"]



    save_students(students)


    return redirect("/")





# EXIT
@app.route("/exit")
def exit():

    return """
    <h1 style='text-align:center;color:red'>
    Application Closed
    </h1>
    """




if __name__ == "__main__":

    app.run(debug=True)