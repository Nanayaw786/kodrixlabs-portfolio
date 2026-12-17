import os
import re
import shutil

backup = "../backup-pricing-case-copy"
if not os.path.exists(backup):
    os.makedirs(backup)
    shutil.copyfile("pricing.html", backup + "/pricing.html")
    shutil.copyfile("case-studies.html", backup + "/case-studies.html")
    print("Backup saved in " + backup)
else:
    print("Backup folder already exists, keeping the original backup.")

# ---------- PRICING ----------
with open("pricing.html", "r", encoding="utf-8") as f:
    pricing = f.read()

pricing, p1 = re.subn(r"<h2>.*?</h2>",
    "<h2>Clear pricing. No surprises. One team for everything.</h2>",
    pricing, count=1, flags=re.S)

pricing, p2 = re.subn(r'<p class="section-subtext">.*?</p>',
    '<p class="section-subtext">All prices are in Ghana Cedis (GHS). Tap any plan to request a custom quote, and we will show you 2 to 3 quick wins for your brand, free.</p>',
    pricing, count=1, flags=re.S)

why_block = """<div class="pricing-why">
      <h3>Why one team costs less than three people</h3>
      <p>Hiring a developer, a marketer and a designer separately means three invoices, three people to chase and nobody accountable for the result. With us it is one team, one invoice and one plan across every channel. That is why most clients choose a bundle.</p>
    </div>"""

pricing, p3 = re.subn(r'<div class="pricing-why">.*?</div>', lambda m: why_block, pricing, count=1, flags=re.S)

with open("pricing.html", "w", encoding="utf-8") as f:
    f.write(pricing)

print("Pricing heading replaced: " + str(p1))
print("Pricing intro replaced: " + str(p2))
print("Pricing why-block replaced: " + str(p3))

# ---------- CASE STUDIES ----------
with open("case-studies.html", "r", encoding="utf-8") as f:
    case = f.read()

case, c1 = re.subn(r"<h2>.*?</h2>",
    "<h2>Proof, not promises: from zero to 31,400+ views.</h2>",
    case, count=1, flags=re.S)

case, c2 = re.subn(r'<p class="section-subtext">.*?</p>',
    '<p class="section-subtext">Here is exactly how we did it, what worked, and what we would repeat for your brand.</p>',
    case, count=1, flags=re.S)

case, c3 = re.subn(r"(<h4>The Challenge</h4>\s*<p>).*?(</p>)",
    lambda m: m.group(1) + "Starting from absolute zero: no followers, no existing content and no brand recognition. The only way forward was content good enough to earn the attention of strangers." + m.group(2),
    case, count=1, flags=re.S)

case, c4 = re.subn(r"(<h4>Lessons Learned</h4>\s*<p>).*?(</p>)",
    lambda m: m.group(1) + "Strong hooks and a habit of reviewing analytics drove the growth. Posts that underperformed showed us what to fix, and posts that overperformed showed us exactly what the audience wanted more of. We bring that same test-and-improve loop to every client account." + m.group(2),
    case, count=1, flags=re.S)

print("Case study heading replaced: " + str(c1))
print("Case study intro replaced: " + str(c2))
print("Challenge replaced: " + str(c3))
print("Lessons replaced: " + str(c4))

if "case-cta" not in case:
    start = case.find('<section class="case-studies"')
    idx = case.find("</section>", start)
    before = case[:idx].rstrip()
    if before.endswith("</div>"):
        cta = """
    <div class="case-cta" style="margin-top: 56px; text-align: center;">
      <p style="margin-bottom: 20px; font-size: 1.1rem;">Want results like this for your brand? Tell us your goal and we will show you 2 to 3 quick wins, free.</p>
      <a href="contact.html" class="btn btn-primary">Book a Free Strategy Call</a>
    </div>
  """
        before = before[:-len("</div>")] + cta + "</div>"
        case = before + "\n" + case[idx:]
        print("Case study call-to-action added")
    else:
        print("WARNING: could not place the case study button")

with open("case-studies.html", "w", encoding="utf-8") as f:
    f.write(case)

print("Done.")
