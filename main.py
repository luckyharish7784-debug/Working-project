from flask import Flask,request,jsonify
from model import db,User
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/home",methods= ['GET'])
def home():
    return "From Home Page"

@app.route('/protect',methods=['GET'])
def protect():
    return "From Protected Page"

@app.route('/register',methods=['POST'])
def register_view():
    data = request.get_json(silent=True)
    if not data:
        return jsonify(msg="please provide valid data"), 400
    user_obj = User.query.filter_by(username=data['username']).first()    #if we not provide first() it return user_obj only not data
    if user_obj:
        return jsonify(msg=f"User {data['username']} already exists"),400
    new_user = User(username=data['username'],password=data['password'])
    db.session.add(new_user)
    db.session.commit()
    return jsonify(msg="Successfully registered"),201

@app.route('/login',methods=['POST'])
def login_view():
    data = request.get_json(silent=True)
    if not data:
        return jsonify(msg="Provide valid username and password"),400
    obj = User.query.filter_by(username=data['username']).first()
    if not obj:
        return jsonify(msg="User no valid credenitals"),400
    return jsonify(msg="Successfully logged in"),200

if __name__ == "__main__":
    app.run(debug=True)