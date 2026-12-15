import {test} from 'node:test';
import {strict as assert} from 'node:assert';
import {frenchAreas,translate} from './i18n.ts';

test('each French key belongs to exactly one area dictionary',()=>{
  const keys=frenchAreas.flatMap(area=>Object.keys(area));
  const repeated=keys.filter((key,index)=>keys.indexOf(key)!==index);
  assert.deepEqual(repeated,[]);
});

test('every area dictionary reaches translation',()=>{
  for(const area of frenchAreas)for(const [key,value] of Object.entries(area))assert.equal(translate(key,'fr'),value);
});
