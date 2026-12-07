# INSTALAR UM PROGAMA NO TERMINAL.
# pip install flask

from flask import Flask, render_template

# CRIA UMA VARIAVEL (app) COM AS FUNCIONALIDADES DO FLASK.
app = Flask(__name__)

# FUNÇAO PARA CHAMAR O ARQUIVO PRINCIPAL (index.html)
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

# FUNÇÃO PARA EXECUTAR O ARQUIVO PYTHON (app.py)
if __name__ == '__main__':
    app.run(debug=True)