/** Python suggestions of this course: builtins, keyword snippets and methods by a simple guess of the type. */
export type Entry={label:string;insert:string;detail:string;kind:'function'|'method'|'keyword'|'snippet'|'module'|'constant'};
const list=(kind:Entry['kind'],text:string):Entry[]=>text.trim().split('\n').map(line=>{const [label,insert,detail]=line.split('|');return {label,insert:insert.replace(/\\n/g,'\n').replace(/\\t/g,'\t'),detail,kind}});
export const BUILTINS=list('function',`
print|print($0)|вывести / chiqarish
input|input($0)|прочитать строку / satr o‘qish
int|int($0)|в целое число / butun songa
float|float($0)|в дробное число / kasr songa
str|str($0)|в строку / satrga
bool|bool($0)|True / False
len|len($0)|длина / uzunlik
type|type($0)|тип / tur
range|range($0)|ряд чисел / sonlar qatori
sum|sum($0)|сумма / yig‘indi
max|max($0)|наибольшее / eng katta
min|min($0)|наименьшее / eng kichik
abs|abs($0)|модуль / modul
round|round($0)|округлить / yaxlitlash
sorted|sorted($0)|новый список по порядку / tartiblangan ro‘yxat
list|list($0)|список / ro‘yxat
tuple|tuple($0)|кортеж / kortej
dict|dict($0)|словарь / lug‘at
set|set($0)|множество / to‘plam
enumerate|enumerate($0)|номер и элемент / raqam va element
zip|zip($0)|пары из списков / ro‘yxatlardan juftlik
open|open($0)|открыть файл / faylni ochish
isinstance|isinstance($0)|проверить тип / turni tekshirish
super|super()|родительский класс / ota klass`);
export const KEYWORDS=list('keyword',`
and|and|и / va
or|or|или / yoki
not|not|не / emas
in|in|входит / ichida
is|is|тот же объект / o‘sha obyekt
break|break|остановить цикл / siklni to‘xtatish
continue|continue|следующий шаг / keyingi qadam
pass|pass|ничего / hech narsa
return|return $0|вернуть / qaytarish
raise|raise $0|вызвать ошибку / xato chaqirish
import|import $0|подключить модуль / modulni ulash
from|from \${1:module} import $0|из модуля / moduldan
as|as|под именем / nomi bilan
True|True|истина / rost
False|False|ложь / yolg‘on
None|None|нет значения / qiymat yo‘q`);
export const SNIPPETS=list('snippet',`
if|if \${1:condition}:\\n\\t$0|if
elif|elif \${1:condition}:\\n\\t$0|elif
else|else:\\n\\t$0|else
for|for \${1:item} in \${2:items}:\\n\\t$0|for … in
while|while \${1:condition}:\\n\\t$0|while
def|def \${1:name}(\${2}):\\n\\t$0|функция / funksiya
class|class \${1:Name}:\\n\\tdef __init__(self\${2}):\\n\\t\\t$0|класс / klass
try|try:\\n\\t$1\\nexcept \${2:ValueError}:\\n\\t$0|try … except
with|with open("\${1:file.txt}", "\${2:r}", encoding="utf-8") as file:\\n\\t$0|with open
main|if __name__ == "__main__":\\n\\t$0|главный файл / asosiy fayl`);
const methods=(text:string)=>list('method',text);
export const STRING=methods(`
upper|upper()|большими буквами / katta harflar
lower|lower()|маленькими буквами / kichik harflar
capitalize|capitalize()|первая буква большая / birinchi harf katta
title|title()|каждое слово с большой / har so‘z katta harfdan
strip|strip($0)|убрать по краям / chetlardan olib tashlash
split|split($0)|в список / ro‘yxatga
join|join($0)|соединить список / ro‘yxatni birlashtirish
replace|replace($0)|заменить / almashtirish
find|find($0)|индекс или -1 / indeks yoki -1
count|count($0)|сколько раз / necha marta
startswith|startswith($0)|начинается с / bilan boshlanadi
endswith|endswith($0)|заканчивается на / bilan tugaydi
isdigit|isdigit()|только цифры / faqat raqamlar
isalpha|isalpha()|только буквы / faqat harflar
lstrip|lstrip($0)|убрать слева / chapdan
rstrip|rstrip($0)|убрать справа / o‘ngdan`);
export const LIST=methods(`
append|append($0)|добавить в конец / oxiriga qo‘shish
extend|extend($0)|добавить все элементы / hammasini qo‘shish
insert|insert($0)|вставить по индексу / indeksga qo‘yish
remove|remove($0)|удалить значение / qiymatni o‘chirish
pop|pop($0)|забрать элемент / elementni olish
index|index($0)|индекс значения / qiymat indeksi
count|count($0)|сколько раз / necha marta
sort|sort($0)|отсортировать / tartiblash
reverse|reverse()|в обратном порядке / teskari tartibda
copy|copy()|копия / nusxa
clear|clear()|очистить / tozalash`);
export const DICT=methods(`
get|get($0)|значение или None / qiymat yoki None
keys|keys()|ключи / kalitlar
values|values()|значения / qiymatlar
items|items()|пары / juftliklar
update|update($0)|добавить пары / juftliklar qo‘shish
pop|pop($0)|удалить ключ / kalitni o‘chirish
copy|copy()|копия / nusxa
clear|clear()|очистить / tozalash`);
export const SET=methods(`
add|add($0)|добавить / qo‘shish
update|update($0)|добавить несколько / bir nechta qo‘shish
discard|discard($0)|убрать, если есть / bor bo‘lsa olib tashlash
remove|remove($0)|убрать / olib tashlash
union|union($0)|объединение / birlashma
intersection|intersection($0)|общие / umumiy
difference|difference($0)|разность / ayirma
copy|copy()|копия / nusxa`);
export const FILE=methods(`
read|read()|весь текст / butun matn
readline|readline()|одна строка / bitta qator
readlines|readlines()|список строк / qatorlar ro‘yxati
write|write($0)|записать / yozish
close|close()|закрыть / yopish`);
export const MODULES:Record<string,Entry[]>={
 math:list('function',`
sqrt|sqrt($0)|корень / ildiz
ceil|ceil($0)|округлить вверх / yuqoriga
floor|floor($0)|округлить вниз / pastga
pow|pow($0)|степень / daraja
gcd|gcd($0)|общий делитель / umumiy bo‘luvchi
pi|pi|3.14159…`),
 random:list('function',`
randint|randint($0)|случайное целое / tasodifiy butun son
choice|choice($0)|случайный элемент / tasodifiy element
shuffle|shuffle($0)|перемешать / aralashtirish
random|random()|от 0 до 1 / 0 dan 1 gacha`),
 json:list('function',`
load|load($0)|из файла / fayldan
loads|loads($0)|из строки / satrdan
dump|dump($0)|в файл / faylga
dumps|dumps($0)|в строку / satrga`),
};
const unique=(entries:Entry[])=>[...new Map(entries.map(e=>[e.label,e])).values()];

/** Guess what stands before the dot: a literal, a module, a class instance or a variable assigned earlier. */
export function membersOf(expression:string,code:string):Entry[]{
 const target=expression.trim(),kind=(text:string):Entry[]|null=>{
  const v=text.trim();
  if(/^[fr]?["']/.test(v)||/^(input|str)\(/.test(v)&&!/\)\.(split|count|find|index)\(/.test(v)||/\.(upper|lower|strip|title|capitalize|replace|join|read|readline)\([^()]*\)$/.test(v))return STRING;
  if(/^\[/.test(v)||/^(list|sorted)\(/.test(v)||/\.(split|readlines)\([^()]*\)$/.test(v))return LIST;
  if(/^\{\s*\}$/.test(v)||/^\{[^{}]*:/.test(v)||/^(dict|json\.loads?)\(/.test(v))return DICT;
  if(/^\{/.test(v)||/^set\(/.test(v))return SET;
  if(/^open\(/.test(v))return FILE;
  return null;
 };
 const literal=kind(target);if(literal)return literal;
 const name=target.match(/([A-Za-z_]\w*)$/)?.[1];if(!name||name!==target&&!/^self$/.test(name))return unique([...STRING,...LIST,...DICT]);
 for(const [module,entries] of Object.entries(MODULES))if(new RegExp(`^\\s*import\\s+${module}(\\s+as\\s+(\\w+))?\\s*$`,'m').exec(code)?.some((m,i)=>i===2&&m===name)||name===module&&new RegExp(`^\\s*import\\s+${module}\\s*$`,'m').test(code))return entries;
 const own=(body:string):Entry[]=>unique([
  ...[...body.matchAll(/^\s+def\s+((?!__)\w+)\s*\(/gm)].map((m):Entry=>({label:m[1],insert:`${m[1]}($0)`,detail:'метод / metod',kind:'method'})),
  ...[...body.matchAll(/\bself\.(\w+)\s*=/g)].map((m):Entry=>({label:m[1],insert:m[1],detail:'атрибут / atribut',kind:'constant'}))]);
 const classes=code.split(/^(?=class\s)/m).filter(part=>part.startsWith('class '));
 if(name==='self')return own(classes.at(-1)||'');
 if(new RegExp(`^\\s*with\\s+open\\(.*\\bas\\s+${name}\\s*:`,'m').test(code))return FILE;
 const assigned=[...code.matchAll(new RegExp(`^\\s*${name}\\s*=\\s*(.+)$`,'gm'))].at(-1)?.[1];
 if(assigned){
  const known=kind(assigned);if(known)return known;
  const made=assigned.match(/^([A-Z]\w*)\(/)?.[1],body=classes.find(part=>new RegExp(`^class\\s+${made}\\b`).test(part));
  if(made&&body){const parent=body.match(/^class\s+\w+\((\w+)/)?.[1],base=classes.find(part=>new RegExp(`^class\\s+${parent}\\b`).test(part));return own(body+(base||''))}
  if(/^(int|float|len|round|\d)/.test(assigned))return [];
 }
 return unique([...STRING,...LIST,...DICT]);
}
/** Functions, classes and variables of the student's own code. */
export function ownNames(code:string):Entry[]{
 const out:Entry[]=[];
 for(const m of code.matchAll(/^\s*def\s+((?!__)\w+)\s*\(/gm))out.push({label:m[1],insert:`${m[1]}($0)`,detail:'ваша функция / sizning funksiyangiz',kind:'function'});
 for(const m of code.matchAll(/^class\s+(\w+)/gm))out.push({label:m[1],insert:`${m[1]}($0)`,detail:'ваш класс / sizning klassingiz',kind:'function'});
 return unique(out);
}
