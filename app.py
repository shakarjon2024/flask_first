from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def index():
    habar = "Bosh sahifa - asosiy sahifa"
    return render_template("index.html", habar=habar)


@app.route('/haqida')
def about():
    mess = "Lorem ipsum dolor sit, amet concestetur adipisicing"
    return render_template("index.html", mess=mess)


@app.route('/contact')
def contact():
    return render_template("contact.html")


@app.route('/blog')
def blog():
    return render_template("blog.html")
    
#contact, blog


if __name__ == '__main__':
    app.run(debug=True)
















