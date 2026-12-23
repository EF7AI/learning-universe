// @vitest-environment jsdom
import {afterEach,expect,it,vi} from 'vitest';
import {cleanup,render,screen} from '@testing-library/react';
import {PythonWorkspace} from './PythonWorkspace';
vi.mock('./CodeEditor',()=>({CodeEditor:()=><textarea aria-label="Код"/>}));
afterEach(cleanup);
it('puts the input block above the editor, closed by default',async()=>{
 render(<PythonWorkspace initial="" initialInput={'5\n'} language="ru"/>);
 const editor=await screen.findByLabelText('Код'),input=document.querySelector<HTMLDetailsElement>('.python-input')!;
 expect(input.compareDocumentPosition(editor)&Node.DOCUMENT_POSITION_FOLLOWING).toBeTruthy();expect(input.open).toBe(false);
});
