import {useEffect,useRef,useState} from 'react';
import {monaco,MAX_CODE,OPTIONS,ui} from './core';
import type {EditorProps} from '../CodeEditor';
import './monaco.css';

const mac=typeof navigator!=='undefined'&&/Mac|iPhone|iPad/.test(navigator.platform);
const alt=mac?'Option':'Alt',cmd=mac?'Cmd':'Ctrl';
const words={
 ru:{suggest:'Подсказки',cursors:'Курсоров',keys:`Tab / Enter — принять подсказку · Shift+${alt}+↑/↓ — копия строки · ${alt}+↑/↓ — передвинуть строку · ${cmd}+D — выбрать следующее такое же · ${cmd}+Shift+L — изменить все одинаковые · ${alt}+клик — ещё курсор · ${cmd}+/ — комментарий`},
 uz:{suggest:'Maslahatlar',cursors:'Kursorlar',keys:`Tab / Enter — maslahatni qabul qilish · Shift+${alt}+↑/↓ — satr nusxasi · ${alt}+↑/↓ — satrni surish · ${cmd}+D — keyingi xuddi shundayini tanlash · ${cmd}+Shift+L — bir xillarini hammasini o‘zgartirish · ${alt}+bosish — yana kursor · ${cmd}+/ — izoh`},
};
/** One editor window. `setup` lets a language module attach its own behaviour to this editor only. */
export function MonacoSurface({label,value,onChange,mode,language,options,setup}:Omit<EditorProps,'bulma'>&{options?:monaco.editor.IStandaloneEditorConstructionOptions;setup?:(editor:monaco.editor.IStandaloneCodeEditor)=>monaco.IDisposable|void}){
 const host=useRef<HTMLDivElement>(null),editor=useRef<monaco.editor.IStandaloneCodeEditor|null>(null),change=useRef(onChange),initial=useRef(value),start=useRef(setup);
 const [cursors,setCursors]=useState(1),t=words[language];ui.language=language;change.current=onChange;start.current=setup;
 useEffect(()=>{
  if(!host.current)return;
  const model=monaco.editor.createModel(initial.current,mode);
  const view=monaco.editor.create(host.current,{...OPTIONS,...options,model,ariaLabel:label});
  editor.current=view;
  const extra=start.current?.(view);
  view.onDidChangeModelContent(()=>{
   if(model.getValueLength()>MAX_CODE){queueMicrotask(()=>view.trigger('limit','undo',null));return}
   change.current(model.getValue());
  });
  view.onDidChangeCursorSelection(()=>setCursors(view.getSelections()?.length||1));
  return()=>{editor.current=null;extra?.dispose();view.dispose();model.dispose()};
 // eslint-disable-next-line react-hooks/exhaustive-deps
 },[mode,label]);
 useEffect(()=>{initial.current=value;const model=editor.current?.getModel();if(model&&model.getValue()!==value)model.setValue(value)},[value]);
 return <div className="code-editor monaco-surface"><div className="code-editor-heading"><label onClick={()=>editor.current?.focus()}>{label}</label><button type="button" onClick={()=>{editor.current?.focus();editor.current?.trigger('button','editor.action.triggerSuggest',{})}}>{t.suggest} <kbd>Ctrl+Space</kbd></button></div>
  <div className="code-editor-surface" ref={host}/>
  <div className="code-editor-help"><p>{t.keys}</p>{cursors>1&&<p role="status">{t.cursors}: {cursors}</p>}</div>
 </div>;
}
