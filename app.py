from flask import Flask, render_template, request
from entities.palindrome import Palindrome
from entities.money import Money
from entities.animal import Animal

# Inicialización de un constructor
app = Flask(__name__)

# Esta será la ruta index (de la página principal)
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/math')
def math():
    return render_template('math.html')

@app.route('/animals')
def animals():
    return render_template('animals.html', animals = Animal.get_list())

@app.route('/floor')
def floor():
    return render_template('floor.html')

@app.route('/palindrome', methods=['GET', 'POST'])
def palindrome():
    if request.method == 'POST':
        phrase = request.form.get('input_phrase', '')

        p = Palindrome(phrase)
        result = p.is_palindrome()
        return render_template('result.html', resultado = result)
    return render_template('palindrome.html')

@app.route('/money', methods=['GET', 'POST'])
def money():
    if request.method == 'POST':
        mxn = request.form.get('input_mxn', '')

        m = Money(mxn)
        result = f'{m.mxn_to_usd():.2f}'
        return render_template('result-money.html', usd = result)
    return render_template('money.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)