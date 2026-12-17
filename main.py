"""Write the Node CSV-dedupe program (main.mjs text) to /output/entry.txt.

The program: header once unchanged, exact duplicate data rows dropped
keeping first occurrence and order, one trailing empty line ignored,
CRLF normalized to LF, every output line newline-terminated.
"""
from pathlib import Path

ENTRY = r'''import {readdirSync,readFileSync,writeFileSync,mkdirSync} from 'node:fs';
// Header once; exact duplicate data rows dropped, first occurrence kept, in order.
mkdirSync('/output',{recursive:true});
for(const f of readdirSync('/input')){
  if(!f.endsWith('.in'))continue;
  const text=readFileSync('/input/'+f,'utf8');
  const lines=text?text.split('\n'):[];
  if(lines.at(-1)==='')lines.pop(); // final newline terminates, not a row
  if(lines.length>1&&['','\r'].includes(lines.at(-1)))lines.pop(); // one trailing empty line
  const seen=new Set(),out=[];
  for(let i=0;i<lines.length;i++){
    let line=lines[i];
    if(line.endsWith('\r'))line=line.slice(0,-1); // CRLF in, LF out
    if(i&&seen.has(line))continue; // data rows only; header never deduped
    if(i)seen.add(line);
    out.push(line);
  }
  writeFileSync('/output/'+f.slice(0,-3)+'.out',out.length?out.join('\n')+'\n':'');
}
'''

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
