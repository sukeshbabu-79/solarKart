from myproject.wsgi import application
import os, sys
sys.path.append(os.path.dirname(os.path.dirname(_file_)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
app = application