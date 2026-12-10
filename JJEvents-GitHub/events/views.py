from django.shortcuts import render,redirect
import subprocess
from django.http import JsonResponse
from django.http import HttpResponseRedirect
from django.contrib import messages
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm
from .models import *
from math import ceil
# Create your views here.
def index(request):
    slider=Slider.objects.all().order_by("id")
    allevents=[]
    eventlist = Event.objects.values('id','category')
   
    cats={item['id'] for item in eventlist}
    for cat_id in cats:
        event=EventDetails.objects.filter(category_id=cat_id)
        n=len(event)
        nSlides = n//4 + ceil((n/4)-(n//4))
        allevents.append([event, range(1, nSlides), nSlides])
    params={'allevents':allevents,
            'slider':slider}
    return render(request, 'events/index.html', params)

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)

        if form.is_valid():
            user = form.save()

            login(request, user)

            return redirect('events:index')
    else:
        form = SignUpForm()
    
    return render(request, 'events/signup.html', {'form': form})
def handelogin(request):
    if request.method=="POST":
            # Get the post parameters
        username=request.POST['username']
        password=request.POST['password']
        user_obj=authenticate(request,username= username, password= password)
        if user_obj:
            login(request, user_obj)
            messages.success(request, "Successfully Logged In")
            return redirect("events:events_details")
        else:
            messages.error(request, "Invalid credentials! Please try again")
            return redirect("events:index")
    return render(request,"events/login.html")

def handelogout(request):
    logout(request)
    messages.success(request, "Successfully logged out")
    return redirect('frontpage')





def booking(request):
    thank = False
    events = EventDetails.objects.all()  # Fetch all events

    if request.method == "POST":
        full_name = request.POST.get("full_name", "")
        email = request.POST.get("email", "")
        phone = request.POST.get("phone", "")
        message = request.POST.get("message", "")
        event_id = request.POST.get("event_name")
        event = EventDetails.objects.get(id=event_id)
        booking_instance = Booking(full_name=full_name, email=email, phone=phone, message=message, event_name=event)
        booking_instance.save()
        thank = True

    return render(request, "events/booking.html", {'thank': thank, 'events': events})  # Pass events to the template






def call_php(name, email, message):
   
    php_script_path = r"F:/J&J Event/eventmanagement/php/contact.php"
    php_executable_path = r"C:/php-8.4.1-Win32-vs17-x64/php.exe"  

    try:
        # Execute the PHP script using subprocess
        result = subprocess.check_output([php_executable_path, php_script_path], stderr=subprocess.STDOUT)
     
        return JsonResponse({'result': result.decode('utf-8')})
    except subprocess.CalledProcessError as e:
        return JsonResponse({'error': e.output.decode('utf-8')})
    except FileNotFoundError as e:
        return JsonResponse({'error': 'PHP executable not found. Please check the path.'})

    
def contact(request):
    if request.method == "POST":
       
       
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

      
        return call_php(name, email, message)
       
    return render(request, 'events/contact.html')