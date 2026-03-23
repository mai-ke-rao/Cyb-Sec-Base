from django.shortcuts import render, redirect

from .models import questions

def find_topic(tid):
	for q in questions:
		if q['id'] == tid:
			return q
	return None

#HERE IS THE ISSUE
def quizView(request, tid):
	topic = find_topic(tid)
	if request.session['level'] != -1:
		print("Here is the problem")
		return redirect('/cheater/')
	else:
		request.session['level'] = 0
		print("Here is the problem 2")
		return render(request, 'pages/question.html', {'topic' : topic, 'question' : topic['questions'][0]})



def answerView(request, tid, aid):
		
	topic = find_topic(tid)

	level = request.session['level']
	print("level is ",level, " and ",level != -1, " and ", topic['questions'][level]['correct'] == tid)

	if topic['questions'][level]['correct'] == aid and level != -1 and request.session['topic']==tid:
		level += 1
		request.session['level'] = level

		if level == len(topic['questions']):
			return redirect('/finish/')
		else:
			return render(request, 'pages/question.html', {'topic' : topic, 'question' : topic['questions'][level]})
	else:
		print("Here is the problem 1")
		print("level is ",level, " and aid is ",aid, " and question answear is ", topic['questions'][level]['correct'])
		if request.session['level']==-1 or  topic['questions'][level]['correct'] == tid:
			return redirect('/cheater/')
		request.session['level']=-1
		return redirect('/incorrect/')


def incorrectView(request):
	return render(request, 'pages/incorrect.html')


def finishView(request):
	try:
		if request.session['level'] == 2:
			return render(request, 'pages/finish.html')
		else:
			return redirect('/cheater/')
		
	except Exception:
		return redirect('/cheater/')

	


def cheaterView(request):
	return render(request, 'pages/cheater.html')


def thanksView(request):
	request.session['level']=-1
	request.session['topic']=0
	return render(request, 'pages/thanks.html')



def topicView(request, tid):
	topic = find_topic(tid)
	if request.session['level']!=-1:
		print(request.session['level'])
		return redirect('/cheater/')
		
	else:
		request.session['topic']=tid
		return render(request, 'pages/topic.html', {'topic' : topic})
		
	


def topicsView(request):
	request.session['level']=-1
	request.session['topic']=0
	return render(request, 'pages/topics.html', {'questions' : questions})
