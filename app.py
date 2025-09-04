from flask import Flask, render_template, request, redirect, flash, jsonify, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
import base64
import uuid


import subprocess
import shutil

app = Flask(__name__)

 # Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/python'
 # app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://sednatech:MyNewDBpass%40123@sednatech.mysql.pythonanywhere-services.com/sednatech$biodata_db'
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'your_secret_key'  

 # Initialize DB
db = SQLAlchemy(app)

class Party(db.Model):
    __tablename__ = 'tb_party'

    party_id = db.Column(db.Integer, primary_key=True)
    party = db.Column(db.String(100), nullable=False)
    created_date = db.Column(db.String(100), nullable=False)

class Agreement(db.Model):
    __tablename__ = 'tb_agreement'

     # agreement_no = db.Column(db.Integer, primary_key=True, autoincrement=True)  # 
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)  
    agreement_no = db.Column(db.Integer, nullable=False)  
    agreement_type = db.Column(db.Integer, nullable=False)  
    agreement_content = db.Column(db.String(100), nullable=False)
    party = db.Column(db.String(100), nullable=False)
    party_id = db.Column(db.Integer, db.ForeignKey('tb_party.party_id'), nullable=False)
    party = db.Column(db.String(100), nullable=False)
    file_no = db.Column(db.String(100), nullable=False)
    party_name = db.Column(db.String(100), nullable=False)
    party_type = db.Column(db.String(100), nullable=False)
    date = db.Column(db.String(100), nullable=False)
    time = db.Column(db.String(100), nullable=False)
    photo = db.Column(db.String(500), nullable=True)
    fingerprint = db.Column(db.String(500), nullable=True)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/party', methods=['GET', 'POST'])
def party():
    if request.method == 'POST':
        # Extract form data
        party = request.form['party']
        created_date = request.form['created_date']

        # Save data to database
        new_party = Party(
            party=party,
            created_date=created_date
        )
        db.session.add(new_party)
        db.session.commit()

        flash("Party Successfully Added!", "success")
        return redirect(url_for('party'))  # Redirect back to the form

     # GET request
    current_date = datetime.now().strftime('%Y-%m-%d')
    return render_template('party.html', current_date=current_date)

@app.route('/agreement', methods=['GET', 'POST'])
def agreement():
     # Fetch all customers from the 'tb_party' table
     customers = Party.query.all()

     # Get the last agreement_no and calculate the next one
     last_agreement = db.session.query(Agreement).order_by(Agreement.agreement_no.desc()).first()

     if last_agreement:
         # If there's an existing agreement, increment the last agreement_no
         next_agreement_no = last_agreement.agreement_no + 1
     else:
         # If there are no agreements, start with AG1 (or whatever your convention is)
         next_agreement_no = 1

     if request.method == 'POST':
         # Handle form submission
         agreement_no = request.form['agreement_no']
         agreement_type = request.form['agreement_type']
         agreement_content = request.form['agreement_content']
         party_id = request.form['party_id']
         party = request.form['party']
         party_type = request.form['party_type']
         party_name = request.form['party_name']
         file_no = request.form['file_no']
         date = request.form['date']
         time = request.form['time']
         photo = request.form['photo']
         fingerprint = request.form['fingerprint']

         # Save the new agreement to the database (agreement_no is auto-generated)
         new_agreement = Agreement(
             agreement_no=agreement_no,
             agreement_content=agreement_content,
             agreement_type=agreement_type,
             party_id=party_id,
             party=party,
             party_type=party_type,
             party_name=party_name,
             file_no=file_no,
             date=date,
             time=time,
             photo=photo,
             fingerprint=fingerprint
         )
         db.session.add(new_agreement)
         db.session.commit()

         flash("Agreement added successfully!", "success")
         return redirect(url_for('agreement'))

     # Pass customers and next_agreement_no to the template
     current_date = datetime.now().strftime('%Y-%m-%d')
     current_time = datetime.now().strftime('%H:%M')
     return render_template('agreement.html', customers=customers, next_id=next_agreement_no, current_date=current_date, current_time=current_time)

# @app.route("/save_all_agreements", methods=["POST"])
# def save_all_agreements():
#      try:
#          data = request.get_json()
#          agreements = data.get("agreements", [])

#          for agr in agreements:
#              photo_data = agr.get("photo")

#              photo_filename = None
#              if photo_data and photo_data.startswith("data:image"):
#                  # Base64 se remove karna prefix (ex: data:image/png;base64,...)
#                  header, encoded = photo_data.split(",", 1)
#                  file_ext = header.split("/")[1].split(";")[0]  # e.g. png, jpeg
#                  photo_bytes = base64.b64decode(encoded)

#                  # Unique filename generate
#                  photo_filename = f"{uuid.uuid4().hex}.{file_ext}"
#                  photo_path = os.path.join(app.config["UPLOAD_FOLDER"], photo_filename)

#                  # File save karo
#                  with open(photo_path, "wb") as f:
#                      f.write(photo_bytes)

#             # ✅ FINGERPRINT SAVE
#             fingerprint_filename = None
#             fingerprint_data = agr.get("fingerprint")
#             if fingerprint_data:
#                 if fingerprint_data.startswith("data:image"):  # base64 format
#                     header, encoded = fingerprint_data.split(",", 1)
#                     file_ext = header.split("/")[1].split(";")[0]
#                     fingerprint_bytes = base64.b64decode(encoded)
#                     fingerprint_filename = f"{uuid.uuid4().hex}.{file_ext}"
#                     fingerprint_path = os.path.join(app.config["UPLOAD_FOLDER"], fingerprint_filename)
#                     with open(fingerprint_path, "wb") as f:
#                         f.write(fingerprint_bytes)
#                 else:
#                     # Agar sirf file URL aya (static/uploads/xyz.bmp)
#                     fingerprint_filename = os.path.basename(fingerprint_data)

        

#              new_agreement = Agreement(
#                  agreement_no=agr.get("agreement_no"),
#                  party_id=agr.get("party_id"),
#                  party=agr.get("party"),
#                  file_no=agr.get("file_no"),
#                  party_name=agr.get("party_name"),
#                  party_type=agr.get("party_type"),
#                  date=agr.get("date"),
#                  time=agr.get("time"),
#                  photo=photo_filename,
#                 fingerprint=fingerprint_filename
               
#              )
#              db.session.add(new_agreement)

#          db.session.commit()
#          return jsonify({"status": "success", "message": "All agreements saved!"})

#      except Exception as e:
#          db.session.rollback()
#          return jsonify({"status": "error", "message": str(e)})

@app.route("/save_all_agreements", methods=["POST"])
def save_all_agreements():
    try:
        data = request.get_json()
        agreements = data.get("agreements", [])

        for agr in agreements:
            # ✅ PHOTO SAVE
            photo_filename = None
            photo_data = agr.get("photo")
            if photo_data and photo_data.startswith("data:image"):
                header, encoded = photo_data.split(",", 1)
                file_ext = header.split("/")[1].split(";")[0]
                photo_bytes = base64.b64decode(encoded)
                photo_filename = f"{uuid.uuid4().hex}.{file_ext}"
                photo_path = os.path.join(app.config["UPLOAD_FOLDER"], photo_filename)
                with open(photo_path, "wb") as f:
                    f.write(photo_bytes)

            # ✅ FINGERPRINT SAVE
            fingerprint_filename = None
            fingerprint_data = agr.get("fingerprint")
            if fingerprint_data:
                if fingerprint_data.startswith("data:image"):  # base64 format
                    header, encoded = fingerprint_data.split(",", 1)
                    file_ext = header.split("/")[1].split(";")[0]
                    fingerprint_bytes = base64.b64decode(encoded)
                    fingerprint_filename = f"{uuid.uuid4().hex}.{file_ext}"
                    fingerprint_path = os.path.join(app.config["UPLOAD_FOLDER"], fingerprint_filename)
                    with open(fingerprint_path, "wb") as f:
                        f.write(fingerprint_bytes)
                else:
                    # Agar sirf file URL aya (static/uploads/xyz.bmp)
                    fingerprint_filename = os.path.basename(fingerprint_data)

            new_agreement = Agreement(
                agreement_no=agr.get("agreement_no"),
                agreement_type=agr.get("agreement_type"),
                agreement_content=agr.get("agreement_content"),
                party_id=agr.get("party_id"),
                party=agr.get("party"),
                file_no=agr.get("file_no"),
                party_name=agr.get("party_name"),
                party_type=agr.get("party_type"),
                date=agr.get("date"),
                time=agr.get("time"),
                photo=photo_filename,
                fingerprint=fingerprint_filename   # ✅ DB me fingerprint bhi save
            )
            db.session.add(new_agreement)

        db.session.commit()
        return jsonify({"status": "success", "message": "All agreements saved!"})

    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)})


# @app.route('/getall_agreement')
# def getall_agreement():
#     all_agreements = Agreement.query.all()
#     return render_template('getallagreement.html', agreements=all_agreements)

@app.route('/getall_agreement')
def getall_agreement():
    all_agreements = Agreement.query.all()

     # unique agreement_no nikalna
    agreement_nos = sorted(set(str(ag.agreement_no) for ag in all_agreements))

    return render_template(
        'getallagreement.html',
        agreements=all_agreements,
        agreement_nos=agreement_nos   # yaha pass kiya
    )

@app.route('/edit_agreement/<int:id>', methods=['GET', 'POST'])
def edit_agreement(id):
     agreement = Agreement.query.get_or_404(id)

     if request.method == 'POST':
         agreement.party = request.form['party']
         agreement.party_type = request.form['party_type']
         agreement.party_name = request.form['party_name']
         agreement.file_no = request.form['file_no']
         agreement.date = request.form['date']
         agreement.time = request.form['time']
         # photo update ka logic bhi yaha daal sakte ho

         db.session.commit()
         flash("Agreement updated successfully!", "success")
         return redirect(url_for('getall_agreement'))

     return render_template('edit_agreement.html', agreement=agreement)


@app.route('/delete_agreement/<int:id>', methods=['GET'])
def delete_agreement(id):
     agreement = Agreement.query.get_or_404(id)
     db.session.delete(agreement)
     db.session.commit()
     flash("Agreement deleted successfully!", "success")
     return redirect(url_for('getall_agreement'))

@app.route("/agreementno")
def agreementno_list():
     agreements = Agreement.query.all()

     # ✅ unique agreement_no nikal lo
     agreement_nos = sorted(set([str(ag.agreement_no) for ag in agreements]))

     return render_template(
         "getallagreement.html",
         agreements=agreements,
         agreement_nos=agreement_nos
     )



import os
from flask import jsonify, url_for
import shutil

# FingerData folder jaha scanner save karta hai
FINGERPRINT_FOLDER = r"C:\MFS100Test\FingerData"

@app.route("/fingerprint/latest")
def fingerprint_latest():
    try:
        # ✅ Latest BMP file find karo
        files = [f for f in os.listdir(FINGERPRINT_FOLDER) if f.lower().endswith(".bmp")]
        if not files:
            return jsonify({"error": "No fingerprint file found"})

        latest_file = max(
            [os.path.join(FINGERPRINT_FOLDER, f) for f in files],
            key=os.path.getctime
        )

        # ✅ Copy to static/uploads
        filename = os.path.basename(latest_file)
        save_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        if not os.path.exists(save_path):
            shutil.copy(latest_file, save_path)

        return jsonify({"file_url": url_for("static", filename="uploads/" + filename)})

    except Exception as e:
        return jsonify({"error": str(e)})


# ⬇️ Yaha add karo
import subprocess
import os

@app.route("/run_scanner")
def run_scanner():
    try:
        exe_path = r"C:\MFS100Test\MANTRA.MFS100.Test.exe"
        exe_dir = os.path.dirname(exe_path)

        subprocess.run([exe_path], cwd=exe_dir, check=True)

        return "✅ Scanner executed successfully!"
    except Exception as e:
        return f"❌ Error: {str(e)}"


if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    with app.app_context():
        db.create_all()  # Creates tables if they don't exist

    app.run(debug=True)   # <-- ye add karo



