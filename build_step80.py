css_fix = r"""

/* ===================================
   33. HEADLINE HIGHLIGHT FIX
=================================== */
.hero h1.hero-headline .highlight {
  background: none !important;
  -webkit-background-clip: border-box !important;
  background-clip: border-box !important;
  -webkit-text-fill-color: currentColor !important;
  color: #7d9bff;
  animation: highlightGlow 4s ease-in-out infinite;
}

@keyframes highlightGlow {
  0%, 100% {
    color: #7d9bff;
    text-shadow: 0 0 18px rgba(125, 155, 255, 0.45);
  }
  50% {
    color: #34d399;
    text-shadow: 0 0 18px rgba(52, 211, 153, 0.45);
  }
}
"""

with open("css/style.css", "r", encoding="utf-8") as f:
    existing = f.read()

if "HEADLINE HIGHLIGHT FIX" in existing:
    print("Fix already applied (skipped)")
else:
    with open("css/style.css", "a", encoding="utf-8") as f:
        f.write(css_fix)
    print("Headline highlight fix added to css/style.css successfully")
