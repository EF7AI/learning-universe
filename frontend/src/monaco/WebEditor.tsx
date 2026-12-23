import type {EditorProps} from '../CodeEditor';
import {MonacoSurface} from './MonacoSurface';
import {bulmaModels,closeTags} from './web';

export function WebEditor({bulma,...props}:EditorProps){
 return <MonacoSurface key={String(bulma)} {...props} options={{quickSuggestions:{other:true,comments:false,strings:true},wordBasedSuggestions:'off',linkedEditing:true}} setup={editor=>{
  const model=editor.getModel()!;
  if(bulma)bulmaModels.add(model.uri.toString());
  const closing=props.mode==='html'?closeTags(editor):null;
  return {dispose(){bulmaModels.delete(model.uri.toString());closing?.dispose()}};
 }}/>;
}
