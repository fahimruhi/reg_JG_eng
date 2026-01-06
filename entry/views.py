from django.shortcuts import render, redirect
from .models import Entry
from .forms import EntryForm

# Create your views here.
def login(request):
    if request.method == 'POST':
        mobile= request.POST.get('mobile')
        if mobile:
            request.session['mobile']= mobile
            return redirect(entry_list)
    return render (request, 'entry/login.html')


def entry_list(request):
    entries= Entry.objects.all().order_by('-created')
    form= EntryForm()

    if request.method == 'POST':
        form= EntryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('entry_list')
    
    context = {
        'entries': entries,
        'form': form
    }
    return render(request, 'entry/entry.html', context)