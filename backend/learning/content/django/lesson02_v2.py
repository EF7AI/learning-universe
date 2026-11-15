"""Django 02 rewritten 2026-11-15 in the owner's style (HTML/CSS notes format).

Source: UZ deck django-it1-02 (project files → MVT → database/ORM → app → startapp →
INSTALLED_APPS → view → template → TEMPLATES DIRS → urls.py → result → homework «3 projects»).
Decisions (explained to the owner in the report):
- one templates/ folder in the project root + 'DIRS': [BASE_DIR / 'templates'] (as in the deck's settings);
  blog/templates is shown only as the second way in the 'templates-where' visual;
- urls: from blog.views import home + path('', home) exactly as in the deck (include() comes later);
- 'blog' in INSTALLED_APPS: the page works without it (checked) — said honestly, needed from lesson 03 (models);
- a second page path('about/', about) is added: it shows the 3-step pattern «function → template → path».
Two sessions per topic (owner, 2026-11-15): Практика = session 1 with the teacher, «Практикум» = session 2 alone.
All code was run on Django 6.1.3 / uv 0.12 (macOS) on 2026-11-15: pages, 404, TemplateDoesNotExist, ModuleNotFoundError.
"""
from .lesson01_v2 import s

SLUG = 'django-02-project-app'
PRACTICE_SLUG = 'django-practice-02'
HOMEWORK_SLUG = 'django-lesson-02-tasks'

RECAP = '''mkdir learning_blog
cd learning_blog
uv venv
source .venv/bin/activate
uv pip install django
django-admin startproject config .
python manage.py runserver'''
RECAP_WIN = RECAP.replace('source .venv/bin/activate', '.venv\\Scripts\\activate')

VIEWS = '''from django.shortcuts import render


def home(request):
    return render(request, 'home.html')'''

HOME_HTML = '''<h1>Hello, Django!</h1>
<p>This is my first template.</p>'''

URLS = '''from django.contrib import admin
from django.urls import path
from blog.views import home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
]'''

VIEWS_ABOUT = VIEWS + '''


def about(request):
    return render(request, 'about.html')'''

ABOUT_HTML = '''<h1>About me</h1>
<p>I am learning Django.</p>'''

URLS_ABOUT = '''from django.contrib import admin
from django.urls import path
from blog.views import home, about

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('about/', about),
]'''

INSTALLED = '''INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'blog',
]'''

TEMPLATES = '''TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        ...
    },
]'''

RUN_LOG = '''Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
[15/Nov/2026 10:00:00] "GET / HTTP/1.1" 200 58'''

INFO = dict(
    ru=dict(title='02 · Первое приложение: app, view, template и url',
            summary='Как Django собирает страницу (MVT), что такое база данных, проект и приложение. Создаём приложение blog и свою первую страницу: view → шаблон → адрес.',
            prerequisites='Урок 01: окружение uv venv, активация, проект config, runserver. HTML: заголовки и абзацы. Python: функции и import.',
            objectives='Объяснить MVT и разницу между проектом и приложением; создать приложение startapp; написать view с render; создать шаблон в папке templates; подключить адрес в config/urls.py и открыть свою страницу.'),
    uz=dict(title='02 · Birinchi ilova: app, view, template va url',
            summary='Django sahifani qanday yig‘adi (MVT), maʼlumotlar bazasi, loyiha va ilova nima. blog ilovasini va o‘zimizning birinchi sahifani yaratamiz: view → shablon → manzil.',
            prerequisites='01-dars: uv venv muhiti, faollashtirish, config loyihasi, runserver. HTML: sarlavha va abzatslar. Python: funksiyalar va import.',
            objectives='MVT va loyiha bilan ilova farqini tushuntirish; startapp bilan ilova yaratish; render bilan view yozish; templates papkasida shablon yaratish; config/urls.py da manzilni ulash va o‘z sahifangizni ochish.'),
)

BLOCKS = [
 s('recap', 'code',
   'Повторим: новый проект за 7 команд\n'
   'Каждый новый проект начинается одинаково: **папка** → **окружение** `uv venv` → **активация** (в начале строки появилось `(learning_blog)`) → `uv pip install django` → **проект** `startproject config .` → **сервер** `runserver`.\n'
   'Сегодня продолжаем проект `learning_blog` из урока 01. Если он у вас уже есть — команды заново не пишите: откройте папку в VS Code, активируйте окружение и запустите сервер.\n'
   'Запомните: в новом терминале первым делом активация, иначе `No module named django`.',
   'Takrorlaymiz: 7 ta buyruqda yangi loyiha\n'
   'Har bir yangi loyiha bir xil boshlanadi: **papka** → `uv venv` **muhiti** → **faollashtirish** (qator boshida `(learning_blog)` paydo bo‘ldi) → `uv pip install django` → `startproject config .` **loyihasi** → `runserver` **serveri**.\n'
   'Bugun 01-darsdagi `learning_blog` loyihasini davom ettiramiz. U sizda bor bo‘lsa — buyruqlarni qaytadan yozmang: papkani VS Code da oching, muhitni faollashtiring va serverni ishga tushiring.\n'
   'Eslab qoling: yangi terminalda birinchi navbatda faollashtirish, aks holda `No module named django`.',
   RECAP, file='Терминал · macOS', alt_code=RECAP_WIN, alt_file='PowerShell · Windows'),
 s('mvt', 'concept',
   'MVT: как Django собирает страницу\n'
   '**MVT** (Model – View – Template) — три части кода на Django. В уроке 01 мы назвали их MTV на примере кафе — это то же самое, просто другой порядок букв.\n'
   '**Model** (данные из базы), **View** (функция-логика: решает, что показать), **Template** (HTML-шаблон: как это выглядит). Адрес страницы связывает с нужной функцией файл `urls.py`.\n'
   'Нажимайте «Следующий шаг» и проследите путь запроса. Запомните: View — главный, он берёт данные у Model и отдаёт их в Template. Сегодня страница без данных из базы, Model подключим в уроке 03.',
   'MVT: Django sahifani qanday yig‘adi\n'
   '**MVT** (Model – View – Template) — Django dagi kodning uch qismi. 01-darsda kafe misolida ularni MTV deb atadik — bu aynan o‘sha, faqat harflar tartibi boshqa.\n'
   '**Model** (bazadagi maʼlumotlar), **View** (mantiq-funksiya: nimani ko‘rsatishni hal qiladi), **Template** (HTML shablon: qanday ko‘rinishi). Sahifa manzilini kerakli funksiya bilan `urls.py` fayli bog‘laydi.\n'
   '«Keyingi qadam» ni bosing va so‘rov yo‘lini kuzating. Eslab qoling: View — asosiysi, u Model dan maʼlumot olib, Template ga beradi. Bugungi sahifa bazadagi maʼlumotsiz, Model ni 03-darsda ulaymiz.',
   visual='mvt-flow'),
 s('database', 'explanation',
   'База данных и ORM\n'
   '**База данных** (хранилище записей) — место, где сайт хранит данные по порядку и быстро их находит. Например, в базе Instagram лежат пользователи, посты, комментарии и лайки.\n'
   'Обычно с базой говорят на языке **SQL**. В Django есть **ORM** (работа с базой командами Python, без SQL): мы пишем Python, а Django сам переводит его в SQL.\n'
   'Запомните: база хранит данные → Model описывает, какие данные хранить → ORM даёт работать с ними на Python. Писать модели будем в уроке 03.',
   'Maʼlumotlar bazasi va ORM\n'
   '**Maʼlumotlar bazasi** (yozuvlar ombori) — sayt maʼlumotlarni tartib bilan saqlaydigan va tez topadigan joy. Masalan, Instagram bazasida foydalanuvchilar, postlar, izohlar va layklar saqlanadi.\n'
   'Odatda baza bilan **SQL** tilida gaplashiladi. Django da **ORM** (baza bilan SQL siz, Python buyruqlari orqali ishlash) bor: biz Python yozamiz, Django uni o‘zi SQL ga o‘giradi.\n'
   'Eslab qoling: baza maʼlumotni saqlaydi → Model qanday maʼlumot saqlashni tasvirlaydi → ORM ular bilan Python da ishlash imkonini beradi. Modellarni 03-darsda yozamiz.'),
 s('project-app', 'concept',
   'Проект и приложение\n'
   '**Проект** (project — весь сайт) — у нас это папка `config`: общие настройки `settings.py` и общий список адресов `urls.py`. Проект один.\n'
   '**Приложение** (app — одна часть сайта) — папка с кодом одного раздела: блог, пользователи, магазин, заказы. Приложений может быть много, и все они подключаются к проекту.\n'
   'Нажмите на приложения в схеме. Запомните: проект — это весь сайт, приложение — один его раздел. Сайт делят на части, чтобы каждая была небольшой и понятной.',
   'Loyiha va ilova\n'
   '**Loyiha** (project — butun sayt) — bizda bu `config` papkasi: umumiy `settings.py` sozlamalari va umumiy `urls.py` manzillar ro‘yxati. Loyiha bitta.\n'
   '**Ilova** (app — saytning bitta qismi) — bitta bo‘lim kodi turgan papka: blog, foydalanuvchilar, do‘kon, buyurtmalar. Ilovalar ko‘p bo‘lishi mumkin va ularning hammasi loyihaga ulanadi.\n'
   'Sxemadagi ilovalarni bosing. Eslab qoling: loyiha — butun sayt, ilova — uning bitta bo‘limi. Sayt har bir qismi kichik va tushunarli bo‘lishi uchun bo‘laklarga bo‘linadi.',
   visual='project-apps'),
 s('startapp', 'code',
   'Создаём приложение: startapp blog\n'
   'Остановите сервер (**Ctrl + C**) и в той же папке, где лежит `manage.py`, выполните `python manage.py startapp blog`. `blog` — имя приложения, его выбираем сами.\n'
   'Рядом с `config` появилась папка `blog` с готовыми файлами. Сегодня работаем только с `views.py`. Нажмите на файлы в схеме — для каждого написано, когда он понадобится.\n'
   'Запомните: `startproject` — один раз на проект, `startapp` — на каждое новое приложение.',
   'Ilova yaratamiz: startapp blog\n'
   'Serverni to‘xtating (**Ctrl + C**) va `manage.py` turgan papkaning o‘zida `python manage.py startapp blog` ni bajaring. `blog` — ilova nomi, uni o‘zimiz tanlaymiz.\n'
   '`config` yonida tayyor fayllari bor `blog` papkasi paydo bo‘ldi. Bugun faqat `views.py` bilan ishlaymiz. Sxemadagi fayllarni bosing — har biri qachon kerak bo‘lishi yozilgan.\n'
   'Eslab qoling: `startproject` — loyihaga bir marta, `startapp` — har bir yangi ilovaga.',
   'python manage.py startapp blog', file='Терминал · (learning_blog)', visual='startapp-files'),
 s('installed-apps', 'code',
   'Подключаем приложение: INSTALLED_APPS\n'
   '**INSTALLED_APPS** (список подключённых приложений) — находится в `config/settings.py`. Первые шесть строк — приложения самого Django (админка, пользователи и другие). В конец списка добавляем своё: `\'blog\',`.\n'
   'Честно: сегодняшняя страница откроется и без этой строки. Но в уроке 03 без неё Django не увидит модели приложения. Поэтому подключаем сразу после `startapp`.\n'
   'Запомните: создали приложение → сразу добавили его имя в `INSTALLED_APPS`. Не забудьте кавычки и запятую.',
   'Ilovani ulaymiz: INSTALLED_APPS\n'
   '**INSTALLED_APPS** (ulangan ilovalar ro‘yxati) — `config/settings.py` da joylashgan. Birinchi oltita qator — Django ning o‘z ilovalari (admin panel, foydalanuvchilar va boshqalar). Ro‘yxat oxiriga o‘zimiznikini qo‘shamiz: `\'blog\',`.\n'
   'Rostini aytsak: bugungi sahifa bu qatorsiz ham ochiladi. Lekin 03-darsda usiz Django ilova modellarini ko‘rmaydi. Shuning uchun `startapp` dan keyin darhol ulaymiz.\n'
   'Eslab qoling: ilova yaratdik → darhol nomini `INSTALLED_APPS` ga qo‘shdik. Qo‘shtirnoq va vergulni unutmang.',
   INSTALLED, file='config/settings.py'),
 s('view', 'code',
   'View: функция, которая отвечает\n'
   '**View** (функция-ответ) — обычная функция Python в файле `blog/views.py`. Django вызывает её, когда пользователь открыл адрес.\n'
   '`from django.shortcuts import render` — берём готовую функцию **render** (собрать страницу из шаблона). `def home(request):` — наша функция; **request** (запрос браузера) Django передаёт сам, он всегда первый параметр.\n'
   '`return render(request, \'home.html\')` — «возьми шаблон `home.html` и отправь его браузеру». Запомните: view всегда возвращает ответ через `return`. Без `return` будет ошибка.',
   'View: javob beradigan funksiya\n'
   '**View** (javob-funksiya) — `blog/views.py` faylidagi oddiy Python funksiyasi. Foydalanuvchi manzilni ochganda Django uni chaqiradi.\n'
   '`from django.shortcuts import render` — tayyor **render** (shablondan sahifa yig‘ish) funksiyasini olamiz. `def home(request):` — bizning funksiya; **request** (brauzer so‘rovi) ni Django o‘zi beradi, u doim birinchi parametr.\n'
   '`return render(request, \'home.html\')` — «`home.html` shablonini olib, brauzerga yubor». Eslab qoling: view javobni doim `return` orqali qaytaradi. `return` siz xato bo‘ladi.',
   VIEWS, file='blog/views.py'),
 s('template', 'code',
   'Template: HTML-страница\n'
   '**Шаблон** (template — HTML-файл страницы) — обычный HTML, который вы уже умеете писать.\n'
   'В корне проекта, рядом с `manage.py`, создайте папку `templates`, а в ней файл `home.html`. Это имя мы написали в `render(request, \'home.html\')` — имена должны совпадать буква в букву.\n'
   'Запомните: view говорит, **какой** шаблон показать, а шаблон — **как** выглядит страница.',
   'Template: HTML sahifa\n'
   '**Shablon** (template — sahifaning HTML fayli) — siz yozishni allaqachon biladigan oddiy HTML.\n'
   'Loyiha ildizida, `manage.py` yonida `templates` papkasini, uning ichida `home.html` faylini yarating. Bu nomni `render(request, \'home.html\')` da yozdik — nomlar harfma-harf mos bo‘lishi kerak.\n'
   'Eslab qoling: view **qaysi** shablonni ko‘rsatishni aytadi, shablon esa sahifa **qanday** ko‘rinishini.',
   HOME_HTML, file='templates/home.html'),
 s('dirs', 'code',
   'Где Django ищет шаблоны: DIRS\n'
   'Сам Django не знает про нашу папку `templates` в корне. Нужно сказать ему в `config/settings.py`: найдите список **TEMPLATES** и в строке `\'DIRS\': []` впишите путь `BASE_DIR / \'templates\'`.\n'
   '**BASE_DIR** (папка проекта — та, где лежит `manage.py`). Получается «ищи шаблоны в папке templates рядом с manage.py». Остальные строки не трогаем.\n'
   'В схеме сравните два способа. Мы держим все шаблоны в одной папке — так проще найти любую страницу, и в уроке 04 там же сделаем общий шаблон для всех страниц. Запомните: забыли `DIRS` — будет ошибка `TemplateDoesNotExist`.',
   'Django shablonlarni qayerdan qidiradi: DIRS\n'
   'Django ildizdagi `templates` papkamiz haqida o‘zi bilmaydi. Unga `config/settings.py` da aytish kerak: **TEMPLATES** ro‘yxatini toping va `\'DIRS\': []` qatoriga `BASE_DIR / \'templates\'` yo‘lini yozing.\n'
   '**BASE_DIR** (loyiha papkasi — `manage.py` turgan papka). Natijada: «shablonlarni manage.py yonidagi templates papkasidan qidir». Qolgan qatorlarga tegmaymiz.\n'
   'Sxemada ikki usulni solishtiring. Biz hamma shablonlarni bitta papkada saqlaymiz — istalgan sahifani topish oson, 04-darsda esa o‘sha yerda hamma sahifalar uchun umumiy shablon yaratamiz. Eslab qoling: `DIRS` unutilsa — `TemplateDoesNotExist` xatosi.',
   TEMPLATES, file='config/settings.py', visual='templates-where'),
 s('urls', 'code',
   'URL: адрес → функция\n'
   '**urlpatterns** (список адресов сайта) — в файле `config/urls.py`. Django читает его сверху вниз и ищет совпадение с адресом, который открыли.\n'
   '`from blog.views import home` — берём нашу функцию из `blog/views.py` (без `.py`). `path(\'\', home)` — **path** (одна строка «адрес → функция»): пустой адрес `\'\'` — это главная страница `/`, на нём вызывается `home`.\n'
   'Строка `path(\'admin/\', admin.site.urls)` уже была: она открывает админку по адресу `/admin/`. Запомните: в `path` пишем имя функции **без скобок** — `home`, а не `home()`: вызовет её Django.',
   'URL: manzil → funksiya\n'
   '**urlpatterns** (sayt manzillari ro‘yxati) — `config/urls.py` faylida. Django uni yuqoridan pastga o‘qiydi va ochilgan manzilga mosini qidiradi.\n'
   '`from blog.views import home` — funksiyamizni `blog/views.py` dan olamiz (`.py` siz). `path(\'\', home)` — **path** (bitta «manzil → funksiya» qatori): bo‘sh manzil `\'\'` — bu bosh sahifa `/`, unda `home` chaqiriladi.\n'
   '`path(\'admin/\', admin.site.urls)` qatori avvaldan bor edi: u `/admin/` manzilida admin panelni ochadi. Eslab qoling: `path` da funksiya nomi **qavssiz** yoziladi — `home()` emas, `home`: uni Django chaqiradi.',
   URLS, file='config/urls.py'),
 s('result', 'code',
   'Результат: своя страница\n'
   'Запустите сервер `python manage.py runserver` и откройте `http://127.0.0.1:8000/`. Вместо ракеты — наш заголовок «Hello, Django!».\n'
   'В терминале появилась строка `"GET / HTTP/1.1" 200` — браузер попросил адрес `/`, а **200** (код ответа) значит «всё в порядке, страница отдана».\n'
   'Весь путь: адрес `/` → `urls.py` нашёл `path(\'\', home)` → функция `home` → `render` взял `templates/home.html` → браузер показал HTML.',
   'Natija: o‘z sahifamiz\n'
   '`python manage.py runserver` serverini ishga tushiring va `http://127.0.0.1:8000/` ni oching. Raketa o‘rniga — bizning «Hello, Django!» sarlavhamiz.\n'
   'Terminalda `"GET / HTTP/1.1" 200` qatori paydo bo‘ldi — brauzer `/` manzilini so‘radi, **200** (javob kodi) esa «hammasi joyida, sahifa berildi» degani.\n'
   'To‘liq yo‘l: `/` manzili → `urls.py` `path(\'\', home)` ni topdi → `home` funksiyasi → `render` `templates/home.html` ni oldi → brauzer HTML ni ko‘rsatdi.',
   'python manage.py runserver', file='Терминал · (learning_blog)', output=RUN_LOG, visual='first-page'),
 s('second-page', 'code',
   'Вторая страница: три шага\n'
   'Любая новая страница — это всегда **три шага**: 1) функция в `blog/views.py`, 2) шаблон в `templates`, 3) строка `path` в `config/urls.py`. Сделаем страницу «Обо мне» по адресу `/about/`.\n'
   'Шаблон `templates/about.html` — заголовок «About me» и абзац. В `urls.py` импортируем обе функции через запятую: `from blog.views import home, about`. Адрес пишем без первого слеша, но со слешем в конце: `\'about/\'`.\n'
   'В схеме откройте разные адреса и посмотрите, какая строка `path` срабатывает. Адреса нет в списке — Django отвечает **404** (страница не найдена).',
   'Ikkinchi sahifa: uch qadam\n'
   'Har qanday yangi sahifa — doim **uch qadam**: 1) `blog/views.py` da funksiya, 2) `templates` da shablon, 3) `config/urls.py` da `path` qatori. `/about/` manzilida «Men haqimda» sahifasini qilamiz.\n'
   '`templates/about.html` shabloni — «About me» sarlavhasi va abzats. `urls.py` da ikkala funksiyani vergul bilan import qilamiz: `from blog.views import home, about`. Manzil birinchi slesh siz, lekin oxirida slesh bilan yoziladi: `\'about/\'`.\n'
   'Sxemada turli manzillarni oching va qaysi `path` qatori ishlashini ko‘ring. Manzil ro‘yxatda bo‘lmasa — Django **404** (sahifa topilmadi) javobini beradi.',
   VIEWS_ABOUT, file='blog/views.py', alt_code=URLS_ABOUT, alt_file='config/urls.py', visual='url-match'),
 s('errors', 'explanation',
   'Частые ошибки\n'
   '**TemplateDoesNotExist: home.html** — Django не нашёл шаблон. Проверьте: папка называется `templates` (с **s** на конце) и лежит рядом с `manage.py`; в `DIRS` написано `BASE_DIR / \'templates\'`; имя файла совпадает с тем, что в `render`.\n'
   '**ModuleNotFoundError: No module named \'blog.view\'** — опечатка в импорте: файл называется `views` (с **s**). При такой ошибке сервер останавливается — исправьте и запустите снова.\n'
   '**Page not found (404)** — такого адреса нет в `urlpatterns`: проверьте `path` и слеш в конце. **No module named django** — окружение не активировано: нет `(learning_blog)` в начале строки.',
   'Ko‘p uchraydigan xatolar\n'
   '**TemplateDoesNotExist: home.html** — Django shablonni topmadi. Tekshiring: papka `templates` deb nomlangan (oxirida **s** bilan) va `manage.py` yonida turibdi; `DIRS` da `BASE_DIR / \'templates\'` yozilgan; fayl nomi `render` dagi bilan bir xil.\n'
   '**ModuleNotFoundError: No module named \'blog.view\'** — importda xato: fayl nomi `views` (**s** bilan). Bunday xatoda server to‘xtaydi — tuzating va qayta ishga tushiring.\n'
   '**Page not found (404)** — bu manzil `urlpatterns` da yo‘q: `path` ni va oxiridagi sleshni tekshiring. **No module named django** — muhit faollashtirilmagan: qator boshida `(learning_blog)` yo‘q.'),
 s('check-steps', 'practice',
   'Сколько шагов?\nВы хотите добавить страницу «Контакты» по адресу `/contacts/`. Сколько шагов нужно сделать (в каких разных местах написать код)? Введите число.',
   'Nechta qadam?\n`/contacts/` manzilida «Kontaktlar» sahifasini qo‘shmoqchisiz. Nechta qadam qilish kerak (kodni nechta turli joyga yozish kerak)? Sonni kiriting.',
   answer=3, hint_ru='Функция в views.py, шаблон в templates и строка path в urls.py.',
   hint_uz='views.py da funksiya, templates da shablon va urls.py da path qatori.'),
 s('check-404', 'practice',
   'Какой код ответа?\nВ `urlpatterns` есть только `\'\'` и `\'about/\'`. Вы открыли `127.0.0.1:8000/blog/`. Какой код ответа покажет Django? Введите число.',
   'Qaysi javob kodi?\n`urlpatterns` da faqat `\'\'` va `\'about/\'` bor. Siz `127.0.0.1:8000/blog/` ni ochdingiz. Django qaysi javob kodini ko‘rsatadi? Sonni kiriting.',
   answer=404, hint_ru='Адреса blog/ нет в списке — страница не найдена, код 404.',
   hint_uz='blog/ manzili ro‘yxatda yo‘q — sahifa topilmadi, kod 404.'),
 s('summary', 'summary',
   'Итог урока\n'
   'MVT: URL → View → (Model) → Template → браузер → база данных и ORM → проект `config` и приложения → `startapp blog` → `\'blog\'` в `INSTALLED_APPS` → view `home` с `render` → `templates/home.html` → `DIRS` → `path(\'\', home)` в `config/urls.py` → своя страница на `127.0.0.1:8000`.\n'
   'Запомните формулу новой страницы: **функция → шаблон → path**. Следующий урок — модель, база данных и админка.',
   'Dars yakuni\n'
   'MVT: URL → View → (Model) → Template → brauzer → maʼlumotlar bazasi va ORM → `config` loyihasi va ilovalar → `startapp blog` → `INSTALLED_APPS` da `\'blog\'` → `render` bilan `home` view → `templates/home.html` → `DIRS` → `config/urls.py` da `path(\'\', home)` → `127.0.0.1:8000` da o‘z sahifamiz.\n'
   'Yangi sahifa formulasini eslab qoling: **funksiya → shablon → path**. Keyingi dars — model, maʼlumotlar bazasi va admin panel.'),
]


def task(ru, uz, ru_steps, uz_steps, check_ru, check_uz, files, workshop=False):
    """files: [(label, code)] — shown under «Показать решение»."""
    return dict(ru=ru, uz=uz, ru_steps=ru_steps, uz_steps=uz_steps, check_ru=check_ru, check_uz=check_uz,
                files=files, workshop=workshop)


# Практика — session 1, done together with the teacher.
PRACTICE = (
 task('Приложение blog и первая страница', 'blog ilovasi va birinchi sahifa',
      ('Откройте проект `learning_blog`, активируйте окружение. Создайте приложение `blog` и добавьте `\'blog\',` в `INSTALLED_APPS`.',
       'В `blog/views.py` напишите функцию `home`, которая возвращает `render(request, \'home.html\')`.',
       'Рядом с `manage.py` создайте папку `templates` и файл `home.html` с заголовком и абзацем. В `TEMPLATES` впишите `\'DIRS\': [BASE_DIR / \'templates\']`.',
       'В `config/urls.py` импортируйте `home` и добавьте `path(\'\', home)`. Запустите сервер.'),
      ('`learning_blog` loyihasini oching, muhitni faollashtiring. `blog` ilovasini yarating va `INSTALLED_APPS` ga `\'blog\',` ni qo‘shing.',
       '`blog/views.py` da `render(request, \'home.html\')` ni qaytaradigan `home` funksiyasini yozing.',
       '`manage.py` yonida `templates` papkasini va sarlavha hamda abzatsli `home.html` faylini yarating. `TEMPLATES` ga `\'DIRS\': [BASE_DIR / \'templates\']` ni yozing.',
       '`config/urls.py` da `home` ni import qiling va `path(\'\', home)` ni qo‘shing. Serverni ishga tushiring.'),
      'На `127.0.0.1:8000` — ваш заголовок вместо ракеты, в терминале `"GET / HTTP/1.1" 200`.',
      '`127.0.0.1:8000` da raketa o‘rniga sizning sarlavhangiz, terminalda `"GET / HTTP/1.1" 200`.',
      [('Терминал', 'python manage.py startapp blog'), ('blog/views.py', VIEWS), ('templates/home.html', HOME_HTML),
       ('config/settings.py', "INSTALLED_APPS = [\n    ...\n    'blog',\n]\n\nTEMPLATES = [\n    {\n        ...\n        'DIRS': [BASE_DIR / 'templates'],\n        ...\n    },\n]"),
       ('config/urls.py', URLS)]),
 task('Страница «Обо мне»', '«Men haqimda» sahifasi',
      ('В `blog/views.py` добавьте функцию `about`, которая показывает `about.html`.',
       'Создайте `templates/about.html`: заголовок с вашим именем и список из трёх ваших увлечений (`ul` и `li`).',
       'В `config/urls.py` импортируйте `home, about` и добавьте `path(\'about/\', about)`.'),
      ('`blog/views.py` ga `about.html` ni ko‘rsatadigan `about` funksiyasini qo‘shing.',
       '`templates/about.html` ni yarating: ismingiz yozilgan sarlavha va uchta qiziqishingiz ro‘yxati (`ul` va `li`).',
       '`config/urls.py` da `home, about` ni import qiling va `path(\'about/\', about)` ni qo‘shing.'),
      'Открывается `127.0.0.1:8000/about/`, главная `/` тоже работает.',
      '`127.0.0.1:8000/about/` ochiladi, bosh sahifa `/` ham ishlaydi.',
      [('blog/views.py', VIEWS_ABOUT),
       ('templates/about.html', '<h1>About Ali</h1>\n<ul>\n    <li>Football</li>\n    <li>Books</li>\n    <li>Python</li>\n</ul>'),
       ('config/urls.py', URLS_ABOUT)]),
 task('Сломайте и почините', 'Buzing va tuzating',
      ('В `config/settings.py` верните `\'DIRS\': []` и обновите страницу. Прочитайте название ошибки и верните `BASE_DIR / \'templates\'`.',
       'В `config/urls.py` напишите `from blog.view import home, about` (без **s**). Посмотрите, что стало с сервером в терминале. Исправьте и запустите сервер снова.',
       'Откройте `127.0.0.1:8000/contacts/`. Прочитайте, какие адреса Django перечислил на странице ошибки.'),
      ('`config/settings.py` da `\'DIRS\': []` ni qaytaring va sahifani yangilang. Xato nomini o‘qing va `BASE_DIR / \'templates\'` ni qaytaring.',
       '`config/urls.py` da `from blog.view import home, about` deb yozing (**s** siz). Terminalda server bilan nima bo‘lganini ko‘ring. Tuzating va serverni qayta ishga tushiring.',
       '`127.0.0.1:8000/contacts/` ni oching. Xato sahifasida Django qaysi manzillarni sanab o‘tganini o‘qing.'),
      'Три ошибки: `TemplateDoesNotExist`, `ModuleNotFoundError: No module named \'blog.view\'` и `Page not found (404)` со списком адресов: `admin/`, пустая строка (это главная `''`) и `about/`.',
      'Uchta xato: `TemplateDoesNotExist`, `ModuleNotFoundError: No module named \'blog.view\'` va manzillar ro‘yxati bilan `Page not found (404)`: `admin/`, bo‘sh qator (bu bosh sahifa `''`) va `about/`.',
      [('config/settings.py', "'DIRS': [BASE_DIR / 'templates'],"), ('config/urls.py', 'from blog.views import home, about')]),
)

PORTFOLIO_VIEWS = '''from django.shortcuts import render


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def contacts(request):
    return render(request, 'contacts.html')'''

PORTFOLIO_URLS = '''from django.contrib import admin
from django.urls import path
from pages.views import home, about, contacts

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('about/', about),
    path('contacts/', contacts),
]'''

MENU = '<p><a href="/">Home</a> | <a href="/about/">About</a> | <a href="/contacts/">Contacts</a></p>'

# Практикум — session 2: the student repeats everything alone in a new project.
WORKSHOP = (
 task('Новый проект с нуля', 'Noldan yangi loyiha',
      ('На рабочем столе создайте папку `portfolio` и откройте её в VS Code. Без подсказок: окружение, активация, Django, проект `config` с точкой.',
       'Создайте приложение `pages` и добавьте его в `INSTALLED_APPS`.',
       'Создайте папку `templates` рядом с `manage.py` и пропишите её в `DIRS`.'),
      ('Ish stolida `portfolio` papkasini yarating va VS Code da oching. Yordamsiz: muhit, faollashtirish, Django, nuqta bilan `config` loyihasi.',
       '`pages` ilovasini yarating va uni `INSTALLED_APPS` ga qo‘shing.',
       '`manage.py` yonida `templates` papkasini yarating va uni `DIRS` ga yozing.'),
      'В папке `portfolio` лежат `.venv`, `config`, `pages`, `templates` и `manage.py`. Сервер запускается.',
      '`portfolio` papkasida `.venv`, `config`, `pages`, `templates` va `manage.py` bor. Server ishga tushadi.',
      [('Терминал · macOS', 'mkdir portfolio\ncd portfolio\nuv venv\nsource .venv/bin/activate      # Windows: .venv\\Scripts\\activate\nuv pip install django\ndjango-admin startproject config .\npython manage.py startapp pages'),
       ('config/settings.py', "INSTALLED_APPS = [\n    ...\n    'pages',\n]\n\nTEMPLATES = [\n    {\n        ...\n        'DIRS': [BASE_DIR / 'templates'],\n        ...\n    },\n]")],
      workshop=True),
 task('Три страницы сайта-визитки', 'Vizitka saytining uchta sahifasi',
      ('Сделайте три страницы по формуле «функция → шаблон → path»: главная `/`, «Обо мне» `/about/`, «Контакты» `/contacts/`.',
       'На главной — ваше имя и одна фраза о себе. На «Обо мне» — список навыков. На «Контактах» — телефон и e-mail (можно выдуманные).',
       'Вверху каждой страницы вставьте одинаковое меню из трёх ссылок: `<a href="/">`, `<a href="/about/">`, `<a href="/contacts/">`.'),
      ('«funksiya → shablon → path» formulasi bo‘yicha uchta sahifa qiling: bosh sahifa `/`, «Men haqimda» `/about/`, «Kontaktlar» `/contacts/`.',
       'Bosh sahifada — ismingiz va o‘zingiz haqingizda bitta gap. «Men haqimda» da — ko‘nikmalar ro‘yxati. «Kontaktlar» da — telefon va e-mail (o‘ylab topilgan bo‘lishi mumkin).',
       'Har bir sahifaning yuqorisiga uchta havoladan iborat bir xil menyu qo‘ying: `<a href="/">`, `<a href="/about/">`, `<a href="/contacts/">`.'),
      'По ссылкам меню можно перейти на все три страницы, ни одна не даёт ошибку.',
      'Menyu havolalari orqali uchala sahifaga o‘tish mumkin, birortasi ham xato bermaydi.',
      [('pages/views.py', PORTFOLIO_VIEWS), ('config/urls.py', PORTFOLIO_URLS),
       ('templates/home.html', MENU + '\n<h1>Ali Karimov</h1>\n<p>I am a future Django developer.</p>'),
       ('templates/about.html', MENU + '\n<h1>About me</h1>\n<ul>\n    <li>HTML and CSS</li>\n    <li>Python</li>\n    <li>Django</li>\n</ul>'),
       ('templates/contacts.html', MENU + '\n<h1>Contacts</h1>\n<p>Phone: +998 90 123 45 67</p>\n<p>E-mail: ali@example.com</p>')],
      workshop=True),
 task('Четвёртая страница — сами', 'To‘rtinchi sahifa — mustaqil',
      ('Добавьте страницу «Мои проекты» по адресу `/projects/`: список из трёх проектов, которые вы хотите сделать.',
       'Добавьте ссылку на неё в меню на **всех** страницах.',
       'Покажите учителю: откройте все 4 страницы по меню и одну несуществующую, например `/blog/`.'),
      ('`/projects/` manzilida «Mening loyihalarim» sahifasini qo‘shing: qilmoqchi bo‘lgan uchta loyihangiz ro‘yxati.',
       'Unga havolani **hamma** sahifalardagi menyuga qo‘shing.',
       'O‘qituvchiga ko‘rsating: menyu orqali 4 ta sahifani va bitta mavjud bo‘lmagan sahifani, masalan `/blog/` ni oching.'),
      'Все 4 страницы открываются, `/blog/` даёт **404**. В списке адресов на странице ошибки 5 строк, одна пустая — это главная `\'\'`.',
      '4 ta sahifa ochiladi, `/blog/` **404** beradi. Xato sahifasidagi manzillar ro‘yxatida 5 qator, bittasi bo‘sh — bu bosh sahifa `\'\'`.',
      [('pages/views.py', "def projects(request):\n    return render(request, 'projects.html')"),
       ('config/urls.py', "from pages.views import home, about, contacts, projects\n\n    path('projects/', projects),")],
      workshop=True),
)

CAFE_VIEWS = '''from django.shortcuts import render


def home(request):
    return render(request, 'home.html')


def menu(request):
    return render(request, 'menu.html')'''

CAFE_URLS = '''from django.contrib import admin
from django.urls import path
from menu.views import home, menu

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('menu/', menu),
]'''

HOMEWORK = dict(
 title_ru='02 · Первое приложение: app, view, template и url', title_uz='02 · Birinchi ilova: app, view, template va url',
 summary_ru='Три новых проекта: в каждом своё приложение и две страницы из шаблонов.',
 summary_uz='Uchta yangi loyiha: har birida o‘z ilovasi va shablonlardan ikkita sahifa.',
 ru='Три сайта с двумя страницами\n\n'
    'Создайте три новых проекта, каждый в своей папке и со своим окружением: `cafe_site` с приложением `menu`, `library_site` с приложением `books`, `gym_site` с приложением `trainers`.\n\n'
    'В каждом проекте две страницы: главная `/` с названием и одной фразой, и вторая страница: `/menu/` — список из 4 блюд с ценами, `/books/` — список из 4 книг с авторами, `/trainers/` — список из 3 тренеров. На обеих страницах — ссылки друг на друга.\n\n'
    'Проверьте себя: приложение есть в `INSTALLED_APPS`; шаблоны лежат в `templates` рядом с `manage.py`; в `DIRS` указан `BASE_DIR / \'templates\'`; несуществующий адрес даёт 404, а не другую ошибку.',
 uz='Ikki sahifali uchta sayt\n\n'
    'Uchta yangi loyiha yarating, har biri o‘z papkasida va o‘z muhiti bilan: `menu` ilovali `cafe_site`, `books` ilovali `library_site`, `trainers` ilovali `gym_site`.\n\n'
    'Har bir loyihada ikkita sahifa: nomi va bitta gapi bor bosh sahifa `/` va ikkinchi sahifa: `/menu/` — narxlari bilan 4 ta taom ro‘yxati, `/books/` — mualliflari bilan 4 ta kitob ro‘yxati, `/trainers/` — 3 ta murabbiy ro‘yxati. Ikkala sahifada — bir-biriga havolalar.\n\n'
    'O‘zingizni tekshiring: ilova `INSTALLED_APPS` da bor; shablonlar `manage.py` yonidagi `templates` da; `DIRS` da `BASE_DIR / \'templates\'` ko‘rsatilgan; mavjud bo‘lmagan manzil boshqa xato emas, 404 beradi.',
 solution='''# cafe_site; library_site (books) and gym_site (trainers) are the same
mkdir cafe_site
cd cafe_site
uv venv
source .venv/bin/activate      # Windows: .venv\\Scripts\\activate
uv pip install django
django-admin startproject config .
python manage.py startapp menu

# config/settings.py
INSTALLED_APPS = [..., 'menu']
TEMPLATES[0]['DIRS'] = [BASE_DIR / 'templates']''',
 files=[('menu/views.py', CAFE_VIEWS), ('config/urls.py', CAFE_URLS),
        ('templates/home.html', '<h1>Cafe Plov</h1>\n<p>The best plov in the city.</p>\n<a href="/menu/">Menu</a>'),
        ('templates/menu.html', '<h1>Menu</h1>\n<ul>\n    <li>Plov — 45000</li>\n    <li>Lagman — 35000</li>\n    <li>Samsa — 8000</li>\n    <li>Tea — 5000</li>\n</ul>\n<a href="/">Home</a>')],
)
