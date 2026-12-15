import {core} from './locales/fr-core.ts';
import {workspace} from './locales/fr-workspace.ts';
import {errors} from './locales/fr-errors.ts';
import {mappings} from './locales/fr-mappings.ts';
import {references} from './locales/fr-references.ts';
import {access} from './locales/fr-access.ts';
import {traces} from './locales/fr-traces.ts';
import {apps} from './locales/fr-apps.ts';
import {investigation} from './locales/fr-investigation.ts';
export type Language = 'en'|'fr';
export const frenchAreas:Record<string,string>[]=[core,workspace,errors,mappings,references,access,traces,apps,investigation];
const fr:Record<string,string>=Object.assign({},...frenchAreas);
export function translate(key:string,lang:Language):string{return lang==='fr'?(fr[key]??key):key;}
