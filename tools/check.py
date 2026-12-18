"""Layout check for the Thoughtner site. Serve public/ on port 8765 first (python3 -m http.server 8765), then run:
   python3 tools/check.py [page ...]
Checks every page (or the ones named) at 1440, 820 and 390px in dark and light: HTTP 200, no page errors, no sideways scroll,
nothing past the edge, every reveal element shown, and the Pricing link in the footer. Prints "problems: 0" when clean.
Full-page captures of the page named in SHOOT (default pricing) go to SHOTS (default ./shots). Outside scripts are blocked for speed."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
BASE="http://127.0.0.1:8765/"; OUT=os.environ.get("SHOTS","./shots")
PUB=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","public")
pages=[f[:-5] for f in sorted(os.listdir(PUB)) if f.endswith(".html")]
async def main():
    probs=[]; os.makedirs(OUT,exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        for w,h,name in ((1440,900,"Desktop"),(820,1180,"Tablet"),(390,844,"Phone")):
            for theme in ("dark","light"):
                ctx=await b.new_context(viewport={"width":w,"height":h},device_scale_factor=1 if w>400 else 2)
                await ctx.route(__import__('re').compile(r'cloudfilt|rybbit|google'), lambda r: r.abort())
                await ctx.add_init_script(f'try{{localStorage.setItem("thoughtner-site:theme","{theme}")}}catch(e){{}}')
                for pg in pages:
                    if len(sys.argv)>1 and pg not in sys.argv[1:]: continue
                    page=await ctx.new_page(); errs=[]
                    page.on("pageerror",lambda e:errs.append(str(e)))
                    r=await page.goto(BASE+pg+".html",wait_until="domcontentloaded")
                    await page.wait_for_timeout(500)
                    H=await page.evaluate("document.documentElement.scrollHeight")
                    y=0
                    while y<H:
                        await page.evaluate(f"scrollTo(0,{y})"); await page.wait_for_timeout(120); y+=h-100
                    await page.evaluate("scrollTo(0,document.documentElement.scrollHeight)"); await page.wait_for_timeout(900)
                    res=await page.evaluate("""()=>{const vw=document.documentElement.clientWidth;const over=[...document.querySelectorAll('main *, footer *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.right>vw+1&&getComputedStyle(e).position!=='fixed'&&!e.closest('.big')}).slice(0,4).map(e=>e.className||e.tagName);
                      return {sw:document.documentElement.scrollWidth,vw,over,unrev:[...document.querySelectorAll('.rv,.io')].filter(e=>!e.classList.contains('in')).length,foot:!!document.querySelector('footer a[href="pricing.html"]')}}""")
                    if r.status!=200 or errs or res["sw"]>res["vw"] or res["over"] or res["unrev"] or not res["foot"]:
                        probs.append((pg,name,theme,r.status,errs[:1],res))
                    if pg==os.environ.get("SHOOT","pricing"):
                        await page.evaluate("scrollTo(0,0)"); await page.wait_for_timeout(300)
                        await page.screenshot(path=f"{OUT}/{pg} - {name} - {theme}.png",full_page=True)
                    await page.close()
                await ctx.close()
        await b.close()
    print("problems:",len(probs)); [print(x) for x in probs[:12]]
asyncio.run(main())
