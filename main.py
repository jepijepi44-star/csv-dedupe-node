import os

CODE = r'''// CSV dedupe: header once, then first occurrence of each data row.
// Reads the only /input/<id>.in, writes /output/<id>.out. No deps.
import{readdirSync,readFileSync,writeFileSync,mkdirSync}from'node:fs';
const f=readdirSync('/input').find(x=>x.endsWith('.in'));
const lines=readFileSync('/input/'+f,'utf8').split('\n');
if(lines.at(-1)==='')lines.pop(); // one trailing empty line ignored
const seen=new Set(),out=[];
for(let i=0;i<lines.length;i++){
 let r=lines[i];
 if(r.endsWith('\r'))r=r.slice(0,-1); // CRLF -> LF
 if(!i){out.push(r);continue} // header, never deduped against
 const n=seen.size;seen.add(r); // one hash lookup per row
 if(seen.size>n)out.push(r);
}
mkdirSync('/output',{recursive:true});
writeFileSync('/output/'+f.slice(0,-3)+'.out',out.length?out.join('\n')+'\n':'');
'''

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(CODE)
