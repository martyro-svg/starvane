"""Starvane game UI: icon sprite, Pip the raven, and the interactive preview page template."""

INK = "#1E1A26"


def _sym(name, body, defs=""):
    return f'<symbol id="i-{name}" viewBox="0 0 64 64">{defs}{body}</symbol>'


def sprite():
    k = f'stroke="{INK}" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"'
    g = lambda gid, a, b, vert=True: (f'<linearGradient id="{gid}" x1="0" y1="0" x2="{0 if vert else 1}" y2="{1 if vert else 0}">'
                                       f'<stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>')
    defs = "".join([
        g("gGold", "#FFF09A", "#F2A51F"), g("gGoldDk", "#F6C33C", "#C9780F"), g("gWood", "#E7A964", "#A8642C"),
        g("gGem", "#E9DBFF", "#8B55F2"), g("gGem2", "#C7A6FF", "#6A35D6"), g("gSteel", "#F1F4F8", "#9AA6B6"),
        g("gBook", "#FFF6DD", "#E8CF9C"), g("gRed", "#FF7B6B", "#C92A24"), g("gBlue", "#7FB2FF", "#2B5FC9"),
        g("gGreen", "#B8F27A", "#45A322"), g("gPump", "#FFB15C", "#E2661B"), g("gSack", "#F7E7C2", "#D9B77A"),
        g("gSail", "#FFFFFF", "#DCE6F2"), g("gIngot", "#E2ECF7", "#6F86A6"), g("gSteelD", "#6C7F9E", "#2C3852"),
        '<radialGradient id="gRune" cx=".4" cy=".35"><stop offset="0" stop-color="#4A5C82"/><stop offset="1" stop-color="#1B2440"/></radialGradient>',
    ])
    syms = [
        _sym("coin", f'<circle cx="32" cy="34" r="24" fill="url(#gGoldDk)" {k}/><circle cx="32" cy="31" r="24" fill="url(#gGold)" {k}/>'
                     f'<circle cx="32" cy="31" r="17" fill="url(#gRune)" stroke="#B9750E" stroke-width="3"/>'
                     f'<path d="M27,42 V20 L37,26 L27,31 L38,42" fill="none" stroke="#4FF3FF" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>'
                     f'<path d="M27,42 V20 L37,26 L27,31 L38,42" fill="none" stroke="#E6FFFF" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
                     + "".join(f'<circle cx="{32 + 20.5 * __import__("math").cos(t * 0.785):.1f}" cy="{31 + 20.5 * __import__("math").sin(t * 0.785):.1f}" r="1.6" fill="#9A5F0A"/>' for t in range(8)) +
                     f'<path d="M16,20 Q21,12 30,11" fill="none" stroke="#fff" stroke-width="3.4" opacity=".8"/>'),
        _sym("crate", f'<path d="M6,50 L12,38 H34 L38,50 Z" fill="url(#gIngot)" {k}/><path d="M26,50 L32,38 H54 L58,50 Z" fill="url(#gIngot)" {k}/>'
                      f'<path d="M16,36 L22,22 H44 L48,36 Z" fill="url(#gIngot)" {k}/>'
                      f'<path d="M16,36 L22,22 H44 L48,36 Z M6,50 L12,38 H34 L38,50 Z M26,50 L32,38 H54 L58,50 Z" fill="none" {k}/>'
                      f'<path d="M24,30 H40 M14,45 H30 M34,45 H50" stroke="#4FF3FF" stroke-width="2.6" stroke-linecap="round"/>'
                      f'<path d="M23,25 H34" stroke="#fff" stroke-width="2.6" stroke-linecap="round" opacity=".85"/>'
                      f'<path d="M50,8 l1.8,4.2 4.2,1.8 -4.2,1.8 -1.8,4.2 -1.8,-4.2 -4.2,-1.8 4.2,-1.8z" fill="#E6FFFF" stroke="{INK}" stroke-width="1.4"/>'),
        _sym("gem", f'<path d="M12,24 L22,11 H42 L52,24 L32,55 Z" fill="url(#gGem)" {k}/>'
                    f'<path d="M12,24 H52 L32,55 Z" fill="url(#gGem2)" opacity=".8"/>'
                    f'<path d="M12,24 H52 M22,11 L28,24 L32,55 L36,24 L42,11" fill="none" stroke="{INK}" stroke-width="2" opacity=".5"/>'
                    f'<path d="M12,24 L22,11 H42 L52,24 L32,55 Z" fill="none" {k}/><path d="M19,22 L25,15" stroke="#fff" stroke-width="3.4"/>'),
        _sym("hammer", f'<rect x="28" y="22" width="9" height="36" rx="3" fill="url(#gWood)" transform="rotate(38 32 40)" {k}/>'
                       f'<rect x="12" y="8" width="34" height="17" rx="5" fill="url(#gSteel)" transform="rotate(38 29 16)" {k}/>'
                       f'<path d="M20,9 L30,17" stroke="#fff" stroke-width="3" transform="rotate(0)" opacity=".8"/>'),
        _sym("book", f'<path d="M7,15 Q19,9 32,15 Q45,9 57,15 V51 Q45,45 32,51 Q19,45 7,51 Z" fill="url(#gBook)" {k}/>'
                     f'<path d="M32,15 V51" stroke="{INK}" stroke-width="3"/><path d="M13,23 H26 M13,30 H26 M38,23 H51 M38,30 H48" stroke="#B48A55" stroke-width="2.4"/>'
                     f'<path d="M48,2 l2.6,6 6.4,.8 -4.8,4.3 1.4,6.4 -5.6,-3.3 -5.6,3.3 1.4,-6.4 -4.8,-4.3 6.4,-.8z" fill="url(#gGold)" stroke="{INK}" stroke-width="2"/>'),
        _sym("ship", f'<path d="M8,38 H56 L47,53 H17 Z" fill="url(#gWood)" {k}/><path d="M32,8 V38" {k}/>'
                     f'<path d="M34,11 L52,33 H34 Z" fill="url(#gSail)" {k}/><path d="M30,14 L14,33 H30 Z" fill="url(#gBlue)" {k}/>'
                     f'<ellipse cx="32" cy="8" rx="7" ry="5" fill="url(#gRed)" {k}/><path d="M14,44 H50" stroke="#FFE2B8" stroke-width="2.4" opacity=".7"/>'),
        _sym("people", f'<circle cx="22" cy="20" r="9" fill="#F4CDA4" {k}/><circle cx="43" cy="22" r="8" fill="#E5B489" {k}/>'
                       f'<path d="M6,54 Q6,32 22,32 Q38,32 38,54 Z" fill="url(#gBlue)" {k}/><path d="M33,54 Q33,34 43,34 Q58,34 58,54 Z" fill="url(#gRed)" {k}/>'),
        _sym("scroll", f'<rect x="14" y="10" width="36" height="44" rx="4" fill="url(#gBook)" {k}/>'
                       f'<rect x="9" y="6" width="46" height="9" rx="4.5" fill="url(#gWood)" {k}/><rect x="9" y="49" width="46" height="9" rx="4.5" fill="url(#gWood)" {k}/>'
                       f'<path d="M21,24 l4,4 8,-9 M21,37 l4,4 8,-9" fill="none" stroke="#3FA02A" stroke-width="3.4"/><path d="M37,26 H44 M37,39 H44" stroke="#B48A55" stroke-width="2.6"/>'),
        _sym("pumpkin", f'<ellipse cx="32" cy="38" rx="24" ry="18" fill="url(#gPump)" {k}/>'
                        f'<path d="M32,21 Q24,38 32,56 M32,21 Q40,38 32,56 M18,24 Q12,38 19,52 M46,24 Q52,38 45,52" fill="none" stroke="#B84A12" stroke-width="2.6"/>'
                        f'<path d="M30,21 Q30,12 37,8" fill="none" stroke="#3E7D25" stroke-width="5"/><path d="M38,14 Q48,8 50,16 Q42,20 38,14Z" fill="#5DBB3A" {k}/>'
                        f'<path d="M17,32 Q19,26 24,24" stroke="#fff" stroke-width="3" fill="none" opacity=".7"/>'),
        _sym("gift", f'<rect x="10" y="26" width="44" height="30" rx="4" fill="url(#gRed)" {k}/><rect x="7" y="18" width="50" height="12" rx="4" fill="url(#gRed)" {k}/>'
                     f'<rect x="28" y="18" width="8" height="38" fill="url(#gGold)" {k}/><path d="M32,18 Q20,4 16,13 Q16,19 32,18 Q44,19 48,13 Q44,4 32,18Z" fill="url(#gGold)" {k}/>'),
        _sym("gear", f'<path d="M28,5 H36 L38,13 L45,16 L52,11 L57,17 L52,24 L55,31 L62,33 V41 L55,43 L52,50 L57,57 L51,62 L44,57 L37,60 L35,64 H29 L27,60 L20,57 L13,62 L7,57 L12,50 L9,43 L2,41 V33 L9,31 L12,24 L7,17 L13,11 L20,16 L26,13 Z" transform="translate(0,-2) scale(1)" fill="url(#gSteel)" {k}/>'
                     f'<circle cx="32" cy="33" r="10" fill="#6B7A90" {k}/>'),
        _sym("shield", f'<path d="M32,5 L55,13 V30 Q55,49 32,59 Q9,49 9,30 V13 Z" fill="url(#gBlue)" {k}/>'
                       f'<path d="M32,12 L48,18 V30 Q48,44 32,51 Z" fill="#fff" opacity=".18"/>'
                       f'<path d="M32,19 l3.4,7.4 8,.9 -6,5.4 1.7,7.9 -7.1,-4.1 -7.1,4.1 1.7,-7.9 -6,-5.4 8,-.9 z" fill="url(#gGold)" stroke="{INK}" stroke-width="2"/>'),
        _sym("market", f'<rect x="10" y="30" width="44" height="26" rx="3" fill="url(#gWood)" {k}/>'
                       f'<path d="M6,30 L12,10 H52 L58,30 Z" fill="#fff" {k}/>'
                       f'<path d="M12,10 L10,30 M22,10 L21,30 M32,10 V30 M42,10 L43,30 M52,10 L54,30" stroke="{INK}" stroke-width="2"/>'
                       f'<path d="M12,10 H22 L21,30 H10 Z M32,10 H42 L43,30 H32 Z" fill="url(#gRed)"/>'
                       f'<path d="M6,30 L12,10 H52 L58,30 Z" fill="none" {k}/>'
                       f'<circle cx="22" cy="42" r="6" fill="#F2C14E" {k}/><circle cx="40" cy="42" r="6" fill="#8BCB4A" {k}/>'),
        _sym("sack", f'<path d="M20,18 Q14,30 14,42 Q14,56 32,56 Q50,56 50,42 Q50,30 44,18 Z" fill="url(#gSack)" {k}/>'
                     f'<path d="M22,18 Q32,10 42,18" fill="none" {k}/><path d="M20,18 H44" stroke="#A3743F" stroke-width="4"/>'
                     f'<path d="M26,32 l2,10 M32,30 v13 M38,32 l-2,10" stroke="#E2B04A" stroke-width="3"/>'),
        _sym("star", f'<path d="M32,5 l7.6,16.4 17.9,2 -13.3,12.1 3.7,17.6 -15.9,-9.1 -15.9,9.1 3.7,-17.6 -13.3,-12.1 17.9,-2 z" fill="url(#gGold)" {k}/>'),
        _sym("sound", f'<path d="M10,24 H22 L36,12 V52 L22,40 H10 Z" fill="url(#gSteel)" {k}/><path d="M44,22 Q50,32 44,42 M50,16 Q60,32 50,48" fill="none" {k}/>'),
        _sym("close", f'<path d="M18,18 L46,46 M46,18 L18,46" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'),
        _sym("moon", f'<path d="M40,8 A24,24 0 1 0 56,40 A19,19 0 1 1 40,8 Z" fill="url(#gGold)" {k}/>'),
        _sym("sun", f'<circle cx="32" cy="32" r="13" fill="url(#gGold)" {k}/>' + "".join(
            f'<path d="M32,4 V13" transform="rotate({a} 32 32)" stroke="#F2A51F" stroke-width="5" stroke-linecap="round"/>' for a in range(0, 360, 45))),
        _sym("veg", f'<circle cx="24" cy="38" r="16" fill="url(#gGreen)" {k}/><path d="M14,34 Q24,26 34,34 M18,42 Q24,36 30,42" fill="none" stroke="#2F7D2A" stroke-width="2.4"/>'
                    f'<path d="M40,20 L56,52 Q50,58 44,54 Z" fill="url(#gPump)" {k}/><path d="M44,30 L49,29 M47,38 L52,37 M50,46 L54,45" stroke="#B84A12" stroke-width="2"/>'
                    f'<path d="M40,20 Q34,8 38,4 M40,20 Q42,8 48,6 M40,20 Q36,12 30,12" fill="none" stroke="#3E9B1F" stroke-width="3.4"/>'),
        _sym("apple", f'<path d="M32,18 Q20,10 12,22 Q6,36 16,50 Q24,60 32,54 Q40,60 48,50 Q58,36 52,22 Q44,10 32,18 Z" fill="url(#gRed)" {k}/>'
                      f'<path d="M32,18 Q32,10 36,5" fill="none" stroke="#6B3A1A" stroke-width="3.4"/><path d="M36,12 Q46,4 50,12 Q42,18 36,12 Z" fill="#5DBB3A" {k}/>'
                      f'<path d="M18,28 Q20,22 26,20" stroke="#fff" stroke-width="3.4" fill="none" opacity=".8"/>'),
        _sym("bread", f'<path d="M6,38 Q6,18 32,18 Q58,18 58,38 Q58,50 32,50 Q6,50 6,38 Z" fill="url(#gWood)" {k}/>'
                      f'<path d="M20,24 L16,36 M32,22 L28,36 M44,24 L40,36" stroke="#8A4F1F" stroke-width="3"/><path d="M14,28 Q20,21 30,20" stroke="#FFE2B8" stroke-width="3" fill="none"/>'),
        _sym("pie_veg", f'<ellipse cx="32" cy="40" rx="27" ry="14" fill="#C98B4E" {k}/><ellipse cx="32" cy="34" rx="26" ry="13" fill="url(#gWood)" {k}/>'
                        f'<path d="M14,34 H50 M20,28 H44 M22,40 H42" stroke="#8A4F1F" stroke-width="2.4"/><circle cx="26" cy="31" r="3" fill="#5DBB3A"/><circle cx="38" cy="36" r="3" fill="#FF8A2B"/>'),
        _sym("pie_apple", f'<ellipse cx="32" cy="40" rx="27" ry="14" fill="#C98B4E" {k}/><ellipse cx="32" cy="34" rx="26" ry="13" fill="url(#gWood)" {k}/>'
                          f'<path d="M18,26 L38,44 M28,23 L48,41 M14,34 L28,46 M46,26 L26,44 M36,23 L16,41" stroke="#8A4F1F" stroke-width="2.4"/><circle cx="31" cy="34" r="3.4" fill="#E8463A"/>'),
        _sym("cake", f'<rect x="10" y="30" width="44" height="22" rx="4" fill="url(#gWood)" {k}/><rect x="14" y="16" width="36" height="16" rx="4" fill="url(#gGold)" {k}/>'
                     f'<path d="M14,22 Q20,28 24,22 Q30,28 34,22 Q40,28 44,22 Q48,26 50,22" fill="none" stroke="#C9780F" stroke-width="2.4"/><circle cx="32" cy="12" r="4" fill="#E8463A" {k}/>'),
        _sym("wool", f'<circle cx="22" cy="34" r="14" fill="#FFFFFF" {k}/><circle cx="40" cy="30" r="15" fill="#FFFFFF" {k}/><circle cx="32" cy="42" r="14" fill="#F2F2F2" {k}/>'
                     f'<path d="M26,40 q6,-8 12,0 q-6,6 -12,0" fill="none" stroke="#C8C8C8" stroke-width="2"/>'),
        _sym("cheese", f'<path d="M6,44 L52,18 L58,30 V50 H6 Z" fill="url(#gGold)" {k}/><path d="M6,44 H58" stroke="{INK}" stroke-width="2"/>'
                       f'<circle cx="22" cy="48" r="3" fill="#D48C14"/><circle cx="40" cy="40" r="4" fill="#D48C14"/><circle cx="48" cy="28" r="2.6" fill="#D48C14"/>'),
        _sym("cloth", f'<rect x="10" y="16" width="34" height="32" rx="4" fill="url(#gBlue)" {k}/><ellipse cx="44" cy="32" rx="9" ry="16" fill="#7FB2FF" {k}/>'
                      f'<ellipse cx="44" cy="32" rx="3" ry="6" fill="#2B5FC9"/><path d="M16,24 H38 M16,32 H38 M16,40 H38" stroke="#fff" stroke-width="2" opacity=".5"/>'),
        _sym("lock", f'<path d="M20,28 V20 Q20,8 32,8 Q44,8 44,20 V28" fill="none" stroke="{INK}" stroke-width="8"/><path d="M20,28 V20 Q20,8 32,8 Q44,8 44,20 V28" fill="none" stroke="#B7C1CF" stroke-width="4"/>'
                     f'<rect x="12" y="28" width="40" height="30" rx="6" fill="url(#gGold)" {k}/><circle cx="32" cy="41" r="4" fill="{INK}"/><path d="M32,43 V50" stroke="{INK}" stroke-width="3.4"/>'),
        _sym("barn", f'<path d="M8,30 L32,12 L56,30 V56 H8 Z" fill="url(#gSteelD)" {k}/>'
                     f'<path d="M2,32 L32,8 L62,32 L58,36 L32,16 L6,36 Z" fill="url(#gWood)" {k}/>'
                     f'<path d="M30,10 Q26,2 20,2 M34,10 Q38,2 44,2" fill="none" stroke="{INK}" stroke-width="4"/><path d="M30,10 Q26,2 20,2 M34,10 Q38,2 44,2" fill="none" stroke="#B97A45" stroke-width="2"/>'
                     f'<circle cx="32" cy="43" r="11" fill="#3A4762" {k}/><circle cx="32" cy="43" r="6.5" fill="none" stroke="#4FF3FF" stroke-width="3"/>'
                     f'<path d="M32,39 V47 M29,41 L32,39 L35,41" stroke="#E6FFFF" stroke-width="1.8" fill="none" stroke-linecap="round"/>'),
        _sym("board", f'<path d="M14,58 V30 M50,58 V30" stroke="{INK}" stroke-width="7"/><path d="M14,58 V30 M50,58 V30" stroke="#B97A45" stroke-width="3.4"/>'
                      f'<rect x="6" y="14" width="52" height="30" rx="4" fill="url(#gWood)" {k}/><path d="M2,16 L32,2 L62,16" fill="url(#gRed)" {k}/>'
                      f'<rect x="13" y="19" width="16" height="20" fill="#FFF8E6" {k} transform="rotate(-5 21 29)"/><rect x="35" y="19" width="16" height="20" fill="#FFF8E6" {k} transform="rotate(5 43 29)"/>'),
        _sym("bolt", f'<path d="M14,16 L24,8 L34,16 L30,24 H18 Z" fill="url(#gSteel)" {k}/><rect x="20" y="24" width="8" height="30" rx="2" fill="url(#gSteel)" {k}/>'
                     f'<path d="M20,30 L28,28 M20,36 L28,34 M20,42 L28,40 M20,48 L28,46" stroke="{INK}" stroke-width="2" opacity=".6"/>'
                     f'<path d="M36,22 L48,14 L58,22 L54,30 H40 Z" fill="url(#gSteel)" {k}/><rect x="43" y="30" width="8" height="26" rx="2" fill="url(#gSteel)" {k}/>'
                     f'<path d="M43,36 L51,34 M43,42 L51,40 M43,48 L51,46" stroke="{INK}" stroke-width="2" opacity=".6"/>'
                     f'<circle cx="24" cy="15" r="3" fill="#4FF3FF"/><circle cx="48" cy="21" r="3" fill="#4FF3FF"/>'),
        _sym("hinge", f'<rect x="6" y="14" width="24" height="36" rx="4" fill="url(#gIngot)" {k}/><rect x="34" y="14" width="24" height="36" rx="4" fill="url(#gIngot)" {k}/>'
                      f'<rect x="27" y="10" width="10" height="44" rx="5" fill="url(#gGold)" {k}/>'
                      f'<circle cx="16" cy="24" r="2.6" fill="{INK}"/><circle cx="16" cy="40" r="2.6" fill="{INK}"/><circle cx="48" cy="24" r="2.6" fill="{INK}"/><circle cx="48" cy="40" r="2.6" fill="{INK}"/>'
                      f'<path d="M12,32 H22 M42,32 L50,28 M42,32 L50,36" stroke="#4FF3FF" stroke-width="2.6" stroke-linecap="round"/>'),
        _sym("vlock", f'<path d="M20,28 V20 Q20,8 32,8 Q44,8 44,20 V28" fill="none" stroke="{INK}" stroke-width="8"/><path d="M20,28 V20 Q20,8 32,8 Q44,8 44,20 V28" fill="none" stroke="#B9C6D6" stroke-width="4"/>'
                      f'<rect x="10" y="26" width="44" height="32" rx="8" fill="url(#gSteelD)" {k}/><circle cx="32" cy="42" r="10" fill="none" stroke="#4FF3FF" stroke-width="3.4"/>'
                      f'<path d="M32,36 V48 M28,38 L32,36 L36,38" stroke="#E6FFFF" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
                      f'<path d="M15,31 H26" stroke="#fff" stroke-width="2.4" opacity=".5" stroke-linecap="round"/>'),
        _sym("globe", f'<circle cx="32" cy="32" r="24" fill="url(#gBlue)" {k}/><path d="M8,32 H56 M32,8 Q18,32 32,56 Q46,32 32,8" fill="none" stroke="#fff" stroke-width="2.6" opacity=".85"/>'),
    ]
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{defs}</defs>{"".join(syms)}</svg>'


LEVEL_SHIELD = f"""<svg viewBox="0 0 62 66"><defs><radialGradient id="lvS" cx=".4" cy=".35"><stop offset="0" stop-color="#6C86B8"/><stop offset="1" stop-color="#1E2A46"/></radialGradient>
<linearGradient id="lvR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE7A0"/><stop offset="1" stop-color="#B9750E"/></linearGradient></defs>
<circle cx="31" cy="33" r="29" fill="url(#lvR)" stroke="{INK}" stroke-width="3.4"/>
<circle cx="31" cy="33" r="22" fill="url(#lvS)" stroke="{INK}" stroke-width="2.4"/>
<circle cx="31" cy="33" r="19" fill="none" stroke="#4FF3FF" stroke-width="2" opacity=".8"/>
""" + "".join(f'<circle cx="{31 + 25.5 * __import__("math").cos(t * 0.785):.1f}" cy="{33 + 25.5 * __import__("math").sin(t * 0.785):.1f}" r="1.8" fill="#7A4A0A"/>' for t in range(8)) + """
<path d="M14,22 Q22,12 34,11" fill="none" stroke="#fff" stroke-width="3" opacity=".45" stroke-linecap="round"/></svg>"""


PIP = f"""<svg viewBox="0 0 100 100" class="pip">
<defs><linearGradient id="ravB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A5A86"/><stop offset="1" stop-color="#1F2540"/></linearGradient>
<linearGradient id="helm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E2ECF7"/><stop offset="1" stop-color="#7E8C9E"/></linearGradient></defs>
<path d="M30,78 L18,96 L34,88 L40,98 L46,84 Z" fill="#2A3150" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>
<ellipse cx="52" cy="60" rx="30" ry="32" fill="url(#ravB)" stroke="{INK}" stroke-width="3.4"/>
<path d="M26,58 Q14,72 22,86 Q34,80 38,66 Z" fill="#2A3150" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>
<path d="M30,66 L34,76 M26,70 L30,80" stroke="#4FF3FF" stroke-width="2" stroke-linecap="round"/>
<ellipse cx="56" cy="72" rx="15" ry="16" fill="#3A4670"/>
<circle cx="42" cy="46" r="12" fill="#FFF" stroke="{INK}" stroke-width="3"/><circle cx="66" cy="46" r="12" fill="#FFF" stroke="{INK}" stroke-width="3"/>
<circle class="eye" cx="44" cy="47" r="6.5" fill="#0FA3C4"/><circle class="eye" cx="64" cy="47" r="6.5" fill="#0FA3C4"/>
<circle cx="44" cy="47" r="3.2" fill="{INK}"/><circle cx="64" cy="47" r="3.2" fill="{INK}"/>
<circle cx="46" cy="44" r="2" fill="#fff"/><circle cx="66" cy="44" r="2" fill="#fff"/>
<path d="M47,56 L61,56 L54,72 Z" fill="#3B3F4E" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>
<path d="M49,57 L59,57" stroke="#9AA6B6" stroke-width="1.6"/>
<path d="M28,34 Q54,8 80,34 L76,38 Q54,26 32,38 Z" fill="url(#helm)" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>
<path d="M30,32 Q18,26 14,12 Q24,18 34,26 Z M78,32 Q90,26 94,12 Q84,18 74,26 Z" fill="#F3E6C8" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>
<path d="M54,16 V36" stroke="#D99A3D" stroke-width="4"/><circle cx="54" cy="26" r="3" fill="#4FF3FF" stroke="{INK}" stroke-width="1.4"/>
</svg>"""


def use(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<svg viewBox="0 0 64 64"{c}><use href="#i-{name}"/></svg>'


HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1">
<title>Starvane – Playable Preview</title>
<meta name="claude:search" content="Playable preview of Starvane, a rune-tech Viking city-building game on a floating sky island in a chunky, colourful isometric style similar to Clash of Clans. Collect Runecoin and Starsteel, upgrade longhouses with builders, finish quests, open gifts and upgrade the Clan Storage with vault parts. English, German and Spanish.">
<style>
/* VOICE playful, premium mobile-game | IDEA rune-tech Vikings: a Norse sky clan powered by glowing runes | PICTURE the floating island fills the screen
   COLOUR deep sky + aurora, dark starsteel HUD, cyan rune glow, bronze/gold trims, frost-steel panels | TYPE Lilita One (UI) + Cinzel (title)
   LAYOUT profile top-left, resources top-right, side buttons, hero Build button bottom-centre, Pip guide bottom-left */
%FONTS%
:root{--ink:#1E1A26;--gold:#FFC93C;--gold2:#E89A16;--parch:#F2F6FA;--parch2:#CDD9E6;--blue1:#5C93F0;--blue2:#2B57B8;--green1:#8FEA6A;--green2:#23A05A;--red1:#FF6B5E;--red2:#C9271F;--rune:#4FF3FF;--steel1:#3A4762;--steel2:#171E2E;--bronze:#D99A3D}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none}
html,body{margin:0;height:100%;overflow:hidden;background:#2A5FA8;font-family:"Lilita One","Trebuchet MS",system-ui,sans-serif;color:#fff;touch-action:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
.t{paint-order:stroke fill;-webkit-text-stroke:5px var(--ink);text-shadow:0 3px 0 var(--ink);letter-spacing:.02em}
.t3{paint-order:stroke fill;-webkit-text-stroke:3.4px var(--ink);text-shadow:0 2px 0 var(--ink)}
button{font-family:inherit;cursor:pointer;border:0;padding:0;background:none;color:inherit}
</style>
</head>
<body>
%SPRITE%

<!-- ======================= WORLD ======================= -->
<style>
svg.world{position:absolute;inset:0;width:100%;height:100%;display:block;cursor:grab}
svg.world.drag{cursor:grabbing}
.sky-day,.sky-night,.stars,.moon,.sun,.night-tint,.cloud{transition:opacity 1.6s ease,filter 1.6s ease}
body.night .sky-day,body.night .sun,body.night .flock{opacity:0}
body:not(.night) .sky-night,body:not(.night) .stars,body:not(.night) .moon{opacity:0}
.night-tint{opacity:0;pointer-events:none}body.night .night-tint{opacity:.42}
body.night .win{filter:drop-shadow(0 0 3px #FFD36B) drop-shadow(0 0 9px #FFB347)}
body.night .rwin,body.night .rglow{filter:drop-shadow(0 0 3px #4FF3FF) drop-shadow(0 0 8px #0FA3C4)}
.rglow{animation:rglow 2.8s ease-in-out infinite alternate}@keyframes rglow{from{opacity:.7}to{opacity:1}}
.ring{stroke-dasharray:14 8;animation:orbit 3s linear infinite}@keyframes orbit{to{stroke-dashoffset:-44}}
.hover{animation:hover 3.4s ease-in-out infinite}@keyframes hover{50%{transform:translateY(-6px)}}
.beacon{animation:pulse 1.6s ease-in-out infinite alternate}.spark{animation:flicker .25s steps(2) infinite alternate}
.ship1{animation:ship 60s ease-in-out infinite alternate}@keyframes ship{to{translate:240px 40px}}
.ship2{animation:ship2 80s linear infinite alternate}@keyframes ship2{to{translate:-320px 30px}}
.aurora{opacity:.32;transition:opacity 1.6s}body.night .aurora{opacity:1}
.aur{animation:aur 14s ease-in-out infinite alternate}@keyframes aur{to{translate:120px 26px}}
body.night .lampglow{opacity:.55}body.night .cloud{filter:brightness(.5) saturate(.7)}
.bob{animation:bob 7s ease-in-out infinite}@keyframes bob{50%{transform:translateY(-9px)}}
.cloud{animation:drift 70s linear infinite alternate}.cloud.slow{animation-duration:120s}
@keyframes drift{from{translate:-50px 0}to{translate:70px 0}}
.neighbour{animation:nb 46s ease-in-out infinite alternate}@keyframes nb{to{translate:110px -24px}}
.sails{animation:spin 7s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}
.flag{animation:wave 1.6s ease-in-out infinite alternate}@keyframes wave{from{transform:skewY(-4deg) scaleX(.96)}to{transform:skewY(5deg) scaleX(1.03)}}
.flicker{animation:flicker .3s ease-in-out infinite alternate}@keyframes flicker{to{opacity:.82}}
.smoke{animation:smoke 3.5s ease-out infinite}@keyframes smoke{from{opacity:.9;translate:0 4px}to{opacity:0;translate:6px -14px}}
.fall{animation:fall .7s linear infinite}@keyframes fall{to{stroke-dashoffset:-32}}
.glowpulse,.crystal,.twinkle{animation:pulse 2.4s ease-in-out infinite alternate}@keyframes pulse{from{opacity:.45}to{opacity:1}}
.flock{animation:flock 26s linear infinite}@keyframes flock{from{translate:-300px 40px}to{translate:1300px -60px}}
.bird{animation:flap .5s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:center}@keyframes flap{to{transform:scaleY(-.6)}}
.bld{cursor:pointer;transition:filter .2s}
.bld:hover{filter:brightness(1.08)}
.bld.sel{filter:drop-shadow(0 0 0 #fff) drop-shadow(0 0 6px #BFFBFF) drop-shadow(0 0 14px #4FF3FF) brightness(1.08)}
.bubble{cursor:pointer}
.bubble .b-in{animation:bubble 1.6s ease-in-out infinite;transform-box:fill-box;transform-origin:center bottom}
@keyframes bubble{0%,100%{transform:translateY(0)}50%{transform:translateY(-7px)}}
.bubble.pop .b-in{animation:pop .35s ease-in forwards}@keyframes pop{to{transform:scale(1.5);opacity:0}}
.chip{pointer-events:none}
</style>
<svg class="world" id="world" viewBox="-960 -640 1920 1280" preserveAspectRatio="xMidYMid slice">
  %DEFS%
  <defs>
    <linearGradient id="skyDay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B3F8C"/><stop offset=".4" stop-color="#3B86D6"/><stop offset=".78" stop-color="#9BD6F2"/><stop offset="1" stop-color="#E2F6FF"/></linearGradient>
    <linearGradient id="skyNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050822"/><stop offset=".55" stop-color="#0F1D57"/><stop offset="1" stop-color="#23367E"/></linearGradient>
    <radialGradient id="sunG"><stop offset="0" stop-color="#FFFBE0"/><stop offset=".3" stop-color="#FFF0A8" stop-opacity=".85"/><stop offset="1" stop-color="#FFF0A8" stop-opacity="0"/></radialGradient>
    <radialGradient id="moonG" cx=".35" cy=".35"><stop offset="0" stop-color="#FFF"/><stop offset="1" stop-color="#C9D2FF"/></radialGradient>
    <filter id="aurBlur" x="-20%" y="-200%" width="140%" height="500%"><feGaussianBlur stdDeviation="22"/></filter>
    <radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#0A1A3A" stop-opacity=".35"/></radialGradient>
  </defs>
  <g id="bg">
    <rect class="sky-day" x="-3000" y="-2000" width="6000" height="4000" fill="url(#skyDay)"/>
    <rect class="sky-night" x="-3000" y="-2000" width="6000" height="4000" fill="url(#skyNight)"/>
  </g>
  <g class="stars">%STARS%</g>
  <g class="sun"><circle cx="640" cy="-380" r="300" fill="url(#sunG)"/><circle cx="640" cy="-380" r="64" fill="#FFF8D6"/></g>
  <g class="moon"><circle cx="-650" cy="-420" r="62" fill="url(#moonG)"/><circle cx="-670" cy="-432" r="12" fill="#D6DCFF" opacity=".7"/><circle cx="-632" cy="-400" r="8" fill="#D6DCFF" opacity=".6"/></g>
  %AURORA% %FAR% %CLOUDS_BACK% %BIRDS% %NEIGHBOUR%
  <g class="bob"><g transform="translate(0,-150) scale(1.06)" id="colony">%COLONY%<g id="bubbles">%BUBBLES%</g><g id="chips"></g></g></g>
  <rect class="night-tint" x="-3000" y="-2000" width="6000" height="4000" fill="#16246A" style="mix-blend-mode:multiply"/>
  %CLOUD_SEA%
</svg>
<div style="position:absolute;inset:0;pointer-events:none;background:radial-gradient(120% 90% at 50% 45%,transparent 60%,rgba(10,26,58,.35))"></div>

<!-- ======================= HUD ======================= -->
<style>
.hud{position:absolute;inset:0;pointer-events:none;transition:opacity .5s}
.hud>*{pointer-events:auto}
body:not(.loaded) .hud{opacity:0}
.hud{transition:opacity .6s .3s}
/* profile */
.prof{position:absolute;left:12px;top:12px;display:flex;align-items:center;gap:8px;cursor:pointer}
.lvl{position:relative;width:62px;height:66px;flex:none;filter:drop-shadow(0 4px 0 rgba(0,0,0,.3))}
.lvl svg{position:absolute;inset:0;width:100%;height:100%}
.lvl b{position:absolute;inset:0;display:grid;place-items:center;font-size:24px;font-weight:400;padding-bottom:4px}
.pinfo{display:flex;flex-direction:column;gap:4px}
.pname{font-size:19px}
.xp{width:150px;height:16px;border-radius:9px;background:#141A26;border:3px solid var(--ink);box-shadow:inset 0 0 0 2px #3E5A7E;overflow:hidden;position:relative}
.xp i{position:absolute;left:0;top:0;bottom:0;width:40%;background:linear-gradient(#9BE3FF,#2E8FE0);border-radius:6px;transition:width .5s}
/* resources */
.res-col{position:absolute;right:16px;top:12px;display:flex;flex-direction:column;gap:12px;align-items:flex-end}
.res{position:relative;height:40px;width:196px;border-radius:12px;padding:0 14px 0 44px;display:flex;align-items:center;justify-content:flex-end;
  background:linear-gradient(var(--steel1),var(--steel2));border:3px solid var(--ink);box-shadow:inset 0 0 0 2px #5C7396,inset 0 -2px 0 2px rgba(79,243,255,.35),0 4px 0 rgba(0,0,0,.3),0 0 14px rgba(79,243,255,.18)}
.res .fill{position:absolute;left:5px;bottom:5px;height:6px;border-radius:3px;background:linear-gradient(90deg,#FFE07A,#F2A922);opacity:.9;transition:width .5s}
.res.sup .fill{background:linear-gradient(90deg,#BFF6FF,#3FA8D6)}
.res .ic{position:absolute;left:-18px;top:50%;width:56px;height:56px;transform:translateY(-50%);filter:drop-shadow(0 3px 0 rgba(0,0,0,.35))}
.res span{font-size:22px;position:relative;top:-2px}
.res.gem{padding-right:24px}
.res.bump .ic{animation:bump .35s}@keyframes bump{50%{transform:translateY(-50%) scale(1.25)}}
.plus{position:absolute;right:-14px;top:50%;transform:translateY(-50%);width:30px;height:30px;border-radius:9px;display:grid;place-items:center;font-size:24px;
  background:linear-gradient(var(--green1),var(--green2));border:3px solid var(--ink);box-shadow:inset 0 2px 0 rgba(255,255,255,.5)}
/* round side buttons */
.side{position:absolute;display:flex;flex-direction:column;gap:14px}
.side.l{left:12px;top:96px}.side.r{right:14px;top:182px}
.side.r{gap:10px}
.rb{position:relative;width:62px;display:flex;flex-direction:column;align-items:center;gap:0}
.rb .disc{width:58px;height:58px;border-radius:50%;display:grid;place-items:center;
  background:radial-gradient(circle at 35% 30%,#6C86B8,#1E2A46 72%);border:3px solid var(--ink);
  box-shadow:inset 0 0 0 3px var(--bronze),inset 0 0 0 5px #1E1A26,inset 0 0 12px 5px rgba(79,243,255,.45),0 4px 0 rgba(0,0,0,.3);transition:transform .1s}
.rb .disc svg{width:40px;height:40px;filter:drop-shadow(0 2px 0 rgba(0,0,0,.3))}
.rb small{margin-top:-6px;font-size:13px;background:linear-gradient(var(--steel1),var(--steel2));border:2.5px solid var(--ink);border-radius:8px;padding:1px 7px;white-space:nowrap}
.rb:active .disc{transform:translateY(3px) scale(.96)}
.rb.ev .disc{background:radial-gradient(circle at 35% 30%,#FFD08A,#D9621B 70%)}
.badge{position:absolute;top:-4px;right:-2px;min-width:24px;height:24px;padding:0 6px;border-radius:12px;display:grid;place-items:center;font-size:15px;
  background:linear-gradient(var(--red1),var(--red2));border:2.5px solid var(--ink);box-shadow:0 2px 0 rgba(0,0,0,.3);animation:badge 1.8s ease-in-out infinite}
@keyframes badge{0%,80%,100%{transform:scale(1)}90%{transform:scale(1.2)}}
.timer{position:absolute;top:-8px;left:50%;transform:translateX(-50%);font-size:11px;background:#141A26;border-radius:6px;padding:0 5px;white-space:nowrap}
/* bottom dock */
.dock{position:absolute;left:50%;bottom:10px;transform:translateX(-50%);display:flex;align-items:flex-end;gap:10px;padding:10px 16px 10px;
  background:linear-gradient(var(--steel1),var(--steel2));border:3px solid var(--ink);border-radius:24px;box-shadow:inset 0 0 0 3px var(--bronze),inset 0 3px 0 4px rgba(79,243,255,.25),0 6px 0 rgba(0,0,0,.3),0 0 22px rgba(79,243,255,.22)}
.sq{position:relative;width:78px;height:74px;border-radius:18px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding-bottom:5px;
  background:linear-gradient(#5D8BD6,#243F86);border:3px solid var(--ink);box-shadow:inset 0 3px 0 rgba(255,255,255,.35),inset 0 -6px 0 rgba(0,0,0,.22),inset 0 0 0 2px rgba(79,243,255,.35),0 4px 0 var(--ink);transition:transform .1s}
.sq svg{position:absolute;top:-16px;left:50%;transform:translateX(-50%);width:58px;height:58px;filter:drop-shadow(0 3px 0 rgba(0,0,0,.3))}
.sq small{font-size:13px;position:relative;max-width:74px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sq:active{transform:translateY(3px)}
.sq.hero{width:104px;height:96px;margin-top:-30px;background:linear-gradient(#FFE27A,#F29A1E);border-radius:24px}
.sq.hero svg{width:78px;height:78px;top:-26px}
.sq.hero small{font-size:18px}
.sq.hero::before{content:"";position:absolute;inset:-9px;border-radius:30px;border:4px solid #FFE27A;opacity:.0;animation:ring 1.8s ease-out infinite}
@keyframes ring{0%{opacity:.9;transform:scale(.92)}100%{opacity:0;transform:scale(1.15)}}
.sq.shop{background:linear-gradient(#D7B6FF,#7B45E0)}
/* Pip */
.pipbox{position:absolute;left:10px;bottom:118px;display:flex;align-items:flex-end;gap:6px;transition:transform .4s,opacity .4s}
.pipbox.hide{transform:translateX(-140%);opacity:0}
.pip{width:96px;height:96px;filter:drop-shadow(0 4px 0 rgba(0,0,0,.3));animation:pipbob 2.6s ease-in-out infinite}
@keyframes pipbob{50%{transform:translateY(-5px) rotate(-2deg)}}
.say{position:relative;max-width:240px;margin-bottom:46px;padding:10px 14px;border-radius:16px;color:var(--ink);font-size:17px;line-height:1.2;
  background:linear-gradient(var(--parch),var(--parch2));border:3px solid var(--ink);box-shadow:0 4px 0 rgba(0,0,0,.25)}
.say::before{content:"";position:absolute;left:-11px;bottom:14px;width:16px;height:16px;background:var(--parch2);border-left:3px solid var(--ink);border-bottom:3px solid var(--ink);transform:rotate(45deg)}
/* toast */
.toast{position:absolute;left:50%;top:92px;transform:translate(-50%,-20px) scale(.8);opacity:0;padding:10px 22px;border-radius:14px;font-size:20px;white-space:nowrap;pointer-events:none;
  background:linear-gradient(var(--steel1),var(--steel2));border:3px solid var(--ink);box-shadow:inset 0 0 0 2px var(--rune),0 5px 0 rgba(0,0,0,.3),0 0 18px rgba(79,243,255,.4);transition:all .25s cubic-bezier(.2,1.6,.4,1)}
.toast.show{opacity:1;transform:translate(-50%,0) scale(1)}
.toast.gold{background:linear-gradient(#FFE27A,#F29A1E)}.toast.red{background:linear-gradient(var(--red1),var(--red2))}
.fly{position:fixed;width:42px;height:42px;z-index:50;pointer-events:none}
.float{position:fixed;z-index:51;font-size:26px;pointer-events:none;animation:floatup 1s ease-out forwards}
@keyframes floatup{to{transform:translateY(-60px);opacity:0}}
</style>
<div class="hud" id="hud">
  <div class="prof" id="prof">
    <div class="lvl">%LEVELSHIELD%<b class="t" id="lvl">7</b></div>
    <div class="pinfo"><div class="pname t" id="pname">Starvane</div><div class="xp"><i id="xpbar"></i></div></div>
  </div>
  <button class="builders" id="builders"><span class="bh">%I_HAMMER%</span><span class="t3"><span data-i18n="ui.builders">Builders</span> <b id="bcount">2/2</b></span></button>
  <div class="res-col">
    <div class="res gold" id="r-gold"><div class="fill" id="f-gold"></div><div class="ic">%I_COIN%</div><span class="t" id="v-gold">0</span></div>
    <div class="res sup" id="r-sup"><div class="fill" id="f-sup"></div><div class="ic">%I_CRATE%</div><span class="t" id="v-sup">0</span></div>
    <div class="res gem" id="r-gem"><div class="ic">%I_GEM%</div><span class="t" id="v-gem">0</span><button class="plus t3" data-open="shop">+</button></div>
  </div>
  <div class="side l">
    <button class="rb" data-open="quests"><div class="disc">%I_SCROLL%</div><small class="t3" data-i18n="ui.quests">Quests</small><span class="badge t3" id="qbadge">3</span></button>
    <button class="rb ev" data-soon><div class="disc">%I_PUMPKIN%</div><small class="t3" data-i18n="ui.events">Events</small><span class="timer t3" id="evtimer">2d 14h</span></button>
    <button class="rb" data-open="gifts"><div class="disc">%I_GIFT%</div><small class="t3" data-i18n="ui.gifts">Gifts</small><span class="badge t3" id="gbadge">2</span></button>
  </div>
  <div class="side r">
    <button class="rb" data-open="storage" id="storebtn"><div class="disc">%I_BARN%</div><small class="t3" data-i18n="ui.storage">Storage</small><span class="badge t3" id="sbadge" style="display:none"></span></button>
    <button class="rb" data-open="settings"><div class="disc">%I_GEAR%</div><small class="t3" data-i18n="ui.settings">Settings</small></button>
    <button class="rb" data-soon><div class="disc">%I_SHIELD%</div><small class="t3" data-i18n="ui.alliance">Alliance</small></button>
    <button class="rb" data-soon><div class="disc">%I_MARKET%</div><small class="t3" data-i18n="ui.market">Market</small></button>
  </div>
  <div class="pipbox hide" id="pipbox">%PIP%<div class="say" id="say" data-i18n="tutorial.collect_hint">Tap the bubbles to collect!</div></div>
  <div class="dock">
    <button class="sq" data-soon>%I_BOOK%<small class="t3" data-i18n="ui.research">Research</small><span class="badge t3">1</span></button>
    <button class="sq" data-soon>%I_SHIP%<small class="t3" data-i18n="ui.expeditions">Expeditions</small></button>
    <button class="sq hero" data-soon>%I_HAMMER%<small class="t" data-i18n="ui.build">Build</small></button>
    <button class="sq" data-soon>%I_PEOPLE%<small class="t3" data-i18n="ui.neighbours">Neighbours</small><span class="badge t3">5</span></button>
    <button class="sq shop" data-open="shop">%I_GEM%<small class="t3" data-i18n="ui.shop">Shop</small></button>
  </div>
  <div class="toast t3" id="toast"></div>
</div>

<!-- ======================= PANELS ======================= -->
<style>
.veil{position:absolute;inset:0;background:rgba(10,16,40,.45);opacity:0;pointer-events:none;transition:opacity .2s}
.veil.on{opacity:1;pointer-events:auto}
.panel{position:absolute;left:50%;top:50%;width:min(520px,94vw);max-height:84vh;overflow:auto;transform:translate(-50%,-46%) scale(.9);opacity:0;pointer-events:none;
  color:var(--ink);background:linear-gradient(var(--parch),var(--parch2));border:4px solid var(--ink);border-radius:24px;padding:58px 18px 18px;
  box-shadow:inset 0 0 0 4px #9FD9E8,inset 0 0 0 6px #fff8,0 10px 0 rgba(0,0,0,.3),0 0 40px rgba(79,243,255,.25);transition:all .25s cubic-bezier(.2,1.4,.4,1)}
.panel.on{opacity:1;transform:translate(-50%,-50%) scale(1);pointer-events:auto}
.panel h2{position:absolute;left:50%;top:-6px;transform:translateX(-50%);margin:0;padding:8px 34px 12px;font-weight:400;font-size:26px;color:#fff;white-space:nowrap;
  background:linear-gradient(#4A5C82,#1B2440);border:4px solid var(--ink);border-radius:14px 14px 22px 22px;box-shadow:inset 0 0 0 2px var(--bronze),inset 0 -3px 0 3px rgba(79,243,255,.55),0 4px 0 rgba(0,0,0,.25),0 0 16px rgba(79,243,255,.35)}
.x{position:absolute;right:10px;top:10px;width:40px;height:40px;border-radius:12px;display:grid;place-items:center;
  background:linear-gradient(var(--red1),var(--red2));border:3px solid var(--ink);box-shadow:inset 0 2px 0 rgba(255,255,255,.4),0 3px 0 rgba(0,0,0,.3)}
.x svg{width:26px;height:26px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:48px;padding:6px 18px;border-radius:14px;font-size:20px;color:#fff;
  background:linear-gradient(var(--green1),var(--green2));border:3px solid var(--ink);box-shadow:inset 0 3px 0 rgba(255,255,255,.45),inset 0 -5px 0 rgba(0,0,0,.2),0 4px 0 var(--ink);transition:transform .1s}
.btn:active{transform:translateY(3px)}
.btn.blue{background:linear-gradient(var(--blue1),var(--blue2))}.btn.gold{background:linear-gradient(#FFE27A,#F29A1E)}
.btn svg{width:28px;height:28px}
.btn:disabled{filter:grayscale(.8) brightness(.9)}
/* building panel */
.binfo{display:flex;gap:14px;align-items:center}
.thumb{width:150px;height:140px;flex:none;border-radius:16px;background:radial-gradient(circle at 50% 40%,#D2ECFF,#6FA6DA);border:3px solid var(--ink);box-shadow:inset 0 0 0 3px #fff8}
.thumb svg{width:100%;height:100%}
.bname{font-size:26px;line-height:1.1}
.stars{display:flex;gap:2px;margin:6px 0}
.stars svg{width:24px;height:24px}.stars .off{filter:grayscale(1) brightness(1.3);opacity:.5}
.desc{font-family:system-ui,sans-serif;font-size:15px;line-height:1.35;color:#2B3446}
.prod{display:inline-flex;align-items:center;gap:6px;margin-top:8px;padding:4px 10px;border-radius:10px;background:#fff8;border:2px solid #9FB3C8;font-size:16px}
.prod svg{width:24px;height:24px}
.row{display:flex;gap:10px;justify-content:center;margin-top:16px;flex-wrap:wrap}
/* quests */
.q{display:flex;align-items:center;gap:12px;padding:10px 12px;margin-bottom:10px;border-radius:14px;background:#fff9;border:3px solid #9FB3C8}
.q>svg{width:44px;height:44px;flex:none}
.q .qt{flex:1;font-size:17px}
.qbar{height:16px;margin-top:6px;border-radius:9px;background:#2C3A55;border:2.5px solid var(--ink);overflow:hidden}
.qbar i{display:block;height:100%;width:0;background:linear-gradient(#B8F27A,#45A322);transition:width .4s}
.q .btn{min-height:40px;font-size:16px;padding:4px 12px}
/* shop */
.packs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.pack{position:relative;border-radius:16px;padding:10px 6px 8px;text-align:center;background:linear-gradient(#EFE3FF,#C9B0F5);border:3px solid var(--ink);box-shadow:inset 0 0 0 3px #fff9}
.pack svg{width:64px;height:64px;display:block;margin:4px auto}
.pack .pn{font-size:16px}.pack .pa{font-size:22px;color:#fff}
.pack .btn{width:100%;min-height:40px;font-size:17px;margin-top:6px}
.pack .tag{position:absolute;top:-10px;left:50%;transform:translateX(-50%);font-size:12px;padding:2px 8px;border-radius:8px;white-space:nowrap;background:linear-gradient(var(--red1),var(--red2));border:2px solid var(--ink);color:#fff}
.pack.big{background:linear-gradient(#FFF2B0,#F5C44A)}
/* builders, upgrade info, rewards, gifts */
.builders{position:absolute;left:50%;top:12px;transform:translateX(-50%);display:flex;align-items:center;gap:6px;height:38px;padding:0 14px 0 6px;border-radius:12px;font-size:17px;
  background:linear-gradient(var(--steel1),var(--steel2));border:3px solid var(--ink);box-shadow:inset 0 0 0 2px #5C7396,0 4px 0 rgba(0,0,0,.3),0 0 12px rgba(79,243,255,.2)}
.builders .bh svg{width:34px;height:34px;display:block}.builders b{font-weight:400;color:var(--rune)}.builders.full b{color:#FF8A80}
.upinfo{margin-top:12px;padding:10px 12px;border-radius:14px;background:#fffb;border:3px solid #9FB3C8;font-size:17px;display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center}
.upinfo .qbar{flex-basis:100%;margin:0}.upinfo span{display:inline-flex;align-items:center;gap:4px}.upinfo svg{width:24px;height:24px}
.upinfo:empty{display:none}
.rws{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}
.chipr{display:inline-flex;align-items:center;gap:3px;padding:1px 8px 1px 3px;border-radius:10px;background:#2C3A55;color:#fff;font-size:15px;border:2px solid var(--ink)}
.chipr svg{width:22px;height:22px}
.q .done{font-size:15px;color:#3E9B1F;white-space:nowrap}
.gift{display:flex;align-items:center;gap:12px;padding:10px;margin-bottom:10px;border-radius:16px;background:#fffb;border:3px solid #9FB3C8}
.ava{width:48px;height:48px;flex:none;border-radius:50%;display:grid;place-items:center;font-size:22px;color:#fff;border:3px solid var(--ink);box-shadow:inset 0 3px 0 rgba(255,255,255,.35)}
.gift .gt{flex:1;font-size:17px}.gift .gt small{display:block;font-family:system-ui,sans-serif;font-size:13px;color:#4A5670}
.gift .btn{min-height:44px;font-size:17px;padding:4px 14px}
.gift.gone{animation:giftout .35s ease-in forwards}@keyframes giftout{to{opacity:0;transform:translateX(40px)}}
.empty{text-align:center;font-family:system-ui,sans-serif;color:#4A5670;padding:18px}
@media (max-width:640px){.builders{top:auto;bottom:100px;left:auto;right:12px;transform:none;height:32px;font-size:14px}.builders .bh svg{width:26px;height:26px}}
/* vault parts & storage upgrade */
.supg{padding:10px 12px;margin-bottom:6px;border-radius:16px;background:linear-gradient(#2E3B57,#18203A);border:3px solid var(--ink);color:#fff;
  box-shadow:inset 0 0 0 2px var(--bronze),inset 0 0 18px rgba(79,243,255,.25)}
.uph{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;font-size:19px}.uph span{display:flex;align-items:center;gap:6px}
.uph svg{width:34px;height:34px}.uph b{font-weight:400}.uph small{font-size:15px;color:var(--rune)}
.parts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:8px}
.part{position:relative;border-radius:14px;padding:8px 4px 6px;text-align:center;background:#fffb;border:3px solid #9FB3C8;color:var(--ink)}
.supg .part{background:#ffffff14;border-color:#5C7396;color:#fff}.supg .part .gn{color:#DCE8F5}
.part svg{width:44px;height:44px;display:block;margin:0 auto 2px}.part .pc{position:absolute;top:4px;right:7px;font-size:17px;color:#fff}
.part.miss .pc{color:#FF9A90}.part.ok{box-shadow:inset 0 0 0 2px #8FEA6A}
.part .gn{font-family:system-ui,sans-serif;font-size:12.5px;font-weight:700;line-height:1.15;min-height:29px;color:#2B3446}
.btn.mini{min-height:34px;padding:2px 10px;font-size:15px;margin-top:4px;gap:3px}.btn.mini svg{width:20px;height:20px}
.okm{margin-top:6px;font-size:20px;color:#8FEA6A}
#p-shop .sec{margin-top:16px}
.kn{display:flex;gap:12px;align-items:flex-start;padding:10px 12px;border-radius:16px;background:#fffb;border:3px solid #9FB3C8}
.kn>svg{width:48px;height:48px;flex:none}.kn .kt{flex:1}.kn small{display:block;margin-top:6px;font-family:system-ui,sans-serif;font-size:13px;color:#4A5670}
.kn .btn.mini{min-height:40px}.kn .row .t3{font-size:15px}
/* storage */
.cap{display:flex;align-items:center;gap:10px;font-size:17px;margin-bottom:12px}.cap .qbar{flex:1;margin:0}.cap b{font-weight:400}
.sec{margin:12px 0 6px;font-size:18px;color:#35507A}
.goods{display:grid;grid-template-columns:repeat(auto-fill,minmax(92px,1fr));gap:8px}
.good{position:relative;border-radius:14px;padding:8px 4px 6px;text-align:center;background:#fffb;border:3px solid #9FB3C8}
.good svg{width:46px;height:46px;display:block;margin:0 auto 2px}
.good .gn{font-family:system-ui,sans-serif;font-size:12.5px;font-weight:700;color:#2B3446;line-height:1.15;min-height:29px}
.good .gc{position:absolute;top:4px;right:6px;font-size:18px;color:#fff}
.good.locked{background:#0000000d;border-style:dashed}.good.locked svg:first-of-type{filter:grayscale(1) brightness(1.2);opacity:.45}
.good .lk{position:absolute;left:50%;top:22px;transform:translateX(-50%);width:26px!important;height:26px!important}
.good .era{display:inline-block;margin-top:2px;font-size:12px;padding:0 6px;border-radius:6px;background:#35507A;color:#fff}
/* craft & orders */
.rec,.ord{display:flex;align-items:center;gap:10px;padding:10px;margin-bottom:10px;border-radius:16px;background:#fffb;border:3px solid #9FB3C8;flex-wrap:wrap}
.rec.locked{opacity:.6;border-style:dashed}
.ing{display:flex;align-items:center;gap:4px;flex-wrap:wrap}
.it{position:relative;display:inline-flex;align-items:center}.it svg{width:38px;height:38px}
.it b{position:absolute;right:-4px;bottom:-4px;font-size:14px;font-weight:400;color:#fff;paint-order:stroke fill;-webkit-text-stroke:3px var(--ink)}
.it.miss b{color:#FF8A80}
.arrow{font-size:24px;color:#35507A;margin:0 2px}
.rec .rn,.ord .rn{flex:1;min-width:110px;font-size:17px}.rec .rn small,.ord .rn small{display:block;font-family:system-ui,sans-serif;font-size:13px;color:#4A5670}
.rec .btn,.ord .btn{min-height:44px;font-size:17px;padding:4px 14px}
.rw{display:flex;gap:6px;align-items:center;font-size:16px}.rw svg{width:24px;height:24px}
/* settings */
.set{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 12px;margin-bottom:10px;border-radius:14px;background:#fff9;border:3px solid #9FB3C8;font-size:19px}
.set .lab{display:flex;align-items:center;gap:10px}.set .lab svg{width:36px;height:36px}
.seg{display:flex;gap:6px}.seg .btn{min-height:42px;font-size:16px;padding:4px 12px}
.seg .btn:not(.on){background:linear-gradient(#C3D0E0,#8A9DB5)}
@media (max-width:640px){
  .res{width:132px;height:34px;padding-left:34px}.res .ic{width:46px;height:46px;left:-14px}.res span{font-size:17px}
  .xp{width:96px}.pname{font-size:15px}.lvl{width:52px;height:56px}.lvl b{font-size:20px}
  .side.l{top:84px}.side.r{top:150px}.rb{width:52px}.rb .disc{width:50px;height:50px}.rb .disc svg{width:34px;height:34px}.rb small{font-size:11px}
  .dock{gap:6px;padding:8px 8px;border-radius:20px;bottom:8px}.sq{width:58px;height:60px;border-radius:14px}.sq svg{width:44px;height:44px;top:-12px}
  .sq small{font-size:10.5px;max-width:56px}.sq.hero{width:76px;height:78px;margin-top:-22px}.sq.hero svg{width:60px;height:60px;top:-20px}.sq.hero small{font-size:13px;max-width:none}
.sq.hero small{max-width:none;font-size:13px}.toast{top:30%;font-size:16px;white-space:normal;text-align:center;width:max-content;max-width:88vw}
  .res.gem{padding-right:20px}
  .pipbox{bottom:96px}.pip{width:70px;height:70px}.say{font-size:14px;max-width:190px;margin-bottom:30px}
  .thumb{width:110px;height:110px}.bname{font-size:21px}.packs{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media (max-height:520px){
  .dock{transform:translateX(-50%) scale(.68);transform-origin:50% 100%;bottom:4px}
  .side{transform:scale(.72);transform-origin:top left}.side.r{transform-origin:top right;top:150px}.side.l{top:78px}
  .res-col{transform:scale(.75);transform-origin:top right}.prof{transform:scale(.8);transform-origin:top left}
  .pipbox{display:none}.panel{max-height:94vh;padding-top:50px}
}
</style>
<div class="veil" id="veil"></div>
<div class="panel" id="p-building"><h2 class="t3" id="b-title">Building</h2><button class="x" data-close>%I_CLOSE%</button>
  <div class="binfo"><div class="thumb" id="b-thumb"></div>
    <div><div class="bname" id="b-name"></div><div class="stars" id="b-stars"></div><div class="desc" id="b-desc"></div><div class="prod" id="b-prod"></div></div></div>
  <div class="upinfo" id="b-upinfo"></div>
  <div class="row"><button class="btn blue" data-soon><span class="t3" data-i18n="ui.move">Move</span></button>
    <button class="btn" id="b-up"></button></div>
</div>
<div class="panel" id="p-storage"><h2 class="t3" data-i18n="storage.title">Kingdom Storage</h2><button class="x" data-close>%I_CLOSE%</button>
  <div class="cap"><span data-i18n="storage.space">Space</span><div class="qbar"><i id="capbar"></i></div><b id="captxt"></b></div><div class="supg" id="supg"></div><div id="slist"></div></div>
<div class="panel" id="p-craft"><h2 class="t3" data-i18n="buildings.bakery.name">Bakery</h2><button class="x" data-close>%I_CLOSE%</button><div id="clist"></div></div>
<div class="panel" id="p-orders"><h2 class="t3" data-i18n="orders.title">Royal Orders</h2><button class="x" data-close>%I_CLOSE%</button><div class="desc" style="margin:-4px 0 10px;text-align:center" data-i18n="orders.intro">Deliver goods to the crown for gold and XP.</div><div id="olist"></div></div>
<div class="panel" id="p-gifts"><h2 class="t3" data-i18n="gifts.title">Gifts</h2><button class="x" data-close>%I_CLOSE%</button><div id="glist"></div>
  <div class="row"><button class="btn" id="gall"><span class="t3" data-i18n="gifts.collect_all">Collect all</span></button></div></div>
<div class="panel" id="p-quests"><h2 class="t3" data-i18n="quests.title">Daily quests</h2><button class="x" data-close>%I_CLOSE%</button><div id="qlist"></div></div>
<div class="panel" id="p-shop"><h2 class="t3" data-i18n="shop.title">Stargem Shop</h2><button class="x" data-close>%I_CLOSE%</button><div class="packs" id="packs"></div>
  <div class="sec" data-i18n="shop.vault_parts">Vault parts</div><div class="parts" id="vparts"></div></div>
<div class="panel" id="p-settings"><h2 class="t3" data-i18n="ui.settings">Settings</h2><button class="x" data-close>%I_CLOSE%</button>
  <div class="set"><div class="lab">%I_GLOBE%<span data-i18n="ui.language">Language</span></div><div class="seg" id="langs">
    <button class="btn on" data-lang="en"><span class="t3">EN</span></button><button class="btn" data-lang="de"><span class="t3">DE</span></button><button class="btn" data-lang="es"><span class="t3">ES</span></button></div></div>
  <div class="set"><div class="lab">%I_MOON%<span id="dnlabel" data-i18n="ui.night_mode">Night</span></div><div class="seg">
    <button class="btn on" id="dayb">%I_SUN%</button><button class="btn" id="nightb">%I_MOON%</button></div></div>
  <div class="set"><div class="lab">%I_PEOPLE%<span id="acct"></span></div><div class="seg"><button class="btn blue" id="logout"><span class="t3" data-i18n="auth.logout">Log out</span></button></div></div>
  <div class="set"><div class="lab">%I_SOUND%<span data-i18n="ui.sound">Sound</span></div><div class="seg"><button class="btn on"><span class="t3">ON</span></button><button class="btn"><span class="t3">OFF</span></button></div></div>
</div>

<!-- ======================= LOADING SCREEN ======================= -->
<style>
.splash{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;z-index:60;padding:20px;
  background:radial-gradient(ellipse at 50% 40%,#1F4A96 0%,#0E2158 55%,#050A22 100%);transition:opacity .8s ease,visibility .8s;overflow:hidden}
.splash .aur2{position:absolute;left:-20%;right:-20%;height:38%;top:4%;filter:blur(28px);opacity:.75;
  background:linear-gradient(100deg,transparent 5%,rgba(79,243,255,.55) 25%,rgba(124,255,178,.45) 45%,rgba(157,123,255,.5) 70%,transparent 92%);
  border-radius:50%;transform:skewY(-6deg);animation:aur 9s ease-in-out infinite alternate}
.splash::before{content:"";position:absolute;inset:0;background-image:radial-gradient(2px 2px at 12% 18%,#fff9,transparent),radial-gradient(2px 2px at 82% 12%,#fff8,transparent),
  radial-gradient(1.6px 1.6px at 66% 74%,#fff7,transparent),radial-gradient(2px 2px at 30% 82%,#fff6,transparent),radial-gradient(1.4px 1.4px at 90% 58%,#fff8,transparent),
  radial-gradient(1.6px 1.6px at 8% 60%,#fff7,transparent),radial-gradient(2px 2px at 48% 8%,#fff8,transparent);animation:pulse 3s ease-in-out infinite alternate}
.splash .halo{position:absolute;width:min(90vw,760px);aspect-ratio:1;border-radius:50%;background:radial-gradient(circle,rgba(79,243,255,.25),transparent 62%);animation:pulse 2.6s ease-in-out infinite alternate}
body.loaded .splash{opacity:0;visibility:hidden}
.vane{position:relative;width:84px;height:84px;margin-bottom:-6px;filter:drop-shadow(0 4px 0 #3A1E0A) drop-shadow(0 0 16px rgba(255,201,60,.7));animation:spinY 3s ease-in-out infinite}
@keyframes spinY{50%{transform:scaleX(-1)}}
.logo{position:relative;margin:0;font-family:"Cinzel",Georgia,serif;font-weight:900;font-size:clamp(50px,10vw,118px);letter-spacing:.06em;line-height:1;
  background:linear-gradient(#FFF4B8 10%,#FFC93C 45%,#E08A14 80%);-webkit-background-clip:text;background-clip:text;color:transparent;
  -webkit-text-stroke:2.5px #3B2410;filter:drop-shadow(0 6px 0 #1E1A26) drop-shadow(0 0 22px rgba(79,243,255,.6))}
.logo-rule{position:relative;display:flex;align-items:center;gap:12px;width:min(520px,80vw);margin:6px 0 2px}
.logo-rule i{flex:1;height:3px;border-radius:2px;background:linear-gradient(90deg,transparent,var(--rune))}.logo-rule i:last-child{transform:scaleX(-1)}
.logo-rule svg{width:22px;height:22px}
.sub{position:relative;font-size:clamp(19px,2.8vw,28px)}
.load{position:relative;width:min(440px,78vw);margin-top:44px}
.bar{position:relative;height:30px;border-radius:16px;background:linear-gradient(var(--steel2),var(--steel1));border:3.5px solid var(--ink);
  box-shadow:inset 0 0 0 2.5px var(--bronze),0 0 18px rgba(79,243,255,.35),0 5px 0 rgba(0,0,0,.35);overflow:hidden}
.bar i{position:absolute;left:4px;top:4px;bottom:4px;width:0;border-radius:10px;background:linear-gradient(#DFFFFF,#4FF3FF 55%,#0FA3C4);
  box-shadow:inset 0 2px 0 rgba(255,255,255,.6)}
.bar i::after{content:"";position:absolute;inset:0;border-radius:10px;background:repeating-linear-gradient(-45deg,rgba(255,255,255,.28) 0 10px,transparent 10px 20px);
  background-size:28px 100%;animation:stripes .8s linear infinite}
@keyframes stripes{to{background-position:28px 0}}
.bar b{position:absolute;inset:0;display:grid;place-items:center;font-weight:400;font-size:16px}
.auth{position:relative;display:none;width:min(400px,92vw);margin-top:26px;padding:20px 20px 16px;border-radius:22px;text-align:center;color:var(--ink);
  background:linear-gradient(var(--parch),var(--parch2));border:4px solid var(--ink);box-shadow:inset 0 0 0 4px #9FD9E8,0 10px 0 rgba(0,0,0,.35),0 0 40px rgba(79,243,255,.35);
  animation:authin .45s cubic-bezier(.2,1.4,.4,1)}
@keyframes authin{from{opacity:0;transform:translateY(20px) scale(.92)}}
.splash.auth-on .load{display:none}.splash.auth-on .auth{display:block}
.auth h3{margin:0;font-weight:400;font-size:26px;color:#fff}
.auth p{margin:6px 0 14px;font-family:system-ui,sans-serif;font-size:14.5px;line-height:1.4;color:#2B3446}
.sso{display:flex;align-items:center;gap:12px;width:100%;min-height:50px;margin-bottom:10px;padding:0 16px;border-radius:14px;font-family:system-ui,sans-serif;font-weight:700;font-size:16px;
  border:3px solid var(--ink);box-shadow:0 4px 0 var(--ink);transition:transform .1s}
.sso:active{transform:translateY(3px);box-shadow:0 1px 0 var(--ink)}
.sso svg{width:28px;height:28px;flex:none}.sso span{flex:1;text-align:center;margin-right:28px}
.sso.google{background:#fff;color:#1F1F1F}.sso.facebook{background:#1877F2;color:#fff}.sso.apple{background:#111;color:#fff}
.remember{display:flex;align-items:center;justify-content:center;gap:10px;margin:6px 0 4px;font-family:system-ui,sans-serif;font-weight:700;font-size:15px;cursor:pointer}
.remember input{position:absolute;opacity:0;pointer-events:none}
.remember .box{width:26px;height:26px;border-radius:8px;border:3px solid var(--ink);background:#fff;display:grid;place-items:center;box-shadow:0 2px 0 var(--ink)}
.remember input:checked+.box{background:linear-gradient(var(--green1),var(--green2))}.remember input:checked+.box::after{content:"✔";color:#fff;font-size:15px}
.remember input:focus-visible+.box{outline:3px solid var(--rune)}
.guest{margin-top:6px;font-family:system-ui,sans-serif;font-weight:700;font-size:15px;color:#35507A;text-decoration:underline}
.demo{display:block;margin-top:10px;font-family:system-ui,sans-serif;font-size:12px;color:#4A5670}
.namerow{display:flex;gap:8px}
.namerow input{flex:1;min-width:0;height:54px;padding:0 14px;border-radius:14px;border:3px solid var(--ink);font-family:"Lilita One",system-ui,sans-serif;font-size:24px;color:var(--ink);
  background:#fff;box-shadow:inset 0 3px 0 rgba(0,0,0,.08);outline:none}
.namerow input:focus{box-shadow:0 0 0 3px var(--rune)}
.dice{width:54px;height:54px;border-radius:14px;font-size:26px;background:linear-gradient(#FFE27A,#F29A1E);border:3px solid var(--ink);box-shadow:0 4px 0 var(--ink)}
.dice:active{transform:translateY(3px)}
.err{display:block;min-height:18px;margin:6px 0 6px;font-family:system-ui,sans-serif;font-size:13px;font-weight:700;color:#C9271F}
.btn.big{width:100%;min-height:56px;font-size:22px}
.tip{position:relative;margin-top:14px;text-align:center;font-size:17px;min-height:24px;opacity:.95;transition:opacity .3s}
</style>
<div class="splash" id="splash">
  <div class="aur2"></div><div class="halo"></div>
  <svg viewBox="0 0 64 64" class="vane"><use href="#i-star"/></svg>
  <h1 class="logo">STARVANE</h1>
  <div class="logo-rule"><i></i><svg viewBox="0 0 64 64"><use href="#i-star"/></svg><i></i></div>
  <div class="sub t" data-i18n="game.subtitle">Build Your Sky Kingdom</div>
  <div class="load"><div class="bar"><i id="ldbar"></i><b class="t3" id="ldpct">0%</b></div><div class="tip t3" id="ldtip"></div></div>
  <div class="auth" id="auth">
    <div class="astep" id="a-login">
      <h3 class="t" data-i18n="auth.title">Welcome to Starvane</h3>
      <p data-i18n="auth.sub">Sign in to save your kingdom and play on any device.</p>
      <button class="sso google" data-sso="Google">%I_GLOBE%<span data-i18n="auth.google">Continue with Google</span></button>
      <button class="sso facebook" data-sso="Facebook">%I_PEOPLE%<span data-i18n="auth.facebook">Continue with Facebook</span></button>
      <button class="sso apple" data-sso="Apple">%I_LOCK%<span data-i18n="auth.apple">Continue with Apple</span></button>
      <label class="remember"><input type="checkbox" id="remember" checked><span class="box"></span><span data-i18n="auth.remember">Keep me signed in</span></label>
      <button class="guest" data-sso="guest" data-i18n="auth.guest">Play as guest</button>
      <small class="demo" data-i18n="auth.demo">Preview: sign-in is simulated, nothing is sent anywhere.</small>
    </div>
    <div class="astep" id="a-name" hidden>
      <h3 class="t" data-i18n="auth.name_title">Name your kingdom</h3>
      <p data-i18n="auth.name_sub">Friends, neighbours and your alliance will see this name.</p>
      <div class="namerow"><input id="kname" maxlength="20" autocomplete="off" spellcheck="false"><button class="dice" id="kdice" title="Random">🎲</button></div>
      <small class="err" id="kerr"></small>
      <button class="btn big" id="kgo"><span class="t3" data-i18n="auth.start">Found my kingdom</span></button>
    </div>
  </div>
</div>

<script>
{
const LOCALES = %LOCALES%;
const BUILDINGS = %BLDATA%;
const ICON = n => `<svg viewBox="0 0 64 64"><use href="#i-${n}"/></svg>`;
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
let lang = 'en', L = LOCALES.en;
const S = { gold: 12480, sup: 3850, gem: 25, cap: { gold: 20000, sup: 6000, store: 200 }, xp: 40, lvl: 7, collected: 0, upgraded: 0, delivered: 0, claimed: {},
  builders: 2, parts: { bolt: 2, hinge: 1, vlock: 0 }, storeLvl: 1, era: 1, research: 2, knowledge: 7, kbuy: 0, krefill: 0, store: { flour: 4, vegetables: 2, fruit: 3, bread: 1, veg_pie: 0, apple_pie: 0 }, oven: null };
const GOOD_ICON = { flour: 'sack', vegetables: 'veg', fruit: 'apple', bread: 'bread', veg_pie: 'pie_veg', apple_pie: 'pie_apple', honey_cake: 'cake',
  wool: 'wool', cheese: 'cheese', tools: 'hammer', cloth: 'cloth' };
const RECIPES = [
  { out: 'bread', need: { flour: 2 }, t: 10 },
  { out: 'veg_pie', need: { flour: 1, vegetables: 2 }, t: 15 },
  { out: 'apple_pie', need: { flour: 1, fruit: 2 }, t: 15 },
  { out: 'honey_cake', need: { flour: 2, honey: 1 }, t: 30, era: 2 },
];
const ORDER_POOL = [
  { need: { bread: 3 }, gold: 400, xp: 25 }, { need: { vegetables: 4, fruit: 2 }, gold: 250, xp: 15 },
  { need: { veg_pie: 1 }, gold: 450, xp: 30 }, { need: { flour: 5 }, gold: 200, xp: 12 },
  { need: { apple_pie: 1, bread: 1 }, gold: 520, xp: 35, gem: 1 }, { need: { fruit: 4 }, gold: 180, xp: 10 },
  { need: { bread: 2, vegetables: 2 }, gold: 330, xp: 20 },
];
let orders = ORDER_POOL.slice(0, 3).map(o => ({ ...o }));
const ups = new Map();   // building <g> -> { end, total, to, chip }
const GIFTS = [
  { from: 'Lena', col: '#E8463A', k: 'gold', n: 250 }, { from: 'Marco', col: '#2F63D6', k: 'fruit', n: 3 },
  { from: '@alliance', col: '#7B45E0', k: 'gem', n: 1 }, { from: 'Sofia', col: '#3E9B1F', k: 'flour', n: 4 },
  { from: '@daily', col: '#F29A1E', k: 'supplies', n: 150 }, { from: 'Erik', col: '#0FA3C4', k: 'hinge', n: 1 },
];
/* Vault parts: rare tools for storage upgrades. Earned from gifts, quests and events, or bought with Stargems. */
const PARTS = { bolt: 8, hinge: 12, vlock: 20 };   // Stargem price per part
const PART_KEYS = Object.keys(PARTS);
const storeNeed = lvl => ({ parts: { bolt: 2 + lvl, hinge: 1 + lvl, vlock: lvl }, gold: Math.round(1500 * Math.pow(1.8, lvl - 1) / 10) * 10, cap: Math.round(S.cap.store * 1.3 / 10) * 10 });
const storeUsed = () => Object.values(S.store).reduce((a, b) => a + b, 0);
const get = (o, p) => p.split('.').reduce((a, k) => (a || {})[k], o);
const tr = (k, v = {}) => (get(L, k) || get(LOCALES.en, k) || k).replace(/\{(\w+)\}/g, (_, n) => v[n] ?? '');
const nf = n => new Intl.NumberFormat(lang).format(n);

function render() {
  $('#v-gold').textContent = nf(S.gold); $('#v-sup').textContent = nf(S.sup); $('#v-gem').textContent = nf(S.gem);
  $('#f-gold').style.width = Math.min(100, S.gold / S.cap.gold * 100) * .92 + '%';
  $('#f-sup').style.width = Math.min(100, S.sup / S.cap.sup * 100) * .92 + '%';
  $('#xpbar').style.width = S.xp + '%'; $('#lvl').textContent = S.lvl;
  const free = S.builders - ups.size; $('#bcount').textContent = `${free}/${S.builders}`; $('#builders').classList.toggle('full', free === 0);
  const gl = GIFTS.length; $('#gbadge').textContent = gl; $('#gbadge').style.display = gl ? '' : 'none';
  const open = quests().filter(q => q.p >= q.n && !S.claimed[q.id]).length;
  $('#qbadge').textContent = open || ''; $('#qbadge').style.display = open ? '' : 'none';
}
function setLang(l) {
  lang = l; L = LOCALES[l]; document.documentElement.lang = l;
  $$('[data-i18n]').forEach(el => el.textContent = tr(el.dataset.i18n));
  $$('[data-lang]').forEach(b => b.classList.toggle('on', b.dataset.lang === l));
  render(); if (cur && $('#p-building').classList.contains('on')) openBuilding(cur); renderQuests(); renderShop(); renderStorage(); renderCraft(); renderOrders(); renderGifts();
}
let toastT;
function toast(msg, cls = '') {
  const t = $('#toast'); t.className = 'toast t3 show ' + cls; t.textContent = msg;
  clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('show'), 1700);
}
function say(key) { const s = $('#say'); s.dataset.i18n = key; s.textContent = tr(key); $('#pipbox').classList.remove('hide'); }

/* ---------- day / night ---------- */
function setNight(on) { document.body.classList.toggle('night', on); $('#dayb').classList.toggle('on', !on); $('#nightb').classList.toggle('on', on); }
$('#dayb').onclick = () => setNight(false); $('#nightb').onclick = () => setNight(true);

/* ---------- panels ---------- */
function openPanel(id) { if (id === 'storage') renderStorage(); if (id === 'craft') renderCraft(); if (id === 'orders') renderOrders(); if (id === 'gifts') renderGifts(); if (id === 'quests') renderQuests(); if (id === 'shop') renderShop(); $$('.panel').forEach(p => p.classList.remove('on')); $('#p-' + id).classList.add('on'); $('#veil').classList.add('on'); }
function closePanels() { $$('.panel').forEach(p => p.classList.remove('on')); $('#veil').classList.remove('on'); selectB(null); }
$('#veil').onclick = closePanels; $$('[data-close]').forEach(b => b.onclick = closePanels);
$$('[data-open]').forEach(b => b.onclick = () => openPanel(b.dataset.open));
$$('[data-soon]').forEach(b => b.onclick = () => toast(tr('ui.coming_soon')));
$$('[data-lang]').forEach(b => b.onclick = () => setLang(b.dataset.lang));

/* ---------- collecting ---------- */
const TARGET = r => r === 'gold' ? '#r-gold' : r === 'supplies' ? '#r-sup' : '#storebtn';
const ICONK = r => ({ gold: 'coin', supplies: 'crate', knowledge: 'book' })[r] || GOOD_ICON[r];
function collect(bub) {
  if (bub.classList.contains('pop')) return;
  const res = bub.dataset.res, amt = +bub.dataset.amt, r = bub.getBoundingClientRect();
  bub.classList.add('pop');
  const fl = document.createElement('div'); fl.className = 'float t'; fl.textContent = '+' + nf(amt);
  fl.style.left = r.left + r.width / 2 - 20 + 'px'; fl.style.top = r.top - 10 + 'px'; document.body.appendChild(fl); setTimeout(() => fl.remove(), 1000);
  const tgt = $(TARGET(res)).getBoundingClientRect();
  for (let i = 0; i < 5; i++) {
    const f = document.createElement('div'); f.className = 'fly'; f.innerHTML = ICON(ICONK(res)); document.body.appendChild(f);
    const sx = r.left + r.width / 2 - 21 + (Math.random() - .5) * 40, sy = r.top + r.height / 2 - 21 + (Math.random() - .5) * 30;
    const tx = (res === 'gold' || res === 'supplies') ? tgt.left - 4 : tgt.left + 10, ty = tgt.top + tgt.height / 2 - 21;
    f.animate([{ transform: `translate(${sx}px,${sy}px) scale(.6)` }, { transform: `translate(${(sx + tx) / 2}px,${Math.min(sy, ty) - 80}px) scale(1.1)`, offset: .45 },
      { transform: `translate(${tx}px,${ty}px) scale(.7)` }], { duration: 750 + i * 70, easing: 'cubic-bezier(.4,0,.6,1)' }).onfinish = () => {
      f.remove();
      if (i === 4) {
        if (res === 'gold') S.gold = Math.min(S.cap.gold, S.gold + amt);
        else if (res === 'supplies') S.sup = Math.min(S.cap.sup, S.sup + amt);
        else if (res === 'knowledge') { S.knowledge = Math.min(kcap(), S.knowledge + amt); toast('+' + amt + ' ' + tr('resources.knowledge') + ' → ' + tr('ui.storage'), 'gold'); }
        else { S.store[res] = (S.store[res] || 0) + amt; toast('+' + amt + ' ' + tr('goods.' + res) + ' → ' + tr('ui.storage'), 'gold'); }
        if (bub.dataset.once) bub.remove();
        const box = $(TARGET(res)); box.classList.remove('bump'); void box.offsetWidth; box.classList.add('bump');
        gainXP(5); render();
      }
    };
  }
  S.collected++;
  if (S.collected === 3) say('tutorial.tip_buildings');
  if (!bub.dataset.once) setTimeout(() => { bub.classList.remove('pop'); }, (+bub.dataset.respawn || 20) * 1000 + Math.random() * 8000);  // production ready again
  renderQuests();
}
function fmtT(sec) { sec = Math.max(0, Math.ceil(sec)); const h = Math.floor(sec / 3600), m = Math.floor(sec % 3600 / 60), s = sec % 60;
  return h ? `${h}h ${String(m).padStart(2, '0')}m` : m ? `${m}m ${String(s).padStart(2, '0')}s` : `${s}s`; }
const gemCost = sec => Math.max(1, Math.ceil(2 * Math.pow(sec / 3600, 0.8)));
const RW_ICON = { gold: 'coin', supplies: 'crate', gem: 'gem', xp: 'star', bolt: 'bolt', hinge: 'hinge', vlock: 'vlock' };
const rwIcon = k => RW_ICON[k] || GOOD_ICON[k] || 'book';
const rwChips = list => `<div class="rws">${list.map(r => `<span class="chipr">${ICON(rwIcon(r.k))}${r.k === 'xp' ? '+' + r.n + ' XP' : '+' + nf(r.n)}</span>`).join('')}</div>`;
function grant(r) {
  if (r.k === 'gold') S.gold = Math.min(S.cap.gold, S.gold + r.n); else if (r.k === 'supplies') S.sup = Math.min(S.cap.sup, S.sup + r.n);
  else if (r.k === 'gem') S.gem += r.n; else if (r.k === 'xp') gainXP(r.n); else if (r.k === 'knowledge') S.knowledge = Math.min(kcap(), S.knowledge + r.n);
  else if (PARTS[r.k]) S.parts[r.k] += r.n;
  else S.store[r.k] = (S.store[r.k] || 0) + r.n;
}
function gainXP(n) { S.xp += n; if (S.xp >= 100) { S.xp -= 100; S.lvl++; toast(tr('ui.level_up') + ' ⭐ ' + S.lvl, 'gold'); } }
/* Each level gives +20% production: slightly more every upgrade, never explosive. */
const prodAt = (base, lvl) => Math.max(1, Math.round(base * (1 + 0.2 * (lvl - 1))));
const bubbleOf = g => g.dataset.id && $(`.bubble[data-bid="${g.dataset.id}"]`);
function syncBubble(g) { const b = bubbleOf(g); if (b) b.dataset.amt = prodAt(+b.dataset.base, +g.dataset.lvl); }
$$('.bld').forEach(syncBubble);
/* Knowledge bar: 10 base, +1 per Seer's Spire level above 1, +1 per Stargem expansion (max 5). */
const KN = { refill: 30, refillMax: 2, expand: [40, 80, 120, 160, 200] };
const spireLvl = () => Math.max(...$$('.bld[data-b=scholar_tower]').map(g => +g.dataset.lvl), 1);
const kcap = () => 10 + (spireLvl() - 1) + S.kbuy;
const bindBubble = b => b.addEventListener('click', e => { if (!dragged) { e.stopPropagation(); collect(b); } });
$$('.bubble').forEach(bindBubble);

/* ---------- buildings ---------- */
let cur = null;
function selectB(g) { $$('.bld.sel').forEach(x => x.classList.remove('sel')); if (g) g.classList.add('sel'); cur = g; }
function openBuilding(g) {
  selectB(g);
  if (g.dataset.b === 'bakery') { openPanel('craft'); return; }
  if (g.dataset.b === 'order_board') { openPanel('orders'); return; }
  const key = g.dataset.b, d = BUILDINGS[key], lvl = +g.dataset.lvl;
  $('#b-title').textContent = tr('ui.info'); $('#b-name').textContent = tr('buildings.' + key + '.name');
  $('#b-desc').textContent = tr('buildings.' + key + '.desc');
  const nStars = key === 'town_hall' ? GH_PER_ERA : 5, lit = key === 'town_hall' ? ghStep() : lvl;
  $('#b-stars').innerHTML = Array.from({ length: nStars }, (_, i) => `<svg viewBox="0 0 64 64" class="${i < lit ? '' : 'off'}"><use href="#i-star"/></svg>`).join('');
  const p = $('#b-prod');
  if (key === 'town_hall') d.note = null;
  const bb0 = bubbleOf(g), base = bb0 ? +bb0.dataset.base : d.amt, amt = prodAt(base, lvl), nextAmt = prodAt(base, lvl + 1);
  if (d.res === 'happiness') p.innerHTML = '🙂 ' + tr('ui.happiness_plus', { amount: nf(amt) });
  else if (d.res) p.innerHTML = ICON(ICONK(d.res)) + tr('ui.every', { amount: nf(amt), time: d.cycle }) + (d.note ? ` · ${tr(d.note)}` : '');
  else if (key === 'town_hall') p.innerHTML = ICON('star') + tr('era.label', { n: S.era, name: tr('eras.' + S.era) }) + ` · ${tr('era.gh_step', { a: ghStep(), b: GH_PER_ERA })}`;
  else p.innerHTML = ICON('barn') + tr(d.note || 'ui.info');
  const up = $('#b-up'), info = $('#b-upinfo'), u = ups.get(g);
  if (u) {
    const left = (u.end - Date.now()) / 1000, gems = gemCost(left);
    info.innerHTML = `<span>${ICON('hammer')}${tr('ui.upgrading_to', { n: u.to })}</span><span>⏱ <b id="uleft">${fmtT(left)}</b></span><div class="qbar"><i id="ubar" style="width:${(1 - left / u.total) * 100}%"></i></div>`;
    up.className = 'btn gold'; up.disabled = false;
    up.innerHTML = `<span class="t3">${tr('ui.finish_now')}</span>${ICON('gem')}<span class="t3">${gems}</span>`;
    up.onclick = () => { const c = gemCost((u.end - Date.now()) / 1000); if (S.gem < c) { toast(tr('ui.not_enough_gems'), 'red'); return; } S.gem -= c; u.end = Date.now(); tick(); closePanels(); };
  } else if (key === 'town_hall' && lvl >= ghEraMax()) {
    const nextEra = S.era + 1, done = S.research >= RESEARCH_PER_ERA;
    info.innerHTML = `<span>✔ ${tr('era.gh_max', { n: S.era })}</span><span>${done ? '✔' : '✖'} ${tr('era.research', { a: S.research, b: RESEARCH_PER_ERA })}</span>
      <div class="qbar"><i style="width:${S.research / RESEARCH_PER_ERA * 100}%"></i></div>`;
    up.className = 'btn gold'; up.disabled = !done;
    up.innerHTML = `<span class="t3">${tr('era.enter', { name: tr('eras.' + nextEra) })}</span>`;
    up.onclick = () => toast(tr('era.need_research'), 'red');
  } else if (key !== 'town_hall' && lvl >= bldCap() && lvl < 5) {
    const need = (S.era - 1) * GH_PER_ERA + ghStep() + 1;
    info.innerHTML = `<span>🔒 ${tr('era.needs_gh', { n: need })}</span>`;
    up.className = 'btn'; up.disabled = true;
    up.innerHTML = `${ICON('lock')}<span class="t3">${tr('ui.upgrade')}</span>`;
  } else if (lvl >= 5) {
    info.innerHTML = `<span>${ICON('star')}${tr('ui.max_level')}</span>`;
    up.className = 'btn'; up.disabled = true; up.innerHTML = `<span class="t3">${tr('ui.max_level')}</span>`;
  } else {
    const c = upCost(d, lvl, key);
    info.innerHTML = `<span>${ICON('star')}${tr('ui.next_level', { a: lvl, b: lvl + 1 })}</span><span>⏱ ${fmtT(c.t)}</span>` + (d.res ? `<span>📈 ${d.res === 'happiness' ? '🙂' : ICON(ICONK(d.res))} ${nf(amt)} → <b style="font-weight:400;color:#23A05A">${nf(nextAmt)}</b></span>` : '');
    up.className = 'btn'; up.disabled = false;
    up.innerHTML = `${ICON('coin')}<span class="t3">${nf(c.gold)}</span>` + (c.sup ? `${ICON('crate')}<span class="t3">${nf(c.sup)}</span>` : '') + `<span class="t3">${tr('ui.upgrade')}</span>`;
    up.onclick = () => upgrade(g, c);
  }
  const th = $('#b-thumb'); th.innerHTML = '';
  const bb = g.getBBox(), pad = 12, sv = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  sv.setAttribute('viewBox', `${bb.x - pad} ${bb.y - pad} ${bb.width + pad * 2} ${bb.height + pad * 2}`);
  const cl = g.cloneNode(true); cl.classList.remove('sel'); cl.removeAttribute('class'); cl.style.opacity = ''; sv.appendChild(cl); th.appendChild(sv);
  openPanel('building');
}
/* Clash-of-Clans-style progression: every level costs more and takes longer (demo times are shortened). */
const UP_TIME = [0, 15, 60, 300, 1200];          // seconds for level 1→2, 2→3, 3→4, 4→5 in this demo
function upCost(d, lvl, key) {
  const k = key === 'town_hall' ? 3 : 1;
  const gold = Math.round(d.cost * Math.pow(1.8, lvl - 1) / 10) * 10;
  return { gold, sup: lvl >= 2 ? Math.round(gold * 0.25 / 10) * 10 : 0, t: UP_TIME[lvl] * k };
}
const busyBuilders = () => ups.size;
/* Great Hall drives progression: 3 levels per era. Other buildings are capped by the Great Hall level,
   and the next era opens only when the Great Hall is maxed for this era AND the era research is done. */
const GH_PER_ERA = 3, RESEARCH_PER_ERA = 8;
const ghEl = () => $('.bld[data-b=town_hall]');
const ghLvl = () => +ghEl().dataset.lvl;
const ghEraMax = () => S.era * GH_PER_ERA;
const ghStep = () => ghLvl() - (S.era - 1) * GH_PER_ERA;          // 1..3 inside the era
const bldCap = () => [2, 4, 5][Math.max(1, Math.min(3, ghStep())) - 1];
function upgrade(g, c) {
  if (busyBuilders() >= S.builders) { toast(tr('ui.no_builder'), 'red'); return; }
  if (S.gold < c.gold) { toast(tr('ui.not_enough_gold'), 'red'); return; }
  if (S.sup < c.sup) { toast(tr('ui.not_enough_supplies'), 'red'); return; }
  S.gold -= c.gold; S.sup -= c.sup; closePanels(); toast(tr('ui.upgrade_started') + ' ⏱ ' + fmtT(c.t), 'gold');
  const bb = g.getBBox(), NS = 'http://www.w3.org/2000/svg';
  const chip = document.createElementNS(NS, 'g'); chip.setAttribute('class', 'chip');
  chip.setAttribute('transform', `translate(${bb.x + bb.width / 2},${bb.y - 18})`);
  chip.innerHTML = `<rect x="-56" y="-20" width="112" height="38" rx="12" fill="#1E1A26" stroke="#F6C64A" stroke-width="3"/><use href="#i-hammer" x="-52" y="-17" width="26" height="26"/><rect x="-26" y="7" width="74" height="5" rx="2" fill="#5A3A22"/><rect class="pb" x="-26" y="7" width="0" height="5" rx="2" fill="#8BE04E"/><text x="11" y="2" text-anchor="middle" font-size="17" fill="#fff" font-family="Lilita One"></text>`;
  $('#chips').appendChild(chip); g.style.opacity = .78;
  ups.set(g, { end: Date.now() + c.t * 1000, total: c.t, to: +g.dataset.lvl + 1, chip });
  render(); tick();
}
function tick() {
  for (const [g, u] of ups) {
    const left = (u.end - Date.now()) / 1000;
    if (left <= 0) {
      u.chip.remove(); ups.delete(g); g.style.opacity = ''; g.dataset.lvl = u.to; syncBubble(g);
      toast(tr('ui.level_up') + ' ★' + u.to, 'gold'); S.upgraded++; gainXP(10 + u.to * 5); render(); renderQuests();
      if (cur === g && $('#p-building').classList.contains('on')) openBuilding(g);
      continue;
    }
    u.chip.querySelector('text').textContent = fmtT(left);
    u.chip.querySelector('.pb').setAttribute('width', (1 - left / u.total) * 74);
    if (cur === g && $('#p-building').classList.contains('on')) {
      const l = $('#uleft'), b = $('#ubar'); if (l) l.textContent = fmtT(left); if (b) b.style.width = (1 - left / u.total) * 100 + '%';
      const gb = $('#b-up span:last-child'); if (gb) gb.textContent = gemCost(left);
    }
  }
}
setInterval(tick, 1000);
$('#builders').onclick = () => toast(`${tr('ui.builders')}: ${S.builders - busyBuilders()}/${S.builders}`);
$$('.bld').forEach(g => g.addEventListener('click', e => { if (!dragged) { e.stopPropagation(); openBuilding(g); $('#pipbox').classList.add('hide'); } }));

/* ---------- quests ---------- */
const quests = () => [
  { id: 'c', icon: 'coin', t: tr('quests.q_collect', { n: 5 }), p: Math.min(S.collected, 5), n: 5, rw: [{ k: 'gold', n: 300 }, { k: 'xp', n: 10 }] },
  { id: 'u', icon: 'hammer', t: tr('quests.q_upgrade'), p: Math.min(S.upgraded, 1), n: 1, rw: [{ k: 'gold', n: 400 }, { k: 'xp', n: 15 }] },
  { id: 'd', icon: 'board', t: tr('quests.q_deliver'), p: Math.min(S.delivered, 1), n: 1, rw: [{ k: 'supplies', n: 200 }, { k: 'gem', n: 1 }] },
  { id: 'b', icon: 'people', t: tr('quests.q_boost', { n: 3 }), p: 0, n: 3, rw: [{ k: 'bolt', n: 1 }, { k: 'xp', n: 20 }] },
];
function renderQuests() {
  $('#qlist').innerHTML = quests().map(q => `<div class="q">${ICON(q.icon)}<div class="qt">${q.t}<div class="qbar"><i style="width:${q.p / q.n * 100}%"></i></div>${rwChips(q.rw)}</div>
    ${S.claimed[q.id] ? `<span class="done">✔ ${tr('quests.collected')}</span>` : q.p >= q.n ? `<button class="btn" data-claim="${q.id}"><span class="t3">${tr('ui.collect')}</span></button>` : `<b>${q.p}/${q.n}</b>`}</div>`).join('');
  $$('[data-claim]').forEach(b => b.onclick = () => {
    const q = quests().find(x => x.id === b.dataset.claim); S.claimed[q.id] = 1; q.rw.forEach(grant);
    toast(q.rw.map(r => r.k === 'xp' ? `+${r.n} XP` : `+${nf(r.n)} ${r.k === 'gem' ? '💎' : tr('resources.' + (r.k === 'gold' ? 'gold' : 'supplies'))}`).join('  '), 'gold');
    render(); renderQuests();
  });
  render();
}
/* ---------- gifts ---------- */
function giftName(g) { return g.from === '@alliance' ? tr('gifts.alliance') : g.from === '@daily' ? tr('gifts.daily') : g.from; }
function giftLabel(g) { return g.k === 'gold' ? tr('resources.gold') : g.k === 'supplies' ? tr('resources.supplies') : g.k === 'gem' ? tr('resources.stargems') : PARTS[g.k] ? tr('vault.' + g.k) : tr('goods.' + g.k); }
function renderGifts() {
  $('#glist').innerHTML = GIFTS.length ? GIFTS.map((g, i) => `<div class="gift" data-gi="${i}"><div class="ava t3" style="background:${g.col}">${g.from[0] === '@' ? (g.from === '@daily' ? '★' : '⚑') : g.from[0]}</div>
    <div class="gt">${tr('gifts.from', { name: giftName(g) })}<small>${giftLabel(g)}</small>${rwChips([{ k: g.k, n: g.n }])}</div>
    <button class="btn" data-gift="${i}"><span class="t3">${tr('ui.collect')}</span></button></div>`).join('') : `<div class="empty">${tr('gifts.empty')}</div>`;
  $('#gall').style.display = GIFTS.length > 1 ? '' : 'none';
  $$('[data-gift]').forEach(b => b.onclick = () => takeGift(+b.dataset.gift));
}
function takeGift(i) {
  const g = GIFTS[i]; if (!g) return; grant({ k: g.k, n: g.n }); GIFTS.splice(i, 1);
  toast(`+${nf(g.n)} ${giftLabel(g)}`, 'gold'); gainXP(2); render(); renderGifts();
}
$('#gall').onclick = () => { const all = GIFTS.splice(0); all.forEach(g => grant({ k: g.k, n: g.n })); toast(tr('gifts.all_collected', { n: all.length }), 'gold'); render(); renderGifts(); };

/* ---------- storage, crafting, orders ---------- */
const itemHTML = (g, n, have) => `<span class="it ${have !== undefined && have < n ? 'miss' : ''}">${ICON(GOOD_ICON[g] || 'lock')}<b>${have !== undefined ? nf(have) + '/' : '×'}${nf(n)}</b></span>`;
function renderStorage() {
  const used = storeUsed();
  $('#capbar').style.width = Math.min(100, used / S.cap.store * 100) + '%'; $('#captxt').textContent = `${nf(used)} / ${nf(S.cap.store)}`;
  const card = (g, n) => `<div class="good">${ICON(GOOD_ICON[g])}<span class="gc t3">${nf(n)}</span><div class="gn">${tr('goods.' + g)}</div></div>`;
  const locked = (g, era) => `<div class="good locked">${ICON(GOOD_ICON[g])}${ICON('lock').replace('<svg', '<svg class="lk"')}<div class="gn">${tr('goods.' + g)}</div><span class="era t3">${tr('ui.locked_era', { n: era })}</span></div>`;
  const nd = storeNeed(S.storeLvl), ready = PART_KEYS.every(k => S.parts[k] >= nd.parts[k]);
  $('#supg').innerHTML = `<div class="uph"><span>${ICON('barn')}<b>${tr('storage.upgrade')}</b></span><small>${tr('storage.next', { a: nf(S.cap.store), b: nf(nd.cap) })}</small></div>
    <div class="parts">${PART_KEYS.map(k => { const have = S.parts[k], need = nd.parts[k], miss = have < need;
      return `<div class="part ${miss ? 'miss' : 'ok'}">${ICON(k)}<div class="pc t3">${have}/${need}</div><div class="gn">${tr('vault.' + k)}</div>
        ${miss ? `<button class="btn gold mini" data-part="${k}">${ICON('gem')}<span class="t3">${PARTS[k]}</span></button>` : '<div class="okm">✔</div>'}</div>`; }).join('')}</div>
    <div class="row" style="margin-top:10px"><button class="btn" id="sup-go" ${ready ? '' : 'disabled'}>${ICON('coin')}<span class="t3">${nf(nd.gold)}</span><span class="t3">${tr('storage.upgrade')}</span></button></div>`;
  $$('[data-part]').forEach(b => b.onclick = () => buyPart(b.dataset.part, () => renderStorage()));
  $('#sup-go').onclick = () => {
    if (!PART_KEYS.every(k => S.parts[k] >= nd.parts[k])) { toast(tr('storage.missing'), 'red'); return; }
    if (S.gold < nd.gold) { toast(tr('ui.not_enough_gold'), 'red'); return; }
    PART_KEYS.forEach(k => S.parts[k] -= nd.parts[k]); S.gold -= nd.gold; S.cap.store = nd.cap; S.storeLvl++; gainXP(25);
    toast(tr('storage.upgraded', { n: nf(nd.cap) }), 'gold'); render(); renderStorage();
  };
  setTimeout(() => {
    const f = $('#k-fill'), x = $('#k-exp');
    if (f) f.onclick = () => { if (S.gem < KN.refill) { toast(tr('ui.not_enough_gems'), 'red'); return; }
      S.gem -= KN.refill; S.krefill++; S.knowledge = kcap(); toast(tr('knowledge.refilled'), 'gold'); render(); renderStorage(); };
    if (x) x.onclick = () => { const c = KN.expand[S.kbuy]; if (S.gem < c) { toast(tr('ui.not_enough_gems'), 'red'); return; }
      S.gem -= c; S.kbuy++; toast(tr('knowledge.expanded', { n: kcap() }), 'gold'); render(); renderStorage(); };
  });
  $('#slist').innerHTML =
    `<div class="sec">${tr('storage.harvest')}</div><div class="goods">${['flour', 'vegetables', 'fruit'].map(g => card(g, S.store[g] || 0)).join('')}</div>` +
    `<div class="sec">${tr('storage.crafted')}</div><div class="goods">${['bread', 'veg_pie', 'apple_pie'].map(g => card(g, S.store[g] || 0)).join('')}</div>` +
    `<div class="sec">${tr('resources.knowledge')}</div><div class="kn">${ICON('book')}<div class="kt"><div class="cap" style="margin:0"><div class="qbar"><i style="width:${S.knowledge / kcap() * 100}%"></i></div><b>${S.knowledge} / ${kcap()}</b></div>
      <small>${tr('knowledge.hint')}</small>
      <div class="row" style="justify-content:flex-start;margin-top:8px">
        <button class="btn gold mini" id="k-fill" ${S.knowledge >= kcap() || S.krefill >= KN.refillMax ? 'disabled' : ''}><span class="t3">${tr('knowledge.refill')}</span>${ICON('gem')}<span class="t3">${KN.refill}</span></button>
        ${S.kbuy < KN.expand.length ? `<button class="btn blue mini" id="k-exp"><span class="t3">${tr('knowledge.expand')}</span>${ICON('gem')}<span class="t3">${KN.expand[S.kbuy]}</span></button>` : `<span class="t3">${tr('knowledge.maxed')}</span>`}
      </div></div></div>` +
    `<div class="sec">${tr('storage.later')}</div><div class="goods">${locked('honey_cake', 2)}${locked('wool', 2)}${locked('cheese', 2)}${locked('tools', 3)}${locked('cloth', 3)}</div>`;
}
function renderCraft() {
  const busy = S.oven;
  $('#clist').innerHTML = RECIPES.map((r, i) => {
    if (r.era) return `<div class="rec locked"><div class="ing">${itemHTML('flour', 2)}${ICON('lock').replace('<svg', '<svg style="width:34px;height:34px"')}</div><span class="arrow">➜</span>${itemHTML(r.out, 1)}
      <div class="rn">${tr('goods.' + r.out)}<small>${tr('ui.locked_era', { n: r.era })}</small></div></div>`;
    const ok = Object.entries(r.need).every(([g, n]) => (S.store[g] || 0) >= n);
    return `<div class="rec"><div class="ing">${Object.entries(r.need).map(([g, n]) => itemHTML(g, n, S.store[g] || 0)).join('')}</div><span class="arrow">➜</span>${itemHTML(r.out, 1)}
      <div class="rn">${tr('goods.' + r.out)}<small>⏱ ${r.t}s · +10 XP</small></div>
      <button class="btn" data-bake="${i}" ${ok && !busy ? '' : 'disabled'}><span class="t3">${busy && busy.i === i ? tr('craft.baking') : tr('craft.bake')}</span></button></div>`;
  }).join('');
  $$('[data-bake]').forEach(b => b.onclick = () => bake(+b.dataset.bake));
}
function bake(i) {
  const r = RECIPES[i]; if (S.oven) return;
  for (const [g, n] of Object.entries(r.need)) S.store[g] -= n;
  S.oven = { i }; closePanels(); toast(tr('craft.started', { item: tr('goods.' + r.out) }), 'gold');
  const g = $('.bld[data-b=bakery]'), bb = g.getBBox(), NS = 'http://www.w3.org/2000/svg';
  const c = document.createElementNS(NS, 'g'); c.setAttribute('class', 'chip'); c.setAttribute('transform', `translate(${bb.x + bb.width / 2},${bb.y - 10})`);
  c.innerHTML = `<rect x="-48" y="-18" width="96" height="34" rx="12" fill="#1E1A26" stroke="#F6C64A" stroke-width="3"/><rect x="-40" y="6" width="80" height="5" rx="2" fill="#5A3A22"/><rect class="pb" x="-40" y="6" width="0" height="5" rx="2" fill="#FFC93C"/><text y="3" text-anchor="middle" font-size="18" fill="#fff" font-family="Lilita One">0:${String(r.t).padStart(2, '0')}</text>`;
  $('#chips').appendChild(c);
  let t = r.t; const iv = setInterval(() => {
    t--; c.querySelector('text').textContent = '0:' + String(t).padStart(2, '0'); c.querySelector('.pb').setAttribute('width', (r.t - t) / r.t * 80);
    if (t <= 0) {
      clearInterval(iv); c.remove(); S.oven = null;
      const b = document.createElementNS(NS, 'g'); b.setAttribute('class', 'bubble'); b.dataset.res = r.out; b.dataset.amt = 1; b.dataset.once = 1;
      b.setAttribute('transform', `translate(${bb.x + bb.width / 2},${bb.y + 6})`);
      b.innerHTML = `<g class="b-in"><path d="M0,10 L-7,-2 H7 Z" fill="#FFF" stroke="#1E1A26" stroke-width="3" stroke-linejoin="round"/><circle cy="-24" r="25" fill="#FFF8D0" stroke="#1E1A26" stroke-width="3.4"/><circle cy="-24" r="19" fill="#FFE98A"/><use href="#i-${GOOD_ICON[r.out]}" x="-17" y="-41" width="34" height="34"/></g>`;
      $('#bubbles').appendChild(b); bindBubble(b); gainXP(10); render(); renderCraft();
    }
  }, 1000);
}
function renderOrders() {
  $('#olist').innerHTML = orders.map((o, i) => {
    const ok = Object.entries(o.need).every(([g, n]) => (S.store[g] || 0) >= n);
    return `<div class="ord"><div class="ing">${Object.entries(o.need).map(([g, n]) => itemHTML(g, n, S.store[g] || 0)).join('')}</div><span class="arrow">➜</span>
      <div class="rn"><div class="rw">${ICON('coin')}${nf(o.gold)} ${o.gem ? ICON('gem') + o.gem : ''}</div><small>+${o.xp} XP</small></div>
      <button class="btn gold" data-deliver="${i}" ${ok ? '' : 'disabled'}><span class="t3">${tr('orders.deliver')}</span></button></div>`;
  }).join('');
  $$('[data-deliver]').forEach(b => b.onclick = () => deliver(+b.dataset.deliver));
}
function deliver(i) {
  const o = orders[i];
  for (const [g, n] of Object.entries(o.need)) S.store[g] -= n;
  S.gold = Math.min(S.cap.gold, S.gold + o.gold); S.gem += o.gem || 0; gainXP(o.xp); S.delivered++;
  toast(tr('orders.done', { gold: nf(o.gold) }), 'gold');
  const have = orders.map(x => JSON.stringify(x.need)); const pool = ORDER_POOL.filter(p => !have.includes(JSON.stringify(p.need))); orders[i] = { ...pool[Math.floor(Math.random() * pool.length)] };
  render(); renderOrders(); renderQuests();
}

/* ---------- shop ---------- */
const PACKS = [['handful', 100, '1,99'], ['pouch', 275, '4,99'], ['chest', 600, '9,99'], ['vault', 1300, '19,99'], ['hoard', 3500, '49,99'], ['treasury', 7500, '99,99']];
function buyPart(k, after) {
  if (S.gem < PARTS[k]) { toast(tr('ui.not_enough_gems'), 'red'); return; }
  S.gem -= PARTS[k]; S.parts[k]++; toast(`+1 ${tr('vault.' + k)}`, 'gold'); render(); after && after();
}
function renderShop() {
  $('#vparts').innerHTML = PART_KEYS.map(k => `<div class="part">${ICON(k)}<div class="pc t3">${S.parts[k]}</div><div class="gn">${tr('vault.' + k)}</div>
    <button class="btn gold mini" data-sbuy="${k}">${ICON('gem')}<span class="t3">${PARTS[k]}</span></button></div>`).join('');
  $$('[data-sbuy]').forEach(b => b.onclick = () => buyPart(b.dataset.sbuy, renderShop));
  $('#packs').innerHTML = PACKS.map(([k, n, p], i) => `<div class="pack ${i > 3 ? 'big' : ''}">${i === 2 ? `<span class="tag t3">${tr('shop.best_value')}</span>` : ''}
    <div class="pn">${tr('shop.packs.' + k)}</div>${ICON('gem')}<div class="pa t3">${nf(n)}</div>
    <button class="btn" data-buy><span class="t3">${lang === 'en' ? '€' + p.replace(',', '.') : p + ' €'}</span></button></div>`).join('');
  $$('[data-buy]').forEach(b => b.onclick = () => toast(tr('shop.payments_soon')));
}

/* ---------- pan & zoom ---------- */
const W = $('#world'); let vb = { x: -960, y: -640, w: 1920, h: 1280 }; const base = { ...vb };
const applyVB = () => W.setAttribute('viewBox', `${vb.x} ${vb.y} ${vb.w} ${vb.h}`);
const box = () => W.getBoundingClientRect();
const scale = () => { const r = box(); return Math.max(r.width / vb.w, r.height / vb.h); };
const pts = new Map(); let dragged = false, start = null, pinch = null;
W.addEventListener('pointerdown', e => { pts.set(e.pointerId, { x: e.clientX, y: e.clientY }); dragged = false; start = { x: e.clientX, y: e.clientY, vb: { ...vb } };
  if (pts.size === 2) { const [a, b] = [...pts.values()]; pinch = { d: Math.hypot(a.x - b.x, a.y - b.y), vb: { ...vb } }; } });
W.addEventListener('pointermove', e => {
  if (!pts.has(e.pointerId)) return; pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
  if (pts.size === 2 && pinch) { const [a, b] = [...pts.values()]; zoomTo(pinch.vb, pinch.d / Math.hypot(a.x - b.x, a.y - b.y)); dragged = true; return; }
  const dx = e.clientX - start.x, dy = e.clientY - start.y;
  if (Math.hypot(dx, dy) > 6) { dragged = true; W.classList.add('drag'); }
  if (dragged) { const s = scale(); vb.x = clampX(start.vb.x - dx / s); vb.y = clampY(start.vb.y - dy / s); applyVB(); }
});
const end = e => { pts.delete(e.pointerId); if (pts.size < 2) pinch = null; W.classList.remove('drag'); setTimeout(() => dragged = false, 0); };
W.addEventListener('pointerup', end); W.addEventListener('pointercancel', end);
W.addEventListener('wheel', e => { e.preventDefault(); zoomTo({ ...vb }, e.deltaY > 0 ? 1.1 : 0.9); }, { passive: false });
function zoomTo(from, f) {
  const nw = Math.min(base.w * 2, Math.max(base.w * 0.45, from.w * f)), nh = nw * base.h / base.w;
  const cx = from.x + from.w / 2, cy = from.y + from.h / 2;
  vb = { x: clampX(cx - nw / 2, nw), y: clampY(cy - nh / 2, nh), w: nw, h: nh }; applyVB();
}
function clampX(x, w = vb.w) { return w >= 2600 ? -w / 2 : Math.max(-1300, Math.min(1300 - w, x)); }
function clampY(y, h = vb.h) { return h >= 1800 ? -h / 2 + 60 : Math.max(-900, Math.min(900 - h, y)); }
function fit() { const r = box(), asp = r.width / r.height; vb = { ...base }; applyVB(); if (asp < 1) zoomTo({ ...base, y: base.y + 120 }, Math.min(2, 860 / (base.h * asp))); }
let lastAsp = box().width / box().height;
addEventListener('resize', () => { const a = box().width / box().height; if ((a < 1) !== (lastAsp < 1)) fit(); lastAsp = a; });

/* ---------- loading → world ---------- */
const h = new Date().getHours(); setNight(h >= 20 || h < 6);
const pref = (navigator.language || 'en').slice(0, 2); setLang(LOCALES[pref] ? pref : 'en');
fit(); const target = { ...vb };
vb = { x: target.x - target.w * .25, y: target.y - target.h * .35, w: target.w * 1.5, h: target.h * 1.5 }; applyVB();
const tips = ['loading.t1', 'loading.t2', 'loading.t3', 'loading.t4'];
let pct = 0, ti = 0; const tipEl = $('#ldtip'); tipEl.textContent = tr(tips[0]);
const tipIv = setInterval(() => { ti = (ti + 1) % tips.length; tipEl.style.opacity = 0; setTimeout(() => { tipEl.textContent = tr(tips[ti]); tipEl.style.opacity = .95; }, 300); }, 900);
const fontsReady = (document.fonts && document.fonts.ready) ? document.fonts.ready : Promise.resolve();
let ready = false; fontsReady.then(() => ready = true); setTimeout(() => ready = true, 2500);
const t0 = performance.now();
(function step(now) {
  const want = Math.min(100, (now - t0) / 2600 * 100);
  pct += ((ready ? want : Math.min(want, 85)) - pct) * .12;
  $('#ldbar').style.width = `calc(${pct}% - ${pct * .08}px)`; $('#ldpct').textContent = Math.round(pct) + '%';
  if (pct < 99.4) return requestAnimationFrame(step);
  $('#ldpct').textContent = '100%'; clearInterval(tipIv);
  setTimeout(startAuth, 250);
})(t0);

/* ---------- sign-in & kingdom name (simulated in the preview; the real game uses Google / Facebook / Apple OAuth) ---------- */
const store = { get() { try { return JSON.parse(localStorage.getItem('starvane.profile') || 'null'); } catch (e) { return null; } },
  set(v) { try { localStorage.setItem('starvane.profile', JSON.stringify(v)); } catch (e) {} },
  clear() { try { localStorage.removeItem('starvane.profile'); } catch (e) {} } };
let profile = null;
const NAME_A = ['Frost', 'Storm', 'Rune', 'Star', 'Iron', 'Sky', 'Raven', 'Ember', 'Aether', 'Wolf', 'Thunder', 'Silver'];
const NAME_B = ['hold', 'heim', 'vik', 'gard', 'fjord', 'haven', 'spire', 'crest', 'reach', 'mark'];
const randomName = () => NAME_A[Math.random() * NAME_A.length | 0] + NAME_B[Math.random() * NAME_B.length | 0];
const validName = n => /^[\p{L}\p{N}][\p{L}\p{N} '\-]{1,18}[\p{L}\p{N}]$/u.test(n);
function applyProfile() {
  $('#pname').textContent = profile.name;
  $('#acct').textContent = profile.provider === 'guest' ? tr('auth.guest_note') : tr('auth.signed_in', { p: profile.provider });
}
function enterWorld() {
  applyProfile(); $('#splash').classList.remove('auth-on');
  document.body.classList.add('loaded'); flyIn();
}
function startAuth() {
  const saved = store.get();
  if (saved && saved.name) { profile = saved; $('#ldtip').textContent = tr('auth.welcome_back', { name: saved.name }); $('#ldtip').style.opacity = 1; setTimeout(enterWorld, 700); return; }
  $('#splash').classList.add('auth-on');
}
$$('[data-sso]').forEach(b => b.onclick = () => {
  profile = { provider: b.dataset.sso, remember: $('#remember').checked };
  $('#a-login').hidden = true; $('#a-name').hidden = false;
  const k = $('#kname'); k.value = randomName(); k.focus(); k.select();
});
$('#kdice').onclick = () => { $('#kname').value = randomName(); $('#kerr').textContent = ''; };
$('#kname').addEventListener('keydown', e => { if (e.key === 'Enter') $('#kgo').click(); });
$('#kgo').onclick = () => {
  const n = $('#kname').value.trim().replace(/\s+/g, ' ');
  if (!validName(n)) { $('#kerr').textContent = tr('auth.bad_name'); return; }
  profile.name = n;
  if (profile.remember) store.set(profile); else store.clear();
  enterWorld(); setTimeout(() => toast(tr('auth.founded', { name: n }), 'gold'), 1700);
};
$('#logout').onclick = () => { store.clear(); location.reload(); };
function flyIn() {
  const from = { ...vb }, start = performance.now(), dur = 1600, ease = t => 1 - Math.pow(1 - t, 3);
  (function f(now) {
    const k = ease(Math.min(1, (now - start) / dur));
    vb = { x: from.x + (target.x - from.x) * k, y: from.y + (target.y - from.y) * k, w: from.w + (target.w - from.w) * k, h: from.h + (target.h - from.h) * k };
    applyVB(); if (k < 1) requestAnimationFrame(f); else setTimeout(() => say('tutorial.collect_hint'), 200);
  })(start);
}
let ev = 2 * 86400 + 14 * 3600; setInterval(() => { ev -= 60; $('#evtimer').textContent = `${Math.floor(ev / 86400)}d ${Math.floor(ev % 86400 / 3600)}h`; }, 60000);
}
</script>
</body>
</html>
"""
