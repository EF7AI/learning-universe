// @vitest-environment jsdom
import {afterEach,expect,it} from 'vitest';
import {cleanup,render,screen} from '@testing-library/react';
import {TaskStatement,TaskTests} from './StepikTask';
import {taskPieces} from './taskExport';
import type {Lesson} from './learning';
afterEach(cleanup);
const text='Напишите программу с `input()`.\n\n**Формат входных данных**\nНа вход подаётся число.\n\n**Примечание.** Используйте `int()`.';
const tests=[{input:'17\n',output:'18\n'},{input:'9\n',output:'10\n'},{input:'',output:'1\n'}];
it('shows section headings, inline code and every test side by side',()=>{
 render(<><TaskStatement text={text}/><TaskTests tests={tests} language="ru"/></>);
 expect(screen.getByRole('heading',{name:'Формат входных данных'})).toBeTruthy();
 expect(screen.getByText('int()').tagName).toBe('CODE');
 const rows=screen.getAllByRole('row').slice(1);expect(rows).toHaveLength(3);
 expect([...rows[0].querySelectorAll('pre')].map(p=>p.textContent)).toEqual(['17','18']);
});
it('shows function calls instead of input',()=>{
 render(<TaskTests tests={[{call:'print(area(3, 4))',output:'12\n'}]} language="ru"/>);
 expect(screen.getByRole('columnheader',{name:'Вызов функции'})).toBeTruthy();expect(screen.getByText('print(area(3, 4))')).toBeTruthy();
 expect(screen.getByText(/под ней вставьте вызов/)).toBeTruthy();
});
it('exports every test to the document once',()=>{
 const lesson={slug:'python-lesson-02-tasks',subject:'python',title:'02 · Задачи',blocks:[{key:'task-01-instructions',kind:'theory',text:'Через год\n\n'+text,hint:'',code:'',visualization:'',config:{tests,stdin:'17\n',output:'18\n'}}]} as unknown as Lesson;
 const captions=taskPieces(lesson,'ru').flatMap(p=>p.kind==='code'?[p.caption]:[]);
 expect(captions).toEqual(['Тест 1 · Входные данные','Тест 1 · Выходные данные','Тест 2 · Входные данные','Тест 2 · Выходные данные','Тест 3 · Выходные данные']);
});
