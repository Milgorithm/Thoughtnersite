"""Capitalize the first word of every sentence-start or standalone label in the site's HTML (Quintin, December 20, 2026).
Usage: python3 capfirst.py FILE... [--write]. Prints every change. The wordmark, the intro and Rede's face are never touched."""
import re,sys
PROSE={"p","h1","h2","h3","h4","h5","h6","figcaption","blockquote","label","a","button"}
VOID={"br","img","input","source","meta","link","hr","wbr"}
EXCL={"wm","intro","iw","il","fword","ng","hu","ht","hb","hf","he","hm","perch","sr"}
SKIPTAG={"script","style","title","svg","textarea"}
NOUNS=[("deep research","Deep Research"),("inquiry incubator","Inquiry Incubator"),("rabbit hole","Rabbit Hole"),("generate gate","Generate Gate"),("ideation pad","Ideation Pad"),("thought table","Thought Table"),("thought credits","Thought Credits"),("march","March"),("s3t","S3T"),("rede","Rede"),("platho","Platho"),("thoughtner's","Thoughtner's"),("thinker's","Thinker's")]
TOK=re.compile(r"(<!--.*?-->|<[^>]+>)",re.S)
def fix(html):
    out=[];changes=[];stack=[]  # each: [tag, classes, seen_text, prose, br_reset]
    for tok in TOK.split(html):
        if not tok: continue
        if tok.startswith("<!--"): out.append(tok); continue
        if tok.startswith("<"):
            m=re.match(r"<\s*(/)?\s*([a-zA-Z0-9]+)",tok)
            if not m: out.append(tok); continue
            close,tag=m.group(1),m.group(2).lower()
            if close:
                while stack:
                    t=stack.pop()
                    if t[0]==tag: break
            elif tag in VOID:
                if tag=="br":
                    for e in reversed(stack):
                        if e[3]: e[4]=True; break
            elif not tok.rstrip().endswith("/>"):
                cm=re.search(r'class="([^"]*)"',tok); cls=set(cm.group(1).split()) if cm else set()
                prose=tag in PROSE and not ({"on","off"}&cls)
                stack.append([tag,cls,False,prose,False])
            out.append(tok); continue
        text=tok
        if not text.strip() or not stack: out.append(text); continue
        if any(e[0] in SKIPTAG or (e[1]&EXCL) for e in stack): out.append(text); continue
        # container: nearest prose ancestor, else the immediate parent
        cont=next((e for e in reversed(stack) if e[3]),stack[-1])
        start=not cont[2] or cont[4]
        if start and cont[0] in ("a","button") and not cont[2]:
            # a link inside a sentence is not a start unless what came before ended a sentence
            i=stack.index(cont); par=next((e for e in reversed(stack[:i]) if e[3]),stack[i-1] if i else None)
            if par is not None and par[2] and not re.search(r"[.?!→]\s*$",par[2] if isinstance(par[2],str) else ""): start=False
        new=text
        if start:
            m2=re.match(r"^(\s*(?:\[\s*|[“\"(‘']\s*)?)([a-z])",text)
            core=text.strip()
            if m2 and not re.match(r"^\[[a-z]{1,4}\]$",core) and "@" not in core.split()[0] and not core.startswith(("http","thoughtner.")):
                new=text[:m2.end(1)]+m2.group(2).upper()+text[m2.end(2):]
                for a,b in NOUNS: new=re.sub(r"\b"+re.escape(a)+r"\b",b,new,flags=re.I)
                new=re.sub(r"\bUi built\b","UI built",new); new=re.sub(r"\b[Ss]anitation station\b","Sanitation Station",new)
                if re.fullmatch(r"\s*The pad\s*",new): new=new.replace("The pad","The Pad")
                changes.append((text.strip(),new.strip()))
        for e in stack:
            e[2]=(e[2] if isinstance(e[2],str) else "")+new
        cont[4]=False
        out.append(new)
    return "".join(out),changes
if __name__=="__main__":
    w="--write" in sys.argv; n=0
    for f in [a for a in sys.argv[1:] if a!="--write"]:
        s=open(f).read(); r,ch=fix(s); n+=len(ch)
        for a,b in ch: print(f"{f.split('/')[-1]}: {a!r} -> {b!r}")
        if w and r!=s: open(f,"w").write(r)
    print("changes:",n)
