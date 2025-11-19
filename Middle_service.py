import base64

from flask import Flask,render_template,request,json,jsonify
#주소 라우팅
app = Flask(__name__)
@app.route("/")
def root_connect():
    return render_template("index.html")

@app.route("/myinfo",methods=["post"])
def myinformation():
    myname = (request.form["myname"])
    age = (request.form["age"])
    return render_template("join.html",myname=myname, age=age)
#base 64 인코딩을 이용하여 파일원본을 전송
@app.route("/getimg/<imgname>")
def getimage(imgname="고양이.jpg"):
    with open(f"static/img/{imgname}","rb") as fp:
        img_byte = fp.read()
        encoded = base64.b64encode(img_byte).decode("utf-8")
        return f"data:image/jpg;base64;{encoded}"

@app.route("/aaa")
def aaa():
    return "aaa 쿼리스트링을 가지고 접속하였습니다.!"
#주소로 데이터를 수신하는 방법

@app.route("/bbb",methods=["get"])
@app.route("/ccc",methods=["get"])
def get_param(name):
    print("bbb에 데이터를 보냈습니다.",name)
    return f"{name}님 환영합니다."
#주소로 쿼리스트링으로 데이터 수신방법


#Post 방식의 데이터 수신방법
@app.route("/fff")
def get_querystring():
    name=(request.args.get("name"))
    age=(request.args.get("age"))
    return f"당신의 이름은 {name} 나이는 {age}입니다."
#post 방식의 데이터 수신방법

@app.route("/jtest")
def jsondata_test():
    return render_template("jtest.html")

@app.route("/jtest/jdata", methods=['POST'])
def get_jdata():
    print("json 진입===================")
    jdict = (request.get_json())
    print(jdict["myname"])
    print(jdict["age"])
    return jsonify(jdict)

app.run("127.0.0.1",4343,True)



