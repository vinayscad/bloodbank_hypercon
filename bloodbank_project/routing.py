# import os
# from django.core.asgi import get_asgi_application
# from channels.routing import ProtocolTypeRouter, URLRouter
# from django.urls import path
# from bloodbank_app.consumers import DonorCountConsumer # Change this

# os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'your_project_name.settings')

# application = ProtocolTypeRouter({
#     "http": get_asgi_application(),
#     "websocket": URLRouter([
#         path("ws/donor-count/", DonorCountConsumer.as_asgi()),
#     ]),
# })

from django.urls import path
from bloodbank_app.consumers import DonorCountConsumer

websocket_urlpatterns = [
    path("ws/donor-count/", DonorCountConsumer.as_asgi()),
]
