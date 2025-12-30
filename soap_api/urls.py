# soap_api/urls.py
from django.urls import path
from .views import hello_app, item_app, calculator_app, user_management_app         # 这是 DjangoApplication 实例

# DjangoApplication 自带 __call__(environ, start_response)，
# 但 Django 的 path() 期望的是 (request, **kwargs) 签名的视图函数。
# 用 csrf_exempt 之后仍然需要再包一层，让 Django 能识别：
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def soap_entry(request):
    # DjangoApplication 需要 environ / start_response，
    # 用 Django 的 WSGIRequest 桥接一下即可
    return hello_app(request)

@csrf_exempt
def item_entry(request):
    # DjangoApplication 需要 environ / start_response，
    # 用 Django 的 WSGIRequest 桥接一下即可
    return item_app(request)

@csrf_exempt
def calculator_entry(request):
    return calculator_app(request)

urlpatterns = [
    path('hello/', soap_entry),          # 访问 /soap/hello 就进 SOAP
    path('item/', item_entry),          # 访问 /soap/item 就进 Item SOAP
    path('calculator/', calculator_entry),          # 访问 /soap/calculator 就进 Calculator SOAP
    path('user_management/', user_management_app),          # 访问 /soap/user_management 就进 User Management SOAP
]