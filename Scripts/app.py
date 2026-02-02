from flask import Flask,render_template,request,redirect
import pickle
import numpy as np
import cgi
import csv
import sys
import openpyxl as xl
import random
app= Flask(__name__,template_folder='C:/Users/gilse/Desktop/Proj/Present/Template')
model=pickle.load(open('model2019.pkl','rb'))
modellaliga=pickle.load(open('modellaliga.pkl','rb'))
@app.route('/')
def hello_world():
	list1=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50]
	randomnum=random.choice(list1)
	footballbook=xl.load_workbook('footballeroftheday.xlsx')
	footballsheet=footballbook['Sheet1']
	name=footballsheet.cell(randomnum,1)
	name1=name.value
	image=footballsheet.cell(randomnum,2)
	image1=image.value
	des=footballsheet.cell(randomnum,3)
	des1=des.value
	return render_template("home.html",f1=name1,f2=image1,f3=des1)
@app.route('/home.html')
def home():
	list1=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50]
	randomnum=random.choice(list1)
	footballbook=xl.load_workbook('footballeroftheday.xlsx')
	footballsheet=footballbook['Sheet1']
	name=footballsheet.cell(randomnum,1)
	name1=name.value
	image=footballsheet.cell(randomnum,2)
	image1=image.value
	des=footballsheet.cell(randomnum,3)
	des1=des.value
	return render_template("home.html",f1=name1,f2=image1,f3=des1)
	return render_template("home.html")

@app.route('/leaguerankings.html')
def leaguerankings():
	return render_template("leaguerankings.html")

@app.route('/ranking',methods=['POST'])
def ranking():
	league1=request.form['league1']
	leaguebook=xl.load_workbook('leaguerankings.xlsx')
	leaguesheet=leaguebook['Sheet1']
	if (league1=='pl'):
			l1=leaguesheet.cell(1,1)
			g1=l1.value
			l2=leaguesheet.cell(2,1)
			g2=l2.value
			l3=leaguesheet.cell(3,1)
			g3=l3.value
			l4=leaguesheet.cell(4,1)
			g4=l4.value
			l5=leaguesheet.cell(5,1)
			g5=l5.value
			l6=leaguesheet.cell(6,1)
			g6=l6.value
			l7=leaguesheet.cell(7,1)
			g7=l7.value
			l8=leaguesheet.cell(8,1)
			g8=l8.value
			l9=leaguesheet.cell(9,1)
			g9=l9.value
			l10=leaguesheet.cell(10,1)
			g10=l10.value
			l11=leaguesheet.cell(11,1)
			g11=l11.value
			l12=leaguesheet.cell(12,1)
			g12=l12.value
			l13=leaguesheet.cell(13,1)
			g13=l13.value
			l14=leaguesheet.cell(14,1)
			g14=l14.value
			l15=leaguesheet.cell(15,1)
			g15=l15.value
			l16=leaguesheet.cell(16,1)
			g16=l16.value
			l17=leaguesheet.cell(17,1)
			g17=l17.value
			l18=leaguesheet.cell(18,1)
			g18=l18.value
			l19=leaguesheet.cell(19,1)
			g19=l19.value
			l20=leaguesheet.cell(20,1)
			g20=l20.value
			pi1=leaguesheet.cell(1,2)
			pic1=pi1.value
			pi2=leaguesheet.cell(2,2)
			pic2=pi2.value
			pi3=leaguesheet.cell(3,2)
			pic3=pi3.value
			pi4=leaguesheet.cell(4,2)
			pic4=pi4.value
			pi5=leaguesheet.cell(5,2)
			pic5=pi5.value
			pi6=leaguesheet.cell(6,2)
			pic6=pi6.value
			pi7=leaguesheet.cell(7,2)
			pic7=pi7.value
			pi8=leaguesheet.cell(8,2)
			pic8=pi8.value
			pi9=leaguesheet.cell(9,2)
			pic9=pi9.value
			pi10=leaguesheet.cell(10,2)
			pic10=pi10.value
			pi11=leaguesheet.cell(11,2)
			pic11=pi11.value
			pi12=leaguesheet.cell(12,2)
			pic12=pi12.value
			pi13=leaguesheet.cell(13,2)
			pic13=pi13.value
			pi14=leaguesheet.cell(14,2)
			pic14=pi14.value
			pi15=leaguesheet.cell(15,2)
			pic15=pi15.value
			pi16=leaguesheet.cell(16,2)
			pic16=pi16.value
			pi17=leaguesheet.cell(17,2)
			pic17=pi17.value
			pi18=leaguesheet.cell(18,2)
			pic18=pi18.value
			pi19=leaguesheet.cell(19,2)
			pic19=pi19.value
			pi20=leaguesheet.cell(20,2)
			pic20=pi20.value
	elif (league1=='spl'):
			l1=leaguesheet.cell(1,3)
			g1=l1.value
			l2=leaguesheet.cell(2,3)
			g2=l2.value
			l3=leaguesheet.cell(3,3)
			g3=l3.value
			l4=leaguesheet.cell(4,3)
			g4=l4.value
			l5=leaguesheet.cell(5,3)
			g5=l5.value
			l6=leaguesheet.cell(6,3)
			g6=l6.value
			l7=leaguesheet.cell(7,3)
			g7=l7.value
			l8=leaguesheet.cell(8,3)
			g8=l8.value
			l9=leaguesheet.cell(9,3)
			g9=l9.value
			l10=leaguesheet.cell(10,3)
			g10=l10.value
			l11=leaguesheet.cell(11,3)
			g11=l11.value
			l12=leaguesheet.cell(12,3)
			g12=l12.value
			l13=leaguesheet.cell(13,3)
			g13=l13.value
			l14=leaguesheet.cell(14,3)
			g14=l14.value
			l15=leaguesheet.cell(15,3)
			g15=l15.value
			l16=leaguesheet.cell(16,3)
			g16=l16.value
			l17=leaguesheet.cell(17,3)
			g17=l17.value
			l18=leaguesheet.cell(18,3)
			g18=l18.value
			l19=leaguesheet.cell(19,3)
			g19=l19.value
			l20=leaguesheet.cell(20,3)
			g20=l20.value
			pi1=leaguesheet.cell(1,4)
			pic1=pi1.value
			pi2=leaguesheet.cell(2,4)
			pic2=pi2.value
			pi3=leaguesheet.cell(3,4)
			pic3=pi3.value
			pi4=leaguesheet.cell(4,4)
			pic4=pi4.value
			pi5=leaguesheet.cell(5,4)
			pic5=pi5.value
			pi6=leaguesheet.cell(6,4)
			pic6=pi6.value
			pi7=leaguesheet.cell(7,4)
			pic7=pi7.value
			pi8=leaguesheet.cell(8,4)
			pic8=pi8.value
			pi9=leaguesheet.cell(9,4)
			pic9=pi9.value
			pi10=leaguesheet.cell(10,4)
			pic10=pi10.value
			pi11=leaguesheet.cell(11,4)
			pic11=pi11.value
			pi12=leaguesheet.cell(12,4)
			pic12=pi12.value
			pi13=leaguesheet.cell(13,4)
			pic13=pi13.value
			pi14=leaguesheet.cell(14,4)
			pic14=pi14.value
			pi15=leaguesheet.cell(15,4)
			pic15=pi15.value
			pi16=leaguesheet.cell(16,4)
			pic16=pi16.value
			pi17=leaguesheet.cell(17,4)
			pic17=pi17.value
			pi18=leaguesheet.cell(18,4)
			pic18=pi18.value
			pi19=leaguesheet.cell(19,4)
			pic19=pi19.value
			pi20=leaguesheet.cell(20,4)
			pic20=pi20.value
	return render_template("leaguerankings.html",h1=g1,h2=g2,h3=g3,h4=g4,h5=g5,h6=g6,h7=g7,h8=g8,h9=g9,h10=g10,h11=g11,h12=g12,h13=g13,h14=g14,h15=g15,h16=g16,h17=g17,h18=g18,h19=g19,h20=g20,pic1=pic1,pic2=pic2,pic3=pic3,pic4=pic4,pic5=pic5,pic6=pic6,pic7=pic7,pic8=pic8,pic9=pic9,pic10=pic10,pic11=pic11,pic12=pic12,pic13=pic13,pic14=pic14,pic15=pic15,pic16=pic16,pic17=pic17,pic18=pic18,pic19=pic19,pic20=pic20)

@app.route('/index1.html')
def index1():
	return render_template("index1.html")
@app.route('/laliga.html')
def laliga():
	return render_template("laliga.html")
@app.route('/playerprofile.html')
def playerprofile():
	return render_template("playerprofile.html")	
@app.route('/profile',methods=['POST'])
def profile():
	playername=request.form['playername']
	playerbook=xl.load_workbook('fifa20.xlsx')
	playersheet=playerbook['fifa20_data']
	for i in range (2,18548):
		x=playersheet.cell(i,1)
		y=x.value
		if(playername==y):
			image=playersheet.cell(i,2)
			image1=image.value
			name=playersheet.cell(i,1)
			name1=name.value
			country=playersheet.cell(i,3)
			country1=country.value
			position=playersheet.cell(i,4)
			position1=position.value
			age=playersheet.cell(i,5)
			age1=age.value
			rating=playersheet.cell(i,6)
			rating1=rating.value
			club=playersheet.cell(i,8)
			club1=club.value
			height=playersheet.cell(i,10)
			height1=height.value
			foot=playersheet.cell(i,12)
			foot1=foot.value
			pace=playersheet.cell(i,69)
			pace1=pace.value
			shooting=playersheet.cell(i,70)
			shooting1=shooting.value
			passing=playersheet.cell(i,71)
			passing1=passing.value
			dribbling=playersheet.cell(i,72)
			dribbling1=dribbling.value
			defending=playersheet.cell(i,73)
			defending1=defending.value
			physical=playersheet.cell(i,74)
			physical1=physical.value
	return render_template('playerprofile.html',first=name1,second=country1,third=position1,fourth=age1,fifth=rating1,sixth=club1,seventh=height1,eighth=foot1,ninth=pace1,tenth=shooting1,eleven=passing1,tweleve=dribbling1,thirteen=defending1,fourteen=physical1,fifteen=image1)

@app.route('/predict',methods=['POST'])
def predict():
	team1=request.form['team1']
	team2=request.form['team2']
	test=xl.load_workbook('Full sample.xlsx')
	sheet=test['Full sample']
	full=xl.load_workbook('final_dataset1.xlsx')
	sheet1=full['final_dataset1']
	int_features=[]
	matchid=[]
	for i in range(2,8000):
		x=sheet1.cell(i,3)
		y=sheet1.cell(i,4)
		a=x.value
		b=y.value
		if(team1==a and team2==b):
			z=sheet1.cell(i,1)
			c=z.value
			matchid.append(c)
	matchidfinal=max(matchid)
	print(matchid)
	print(matchidfinal)
	for j in range(2,8000):
		s=sheet.cell(j,1)
		t=s.value
		if(t==matchidfinal):
			for k in range(2,26):
				g=sheet.cell(j,k)
				h=g.value
				int_features.append(h)
	final=[np.array(int_features)]
	print(int_features)
	print(final)
	prediction=model.predict_proba(final)
	output='{0:.{1}f}'.format(prediction[0][1], 2)
	fo1=float(1)-float(output)
	fo2=float(output)
	fo1=(float(fo1)*100)
	fo2=(float(fo2)*100)
	fo1=int(fo1)
	fo2=int(fo2)
	if output>str(0.5):
		return render_template('index1.html',pred=team2+" Has ",poo=str(fo2)+"% Win Percentage")
	else:
		return render_template('index1.html',pred=team1+' Has ',poo=str(fo1)+"% Win Percentage")

@app.route('/laliga',methods=['POST'])
def predictlaliga():
	team1=request.form['team1']
	team2=request.form['team2']
	test=xl.load_workbook('Full sample laliga.xlsx')
	sheet=test['Full sample']
	full=xl.load_workbook('final_dataset laliga.xlsx')
	sheet1=full['final_dataset laliga']
	int_features=[]
	matchid=[]
	for i in range(2,8000):
		x=sheet1.cell(i,3)
		y=sheet1.cell(i,4)
		a=x.value
		b=y.value
		if(team1==a and team2==b):
			z=sheet1.cell(i,1)
			c=z.value
			matchid.append(c)
	matchidfinal=max(matchid)
	print(matchid)
	print(matchidfinal)
	for j in range(2,8000):
		s=sheet.cell(j,1)
		t=s.value
		if(t==matchidfinal):
			for k in range(2,26):
				g=sheet.cell(j,k)
				h=g.value
				int_features.append(h)
	final=[np.array(int_features)]
	print(int_features)
	print(final)
	prediction=model.predict_proba(final)
	output='{0:.{1}f}'.format(prediction[0][1], 2)
	fo1=float(1)-float(output)
	fo2=float(output)
	fo1=(float(fo1)*100)
	fo2=(float(fo2)*100)
	fo1=int(fo1)
	fo2=int(fo2)
	if output>str(0.5):
		return render_template('laliga.html',pred=team2+" Has ",poo=str(fo2)+"% Win Percentage")
	else:
		return render_template('laliga.html',pred=team1+' Has ',poo=str(fo1)+"% Win Percentage")
@app.route('/game.html')
def game():
	return render_template("game.html")
if __name__ == '__main__':
	app.run(debug=True)