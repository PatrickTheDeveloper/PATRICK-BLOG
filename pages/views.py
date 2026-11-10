# from django.shortcuts import render 
# def home(request):
    
#     context = {  
#         'name': 'Patrick',
#         'city': 'Nairobi',
#         'age': 30
#     } 
    
#     return render(request, 'patrick/home.html', context) # used to return this page or call this page

# def about(request):
#     context = {
#         'name': 'Patrick',
#         'bio': 'I am learning backend development with my tutor David from Nigeria'
#     }
#     return render(request, 'patrick/about.html', context) # used to return this page or call this page

# def contact(request):
#     context = {
#             'phone': '0726578962',
#             'email': 'patrickmutiso00@gmail.com',
#             'location': 'Nairobi, Kenya'
            
#         }
#     return render(request, 'patrick/contact.html', context) # used to return this page or call this page

# def services(request):
#     context = {
#             'career': 'Computer Scientist & Django Developer',
#             'history': 'I started as a junior developer'
#         }
#     return render(request, 'patrick/services.html', context)
# --------------------------------------------------------------------
# from django.http import HttpResponse
# Create your views here.
# def home(request):  #to create a function
#     return HttpResponse("Hello Brother! This is my first Django page") CTRL / used to multicomment

# def about(request):
#     return HttpResponse("This is About Us Page. My name is Patrick")

# def contact(request):
#     return HttpResponse("This is Contact Us Page. My phone is 0726578962")
# ..........................................................
# def home(request):
#     return render(request, 'patrick/home.html')

# def about(request):
#     return render(request, 'patrick/about.html')

# def store(request):
#     return render(request, 'patrick/store.html')
# ....................................................

from django.shortcuts import render

def contact_view(request):
    # This is the teaching point - GET vs POST
    if request.method == "POST":
        # POST = when user clicks submit, data is inside request.POST
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        gender = request.POST.get('gender')
        # Print in terminal - Day 5 goal
        print(f"New Message:\n - {name}\n - {gender}\n - {email}\n - {message}")
        
        # Send to template
        context = {
            'success': True,
            'name': name
        }
        return render(request, 'patrick/contact.html', context)
    
    else:
        # GET = when user just opens the page
        print("User just opened contact page with GET")
        return render(request, 'patrick/contact.html')