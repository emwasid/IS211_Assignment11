from flask import Flask, render_template, request, redirect

app = Flask(__name__)

todo_list = []

#todo_list = [
    #{'task': 'Pick up a kicker off waivers', 'email': 'mohammed.wasid64@login.cuny.edu', 'priority': 'Medium'},
    #{'task': 'Set my lineup before Thursday night', 'email': 'mohammed.wasid64@login.cuny.edu', 'priority': 'High'}
#]



@app.route('/submit', methods=['POST'])
def submit():
    task = request.form['task']
    email = request.form['email']
    priority = request.form['priority']

    if '@' not in email or ' '  in email:
        return redirect('/')
    parts = email.split('@')
    if parts[0] == ''  or '.' not in parts[1]:
        return redirect('/')

    if priority not in ['Low', 'Medium', 'High']:
        return redirect('/')

    todo_list.append({'task': task, 'email': email, 'priority': priority})
    #print(todo_list)
    return redirect('/')


@app.route('/clear', methods=['POST'])
def clear():
    todo_list.clear()
    return redirect('/')

@app.route('/')
def show_list():
    task_count = len(todo_list)
    return render_template("index.html", todo_list=todo_list, task_count=task_count)

@app.route('/delete', methods=['POST'])
def delete():
    index= int(request.form['index'])
    todo_list.pop(index)
    return redirect('/')

if __name__ == "__main__":
    app.run()