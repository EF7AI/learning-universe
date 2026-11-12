"""Compact reference to the five approved OOP lessons, not a new curriculum."""
from .common import block
ENTRIES=[]
def entry(key,title,ru,uz,hint_ru,hint_uz,code,output,lesson):
    item=block(key,'theory',title+'\n'+ru,title+'\n'+uz,code=code,output=output,hint_ru=hint_ru,hint_uz=hint_uz)
    item['config']['lesson_slug']=lesson
    ENTRIES.append(item)
L41='oop-class-instance';L42='oop-methods-state';L43='oop-encapsulation-composition';L44='oop-inheritance';L45='oop-shop-project'
entry('basics-class','class · Dog()',
 'Класс описывает структуру и действия. Вызов класса создаёт отдельный объект.',
 'Klass tuzilma va amallarni tasvirlaydi. Klass chaqiruvi alohida obyekt yaratadi.',
 'pass нужен для пока пустого тела. Два вызова Dog() дают два объекта; присваивание переменной само по себе объект не создаёт.',
 'pass hozircha bo‘sh tana uchun kerak. Ikki Dog() ikki obyekt beradi; o‘zgaruvchiga yozishning o‘zi obyekt yaratmaydi.',
 '''class Dog:
    pass

rex = Dog()
spot = Dog()
print(rex is spot)''','False\n',L41)
entry('basics-init','__init__',
 'Инициализирует данные нового объекта: принимает параметры и сохраняет атрибуты.',
 'Yangi obyekt ma’lumotini boshlang‘ich sozlaydi: parametr olib atribut saqlaydi.',
 '__init__ — инициализатор, не метод возврата готового объекта. Он не должен возвращать число или строку.',
 '__init__ — boshlang‘ich sozlovchi; tayyor obyektni qaytaradigan metod emas. Son yoki satr qaytarmasin.',
 '''class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s = Student("Madina", 20)
print(s.name, s.age)''','Madina 20\n',L41)
entry('basics-self','self',
 'Первый параметр обычного метода указывает на текущий объект.',
 'Oddiy metodning birinchi parametri joriy obyektni ko‘rsatadi.',
 'a.rename(...) автоматически передаёт a в self. Не передавайте a ещё раз. name — параметр вызова, self.name — сохранённые данные.',
 'a.rename(...) a ni avtomatik selfga uzatadi. a ni yana uzatmang. name — chaqiruv parametri, self.name — saqlangan ma’lumot.',
 '''class Student:
    def __init__(self, name):
        self.name = name

    def rename(self, name):
        self.name = name

a = Student("Ali")
b = Student("Timur")
a.rename("Aziz")
print(a.name)
print(b.name)''','Aziz\nTimur\n',L41)
entry('basics-default','battery=100',
 'Значение по умолчанию используется, если аргумент не передан.',
 'Argument uzatilmasa standart qiymat ishlatiladi.',
 'Параметры со значением по умолчанию идут после обязательных. self.is_on можно задать внутри __init__, не принимая его параметром.',
 'Standart qiymatli parametr majburiylardan keyin yoziladi. self.is_onni parametrsiz __init__ ichida belgilash mumkin.',
 '''class Phone:
    def __init__(self, brand, battery=100):
        self.brand = brand
        self.battery = battery
        self.is_on = False

print(Phone("Samsung").battery)
print(Phone("Xiaomi", 40).battery)
print(Phone("Samsung").is_on)''','100\n40\nFalse\n',L41)
entry('basics-reference','a = b · is',
 'Присваивание может дать вторую ссылку на тот же объект, а не копию.',
 'Qiymat yozish nusxa emas, o‘sha obyektga ikkinchi havolani berishi mumkin.',
 'is проверяет, один ли это объект. Изменение через одну ссылку видно через другую. Это не создание нового экземпляра.',
 'is bitta obyekt ekanini tekshiradi. Bir havola orqali o‘zgarish boshqasidan ko‘rinadi. Yangi nusxa yaratilmaydi.',
 '''class Box:
    def __init__(self, value):
        self.value = value

a = Box(10)
b = a
b.value = 20
print(a.value)
print(a is b)''','20\nTrue\n',L41)
entry('attributes-instance','self.name · self.grades',
 'Атрибуты экземпляра хранят данные конкретного объекта.',
 'Nusxa atributlari aniq obyektning ma’lumotini saqlaydi.',
 'Собственные списки создавайте внутри __init__. Тогда изменение одного студента не меняет список другого.',
 'Shaxsiy ro‘yxatni __init__ ichida yarating. Bir talaba ro‘yxati o‘zgarsa boshqasiniki o‘zgarmaydi.',
 '''class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

a = Student("Madina")
b = Student("Timur")
a.grades.append(5)
print(a.grades)
print(b.grades)''','[5]\n[]\n',L42)
entry('attributes-class','Student.school',
 'Атрибут класса хранится в теле класса и может быть общей настройкой.',
 'Klass atributi klass tanasida saqlanadi va umumiy sozlama bo‘lishi mumkin.',
 'В этих обычных классах объект читает school из класса, если у него нет своего school. Общую настройку меняйте через Student.school.',
 'Bu oddiy klasslarda obyektning o‘z schooli bo‘lmasa, klassdan o‘qiladi. Umumiy sozlamani Student.school orqali o‘zgartiring.',
 '''class Student:
    school = "IT Academy"

    def __init__(self, name):
        self.name = name

a = Student("Madina")
b = Student("Timur")
Student.school = "Python School"
print(a.school)
print(b.school)''','Python School\nPython School\n',L42)
entry('attributes-shadow','a.school = ...',
 'Запись через объект может затенить одноимённый атрибут класса.',
 'Obyekt orqali yozish klassdagi shu nomli atributni berkitishi mumkin.',
 'Для обычных атрибутов здесь a.school создаётся в a. Student.school и b.school не меняются. Это не правило для всех дескрипторов Python.',
 'Bu oddiy atributlarda a.school a ichida yaratiladi. Student.school va b.school o‘zgarmaydi. Bu barcha Python deskriptorlari uchun to‘liq qoida emas.',
 '''class Student:
    school = "IT Academy"

a = Student()
b = Student()
a.school = "New School"
print(a.school)
print(b.school)
print(Student.school)''','New School\nIT Academy\nIT Academy\n',L42)
entry('attributes-count','Student.count += 1',
 'Общий счётчик изменяют через имя класса, а не self.count.',
 'Umumiy hisoblagich self.count emas, klass nomi orqali o‘zgartiriladi.',
 'Счётчик показывает число инициализаций в этом примере, а не количество ещё существующих объектов. self.count += 1 создал бы личное значение.',
 'Misolda hisoblagich boshlang‘ich sozlashlar sonini ko‘rsatadi, hozir mavjud obyektlar sonini emas. self.count += 1 shaxsiy qiymat yaratardi.',
 '''class Student:
    count = 0

    def __init__(self):
        Student.count += 1

a = Student()
b = Student()
friend = a
print(Student.count)''','2\n',L42)
entry('methods-call','def method(self, value)',
 'Обычный метод выполняет действие с данными текущего объекта.',
 'Oddiy metod joriy obyekt ma’lumoti bilan amal bajaradi.',
 'Скобки вызывают метод. После c.increment() состояние сохраняется в c.value между вызовами.',
 'Qavs metodni chaqiradi. c.increment()dan keyin holat c.valueda chaqiruvlar orasida saqlanadi.',
 '''class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1

c = Counter()
c.increment()
c.increment()
print(c.value)''','2\n',L42)
entry('methods-return','return · print',
 'return отдаёт результат вызывающему коду; print показывает текст.',
 'return natijani chaqiruvchi kodga beradi; print matnni ko‘rsatadi.',
 'Если метод только печатает, его результат обычно None. Число из return можно сохранить и использовать в следующем вычислении.',
 'Metod faqat chop etsa, natijasi odatda None. return qaytargan sonni saqlab keyingi hisobda ishlatish mumkin.',
 '''class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

r = Rectangle(3, 4)
result = r.area()
print(result)
print(result + 5)''','12\n17\n',L42)
entry('methods-str','__str__',
 'Возвращает понятную подпись для print(obj), str(obj) и f-строки.',
 'print(obj), str(obj) va f-satr uchun tushunarli matn qaytaradi.',
 '__str__ должен вернуть str, а не напечатать его. Вывод списка объектов использует другое представление; пока печатайте элементы по одному.',
 '__str__ satrni chop etmasdan qaytarsin. Obyektlar ro‘yxati boshqa ko‘rinishdan foydalanadi; hozir elementlarni bittadan chiqaring.',
 '''class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"«{self.title}», {self.author}"

b = Book("Small Book", "Sam")
print(b)
print(f"Read: {b}")''','«Small Book», Sam\nRead: «Small Book», Sam\n',L43)
entry('composition-list','self.songs = [] · add(song)',
 'Композиция: один объект может хранить список других объектов: «имеет», а не «является».',
 'Kompozitsiya: bir obyekt boshqa obyektlar ro‘yxatini saqlashi mumkin: «ega», «o‘zi hisoblanadi» emas.',
 'Список хранит ссылки на Song. Для подсчёта читаем song.seconds. Пустой плейлист возвращает 0.',
 'Ro‘yxat Songga havolalar saqlaydi. Hisoblashda song.seconds o‘qiladi. Bo‘sh pleylist 0 qaytaradi.',
 '''class Song:
    def __init__(self, seconds):
        self.seconds = seconds


class Playlist:
    def __init__(self):
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def total_seconds(self):
        total = 0
        for song in self.songs:
            total += song.seconds
        return total

p = Playlist()
p.add(Song(60))
p.add(Song(90))
print(p.total_seconds())''','150\n',L43)
entry('composition-pair','(product, quantity)',
 'Пара хранит товар и количество. Цикл распаковывает её в две переменные.',
 'Juft mahsulot va miqdorni saqlaydi. Sikl uni ikki o‘zgaruvchiga ajratadi.',
 'Это обычный кортеж, не дополнительный класс. price × quantity — стоимость товаров строки; доставку добавляем отдельно.',
 'Bu oddiy kortej, qo‘shimcha klass emas. price × quantity qator mahsulotlar qiymati, yetkazish alohida qo‘shiladi.',
 '''class Product:
    def __init__(self, price):
        self.price = price

items = [(Product(100), 2), (Product(50), 3)]
total = 0
for product, quantity in items:
    total += product.price * quantity
print(total)''','350\n',L43)
entry('rules-price','set_price(price)',
 'Инкапсуляция: объединяем проверку и изменение цены в методе. Отказ сохраняет старую цену.',
 'Inkapsulyatsiya: tekshiruv va narxni o‘zgartirishni metodda birlashtiramiz. Rad etilsa oldingi narx qoladi.',
 'Входные цены здесь — целые числа. Проверка положительности не проверяет все типы. Прямая запись p.price обойдёт этот метод: используем согласованный интерфейс.',
 'Kirish narxlari bu yerda butun son. Musbatlik tekshiruvi barcha turlarni tekshirmaydi. p.pricega bevosita yozish metodni chetlab o‘tadi: kelishilgan interfeysni ishlatamiz.',
 '''class Product:
    def __init__(self, price):
        self.set_price(price)

    def set_price(self, price):
        if price <= 0:
            raise ValueError("Price must be positive")
        self.price = price

p = Product(10000)
try:
    p.set_price(0)
except ValueError:
    print("ValueError")
print(p.price)''','ValueError\n10000\n',L43)
entry('rules-property','@property · @price.setter',
 'Дополнительное знакомство: чтение и запись атрибута могут вызывать методы.',
 'Qo‘shimcha tanishuv: atributni o‘qish va yozish metod chaqirishi mumkin.',
 'Внутри setter пишите self._price, иначе self.price снова вызовет setter. Подчёркивание — соглашение. В нашем магазине используется обычный set_price, property не требуется.',
 'Setter ichida self._price yozing, aks holda self.price setterni yana chaqiradi. Pastki chiziq — kelishuv. Do‘konimiz oddiy set_price ishlatadi, property shart emas.',
 '''class Product:
    def __init__(self, price):
        self.price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Price must be positive")
        self._price = value

p = Product(10000)
p.price = 12000
print(p.price)''','12000\n',L43)
entry('inheritance-parent','class Dog(Animal)',
 'Наследование: наследник использует общие поля и методы родителя: связь «является разновидностью».',
 'Vorislik: voris ota klassning umumiy maydon va metodlaridan foydalanadi: «bir turi» aloqasi.',
 'Если Dog не определяет __init__, в этом примере используется Animal.__init__. Данные сохраняются в одном объекте Dog, отдельное животное не создаётся.',
 'Dog __init__ yozmasa, bu misolda Animal.__init__ ishlaydi. Ma’lumot bitta Dogda saqlanadi, alohida hayvon yaratilmaydi.',
 '''class Animal:
    def __init__(self, name):
        self.name = name

    def sleep(self):
        return f"{self.name} sleeps"


class Dog(Animal):
    pass

rex = Dog("Rex")
print(rex.sleep())
print(isinstance(rex, Animal))''','Rex sleeps\nTrue\n',L44)
entry('inheritance-super','super().__init__(...)',
 'Наследник дополняет инициализацию родителя своими атрибутами.',
 'Voris ota sozlashini o‘z atributlari bilan to‘ldiradi.',
 'В нашей простой цепочке super вызывает подходящий метод родителя для того же объекта. self дополнительно в скобках не передаётся.',
 'Sodda zanjirimizda super o‘sha obyekt uchun mos ota metodini chaqiradi. Qavsga yana self uzatilmaydi.',
 '''class Animal:
    def __init__(self, name):
        self.name = name


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

rex = Dog("Rex", "shepherd")
print(rex.name, rex.breed)''','Rex shepherd\n',L44)
entry('inheritance-override','override · super().info()',
 'Переопределение заменяет метод или дополняет его вызовом super().',
 'Qayta yozish metodni almashtiradi yoki super() bilan to‘ldiradi.',
 'Верните результат родителя плюс своё дополнение. Переопределение в Dog не меняет метод самого Animal.',
 'Ota natijasiga o‘z qo‘shimchangizni qo‘shib qaytaring. Dogdagi qayta yozish Animalning o‘z metodini o‘zgartirmaydi.',
 '''class Animal:
    def info(self):
        return "Animal"


class Dog(Animal):
    def info(self):
        return super().info() + ": dog"

print(Animal().info())
print(Dog().info())''','Animal\nAnimal: dog\n',L44)
entry('inheritance-polymorphism','item.delivery_cost()',
 'Полиморфизм: одинаковый вызов выбирает разное поведение у разных объектов.',
 'Polimorfizm: bir xil chaqiruv turli obyektlarda turli xatti-harakatni tanlaydi.',
 'Цикл не проверяет каждый тип через if. Физическая доставка 5000, цифровая 0 — правило нашего учебного проекта, не универсальный тариф.',
 'Sikl har turni if bilan tekshirmaydi. Jismoniy yetkazish 5000, raqamli 0 — o‘quv loyihamiz qoidasi, umumiy tarif emas.',
 '''class Product:
    def delivery_cost(self):
        return 0


class PhysicalProduct(Product):
    def delivery_cost(self):
        return 5000


class DigitalProduct(Product):
    pass

for product in [PhysicalProduct(), DigitalProduct()]:
    print(product.delivery_cost())''','5000\n0\n',L44)
entry('shop-total','Cart.total()',
 'Корзина складывает стоимость каждой строки и доставку за строку.',
 'Savat har qator qiymati va qator yetkazishini qo‘shadi.',
 'В примере Product — сокращённый товар с параметром доставки для показа формулы; полные два наследника разобраны в уроке45. Вызов total не меняет список.',
 'Misoldagi Product formulani ko‘rsatish uchun yetkazish parametrli qisqa mahsulot. To‘liq ikki voris 45-darsda bor. total ro‘yxatni o‘zgartirmaydi.',
 '''class Product:
    def __init__(self, price, delivery):
        self.price = price
        self.delivery = delivery

    def delivery_cost(self):
        return self.delivery


class Cart:
    def __init__(self):
        self.items = []

    def add(self, product, quantity=1):
        if quantity < 1:
            raise ValueError("Bad count")
        self.items.append((product, quantity))

    def total(self):
        result = 0
        for product, quantity in self.items:
            result += product.price * quantity
            result += product.delivery_cost()
        return result

cart = Cart()
cart.add(Product(10000, 5000), 2)
cart.add(Product(30000, 0))
print(cart.total())
print(Cart().total())''','55000\n0\n',L45)
entry('errors-attribute','AttributeError',
 'Обращение к отсутствующему атрибуту вызывает AttributeError.',
 'Mavjud bo‘lmagan atributga murojaat AttributeError beradi.',
 'Проверьте написание, self при сохранении и вызов super().__init__ в наследнике. Не каждый объект имеет все возможные атрибуты.',
 'Imlo, saqlashdagi self va vorisdagi super().__init__ni tekshiring. Har obyektda barcha atribut bo‘lavermaydi.',
 '''class Student:
    def __init__(self, name):
        self.name = name

s = Student("Madina")
try:
    print(s.age)
except AttributeError:
    print("AttributeError")''','AttributeError\n',L41)
entry('errors-self','TypeError · self',
 'В определении обычного метода нужен параметр для автоматически переданного объекта.',
 'Oddiy metod ta’rifida avtomatik uzatilgan obyekt uchun parametr kerak.',
 'Вызов .area() передаёт объект. def area() без self не принимает этот аргумент. Исправьте на def area(self), а не на передачу self вручную при вызове.',
 '.area() chaqiruvi obyekt uzatadi. selfsiz def area() uni olmaydi. Chaqiruvda selfni qo‘lda uzatish emas, def area(self) deb tuzatish kerak.',
 '''class Rectangle:
    def area():
        return 12

try:
    print(Rectangle().area())
except TypeError:
    print("TypeError")''','TypeError\n',L42)
entry('errors-shared','grades = []',
 'Изменяемый список в теле класса может случайно стать общим для всех экземпляров.',
 'Klass tanasidagi o‘zgaruvchan ro‘yxat tasodifan barcha nusxalar uchun umumiy bo‘lishi mumkin.',
 'Этот пример намеренно ошибочен для личных оценок. append меняет найденный общий список. Исправление показано в разделе атрибутов: self.grades = [] внутри __init__.',
 'Bu misol shaxsiy baholar uchun ataylab noto‘g‘ri. append topilgan umumiy ro‘yxatni o‘zgartiradi. Tuzatish atributlar bo‘limida: __init__ ichida self.grades = [].',
 '''class Student:
    grades = []

a = Student()
b = Student()
a.grades.append(5)
print(b.grades)''','[5]\n',L42)
