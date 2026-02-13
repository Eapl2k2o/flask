from flask import Flask ,render_template,request,flash,redirect,url_for
import sqlite3

app=Flask(__name__)
app.secret_key="123"

con=sqlite3.connect("dataum.db")
con.execute("create table if not exists detail(id integer primary key, name text,address text,contact integer,mail text)")
con.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/addrecord')
def addrecord():
    return render_template('addrecord.html')



@app.route('/addData',methods=['GET','POST'])
def addData():
    if request.method=='POST':
        try:
            name=request.form['name']
            address=request.form['address']
            contact=request.form['contact']
            mail=request.form['mail']
            con=sqlite3.connect("dataum.db")
            cur=con.cursor()
            cur.execute("insert into detail(name,address,contact,mail)values(?,?,?,?)",(name,address,contact,mail))
            con.commit()
            flash("Record Added Successfully")
        except:
            flash("Error occur while adding a Record")
        finally:
            con.close()
            return render_template("index.html")
@app.route('/viewrecord')
def viewrecord():
    con=sqlite3.connect("dataum.db")
    con.row_factory=sqlite3.Row
    cur=con.cursor()
    cur.execute("select * from detail")
    data=cur.fetchall()
    con.close()
    return render_template("viewrecord.html",data=data)

@app.route('/updaterecord/<string:id>',methods=['POST','GET'])
def updaterecord(id):
    con = sqlite3.connect("dataum.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("select * from detail where id=?",(id,))
    data = cur.fetchone()
    con.close()

    if request.method=='POST':
        try:
            name=request.form['name']
            address=request.form['address']
            contact=request.form['contact']
            mail=request.form['mail']
            con=sqlite3.connect("dataum.db")
            cur=con.cursor()
            cur.execute("update detail set name=?,address=?,contact=?,mail=? where id=?",(name,address,contact,mail,id))
            con.commit()
            flash("updated successfully","success")
        except:
            flash("Error while updating a record","danger")
        finally:
            con.close()
            return redirect(url_for('index'))

    return render_template("updaterecord.html",data=data)

@app.route('/deleterecord/<string:id>',methods=['POST','GET'])
def deleterecord(id):
    try:
        con=sqlite3.connect("dataum.db")
        cur=con.cursor()
        cur.execute('delete from detail where id=?',(id,))
        con.commit()
        flash("Data Deleted successfully","success")
    except:
        flash("oops! error while deleting","danger")
    finally:
        con.close()
        return redirect(url_for('index'))




if __name__=="__main__":
    app.run(debug=True,port=9004)