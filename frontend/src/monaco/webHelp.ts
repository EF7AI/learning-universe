/** Pure helpers of the web editor (no Monaco import, so they are easy to test). */
const VOID=new Set('area base br col embed hr img input link meta source track wbr'.split(' '));
/** Tag that must be closed when `>` has just been typed at the end of `before`, else null. */
export function tagToClose(before:string,after:string):string|null{
 const tag=before.match(/<([a-zA-Z][\w-]*)(?:\s(?:[^<>"']|"[^"]*"|'[^']*')*)?>$/);
 if(!tag||/\/>$/.test(tag[0])||VOID.has(tag[1].toLowerCase()))return null;
 return after.trimStart().toLowerCase().startsWith(`</${tag[1].toLowerCase()}>`)?null:tag[1];
}
/** Every class of the Bulma file that the preview itself uses. */
export function bulmaClassNames(css:string):string[]{
 return [...new Set([...css.matchAll(/\.(-?[a-z][a-z0-9-]*)/g)].map(m=>m[1]))].filter(name=>!/^(fa|has-skeleton|is-skeleton|theme-)/.test(name)).sort();
}
