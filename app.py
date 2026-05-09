from flask import Flask, render_template  

app = Flask(__name__)

JOBS = [
    {
        'id': 1,
        'title': 'Data Analyst',
        'location': 'Lahore',
        'salary': 'RS. 1,200,000'
    },
    {
        'id': 2,
        'title': 'Data Science Engineer',
        'location': 'Lahore',
        'salary': 'RS. 1,500,000'
    },
    {
        'id': 3,
        'title': 'Backend Developer',
        'location': 'Lahore',
        'salary': 'RS. 1,350,000'
    },
]
@app.route('/')
def hello_world():
    return render_template('home.html', 
                           jobs=JOBS)
if __name__ == "__main__":
    app.run(host='0.0.0.0', debug=True)    