from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


if __name__ == "__main__":
    # Local development only (never runs on Vercel)
    from livereload import Server

    app.debug = True
    app.config["TEMPLATES_AUTO_RELOAD"] = True
    server = Server(app.wsgi_app)
    server.watch("templates/*.html")
    server.watch("templates/sections/*.html")
    server.watch("static/*.css")
    server.serve(port=5000)