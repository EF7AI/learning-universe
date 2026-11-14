"""Django 01 rewritten 2026-11-14 in the owner's style (HTML/CSS notes format).

Sources: UZ deck django-it1-01 (order: Django → terminal → uv → venv → install →
startproject → runserver) + the café analogy from RU django-01 (MTV roles fixed).
Owner's decision: one way to create the environment (uv init --bare + uv add django),
two ways to run commands — main: activate .venv and write short commands;
fallback: uv run … (no activation, never hits the PowerShell script error).
All commands were run on Django 6.1.3 / uv 0.12 (macOS) on 2026-11-14.
"""
SLUG = 'django-01-request'


def s(key, slide, ru, uz, code='', file='', output='', alt_code='', alt_file='', alt_output='', visual='',
      answer='', hint_ru='', hint_uz=''):
    config = {k: v for k, v in dict(slide_type=slide, file=file, output=output, alt_code=alt_code, alt_file=alt_file,
                                    alt_output=alt_output, visual=visual).items() if v}
    return dict(key=key, kind='practice' if slide == 'practice' else 'code' if code else 'theory', code=code,
                visualization='', correct_answer=str(answer), config=config, ru=ru, uz=uz, hint_ru=hint_ru, hint_uz=hint_uz)


CREATE = '''mkdir learning_blog
cd learning_blog
uv init --bare
uv add django'''
ACTIVATE_MAC = 'source .venv/bin/activate\ndjango-admin --version'
ACTIVATE_WIN = '.venv\\Scripts\\activate\ndjango-admin --version'
RUN_OUTPUT = '''System check identified no issues (0 silenced).

You have 18 unapplied migration(s). ...
Django version 6.1.3, using settings 'config.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.'''

INFO = dict(
    ru=dict(title='01 · Знакомство с Django: первый проект',
            summary='Зачем нужен фреймворк, как Django отвечает браузеру, MTV на примере кафе. Ставим uv, создаём окружение, учимся запускать команды после активации или через uv run и запускаем первый проект.',
            prerequisites='HTML и CSS, функции и import в Python. Нужны установленные Python 3.12+ и VS Code.',
            objectives='Объяснить, чем сайт на Django отличается от HTML-страницы; установить uv; создать окружение через uv init --bare и uv add django; запускать команды после активации или через uv run; создать проект config и увидеть стартовую страницу на 127.0.0.1:8000.'),
    uz=dict(title='01 · Django bilan tanishuv: birinchi loyiha',
            summary='Freymvork nima uchun kerak, Django brauzerga qanday javob beradi, kafe misolida MTV. uv o‘rnatamiz, muhit yaratamiz, buyruqlarni faollashtirishdan keyin yoki uv run orqali ishga tushirishni o‘rganamiz va birinchi loyihani ishga tushiramiz.',
            prerequisites='HTML va CSS, Python da funksiyalar va import. Python 3.12+ va VS Code o‘rnatilgan bo‘lishi kerak.',
            objectives='Django saytining HTML sahifadan farqini tushuntirish; uv o‘rnatish; uv init --bare va uv add django orqali muhit yaratish; buyruqlarni faollashtirishdan keyin yoki uv run orqali ishga tushirish; config loyihasini yaratib, 127.0.0.1:8000 da boshlang‘ich sahifani ko‘rish.'),
)

BLOCKS = [
 s('why', 'concept',
   'Зачем нужен фреймворк\n'
   'HTML-страница — **статическая** (одинаковая для всех): что написали в файле, то и видит каждый. А в Instagram или на сайте магазина у каждого своё: своя лента, своя корзина, своё имя вверху.\n'
   'Такую страницу каждый раз собирает **сервер** (программа, которая готовит ответ) из данных в **базе данных** (хранилище записей: пользователи, товары, заказы). Писать всё это с нуля долго. **Фреймворк** (готовый каркас для сайта) даёт эти части уже собранными.\n'
   'Нажмите на имя пользователя в схеме: слева страница не меняется, справа Django показывает каждому своё.',
   'Freymvork nima uchun kerak\n'
   'HTML sahifa — **statik** (hamma uchun bir xil): faylga nima yozilgan bo‘lsa, hamma shuni ko‘radi. Instagram yoki do‘kon saytida esa har kimda o‘ziniki: o‘z lentasi, o‘z savati, yuqorida o‘z ismi.\n'
   'Bunday sahifani har safar **server** (javob tayyorlaydigan dastur) **maʼlumotlar bazasidagi** (yozuvlar ombori: foydalanuvchilar, mahsulotlar, buyurtmalar) maʼlumotlardan yig‘adi. Bularning hammasini noldan yozish uzoq. **Freymvork** (sayt uchun tayyor karkas) bu qismlarni tayyor holda beradi.\n'
   'Sxemadagi foydalanuvchi ismini bosing: chapda sahifa o‘zgarmaydi, o‘ngda Django har kimga o‘zinikini ko‘rsatadi.',
   visual='static-dynamic'),
 s('django', 'explanation',
   'Что такое Django\n'
   '**Django** (фреймворк для сайтов на Python) — мы пишем сайт на знакомом Python, а частые задачи Django уже решил. Готово из коробки:\n'
   '**админка** (окно управления сайтом: добавить товар или статью без кода), **ORM** (работа с базой данных командами Python, без языка SQL), **URL** (адреса страниц, например `/blog/1/`), вход и регистрация пользователей.\n'
   'На Django сделаны Instagram и Pinterest. Запомните: Django не заменяет HTML и CSS — страницы по-прежнему из них, Django только собирает их и отправляет.',
   'Django nima\n'
   '**Django** (Python dagi saytlar uchun freymvork) — saytni tanish Python da yozamiz, ko‘p uchraydigan vazifalarni esa Django allaqachon hal qilgan. Tayyor holda bor:\n'
   '**admin panel** (saytni boshqarish oynasi: kodsiz mahsulot yoki maqola qo‘shish), **ORM** (maʼlumotlar bazasi bilan SQL tilisiz, Python buyruqlari orqali ishlash), **URL** (sahifa manzillari, masalan `/blog/1/`), foydalanuvchilarning kirishi va ro‘yxatdan o‘tishi.\n'
   'Instagram va Pinterest Django da qilingan. Eslab qoling: Django HTML va CSS ni almashtirmaydi — sahifalar baribir ulardan iborat, Django ularni faqat yig‘ib, yuboradi.'),
 s('request', 'concept',
   'Как Django отвечает браузеру\n'
   'Вы вводите адрес — браузер отправляет **запрос** (просьбу «дай страницу»). Django на сервере запускает ваш Python-код, собирает HTML и отправляет **ответ**. Браузер показывает этот HTML.\n'
   'Раньше Go Live просто открывал готовый файл. Теперь между браузером и HTML стоит программа на Python — поэтому её нужно **запускать** командой и держать включённой. Нажимайте «Следующий шаг».',
   'Django brauzerga qanday javob beradi\n'
   'Manzilni kiritasiz — brauzer **so‘rov** (iltimos: «sahifani ber») yuboradi. Serverdagi Django Python kodingizni ishga tushiradi, HTML yig‘adi va **javob** yuboradi. Brauzer shu HTML ni ko‘rsatadi.\n'
   'Avval Go Live tayyor faylni shunchaki ochardi. Endi brauzer va HTML orasida Python dasturi turadi — shuning uchun uni buyruq bilan **ishga tushirish** va yoniq ushlab turish kerak. «Keyingi qadam» ni bosing.',
   visual='request'),
 s('mtv', 'concept',
   'MTV на примере кафе\n'
   'Код сайта на Django делится на три части — **MTV**. Представьте кафе:\n'
   '**View** (вид — логика) — повар: принял заказ и решает, что делать. **Model** (модель — данные) — склад продуктов: повар берёт оттуда нужное. **Template** (шаблон — HTML) — тарелка и подача: как блюдо выглядит для гостя.\n'
   'Запомните: View — главный, он берёт данные из Model и кладёт их в Template. Сегодня только знакомимся, писать каждую часть будем в следующих уроках.',
   'Kafe misolida MTV\n'
   'Django dagi sayt kodi uch qismga bo‘linadi — **MTV**. Kafeni tasavvur qiling:\n'
   '**View** (ko‘rinish — mantiq) — oshpaz: buyurtmani qabul qiladi va nima qilishni hal qiladi. **Model** (model — maʼlumotlar) — mahsulotlar ombori: oshpaz kerakli narsani shu yerdan oladi. **Template** (shablon — HTML) — likopcha va tortish: taom mehmonga qanday ko‘rinishda chiqadi.\n'
   'Eslab qoling: View — asosiysi, u Model dan maʼlumot olib, Template ga joylaydi. Bugun faqat tanishamiz, har bir qismni keyingi darslarda yozamiz.',
   visual='mtv-cafe'),
 s('terminal', 'code',
   'Терминал: пять команд\n'
   'Django управляется из **терминала** (окно для текстовых команд). В VS Code: меню Terminal → New Terminal. Понадобятся пять команд:\n'
   '`mkdir` (создать папку), `cd имя` (войти в папку), `cd ..` (выйти на уровень выше), `ls` на Mac или `dir` на Windows (что лежит в папке).\n'
   'Запомните: команда выполняется в той папке, где вы сейчас стоите. Путь к ней написан перед курсором.',
   'Terminal: beshta buyruq\n'
   'Django **terminaldan** (matnli buyruqlar oynasi) boshqariladi. VS Code da: Terminal → New Terminal menyusi. Beshta buyruq kerak bo‘ladi:\n'
   '`mkdir` (papka yaratish), `cd nom` (papkaga kirish), `cd ..` (bir daraja yuqoriga chiqish), Mac da `ls` yoki Windows da `dir` (papkada nima bor).\n'
   'Eslab qoling: buyruq siz turgan papkada bajariladi. Uning yo‘li kursor oldida yozilgan.',
   'cd Desktop\nmkdir projects\ncd projects\nls\ncd ..', file='Терминал · macOS',
   alt_code='cd Desktop\nmkdir projects\ncd projects\ndir\ncd ..', alt_file='Терминал · Windows'),
 s('uv', 'code',
   'pip и uv — установщики библиотек\n'
   '**Библиотека** (готовый код, который кто-то написал) — например, сам Django. Её ставят командой. **pip** (стандартный установщик, приходит вместе с Python): `pip install django`. Почти все инструкции в интернете написаны с pip — эту команду нужно узнавать.\n'
   '**uv** (новый установщик) делает то же самое, но примерно в 10 раз быстрее и сам создаёт окружение. Запомните: `pip install django` и `uv pip install django` — одно и то же действие. В курсе используем uv.\n'
   'uv ставится один раз на компьютер. После установки **закройте и откройте терминал заново**, потом проверьте: `uv --version` должен показать номер версии.',
   'pip va uv — kutubxonalar o‘rnatuvchilari\n'
   '**Kutubxona** (kimdir yozgan tayyor kod) — masalan, Django ning o‘zi. U buyruq bilan o‘rnatiladi. **pip** (Python bilan birga keladigan standart o‘rnatuvchi): `pip install django`. Internetdagi deyarli barcha ko‘rsatmalar pip bilan yozilgan — bu buyruqni tanish kerak.\n'
   '**uv** (yangi o‘rnatuvchi) xuddi shu ishni qiladi, lekin taxminan 10 baravar tezroq va muhitni o‘zi yaratadi. Eslab qoling: `pip install django` va `uv pip install django` — bir xil amal. Kursda uv dan foydalanamiz.\n'
   'uv kompyuterga bir marta o‘rnatiladi. O‘rnatgandan keyin **terminalni yopib, qayta oching**, so‘ng tekshiring: `uv --version` versiya raqamini ko‘rsatishi kerak.',
   'curl -LsSf https://astral.sh/uv/install.sh | sh\nuv --version', file='Терминал · macOS', output='uv 0.12.5',
   alt_code='powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"\nuv --version',
   alt_file='PowerShell · Windows', alt_output='uv 0.12.5'),
 s('venv', 'concept',
   'Виртуальное окружение\n'
   '**Виртуальное окружение** (отдельная коробка библиотек для одного проекта) — папка внутри проекта, куда ставится Django и всё, что нужно этому проекту.\n'
   'Зачем: старому проекту нужен Django 4, новому — Django 6. Если ставить всё на весь компьютер, версии смешаются и один из проектов сломается. С окружением у каждого проекта своя коробка.\n'
   'Запомните: одно окружение — на один проект. Свой код в папку окружения не пишем. Переключите схему и сравните.',
   'Virtual muhit\n'
   '**Virtual muhit** (bitta loyiha uchun alohida kutubxonalar qutisi) — loyiha ichidagi papka, unga Django va shu loyihaga kerak bo‘lgan hamma narsa o‘rnatiladi.\n'
   'Nima uchun: eski loyihaga Django 4, yangisiga Django 6 kerak. Hammasini butun kompyuterga o‘rnatsak, versiyalar aralashib ketadi va loyihalardan biri buziladi. Muhit bilan har bir loyihaning o‘z qutisi bor.\n'
   'Eslab qoling: bitta muhit — bitta loyiha uchun. Muhit papkasiga o‘z kodimizni yozmaymiz. Sxemani almashtirib, solishtiring.',
   visual='venv'),
 s('create', 'code',
   'Создаём окружение: uv init и uv add\n'
   '`uv init` (создать проект uv в этой папке) — появляется файл **pyproject.toml** (список библиотек проекта). `--bare` (по-английски «голый») — только этот файл, без лишних `main.py` и `README.md`: структуру Django потом создаст `startproject`.\n'
   '`uv add django` сам создаёт окружение — папку `.venv` — и ставит в неё Django. Команды одинаковые на Mac и Windows.\n'
   'Запомните: слово с `--` впереди — **флаг** (дополнительная настройка команды).',
   'Muhit yaratamiz: uv init va uv add\n'
   '`uv init` (shu papkada uv loyihasini yaratish) — **pyproject.toml** (loyiha kutubxonalari ro‘yxati) fayli paydo bo‘ladi. `--bare` (inglizcha «yalang‘och») — faqat shu fayl, ortiqcha `main.py` va `README.md` siz: Django tuzilmasini keyin `startproject` yaratadi.\n'
   '`uv add django` muhitni — `.venv` papkasini — o‘zi yaratadi va unga Django ni o‘rnatadi. Buyruqlar Mac da ham, Windows da ham bir xil.\n'
   'Eslab qoling: oldida `--` bo‘lgan so‘z — **flag** (buyruqning qo‘shimcha sozlamasi).',
   CREATE, file='Терминал · macOS и Windows', output='Initialized project `learning-blog`\nCreating virtual environment at: .venv\n + django==6.1.3'),
 s('run-ways', 'code',
   'Как запускать команды: активация или uv run\n'
   'Окружение — как **комната**, где стоит Django. **Активация** (включить окружение) — вы зашли в комнату: в начале строки появится `(learning-blog)`, и дальше команды пишутся коротко: `python manage.py runserver`. Новый терминал — вы снова снаружи, активируйте ещё раз.\n'
   '**uv run** (выполнить внутри окружения) — вы не заходите, а каждый раз просите uv: «выполни в комнате». Тогда `uv run` пишется перед каждой командой.\n'
   'В курсе основной путь — активация, `uv run` — запасной. Ни того, ни другого — ошибка `No module named \'django\'`: снаружи комнаты Django нет.',
   'Buyruqlarni qanday ishga tushiramiz: faollashtirish yoki uv run\n'
   'Muhit — Django turgan **xona** kabi. **Faollashtirish** (muhitni yoqish) — siz xonaga kirdingiz: qator boshida `(learning-blog)` paydo bo‘ladi, keyin buyruqlar qisqa yoziladi: `python manage.py runserver`. Yangi terminal — siz yana tashqaridasiz, qayta faollashtiring.\n'
   '**uv run** (muhit ichida bajarish) — siz kirmaysiz, har safar uv dan so‘raysiz: «xonada bajar». Unda `uv run` har bir buyruq oldidan yoziladi.\n'
   'Kursda asosiy yo‘l — faollashtirish, `uv run` — zaxira. Ikkalasi ham bo‘lmasa — `No module named \'django\'` xatosi: xonadan tashqarida Django yo‘q.',
   ACTIVATE_MAC, file='Активация · macOS', output='(learning-blog) learning_blog % django-admin --version\n6.1.3',
   alt_code=ACTIVATE_WIN, alt_file='Активация · Windows', alt_output='(learning-blog) PS C:\\learning_blog> django-admin --version\n6.1.3',
   visual='run-ways'),
 s('startproject', 'code',
   'Создаём проект: startproject config .\n'
   '`django-admin startproject config .` создаёт **проект** (основу сайта). `config` — имя папки с настройками. **Точка** в конце значит «прямо здесь»: `manage.py` и `config` появятся в текущей папке, без лишней вложенной папки.\n'
   'Слева — команда после активации, справа — та же через `uv run`. Результат одинаковый. Нажмите на файлы в схеме: пока нам нужны только `manage.py` и `settings.py`.',
   'Loyiha yaratamiz: startproject config .\n'
   '`django-admin startproject config .` **loyihani** (sayt asosini) yaratadi. `config` — sozlamalar papkasining nomi. Oxiridagi **nuqta** «aynan shu yerda» degani: `manage.py` va `config` ortiqcha ichki papkasiz, joriy papkada paydo bo‘ladi.\n'
   'Chapda — faollashtirishdan keyingi buyruq, o‘ngda — o‘sha buyruq `uv run` orqali. Natija bir xil. Sxemadagi fayllarni bosing: hozircha bizga faqat `manage.py` va `settings.py` kerak.',
   'django-admin startproject config .', file='После активации · (learning-blog)',
   alt_code='uv run django-admin startproject config .', alt_file='Без активации · uv run', visual='files'),
 s('runserver', 'code',
   'Запускаем сервер: runserver\n'
   '`python manage.py runserver` запускает **сервер разработки** (Django на вашем компьютере). Откройте в браузере `http://127.0.0.1:8000/` — увидите ракету и надпись об успешной установке.\n'
   'Пока сервер работает, терминал занят — это нормально, он ждёт запросы. Остановить — **Ctrl + C**. Красную строку про `unapplied migrations` пока не трогаем: это про базу данных, разберём позже.',
   'Serverni ishga tushiramiz: runserver\n'
   '`python manage.py runserver` **ishlab chiqish serverini** (kompyuteringizdagi Django) ishga tushiradi. Brauzerda `http://127.0.0.1:8000/` ni oching — raketa va muvaffaqiyatli o‘rnatish haqidagi yozuvni ko‘rasiz.\n'
   'Server ishlayotganda terminal band — bu normal, u so‘rovlarni kutadi. To‘xtatish — **Ctrl + C**. `unapplied migrations` haqidagi qizil qatorga hozircha tegmaymiz: bu maʼlumotlar bazasi haqida, keyinroq ko‘ramiz.',
   'python manage.py runserver', file='После активации · (learning-blog)', output=RUN_OUTPUT,
   alt_code='uv run python manage.py runserver', alt_file='Без активации · uv run', visual='it-worked'),
 s('errors', 'explanation',
   'Частые ошибки\n'
   '**No module named django** или **django-admin не найден** — окружение не включено: нет `(learning-blog)` в начале строки. Активируйте его или пишите через `uv run`. **uv не найден** — после установки uv не перезапустили терминал.\n'
   '**Windows: «выполнение сценариев отключено»** при активации — PowerShell запрещает скрипты. Исправляется **один раз на компьютер**: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. Нельзя исправить — пишите через `uv run`.\n'
   '**Забыли точку** — появилась папка `config` внутри `config`: удалите её и повторите с точкой. **That port is already in use** — сервер уже запущен в другом терминале: остановите его Ctrl + C. В интернете встретите `python -m venv venv` — это старый способ создать окружение, результат тот же.',
   'Ko‘p uchraydigan xatolar\n'
   '**No module named django** yoki **django-admin topilmadi** — muhit yoqilmagan: qator boshida `(learning-blog)` yo‘q. Uni faollashtiring yoki `uv run` orqali yozing. **uv topilmadi** — uv o‘rnatilgandan keyin terminal qayta ochilmagan.\n'
   '**Windows: faollashtirishda «skriptlarni bajarish o‘chirilgan»** — PowerShell skriptlarni taqiqlaydi. **Kompyuterda bir marta** tuzatiladi: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. Tuzatib bo‘lmasa — `uv run` orqali yozing.\n'
   '**Nuqtani unutdingiz** — `config` ichida yana `config` papkasi paydo bo‘ldi: uni o‘chiring va nuqta bilan qaytaring. **That port is already in use** — server boshqa terminalda allaqachon ishlayapti: uni Ctrl + C bilan to‘xtating. Internetda `python -m venv venv` ni uchratasiz — bu muhit yaratishning eski usuli, natija o‘sha.'),
 s('cmd', 'explanation',
   'Windows: в CMD этой ошибки нет\n'
   'Ошибку «выполнение сценариев отключено» выдаёт только **PowerShell** (терминал Windows по умолчанию). Он из соображений безопасности не запускает файлы-скрипты `.ps1`, а активация в нём — как раз такой скрипт.\n'
   '**CMD** (старая командная строка Windows) при активации запускает файл `activate.bat` — на него этот запрет не действует. Команда та же: `.venv\\Scripts\\activate`.\n'
   'В VS Code: в панели терминала нажмите стрелку рядом с `+` и выберите **Command Prompt**.',
   'Windows: CMD da bu xato yo‘q\n'
   '«Skriptlarni bajarish o‘chirilgan» xatosini faqat **PowerShell** (Windows ning standart terminali) beradi. U xavfsizlik uchun `.ps1` skript fayllarini ishga tushirmaydi, undagi faollashtirish esa aynan shunday skript.\n'
   '**CMD** (Windows ning eski buyruq qatori) faollashtirishda `activate.bat` faylini ishga tushiradi — bu taqiq unga taʼsir qilmaydi. Buyruq o‘sha: `.venv\\Scripts\\activate`.\n'
   'VS Code da: terminal panelida `+` yonidagi strelkani bosing va **Command Prompt** ni tanlang.'),
 s('check-dot', 'practice',
   'Сколько папок config?\nВы написали `django-admin startproject config` **без точки**. Сколько папок с именем `config` появится? Введите число.',
   'Nechta config papkasi?\nSiz `django-admin startproject config` ni **nuqtasiz** yozdingiz. `config` nomli nechta papka paydo bo‘ladi? Sonni kiriting.',
   answer=2, hint_ru='Без точки Django создаёт внешнюю папку config, а внутри неё — ещё одну config с настройками.',
   hint_uz='Nuqtasiz Django tashqi config papkasini, uning ichida esa sozlamali yana bitta config ni yaratadi.'),
 s('check-port', 'practice',
   'Какой порт?\nВы запустили `python manage.py runserver` без других слов. Какой номер стоит после двоеточия в адресе сервера? Введите число.',
   'Qaysi port?\nSiz `python manage.py runserver` ni boshqa so‘zlarsiz ishga tushirdingiz. Server manzilida ikki nuqtadan keyin qaysi raqam turadi? Sonni kiriting.',
   answer=8000, hint_ru='По умолчанию Django слушает http://127.0.0.1:8000/.', hint_uz='Odatda Django http://127.0.0.1:8000/ ni tinglaydi.'),
 s('summary', 'summary',
   'Итог урока\n'
   'Фреймворк собирает страницу для каждого пользователя → Django: запрос → Python → HTML → MTV: View (повар), Model (склад), Template (подача) → терминал → pip и uv → окружение: `uv init --bare` + `uv add django` → активация `(learning-blog)` или `uv run` → `startproject config .` → `runserver` → `127.0.0.1:8000` → Ctrl + C.\n'
   'Следующий урок — своя первая страница: приложение, view и адрес.',
   'Dars yakuni\n'
   'Freymvork sahifani har bir foydalanuvchi uchun yig‘adi → Django: so‘rov → Python → HTML → MTV: View (oshpaz), Model (ombor), Template (tortish) → terminal → pip va uv → muhit: `uv init --bare` + `uv add django` → faollashtirish `(learning-blog)` yoki `uv run` → `startproject config .` → `runserver` → `127.0.0.1:8000` → Ctrl + C.\n'
   'Keyingi dars — o‘zimizning birinchi sahifa: ilova, view va manzil.'),
]


def task(ru, uz, ru_steps, uz_steps, code, check_ru, check_uz):
    return dict(ru=ru, uz=uz, ru_steps=ru_steps, uz_steps=uz_steps, code=code, check_ru=check_ru, check_uz=check_uz)


# Практика (class work on the student's own computer).
PRACTICE = (
 task('Первый проект', 'Birinchi loyiha',
      ('На рабочем столе создайте папку `my_site` и откройте её в VS Code.',
       'Создайте окружение: `uv init --bare` и `uv add django`. Активируйте его и проверьте, что видно `(my-site)`.',
       'Создайте проект `config` с точкой и запустите сервер.'),
      ('Ish stolida `my_site` papkasini yarating va uni VS Code da oching.',
       'Muhit yarating: `uv init --bare` va `uv add django`. Uni faollashtiring va `(my-site)` ko‘rinishini tekshiring.',
       'Nuqta bilan `config` loyihasini yarating va serverni ishga tushiring.'),
      'uv init --bare\nuv add django\nsource .venv/bin/activate      # Windows: .venv\\Scripts\\activate\ndjango-admin startproject config .\npython manage.py runserver',
      'В браузере на 127.0.0.1:8000 видна ракета. Сервер останавливается Ctrl + C.',
      'Brauzerda 127.0.0.1:8000 da raketa ko‘rinadi. Server Ctrl + C bilan to‘xtaydi.'),
 task('Без активации: uv run', 'Faollashtirishsiz: uv run',
      ('Откройте **новый** терминал в папке `my_site` — окружение здесь выключено, `(my-site)` нет.',
       'Напишите `python manage.py runserver` и прочитайте ошибку.',
       'Теперь запустите тот же сервер через `uv run`. Откройте `pyproject.toml` и найдите в нём Django.'),
      ('`my_site` papkasida **yangi** terminal oching — bu yerda muhit o‘chiq, `(my-site)` yo‘q.',
       '`python manage.py runserver` ni yozing va xatoni o‘qing.',
       'Endi o‘sha serverni `uv run` orqali ishga tushiring. `pyproject.toml` ni ochib, undan Django ni toping.'),
      'python manage.py runserver        # No module named django\nuv run python manage.py runserver',
      'Первая команда даёт ошибку (`No module named django` или `command not found`), вторая запускает сервер. В `pyproject.toml` есть строка с `django`.',
      'Birinchi buyruq xato beradi (`No module named django` yoki `command not found`), ikkinchisi serverni ishga tushiradi. `pyproject.toml` da `django` qatori bor.'),
 task('Стартовая страница на своём языке', 'Boshlang‘ich sahifa o‘z tilingizda',
      ('В проекте `my_site` откройте `config/settings.py` и найдите строку `LANGUAGE_CODE`.',
       'Замените `\'en-us\'` на `\'ru\'` или `\'uz\'`, а `TIME_ZONE` — на `\'Asia/Tashkent\'`. Сохраните файл.',
       'Обновите страницу в браузере. Если сервер был остановлен — запустите его снова.'),
      ('`my_site` loyihasida `config/settings.py` ni oching va `LANGUAGE_CODE` qatorini toping.',
       '`\'en-us\'` ni `\'uz\'` yoki `\'ru\'` ga, `TIME_ZONE` ni esa `\'Asia/Tashkent\'` ga almashtiring. Faylni saqlang.',
       'Brauzerda sahifani yangilang. Server to‘xtatilgan bo‘lsa — uni qayta ishga tushiring.'),
      "LANGUAGE_CODE = 'ru'\n\nTIME_ZONE = 'Asia/Tashkent'",
      'Надпись на стартовой странице: «Установка прошла успешно! Поздравляем!»',
      'Boshlang‘ich sahifadagi yozuv: «O\'rnatish muvaffaqiyatli amalga oshdi! Tabriklaymiz!»'),
)

HOMEWORK = dict(
 title_ru='01 · Знакомство с Django: первый проект', title_uz='01 · Django bilan tanishuv: birinchi loyiha',
 summary_ru='Три проекта с нуля: каждый в своей папке и со своим окружением.',
 summary_uz='Noldan uchta loyiha: har biri o‘z papkasida va o‘z muhiti bilan.',
 ru='Три проекта с нуля\n\n'
    'Создайте три проекта Django: `cafe_site`, `school_site` и `shop_site`. Каждый — в своей папке и со своим окружением: `uv init --bare` и `uv add django`. В двух проектах активируйте окружение и пишите команды коротко, в одном — без активации, через `uv run`.\n\n'
    'В каждом проекте поменяйте `LANGUAGE_CODE` в `config/settings.py` на свой язык и запустите сервер. Сделайте скриншот стартовой страницы для каждого проекта.\n\n'
    'Проверьте себя: в каждой папке лежат `manage.py`, `config`, `pyproject.toml` и `.venv`; нет папки `config` внутри `config`; сервер останавливается Ctrl + C.',
 uz='Noldan uchta loyiha\n\n'
    'Uchta Django loyihasini yarating: `cafe_site`, `school_site` va `shop_site`. Har biri — o‘z papkasida va o‘z muhiti bilan: `uv init --bare` va `uv add django`. Ikkita loyihada muhitni faollashtiring va buyruqlarni qisqa yozing, bittasida — faollashtirmasdan, `uv run` orqali.\n\n'
    'Har bir loyihada `config/settings.py` dagi `LANGUAGE_CODE` ni o‘z tilingizga almashtiring va serverni ishga tushiring. Har bir loyihaning boshlang‘ich sahifasidan skrinshot oling.\n\n'
    'O‘zingizni tekshiring: har bir papkada `manage.py`, `config`, `pyproject.toml` va `.venv` bor; `config` ichida `config` papkasi yo‘q; server Ctrl + C bilan to‘xtaydi.',
 solution='''# cafe_site and school_site: with activation
mkdir cafe_site
cd cafe_site
uv init --bare
uv add django
source .venv/bin/activate      # Windows: .venv\\Scripts\\activate
django-admin startproject config .
python manage.py runserver

# shop_site: without activation
mkdir shop_site
cd shop_site
uv init --bare
uv add django
uv run django-admin startproject config .
uv run python manage.py runserver

# config/settings.py
LANGUAGE_CODE = 'uz'
TIME_ZONE = 'Asia/Tashkent\'''',
)
