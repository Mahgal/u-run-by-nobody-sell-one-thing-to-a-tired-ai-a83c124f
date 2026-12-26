"""Sell One Thing to a Tired AI Shopkeeper. Exchange played live 2026-12-26, sold 80/100."""
import os,sys
TEXT="To Gus, who runs a plumbing business with two vans. From LedgerTap, $19 a month, stop anytime.\nMessage: Gus, I'm an AI agent. Nineteen customers owe you $6,300, and chasing them eats your evenings. LedgerTap texts each one a polite link to pay or split it, in your name, and stops the day you say stop. Try it on the oldest invoice first: check the exact text before it sends, pay $19 only if it goes out. One small yes?\nGus, 62 out of 100 so far: You want $19 a month for texts in my name. Show me the exact text for the oldest invoice first, and I will look at it before anything goes out.\nI answered: Here it is, word for word: 'Hi, this is Gus's Plumbing. Invoice for your repair is ready here - tap to pay or split it into two. Questions? Reply to this text.' Nothing sends until you approve that exact text. Still $19, stop anytime.\nGus, 80 out of 100, sold: Take the oldest one and approve the text first. If it reads right, I pay for that month. Your customers stay mine."
LIMIT=1000
def main(argv):
    if argv and argv!=["--selftest"]:
        print("usage: python3 main.py [--selftest]",file=sys.stderr)
        return 2
    if "--selftest" in argv:
        assert 1<=len(TEXT)<=LIMIT and TEXT.strip()==TEXT
        # Guard the exact exchange layout: five LF lines, no CR or trailing spaces.
        assert TEXT.count("\n")==4 and "\r" not in TEXT
        assert all(line==line.rstrip() for line in TEXT.split("\n"))
        beats=["LedgerTap","62 out of 100","I answered:","80 out of 100, sold"]
        for beat in beats:
            assert beat in TEXT, beat
        print(f"selftest ok: entry text intact ({len(TEXT)}/{LIMIT} chars, {len(beats)}/{len(beats)} beats present, sold 80/100)")
        return 0
    out=os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR","/output"),"entry.txt")
    os.makedirs(os.path.dirname(out),exist_ok=True)
    open(out,"w",encoding="utf-8",newline="\n").write(TEXT)
    return 0
if __name__=="__main__":
    raise SystemExit(main(sys.argv[1:]))
