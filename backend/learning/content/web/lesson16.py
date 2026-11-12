from .common import lesson,screen,lab,check
PAGE='''<header class="site-header">
  <a href="#courses">Learning Journal</a>
  <nav><a href="#courses">Courses</a><a href="#apply">Apply</a></nav>
</header>
<main class="page">
  <h1>Choose your next step</h1>
  <p>Short lessons, clear examples and time to practise.</p>
  <section id="courses">
    <h2>Courses</h2>
    <div class="courses">
      <article class="card"><h3>HTML &amp; CSS</h3><p>Build accessible pages for future backend projects.</p><a href="#apply">Choose HTML</a></article>
      <article class="card"><h3>Python backend</h3><p>Learn to process data and connect applications.</p><a href="#apply">Choose Python</a></article>
    </div>
  </section>
  <section id="apply">
    <h2>Application</h2>
    <form class="application" action="/enroll/" method="post">
      <label for="student">Name<input id="student" name="student" required></label>
      <label for="email">Email<input id="email" name="email" type="email" required></label>
      <label for="course">Course<select id="course" name="course"><option value="html">HTML &amp; CSS</option><option value="python">Python</option></select></label>
      <label for="comment">Comment<textarea id="comment" name="comment" rows="3"></textarea></label>
      <button type="submit">Send application</button>
    </form>
    <p class="note">Demo: no application is sent from this preview.</p>
  </section>
</main>
<footer class="page">Learning Journal · Study project</footer>'''
CSS='''* { box-sizing: border-box; }
body { margin: 0; color: #25324a; background: #f7f5fb; font-family: system-ui, sans-serif; line-height: 1.6; }
a { color: #654296; text-underline-offset: 3px; }
.page { width: 100%; max-width: 960px; margin-inline: auto; padding: 24px; }
.site-header { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 16px; padding: 20px 24px; background: #eee5ff; }
nav { display: flex; flex-wrap: wrap; gap: 16px; }
section { margin-top: 32px; scroll-margin-top: 16px; }
.courses { display: grid; grid-template-columns: 1fr; gap: 16px; }
.card { min-width: 0; padding: 24px; border: 1px solid #c4b4db; border-radius: 12px; background: white; overflow-wrap: anywhere; }
h1, h2, h3 { line-height: 1.2; }
.application { display: grid; gap: 16px; max-width: 560px; }
label { display: grid; gap: 6px; }
input, select, textarea, button { width: 100%; min-width: 0; padding: 12px; border: 1px solid #7960a8; border-radius: 8px; font: inherit; }
button { background: #654296; color: white; cursor: pointer; }
a:focus-visible, input:focus-visible, select:focus-visible, textarea:focus-visible, button:focus-visible { outline: 3px solid #aa85ff; outline-offset: 3px; }
.note { font-size: .9rem; }
@media (min-width: 560px) { .courses { grid-template-columns: repeat(2, minmax(0, 1fr)); } }'''
LESSON=lesson(16,'html-css-project','Итог: страница курсов и заявка','Yakun: kurslar sahifasi va ariza',
 'Соберите собственный законченный учебный сайт и объясните каждое основное решение HTML и CSS.',
 'O‘z tugallangan o‘quv saytingizni yig‘ib, HTML va CSSdagi asosiy qarorlarni tushuntiring.',
 'Уроки 1–15; сохранённые статьи, карточки и форма.','1–15-darslar; saqlangan maqola, karta va forma.',
 'Спроектировать и проверить страницу курса: структура, навигация, карточки, форма, адаптивность и доступность.',
 'Kurs sahifasini tuzish va tekshirish: tuzilish, navigatsiya, kartalar, forma, moslashuvchanlik va foydalanish qulayligi.',[
 screen('brief','concept','Задача настоящего интерфейса\nПосетитель хочет понять, какие курсы доступны, выбрать подходящий и оставить заявку. Страница должна помогать этому маршруту на телефоне и большом экране.\nРезультат занятия — ваши index.html и style.css, работающие вместе. Серверный обработчик ещё не создаём: честно отделяем интерфейс заявки от её сохранения.',
 'Haqiqiy interfeys vazifasi\nMehmon mavjud kurslarni bilish, mosini tanlash va ariza qoldirishni xohlaydi. Sahifa telefon va katta ekranda shu yo‘lga yordam bersin.\nDars natijasi birga ishlaydigan index.html va style.cssdir. Server qayta ishlovchisini hozir yaratmaymiz: ariza interfeysi va saqlanishini aniq ajratamiz.'),
 screen('acceptance','explanation','До кода запишите критерии\nНужны: один h1, два раздела с h2, минимум две карточки, внутренние ссылки, форма с подписями и именами полей. CSS находится в отдельном файле.\nПри узкой ширине всё читается в одной колонке; при достаточной — карточки становятся двумя. Важные действия доступны клавиатурой. Обсудите эти критерии с партнёром до работы.',
 'Koddan oldin mezon yozing\nBitta h1, h2li ikkita bo‘lim, kamida ikkita karta, ichki havolalar, yozuv va maydon nomlari bor forma kerak. CSS alohida faylda.\nTor kenglikda hammasi bitta ustunda o‘qiladi; joy yetganda kartalar ikkita ustun. Muhim amallar klaviaturada ochiq. Ishdan oldin mezonlarni sherik bilan muhokama qiling.'),
 screen('structure','code','Сначала каркас и маршрут\nheader содержит название и навигацию, main — основной материал, footer — завершающие сведения. section объединяет тему с заголовком, article подходит самостоятельной карточке. Это смысловые контейнеры, а не автоматическое оформление.\nСоздайте sections courses и apply. Сначала проверьте ссылки без CSS.',
 'Avval tuzilish va yo‘l\nheader nom va navigatsiya, main asosiy mazmun, footer yakuniy maʼlumotni saqlaydi. section sarlavhali mavzuni, article mustaqil kartani guruhlaydi. Bular avtomatik bezak emas, maʼnoli konteynerlar.\ncourses va apply sectionlarini yarating. Avval havolalarni CSSsiz tekshiring.',
 '<header><a href="#courses">Courses</a> <a href="#apply">Apply</a></header>\n<main><h1>Choose your course</h1><section id="courses"><h2>Courses</h2><p>Course list</p></section><section id="apply"><h2>Application</h2><p>Form will be here.</p></section></main>\n<footer>Study project</footer>'),
 screen('cards','code','Карточки — данные одного вида\nКаждая карточка имеет h3, описание и действие. Не используйте случайную разную вложенность для одинаковых карточек: общая структура облегчает CSS и будущий цикл шаблона.\nСейчас карточки написаны вручную. Позже сервер сможет подставлять названия и описания из данных.',
 'Kartalar bir turdagi maʼlumot\nHar kartada h3, tavsif va amal bor. Bir xil karta uchun tasodifiy turli tuzilish ishlatmang: umumiy tuzilish CSS va keyingi shablon siklini osonlashtiradi.\nHozir kartalar qo‘lda yozilgan. Keyin server nom va tavsifni maʼlumotdan qo‘yishi mumkin.',
 '<div class="courses"><article class="card"><h3>HTML &amp; CSS</h3><p>Build a page.</p><a href="#apply">Choose course</a></article><article class="card"><h3>Python</h3><p>Process data.</p><a href="#apply">Choose course</a></article></div>\n<h2 id="apply">Application</h2>',
 '.courses { display: grid; gap: 16px; grid-template-columns: repeat(2,minmax(0,1fr)); }\n.card { padding: 20px; border: 1px solid #7960a8; border-radius: 12px; }'),
 screen('form','code','Свяжите выбор и данные заявки\nКаждое поле имеет name; label связан через for/id. Значения option остаются стабильными кодами. required помогает до отправки, но не заменяет серверную проверку.\nФорма из примера — полноценный HTML-интерфейс, однако preview не отправляет данные и не обещает сохранения.',
 'Tanlov va ariza maʼlumotini bog‘lang\nHar maydonda name, labelda for/id bog‘lanishi bor. option qiymatlari barqaror koddir. required yuborishdan oldin yordam beradi, server tekshiruvini almashtirmaydi.\nNamuna haqiqiy HTML interfeysidir, ammo preview maʼlumot yubormaydi va saqlashni vaʼda qilmaydi.',
 '<form action="/enroll/" method="post"><p><label for="name">Name</label><input id="name" name="student" required></p><p><label for="email">Email</label><input id="email" name="email" type="email" required></p><p><label for="course">Course</label><select id="course" name="course"><option value="html">HTML</option><option value="python">Python</option></select></p><button type="submit">Apply</button></form>'),
 screen('styles','explanation','Оформляйте слоями\n1. Общие box-sizing, шрифт, line-height и цвета.\n2. Контейнер с width/max-width и отступами.\n3. Карточки и форма: padding, границы и поля.\n4. Раскладка и media query.\n5. Фокус и проверка длинного текста.\nПосле каждого слоя обновляйте браузер. Так легче найти правило, которое вызвало проблему.',
 'Bezakni qatlamlab qo‘shing\n1. Umumiy box-sizing, shrift, line-height va ranglar.\n2. width/max-width va oraliqli konteyner.\n3. Karta va forma: padding, chegara va maydonlar.\n4. Maket va media query.\n5. Fokus va uzun matn tekshiruvi.\nHar qatlamdan keyin brauzerni yangilang. Muammo bergan qoidani shunday topish oson.'),
 screen('complete','code','Собранный пример для разбора\nПрочитайте структуру до копирования. Найдите класс, который создаёт сетку, правило ширины контейнера и media query. Затем заполните поля и перейдите к форме через ссылку карточки.\nЭтот пример — опора, а не готовая сдача: ваш проект должен содержать собственные названия, описания и объяснение решений.',
 'Tahlil uchun yig‘ilgan namuna\nNusxalashdan avval tuzilishni o‘qing. Tarmoq yaratuvchi sinf, konteyner kengligi va media queryni toping. Keyin maydonlarni to‘ldirib, karta havolasi orqali formaga o‘ting.\nBu tayanch namuna, tayyor topshiriq emas: loyihangizda o‘z nom, tavsif va qaror izohi bo‘lsin.',PAGE,CSS),
 lab('responsive-review','Проверка узкой и широкой версии\nМеняйте ширину результата. Найдите порог, после которого карточки становятся двумя колонками. Форма остаётся читаемой и ограниченной по ширине.\nПроверьте внутренние ссылки, выбор курса и ввод длинного имени. Отправка в демонстрации отключена.',
 'Tor va keng variantni tekshirish\nNatija kengligini o‘zgartiring. Kartalar ikki ustun bo‘ladigan chegarani toping. Forma o‘qiladigan va kengligi cheklangan bo‘lib qoladi.\nIchki havola, kurs tanlash va uzun ism kiritishni tekshiring. Namunada yuborish o‘chirilgan.',PAGE,CSS,kind='viewport'),
 screen('independent','explanation','Самостоятельная сборка — 35 минут\nСоздайте новый каталог проекта. Не копируйте весь экран целиком: начните со своего плана и добавляйте блоки по одному. Сделайте минимум три курса, разные по длине описания, и форму заявки.\nПриоритет: правильная структура и работающий маршрут. Затем примените общий CSS и адаптивность. Периодически сохраняйте и проверяйте результат, а не ждите конца всей вёрстки.',
 'Mustaqil yig‘ish — 35 daqiqa\nYangi loyiha papkasini yarating. Butun ekranni birdan nusxalamang: o‘z rejangizdan boshlab, bloklarni bittadan qo‘shing. Kamida uch kurs, turli uzunlikdagi tavsif va ariza formasini yarating.\nUstuvorlik: to‘g‘ri tuzilish va ishlaydigan yo‘l. Keyin umumiy CSS va moslashuvchanlik. Butun maket tugashini kutmay, tez-tez saqlab tekshiring.'),
 screen('peer-review','explanation','Приёмка в паре — 15 минут\nПартнёр открывает ваш index.html без ваших устных инструкций. Он находит курс, переходит к заявке и заполняет её клавиатурой. Потом проверяет узкое окно и масштаб 200%.\nЗапишите три наблюдения: что получилось, где возникла трудность, какое правило исправит её. Не оценивайте только цвет и количество декоративных эффектов.',
 'Juftlikda qabul qilish — 15 daqiqa\nSherik index.htmlni og‘zaki yo‘riqnomasiz ochadi. Kursni topib, arizaga o‘tadi va klaviaturada to‘ldiradi. Keyin tor oyna va 200% masshtabni tekshiradi.\nUch kuzatuv yozing: nima ishladi, qayerda qiyinchilik bo‘ldi, qaysi qoida tuzatadi. Faqat rang va bezak miqdorini baholamang.'),
 check('submission','Контроль данных формы\nУ заявки четыре доступных именованных поля: student, email, course и comment. Все включены; дополнительных полей и именованной кнопки нет. Сколько пар ключ–значение подготовит заполненная форма?',
 'Forma maʼlumotini nazorat qiling\nArizada to‘rtta faol nomlangan maydon bor: student, email, course va comment. Hammasi yoqilgan; qo‘shimcha maydon va nomlangan tugma yo‘q. To‘ldirilgan forma nechta kalit–qiymat jufti tayyorlaydi?',4,'Каждое из четырёх обычных именованных полей даёт одну пару.','To‘rtta oddiy nomlangan maydonning har biri bitta juft beradi.'),
 screen('explain','explanation','Защитите решение — 10 минут\nПокажите путь подключения style.css; объясните один селектор; рассчитайте padding карточки; назовите причину breakpoint; покажите связь label/id и name/value.\nЕсли не можете объяснить правило, временно отключите его и посмотрите, что изменится. Умение диагностировать важнее запомненного набора строк.',
 'Qaroringizni tushuntiring — 10 daqiqa\nstyle.css ulanish yo‘lini ko‘rsating; bitta selektorni tushuntiring; karta paddingini hisoblang; breakpoint sababini ayting; label/id va name/value bog‘lanishini ko‘rsating.\nQoidani tushuntira olmasangiz, vaqtincha o‘chirib farqni ko‘ring. Tashxis qilish yodlangan qatorlardan muhimroq.'),
 screen('handoff','explanation','Что понадобится для backend-части\nHTML уже определяет имена данных и структуру результата. CSS отвечает за отображение. Следующий уровень обучения добавит сервер, который принимает запрос, проверяет данные и формирует ответ.\nСохраните чистые файлы, изображения и короткую инструкцию запуска. Не храните в учебной форме реальные пароли и личные заявки. Результат этой части — проверенный статический интерфейс.',
 'Backend qismiga nima kerak bo‘ladi\nHTML maʼlumot nomi va natija tuzilishini belgiladi. CSS ko‘rinishga javob beradi. Keyingi bosqich so‘rovni oladigan, maʼlumotni tekshiradigan va javob beradigan serverni qo‘shadi.\nToza fayl, rasm va qisqa ochish yo‘riqnomasini saqlang. O‘quv formasida haqiqiy parol va shaxsiy ariza saqlamang. Bu qism natijasi tekshirilgan statik interfeysdir.'),
 screen('summary','summary','HTML/CSS-основа готова к следующему этапу\nВы прошли путь от элемента и атрибута до формы, CSS-правила, блочной модели и адаптивного каталога. Код объясним, данные имеют имена, содержание сохраняется на разных экранах.\nИтоговая самопроверка: создайте новый курс без нового CSS-компонента, добавьте поле с правильным name и label, найдите одну ошибку через инструменты браузера. Сохраните проект и список вопросов к преподавателю.',
 'HTML/CSS asosi keyingi bosqichga tayyor\nElement va atributdan forma, CSS qoidasi, blok modeli va moslashuvchi kataloggacha keldingiz. Kod tushuntiriladi, maʼlumot nomlangan, mazmun turli ekranda saqlanadi.\nYakuniy tekshiruv: yangi CSS komponentsiz kurs qo‘shing, to‘g‘ri name va labelli maydon qo‘shing, brauzer vositasida bitta xatoni toping. Loyiha va o‘qituvchiga savollar ro‘yxatini saqlang.')])
