// @ts-expect-error Node typings are not installed; vitest runs in Node.
import {readFileSync} from 'node:fs';
import {describe,expect,it} from 'vitest';
import {membersOf,ownNames} from './pythonHelp';
import {bulmaClassNames,tagToClose} from './webHelp';
const labels=(expression:string,code='')=>membersOf(expression,code).map(e=>e.label);
describe('Python suggestions',()=>{
 it('offers methods of the guessed type',()=>{
  expect(labels('words','words = input().split()')).toContain('append');expect(labels('words','words = input().split()')).not.toContain('upper');
  expect(labels('name','name = input()')).toContain('upper');expect(labels('"-"')).toContain('join');
  expect(labels('d','d = {"a": 1}')).toContain('items');expect(labels('s','s = set()')).toContain('add');
  expect(labels('file','with open("a.txt") as file:\n    ')).toContain('read');expect(labels('age','age = int(input())')).toEqual([]);
 });
 it('uses the last assignment and falls back to common methods',()=>{
  expect(labels('x','x = []\nx = "text"')).toContain('upper');expect(labels('unknown')).toEqual(expect.arrayContaining(['append','upper','items']));
 });
 it('knows imported modules, also under an alias',()=>{
  expect(labels('math','import math\n')).toContain('sqrt');expect(labels('m','import math as m\n')).toContain('floor');
 });
 it('offers attributes and methods of the student class',()=>{
  const code='class Animal:\n    def sleep(self):\n        pass\nclass Dog(Animal):\n    def __init__(self, name):\n        self.name = name\n    def bark(self):\n        pass\nrex = Dog("Rex")\n';
  expect(labels('rex',code)).toEqual(expect.arrayContaining(['bark','name','sleep']));expect(labels('self',code)).toContain('bark');
  expect(labels('rex',code)).not.toContain('__init__');expect(ownNames(code).map(e=>e.label)).toEqual(expect.arrayContaining(['Dog','Animal','bark']));
 });
});
describe('Web editor helpers',()=>{
 it('closes a tag like VS Code',()=>{
  expect(tagToClose('<p>','')).toBe('p');expect(tagToClose('<a class="button" href="a>b">','')).toBe('a');
  expect(tagToClose('<br>','')).toBeNull();expect(tagToClose('<img src="a.png">','')).toBeNull();expect(tagToClose('<img />','')).toBeNull();
  expect(tagToClose('</p>','')).toBeNull();expect(tagToClose('<p>','</p>')).toBeNull();expect(tagToClose('a > b >','')).toBeNull();
 });
 it('reads class names from the Bulma file of the preview',()=>{
  const names=bulmaClassNames(readFileSync('public/vendor/bulma-1.0.4.min.css','utf8'));
  expect(names).toEqual(expect.arrayContaining(['button','is-primary','columns','column','navbar','card']));
 });
});
