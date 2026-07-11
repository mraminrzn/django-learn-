from django.http import HttpResponse
from .models import Question
from django.template import loader
# Create your views here.
def index(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    template = loader.get_template("polls/index.html")
    context = {"latest_question_list": latest_question_list}
    return HttpResponse(template.render(context, request))

def detail(request, question_id):
    return HttpResponse("Your looking at question %s." % question_id)

def result(request, question_id):
    response = "Your Looking at result of question %s."
    return HttpResponse(response % question_id)

def vote (request, question_id):
    return HttpResponse("you're voting on question %s." % question_id)