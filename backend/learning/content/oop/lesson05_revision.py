"""OOP lesson 05 revision (2026-11-14): shop project texts, visuals; shop stages = class practice;
homework = simplified Library project (no ABC)."""
from .common import lesson
from .lesson45 import LESSON as OLD
from .remaining_tasks import TASKS as PDF_ALL
from .revision_common import P, revise, class_tasks_block, task

TEXTS = {
 'requirements': (P([
  'Проект: консольный магазин',
  'Сегодня собираем всё изученное в одну программу на Python (это ещё не сайт Django). Программа создаёт товары, кладёт их в корзину и считает сумму.',
  'Базы, входа, оплаты и склада нет — только классы.',
  'Результат урока: свой файл с классами `Product`, `PhysicalProduct`, `DigitalProduct` и `Cart`.']), P([
  'Loyiha: konsol do‘koni',
  'Bugun o‘rganganlarimizni bitta Python dasturiga yig‘amiz (bu hali Django sayti emas). Dastur mahsulotlar yaratadi, ularni savatga soladi va summani hisoblaydi.',
  'Baza, kirish, to‘lov va ombor yo‘q — faqat klasslar.',
  'Dars natijasi: `Product`, `PhysicalProduct`, `DigitalProduct` va `Cart` klasslari bilan o‘z faylingiz.'])),
 'rules': (P([
  'Правила магазина',
  'Цена — целое число больше 0. Количество — целое число от 1.',
  'Физический товар: доставка 5000 **за одну строку** корзины. Цифровой: 0.',
  'Один `add` — одна строка. Две книги в одной строке — одна доставка; два отдельных `add` — две доставки.',
  'Корзины независимы. Корзина видит **текущую** цену товара (хранит ссылку).']), P([
  'Do‘kon qoidalari',
  'Narx — 0 dan katta butun son. Miqdor — 1 dan boshlanadigan butun son.',
  'Jismoniy mahsulot: savatning **bitta qatori uchun** yetkazish 5000. Raqamli: 0.',
  'Bitta `add` — bitta qator. Bitta qatorda ikki kitob — bitta yetkazish; ikkita alohida `add` — ikkita yetkazish.',
  'Savatlar mustaqil. Savat mahsulotning **joriy** narxini ko‘radi (havola saqlaydi).'])),
 'responsibilities': (P([
  'Четыре класса — у каждого своя работа',
  '`Product` — имя, цена с проверкой (`set_price`), подпись (`__str__`).',
  '`PhysicalProduct` и `DigitalProduct` — наследники с разной доставкой (наследование и полиморфизм).',
  '`Cart` — список строк `(товар, количество)`, сумма и показ (композиция: корзина **имеет** товары).',
  'Нажмите на класс в схеме — увидите, за что он отвечает.']), P([
  'To‘rtta klass — har birining o‘z ishi',
  '`Product` — nom, tekshiruvli narx (`set_price`), matn (`__str__`).',
  '`PhysicalProduct` va `DigitalProduct` — yetkazishi har xil vorislar (vorislik va polimorfizm).',
  '`Cart` — `(mahsulot, miqdor)` qatorlari ro‘yxati, summa va ko‘rsatish (kompozitsiya: savat mahsulotlarga **ega**).',
  'Sxemadagi klassni bosing — u nimaga javob berishini ko‘rasiz.'])),
 'product': (P([
  'Шаг 1. Базовый товар',
  'Тот же `Product`, что в уроке 04: `__init__` сохраняет имя и вызывает `set_price`.',
  '`set_price` не пускает 0 и отрицательные цены. `__str__` возвращает подпись, `delivery_cost()` — 0.',
  'Проверьте товар отдельно, прежде чем писать корзину.']), P([
  '1-qadam. Asosiy mahsulot',
  '04-darsdagi o‘sha `Product`: `__init__` nomni saqlaydi va `set_price` ni chaqiradi.',
  '`set_price` 0 va manfiy narxlarni o‘tkazmaydi. `__str__` matnni, `delivery_cost()` — 0 ni qaytaradi.',
  'Savatni yozishdan oldin mahsulotni alohida tekshiring.']), 0),
 'types': (P([
  'Шаг 2. Наследники',
  '`PhysicalProduct` вызывает `super().__init__`, потом сохраняет вес. Доставка 5000.',
  '`DigitalProduct` своего `__init__` не пишет — хватает родительского. Доставка 0.',
  'Проверку цены и `__str__` в наследники не копируем.']), P([
  '2-qadam. Vorislar',
  '`PhysicalProduct` `super().__init__` ni chaqiradi, keyin vaznni saqlaydi. Yetkazish 5000.',
  '`DigitalProduct` o‘z `__init__` ini yozmaydi — ota-klassniki yetadi. Yetkazish 0.',
  'Narx tekshiruvi va `__str__` ni vorislarga ko‘chirmaymiz.']), 0),
 'cart-add': (P([
  'Шаг 3. Корзина и add',
  '`self.items = []` в `__init__` — у каждой корзины свой список.',
  '`add(product, quantity=1)` сначала проверяет количество, потом добавляет пару `(product, quantity)`. При ошибке список не меняется.',
  'В списке лежит **ссылка** на товар, не копия.']), P([
  '3-qadam. Savat va add',
  '`__init__` dagi `self.items = []` — har bir savatning o‘z ro‘yxati.',
  '`add(product, quantity=1)` avval miqdorni tekshiradi, keyin `(product, quantity)` juftini qo‘shadi. Xato bo‘lsa ro‘yxat o‘zgarmaydi.',
  'Ro‘yxatda mahsulotga **havola** turadi, nusxa emas.']), 0),
 'total': (P([
  'Шаг 4. Сумма без проверки типа',
  '`total()` проходит по парам: `product.price * quantity` плюс `product.delivery_cost()` один раз за строку.',
  'Здесь нет `if PhysicalProduct` — доставку выбирает сам объект (полиморфизм).',
  '`return` отдаёт число. Пустая корзина — 0.']), P([
  '4-qadam. Tur tekshiruvisiz summa',
  '`total()` juftlarni aylanadi: `product.price * quantity` va har qatorga bir marta `product.delivery_cost()`.',
  'Bu yerda `if PhysicalProduct` yo‘q — yetkazishni obyektning o‘zi tanlaydi (polimorfizm).',
  '`return` sonni qaytaradi. Bo‘sh savat — 0.']), 0),
 'manual-total': (P([
  'Посчитаем до запуска',
  'Книга: 10000 × 2 = 20000, плюс одна доставка 5000 → 25000.',
  'Курс: 30000 × 1 = 30000, доставка 0.',
  'Вместе: 55000.',
  'Получили 60000? Доставку книги умножили на 2. Получили 50000? Доставку забыли.',
  'Соберите корзину в схеме и сверьте сумму.']), P([
  'Ishga tushirishdan oldin hisoblaymiz',
  'Kitob: 10000 × 2 = 20000, yana bitta yetkazish 5000 → 25000.',
  'Kurs: 30000 × 1 = 30000, yetkazish 0.',
  'Hammasi: 55000.',
  '60000 chiqdimi? Kitob yetkazishini 2 ga ko‘paytirgansiz. 50000 chiqdimi? Yetkazishni unutgansiz.',
  'Sxemada savat yig‘ing va summani solishtiring.'])),
 'show': (P([
  'Шаг 5. Показываем корзину',
  '`if not self.items` — корзина пуста: печатаем сообщение и выходим через `return`.',
  'В цикле `{product}` использует уже готовый `__str__` товара.',
  'Последняя строка вызывает `self.total()` — формулу не повторяем.']), P([
  '5-qadam. Savatni ko‘rsatamiz',
  '`if not self.items` — savat bo‘sh: xabar chiqaramiz va `return` bilan chiqamiz.',
  'Siklda `{product}` mahsulotning tayyor `__str__` idan foydalanadi.',
  'Oxirgi qator `self.total()` ni chaqiradi — formulani takrorlamaymiz.']), 0),
 'full-program': (P([
  'Вся программа',
  'Все четыре класса в одном файле: сначала товары, потом корзина, потом создание объектов.',
  'Найдите в коде: один общий `__str__`, два метода доставки, свой список у корзины, проверку до `append`, `return` числа и отдельную печать.']), P([
  'Butun dastur',
  'To‘rtta klass bitta faylda: avval mahsulotlar, keyin savat, keyin obyektlar yaratish.',
  'Koddan toping: bitta umumiy `__str__`, ikkita yetkazish metodi, savatning o‘z ro‘yxati, `append` dan oldingi tekshiruv, sonni `return` qilish va alohida chop etish.']), 0),
 'validation': (P([
  'Ошибка не должна портить данные',
  '`set_price(0)` отклонён — у книги осталось 10000.',
  '`cart.add(book, 0)` отклонён до добавления — корзина пустая.',
  'Цену проверяет `Product`, количество — `Cart`: у каждого класса своя проверка.']), P([
  'Xato ma’lumotni buzmasligi kerak',
  '`set_price(0)` rad etildi — kitobda 10000 qoldi.',
  '`cart.add(book, 0)` qo‘shishdan oldin rad etildi — savat bo‘sh.',
  'Narxni `Product`, miqdorni — `Cart` tekshiradi: har bir klassning o‘z tekshiruvi.']), 0),
 'independence': (P([
  'Две корзины независимы',
  '`first` и `second` — разные корзины со своими списками.',
  'Но `first` хранит ссылку на `book`: после `book.set_price(12000)` сумма пересчитывается: 2 × 12000 + 5000 = 29000.']), P([
  'Ikki savat mustaqil',
  '`first` va `second` — o‘z ro‘yxatlari bor turli savatlar.',
  'Lekin `first` `book` ga havola saqlaydi: `book.set_price(12000)` dan keyin summa qayta hisoblanadi: 2 × 12000 + 5000 = 29000.']), 0),
 'trace': (P([
  'Корзина по шагам',
  'Доставка за строку, отдельная вторая корзина и новая цена по ссылке — шаг за шагом.']), P([
  'Savat qadamma-qadam',
  'Qator uchun yetkazish, alohida ikkinchi savat va havola orqali yangi narx — qadamma-qadam.'])),
 'repeat-row': (P([
  'Одна строка или две',
  '`add(book, 2)` — одна строка, две книги, одна доставка: 25000.',
  'Два раза `add(book)` — две строки по 15000: 30000.',
  'Одинаковые товары мы не объединяем — так записано в правилах.']), P([
  'Bitta qator yoki ikkita',
  '`add(book, 2)` — bitta qator, ikki kitob, bitta yetkazish: 25000.',
  'Ikki marta `add(book)` — 15000 dan ikki qator: 30000.',
  'Bir xil mahsulotlarni birlashtirmaymiz — qoidalarda shunday yozilgan.']), 0),
 'acceptance': (P([
  'Самопроверка',
  'Проверьте: подписи через `__str__`; пустая корзина — 0; количество 0 отклоняется; две корзины не смешиваются; повторный `total()` ничего не меняет; цифровая доставка — 0.',
  'Дальше — вкладка «Практика»: собираем магазин по этапам на уроке.']), P([
  'O‘zini tekshirish',
  'Tekshiring: matnlar `__str__` orqali; bo‘sh savat — 0; 0 miqdor rad etiladi; ikki savat aralashmaydi; qayta `total()` hech narsani o‘zgartirmaydi; raqamli yetkazish — 0.',
  'Keyin — «Mashq» bo‘limi: darsda do‘konni bosqichma-bosqich yig‘amiz.'])),
 'django-bridge': (P([
  'Дальше — Django',
  'В магазине мы научились раскладывать данные и действия по классам. В Django к этому добавятся страницы, база данных, формы и админ-панель.',
  'Модели Django — это тоже классы с атрибутами, методами и `__str__`. Знания ООП помогут их читать.']), P([
  'Keyin — Django',
  'Do‘konda ma’lumot va amallarni klasslarga ajratishni o‘rgandik. Django da bunga sahifalar, ma’lumotlar bazasi, formalar va admin-panel qo‘shiladi.',
  'Django modellari ham atributlar, metodlar va `__str__` li klasslar. OOP bilimi ularni o‘qishga yordam beradi.'])),
}
VISUALS = {'responsibilities': 'classes-map', 'manual-total': 'cart'}

PRACTICE_SLUG = 'oop-practice-05'
CLASS_TASKS = class_tasks_block(PRACTICE_SLUG,
 ['1. **Этап 1** — свои товары: `Product` и два наследника.', '2. **Этап 2** — корзина считает сумму.', '3. **Этап 3** — полный магазин с `show()`.'],
 ['1. **1-bosqich** — o‘z mahsulotlaringiz: `Product` va ikki voris.', '2. **2-bosqich** — savat summani hisoblaydi.', '3. **3-bosqich** — `show()` bilan to‘liq do‘kon.'])

LESSON = lesson(45, 'oop-shop-project', 'Практикум: консольный магазин', 'Amaliy loyiha: konsol do‘koni',
 'Собираем изученные классы в одну программу: товары, наследники и корзина.',
 'O‘rganilgan klasslarni bitta dasturga yig‘amiz: mahsulotlar, vorislar va savat.',
 'Уроки 01–04: __str__, проверка цены, композиция, кортежи, наследование, super, полиморфизм.',
 '01–04-darslar: __str__, narx tekshiruvi, kompozitsiya, kortej, vorislik, super, polimorfizm.',
 'Самостоятельно написать 4 класса; проверить корзины и сумму; объяснить доставку за строку и ссылки.',
 '4 ta klassni mustaqil yozish; savat va summani tekshirish; qator uchun yetkazish va havolalarni tushuntirish.',
 revise(OLD['blocks'], TEXTS, visuals=VISUALS, extra=[CLASS_TASKS]))

_by = {t['key']: t for t in PDF_ALL[45]}
def _sol(k): return _by[k]['solution'] + '\n\n' + _by[k]['check']
PRACTICE_TITLE = ('45 урок — практика в классе', '45-dars — sinfdagi mashq')
PRACTICE_SUMMARY = ('Магазин по этапам: товары, корзина, полная программа.', 'Bosqichma-bosqich do‘kon: mahsulotlar, savat, to‘liq dastur.')
PRACTICE = [
 task('products', ('Этап 1. Товары', '1-bosqich. Mahsulotlar'),
  'Напишите `Product` (имя, цена с проверкой в `set_price`, `__str__`, `delivery_cost()` = 0), `PhysicalProduct` (вес через `super`, доставка 5000) и `DigitalProduct` (доставка 0). Проверьте товары до того, как писать корзину.',
  '`Product` (nom, `set_price` da tekshiriladigan narx, `__str__`, `delivery_cost()` = 0), `PhysicalProduct` (`super` orqali vazn, yetkazish 5000) va `DigitalProduct` (yetkazish 0) ni yozing. Savatni yozishdan oldin mahsulotlarni tekshiring.',
  _by['products']['check'], _sol('products'), _by['products']['output'],
  hint=('Помощь: порядок — `Product` → `PhysicalProduct(Product)` с `super` → `DigitalProduct(Product)`. Цена проверяется до записи.', 'Yordam: tartib — `Product` → `super` li `PhysicalProduct(Product)` → `DigitalProduct(Product)`. Narx yozishdan oldin tekshiriladi.'), starter=_by['products']['starter']),
 task('cart', ('Этап 2. Корзина считает сумму', '2-bosqich. Savat summani hisoblaydi'),
  'Возьмите классы товаров из этапа 1 и добавьте `Cart` со своим списком `items`. `add(product, quantity=1)`: количество меньше 1 — `ValueError` до добавления. `total()` возвращает сумму `цена × количество` плюс доставку один раз за строку. Пустая корзина — 0.',
  '1-bosqichdagi mahsulot klasslarini olib, o‘z `items` ro‘yxati bor `Cart` ni qo‘shing. `add(product, quantity=1)`: miqdor 1 dan kam bo‘lsa — qo‘shishdan oldin `ValueError`. `total()` `narx × miqdor` summasini va har qatorga bir marta yetkazishni qaytaradi. Bo‘sh savat — 0.',
  _by['cart']['check'], _sol('cart'), _by['cart']['output']),
 task('shop', ('Этап 3. Полный магазин', '3-bosqich. To‘liq do‘kon'),
  'Добавьте `Cart.show()`. Пустая корзина печатает `Cart is empty`. Иначе для каждой строки: подпись товара, `x Количество`, `delivery: Стоимость UZS`, а в конце `Total: Сумма UZS`. `show()` вызывает `self.total()`.',
  '`Cart.show()` ni qo‘shing. Bo‘sh savat `Cart is empty` ni chiqaradi. Aks holda har bir qator uchun: mahsulot matni, `x Miqdor`, `delivery: Narx UZS`, oxirida esa `Total: Summa UZS`. `show()` `self.total()` ni chaqiradi.',
  _by['shop']['check'], _sol('shop'), _by['shop']['output']),
]

HOMEWORK_SLUG = 'oop-lesson-45-tasks'
HOMEWORK_TITLE = ('45 урок — задачи', '45-dars — masalalar')
HOMEWORK_SUMMARY = ('Домашний проект «Библиотека» в три этапа: книга, читатели, библиотека.', '«Kutubxona» uy loyihasi uch bosqichda: kitob, kitobxonlar, kutubxona.')
BOOK = '''class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

    def __str__(self):
        text = f"«{self.title}», {self.author}"
        if not self.is_available:
            text += " (taken)"
        return text'''
READERS = '''class Reader:
    def __init__(self, name):
        self.name = name
        self.books = []

    def max_books(self):
        return 2

    def can_take(self):
        return len(self.books) < self.max_books()


class Teacher(Reader):
    def max_books(self):
        return 5'''
LIBRARY = '''class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def give(self, book, reader):
        if not book.is_available:
            print("Book is taken")
            return
        if not reader.can_take():
            print("Limit reached")
            return
        book.is_available = False
        reader.books.append(book)

    def return_book(self, book, reader):
        reader.books.remove(book)
        book.is_available = True

    def show(self):
        for book in self.books:
            if book.is_available:
                print(book)'''
BOOK_CHECK = '''b = Book("Little Prince", "Antoine")
print(b)
print(b.is_available)
b.is_available = False
print(b)'''
READERS_CHECK = '''ali = Reader("Ali")
madina = Teacher("Madina")
print(ali.max_books(), madina.max_books())
ali.books.append(Book("A", "X"))
ali.books.append(Book("B", "Y"))
print(ali.can_take(), madina.can_take())
print(len(Reader("Timur").books))'''
LIBRARY_CHECK = '''lib = Library()
b1 = Book("Little Prince", "Antoine")
b2 = Book("Python Basics", "Guido")
b3 = Book("Algorithms", "Knuth")
for book in [b1, b2, b3]:
    lib.add_book(book)
ali = Reader("Ali")
madina = Teacher("Madina")
lib.give(b1, ali)
lib.give(b1, madina)
lib.give(b2, ali)
lib.give(b3, ali)
lib.show()
print(b1)
lib.return_book(b1, ali)
lib.show()
print(len(ali.books))'''
# 2026-12-01 (owner): step-by-step statements in words and terms, no ready code.
HOMEWORK = [
 task('book', ('Этап 1. Книга', '1-bosqich. Kitob'),
  'Начинаем проект «Библиотека». Здесь нужен один класс — `Book` (книга).\n\n'
  '1. Создайте класс `Book`. При создании объект получает два значения: название `title` и автора `author`. Сохраните их в атрибуты с такими же названиями.\n\n'
  '2. Добавьте каждому объекту атрибут `is_available` со значением `True` (книга свободна). Его не передают при создании — каждая новая книга сразу свободна.\n\n'
  '3. Метод `__str__` возвращает строку вида `«Название», Автор` — например, `«Little Prince», Antoine`.\n\n'
  '4. Если атрибут `is_available` равен `False` (книгу взяли), в конец строки добавьте ` (taken)`.',
  '«Kutubxona» loyihasini boshlaymiz. Bu yerda bitta klass kerak — `Book` (kitob).\n\n'
  '1. `Book` klassini yarating. Yaratilganda obyekt ikkita qiymat oladi: nom `title` va muallif `author`. Ularni xuddi shunday nomli atributlarga saqlang.\n\n'
  '2. Har bir obyektga `True` qiymatli `is_available` atributini qo‘shing (kitob bo‘sh). U yaratishda berilmaydi — har bir yangi kitob darhol bo‘sh.\n\n'
  '3. `__str__` metodi `«Nom», Muallif` ko‘rinishidagi satrni qaytaradi — masalan, `«Little Prince», Antoine`.\n\n'
  '4. Agar `is_available` atributi `False` bo‘lsa (kitob olingan), satr oxiriga ` (taken)` qo‘shing.',
  BOOK_CHECK, BOOK + '\n\n' + BOOK_CHECK, '«Little Prince», Antoine\nTrue\n«Little Prince», Antoine (taken)\n',
  hint=('Помощь: `is_available` задаётся в `__init__` сразу, без параметра. В `__str__` сначала соберите строку, потом проверьте атрибут через `if` и верните результат.',
        'Yordam: `is_available` `__init__` ichida darhol, parametrsiz beriladi. `__str__` ichida avval satrni yig‘ing, keyin atributni `if` bilan tekshiring va natijani qaytaring.')),
 task('readers', ('Этап 2. Читатели', '2-bosqich. Kitobxonlar'),
  'Обычный читатель может держать у себя 2 книги, учитель — 5.\n\n'
  '1. Скопируйте класс `Book` из этапа 1.\n\n'
  '2. Создайте класс `Reader`. При создании объект получает имя `name` — сохраните его в атрибут. Также создайте для каждого объекта пустой список с названием `books` — здесь будут книги читателя.\n\n'
  '3. Метод `max_books` возвращает `2` — столько книг можно держать одновременно.\n\n'
  '4. Метод `can_take` возвращает `True`, если книг в списке `books` меньше, чем возвращает метод `max_books`; иначе — `False`.\n\n'
  '5. Создайте класс `Teacher`, который наследует `Reader`. Переопределите в нём только метод `max_books` — пусть возвращает `5`. `can_take` писать заново не нужно.',
  'Oddiy kitobxon o‘zida 2 ta kitob saqlashi mumkin, o‘qituvchi — 5 ta.\n\n'
  '1. 1-bosqichdagi `Book` klassini ko‘chiring.\n\n'
  '2. `Reader` klassini yarating. Yaratilganda obyekt `name` ismini oladi — uni atributga saqlang. Shuningdek, har bir obyekt uchun `books` nomli bo‘sh ro‘yxat yarating — bu yerda kitobxonning kitoblari bo‘ladi.\n\n'
  '3. `max_books` metodi `2` ni qaytaradi — bir vaqtda shuncha kitob saqlash mumkin.\n\n'
  '4. `can_take` metodi `books` ro‘yxatidagi kitoblar `max_books` metodi qaytargan sondan kam bo‘lsa `True`, aks holda `False` qaytaradi.\n\n'
  '5. `Reader` dan meros oladigan `Teacher` klassini yarating. Unda faqat `max_books` metodini qayta yozing — `5` qaytarsin. `can_take` ni qaytadan yozish shart emas.',
  READERS_CHECK, BOOK + '\n\n\n' + READERS + '\n\n' + READERS_CHECK, '2 5\nFalse True\n0\n',
  hint=('Помощь: в `can_take` вызывайте метод `max_books` через `self` — тогда учитель сам получит свой лимит. Количество элементов в списке даёт `len`.',
        'Yordam: `can_take` ichida `max_books` metodini `self` orqali chaqiring — shunda o‘qituvchi o‘z limitini o‘zi oladi. Ro‘yxatdagi elementlar sonini `len` beradi.')),
 task('library', ('Этап 3. Библиотека', '3-bosqich. Kutubxona'),
  'Библиотека хранит книги, выдаёт их читателям и принимает обратно.\n\n'
  '1. Скопируйте классы `Book`, `Reader` и `Teacher` из этапов 1–2.\n\n'
  '2. Создайте класс `Library`. Создайте для каждого объекта пустой список с названием `books` — это все книги библиотеки.\n\n'
  '3. Метод `add_book` получает книгу и добавляет её в список `books`.\n\n'
  '4. Метод `give` получает книгу и читателя. Проверьте по порядку:\n\n'
  '— книга занята → напечатайте `Book is taken` и выйдите из метода;\n\n'
  '— читатель не может взять ещё книгу (используйте его метод `can_take`) → напечатайте `Limit reached` и выйдите из метода;\n\n'
  '— иначе отметьте книгу как занятую и добавьте её в список книг читателя.\n\n'
  '5. Метод `return_book` получает книгу и читателя: уберите книгу из списка читателя и снова сделайте её свободной.\n\n'
  '6. Метод `show` печатает только свободные книги.',
  'Kutubxona kitoblarni saqlaydi, ularni kitobxonlarga beradi va qaytarib oladi.\n\n'
  '1. 1–2-bosqichlardagi `Book`, `Reader` va `Teacher` klasslarini ko‘chiring.\n\n'
  '2. `Library` klassini yarating. Har bir obyekt uchun `books` nomli bo‘sh ro‘yxat yarating — bu kutubxonaning barcha kitoblari.\n\n'
  '3. `add_book` metodi kitobni oladi va uni `books` ro‘yxatiga qo‘shadi.\n\n'
  '4. `give` metodi kitob va kitobxonni oladi. Tartib bilan tekshiring:\n\n'
  '— kitob band → `Book is taken` ni chiqaring va metoddan chiqing;\n\n'
  '— kitobxon yana kitob ololmaydi (uning `can_take` metodidan foydalaning) → `Limit reached` ni chiqaring va metoddan chiqing;\n\n'
  '— aks holda kitobni band deb belgilang va kitobxonning kitoblar ro‘yxatiga qo‘shing.\n\n'
  '5. `return_book` metodi kitob va kitobxonni oladi: kitobni kitobxon ro‘yxatidan olib tashlang va yana bo‘sh qiling.\n\n'
  '6. `show` metodi faqat bo‘sh kitoblarni chiqaradi.',
  LIBRARY_CHECK, BOOK + '\n\n\n' + READERS + '\n\n\n' + LIBRARY + '\n\n' + LIBRARY_CHECK,
  'Book is taken\nLimit reached\n«Algorithms», Knuth\n«Little Prince», Antoine (taken)\n«Little Prince», Antoine\n«Algorithms», Knuth\n1\n',
  hint=('Помощь: композиция — библиотека и читатель хранят объекты книг в своих списках. Выйти из метода раньше — `return`. Убрать элемент из списка — метод списка `remove`.',
        'Yordam: kompozitsiya — kutubxona va kitobxon kitob obyektlarini o‘z ro‘yxatlarida saqlaydi. Metoddan oldinroq chiqish — `return`. Ro‘yxatdan elementni olib tashlash — ro‘yxatning `remove` metodi.')),
]
