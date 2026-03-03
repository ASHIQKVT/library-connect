# library_system/urls.py

from django.contrib import admin
from django.urls import path, include  # 'include' ഇവിടെ ഇമ്പോർട്ട് ചെയ്തിട്ടുണ്ടോ എന്ന് ഉറപ്പാക്കുക

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # New: ലോഗിൻ/ലോഗൗട്ട് പേജുകൾക്കായി ഈ വരി ചേർക്കുക
    path('accounts/', include('django.contrib.auth.urls')), 

    path('', include('library.urls')),

    # library ആപ്പിൻ്റെ URL-കളെ /library/ എന്ന വിലാസത്തിൽ ചേർക്കുന്നു
    path('library/', include('library.urls')), 
]