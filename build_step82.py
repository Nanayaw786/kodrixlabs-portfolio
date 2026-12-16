import shutil

shutil.copyfile("css/style.css", "css/style.css.bak")

with open("css/style.css", "r", encoding="utf-8") as f:
    content = f.read()

start_marker = "/* ===== Deep navy theme ===== */"
end_marker = ".nav-links.open, .contact-fab-option, .quote-modal > div { background-color: #131a42; }"

start = content.find(start_marker)
end = content.find(end_marker, start) if start != -1 else -1

if start == -1 or end == -1:
    print("WARNING: dark theme block not found. No changes made.")
else:
    content = content[:start] + content[end + len(end_marker):]

    light_fix = """

/* ===================================
   35. LIGHT THEME HEADLINE GLOW
=================================== */
.hero h1.hero-headline .highlight {
  color: #2f5bff;
  animation: highlightGlowLight 4s ease-in-out infinite;
}

@keyframes highlightGlowLight {
  0%, 100% {
    color: #2f5bff;
    text-shadow: 0 0 14px rgba(47, 91, 255, 0.18);
  }
  50% {
    color: #10b981;
    text-shadow: 0 0 14px rgba(16, 185, 129, 0.2);
  }
}
"""
    content = content + light_fix

    with open("css/style.css", "w", encoding="utf-8") as f:
        f.write(content)
    print("Dark theme removed. White theme restored successfully.")
