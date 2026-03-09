import os
from flask import Flask, render_template

base_dir = os.path.abspath(os.path.dirname(__file__))
template_dir = os.path.join(base_dir, 'templates')
static_dir = os.path.join(base_dir, 'static')

app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)

@app.route('/')
def home():
    """Home page describing the project and Tableau Integration."""
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    """Dashboard page showing KPIs, Interactive visual embeddings."""
    return render_template('dashboard.html')

@app.route('/storyboard')
def storyboard():
    """Storyboard page showing sequence of events."""
    return render_template('storyboard.html')

@app.route('/performance')
def performance():
    """Performance testing concepts and data loading."""
    return render_template('performance.html')

if __name__ == '__main__':
    print("Starting Patna Realty Insights — Multi-Page Flask server...")
    print("Access the web app at: http://127.0.0.1:5001/")
    app.run(debug=True, port=5001)
