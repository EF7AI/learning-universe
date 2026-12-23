import type {EditorProps} from '../CodeEditor';
import {MonacoSurface} from './MonacoSurface';
import './python';

export function PythonEditor(props:Omit<EditorProps,'bulma'>){return <MonacoSurface {...props}/>}
