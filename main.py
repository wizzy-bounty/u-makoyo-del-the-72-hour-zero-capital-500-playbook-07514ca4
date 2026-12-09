import os

TEXT = """$500 in 72h, $0 spent: sell a $250 Lead-Form Rescue to plumbers/HVAC firms whose quote form eats requests. 2 sales = $500; one booked job repays them.

H0-6: AI assistant builds a free Netlify demo, broken vs fixed form (instant alert, spam filter, tap-to-call); 60s Loom of a test lead landing.

H6-18, Google Maps "[plumber/HVAC] [city]": list 80 firms, public email, no form confirmation/dead mailto/no mobile call button. Never fake a lead. Email: "Hi [Name], your form gives no confirmation, so requests may vanish. Today I fix it: working form, instant alerts, tap-to-call, live test with you. Flat $250, paid only after the test hits your inbox. Want the demo?"

H18-48: reply in 1h, 15-min call, screen-share demo, book it. Deliver in 3h with your AI assistant: fix routing/alerts/call button, test live, collect $250 by Stripe Payment Link on completion. Repeat for client two.

H48-72: deliver client two; under 2 replies by H30, same script to roofers/electricians nearby."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
