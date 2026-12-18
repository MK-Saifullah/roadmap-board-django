"""from django.http import HttpResponse """
from django.contrib import messages
from email import message
from django.shortcuts import get_object_or_404, redirect, render
from .models import Idea
from .forms import IdeaForm

"""def hello(request):
    return HttpResponse("Hello, from Roadmap Board! ")
"""


def idea_list(request):
    ideas = Idea.objects.all()
    status = request.GET.get('status')
    if status:
        ideas = ideas.filter(status=status)
    return render(request, 'ideas/index.html', {'ideas': ideas})

def idea_detail(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    current = Idea.Status.values.index(idea.status)
    steps = [
        {
            'label': 'Idea',
            'reached': current >= 0,
            'current': current == 0
        },
    ]
    return render(request, 'ideas/detail.html', {'idea': idea, 'steps': steps})

def idea_create(request):
    if request.method == 'POST':
        form = IdeaForm(request.POST)
        if form.is_valid():
            idea = form.save()
            messages.success(request, "Idea submitted!")
            return redirect('idea_detail', pk=idea.pk) 
    else:
        form = IdeaForm()
    return render(request, 'ideas/new.html', {'form': form})
