# soap学习笔记

## 依赖包

```
Django==3.2.25
spyne==2.14.0
lxml==6.0.2
zeep==4.3.2
```

## 项目一：say hello

* 启动命令：`python .\manage.py runserver 0.0.0.0:8001`
* 查看接口详情：[http://localhost:8001/soap/hello/?wsdl](http://localhost:8001/soap/hello/?wsdl)

## 项目二：商品创建

* 查看接口详情：[http://localhost:8001/soap/item/?wsdl](http://localhost:8001/soap/item/?wsdl)

* SoapUI使用示例：
    * 输入：
    ```xml
    <soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:spy="spyne.item.api" xmlns:item="itemData">
        <soapenv:Header/>
        <soapenv:Body>
            <spy:create_item>
                <!--Optional:-->
                <spy:item_data>
                    <!--Optional:-->
                    <item:ItemCode>1</item:ItemCode>
                    <!--Optional:-->
                    <item:ItemName>白菜</item:ItemName>
                    <!--Optional:-->
                    <item:Brand>首农</item:Brand>
                    <!--Optional:-->
                    <item:SalesPrice>1.8</item:SalesPrice>
                    <!--Optional:-->
                    <item:IsAvailable>true</item:IsAvailable>
                </spy:item_data>
            </spy:create_item>
        </soapenv:Body>
    </soapenv:Envelope>
    ```
    * 输出：
    ```xml
    <soap11env:Envelope xmlns:soap11env="http://schemas.xmlsoap.org/soap/envelope/" xmlns:tns="spyne.item.api">
        <soap11env:Body>
            <tns:create_itemResponse>
                <tns:create_itemResult>Item 白菜 processed successfully.</tns:create_itemResult>
            </tns:create_itemResponse>
        </soap11env:Body>
    </soap11env:Envelope>
    ```