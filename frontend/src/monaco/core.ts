/** Shared VS Code core: editor features, Dark+ theme and default options. Languages live in python.ts and web.ts. */
import * as monaco from 'monaco-editor/editor/editor.api.js';
import 'monaco-editor/features/register.all.js';

export {monaco};
export type Monaco=typeof monaco;
export const MAX_CODE=20000;
/** Page language for the suggestion notes («ru / uz» in pythonHelp.ts). */
export const ui={language:'ru' as 'ru'|'uz'};
export type WorkerFactory=()=>Worker;
const factories:Record<string,WorkerFactory>={};
export function registerWorker(label:string,create:WorkerFactory){factories[label]=create}
self.MonacoEnvironment={getWorker:(_id:string,label:string)=>(factories[label]||factories.editor)()};

monaco.editor.defineTheme('vscode-dark-plus',{base:'vs-dark',inherit:true,colors:{'editor.background':'#1e1e1e'},rules:[
 {token:'keyword.control',foreground:'C586C0'},{token:'keyword',foreground:'569CD6'},{token:'function',foreground:'DCDCAA'},
 {token:'class',foreground:'4EC9B0'},{token:'variable',foreground:'9CDCFE'},{token:'constant',foreground:'569CD6'},
 {token:'number',foreground:'B5CEA8'},{token:'string',foreground:'CE9178'},{token:'string.escape',foreground:'D7BA7D'},
 {token:'comment',foreground:'6A9955'},{token:'operator',foreground:'D4D4D4'},
 {token:'tag',foreground:'569CD6'},{token:'attribute.name',foreground:'9CDCFE'},{token:'attribute.value',foreground:'CE9178'},
]});

/** The same defaults as a fresh VS Code window on a Mac. */
export const OPTIONS:monaco.editor.IStandaloneEditorConstructionOptions={
 theme:'vscode-dark-plus',fontFamily:'Menlo, Monaco, "JetBrains Mono", "Courier New", monospace',fontSize:14,lineHeight:21,
 tabSize:4,insertSpaces:true,detectIndentation:false,autoIndent:'full',automaticLayout:true,minimap:{enabled:false},
 scrollBeyondLastLine:false,padding:{top:12,bottom:12},fixedOverflowWidgets:true,lineNumbersMinChars:3,folding:true,
 scrollbar:{alwaysConsumeMouseWheel:false},stickyScroll:{enabled:false},tabCompletion:'on',snippetSuggestions:'inline',
 suggest:{showWords:true,preview:false,snippetsPreventQuickSuggestions:true},wordBasedSuggestions:'currentDocument',quickSuggestions:{other:true,comments:false,strings:false},
 autoClosingBrackets:'languageDefined',autoClosingQuotes:'languageDefined',multiCursorModifier:'alt',formatOnPaste:false,
};
