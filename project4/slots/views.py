from django.shortcuts import render

# Create your views here.
def timetable(request):
    context = {
        'name': 'SANJANA K',
        'reg_no': '26017307',
        'days': ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],
        'rows': [
            {'time': '8-10',  'slots': ['FREE SLOT','FWAD','FWAD','FUND OF C','FWAD','FWAD']},
            {'time': '10-12', 'slots': ['FREE SLOT','FREE SLOT','PYTHON','CC','FREE SLOT','CC']},
            {'time': '12-1',  'slots': ['LUNCH']*6},
            {'time': '1-3',   'slots': ['PYTHON','C','SCOFT MM','PYTHON','C','C']},
            {'time': '3-5',   'slots': ['FREE SLOT']*5 + ['PYTHON']},
        ],
        'courses': [
            ('19AI301', 'PYTHON PROGRAMMING'),
            ('19AI304', 'FUNDAMENTALS OF C'),
            ('19AI541', 'CLOUD COMPUTING'),
            ('19AI414', 'FUNDAMENTALS OF WEB APPLICATION DEVELOPMENT'),
            ('ECA-M-SCOFT', 'MENTOR MEET'),
        ],
    }
    return render(request, 'timetable.html', context)