from flask import Flask,render_template,request,session
from livereload import Server
import json
from flask_sqlalchemy import SQLAlchemy
with open('configMyProj.json','r') as c:
    pujan=json.load(c)["pujan"]
local_server=True
app=Flask(__name__)
if(local_server):
    app.config['SQLALCHEMY_DATABASE_URI']=pujan['local_uri']
else:
    app.config['SQLALCHEMY_DATABASE_URI']=pujan['prod.uri']
app.config['SQLALCHEMY_DATABASE_URI']='mysql+pymysql://root:@localhost/mydatabase'
db=SQLAlchemy(app)
@app.route("/")
def index():
    return render_template("index.html")
"""
@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/skill")
def skill():
    return render_template("skill.html")
@app.route("/gallary")
def gallary():
    return render_template("gallary.html")
@app.route("/acchivement")
def acchivement():
    return render_template("acchivement.html")
    """

if __name__ == "__main__":
    app.debug = True
    app.config["TEMPLATES_AUTO_RELOAD"] = True
    server = Server(app.wsgi_app)
    server.watch("templates/*.html")
    server.watch("templates/sections/*.html")
    server.watch("static/*.css")
    server.serve(port=5001)