# library/views.py 

from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q 
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm 
from datetime import date
from .models import Book, Issue

def book_list(request):
    query = request.GET.get('q') 
    
    if query:
        books = Book.objects.filter(
            Q(title__icontains=query) | 
            Q(author__icontains=query) | 
            Q(isbn__icontains=query)
        )
    else:
        books = Book.objects.all()

    # പ്രധാന മാറ്റം: യൂസർ ലോഗിൻ ചെയ്തിട്ടുണ്ടെങ്കിൽ മാത്രം Issue സ്റ്റാറ്റസ് കണ്ടെത്തുക
    if request.user.is_authenticated:
        for book in books:
            book.is_issued_to_current_user = Issue.objects.filter(
                book=book,
                issued_to=request.user,
                return_date__isnull=True
            ).exists()
    else:
        # ലോഗിൻ ചെയ്തില്ലെങ്കിൽ, ഈ സ്റ്റാറ്റസ് False ആയി സെറ്റ് ചെയ്യുക
        for book in books:
            book.is_issued_to_current_user = False
            
    return render(request, 'library/book_list.html', {'books': books, 'query': query})

# [issue_book, return_book ഫംഗ്ഷനുകൾ മാറ്റമില്ലാതെ തുടരും]
# ...

# New: Issue Book Function (Issue Model ഉപയോഗിച്ച്)
@login_required # ലോഗിൻ ചെയ്ത യൂസറിന് മാത്രമേ Issue ചെയ്യാൻ കഴിയൂ
def issue_book(request, book_id):
    book = get_object_or_404(Book, pk=book_id) 

    # 1. പുസ്തകം എടുക്കാൻ ഉണ്ടോ?
    if book.available_copies <= 0:
        # പുസ്തകം ഇല്ലെങ്കിൽ, Issue ചെയ്യാൻ അനുവദിക്കില്ല
        return redirect('book_list')

    # 2. യൂസർ ഇത് മുമ്പ് എടുത്ത് തിരികെ കൊടുക്കാതിരിക്കുന്നുണ്ടോ?
    is_already_issued = Issue.objects.filter(
        book=book, 
        issued_to=request.user, 
        return_date__isnull=True # തിരികെ നൽകിയിട്ടില്ലാത്തവ
    ).exists()
    
    if is_already_issued:
        # യൂസർ മുമ്പ് എടുത്തിട്ടുണ്ടെങ്കിൽ, വീണ്ടും എടുക്കാൻ അനുവദിക്കില്ല
        return redirect('book_list')

    # 3. Issue ചെയ്യുന്നു
    Issue.objects.create(
        book=book,
        issued_to=request.user,
        issue_date=date.today(),
    )
    
    # 4. Book മോഡലിലെ എണ്ണം കുറയ്ക്കുന്നു
    book.available_copies -= 1
    book.save()
    
    return redirect('book_list')


# New: Return Book Function (Issue Model ഉപയോഗിച്ച്)
@login_required
def return_book(request, book_id):
    book = get_object_or_404(Book, pk=book_id)

    # 1. യൂസർ എടുത്ത പുസ്തകം കണ്ടെത്തുക (തിരികെ നൽകാനുള്ളത്)
    active_issue = Issue.objects.filter(
        book=book, 
        issued_to=request.user, 
        return_date__isnull=True # തിരികെ നൽകിയിട്ടില്ലാത്തത്
    ).first()
    
    if active_issue:
        # 2. Issue Model-ൽ Return Date രേഖപ്പെടുത്തുന്നു
        active_issue.return_date = date.today()
        active_issue.save()
        
        # 3. Book മോഡലിലെ എണ്ണം കൂട്ടുന്നു
        book.available_copies += 1
        book.save()
        
    return redirect('book_list')

# New: Book Detail View Function
def book_detail(request, book_id):
    # ID ഉപയോഗിച്ച് ആ പുസ്തകം ഡാറ്റാബേസിൽ നിന്ന് എടുക്കുന്നു
    book = get_object_or_404(Book, pk=book_id)
    
    # ഈ പുസ്തകം നിലവിൽ ആരൊക്കെയാണ് എടുത്തിട്ടുള്ളതെന്ന് Issue മോഡലിൽ നിന്ന് കണ്ടെത്തുന്നു
    issued_records = Issue.objects.filter(book=book, return_date__isnull=True).select_related('issued_to')

    context = {
        'book': book,
        'issued_records': issued_records,
    }
    return render(request, 'library/book_detail.html', context)
# library/views.py (Register Function)

def register(request):
    if request.method == 'POST':
        # യൂസർ POST വഴി ഡാറ്റ അയച്ചാൽ
        form = UserCreationForm(request.POST)
        if form.is_valid():
            # ഫോം ശരിയാണെങ്കിൽ, യൂസറെ സേവ് ചെയ്യുക
            form.save()
            # യൂസർ രജിസ്റ്റർ ചെയ്ത ശേഷം ലോഗിൻ പേജിലേക്ക് തിരിച്ചുവിടുക
            return redirect('/accounts/login/')
    else:
        # യൂസർ ആദ്യമായി പേജ് തുറന്നാൽ
        form = UserCreationForm()
        
    # ഫോം ടെംപ്ലേറ്റിലേക്ക് അയക്കുന്നു
    return render(request, 'library/register.html', {'form': form})

def college_home(request):
    """ പുതിയ കോളേജ് ഹോം പേജ് റെൻഡർ ചെയ്യുന്നു. """
    return render(request, 'library/college_home.html')
