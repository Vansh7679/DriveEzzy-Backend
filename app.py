from flask import Flask, request, jsonify

app = Flask(__name__)

users = []   

@app.route("/")
def home():
    return "DriveEzzy Backend Running Successfully 🚕"

@app.route("/register", methods=["POST"])
def register():
    data = request.json
    users.append(data)
    return jsonify({"message": "User Registered Successfully"})

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    
    for u in users:
        if u["email"] == data["email"] and u["password"] == data["password"]:
            return {"message": "Login Success"}
    
    return {"message": "Invalid Credentials"}

    

if __name__ == "__main__":
    app.run(debug=True)
