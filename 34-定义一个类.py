class Car():

    def __init__(self, brand, type_name, category):
        print('开始初始化对象')
        self.brand = brand
        self.type_name = type_name
        self.category = category

    def run(self):
        print(f'{self.brand}--{self.type_name}--{self.category} 开起来!!!')

    def __new__(cls, *args, **kwargs):
        print('创建Car对象')
        return super().__new__(cls)

    def __str__(self):
        return f'汽车的品牌是:[{self.brand}]--型号是:[{self.type_name}]-- 汽车的类别是:[{self.category}]'

    def __del__(self):
        print('开始删除对象')


c1 = Car('BYD','汉','中型轿车')
# print(c1.brand)
# print(c1.type_name)
# print(c1.category)
print(c1)
c1.run()