# library/admin.py

from django.contrib import admin
from .models import Book, Issue # Issue മോഡലിനെ ഇമ്പോർട്ട് ചെയ്യുന്നു

# [നിലവിലുള്ള Book registration കോഡ് ഇവിടെയുണ്ട്]
admin.site.register(Book)


# New: Register Issue Model
@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = ('book', 'issued_to', 'issue_date', 'due_date', 'return_date')
    list_filter = ('issue_date', 'due_date', 'return_date')
    search_fields = ('book__title', 'issued_to__username')