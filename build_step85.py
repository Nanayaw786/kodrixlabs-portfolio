pages = [
    "index.html",
    "about.html",
    "services.html",
    "pricing.html",
    "skills.html",
    "case-studies.html",
    "portfolio.html",
    "contact.html",
]

old_logo = 'Kodrixlabs<span>.</span>'
new_logo = 'A. Mensah<span> Tech</span>'

old_footer = '&copy; 2026 Samuel Annane Mensah. All rights reserved.'
new_footer = '&copy; 2026 A. Mensah Tech. All rights reserved.'

for page in pages:
    with open(page, "r", encoding="utf-8") as f:
        content = f.read()

    count_before = content.count("Kodrixlabs")

    content = content.replace(old_logo, new_logo)
    content = content.replace(old_footer, new_footer)
    content = content.replace("Kodrixlabs", "A. Mensah Tech")

    with open(page, "w", encoding="utf-8") as f:
        f.write(content)

    print(page + ": " + str(count_before) + " mention(s) updated")
