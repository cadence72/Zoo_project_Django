from django.shortcuts import render
from django.http import JsonResponse


def display_landing(request):

    return render(request,"Landing_page.html")
tiger={
    'name' : 'Bengal tiger',
    'image' : 'https://th.bing.com/th/id/R.91988bbe1b940648c343bb36b800b178?rik=0E3McRXEn23%2bJQ&riu=http%3a%2f%2fwww.publicdomainpictures.net%2fpictures%2f60000%2fvelka%2ftiger-1379882063eT4.jpg&ehk=buCY03%2fCQm1EdlK8AwTZwIN8czxHLLrKzCzAJmyF2mg%3d&risl=&pid=ImgRaw&r=0',
    'age':20,
    'food':'pizza',
    'care_taker':'zoo keeper',
    'donated by': 'cadence',
    
    'donate':False
    
}
lion={
    'name' : 'Lion',
    'image' : 'https://www.bing.com/th/id/OIP.algm63N5jOpeY_8QPRko-gHaJQ?w=158&h=211&c=8&rs=1&qlt=90&o=6&cb=ucfimgc1&dpr=1.3&pid=3.1&rm=2',
    'age':18,
    'food':'meat',
    'care_taker':'zoo keeper',
    'donated by': 'Avisha',
    
    'donate':False
    
}
monkey={
    'name' : 'monkey',
    'image' : 'https://www.bing.com/th/id/OIP.Kn_HWd3qlHlE49OzW-YrCwHaEo?w=243&h=211&c=8&rs=1&qlt=90&o=6&cb=ucfimgc1&dpr=1.3&pid=3.1&rm=2',
    'age':32,
    'food':'banana',
    'care_taker':'zoo keeper',
    'donated by': 'Desouza',
    
    'donate':True
    
}
snake={
    'name' : 'Snake',
    'image' : 'https://www.bing.com/th/id/OIP.mes7_-HlD8Xh-UPa4YfgrwHaE7?w=234&h=211&c=8&rs=1&qlt=90&o=6&cb=ucfimgc1&dpr=1.3&pid=3.1&rm=2',
    'age':9,
    'food':'rat',
    'care_taker':'zoo keeper',
    'donated by': 'Darwin',
    
    'donate':True
    
}
bird={
    'name' : 'Parrot',
    'image' : 'https://www.bing.com/th/id/OIP.tNtDFztHBlqoHmo5gAD9PwHaE6?w=263&h=211&c=8&rs=1&qlt=90&o=6&cb=ucfimgc1&dpr=1.3&pid=3.1&rm=2',
    'age':14,
    'food':'Grains',
    'care_taker':'zoo keeper',
    'donated by': 'Allen',
    
    'donate':False
    
}
crocodile={
    'name' : 'Crocodile',
    'image' : 'https://www.bing.com/th/id/OIP.FDm4j6AXn0n44rZ7PuZmQAHaFf?w=231&h=211&c=8&rs=1&qlt=90&o=6&cb=ucfimgc1&dpr=1.3&pid=3.1&rm=2',
    'age':23,
    'food':'meat',
    'care_taker':'zoo keeper',
    'donated by': 'Preston',
    
    'donate':False
    
}
giraffe={
    'name' : 'giraffe',
    'image' : 'https://www.bing.com/th/id/OIP.5NPwGhouRegcmflWlUP-3AHaFj?w=219&h=211&c=8&rs=1&qlt=90&o=6&cb=ucfimgc1&dpr=1.3&pid=3.1&rm=2',
    'age':8,
    'food':'grass',
    'care_taker':'zoo keeper',
    'donated by': 'Samuel',
    
    'donate':True
    
}

def display_tiger(request):
    return render(request,"animal.html",context=tiger)
def display_lion(request):
    return render(request,"animal.html",context=lion)
def display_monkey(request):
    return render(request,"animal.html",context=monkey)
def display_snake(request):
    return render(request,"animal.html",context=snake)
def display_bird(request):
    return render(request,"animal.html",context=bird)
def display_crocodile(request):
    return render(request,"animal.html",context=crocodile)
def display_giraffe(request):
    return render(request,"animal.html",context=giraffe)

def tiger_data(request):
    tiger=[{
    'name' : 'Bengal tiger',
    'image' : 'https://th.bing.com/th/id/R.91988bbe1b940648c343bb36b800b178?rik=0E3McRXEn23%2bJQ&riu=http%3a%2f%2fwww.publicdomainpictures.net%2fpictures%2f60000%2fvelka%2ftiger-1379882063eT4.jpg&ehk=buCY03%2fCQm1EdlK8AwTZwIN8czxHLLrKzCzAJmyF2mg%3d&risl=&pid=ImgRaw&r=0',
    'age':20,
    'food':'pizza',
    'care_taker':'zoo keeper',
    'donated by': 'cadence',
    
    'donate':False
    
    }]
    return JsonResponse({'status':200,'data':tiger})
def lion_data(request):
    lion=[{
    'name' : 'Lion',
    'image' : 'https://www.bing.com/th/id/OIP.algm63N5jOpeY_8QPRko-gHaJQ?w=158&h=211&c=8&rs=1&qlt=90&o=6&cb=ucfimgc1&dpr=1.3&pid=3.1&rm=2',
    'age':18,
    'food':'meat',
    'care_taker':'zoo keeper',
    'donated by': 'Avisha',
    
    'donate':False
    
    }]
    return JsonResponse({'status':200,'data':lion})
def monkey_data(request):
    monkey=[
    {
    'name' : 'monkey',
    'image' : 'https://www.bing.com/th/id/OIP.Kn_HWd3qlHlE49OzW-YrCwHaEo?w=243&h=211&c=8&rs=1&qlt=90&o=6&cb=ucfimgc1&dpr=1.3&pid=3.1&rm=2',
    'age':32,
    'food':'banana',
    'care_taker':'zoo keeper',
    'donated by': 'Desouza',
    
    'donate':True
    
    }]
    return JsonResponse({'status':200,'data':monkey})
def snake_data(request):
    snake=[
    {
    'name' : 'Snake',
    'image' : 'https://www.bing.com/th/id/OIP.mes7_-HlD8Xh-UPa4YfgrwHaE7?w=234&h=211&c=8&rs=1&qlt=90&o=6&cb=ucfimgc1&dpr=1.3&pid=3.1&rm=2',
    'age':9,
    'food':'rat',
    'care_taker':'zoo keeper',
    'donated by': 'Darwin',
    
    'donate':True
    
    }]
    return JsonResponse({'status':200,'data':snake})
def parrot_data(request):
    parrot=[
    {
    'name' : 'Parrot',
    'image' : 'https://www.bing.com/th/id/OIP.tNtDFztHBlqoHmo5gAD9PwHaE6?w=263&h=211&c=8&rs=1&qlt=90&o=6&cb=ucfimgc1&dpr=1.3&pid=3.1&rm=2',
    'age':14,
    'food':'Grains',
    'care_taker':'zoo keeper',
    'donated by': 'Allen',
    
    'donate':False
    
    }
    ]
    return JsonResponse({'status':200,'data':parrot})
def zoo_data(request):
    zoo=[
        {
            'place':'Mysore',
            'opened on':'2000',
            'number of animals':400,
            'total visitors': 100

        },
        {
           'place':'Bangalore',
            'opened on':'2010',
            'number of animals':200,
            'total visitors': 1000 
        },
        {
            'place':'Mumbai',
            'opened on':'1980',
            'number of animals':800,
            'total visitors': 5000
        },
        {
            'place':'Hyderabad',
            'opened on':'2008',
            'number of animals':400,
            'total visitors': 100
        },
        {
            'place':'Mysore',
            'opened on':'2000',
            'number of animals':400,
            'total visitors': 100
        }
    ]
    
def login(request):
    email_value=request.GET.get('email')
    password_value=request.GET.get('password')

    if(email_value=='admin@gmail.com' and password_value=='admin@123'):
        return JsonResponse({'login':"Login successful",'password':'password verified'})
    else:
        return JsonResponse({'login':'login failed','password':'incorrect password'})



# SAME FIX FOR monkey_data, cow_data, lion_data, seagull_data