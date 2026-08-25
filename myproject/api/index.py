
import os, sys
sys.path.append(os.path.join(os.path.dirname(_file_), '..', 'myproject'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
app = application