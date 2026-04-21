from flask import Flask, render_template, request
from flask_mail import Mail, Message

app = Flask(__name__)

# --- Email Configuration ---
app.config['MAIL_SERVER'] = '://gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'lifelinehms8@gmail.com'
app.config['MAIL_PASSWORD'] = 'gdkjdveleooefers' 
app.config['MAIL_DEFAULT_SENDER'] = 'lifelinehms8@gmail.com'

mail = Mail(app)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/appointment')
def appointment_page():
    return render_template('appointment.html')

@app.route('/book_appointment', methods=['POST'])
def book_appointment():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        dept = request.form.get('department')
        date = request.form.get('date')
        user_msg = request.form.get('message')

        subject = f"New Appointment Request: {name}"
        body_content = f"Patient: {name}\nEmail: {email}\nPhone: {phone}\nDept: {dept}\nDate: {date}\nMessage: {user_msg}"

        msg = Message(subject=subject, recipients=['lifelinehms8@gmail.com'], body=body_content)

        try:
            mail.send(msg)
            return "<h1>Success! Appointment details sent to lifelinehms8@gmail.com.</h1>"
        except Exception as e:
            return f"<h1>Error: {str(e)}</h1>"

if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, render_template, request
app = Flask(__name__)

@app.route('/')
def home():
    return "Home Page"

@app.route('/billing')
def billing():
    return render_template('billing.html')

@app.route('/add_bill', methods=['POST'])
def add_bill():
    patient_id = request.form['patient_id']
    doctor_fee = int(request.form['doctor_fee'])
    medicine = int(request.form['medicine'])
    test = int(request.form['test'])

    total = doctor_fee + medicine + test

    cursor.execute(
        "INSERT INTO billing (patient_id, total) VALUES (%s,%s)",
        (patient_id, total)
    )
    db.commit()

    return "Bill Added Successfully"

app.run(debug=True)
