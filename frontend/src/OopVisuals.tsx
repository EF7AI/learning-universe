import {useState,type ReactNode} from 'react';
import {ArrowLeft,ArrowRight,RotateCcw,Plus,Home,Cookie,Dog,Cat,Smartphone,PhoneCall,Camera,Package} from 'lucide-react';
import type {Language} from './worlds';
import {OopInlineText} from './OopText';
import './oopVisuals.css';

export type OopVisualKind='objects'|'principles'|'class-object'|'vocab'|'init-steps'|'self'|'courier';
type Props={language:Language};
const pick=(language:Language,ru:string,uz:string)=>language==='ru'?ru:uz;

function Caption({children}:{children:string}){return <p className="oopv-caption" aria-live="polite"><OopInlineText text={children}/></p>}
function Field({name,value,empty=false}:{name:string;value:string;empty?:boolean}){
 return <div className={`oopv-field${empty?' is-empty':''}`}><span>{name}</span><code>{value}</code></div>;
}

/* 1. Intro: one Phone class, objects created on demand, charge() changes only one object. */
function Objects({language}:Props){
 const presets:[string,number][]=[['Samsung',30],['iPhone',45],['Xiaomi',70]];
 const [count,setCount]=useState(1),[battery,setBattery]=useState(presets.map(p=>p[1])),[last,setLast]=useState<number|null>(null);
 const reset=()=>{setCount(1);setBattery(presets.map(p=>p[1]));setLast(null)};
 const caption=last!==null?pick(language,`\`phone_${last+1}.charge()\` — заряд 100 только у этого телефона. У остальных заряд прежний: у каждого объекта свои данные.`,`\`phone_${last+1}.charge()\` — faqat shu telefonda zaryad 100. Qolganlarida zaryad o‘zgarmadi: har bir obyektning o‘z ma’lumoti bor.`)
  :count<3?pick(language,'Класс `Phone` один. Нажмите «Создать объект» — появится ещё один телефон по тому же шаблону.','`Phone` klassi bitta. «Obyekt yaratish»ni bosing — shu andoza bo‘yicha yana bitta telefon paydo bo‘ladi.')
  :pick(language,'Три объекта одного класса. Теперь нажмите `charge()` у любого телефона.','Bitta klassning uchta obyekti. Endi istalgan telefonda `charge()` ni bosing.');
 return <div className="oopv">
  <div className="oopv-row">
   <div className="oopv-class"><small>{pick(language,'КЛАСС · шаблон','KLASS · andoza')}</small><strong>Phone</strong><Field name={pick(language,'данные','ma’lumot')} value="brand, battery" empty/><Field name={pick(language,'действия','amallar')} value="call(), charge()" empty/></div>
   <div className="oopv-arrow"><ArrowRight size={26}/><button className="oopv-btn" disabled={count>=3} onClick={()=>{setCount(count+1);setLast(null)}}><Plus size={16}/>{pick(language,'Создать объект','Obyekt yaratish')}</button></div>
   <div className="oopv-objects">{presets.slice(0,count).map(([brand],i)=><div key={brand} className={`oopv-object${last===i?' is-hot':''}`}>
    <small>{pick(language,'ОБЪЕКТ','OBYEKT')} · phone_{i+1}</small><Smartphone size={30} strokeWidth={1.4}/>
    <Field name="brand" value={`"${brand}"`}/><Field name="battery" value={String(battery[i])}/>
    <span className="oopv-battery"><span style={{width:`${battery[i]}%`}}/></span>
    <button className="oopv-btn small" onClick={()=>{const b=[...battery];b[i]=100;setBattery(b);setLast(i)}}>charge()</button>
   </div>)}</div>
  </div>
  <Caption>{caption}</Caption>
  <button className="oopv-reset" onClick={reset}><RotateCcw size={14}/>{pick(language,'Сначала','Boshidan')}</button>
 </div>;
}

/* 2. Four principles: one click — one small picture. */
function Principles({language}:Props){
 const [active,setActive]=useState(0);
 const names=language==='ru'?['Абстракция','Инкапсуляция','Наследование','Полиморфизм']:['Abstraksiya','Inkapsulyatsiya','Vorislik','Polimorfizm'];
 const short=language==='ru'?['видим только нужное','данные и действия вместе','берём всё от родителя','одна команда — разный результат']:['faqat keraklisini ko‘ramiz','ma’lumot va amal birga','ota-klassdan hammasini olamiz','bitta buyruq — turli natija'];
 const scenes:ReactNode[]=[
  <div className="oopv-scene" key="a"><div className="oopv-box is-front"><small>{pick(language,'ВЫ ВИДИТЕ','SIZ KO‘RASIZ')}</small><PhoneCall size={28}/><code>call()</code></div><ArrowRight/><div className="oopv-box is-hidden"><small>{pick(language,'СКРЫТО ВНУТРИ','ICHKARIDA YASHIRIN')}</small><span>{pick(language,'сигнал → антенна → сеть → связь','signal → antenna → tarmoq → aloqa')}</span></div></div>,
  <div className="oopv-scene" key="b"><div className="oopv-capsule"><small>{pick(language,'ОДИН ОБЪЕКТ','BITTA OBYEKT')} · phone</small><Field name={pick(language,'данные','ma’lumot')} value="battery = 45"/><Field name={pick(language,'действие','amal')} value="charge() → battery = 100"/></div></div>,
  <div className="oopv-scene" key="c"><div className="oopv-box"><small>{pick(language,'РОДИТЕЛЬ','OTA-KLASS')}</small><strong>Phone</strong><code>call(), charge()</code></div><ArrowRight/><div className="oopv-box is-front"><small>{pick(language,'НАСЛЕДНИК','VORIS')}</small><strong>Smartphone</strong><code>call(), charge()</code><code className="oopv-new"><Camera size={13}/> + photo()</code></div></div>,
  <div className="oopv-scene" key="d"><code className="oopv-command">sound()</code><div className="oopv-fork"><div className="oopv-box"><Dog size={26}/><span>Dog → "Woof"</span></div><div className="oopv-box"><Cat size={26}/><span>Cat → "Meow"</span></div></div></div>
 ];
 return <div className="oopv">
  <div className="oopv-tabs" role="group">{names.map((name,i)=><button key={name} aria-pressed={active===i} onClick={()=>setActive(i)}><b>{name}</b><span>{short[i]}</span></button>)}</div>
  {scenes[active]}
  <Caption>{[
   pick(language,'**Абстракция**: нажимаем `call()` и не думаем, как устроена связь внутри.','**Abstraksiya**: `call()` ni bosamiz va ichkarida aloqa qanday ishlashini o‘ylamaymiz.'),
   pick(language,'**Инкапсуляция**: заряд и действие «зарядить» лежат в одном объекте.','**Inkapsulyatsiya**: zaryad va «zaryadlash» amali bitta obyektda turadi.'),
   pick(language,'**Наследование**: смартфон умеет всё, что телефон, и ещё снимает фото.','**Vorislik**: smartfon telefon qila oladigan hamma narsani qiladi va yana suratga oladi.'),
   pick(language,'**Полиморфизм**: команда одна — `sound()`, а результат у каждого свой.','**Polimorfizm**: buyruq bitta — `sound()`, natija esa har birida o‘zgacha.')][active]}</Caption>
 </div>;
}

/* 3. Class and object: template with empty slots, objects with own values. */
function ClassObject({language}:Props){
 type Example={id:string;label:string;icon:ReactNode;template:string;fields:string[];objects:{name:string;values:string[]}[]};
 const examples:Example[]=[
  {id:'house',label:pick(language,'Чертёж и дома','Chizma va uylar'),icon:<Home size={28} strokeWidth={1.4}/>,template:pick(language,'Чертёж дома','Uy chizmasi'),fields:[pick(language,'хозяин','egasi'),pick(language,'цвет','rangi')],
   objects:[{name:pick(language,'дом 1','1-uy'),values:[pick(language,'Каримовы','Karimovlar'),pick(language,'синий','ko‘k')]},{name:pick(language,'дом 2','2-uy'),values:[pick(language,'Юсуповы','Yusupovlar'),pick(language,'белый','oq')]},{name:pick(language,'дом 3','3-uy'),values:[pick(language,'Алиевы','Aliyevlar'),pick(language,'зелёный','yashil')]}]},
  {id:'cookie',label:pick(language,'Форма и печенье','Qolip va pechene'),icon:<Cookie size={28} strokeWidth={1.4}/>,template:pick(language,'Форма-звёздочка','Yulduzcha qolip'),fields:[pick(language,'форма','shakli'),pick(language,'украшение','bezagi')],
   objects:[{name:pick(language,'печенье 1','1-pechene'),values:[pick(language,'звезда','yulduz'),pick(language,'шоколад','shokolad')]},{name:pick(language,'печенье 2','2-pechene'),values:[pick(language,'звезда','yulduz'),pick(language,'орехи','yong‘oq')]},{name:pick(language,'печенье 3','3-pechene'),values:[pick(language,'звезда','yulduz'),pick(language,'без украшения','bezaksiz')]}]},
  {id:'python',label:pick(language,'В Python','Python da'),icon:<Dog size={28} strokeWidth={1.4}/>,template:'class Dog',fields:['name','age'],
   objects:[{name:'rex = Dog("Rex", 3)',values:['"Rex"','3']},{name:'spot = Dog("Spot", 5)',values:['"Spot"','5']},{name:'bim = Dog("Bim", 1)',values:['"Bim"','1']}]},
 ];
 const [id,setId]=useState('house'),[count,setCount]=useState(1);
 const ex=examples.find(e=>e.id===id)!;
 return <div className="oopv">
  <div className="oopv-tabs three" role="group">{examples.map(e=><button key={e.id} aria-pressed={id===e.id} onClick={()=>{setId(e.id);setCount(1)}}><b>{e.label}</b></button>)}</div>
  <div className="oopv-row">
   <div className="oopv-class"><small>{pick(language,'КЛАСС · шаблон','KLASS · andoza')}</small>{ex.icon}<strong>{ex.template}</strong>{ex.fields.map(f=><Field key={f} name={f} value="?" empty/>)}</div>
   <div className="oopv-arrow"><ArrowRight size={26}/><button className="oopv-btn" disabled={count>=3} onClick={()=>setCount(count+1)}><Plus size={16}/>{pick(language,'Создать объект','Obyekt yaratish')}</button></div>
   <div className="oopv-objects">{ex.objects.slice(0,count).map(o=><div className="oopv-object" key={o.name}><small>{pick(language,'ОБЪЕКТ','OBYEKT')}</small>{ex.icon}<strong className="oopv-object-name">{o.name}</strong>{ex.fields.map((f,i)=><Field key={f} name={f} value={o.values[i]}/>)}</div>)}</div>
  </div>
  <Caption>{count===1?pick(language,'У шаблона поля пустые (`?`): он только описывает. Значения появляются у объекта. Нажмите «Создать объект».','Andozada maydonlar bo‘sh (`?`): u faqat tasvirlaydi. Qiymatlar obyektda paydo bo‘ladi. «Obyekt yaratish»ni bosing.')
   :pick(language,`Шаблон один — объектов уже ${count}. Поля одинаковые, значения у каждого свои.`,`Andoza bitta — obyektlar allaqachon ${count} ta. Maydonlar bir xil, qiymatlar har birida o‘zgacha.`)}</Caption>
 </div>;
}

/* 4. Vocabulary: four words highlighted in one small class. */
function Vocab({language}:Props){
 const lines:[string,string][]=[['class Student:','class'],['    def __init__(self, name, age):',''],['        self.name = name','attr'],['        self.age = age','attr'],['',''],['    def say_hi(self):','method'],['        print("Hi, I am", self.name)','method'],['',''],['madina = Student("Madina", 20)','object'],['madina.say_hi()','method']];
 const words:[string,string,string][]=[
  ['class',pick(language,'Класс','Klass'),pick(language,'**Класс** — шаблон. Строка `class Student:` описывает, какими будут все студенты.','**Klass** — andoza. `class Student:` qatori barcha talabalar qanday bo‘lishini tasvirlaydi.')],
  ['object',pick(language,'Объект','Obyekt'),pick(language,'**Объект** — конкретный студент `madina`, созданный по шаблону `Student(...)`.','**Obyekt** — `Student(...)` andozasi bo‘yicha yaratilgan aniq talaba `madina`.')],
  ['attr',pick(language,'Атрибуты','Atributlar'),pick(language,'**Атрибуты** — данные объекта: `self.name`, `self.age`. Это существительные: у студента есть имя и возраст.','**Atributlar** — obyekt ma’lumoti: `self.name`, `self.age`. Bular otlar: talabaning ismi va yoshi bor.')],
  ['method',pick(language,'Методы','Metodlar'),pick(language,'**Методы** — действия объекта: функция `say_hi` внутри класса. Это глаголы: студент здоровается.','**Metodlar** — obyekt amallari: klass ichidagi `say_hi` funksiyasi. Bular fe’llar: talaba salomlashadi.')],
 ];
 const [active,setActive]=useState('class');
 return <div className="oopv">
  <div className="oopv-tabs" role="group">{words.map(([id,label])=><button key={id} className={`is-${id}`} aria-pressed={active===id} onClick={()=>setActive(id)}><b>{label}</b></button>)}</div>
  <pre className="oopv-code">{lines.map(([text,kind],i)=><span key={i} className={kind===active?`is-on is-${kind}`:''}>{text||' '}{'\n'}</span>)}</pre>
  <Caption>{words.find(w=>w[0]===active)![2]}</Caption>
 </div>;
}

/* Memory picture shared by init-steps, self and courier. */
function Memory({title,fields,hot,note}:{title:string;fields:[string,string][];hot?:string;note?:string}){
 return <div className="oopv-object oopv-memory"><small>{title}</small>{fields.length===0?<span className="oopv-empty">{note}</span>:fields.map(([k,v])=><div key={k} className={hot===k?'is-hot-field':''}><Field name={k} value={v}/></div>)}</div>;
}

/* 5. Dog("Rex", 3) step by step: __new__ creates, __init__ fills. */
function InitSteps({language}:Props){
 const [step,setStep]=useState(0);
 const obj=pick(language,'объект №1','1-obyekt');
 const steps:{line:string;text:string;params:[string,string][];fields:[string,string][];hot?:string;rex?:boolean}[]=[
  {line:'rex = Dog("Rex", 3)',text:pick(language,'Python видит вызов класса `Dog(...)` — надо создать собаку.','Python `Dog(...)` klass chaqiruvini ko‘radi — it yaratish kerak.'),params:[],fields:[]},
  {line:'__new__',text:pick(language,'`__new__` (создатель) делает **пустой** объект. Мы этот метод не пишем — Python вызывает его сам.','`__new__` (yaratuvchi) **bo‘sh** obyekt yasaydi. Bu metodni biz yozmaymiz — Python uni o‘zi chaqiradi.'),params:[],fields:[]},
  {line:'def __init__(self, name, age):',text:pick(language,'Python сам вызывает `__init__`: `self` = объект №1, `name` = "Rex", `age` = 3.','Python `__init__` ni o‘zi chaqiradi: `self` = 1-obyekt, `name` = "Rex", `age` = 3.'),params:[['self',obj],['name','"Rex"'],['age','3']],fields:[]},
  {line:'self.name = name',text:pick(language,'`self.name = name` — имя записано **в объект**.','`self.name = name` — ism **obyektga** yozildi.'),params:[['self',obj],['name','"Rex"'],['age','3']],fields:[['name','"Rex"']],hot:'name'},
  {line:'self.age = age',text:pick(language,'`self.age = age` — возраст тоже в объекте.','`self.age = age` — yosh ham obyektda.'),params:[['self',obj],['name','"Rex"'],['age','3']],fields:[['name','"Rex"'],['age','3']],hot:'age'},
  {line:'rex = …',text:pick(language,'`__init__` закончился: параметры исчезли, а объект с данными попал в переменную `rex`.','`__init__` tugadi: parametrlar yo‘qoldi, ma’lumotli obyekt esa `rex` o‘zgaruvchisiga tushdi.'),params:[],fields:[['name','"Rex"'],['age','3']],rex:true},
 ];
 const s=steps[step];
 return <div className="oopv">
  <div className="oopv-stepbar"><span>{pick(language,'Шаг','Qadam')} {step+1} / {steps.length}</span><code>{s.line}</code></div>
  <div className="oopv-row">
   <div className={`oopv-params${s.params.length?'':' is-gone'}`}><small>{pick(language,'ПАРАМЕТРЫ __init__','__init__ PARAMETRLARI')}</small>{s.params.length?s.params.map(([k,v])=><Field key={k} name={k} value={v}/>):<span className="oopv-empty">{step<2?pick(language,'ещё не вызван','hali chaqirilmagan'):pick(language,'исчезли','yo‘qoldi')}</span>}</div>
   <div className="oopv-arrow"><ArrowRight size={26}/></div>
   {step===0?<div className="oopv-object is-ghost"><small>{pick(language,'ОБЪЕКТА ЕЩЁ НЕТ','HALI OBYEKT YO‘Q')}</small></div>:<div>{s.rex&&<div className="oopv-label">rex →</div>}<Memory title={obj} fields={s.fields} hot={s.hot} note={pick(language,'пусто','bo‘sh')}/></div>}
  </div>
  <Caption>{s.text}</Caption>
  <div className="oopv-nav"><button className="oopv-btn" disabled={step===0} onClick={()=>setStep(step-1)}><ArrowLeft size={16}/>{pick(language,'Назад','Orqaga')}</button><button className="oopv-btn" disabled={step===steps.length-1} onClick={()=>setStep(step+1)}>{pick(language,'Далее','Keyingi')}<ArrowRight size={16}/></button></div>
 </div>;
}

/* 6. self: the same line works for whichever object is being created. */
function Self({language}:Props){
 const dogs:[string,string,string][]=[['rex','Rex','3'],['spot','Spot','5']];
 const [i,setI]=useState(0);const [v,name,age]=dogs[i];
 return <div className="oopv">
  <div className="oopv-tabs" role="group">{dogs.map(([d,n,a],j)=><button key={d} aria-pressed={i===j} onClick={()=>setI(j)}><b><code>{d} = Dog("{n}", {a})</code></b></button>)}</div>
  <div className="oopv-row">
   <pre className="oopv-code oopv-self-code"><span>{'def __init__(self, name, age):\n'}</span><span className="is-on is-attr">{'    self.name = name\n'}</span><span className="is-on is-attr">{'    self.age = age'}</span></pre>
   <div className="oopv-arrow"><span className="oopv-self-tag">self = {v}</span><ArrowRight size={26}/></div>
   <div><div className="oopv-label">{v} →</div><Memory title={pick(language,`объект ${v}`,`${v} obyekti`)} fields={[['name',`"${name}"`],['age',age]]}/></div>
  </div>
  <Caption>{pick(language,`Код в классе один и тот же. Сейчас создаётся \`${v}\`, поэтому \`self\` — это \`${v}\`, и \`self.name = name\` работает как \`${v}.name = "${name}"\`.`,`Klassdagi kod bir xil. Hozir \`${v}\` yaratilmoqda, shuning uchun \`self\` — bu \`${v}\`, va \`self.name = name\` xuddi \`${v}.name = "${name}"\` kabi ishlaydi.`)}</Caption>
 </div>;
}

/* 7. Parameter (courier) vs attribute (parcel). */
function Courier({language}:Props){
 const [after,setAfter]=useState(false);
 return <div className="oopv">
  <div className="oopv-tabs" role="group"><button aria-pressed={!after} onClick={()=>setAfter(false)}><b>{pick(language,'Во время __init__','__init__ ishlayotganda')}</b></button><button aria-pressed={after} onClick={()=>setAfter(true)}><b>{pick(language,'После __init__','__init__ dan keyin')}</b></button></div>
  <div className="oopv-row">
   <div className={`oopv-params${after?' is-gone':''}`}><small>{pick(language,'ПАРАМЕТР · курьер','PARAMETR · kuryer')}</small><Package size={26} strokeWidth={1.4}/>{after?<span className="oopv-empty">{pick(language,'dog_name исчез','dog_name yo‘qoldi')}</span>:<Field name="dog_name" value='"Rex"'/>}</div>
   <div className="oopv-arrow"><code>self.name = dog_name</code><ArrowRight size={26}/></div>
   <Memory title={pick(language,'АТРИБУТ · посылка в объекте','ATRIBUT · obyektdagi posilka')} fields={[['name','"Rex"']]} hot={after?undefined:'name'}/>
  </div>
  <Caption>{after?pick(language,'`__init__` закончился: параметра `dog_name` больше нет, а `self.name` остался в объекте. Поэтому `Dog("Rex").name` выводит `Rex`.','`__init__` tugadi: `dog_name` parametri endi yo‘q, `self.name` esa obyektda qoldi. Shuning uchun `Dog("Rex").name` `Rex` ni chiqaradi.')
   :pick(language,'Параметр `dog_name` принёс значение `"Rex"`, и мы положили его в объект: `self.name = dog_name`.','`dog_name` parametri `"Rex"` qiymatini olib keldi va biz uni obyektga joyladik: `self.name = dog_name`.')}</Caption>
 </div>;
}

export function OopVisual({kind,language}:{kind:OopVisualKind;language:Language}){
 switch(kind){
  case 'objects':return <Objects language={language}/>;
  case 'principles':return <Principles language={language}/>;
  case 'class-object':return <ClassObject language={language}/>;
  case 'vocab':return <Vocab language={language}/>;
  case 'init-steps':return <InitSteps language={language}/>;
  case 'self':return <Self language={language}/>;
  case 'courier':return <Courier language={language}/>;
 }
}
