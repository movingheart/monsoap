# soap_api/models.py 
from spyne.model.complex import ComplexModel
from spyne import Unicode, Float, Boolean

class ItemData(ComplexModel):
    __namespace__ = 'itemData'
    ItemCode = Unicode
    ItemName = Unicode
    Brand = Unicode
    SalesPrice = Float
    IsAvailable = Boolean
    # 可以添加更多字段，如Category, Description等
