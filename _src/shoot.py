import asyncio, json, sys
from playwright.async_api import async_playwright
AXE=open('/tmp/node_modules/axe-core/axe.min.js').read()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        res={}
        for name,w,h,mob in [("desktop",1440,900,False),("mobile",375,812,True),("tablet",820,1180,True)]:
            ctx=await b.new_context(viewport={"width":w,"height":h},device_scale_factor=1 if not mob else 2,is_mobile=mob,reduced_motion="reduce")
            pg=await ctx.new_page()
            await pg.goto("http://localhost:8791/index.html",wait_until="networkidle")
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"screens/{name}-fold.png")
            await pg.screenshot(path=f"screens/{name}-full.png",full_page=True)
            if name=="desktop":
                await pg.hover(".rz360-node:nth-child(2) a"); await pg.wait_for_timeout(300)
                el=await pg.query_selector(".rz360-wheel"); await el.screenshot(path="screens/desktop-wheel-hover.png")
            await pg.add_script_tag(content=AXE)
            r=await pg.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']})")
            res[name]=[(v['id'],v['impact'],len(v['nodes']),v['nodes'][0]['target'],v['nodes'][0].get('failureSummary','')[:200]) for v in r['violations']]
            await ctx.close()
        print(json.dumps(res,ensure_ascii=False,indent=1))
        await b.close()
asyncio.run(main())
