# soap_api/views.py
from spyne import Application, rpc, ServiceBase, Unicode, Iterable, Integer, String
from spyne.protocol.soap import Soap11
from spyne.server.django import DjangoApplication
from django.views.decorators.csrf import csrf_exempt

from .models import ItemData
from .models import User, UserList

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

class UserManagementService(ServiceBase):
    """用户管理SOAP服务"""
    
    # 模拟数据库
    _users_db = {}
    _id_counter = 1
    
    @rpc(User, _returns=Integer)
    def create_user(ctx, user):
        """创建用户"""
        user_id = UserManagementService._id_counter
        user.user_id = user_id
        UserManagementService._users_db[user_id] = {
            'username': user.username,
            'email': user.email,
            'birth_date': user.birth_date,
            'status': user.status,
            'type': user.type
        }
        UserManagementService._id_counter += 1
        return user_id
    
    @rpc(Integer, _returns=User)
    def get_user(ctx, user_id):
        """获取用户"""
        if user_id not in UserManagementService._users_db:
            raise ValueError(f"User {user_id} not found")
        
        data = UserManagementService._users_db[user_id]
        return User(
            user_id=user_id,
            username=data['username'],
            email=data['email'],
            birth_date=data['birth_date'],
            status=data['status'],
            type=data['type']
        )
    
    @rpc(Integer, Integer, _returns=UserList)
    def list_users(ctx, page, page_size):
        """分页列出用户"""
        user_ids = list(UserManagementService._users_db.keys())
        start = (page - 1) * page_size
        end = start + page_size
        
        users = []
        for user_id in user_ids[start:end]:
            data = UserManagementService._users_db[user_id]
            users.append(User(
                user_id=user_id,
                username=data['username'],
                email=data['email'],
                birth_date=data['birth_date'],
                status=data['status'],
                type=data['type']
            ))
        
        return UserList(
            users=users,
            total_count=len(user_ids),
            page=page,
            page_size=page_size
        )
    
# 商品服务
application1 = Application([ItemService],
    tns='spyne.item.api',
    in_protocol=Soap11(validator='lxml'),
    out_protocol=Soap11()
)
item_app = csrf_exempt(DjangoApplication(application1))

# 问候服务
application2 = Application(
    [HelloWorldService],
    tns='spyne.examples.hello',
    in_protocol=Soap11(validator='lxml'),   # ← 实例，不是类
    out_protocol=Soap11(),  # ← 实例
)
hello_app = csrf_exempt(DjangoApplication(application2))

# 计算器服务
application3 = Application(
    [CalculatorService],
    tns='spyne.examples.calculator',
    in_protocol=Soap11(validator='lxml'),   # ← 实例，不是类
    out_protocol=Soap11(),  # ← 实例
)
calculator_app = csrf_exempt(DjangoApplication(application3))

# 用户管理服务
application4 = Application(
    [UserManagementService],
    tns='spyne.examples.user_management',
    in_protocol=Soap11(validator='lxml'),   # ← 实例，不是类
    out_protocol=Soap11(),  # ← 实例
)
user_management_app = csrf_exempt(DjangoApplication(application4))