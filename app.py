from flask import Flask, render_template, request
from model import predict_price

app = Flask(__name__)

@app.route("/", methods=['GET', 'POST'])
def index():
    
    return render_template('index.html', sex = 'Male', smoker = 'No', region = 'Northeast', age = '30', bmi = '25.0', children = '0')

@app.route("/iApredict", methods=['POST'])
def iApredict():
    
    sex = str(request.form['sex']).strip()
    smoker = str(request.form['smoker']).strip()
    region = str(request.form['region']).strip()
    age = float(str(request.form['age']).strip())
    bmi = float(str(request.form['bmi']).strip())
    children = float(str(request.form['children']).strip())
    
    print(sex)
    print(smoker)
    print(region)
    print(age)
    print(bmi)
    print(children)

    prediction_result = predict_price( sex= (0.0 if sex == 'Female' else 1.0), smoker=( 0.0 if smoker == 'No' else 1.0), region_northeast=(1.0 if region == 'Northeast' else 0.0), region_northwest=(1.0 if region == 'Northwest' else 0.0), region_southeast=(1.0 if region == 'Southeast' else 0.0), region_southwest=(1.0 if region == 'Southwest' else 0.0), age=age, bmi=bmi, children=children)

    return render_template('index.html', sex = sex, smoker = smoker, region = region, age = str(int(age)), bmi = str(bmi), children = str(int(children)), prediction_result = round(prediction_result, 2))

if __name__ == '__main__':
    app.run(debug=True)