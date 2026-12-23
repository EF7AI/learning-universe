/** Python only: VS Code colours, indentation and the course suggestions. */
import EditorWorker from 'monaco-editor/editor/editor.worker.js?worker';
import {monaco,registerWorker,ui} from './core';
import {BUILTINS,KEYWORDS,SNIPPETS,membersOf,ownNames,type Entry} from './pythonHelp';

registerWorker('editor',()=>new EditorWorker());
const {languages}=monaco;
languages.register({id:'python',extensions:['.py']});
languages.setLanguageConfiguration('python',{
 comments:{lineComment:'#',blockComment:["'''","'''"]},
 brackets:[['{','}'],['[',']'],['(',')']],
 autoClosingPairs:[{open:'{',close:'}'},{open:'[',close:']'},{open:'(',close:')'},{open:'"',close:'"',notIn:['string','comment']},{open:"'",close:"'",notIn:['string','comment']}],
 surroundingPairs:[{open:'{',close:'}'},{open:'[',close:']'},{open:'(',close:')'},{open:'"',close:'"'},{open:"'",close:"'"}],
 onEnterRules:[
  {beforeText:/^\s*(?:def|class|for|if|elif|else|while|try|with|finally|except|async|match|case)\b.*:\s*(?:#.*)?$/,action:{indentAction:languages.IndentAction.Indent}},
  {beforeText:/^\s+(?:return\b.*|break|continue|pass|raise\b.*)\s*$/,action:{indentAction:languages.IndentAction.Outdent}},
 ],
 folding:{offSide:true},
});
languages.setMonarchTokensProvider('python',{
 defaultToken:'',
 control:['if','elif','else','for','while','break','continue','return','try','except','finally','raise','with','as','import','from','pass','yield','assert','del','async','await','match','case'],
 keywords:['def','class','and','or','not','in','is','lambda','global','nonlocal','True','False','None','self'],
 types:['int','str','float','bool','list','dict','set','tuple','type','range','object','super','enumerate','zip'],
 tokenizer:{
  root:[
   [/#.*$/,'comment'],
   [/(def)(\s+)([A-Za-z_]\w*)/,['keyword','white','function']],
   [/(class)(\s+)([A-Za-z_]\w*)/,['keyword','white','class']],
   [/[fF][rR]?"""/,{token:'string',next:'@fstring."""'}],[/[fF][rR]?'''/,{token:'string',next:"@fstring.'''"}],
   [/[fF][rR]?"/,{token:'string',next:'@fstring."'}],[/[fF][rR]?'/,{token:'string',next:"@fstring.'"}],
   [/[rRbBuU]{0,2}"""/,{token:'string',next:'@string."""'}],[/[rRbBuU]{0,2}'''/,{token:'string',next:"@string.'''"}],
   [/[rRbBuU]{0,2}"/,{token:'string',next:'@string."'}],[/[rRbBuU]{0,2}'/,{token:'string',next:"@string.'"}],
   [/\d[\d_]*(\.\d+)?([eE][-+]?\d+)?/,'number'],
   [/[A-Z]\w*(?:Error|Exception|Iteration)\b/,'class'],
   [/[A-Za-z_]\w*(?=\s*\()/,{cases:{'@control':'keyword.control','@keywords':'keyword','@types':'class','@default':'function'}}],
   [/[A-Za-z_]\w*/,{cases:{'@control':'keyword.control','@keywords':'keyword','@types':'class','@default':'variable'}}],
   [/[{}()[\]]/,'@brackets'],[/[-+*/%=<>!&|^~]+/,'operator'],[/[,.:;]/,'delimiter'],
  ],
  string:[[/\\./,'string.escape'],[/"""|'''|["']/,{cases:{'$#==$S2':{token:'string',next:'@pop'},'@default':'string'}}],[/[^\\"']+/,'string']],
  fstring:[[/\{\{|\}\}/,'string'],[/\{/,{token:'keyword',next:'@expression'}],[/\\./,'string.escape'],[/"""|'''|["']/,{cases:{'$#==$S2':{token:'string',next:'@pop'},'@default':'string'}}],[/[^\\"'{}]+/,'string']],
  expression:[[/\}/,{token:'keyword',next:'@pop'}],[/:[^{}"']*(?=\})/,'keyword'],{include:'root'}],
 },
} as monaco.languages.IMonarchLanguage);

const kinds={function:languages.CompletionItemKind.Function,method:languages.CompletionItemKind.Method,keyword:languages.CompletionItemKind.Keyword,snippet:languages.CompletionItemKind.Snippet,module:languages.CompletionItemKind.Module,constant:languages.CompletionItemKind.Field};
languages.registerCompletionItemProvider('python',{
 triggerCharacters:['.'],
 provideCompletionItems(model,position){
  const word=model.getWordUntilPosition(position),line=model.getLineContent(position.lineNumber).slice(0,word.startColumn-1);
  const range=new monaco.Range(position.lineNumber,word.startColumn,position.lineNumber,word.endColumn);
  const item=(e:Entry,sort:string):monaco.languages.CompletionItem=>({label:e.kind==='snippet'?{label:e.label,description:'…'}:e.label,kind:kinds[e.kind],insertText:e.insert,insertTextRules:languages.CompletionItemInsertTextRule.InsertAsSnippet,detail:e.detail.split(' / ').at(ui.language==='ru'?0:-1),sortText:sort+e.label,range});
  const code=model.getValue();
  if(line.endsWith('.')){
   if(/\d\.$/.test(line)&&!/\w*[A-Za-z_]\w*\.$/.test(line))return {suggestions:[]};
   const expression=line.slice(0,-1).match(/((?:[fr]?"[^"]*"|[fr]?'[^']*'|\[[^[\]]*\]|\{[^{}]*\}|[\w.]+(?:\([^()]*\))?))$/)?.[1]||'';
   return {suggestions:membersOf(expression,code).map(e=>item(e,'0'))};
  }
  if(/^\s*(from|import)\s+$/.test(line))return {suggestions:['math','random','json'].map(name=>item({label:name,insert:name,detail:'модуль / modul',kind:'module'},'0'))};
  const start=/^\s*$/.test(line);
  return {suggestions:[...ownNames(code).map(e=>item(e,'0')),...(start?SNIPPETS.map(e=>item(e,'1')):[]),...BUILTINS.map(e=>item(e,'2')),...KEYWORDS.map(e=>item(e,'3'))]};
 },
});
