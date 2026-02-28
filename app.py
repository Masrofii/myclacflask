from flask import Flask, request, render_template
from calc import do_calc

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ui', methods=['GET'])
def ui():
    return render_template('ui.html')


@app.route('/ui', methods=['POST'])
def ui_post():
    op = request.form.get('op', 'add')
    try:
        int1 = int(request.form['int1'])
        int2 = int(request.form['int2'])
        result = do_calc(op, int1, int2)
        op_sym = {'add': '+', 'sub': '−', 'mul': '×', 'div': '÷'}.get(op, op)
        equation = f"{int1} {op_sym} {int2}"
        error = None
    except Exception as e:
        result = None
        equation = None
        error = str(e)

    return render_template('result.html', result=result, equation=equation, error=error)


@app.route('/<op>/<int:int1>/<int:int2>')
def calculate(op, int1, int2):
    return str(do_calc(op, int1, int2))


import os

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
