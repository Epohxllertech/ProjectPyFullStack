from flask import Flask
# Create a flask application instance.    
app = Flask(__name__)

# Define a route and a view function. 
@app.route('/')
def hello():
    return 'Hello, World!'

# Run the application if this script is executed directly.
if __name__ == '__main__':  
    app.run(debug=True)   

# * Running on http://127.0.0.1:5000    
