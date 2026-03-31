from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tasks = []

@app.route('/')
def index():
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    if task:
        tasks.append(task)
    return redirect('/')

@app.route('/delete/<int:index>')
def delete(index):
    if index < len(tasks):
        tasks.pop(index)
    return redirect('/')

@app.route('/update/<int:index>', methods=['POST'])
def update(index):
    new_task = request.form.get('updated_task')
    if index < len(tasks):
        tasks[index] = new_task
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)