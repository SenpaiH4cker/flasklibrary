from flask import Flask #bring the library
app = Flask(__name__) #create the app
@app.route("/") #create the URL of the website
def home(): #create the home page
    return "HELLO ! WELCOME TO FLASK !!" #this text will be displayed
if __name__ == '__main__':
    app.run(debug=True)
#run the app... the link of the website