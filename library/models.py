# library/models.py

from django.db import models
from django.contrib.auth.models import User
from datetime import date, timedelta


# 1. Date Calculation Function
def get_seven_days_later():
    return date.today() + timedelta(days=7)


# 2. Book മോഡൽ (ഇതാണ് ആദ്യം വരേണ്ടത്!)
class Book(models.Model): 
    # ... (എല്ലാ Book ഫീൽഡുകളും ഇവിടെയുണ്ടാകണം)
    title = models.CharField(max_length=200, verbose_name="പുസ്തകത്തിൻ്റെ പേര്")
    author = models.CharField(max_length=100, verbose_name="രചയിതാവ്")
    isbn = models.CharField(max_length=13, unique=True, verbose_name="ISBN നമ്പർ") 
    publication_year = models.IntegerField(verbose_name="പ്രസിദ്ധീകരിച്ച വർഷം")
    total_copies = models.IntegerField(default=1, verbose_name="ആകെ കോപ്പികൾ")
    available_copies = models.IntegerField(default=1, verbose_name="ലഭ്യമായ കോപ്പികൾ")

    def __str__(self):
        return f"{self.title} by {self.author}"
    
    class Meta:
        verbose_name = "പുസ്തകം"
        verbose_name_plural = "പുസ്തകങ്ങൾ"


# 3. Issue മോഡൽ (Book മോഡൽ നിർവചിച്ചതിന് ശേഷം ഇത് വരണം)
class Issue(models.Model):
    # Book ക്ലാസ് ഇവിടെ നിർവചിച്ചതുകൊണ്ട്, ഇനി Error വരില്ല.
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="പുസ്തകം") 
    issued_to = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="എടുത്ത യൂസർ")

    issue_date = models.DateField(default=date.today, verbose_name="എടുത്ത തീയതി")
    due_date = models.DateField(default=get_seven_days_later, verbose_name="തിരികെ നൽകേണ്ട തീയതി") 

    return_date = models.DateField(null=True, blank=True, verbose_name="തിരികെ നൽകിയ തീയതി")

    def __str__(self):
        return f"{self.book.title} issued to {self.issued_to.username}"

    class Meta:
        verbose_name = "ഇഷ്യൂ ചെയ്ത പുസ്തകം"
        verbose_name_plural = "ഇഷ്യൂ ചെയ്തവ"
        unique_together = ('book', 'issued_to', 'return_date')