from pyexpat.errors import messages

from flask import Flask, render_template, request
from morse_code_converter import MorseConverter

flask_app = Flask(__name__)

@flask_app.route('/', methods=['GET', 'POST'])
def index():
    message = ""
    morse_code = ""

    if request.method == 'POST':
        message = request.form['message']
        converter = MorseConverter()
        morse_code = converter.convert(message)
        print(morse_code)

    return render_template('index.html', code= morse_code, message=message)


if __name__ == '__main__':
    flask_app.run(debug=True)



#TODO: Use Flask to display input and output on a webpage
#TODO: Add HTML elements like a gif or image