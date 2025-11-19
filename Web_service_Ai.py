import base64

from flask import Flask,render_template,request,json,jsonify
app = Flask(__name__)
@app.route("/") # 메인 인트로 페이지
def root():
    pass
@app.route("/crypto_coin") #코인 가격 예측 분석 페이지
def crypto_coin():
    crypto_coin_anal()
    pass
#코인 가격 분석 모델 연결과 응답
def crypto_coin_anal():
    pass

app.run("127.0.0.1",4343,True)