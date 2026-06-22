from flask import Flask,render_template,request
from PyPDF2 import PdfReader
from skills import ROLE_SKILLS
from roadmap import ROADMAP

from database import init_db
import sqlite3


app=Flask(__name__)

init_db()

def extract_text(pdf):
    reader=PdfReader(pdf)
    text=" "

    for page in reader.pages:
        text+=page.extract_text() + " "

    return text.lower()



@app.route('/')
def home():
    return render_template("index.html")

@app.route('/analyze',methods=['POST'])
def analyze():

    role=request.form['role']
    resume=request.files['resume']

    text=extract_text(resume)

    required=ROLE_SKILLS[role]

    present=[]
    missing=[]


    for skill in required:
        if skill.lower() in text:
            present.append(skill)
        else:
            missing.append(skill)

    score=int((len(present)/len(required))*100)
    print("present:",present)
    print("missing:",missing)
    print("text extractedc:",text[:500])
    


    conn=sqlite3.connect('skillgap.db')
    conn.execute(
        "INSERT INTO analyze(role,score) VALUES(?,?)",(role,score)
    )

    conn.commit()
    conn.close()


    


    roadmap=ROADMAP[role]
   

    return render_template("result.html",
        role=role,
        score=score,
        present=present,
        missing=missing,
        roadmap=roadmap
    )

@app.route('/history')
def history():
        conn=sqlite3.connect('skillgap.db')
        data=conn.execute("SELECT * FROM analyze").fetchall()

        conn.close()
       
        return render_template("history.html",data=data)


print(app.url_map)
if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)

