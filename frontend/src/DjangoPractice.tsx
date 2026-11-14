import {useEffect,useState} from 'react';
import {api} from './api';
import {Code} from './LessonView';
import {TaskText} from './TaskText';
import {lessonText,type Lesson} from './learning';
import type {Language} from './worlds';
import './djangoVisuals.css';

/** «Практика» tab of a Django notes lesson: tasks done on the student's own computer. */
export function DjangoPractice({slug,language,accessStatus}:{slug:string;language:Language;accessStatus:string}){
 const [lesson,setLesson]=useState<Lesson|null>(null),[error,setError]=useState(''),t=lessonText[language],ru=language==='ru';
 useEffect(()=>{let active=true;setError('');api<Lesson>(`content/${encodeURIComponent(slug)}/?lang=${language}`).then(v=>{if(active)setLesson(v)}).catch(e=>{if(active)setError(e.message)});return()=>{active=false}},[slug,language,accessStatus]);
 if(error)return <p role="alert">{error==='access_required'?t.locked:t.error}</p>;
 if(!lesson)return <p role="status">{t.loading}</p>;
 const tasks=lesson.blocks.filter(b=>b.key.endsWith('-instructions'));
 return <section className="dj-practice">
  <h2>{lesson.title}</h2><p>{lesson.summary}</p>
  {tasks.map((task,i)=>{const [title,...steps]=task.text.split('\n');const solution=lesson.blocks.find(b=>b.key===task.key.replace('-instructions','-solution'));
   return <article className="dj-practice-task" key={task.key}><h3>{i+1}. {title}</h3><ol>{steps.map(step=><li key={step}><TaskText text={step}/></li>)}</ol>
    {task.hint&&<p className="dj-practice-check"><strong>{ru?'Проверка: ':'Tekshiruv: '}</strong><TaskText text={task.hint}/></p>}
    {solution&&<details><summary>{ru?'Показать команды':'Buyruqlarni ko‘rsatish'}</summary><Code code={solution.code} label={solution.config.file||'Терминал'} language={language}/></details>}
   </article>})}
 </section>;
}
