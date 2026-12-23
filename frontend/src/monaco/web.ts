/** HTML, CSS and Bulma only: the VS Code language services, Emmet and class names. */
import EditorWorker from 'monaco-editor/editor/editor.worker.js?worker';
import HtmlWorker from 'monaco-editor/language/html/html.worker.js?worker';
import CssWorker from 'monaco-editor/language/css/css.worker.js?worker';
import 'monaco-editor/languages/definitions/html/register.js';
import 'monaco-editor/languages/definitions/css/register.js';
import 'monaco-editor/languages/features/html/register.js';
import 'monaco-editor/languages/features/css/register.js';
import {emmetHTML,emmetCSS} from 'emmet-monaco-es';
import {monaco,registerWorker} from './core';
import {bulmaClassNames,tagToClose} from './webHelp';

registerWorker('editor',()=>new EditorWorker());
registerWorker('html',()=>new HtmlWorker());
registerWorker('css',()=>new CssWorker());
emmetHTML(monaco as never,['html']);
emmetCSS(monaco as never,['css']);

/** VS Code closes a tag right after `>`; Monaco alone does not. */
export function closeTags(editor:monaco.editor.IStandaloneCodeEditor):monaco.IDisposable{
 return editor.onDidChangeModelContent(event=>{
  if(event.isUndoing||event.isRedoing||event.isFlush||event.changes.length!==1||event.changes[0].text!=='>')return;
  queueMicrotask(()=>{
   const model=editor.getModel(),position=editor.getPosition();if(!model||!position||(editor.getSelections()?.length||1)>1)return;
   const offset=model.getOffsetAt(position),code=model.getValue(),name=tagToClose(code.slice(0,offset),code.slice(offset));
   if(!name)return;
   editor.executeEdits('close-tag',[{range:monaco.Range.fromPositions(position),text:`</${name}>`}],[monaco.Selection.fromPositions(position)]);
  });
 });
}

export const bulmaModels=new Set<string>();
let classes:Promise<string[]>|null=null;
monaco.languages.registerCompletionItemProvider('html',{
 triggerCharacters:['"',' ','-'],
 async provideCompletionItems(model,position){
  if(!bulmaModels.has(model.uri.toString()))return {suggestions:[]};
  const line=model.getValueInRange(new monaco.Range(Math.max(1,position.lineNumber-5),1,position.lineNumber,position.column));
  const open=line.match(/\bclass\s*=\s*"([^"<>]*)$/);if(!open)return {suggestions:[]};
  classes??=fetch(import.meta.env.BASE_URL+'vendor/bulma-1.0.4.min.css').then(r=>{if(!r.ok)throw new Error();return r.text()}).then(bulmaClassNames);
  let names:string[]=[];try{names=await classes}catch{classes=null}
  const prefix=open[1].match(/[^\s]*$/)![0],used=new Set(open[1].split(/\s+/).slice(0,-1));
  const range=new monaco.Range(position.lineNumber,position.column-prefix.length,position.lineNumber,position.column);
  return {suggestions:names.filter(name=>!used.has(name)).map(name=>({label:name,kind:monaco.languages.CompletionItemKind.Value,insertText:name,detail:'Bulma',range,sortText:(/^(is|has)-/.test(name)?'1':'0')+name}))};
 },
});
