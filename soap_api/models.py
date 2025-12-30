# soap_api/models.py 
from spyne.model.complex import ComplexModel
from spyne import Unicode, Float, Boolean
from spyne import ComplexModel, Array, Integer, String, Date
from spyne.model.complex import XmlAttribute

class ItemData(ComplexModel):
    __namespace__ = 'itemData'
    ItemCode = Unicode
    ItemName = Unicode
    Brand = Unicode
    SalesPrice = Float
    IsAvailable = Boolean
    # 可以添加更多字段，如Category, Description等


class User(ComplexModel):
    """用户复杂类型"""
    __namespace__ = 'soap_project.users'
    
    user_id = Integer(min_occurs=1, max_occurs=1)
    username = String(min_occurs=1, max_occurs=1, pattern=r'[a-zA-Z0-9_]+')
    email = String(min_occurs=1, max_occurs=1)
    birth_date = Date(min_occurs=0)
    status = String(values=('active', 'inactive', 'suspended'))
    
    # XML属性示例
    type = XmlAttribute(String(values=('admin', 'user', 'guest')))

class UserList(ComplexModel):
    """用户列表类型"""
    users = Array(User)
    total_count = Integer
    page = Integer
    page_size = Integer