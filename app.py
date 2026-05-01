from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from bson.objectid import ObjectId

# 1️⃣ Create Flask app
app = Flask(__name__)

# 2️⃣ Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["employeeDB"]          # Database name
collection = db["employees"]       # Collection name

# 3️⃣ Homepage - show all employees
@app.route("/")
def index():
    employees = collection.find()
    return render_template("index.html", employees=employees)

# 4️⃣ Add employee
@app.route("/add", methods=["POST"])
def add_employee():
    collection.insert_one({
        "name": request.form["name"],
        "position": request.form["position"],
        "salary": request.form["salary"]
    })
    return redirect("/")

# 5️⃣ Edit employee
@app.route("/edit/<id>", methods=["GET","POST"])
def edit_employee(id):
    if request.method == "POST":
        collection.update_one(
            {"_id": ObjectId(id)},
            {"$set": {
                "name": request.form["name"],
                "position": request.form["position"],
                "salary": request.form["salary"]
            }}
        )
        return redirect("/")
    employee = collection.find_one({"_id": ObjectId(id)})
    return render_template("edit.html", employee=employee)

# 6️⃣ Delete employee
@app.route("/delete/<id>")
def delete_employee(id):
    collection.delete_one({"_id": ObjectId(id)})
    return redirect("/")

# 7️⃣ Run the app
if __name__ == "__main__":
    app.run(debug=True)
