# test_client.py
from zeep import Client, Settings

# 创建客户端
settings = Settings(strict=False, xml_huge_tree=True)
client = Client(
    'http://localhost:8001/soap/calculator/?wsdl',
    settings=settings
)

# 调用方法
print("Testing Calculator Service:")
print(f"Add: 5 + 3 = {client.service.add(5, 3)}")
print(f"Subtract: 10 - 4 = {client.service.subtract(10, 4)}")
print(f"Say Hello: {client.service.say_hello('John')}")

# 测试用户服务
user_client = Client(
    'http://localhost:8001/soap/user_management/?wsdl',
    settings=settings
)

# 创建用户
user_data = {
    'username': 'john_doe',
    'email': 'john@example.com',
    'status': 'active',
    'type': 'user'
}
user_id = user_client.service.create_user(user_data)
print(f"\nCreated user with ID: {user_id}")

# 获取用户
retrieved_user = user_client.service.get_user(user_id)
print(f"Retrieved user: {retrieved_user}")
