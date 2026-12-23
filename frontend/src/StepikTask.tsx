import {HtmlLessonText} from './HtmlLessonText';
import type {TaskTest} from './learning';
import type {Language} from './worlds';

/** Statement in the Stepik layout: paragraphs; a section is «**Heading**» on its own line, then the text. */
export function TaskStatement({text}:{text:string}){
 return <div className="task-statement">{text.split('\n\n').map((paragraph,i)=>{
  const [first,...rest]=paragraph.split('\n'),heading=rest.length>0&&/^\*\*[^*]+\*\*$/.test(first);
  return heading?<section key={i}><h5>{first.slice(2,-2)}</h5><p><HtmlLessonText text={rest.join('\n')}/></p></section>:<p key={i}><HtmlLessonText text={paragraph}/></p>;
 })}</div>;
}

/** «Тестовые данные»: input (or function call) and output of every test side by side. */
export function TaskTests({tests,language}:{tests:TaskTest[];language:Language}){
 const ru=language==='ru',calls=tests.some(test=>test.call!==undefined),cell=(value:string)=><pre>{value.replace(/\n$/,'')}</pre>;
 return <div className="task-tests"><h5>{ru?'Тестовые данные':'Test maʼlumotlari'}</h5>
  <table><thead><tr><th scope="col">{ru?'№ теста':'Test №'}</th><th scope="col">{calls?(ru?'Вызов функции':'Funksiya chaqiruvi'):ru?'Входные данные':'Kiruvchi maʼlumotlar'}</th><th scope="col">{ru?'Выходные данные':'Chiquvchi maʼlumotlar'}</th></tr></thead>
  <tbody>{tests.map((test,i)=><tr key={i}><th scope="row">{i+1}</th><td>{cell(test.call??test.input??'')}</td><td>{cell(test.output)}</td></tr>)}</tbody></table>
  {calls&&<p className="task-tests-note">{ru?'Напишите в редакторе функцию, под ней вставьте вызов из таблицы и запустите код.':'Muharrirda funksiyani yozing, uning ostiga jadvaldagi chaqiruvni qo‘ying va kodni ishga tushiring.'}</p>}
 </div>;
}
