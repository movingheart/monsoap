# soap_api/views.py
from spyne import Application, rpc, ServiceBase, Unicode, Iterable, Integer
from spyne.protocol.soap import Soap11
from spyne.server.django import DjangoApplication
from django.views.decorators.csrf import csrf_exempt

class HelloWorldService(ServiceBase):
    @rpc(Unicode, Integer, _returns=Iterable(Unicode))
    def say_hello(ctx, name, times):
        for i in range(times):
            yield f'Hello, {name}'

application = Application(
    [HelloWorldService],
    tns='spyne.examples.hello',
    in_protocol=Soap11(),   # ← 实例，不是类
    out_protocol=Soap11(),  # ← 实例
)

hello_app = csrf_exempt(DjangoApplication(application))