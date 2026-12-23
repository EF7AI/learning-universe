import {Component,lazy,Suspense,type ReactNode} from 'react';
import {SimpleEditor} from './SimpleEditor';
import type {Language} from './worlds';
export {codeSuggestions,indentCode} from './editorSuggestions';

export type EditorMode='html'|'css'|'python';
export type EditorProps={label:string;value:string;onChange:(value:string)=>void;mode:EditorMode;language:Language;bulma?:boolean};

// Two separate editors on the same VS Code core (Monaco): nothing of one is loaded by the other.
const PythonEditor=lazy(()=>import('./monaco/PythonEditor').then(m=>({default:m.PythonEditor})));
const WebEditor=lazy(()=>import('./monaco/WebEditor').then(m=>({default:m.WebEditor})));

/** Monaco does not support phones: a mouse or trackpad and enough width are needed. */
export function canUseMonaco():boolean{
 return typeof window.matchMedia==='function'&&typeof Worker!=='undefined'&&window.matchMedia('(hover: hover) and (pointer: fine) and (min-width: 700px)').matches;
}
class Fallback extends Component<{fallback:ReactNode;children:ReactNode},{failed:boolean}>{
 state={failed:false};
 static getDerivedStateFromError(){return {failed:true}}
 render(){return this.state.failed?this.props.fallback:this.props.children}
}
export function CodeEditor({bulma=false,...props}:EditorProps){
 const simple=<SimpleEditor {...props}/>;
 if(!canUseMonaco())return simple;
 return <Fallback fallback={simple}><Suspense fallback={<div className="code-editor"><div className="code-editor-heading"><label>{props.label}</label></div><div className="code-editor-surface" aria-busy="true"/></div>}>
  {props.mode==='python'?<PythonEditor {...props}/>:<WebEditor {...props} bulma={bulma}/>}
 </Suspense></Fallback>;
}
