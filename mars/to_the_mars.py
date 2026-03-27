from flask import Flask
from flask import render_template, request, redirect, url_for, json
from random import randint
from werkzeug.utils import secure_filename
import os


app = Flask(__name__)


UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}


@app.route('/')

def greet():
    return render_template('base.html', title='опаньки😁')
@app.route('/index')
def mission_motto():
    return render_template('base.html', title='я')


@app.route('/promotion')
def mission_promo():
    promotion_lines = [
        'Человечество вырастает из детства.',
        'Человечеству мала одна планета.',
        'Мы сделаем обитаемыми безжизненные пока планеты.',
        'И начнем с Марса!',
        'Присоединяйся!'
    ]

    return '<br>'.join(promotion_lines)


@app.route('/image_mars')
def mission_image():
    with open('templates/image_mars.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/promotion_image')
def promotion_image():
    with open('promotion_image.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/astronaut_selection')
def astronaut_selection():
    with open('astronaut_selection.html', 'r', encoding='UTF-8') as f:
        return f.read()

@app.route('/distribution')
def distribution():
    return render_template('distribution.html', title='распределение', astronauts=[1, 2, 3, 4, 5, 6, 7, 8, 9])

@app.route('/table')
def table():
    gender = request.args.get('gender')
    age = request.args.get('age', type=int)

    if gender == 'male':
        color = 'blue' if age >= 21 else 'lightblue'
    elif gender == 'female':
        color = 'red' if age >= 21 else 'pink'
    else:
        color = 'gray'

    if age < 21:
        image = 'child_martian.png'
    else:
        image = 'adult_martian.png'

    return render_template('table.html', color=color, image=image)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/gallery', methods=['GET', 'POST'])
def gallery():
    if request.method == 'POST':
        file = request.files.get('file')
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
        return redirect(url_for('gallery'))

    images = os.listdir(app.config['UPLOAD_FOLDER'])

    return render_template('gallery.html', images=images)

@app.route('/member')
def show_members():
    try:
        with open('templates/members.json', 'r', encoding='utf-8') as f:
            members = json.load(f)
            index = randint(0, len(members["members"]) - 1)
            member = members["members"][index]
    except FileNotFoundError:
        member = {
            'name': 'Неизвестный астронавт',
            'role': ['Недоступно', 'Файл members.json не найден'],
        }
    return render_template('members.html', member=member)
        
    

if __name__ == '__main__':
    app.run(port=8080, host='127.0.0.1', debug=True)
