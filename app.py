from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        case_type = request.form['case_type']
        case_number = request.form['case_number']

        # Dummy logic — replace with real lookup
        if case_number == "123/2024" and case_type == "Family":
            result = f"Case found: {case_type} - {case_number}"
        else:
            result = "Case not found."

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
