"""Sample deck: one of each layout, made-up content. Copy the template folder, replace the words, run `python3 deck.py`."""
import sys

import art
from keynote import *

ic = icons(["cloudflare", "docker", "vercel", "postgresql", "supabase", "sentry", "typescript", "bun", "drizzle", "react", "nextdotjs", "astro", "claude", "github", "figma"])
pics = {}   # name: "/_blob/<id>" once uploaded

S = [
    slide("cover", two("Acme", "REFACTOR", "g5", "Town hall 2030"), "ยืนนิ่ง รอให้ห้องเงียบก่อน\n\nผมไม่ได้เตรียมรายงานมาให้ฟัง ผมมีเรื่องมาเล่า และมันเริ่มจากจุดเล็กๆ จุดเดียว", 25, section="One number, and what it became"),
    slide("dots", dots(620, "620 dots. One for each job we closed."), "จุดไล่ขึ้นทีละแถว เงียบไว้จนเต็มจอ\n\nหนึ่งจุดคือหนึ่งงาน\n\nส่งต่อ: แล้วเราส่งของกันบ่อยแค่ไหนครับ\n\nที่มา: (ใส่แหล่งตัวเลข วันที่นับ และวิธีนับ)", 25),
    slide("perweek", number("7", "releases a week", lead="That’s", click="<b>Every</b> week."), "พูดว่า เจ็ด (หยุด) แล้วคลิก", 20),
    slide("trend", bars("By December, <b class=\"g5\">three in four.</b>", "Share of work done the new way, by month", list(zip("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), [4, 6, 9, 12, 18, 21, 27, 33, 40, 52, 61, 74])), mark=(0, 9)), "ปล่อยให้แท่งขึ้นครบก่อน", 30),
    slide("stack", planes("What we <b class=\"g2\">build with.</b>", [("INFRA", ["cloudflare", "docker", "vercel"]), ("DATA", ["postgresql", "supabase", "sentry"]), ("BACKEND", ["typescript", "bun", "drizzle"]), ("FRONTEND", ["react", "nextdotjs", "astro"]), ("AI & TEAM", ["claude", "github", "figma"])], ic, links=[("docker", "postgresql"), ("supabase", "drizzle"), ("bun", "astro")]), "ไม่ต้องอ่านทุกตัว ชี้จากขวาไปซ้าย", 25),
    slide("logos", logos("Hello, <b>new friends.</b>", [(None, n, 0, 0) for n in ("Northwind", "Globex", "Initech", "Umbrella", "Hooli", "Stark")], cols=3), "โลโก้ขึ้นทีละอัน ปล่อยให้ขึ้นครบก่อนพูด", 25),
    slide("recap", bento(tile(0, "w2 c2", stat("620"), bl("jobs closed"), art=wide(art.wave(300, 180, 14, 5, 7), 300)), tile(1, "", stat("14"), bl("new customers"), art=corner(art.ripple(46, 46, 42))), tile(2, "c4", stat("6"), bl("systems moved"), art=corner(art.blocks(92, 92, 3, 4))),
        tile(3, "w2 h2 c1", bh("45"), bl("customers"), art=art.svg(500, 40, 270, 270, art.ripple(135, 135, 128, 3, 6, 5))), tile(4, "w2 c3", stat("74%"), bl("the new way, in December"), art=wide(art.bars(230, 180, 7))), tile(5, "", stat("7"), bl("releases a week"), art=corner(art.draw("M12 50 L36 74 L80 22", 130, 5, 14))), tile(6, "c5", bm("5 min"), bl("between checks"), art=corner(art.clock(92)))),
        "หน้าสรุปช่วงแรก ไม่ต้องอ่านทีละช่อง\n\nถ่ายรูปได้เลยครับ (รอ 3 วินาที)", 15, cls=""),
    slide("problem", photo(pics.get("problem"), "Mechanical watch movement", "The work", "nobody sees.", "g3", "We only see<br>what we write down."), "เว้นจังหวะ แล้วลดเสียงลง", 50, cls="", section="The work nobody sees"),
    slide("question", two("What if our work", "showed itself?", "g2"), "ถามแล้วหยุด 3 วินาที อย่ารีบตอบ", 12),
    slide("launch", two("A new", "front door.", "g5", link="https://example.com"), "อย่างแรก (หยุด)\n\nส่งต่อ: ดูของจริงกันครับ", 12, section="The launches"),
    slide("launchfull", full(pics.get("launch"), "The new website, full screen"), "วิดีโอเว็บจริง เลื่อนเอง ปล่อยให้ดูเงียบๆ", 15, cls=""),
    slide("crew", crew("While we sleep.", "Eight helpers work.", [(None, n, r) for n, r in (("Ada", "Models"), ("Bo", "Security"), ("Cy", "Market"), ("Dee", "Design"), ("Eli", "Tests"), ("Fay", "Docs"), ("Gus", "Costs"), ("Hal", "Deploys"))]), "มีทีมอีก 8 ตัวเริ่มงานแล้ว", 25, section="Who watches it all"),
    slide("onelast", one("One last thing<b>.</b>"), "หยุด หันกลับมา เงียบ 3 วินาที\n\nอ้อ มีอีกเรื่องหนึ่ง", 10, section="One last thing"),
    slide("thanks", two("Next year, let the world", "see our work.", "g2"), "กลับมาที่จุดเต็มจอตอนต้นเรื่อง (หยุด)", 30),
    slide("people", two("Made by", "all of you", "g5"), "มองไปรอบห้อง ปรบมือให้ตัวเองหน่อยครับ", 15),
]

if __name__ == "__main__": write("Acme REFACTOR", S, only=sys.argv[1:])
