# soap_api/views.py
from spyne import Application, rpc, ServiceBase, Unicode, Iterable, Integer, String
from spyne.protocol.soap import Soap11
from spyne.server.django import DjangoApplication
from django.views.decorators.csrf import csrf_exempt

from .models import ItemData

class ItemService(ServiceBase):
    @rpc(ItemData, _returns=Unicode)
    def create_item(ctx, item_data):
        # 在这里，item_data是一个ItemData类的实例
        # 你可以访问其属性，如 item_data.ItemCode, item_data.ItemName
        # 这里只是简单地返回一个确认消息
        print(f"Item {item_data.ItemName} (Code: {item_data.ItemCode}) processed successfully.")
        return f"Item {item_data.ItemName} processed successfully."

class HelloWorldService(ServiceBase):
    @rpc(Unicode, Integer, _returns=Iterable(Unicode))
    def say_hello(ctx, name, times):
        for i in range(times):
            yield f'Hello, {name}'

class CalculatorService(ServiceBase):
    """简单的计算器SOAP服务"""
    
    @rpc(Integer, Integer, _returns=Integer)
    def add(ctx, a, b):
        """加法运算"""
        return a + b
    
    @rpc(Integer, Integer, _returns=Integer)
    def subtract(ctx, a, b):
        """减法运算"""
        return a - b
    
    @rpc(String, _returns=String)
    def say_hello(ctx, name):
        """问候服务"""
        return f"Hello, {name}!"

# 继续 soap_api/views.py
application1 = Application([ItemService],
    tns='spyne.item.api',
    in_protocol=Soap11(validator='lxml'),
    out_protocol=Soap11()
)

item_app = csrf_exempt(DjangoApplication(application1))

application2 = Application(
    [HelloWorldService],
    tns='spyne.examples.hello',
    in_protocol=Soap11(validator='lxml'),   # ← 实例，不是类
    out_protocol=Soap11(),  # ← 实例
)

hello_app = csrf_exempt(DjangoApplication(application2))


application3 = Application(
    [CalculatorService],
    tns='spyne.examples.calculator',
    in_protocol=Soap11(validator='lxml'),   # ← 实例，不是类
    out_protocol=Soap11(),  # ← 实例
)

calculator_app = csrf_exempt(DjangoApplication(application3))