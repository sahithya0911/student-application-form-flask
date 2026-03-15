from flask import Flask, render_template, request
import sqlite3

app =Flask(__name__)

def init_db():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age TEXT,
            dob TEXT,
            gender TEXT,
            caste TEXT,
            email TEXT,
            phone TEXT,
            address TEXT,
            father_name TEXT,
            father_no TEXT,
            mother_name TEXT,
            mother_no TEXT
        )
    """)
    print("Database and table created successfully")
@app.route('/')
@app.route('/home')
def homepage():

        
    
        return render_template ('app.html')
@app.route("/confirm",methods=['POST','GET'])
def register():
        if request.method=="POST":
                n=request.form.get('NAME')
                a=request.form.get('AGE')
                D=request.form.get('DOB')
                G=request.form.get('GENDER')
                b=request.form.get('MALE')
                B=request.form.get('FEMALE')
                o=request.form.get('OTHERS')
                C=request.form.get('CASTE')
                e=request.form.get('EMAILID')
                h=request.form.get('PHONENUMBER')
                ad=request.form.get('ADDRESS')
                FAT=request.form.get('FATHERSNAME')
                OC=request.form.get('FATHERSNO')
                MAT=request.form.get('MOTHERSNAME')
                MC=request.form.get('MOTHERSNO')
                
                c=request.form.get('CHECK')

                conn = sqlite3.connect("students.db")
                cursor = conn.cursor()

                cursor.execute("""INSERT INTO students (
                name, age, dob, gender, caste, email,
                phone, address, father_name, father_no,
                mother_name, mother_no
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (n, a, D, G, C, e, h, ad, FAT, OC, MAT, MC))

        conn.commit()
        conn.close()
        #init_db()

        return render_template('app2.html',NAME=n,AGE=a,DOB=D,GENDER=G,CASTE=C,EMAILID=e,PHONENUMBER=h,CHECK=c,ADDRESS=ad,FATHERSNAME=FAT,FATHERSNO=OC,MOTHERSNAME=MAT,MOTHERSNO=MC)
       # return render_template('app.html')


   
if __name__ == '__main__':
        init_db()
        app.run(debug= True)