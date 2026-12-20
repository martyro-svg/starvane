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
        _sym("expand", f'<rect x="6" y="9" width="52" height="52" rx="13" fill="#14111A"/><rect x="6" y="6" width="52" height="52" rx="13" fill="#2E3552" {k}/><path d="M12,14 H52" stroke="#fff" stroke-opacity=".18" stroke-width="3" stroke-linecap="round"/><path d="M17,28 V17 H28 M36,17 H47 V28 M47,36 V47 H36 M28,47 H17 V36" fill="none" stroke="#FFD84A" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'),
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
        _sym("honey", f'<path d="M18,22 H46 V50 Q46,56 40,56 H24 Q18,56 18,50 Z" fill="url(#gGold)" {k}/><rect x="16" y="12" width="32" height="10" rx="3" fill="#4FF3FF" {k}/>'
                      f'<path d="M22,30 Q26,38 30,30 Q34,40 38,30 Q41,36 42,30" fill="none" stroke="#C9780F" stroke-width="2.6"/><circle cx="32" cy="44" r="4" fill="#BFFBFF" opacity=".8"/>'),
        _sym("yarn", f'<circle cx="30" cy="34" r="20" fill="#4FF3FF" {k}/><path d="M14,26 Q30,40 46,22 M12,38 Q30,50 48,32 M20,50 Q30,30 36,14" fill="none" stroke="#0FA3C4" stroke-width="2.6"/>'
                     f'<path d="M48,40 Q58,46 54,56" fill="none" stroke="#9D7BFF" stroke-width="3.4" stroke-linecap="round"/>'),
        _sym("loaf", f'<path d="M6,40 Q6,20 32,20 Q58,20 58,40 Q58,50 32,50 Q6,50 6,40 Z" fill="url(#gWood)" {k}/>'
                     f'<path d="M14,26 Q20,34 26,26 Q32,36 38,26 Q44,34 50,26 Q52,30 52,32 Q32,30 12,32 Z" fill="url(#gGold)" stroke="{INK}" stroke-width="2"/><circle cx="32" cy="14" r="3.4" fill="#4FF3FF" {k}/>'),
        _sym("feast", f'<path d="M8,30 H56 L50,56 H14 Z" fill="url(#gWood)" {k}/><path d="M12,30 Q32,2 52,30" fill="none" stroke="{INK}" stroke-width="5"/><path d="M12,30 Q32,2 52,30" fill="none" stroke="#D9A066" stroke-width="2.6"/>'
                      f'<circle cx="22" cy="28" r="7" fill="#E8463A" {k}/><path d="M28,30 Q28,18 40,18 Q50,18 50,30 Z" fill="#E8A93A" {k}/><circle cx="34" cy="30" r="5" fill="#4FF3FF" {k}/>'
                      f'<path d="M14,40 H50 M16,48 H48" stroke="#7A4A22" stroke-width="2"/>'),
        _sym("flask", f'<path d="M24,8 H40 M27,8 V24 L12,50 Q10,56 16,56 H48 Q54,56 52,50 L37,24 V8" fill="#E8F6FF" {k}/><path d="M17,44 H47 L51,52 Q52,54 48,54 H16 Q12,54 13,52 Z" fill="#4FF3FF"/>'
                      f'<circle cx="28" cy="40" r="3" fill="#9D7BFF"/><circle cx="36" cy="34" r="2" fill="#9D7BFF"/>'),
        _sym("shroom", f'<path d="M26,56 Q22,40 26,30 H38 Q42,40 38,56 Z" fill="#EFE6D2" {k}/><path d="M6,32 Q32,-6 58,32 Q32,40 6,32 Z" fill="#4FF3FF" {k}/>'
                       f'<circle cx="22" cy="22" r="4" fill="#fff"/><circle cx="38" cy="16" r="3" fill="#fff"/><circle cx="46" cy="26" r="2.6" fill="#fff"/>'),
        _sym("stew", f'<path d="M6,30 H58 Q56,54 32,56 Q8,54 6,30 Z" fill="url(#gWood)" {k}/><ellipse cx="32" cy="30" rx="26" ry="7" fill="#C9782F" {k}/>'
                     f'<circle cx="22" cy="29" r="4" fill="#4FF3FF"/><circle cx="36" cy="31" r="3.4" fill="#9D7BFF"/><circle cx="44" cy="28" r="2.6" fill="#7BC74D"/><path d="M24,18 q-3,-6 0,-12 M36,18 q-3,-6 0,-12" stroke="#BFD0E8" stroke-width="2.4" fill="none"/>'),
        _sym("brew", f'<path d="M24,6 H40 V18 Q50,24 50,36 V52 Q50,58 44,58 H20 Q14,58 14,52 V36 Q14,24 24,18 Z" fill="#6FD38A" {k}/><rect x="22" y="2" width="20" height="8" rx="3" fill="#8A5A3A" {k}/>'
                     f'<rect x="18" y="34" width="28" height="14" rx="3" fill="#FFF4D6" stroke="{INK}" stroke-width="2"/><path d="M24,41 h16" stroke="#4FF3FF" stroke-width="3"/>'),
        _sym("cloak", f'<path d="M22,8 H42 L52,56 Q32,62 12,56 Z" fill="#5C8CFF" {k}/><path d="M22,8 Q32,18 42,8" fill="none" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M32,16 V56" stroke="#4FF3FF" stroke-width="2.4"/><path d="M26,30 l6,-6 6,6 -6,6 Z" fill="#4FF3FF" stroke="{INK}" stroke-width="1.6"/><circle cx="32" cy="12" r="4" fill="url(#gGold)" stroke="{INK}" stroke-width="1.6"/>'),
        _sym("chest", f'<rect x="6" y="26" width="52" height="30" rx="4" fill="url(#gWood)" {k}/><path d="M6,28 Q6,10 32,10 Q58,10 58,28 Z" fill="#B5762F" {k}/>'
                      f'<path d="M6,28 H58 M18,12 V56 M46,12 V56" stroke="url(#gGold)" stroke-width="4"/><rect x="27" y="30" width="10" height="12" rx="2" fill="#4FF3FF" {k}/><path d="M12,8 l3,-6 3,6 M48,6 l3,-5 3,5" stroke="#FFE15A" stroke-width="2" fill="none"/>'),
        _sym("ore", f'<path d="M6,50 Q4,30 20,22 Q34,12 50,24 Q60,34 56,50 Z" fill="#9A958A" {k}/><path d="M14,40 Q24,30 36,34" stroke="#C4BFB2" stroke-width="3" fill="none"/>'
                    f'<path d="M24,30 L30,10 L36,30 Z" fill="#4FF3FF" {k}/><path d="M38,34 L44,20 L48,36 Z" fill="#9D7BFF" {k}/>'),
        _sym("ingot", f'<path d="M4,46 L14,30 H50 L60,46 Z" fill="#9FE8F0" {k}/><path d="M14,30 L18,22 H46 L50,30" fill="#D8FBFF" {k}/><path d="M20,38 h24" stroke="#4FF3FF" stroke-width="3"/><path d="M28,26 l4,-3 4,3" stroke="#0FA3C4" stroke-width="2" fill="none"/>'),
        _sym("rtools", f'<path d="M14,54 L40,20" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M14,54 L40,20" stroke="#9A6A3E" stroke-width="5" stroke-linecap="round"/>'
                       f'<path d="M30,12 Q42,4 54,14 L46,22 Q40,16 34,20 Z" fill="#9FE8F0" {k}/><path d="M50,54 L26,26" stroke="{INK}" stroke-width="8" stroke-linecap="round"/><path d="M50,54 L26,26" stroke="#7F8EA6" stroke-width="4" stroke-linecap="round"/><circle cx="24" cy="24" r="7" fill="#4FF3FF" {k}/>'),
        _sym("lantern", f'<path d="M26,4 H38 V10 H26 Z" fill="#5A6070" {k}/><path d="M18,12 H46 L42,52 H22 Z" fill="#4FF3FF" {k}/><path d="M32,16 V48 M20,26 H44" stroke="#1E1A26" stroke-width="2.4"/><circle cx="32" cy="34" r="6" fill="#E6FDFF"/><rect x="16" y="50" width="32" height="8" rx="2" fill="#5A6070" {k}/>'),
        _sym("blade", f'<path d="M30,4 L36,4 L38,40 H28 Z" fill="#D8FBFF" {k}/><path d="M33,8 V38" stroke="#4FF3FF" stroke-width="2.4"/><rect x="18" y="40" width="30" height="6" rx="2" fill="url(#gGold)" {k}/><rect x="29" y="46" width="8" height="12" fill="#6E4A30" {k}/><circle cx="33" cy="60" r="3" fill="#4FF3FF" {k}/>'),
        _sym("mpie", f'<path d="M4,36 Q32,52 60,36 L56,48 Q32,60 8,48 Z" fill="#C9782F" {k}/><path d="M4,36 Q8,18 32,18 Q56,18 60,36 Q32,46 4,36 Z" fill="url(#gWood)" {k}/>'
                     f'<path d="M20,30 l6,-6 M32,32 l6,-6 M44,30 l4,-4" stroke="#7A4A22" stroke-width="2.4"/><circle cx="32" cy="24" r="4" fill="#4FF3FF" {k}/>'),
        _sym("armory", f'<rect x="6" y="24" width="52" height="34" rx="3" fill="#5A6070" {k}/><path d="M6,32 H58 M6,50 H58" stroke="url(#gGold)" stroke-width="3.4"/>'
                       f'<path d="M18,26 L24,2 L30,26" fill="#D8FBFF" {k}/><path d="M34,26 Q44,6 54,16 L48,26" fill="#9FE8F0" {k}/><path d="M26,36 h12 v10 h-12 Z" fill="#4FF3FF" {k}/>'),
        _sym("milk", f'<path d="M22,4 H42 V14 L48,24 V56 Q48,60 44,60 H20 Q16,60 16,56 V24 L22,14 Z" fill="#F4F7FF" {k}/><path d="M16,34 H48 V46 H16 Z" fill="#4FF3FF" stroke="{INK}" stroke-width="2"/><path d="M28,40 l4,-4 4,4" stroke="#fff" stroke-width="2.4" fill="none"/>'),
        _sym("butter", f'<path d="M6,40 L20,26 H58 L44,40 Z" fill="#FFF0A8" {k}/><path d="M6,40 V50 H44 V40 Z" fill="#F2D35A" {k}/><path d="M44,40 L58,26 V36 L44,50 Z" fill="#E0BC3A" {k}/><path d="M26,32 l6,-3 6,3" stroke="#4FF3FF" stroke-width="2.4" fill="none"/>'),
        _sym("ccake", f'<path d="M10,30 H54 V54 H10 Z" fill="#FFF4D6" {k}/><path d="M10,30 Q10,18 32,18 Q54,18 54,30 Z" fill="#FFFFFF" {k}/><path d="M10,40 H54" stroke="#F2C14E" stroke-width="4"/>'
                      f'<circle cx="32" cy="14" r="5" fill="#E8463A" {k}/><path d="M18,24 q3,6 6,0 q3,6 6,0 q3,6 6,0 q3,6 6,0" stroke="#F2C14E" stroke-width="2" fill="none"/>'),
        _sym("jar", f'<rect x="14" y="18" width="36" height="40" rx="6" fill="#E8463A" {k}/><rect x="12" y="8" width="40" height="10" rx="3" fill="#C9D2E8" {k}/><rect x="20" y="30" width="24" height="14" rx="3" fill="#FFF4D6" stroke="{INK}" stroke-width="2"/><circle cx="32" cy="37" r="3.4" fill="#4FF3FF"/>'),
        _sym("scheese", f'<path d="M6,44 L52,18 L58,30 V50 H6 Z" fill="#C9782F" {k}/><path d="M6,44 H58" stroke="{INK}" stroke-width="2"/><circle cx="20" cy="47" r="2.6" fill="#7A4A22"/><circle cx="40" cy="38" r="3" fill="#7A4A22"/>'
                         f'<path d="M20,14 q-4,-6 0,-10 M34,12 q-4,-6 0,-10" stroke="#BFD0E8" stroke-width="2.6" fill="none"/>'),
        _sym("hamper", f'<path d="M6,28 H58 L52,58 H12 Z" fill="url(#gWood)" {k}/><path d="M10,28 Q32,0 54,28" fill="none" stroke="{INK}" stroke-width="5"/><path d="M10,28 Q32,0 54,28" fill="none" stroke="#D9A066" stroke-width="2.6"/>'
                       f'<path d="M14,30 L30,14 L36,28 Z" fill="#F2C14E" {k}/><rect x="36" y="16" width="12" height="14" rx="2" fill="#E8463A" {k}/><path d="M24,24 l2,-8 h4 l2,8" fill="#4FF3FF" {k}/><path d="M12,40 H52 M14,50 H50" stroke="#7A4A22" stroke-width="2"/>'),
        _sym("timber", f'<ellipse cx="44" cy="22" rx="12" ry="12" fill="#C9A06A" {k}/><path d="M8,40 L40,12 L48,32 L16,58 Z" fill="#9A6A3E" {k}/><ellipse cx="44" cy="22" rx="10" ry="10" fill="#E2C99A" stroke="{INK}" stroke-width="2"/>'
                       f'<circle cx="44" cy="22" r="4" fill="none" stroke="#9A6A3E" stroke-width="2"/><path d="M14,48 L38,26" stroke="#4FF3FF" stroke-width="2.4"/>'),
        _sym("planks", f'<path d="M4,30 L44,14 L60,22 L20,38 Z" fill="#E2C99A" {k}/><path d="M4,30 V40 L20,48 V38 Z" fill="#B97A45" {k}/><path d="M20,38 L60,22 V32 L20,48 Z" fill="#C9A06A" {k}/>'
                       f'<path d="M4,40 L44,24 M20,48 L60,32" stroke="{INK}" stroke-width="1.6"/><path d="M28,26 l8,-3" stroke="#4FF3FF" stroke-width="2.6"/>'),
        _sym("sbread", f'<path d="M6,40 Q6,18 32,18 Q58,18 58,40 Q58,52 32,52 Q6,52 6,40 Z" fill="url(#gWood)" {k}/><circle cx="32" cy="34" r="12" fill="#F2C14E" stroke="{INK}" stroke-width="2.4"/>'
                       f'<path d="M20,34 H44 M32,22 V46" stroke="#B97A45" stroke-width="2.4"/><circle cx="32" cy="34" r="4" fill="#4FF3FF" stroke="{INK}" stroke-width="1.6"/>'),
        _sym("rshield", f'<circle cx="32" cy="32" r="26" fill="#D8342F" {k}/><path d="M6,32 H58 M32,6 V58" stroke="#F4E3B5" stroke-width="5"/><circle cx="32" cy="32" r="9" fill="#C9D2E8" {k}/>'
                        f'<circle cx="32" cy="32" r="20" fill="none" stroke="#4FF3FF" stroke-width="2" stroke-dasharray="4 4"/>'),
        _sym("rigging", f'<path d="M32,4 V58" stroke="{INK}" stroke-width="4"/><path d="M12,10 H52 V40 H12 Z" fill="#F4EAD2" {k}/><path d="M12,20 H52 M12,30 H52" stroke="#D8342F" stroke-width="4"/>'
                        f'<path d="M6,58 L32,40 L58,58" fill="none" stroke="#9A6A3E" stroke-width="3"/><path d="M28,22 l4,-6 4,6 -4,6 Z" fill="#4FF3FF" stroke="{INK}" stroke-width="1.4"/>'),
        _sym("cargo", f'<path d="M4,40 Q8,58 32,58 Q56,58 60,40 Z" fill="#8A5A3A" {k}/><rect x="12" y="20" width="18" height="18" fill="#B97A45" {k}/><rect x="32" y="14" width="20" height="24" fill="#5A6070" {k}/>'
                      f'<path d="M12,20 l18,18 M30,20 l-18,18" stroke="#7A4A22" stroke-width="1.6"/><path d="M36,26 h12" stroke="url(#gGold)" stroke-width="4"/><path d="M10,48 Q32,54 54,48" stroke="#4FF3FF" stroke-width="2.4" fill="none"/>'),
        _sym("shard", f'<path d="M32,4 L48,26 L32,60 L16,26 Z" fill="#4FF3FF" {k}/><path d="M32,4 L48,26 L32,30 Z" fill="#E6FDFF"/><path d="M16,26 L32,30 L32,60 Z" fill="#0FA3C4" opacity=".6"/>'),
        _sym("ring", f'<circle cx="32" cy="38" r="18" fill="none" stroke="{INK}" stroke-width="11"/><circle cx="32" cy="38" r="18" fill="none" stroke="url(#gGold)" stroke-width="7"/><path d="M24,14 L32,4 L40,14 L32,24 Z" fill="#4FF3FF" {k}/>'),
        _sym("circlet", f'<path d="M6,44 Q32,56 58,44 L54,30 L44,38 L38,18 L32,32 L26,18 L20,38 L10,30 Z" fill="url(#gGold)" {k}/><circle cx="32" cy="40" r="5" fill="#4FF3FF" {k}/><circle cx="16" cy="42" r="3" fill="#FF8AD8" {k}/><circle cx="48" cy="42" r="3" fill="#FF8AD8" {k}/>'),
        _sym("mead", f'<path d="M16,10 H44 V48 Q44,58 30,58 Q16,58 16,48 Z" fill="#F2C14E" {k}/><path d="M44,20 Q56,20 56,32 Q56,42 44,42" fill="none" stroke="{INK}" stroke-width="5"/><path d="M16,10 H44 V18 H16 Z" fill="#FFF8E0" {k}/><path d="M22,28 l4,8 4,-8" stroke="#4FF3FF" stroke-width="2.4" fill="none"/>'),
        _sym("rmead", f'<path d="M18,22 H46 V52 Q46,60 32,60 Q18,60 18,52 Z" fill="#C9782F" {k}/><path d="M18,22 L22,8 H42 L46,22" fill="#F2C14E" {k}/><path d="M24,8 l2,-6 6,4 6,-4 2,6" fill="url(#gGold)" stroke="{INK}" stroke-width="1.6"/><circle cx="32" cy="40" r="6" fill="#4FF3FF" {k}/>'),
        _sym("roast", f'<ellipse cx="32" cy="48" rx="28" ry="10" fill="#C9D2E8" {k}/><path d="M12,42 Q12,20 32,20 Q52,20 52,42 Z" fill="#B5652A" {k}/><path d="M20,30 q6,-4 12,0 q6,-4 12,0" stroke="#F2C14E" stroke-width="3" fill="none"/><path d="M50,24 l8,-12" stroke="#F4F1E8" stroke-width="5" stroke-linecap="round"/>'),
        _sym("regalia", f'<rect x="8" y="34" width="48" height="24" rx="4" fill="#7B45E0" {k}/><path d="M12,34 L16,16 L26,26 L32,8 L38,26 L48,16 L52,34 Z" fill="url(#gGold)" {k}/><circle cx="32" cy="46" r="6" fill="#4FF3FF" {k}/><path d="M8,40 H56" stroke="url(#gGold)" stroke-width="3"/>'),
        _sym("ember", f'<path d="M8,46 Q6,28 22,22 Q36,14 52,26 Q60,40 50,52 Z" fill="#3E3834" {k}/><path d="M18,40 Q26,32 34,38 Q42,30 48,40" stroke="#FF8A3D" stroke-width="4" fill="none"/><circle cx="30" cy="30" r="4" fill="#FFE15A"/>'),
        _sym("cog", f'<circle cx="32" cy="32" r="22" fill="none" stroke="{INK}" stroke-width="14" stroke-dasharray="7 5.5"/><circle cx="32" cy="32" r="22" fill="none" stroke="#8A93A6" stroke-width="10" stroke-dasharray="7 5.5"/><circle cx="32" cy="32" r="15" fill="#B9C6D6" {k}/><circle cx="32" cy="32" r="5" fill="#4FF3FF" {k}/>'),
        _sym("core", f'<rect x="18" y="8" width="28" height="48" rx="8" fill="#5A6070" {k}/><rect x="24" y="14" width="16" height="36" rx="5" fill="#FF8A3D" class="rglow"/><path d="M14,20 H50 M14,44 H50" stroke="url(#gGold)" stroke-width="4"/><circle cx="32" cy="32" r="5" fill="#FFE15A"/>'),
        _sym("clockwork", f'<circle cx="24" cy="36" r="16" fill="none" stroke="{INK}" stroke-width="10" stroke-dasharray="5 4"/><circle cx="24" cy="36" r="16" fill="none" stroke="url(#gGold)" stroke-width="6" stroke-dasharray="5 4"/><circle cx="44" cy="22" r="11" fill="none" stroke="{INK}" stroke-width="8" stroke-dasharray="4 3"/><circle cx="44" cy="22" r="11" fill="none" stroke="#8A93A6" stroke-width="5" stroke-dasharray="4 3"/><circle cx="24" cy="36" r="5" fill="#4FF3FF" {k}/>'),
        _sym("pasty", f'<path d="M4,44 Q32,6 60,44 Z" fill="url(#gWood)" {k}/><path d="M8,44 Q32,50 56,44" stroke="{INK}" stroke-width="3" fill="#C9782F"/><path d="M14,40 l4,-4 4,4 4,-4 4,4 4,-4 4,4 4,-4 4,4" stroke="#7A4A22" stroke-width="2" fill="none"/><circle cx="32" cy="26" r="3.4" fill="#4FF3FF"/>'),
        _sym("automaton", f'<rect x="18" y="22" width="28" height="26" rx="5" fill="#8A93A6" {k}/><rect x="22" y="4" width="20" height="18" rx="5" fill="#B9C6D6" {k}/><circle cx="28" cy="13" r="3" fill="#4FF3FF"/><circle cx="36" cy="13" r="3" fill="#4FF3FF"/><path d="M18,28 L8,40 M46,28 L56,40 M26,48 V60 M38,48 V60" stroke="{INK}" stroke-width="5"/><circle cx="32" cy="34" r="5" fill="url(#gGold)" {k}/>'),
        _sym("silk", f'<ellipse cx="32" cy="34" rx="18" ry="22" fill="#EAF6FF" {k}/><path d="M16,24 H48 M14,34 H50 M16,44 H48" stroke="#9FD6F5" stroke-width="3"/><circle cx="20" cy="10" r="7" fill="#FFFFFF" stroke="#BFD0E8" stroke-width="1.6"/><circle cx="30" cy="8" r="6" fill="#FFFFFF" stroke="#BFD0E8" stroke-width="1.6"/>'),
        _sym("sail", f'<path d="M12,58 V4" stroke="{INK}" stroke-width="4"/><path d="M14,6 Q54,18 48,52 L14,50 Z" fill="#F4F1E8" {k}/><path d="M16,20 Q36,24 48,30 M16,36 Q34,38 48,42" stroke="#3FA8D6" stroke-width="3.4" fill="none"/>'),
        _sym("canvas", f'<path d="M6,18 L46,10 L58,44 L18,52 Z" fill="#5C6F8E" {k}/><path d="M12,24 L48,18 M14,34 L52,28 M16,44 L54,38" stroke="#BFD0E8" stroke-width="2"/><path d="M30,18 l-6,12 h8 l-6,12" stroke="#FFE15A" stroke-width="3" fill="none"/>'),
        _sym("engine", f'<rect x="10" y="20" width="36" height="28" rx="6" fill="#5A6070" {k}/><circle cx="28" cy="34" r="9" fill="#4FF3FF" {k}/><path d="M46,26 H56 V42 H46" fill="#8A93A6" stroke="{INK}" stroke-width="2.4"/><path d="M16,12 V20 M26,8 V20 M36,12 V20" stroke="{INK}" stroke-width="4"/><path d="M10,52 H46" stroke="url(#gGold)" stroke-width="4"/>'),
        _sym("rations", f'<rect x="8" y="22" width="48" height="34" rx="4" fill="#9A6A3E" {k}/><path d="M8,30 H56" stroke="{INK}" stroke-width="2"/><rect x="26" y="14" width="12" height="10" fill="#C9D2E8" {k}/><path d="M18,40 h10 M36,40 h10 M18,48 h28" stroke="#F4E3B5" stroke-width="3"/><circle cx="32" cy="40" r="3" fill="#4FF3FF"/>'),
        _sym("skyship", f'<path d="M4,40 Q10,56 32,56 Q54,56 60,40 Z" fill="#8A5A3A" {k}/><path d="M32,40 V6" stroke="{INK}" stroke-width="4"/><path d="M12,10 H52 V34 H12 Z" fill="#F4F1E8" {k}/><path d="M12,18 H52 M12,26 H52" stroke="#3FA8D6" stroke-width="3"/><path d="M8,48 Q32,54 56,48" stroke="#4FF3FF" stroke-width="3" fill="none"/>'),
        _sym("bloom", f'<path d="M32,60 V34" stroke="#2E8B4E" stroke-width="4"/><path d="M32,4 L37,20 L54,20 L40,30 L46,46 L32,36 L18,46 L24,30 L10,20 L27,20 Z" fill="#FFE7A0" {k}/><circle cx="32" cy="26" r="5" fill="#9D7BFF" {k}/>'),
        _sym("elixir", f'<path d="M26,4 H38 V18 L50,40 Q54,58 32,58 Q10,58 14,40 L26,18 Z" fill="#7DFF9A" {k}/><rect x="24" y="2" width="16" height="6" rx="2" fill="#9A6A3E" {k}/><circle cx="26" cy="42" r="3.4" fill="#E6FFF0"/><circle cx="36" cy="34" r="2.4" fill="#E6FFF0"/><path d="M20,30 H44" stroke="{INK}" stroke-width="1.6"/>'),
        _sym("ink", f'<path d="M16,26 H48 V54 Q48,60 42,60 H22 Q16,60 16,54 Z" fill="#2C2F5A" {k}/><rect x="22" y="16" width="20" height="10" rx="2" fill="#4B3F8F" {k}/><path d="M40,16 L56,2" stroke="#F4F1E8" stroke-width="4" stroke-linecap="round"/><path d="M22,40 q10,-6 20,0" stroke="#4FF3FF" stroke-width="3" fill="none"/>'),
        _sym("rscroll", f'<path d="M14,12 H46 V50 Q46,58 38,58 H14 Z" fill="#F4E9CC" {k}/><rect x="10" y="6" width="40" height="10" rx="5" fill="#D9C39A" {k}/><path d="M20,26 h4 l2,-4 2,4 M32,26 h8 M20,36 h20 M20,44 h14" stroke="#0FA3C4" stroke-width="2.4" fill="none"/>'),
        _sym("atlas", f'<rect x="8" y="8" width="48" height="48" rx="4" fill="#2C2F5A" {k}/><circle cx="32" cy="32" r="16" fill="none" stroke="url(#gGold)" stroke-width="3"/><path d="M20,26 L30,20 L40,30 L46,22" stroke="#FFE7A0" stroke-width="1.6" fill="none"/><circle cx="20" cy="26" r="2.4" fill="#FFE7A0"/><circle cx="30" cy="20" r="2.4" fill="#FFE7A0"/><circle cx="40" cy="30" r="2.4" fill="#FFE7A0"/>'),
        _sym("codex", f'<path d="M6,12 Q20,6 32,12 Q44,6 58,12 V54 Q44,48 32,54 Q20,48 6,54 Z" fill="#4B3F8F" {k}/><path d="M32,12 V54" stroke="{INK}" stroke-width="2"/><path d="M14,22 l4,8 4,-8 M42,20 l3,6 3,-6" stroke="#FFE7A0" stroke-width="2.4" fill="none"/><circle cx="32" cy="8" r="6" fill="#FFE7A0" {k}/>'),
        _sym("marble", f'<path d="M6,48 L18,18 L46,14 L58,42 L36,56 Z" fill="#F2EEE4" {k}/><path d="M18,26 Q30,34 26,46 M40,20 Q44,32 52,36" stroke="#B0AA9C" stroke-width="2" fill="none"/><path d="M30,24 q4,4 10,2" stroke="url(#gGold)" stroke-width="2" fill="none"/>'),
        _sym("block", f'<path d="M6,24 L32,12 L58,24 L32,36 Z" fill="#FFFFFF" {k}/><path d="M6,24 V44 L32,56 V36 Z" fill="#E6E2D6" {k}/><path d="M32,36 L58,24 V44 L32,56 Z" fill="#D2CCBE" {k}/><path d="M14,30 q6,2 8,8" stroke="#B0AA9C" stroke-width="1.6" fill="none"/>'),
        _sym("statue", f'<rect x="14" y="48" width="36" height="12" fill="#F2EEE4" {k}/><path d="M24,48 V24 Q32,14 40,24 V48 Z" fill="#E6E2D6" {k}/><circle cx="32" cy="12" r="7" fill="#E6E2D6" {k}/><path d="M25,6 l3,-5 4,4 4,-4 3,5" fill="url(#gGold)" stroke="{INK}" stroke-width="1.4"/><path d="M40,30 L50,18" stroke="{INK}" stroke-width="4"/>'),
        _sym("jewels", f'<path d="M8,36 L20,22 H44 L56,36 L32,60 Z" fill="#FF8AD8" {k}/><path d="M8,36 H56 M20,22 L26,36 L32,60 M44,22 L38,36 L32,60" fill="none" stroke="{INK}" stroke-width="1.6"/><path d="M14,18 L18,6 L26,14 L32,2 L38,14 L46,6 L50,18 Z" fill="url(#gGold)" {k}/>'),
        _sym("banquet", f'<ellipse cx="32" cy="48" rx="28" ry="10" fill="url(#gGold)" {k}/><path d="M10,44 Q10,24 32,24 Q54,24 54,44 Z" fill="#E6E9F0" {k}/><circle cx="32" cy="22" r="4" fill="url(#gGold)" {k}/><path d="M18,36 q14,-8 28,0" stroke="#B0AA9C" stroke-width="2" fill="none"/><circle cx="12" cy="12" r="5" fill="#E8463A" {k}/><path d="M48,6 v12 M52,6 v12" stroke="{INK}" stroke-width="2"/>'),
        _sym("throne", f'<path d="M14,60 V30 H50 V60" fill="#5A6070" {k}/><path d="M18,30 V6 L24,12 L32,2 L40,12 L46,6 V30 Z" fill="#B9C6D6" {k}/><rect x="10" y="36" width="44" height="10" rx="3" fill="#7B45E0" {k}/><path d="M14,30 H50" stroke="url(#gGold)" stroke-width="4"/><circle cx="32" cy="18" r="5" fill="#4FF3FF" {k}/>'),
        _sym("laether", f'<path d="M32,4 Q46,24 46,38 A14,14 0 0 1 18,38 Q18,24 32,4 Z" fill="#7DFF9A" {k}/><path d="M26,34 q6,-6 10,0" stroke="#E6FFF0" stroke-width="3" fill="none"/><circle cx="40" cy="52" r="6" fill="#4FF3FF" {k}/>'),
        _sym("acell", f'<rect x="18" y="8" width="28" height="48" rx="6" fill="#B9C6D6" {k}/><rect x="23" y="16" width="18" height="34" rx="4" fill="#7DFF9A"/><rect x="26" y="2" width="12" height="8" rx="2" fill="#56627A" {k}/><path d="M32,22 l-5,10 h8 l-5,10" stroke="#1E1A26" stroke-width="2.4" fill="none"/>'),
        _sym("vigor", f'<path d="M24,4 H40 V16 Q52,24 52,40 A20,20 0 0 1 12,40 Q12,24 24,16 Z" fill="#E8463A" {k}/><path d="M18,38 Q32,30 46,38" stroke="#7DFF9A" stroke-width="4" fill="none"/><rect x="22" y="0" width="20" height="7" rx="2" fill="#E8B23A" {k}/>'),
        _sym("alloy", f'<path d="M4,44 L16,26 H48 L60,44 Z" fill="#9FE8F0" {k}/><path d="M16,26 L22,16 H42 L48,26 Z" fill="#7DFF9A" {k}/><path d="M18,36 h28" stroke="#9D7BFF" stroke-width="3"/>'),
        _sym("tart", f'<path d="M6,36 H58 L52,52 H12 Z" fill="#D9A866" {k}/><ellipse cx="32" cy="36" rx="26" ry="8" fill="#7DFF9A" {k}/><circle cx="24" cy="34" r="3" fill="#E6FFF0"/><circle cx="38" cy="36" r="2" fill="#E6FFF0"/><path d="M32,24 q-3,-8 0,-16" stroke="#7DFF9A" stroke-width="2.4" fill="none"/>'),
        _sym("philo", f'<circle cx="32" cy="32" r="26" fill="#2E6A6A" {k}/><path d="M32,10 L52,44 H12 Z" fill="none" stroke="#7DFF9A" stroke-width="3"/><circle cx="32" cy="32" r="10" fill="url(#gGold)" {k}/><circle cx="32" cy="32" r="22" fill="none" stroke="url(#gGold)" stroke-width="2.4"/>'),
        _sym("qsilver", f'<path d="M32,6 Q48,26 48,40 A16,16 0 0 1 16,40 Q16,26 32,6 Z" fill="#DDE6F2" {k}/><ellipse cx="26" cy="36" rx="5" ry="8" fill="#FFFFFF"/><path d="M22,48 q10,4 20,0" stroke="#8A93A6" stroke-width="2" fill="none"/>'),
        _sym("circuit", f'<rect x="6" y="10" width="52" height="44" rx="5" fill="#2C3A6E" {k}/><path d="M14,22 H28 V34 H44 M20,44 H36 V28 M44,18 V26" stroke="#4FF3FF" stroke-width="2.6" fill="none"/><circle cx="44" cy="34" r="3" fill="#7DFF9A"/><circle cx="20" cy="44" r="3" fill="#7DFF9A"/><circle cx="14" cy="22" r="3" fill="#FFE15A"/>'),
        _sym("servo", f'<circle cx="32" cy="32" r="24" fill="none" stroke="{INK}" stroke-width="12" stroke-dasharray="6 5"/><circle cx="32" cy="32" r="24" fill="none" stroke="#B9C6D6" stroke-width="8" stroke-dasharray="6 5"/><circle cx="32" cy="32" r="14" fill="#2C3A6E" {k}/><circle cx="32" cy="32" r="6" fill="#4FF3FF" {k}/>'),
        _sym("dronekit", f'<rect x="10" y="30" width="44" height="26" rx="4" fill="#9A6A3E" {k}/><path d="M18,22 h28" stroke="{INK}" stroke-width="3"/><ellipse cx="16" cy="20" rx="8" ry="3" fill="#BFFBFF" {k}/><ellipse cx="48" cy="20" rx="8" ry="3" fill="#BFFBFF" {k}/><path d="M24,14 Q32,6 40,14 V22 H24 Z" fill="#B9C6D6" {k}/><circle cx="32" cy="17" r="3" fill="#4FF3FF"/>'),
        _sym("gearpie", f'<path d="M4,40 Q32,54 60,40 L56,50 Q32,62 8,50 Z" fill="#C9782F" {k}/><path d="M4,40 Q8,20 32,20 Q56,20 60,40 Q32,48 4,40 Z" fill="url(#gWood)" {k}/><circle cx="32" cy="30" r="9" fill="none" stroke="{INK}" stroke-width="6" stroke-dasharray="3 2.4"/><circle cx="32" cy="30" r="9" fill="none" stroke="url(#gGold)" stroke-width="3" stroke-dasharray="3 2.4"/>'),
        _sym("golem", f'<rect x="18" y="20" width="28" height="26" rx="6" fill="#B9C6D6" {k}/><rect x="24" y="4" width="16" height="15" rx="4" fill="#B9C6D6" {k}/><rect x="27" y="9" width="10" height="3" rx="1.4" fill="#4FF3FF"/><circle cx="32" cy="32" r="5" fill="#4FF3FF" {k}/><rect x="8" y="22" width="9" height="22" rx="4" fill="#7F8EA6" {k}/><rect x="47" y="22" width="9" height="22" rx="4" fill="#7F8EA6" {k}/><rect x="21" y="46" width="9" height="14" rx="2" fill="#7F8EA6" {k}/><rect x="34" y="46" width="9" height="14" rx="2" fill="#7F8EA6" {k}/>'),
        _sym("charge", f'<circle cx="32" cy="32" r="24" fill="#2C5BD6" {k}/><path d="M36,8 L20,36 H32 L26,58 L46,28 H34 Z" fill="#FFE15A" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'),
        _sym("tcell", f'<rect x="16" y="8" width="32" height="50" rx="7" fill="#DFF6FF" {k}/><rect x="20" y="20" width="24" height="34" rx="5" fill="#2C5BD6"/><path d="M34,22 L26,38 H33 L29,52" stroke="#FFE15A" stroke-width="3" fill="none"/><rect x="24" y="2" width="16" height="8" rx="2" fill="#D9834A" {k}/>'),
        _sym("slantern", f'<path d="M26,4 H38 V10 H26 Z" fill="#56627A" {k}/><path d="M16,12 H48 L44,52 H20 Z" fill="#B9E6FF" {k}/><path d="M34,18 L26,32 H33 L28,46" stroke="#FFE15A" stroke-width="3.4" fill="none"/><rect x="14" y="50" width="36" height="8" rx="2" fill="#56627A" {k}/>'),
        _sym("stormsteel", f'<path d="M4,44 L16,26 H48 L60,44 Z" fill="#5A6680" {k}/><path d="M16,26 L22,16 H42 L48,26 Z" fill="#7F8EA6" {k}/><path d="M30,28 l-6,8 h6 l-4,8" stroke="#FFE15A" stroke-width="2.6" fill="none"/>'),
        _sym("tbread", f'<path d="M6,40 Q6,18 32,18 Q58,18 58,40 Q58,52 32,52 Q6,52 6,40 Z" fill="#6E5A8E" {k}/><path d="M34,20 L24,36 H33 L27,50" stroke="#FFE15A" stroke-width="3.4" fill="none"/>'),
        _sym("sengine", f'<rect x="6" y="18" width="40" height="32" rx="6" fill="#3A4258" {k}/><circle cx="26" cy="34" r="10" fill="#B9E6FF" {k}/><path d="M28,26 l-5,8 h5 l-3,8" stroke="#2C5BD6" stroke-width="2.6" fill="none"/><path d="M46,24 H58 V44 H46" fill="#D9834A" stroke="{INK}" stroke-width="2.4"/><path d="M12,10 l4,6 M24,6 v10 M36,10 l-4,6" stroke="#FFE15A" stroke-width="3"/>'),
        _sym("psand", f'<path d="M4,52 Q18,30 32,40 Q46,24 60,52 Z" fill="#F2E2C0" {k}/><path d="M22,38 L28,14 L34,38 Z" fill="#FF8AD8" {k}/><path d="M36,40 L42,22 L48,40 Z" fill="#4FF3FF" {k}/><path d="M12,50 q20,-6 40,0" stroke="#FFE15A" stroke-width="2.4" fill="none"/>'),
        _sym("rglass", f'<path d="M10,10 L54,10 L54,54 L10,54 Z" fill="#BFFBFF" fill-opacity=".8" {k}/><path d="M10,32 H54 M32,10 V54" stroke="{INK}" stroke-width="2"/><path d="M16,16 L26,26" stroke="#FFFFFF" stroke-width="4"/><circle cx="43" cy="43" r="5" fill="#9D7BFF"/>'),
        _sym("window", f'<path d="M12,58 V24 Q12,6 32,6 Q52,6 52,24 V58 Z" fill="#2C3A6E" {k}/><path d="M16,54 V26 Q16,12 32,12 Q48,12 48,26 V54 Z" fill="#9D7BFF"/><path d="M32,12 V54 M16,32 H48" stroke="{INK}" stroke-width="2.4"/><path d="M18,28 h12 v-12" fill="#FF8AD8"/><rect x="34" y="34" width="12" height="18" fill="#FFE15A"/><rect x="18" y="34" width="12" height="18" fill="#4FF3FF"/>'),
        _sym("lens", f'<circle cx="28" cy="28" r="20" fill="#BFFBFF" fill-opacity=".8" {k}/><circle cx="28" cy="28" r="20" fill="none" stroke="url(#gGold)" stroke-width="5"/><path d="M42,42 L58,58" stroke="{INK}" stroke-width="8" stroke-linecap="round"/><path d="M42,42 L58,58" stroke="#56627A" stroke-width="4" stroke-linecap="round"/><path d="M18,20 Q22,14 30,14" stroke="#FFFFFF" stroke-width="3" fill="none"/>'),
        _sym("candy", f'<path d="M14,24 L4,14 M50,24 L60,14 M14,40 L4,50 M50,40 L60,50" stroke="#FF8AD8" stroke-width="4" stroke-linecap="round"/><ellipse cx="32" cy="32" rx="22" ry="14" fill="#FFE15A" {k}/><path d="M18,24 L46,40 M18,40 L46,24" stroke="#4FF3FF" stroke-width="4"/><circle cx="32" cy="32" r="4" fill="#9D7BFF"/>'),
        _sym("orrery", f'<circle cx="32" cy="32" r="8" fill="#FFE15A" {k}/><ellipse cx="32" cy="32" rx="26" ry="10" fill="none" stroke="{INK}" stroke-width="2"/><ellipse cx="32" cy="32" rx="16" ry="26" fill="none" stroke="{INK}" stroke-width="2"/><circle cx="58" cy="32" r="5" fill="#4FF3FF" {k}/><circle cx="32" cy="6" r="4" fill="#FF8AD8" {k}/><path d="M32,40 V60 M22,60 H42" stroke="url(#gGold)" stroke-width="4"/>'),
        _sym("ghoney", f'<path d="M18,22 H46 V50 Q46,58 38,58 H26 Q18,58 18,50 Z" fill="#FFD23F" {k}/><rect x="16" y="12" width="32" height="10" rx="3" fill="url(#gGold)" {k}/><path d="M22,30 Q26,38 30,30 Q34,40 38,30 Q41,36 42,30" fill="none" stroke="#B5781A" stroke-width="2.6"/><path d="M8,8 l3,6 M56,8 l-3,6 M32,2 v6" stroke="#FFE15A" stroke-width="2.4"/>'),
        _sym("gmead", f'<path d="M16,10 H44 V48 Q44,58 30,58 Q16,58 16,48 Z" fill="url(#gGold)" {k}/><path d="M44,20 Q56,20 56,32 Q56,42 44,42" fill="none" stroke="{INK}" stroke-width="5"/><path d="M16,10 H44 V18 H16 Z" fill="#FFF4C8" {k}/><circle cx="30" cy="36" r="5" fill="#FFF4C8"/>'),
        _sym("sunmead", f'<circle cx="32" cy="32" r="24" fill="#FF8A3D" fill-opacity=".35"/><path d="M20,14 H44 V46 Q44,56 32,56 Q20,56 20,46 Z" fill="#FF8A3D" {k}/><path d="M20,14 H44 V20 H20 Z" fill="#FFE15A" {k}/><path d="M32,28 l3,6 6,1 -5,4 1,6 -5,-3 -5,3 1,-6 -5,-4 6,-1 Z" fill="#FFE15A"/>'),
        _sym("relic", f'<path d="M32,4 L52,16 V36 Q52,52 32,60 Q12,52 12,36 V16 Z" fill="url(#gGold)" {k}/><path d="M32,14 L44,22 V36 Q44,46 32,52 Q20,46 20,36 V22 Z" fill="#FFF4C8"/><circle cx="32" cy="34" r="6" fill="#FF8AD8" {k}/>'),
        _sym("gcake", f'<path d="M10,30 H54 V54 H10 Z" fill="#FFE7A0" {k}/><path d="M10,30 Q10,18 32,18 Q54,18 54,30 Z" fill="url(#gGold)" {k}/><path d="M10,42 H54" stroke="#B5781A" stroke-width="3"/><path d="M28,8 l4,-6 4,6 -4,4 Z" fill="#FFD23F" {k}/>'),
        _sym("feastages", f'<ellipse cx="32" cy="50" rx="30" ry="10" fill="url(#gGold)" {k}/><path d="M8,46 Q8,24 32,24 Q56,24 56,46 Z" fill="#FFE7A0" {k}/><circle cx="20" cy="22" r="6" fill="#E8463A" {k}/><path d="M36,22 L42,4 L48,22 Z" fill="#FF8A3D" {k}/><circle cx="32" cy="36" r="6" fill="#7DFF9A" {k}/><path d="M14,8 l3,6 M52,10 l-3,6" stroke="#FFE15A" stroke-width="2.4"/>'),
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
    from icons4 import icons as _icons4   # Age IV goods
    syms += [_sym(n, b) for n, b in _icons4(k).items()]
    from callings_data import CALLINGS as _CL   # Calling goods
    from icons_callings import tpl as _ctpl
    for _c in _CL.values():
        for _A in _c["ages"]:
            for _g in [_A["raw"]] + _A["goods"]:
                syms.append(_sym("c_" + _g[0], _ctpl(_g[2][0], _g[2][1], _g[2][2], k)))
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
<g class="pe pe-norm"><circle cx="42" cy="46" r="12" fill="#FFF" stroke="{INK}" stroke-width="3"/><circle cx="66" cy="46" r="12" fill="#FFF" stroke="{INK}" stroke-width="3"/>
<circle class="eye" cx="44" cy="47" r="6.5" fill="#0FA3C4"/><circle class="eye" cx="64" cy="47" r="6.5" fill="#0FA3C4"/>
<circle cx="44" cy="47" r="3.2" fill="{INK}"/><circle cx="64" cy="47" r="3.2" fill="{INK}"/>
<circle cx="46" cy="44" r="2" fill="#fff"/><circle cx="66" cy="44" r="2" fill="#fff"/></g>
<g class="pe pe-happy"><path d="M31,49 Q42,34 53,49 M55,49 Q66,34 77,49" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/><ellipse cx="32" cy="57" rx="5" ry="3" fill="#FF8FB0" opacity=".7"/><ellipse cx="76" cy="57" rx="5" ry="3" fill="#FF8FB0" opacity=".7"/></g>
<g class="pe pe-wow"><circle cx="42" cy="45" r="13.5" fill="#FFF" stroke="{INK}" stroke-width="3"/><circle cx="66" cy="45" r="13.5" fill="#FFF" stroke="{INK}" stroke-width="3"/><circle cx="42" cy="45" r="3.4" fill="{INK}"/><circle cx="66" cy="45" r="3.4" fill="{INK}"/><path d="M30,28 l10,4 M78,28 l-10,4" stroke="{INK}" stroke-width="3" stroke-linecap="round"/></g>
<g class="pe pe-sleepy"><path d="M31,48 Q42,54 53,48 M55,48 Q66,54 77,48" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/><text x="80" y="22" font-size="16" font-family="Lilita One,sans-serif" fill="#fff" stroke="{INK}" stroke-width="3" paint-order="stroke">z</text></g>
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
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#2A5FA8"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="Starvane">
<link rel="manifest" href="/manifest.json"><link rel="apple-touch-icon" href="/icons/apple-touch-icon.png"><link rel="icon" type="image/png" href="/icons/icon-192.png">
<title>Starvane – Playable Preview</title>
<meta name="claude:search" content="Playable preview of Starvane, a rune-tech Viking city-building game on a floating sky island in a chunky, colourful isometric style similar to Clash of Clans. Collect Runecoin and Starsteel, upgrade longhouses with builders, finish quests, open gifts and upgrade the Clan Storage with vault parts. English, German and Spanish.">
<style>
/* VOICE playful, premium mobile-game | IDEA rune-tech Vikings: a Norse sky clan powered by glowing runes | PICTURE the floating island fills the screen
   COLOUR deep sky + aurora, dark starsteel HUD, cyan rune glow, bronze/gold trims, frost-steel panels | TYPE Lilita One (UI) + Cinzel (title)
   LAYOUT profile top-left, resources top-right, side buttons, hero Build button bottom-centre, Pip guide bottom-left */
%FONTS%
:root{--ink:#1E1A26;--gold:#FFC93C;--gold2:#E89A16;--parch:#F2F6FA;--parch2:#CDD9E6;--blue1:#5C93F0;--blue2:#2B57B8;--green1:#8FEA6A;--green2:#23A05A;--red1:#FF6B5E;--red2:#C9271F;--rune:#4FF3FF;--steel1:#3A4762;--steel2:#171E2E;--bronze:#D99A3D}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none}
html,body{margin:0;height:100%;overflow:hidden;background:#2A5FA8;-webkit-tap-highlight-color:transparent;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;font-family:"Lilita One","Trebuchet MS",system-ui,sans-serif;color:#fff;touch-action:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
.t{text-shadow:2.2px 0px 0 var(--ink),-2.2px 0px 0 var(--ink),0px 2.2px 0 var(--ink),0px -2.2px 0 var(--ink),1.56px 1.56px 0 var(--ink),-1.56px 1.56px 0 var(--ink),1.56px -1.56px 0 var(--ink),-1.56px -1.56px 0 var(--ink),0 3px 0 var(--ink);letter-spacing:.02em}
.t3{text-shadow:1.5px 0px 0 var(--ink),-1.5px 0px 0 var(--ink),0px 1.5px 0 var(--ink),0px -1.5px 0 var(--ink),1.06px 1.06px 0 var(--ink),-1.06px 1.06px 0 var(--ink),1.06px -1.06px 0 var(--ink),-1.06px -1.06px 0 var(--ink),0 2px 0 var(--ink)}
button{font-family:inherit;cursor:pointer;border:0;padding:0;background:none;color:inherit}
</style>
</head>
<body data-age="1">
%SPRITE%

<!-- ======================= WORLD ======================= -->
<style>
svg.world{position:fixed;left:0;top:0;width:100vw;height:100vh;height:var(--apph,100lvh);display:block;cursor:grab;transform-origin:0 0;will-change:transform}svg.world.ovs{width:auto;height:auto}#pathgrid{fill:none;stroke:#fff;stroke-opacity:.55;stroke-width:1.6;stroke-dasharray:5 4;pointer-events:none}body.pathing #world{cursor:crosshair}
html,body{height:100%;height:var(--apph,100dvh)}body{position:relative}
svg.world.drag{cursor:grabbing}
/* the sky is a fixed background of its own: moving or zooming the island can never reveal an edge */
#sky{position:fixed;left:0;top:0;width:100vw;height:var(--apph,100lvh);pointer-events:none}#sky i{position:absolute;inset:0}
#sky .sky-day{background:linear-gradient(#2A6CC4,#4A93DC 45%,#8ACBEF 85%,#B9E3F7)}#sky .sky-night{background:linear-gradient(#0A1440,#14246A 60%,#22357C)}
/* while a finger moves the view, the scene's small animations hold still so the phone only has to slide one finished picture */
body.cammove #world *{animation-play-state:paused!important}
.sky-day,.sky-night,.stars,.moon,.sun,.night-tint,.cloud{transition:opacity 1.6s ease,filter 1.6s ease}
body.night .sky-day,body.night .sun,body.night .flock{opacity:0}
body:not(.night) .sky-night,body:not(.night) .stars,body:not(.night) .moon{opacity:0}
.night-tint{opacity:0;pointer-events:none}body.night .night-tint{opacity:.42}
/* phones and tablets: big slow drifts (island bob, clouds, aurora, ships, whales, stars) repaint the whole scene every frame,
   so they stand still on touch screens; small local life (smoke, flags, walkers, bubbles, waterfall) keeps moving */
body.touch :is(.bob,.neighbour,.cloud,.aur,.ship1,.ship2,.whale-bob,.whale-calf,.twinkle),body.touch .birds *{animation:none!important}
body.touch .whale-run,body.touch .aurora{display:none}
body.touch.lowfx #world *:not(.arm):not(.dust),body.touch .birds{animation:none!important}
body.touch:not(.night) .night-tint{display:none}body.touch .night-tint{mix-blend-mode:normal!important}body.touch.night .night-tint{opacity:.3}
body.night .win{filter:drop-shadow(0 0 5px #FFC85A)}
body.night .rwin,body.night .rglow{filter:drop-shadow(0 0 4px #4FF3FF)}
.rglow{opacity:.95}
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
.smoke circle{transform-box:fill-box;transform-origin:50% 50%;animation:puff 3.6s ease-out infinite}.smoke circle:nth-child(2){animation-delay:-1.2s}.smoke circle:nth-child(3){animation-delay:-2.4s}
@keyframes puff{0%{opacity:0;transform:translate(0,6px) scale(.5)}15%{opacity:.85}100%{opacity:0;transform:translate(10px,-30px) scale(1.7)}}
.flag{transform-box:fill-box;transform-origin:0 50%;animation:flagw 2.6s ease-in-out infinite}.flag[style*="transform-origin"]{transform-box:view-box}.flagl{transform-box:fill-box;transform-origin:100% 50%;animation:flagw 2.9s ease-in-out infinite}
@keyframes flagw{50%{transform:skewY(7deg) scaleX(.88)}}
#trails{pointer-events:none}.walker{pointer-events:none}.walker .wk-in{transition:none}
.walker .wk-b{animation:wkbob .42s ease-in-out infinite}.walker.stop .wk-b,.walker.stop .lg1,.walker.stop .lg2{animation:none}
@keyframes wkbob{50%{transform:translateY(-1.6px)}}
.walker .lg1{animation:leg .42s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 0}.walker .lg2{animation:leg .42s ease-in-out infinite reverse;transform-box:fill-box;transform-origin:50% 0}
@keyframes leg{0%{transform:rotate(22deg)}50%{transform:rotate(-22deg)}100%{transform:rotate(22deg)}}
.wk-lan{display:none}body.night .wk-lan{display:inline}
.wfx,.zzz{pointer-events:none;display:none}.obj.busy .wfx,.obj.idle .zzz{display:inline}
.wfx .sp{transform-box:fill-box;animation:sparkup 1.1s ease-out infinite}.wfx .sp:nth-child(2){animation-delay:-.35s}.wfx .sp:nth-child(3){animation-delay:-.7s}.wfx .sp:nth-child(4){animation-delay:-.2s}
@keyframes sparkup{0%{opacity:1;transform:translate(0,0)}100%{opacity:0;transform:translate(var(--dx,8px),-34px)}}
.wfx .mote{transform-box:fill-box;animation:moteup 2.6s ease-out infinite}.wfx .mote:nth-child(2){animation-delay:-.9s}.wfx .mote:nth-child(3){animation-delay:-1.7s}
@keyframes moteup{0%{opacity:0;transform:translate(0,4px)}25%{opacity:1}100%{opacity:0;transform:translate(var(--dx,4px),-40px)}}
.zzz text{font:900 13px 'Lilita One',sans-serif;fill:#fff;stroke:#1E1A26;stroke-width:3px;paint-order:stroke;animation:zz 3s ease-in-out infinite;transform-box:fill-box}
.zzz text:nth-child(2){animation-delay:-1s;font-size:10px}.zzz text:nth-child(3){animation-delay:-2s;font-size:8px}
@keyframes zz{0%{opacity:0;transform:translate(0,4px)}30%{opacity:1}100%{opacity:0;transform:translate(8px,-18px)}}
.obj.constructing > :not(.scaf){opacity:.4}
.scaf .arm{transform-box:fill-box;transform-origin:10% 90%;animation:hammer .5s ease-in infinite}@keyframes hammer{0%,100%{transform:rotate(-50deg)}60%{transform:rotate(20deg)}}
.scaf .dust{transform-box:fill-box;transform-origin:50% 50%;animation:dust .5s ease-out infinite}@keyframes dust{0%,55%{opacity:0;transform:scale(.3)}65%{opacity:.9}100%{opacity:0;transform:scale(1.6)}}
.popw{transform-box:fill-box;transform-origin:50% 100%;animation:popw .7s cubic-bezier(.3,1.5,.5,1)}@keyframes popw{0%{transform:scale(1)}25%{transform:scale(1.1,.88)}55%{transform:scale(.95,1.08)}100%{transform:scale(1)}}
#dragon{transition:transform 3s ease-in-out;pointer-events:none}#dragon .dwing{transform-box:fill-box;transform-origin:50% 100%;animation:dwing .5s ease-in-out infinite alternate}
@keyframes dwing{to{transform:scaleY(.55)}}#dragon .dfire{display:none}#dragon.breath .dfire{display:inline;animation:dfire .25s ease-in-out infinite alternate}@keyframes dfire{to{opacity:.6}}
body.lowfx #dragon .dwing{animation:none}
.whale-run{animation:whale 170s linear infinite}.whale-bob{animation:wbob 7s ease-in-out infinite}
@keyframes whale{from{transform:translate(1500px,-330px)}to{transform:translate(-1500px,-400px)}}@keyframes wbob{50%{transform:translateY(14px) rotate(-2deg)}}
.whale-calf{animation:wbob 5s ease-in-out infinite reverse}
body.lowfx .smoke circle,body.lowfx .flag,body.lowfx .flagl,body.lowfx .walker *,body.lowfx .wfx *,body.lowfx .zzz *{animation:none!important}body.lowfx .whale-run,body.lowfx .spray{display:none}body.lowfx .spray{display:inline;animation:none}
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
.bubble.pop .b-in{animation:pop .35s ease-in forwards}.bubble.gone{display:none!important}.bubble.pop{pointer-events:none}@keyframes pop{to{transform:scale(1.5);opacity:0}}
.chip{pointer-events:none}.chip>rect:first-child{fill-opacity:.72}

/* ---------- menus themed per Age ----------
   Age I: carved wood, bronze studs, parchment.  Age II: white marble, gold and sapphires.  Age III: starsteel with teal light strips. */
body[data-age="1"]{--stud:radial-gradient(circle,#FFE2A0 0 2px,#C98A3A 2.5px 4.5px,#3A2414 5px 6px,transparent 6.5px)}
body[data-age="2"]{--stud:radial-gradient(circle,#BFE0FF 0 2px,#2F63D6 2.5px 4px,#F2C14E 4.5px 6px,#7A5A10 6.5px 7px,transparent 7.5px)}
body[data-age="3"]{--stud:radial-gradient(circle,#FFFFFF 0 1.5px,#4FF3FF 2px 3.5px,#2A3448 4px 6px,transparent 6.5px)}
body[data-age] .panel{background:var(--stud) 8px 8px/16px 16px no-repeat,var(--stud) calc(100% - 8px) calc(100% - 8px)/16px 16px no-repeat,var(--stud) 8px calc(100% - 8px)/16px 16px no-repeat,var(--pbg)}
body[data-age="1"] .panel{--pbg:linear-gradient(#F8EFDA,#E9D4A9);
  box-shadow:inset 0 0 0 4px #9A6A3E,inset 0 0 0 7px #E6C489,inset 0 0 0 9px #6B4424,0 10px 0 rgba(0,0,0,.3),0 0 40px rgba(79,243,255,.16)}
body[data-age="1"] .panel h2{background:repeating-linear-gradient(100deg,#0000 0 9px,#ffffff10 9px 11px,#0000 11px 23px),linear-gradient(#A3703F,#5B3920);
  box-shadow:inset 0 0 0 2px #E6B25E,inset 0 -3px 0 3px rgba(79,243,255,.5),0 4px 0 rgba(0,0,0,.25),0 0 14px rgba(79,243,255,.3)}
body[data-age="1"] .dock,body[data-age="1"] .res{background:repeating-linear-gradient(95deg,#0000 0 14px,#ffffff0c 14px 16px,#0000 16px 31px),linear-gradient(#7A5134,#3F2817)}
body[data-age="1"] .dock{box-shadow:inset 0 0 0 3px #D99A3D,inset 0 3px 0 4px rgba(255,226,160,.18),0 6px 0 rgba(0,0,0,.3),0 0 22px rgba(79,243,255,.2)}
body[data-age="1"] .res{box-shadow:inset 0 0 0 2px #B07A45,inset 0 -2px 0 2px rgba(79,243,255,.3),0 4px 0 rgba(0,0,0,.3)}
body[data-age="1"] .rb .disc{background:radial-gradient(circle at 35% 30%,#A0744C,#4A2E1C 72%)}
body[data-age="2"] .panel{--pbg:radial-gradient(120% 60% at 20% 10%,#fff 0,#fff0 60%),linear-gradient(170deg,#0000 40%,#C9C2B414 41%,#0000 43%),linear-gradient(#FFFDF8,#ECE3D0);
  box-shadow:inset 0 0 0 4px #E2B54A,inset 0 0 0 6px #FFF6D8,inset 0 0 0 8px #9C7A22,0 10px 0 rgba(0,0,0,.3),0 0 40px rgba(242,193,78,.3)}
body[data-age="2"] .panel h2{background:linear-gradient(#3F66C8,#1B2B6A);box-shadow:inset 0 0 0 2px #F2C14E,inset 0 -3px 0 3px rgba(242,193,78,.45),0 4px 0 rgba(0,0,0,.25),0 0 16px rgba(242,193,78,.4)}
body[data-age="2"] .dock,body[data-age="2"] .res{background:linear-gradient(#2E428A,#141E4C)}
body[data-age="2"] .dock{box-shadow:inset 0 0 0 3px #F2C14E,inset 0 3px 0 4px rgba(255,255,255,.12),0 6px 0 rgba(0,0,0,.3),0 0 22px rgba(242,193,78,.3)}
body[data-age="2"] .res{box-shadow:inset 0 0 0 2px #E2B54A,inset 0 -2px 0 2px rgba(255,236,170,.25),0 4px 0 rgba(0,0,0,.3)}
body[data-age="2"] .rb .disc{background:radial-gradient(circle at 35% 30%,#F7F3EA,#B9AE98 72%);box-shadow:inset 0 0 0 3px #F2C14E,inset 0 0 0 5px #1E1A26,inset 0 0 10px 4px rgba(242,193,78,.5),0 4px 0 rgba(0,0,0,.3)}
body[data-age="3"] .panel{--pbg:repeating-linear-gradient(90deg,#ffffff30 0 1px,#0000 1px 28px),repeating-linear-gradient(0deg,#ffffff30 0 1px,#0000 1px 28px),linear-gradient(#EEF3F8,#C7D3E1);
  box-shadow:inset 0 0 0 4px #7E8A9E,inset 0 0 0 6px #4FF3FF,inset 0 0 0 8px #2A3448,inset 0 0 22px rgba(79,243,255,.35),0 10px 0 rgba(0,0,0,.3),0 0 40px rgba(79,243,255,.35)}
body[data-age="3"] .panel h2{background:linear-gradient(#4A5670,#141A28);box-shadow:inset 0 0 0 2px #7E8A9E,inset 0 -3px 0 3px rgba(79,243,255,.8),0 4px 0 rgba(0,0,0,.25),0 0 20px rgba(79,243,255,.55)}
body[data-age="3"] .dock,body[data-age="3"] .res{background:linear-gradient(#3E4A60,#12171F)}
body[data-age="3"] .dock{box-shadow:inset 0 0 0 3px #4FF3FF,inset 0 3px 0 4px rgba(255,255,255,.1),0 6px 0 rgba(0,0,0,.3),0 0 26px rgba(79,243,255,.45)}
body[data-age="3"] .res{box-shadow:inset 0 0 0 2px #4FF3FF,inset 0 -2px 0 2px rgba(79,243,255,.25),0 4px 0 rgba(0,0,0,.3),0 0 12px rgba(79,243,255,.3)}
body[data-age="3"] .rb .disc{background:radial-gradient(circle at 35% 30%,#7E8A9E,#1A2130 72%);box-shadow:inset 0 0 0 3px #4FF3FF,inset 0 0 0 5px #1E1A26,inset 0 0 14px 5px rgba(79,243,255,.55),0 4px 0 rgba(0,0,0,.3)}
body[data-age="4"]{--stud:radial-gradient(circle,#FFE7A0 0 2px,#FF8A2A 2.5px 4px,#E8B23A 4.5px 6px,#2E2838 6.5px 7px,transparent 7.5px)}
body[data-age="4"] .panel{--pbg:radial-gradient(90% 40% at 50% 0,#FFF4E0,#0000 70%),linear-gradient(#F6EFE6,#E4D6CC);
  box-shadow:inset 0 0 0 4px #2E2838,inset 0 0 0 6px #E8B23A,inset 0 0 0 8px #8A1A2E,inset 0 0 22px rgba(255,138,42,.3),0 10px 0 rgba(0,0,0,.3),0 0 40px rgba(255,138,42,.35)}
body[data-age="4"] .panel h2{background:linear-gradient(#C8344A,#6E1022);box-shadow:inset 0 0 0 2px #E8B23A,inset 0 -3px 0 3px rgba(255,138,42,.6),0 4px 0 rgba(0,0,0,.25),0 0 18px rgba(255,138,42,.5)}
body[data-age="4"] .dock,body[data-age="4"] .res{background:linear-gradient(#4A4058,#1E1826)}
body[data-age="4"] .dock{box-shadow:inset 0 0 0 3px #E8B23A,inset 0 3px 0 4px rgba(255,138,42,.15),0 6px 0 rgba(0,0,0,.3),0 0 26px rgba(255,138,42,.4)}
body[data-age="4"] .res{box-shadow:inset 0 0 0 2px #E8B23A,inset 0 -2px 0 2px rgba(255,138,42,.3),0 4px 0 rgba(0,0,0,.3)}
body[data-age="4"] .rb .disc{background:radial-gradient(circle at 35% 30%,#6A5A7A,#1E1826 72%);box-shadow:inset 0 0 0 3px #E8B23A,inset 0 0 0 5px #1E1A26,inset 0 0 14px 5px rgba(255,138,42,.5),0 4px 0 rgba(0,0,0,.3)}
/* bouncier panels */
.buyrow{display:flex;align-items:center;gap:12px;padding:10px;border-radius:14px;background:#fffc;border:3px solid #9FB3C8;font-size:15px}.buyrow svg{width:54px;height:54px}.buyrow b.bn{font-size:22px;font-family:"Lilita One",sans-serif}
.waiver{display:flex;gap:10px;align-items:flex-start;margin:14px 2px;font:800 13.5px/1.4 Nunito,system-ui,sans-serif;cursor:pointer}.waiver input{width:20px;height:20px;flex:none;margin-top:1px}
#paygo{width:100%}
.clgrid{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px}@media(max-width:700px){.clgrid{grid-template-columns:repeat(3,minmax(0,1fr))}}
.clcard{position:relative;display:flex;flex-direction:column;align-items:center;gap:2px;padding:10px 6px;border-radius:16px;background:linear-gradient(var(--pc),var(--pd));border:3px solid var(--ink);color:#fff;cursor:pointer;box-shadow:0 4px 0 rgba(0,0,0,.25);transition:transform .15s}
.clcard>svg:first-child{width:min(70px,100%);height:auto}.clcard b{font-size:16px}.clcard small{font-size:11px;opacity:.9;text-align:center;line-height:1.2;min-height:26px}
.clcard.sel{transform:translateY(-4px);box-shadow:0 0 0 4px #FFE15A,0 8px 0 rgba(0,0,0,.25)}.clgoods{display:flex;gap:1px;margin-top:4px;background:#fff8;border-radius:10px;padding:2px}.clgoods svg{width:20px;height:20px}
.clcur{position:absolute;top:-8px;right:-6px;font-size:11px;background:#3E9B1F;border-radius:8px;padding:1px 6px;border:2px solid var(--ink)}
.cldet{margin-top:12px;padding:12px 14px;border-radius:16px;background:#fffc;border:3px solid var(--pc);font:700 15px/1.4 Nunito,system-ui,sans-serif;color:#2B3446}.cldet p{margin:0 0 8px}.cldet p b{font-weight:800;color:#1E2738}.cldet p b::before{content:'★ ';color:var(--pc)}@media (max-height:520px){#p-calling #clbox>.desc{font-size:12.5px;margin:-8px 0 8px!important;line-height:1.3}.clcard{padding:5px 4px;border-radius:13px}.clcard>svg:first-child{width:46px}.clcard b{font-size:14px}.clcard small{font-size:10px;min-height:0}.clgoods{margin-top:2px}.clgoods svg{width:15px;height:15px}.cldet{margin-top:8px;padding:7px 10px;font-size:13px;line-height:1.3}.cldet p{margin:0 0 4px}.cldet .btn.big{padding:6px;font-size:16px;min-height:0}}.cldet .btn{width:100%}
.ord.patron{background:linear-gradient(90deg,color-mix(in srgb,var(--pc,#56627A) 30%,#fff),#fff);border:3px solid var(--pc,#56627A);display:flex;align-items:center;gap:10px}
.ord.patron .pport svg{width:58px;height:58px}.ord.patron .pinfo{flex:1}.ord.patron .pinfo b{font-size:16px;font-family:'Lilita One',sans-serif;color:var(--pd,#1E1A26)}.ord.patron.none{justify-content:space-between}
.charm{grid-column:1/-1;display:flex;flex-direction:column;gap:2px;padding:10px 14px;border-radius:14px;background:linear-gradient(#2B3556,#161C30);color:#FFE7A0;font-size:18px;border:3px solid var(--ink)}
.charm small{font-size:13px;color:#CFE6FF;font-family:inherit}
.spray{animation:spray 1.2s ease-in-out infinite}@keyframes spray{50%{opacity:.5}}
.lgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.lday{position:relative;display:flex;flex-direction:column;align-items:center;gap:2px;padding:8px 4px 6px;border-radius:14px;background:#fffc;border:3px solid #9FB3C8;font-size:13px;text-align:center}
.lday svg{width:38px;height:38px}.lday b{font-size:15px}.lday.got{opacity:.55}.lday.got::after{content:"✔";position:absolute;top:2px;right:6px;color:#3E9B1F;font-size:18px}
.lday.now{border-color:#F29A1E;background:linear-gradient(#FFF6D8,#FFE39A);box-shadow:0 0 0 3px #FFE7A0,0 0 18px #F2C14E;animation:lpulse 1.4s ease-in-out infinite}@keyframes lpulse{50%{transform:scale(1.05)}}
.lday.d7{grid-column:span 2;flex-direction:row;justify-content:center;gap:8px}.lday.d7 svg{width:46px;height:46px}
.lfoot{display:flex;flex-direction:column;align-items:center;gap:8px;margin-top:14px}.lfoot .btn{min-width:180px}
.evhead{display:flex;align-items:center;gap:12px;padding:12px;border-radius:16px;background:var(--evbg,linear-gradient(#2B3556,#161C30));color:#fff;border:3px solid var(--ink);margin-bottom:12px}
.evhead svg{width:56px;height:56px;flex:none}.evhead .evt{flex:1;font-size:14px;line-height:1.3;color:#DDEBFF}.evhead .evt b{display:block;font-size:20px;color:#FFE7A0}
.evtok{display:flex;flex-direction:column;align-items:center;font-size:24px;color:#FFE7A0}.evtok small{font-size:12px;color:#CFE6FF}
.evtrack{position:relative;height:16px;margin:30px 18px 52px;border-radius:9px;background:#1E1A2633;border:3px solid var(--ink)}.evtrack>i{position:absolute;left:0;top:0;bottom:0;border-radius:6px;background:linear-gradient(90deg,#FFD23F,#F29A1E)}
.evm{position:absolute;top:50%;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center}.evm .mb{width:40px;height:40px;border-radius:50%;background:#fff;border:3px solid var(--ink);display:grid;place-items:center}.evm .mb svg{width:28px;height:28px}
.evm small{position:absolute;top:44px;font-size:12px;white-space:nowrap}.evm.got .mb{background:#B8E986}.evm.ready .mb{background:#FFE39A;box-shadow:0 0 12px #F2C14E;cursor:pointer;animation:lpulse 1s infinite}
.evm .mb .n{position:absolute;right:-6px;bottom:-4px;font-size:12px;background:var(--ink);color:#fff;border-radius:8px;padding:0 4px}
.evsec{font-size:17px;margin:6px 0 8px}
/* game text with the ink ring is always light, like everywhere else (dark letters in a dark ring read as black blobs) */
.evm small.t3,.evsec.t3,#p-login b.t3{color:#fff;letter-spacing:.02em}.evhow{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:12px}.evhow span{padding:4px 10px;border-radius:10px;background:#fffc;border:2px solid #9FB3C8;font-size:13px}
.evshop{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:10px}.evitem{display:flex;flex-direction:column;align-items:center;gap:4px;padding:10px;border-radius:14px;background:#fffc;border:3px solid #9FB3C8;text-align:center;font-size:13px}
.evitem .art{width:90px;height:80px}.evitem .art svg{width:100%;height:100%}.evitem .btn{min-width:0;width:100%;padding:6px}
.xmap{position:relative;height:clamp(300px,46vh,430px);border-radius:18px;overflow:hidden;border:3px solid var(--ink);background:radial-gradient(60% 40% at 50% 110%,#fff8,#0000),linear-gradient(#5FA8E8,#BFE3FF)}
.xmap svg.routes{position:absolute;inset:0;width:100%;height:100%}
.xisl{position:absolute;transform:translate(-50%,-60%);display:flex;flex-direction:column;align-items:center;cursor:pointer;transition:transform .2s}.xisl:hover{transform:translate(-50%,-64%)}
.xisl svg{width:clamp(66px,10vw,96px);height:auto;filter:drop-shadow(0 4px 0 #0003);animation:pipbob 4s ease-in-out infinite}.xisl:nth-child(2n) svg{animation-delay:-2s}
.xisl small{font-size:13px;white-space:nowrap;margin-top:-6px;color:#fff;letter-spacing:.02em}.xisl .lockc{display:inline-flex;align-items:center;gap:3px;padding:1px 8px;border-radius:10px;background:#1E1A26CC;color:#fff;font:400 12px 'Lilita One',system-ui;text-shadow:none}.xisl.lock svg{filter:grayscale(1) brightness(.85) drop-shadow(0 4px 0 #0003);opacity:.7}.xisl.sel svg{filter:drop-shadow(0 0 8px #FFE15A) drop-shadow(0 4px 0 #0003)}
.xisl .rel{font-size:11px;color:#fff;background:#1E1A26AA;border-radius:8px;padding:0 5px}
.xship{position:absolute;width:30px;height:30px;transform:translate(-50%,-50%);pointer-events:none;filter:drop-shadow(0 2px 0 #0004)}.xship svg{width:100%;height:100%}
.xhome{position:absolute;left:50%;bottom:4%;transform:translateX(-50%);width:clamp(70px,11vw,100px)}
.xdet{display:flex;gap:12px;margin-top:12px;padding:12px;border-radius:16px;background:#fffc;border:3px solid #9FB3C8;flex-wrap:wrap}
.xtiers{display:grid;grid-template-columns:repeat(3,1fr);gap:5px}.xt{padding:4px 4px 5px;border-radius:12px;background:#fff;border:2px solid #C9D6E4;color:#1E1A26;line-height:1.1}.xt b{display:block;font:400 15px 'Lilita One',system-ui}.xt small{display:block;font:800 10.5px Nunito,system-ui,sans-serif;color:#4A5670}.xt.on{border-color:#2F63D6;background:#E3EEFF;box-shadow:inset 0 0 0 2px #2F63D6}.xt.lock{opacity:.6}
.xdet h3{margin:0 0 4px;font-size:21px;color:#fff;letter-spacing:.02em}.xdet .xd{flex:1 1 220px;font-size:14px;line-height:1.35}.xdet .xc{flex:1 1 200px;display:flex;flex-direction:column;gap:6px}
.xrow{display:flex;flex-wrap:wrap;gap:6px;align-items:center}.xrow .pill{display:inline-flex;align-items:center;gap:3px;padding:2px 8px;border-radius:10px;background:#fff;border:2px solid #C9D6E4;font-size:13px}
.xrow .pill svg{width:22px;height:22px}.xrow .pill.no{border-color:#E8463A;color:#B0243A}
.xcrews{display:flex;gap:8px;margin-top:12px;flex-wrap:wrap}.xcrew{flex:1 1 150px;display:flex;align-items:center;gap:8px;padding:8px 10px;border-radius:14px;background:linear-gradient(#2B3556,#161C30);color:#fff;border:3px solid var(--ink);font-size:13px}
.xcrew svg{width:30px;height:30px;flex:none}.xcrew .btn{margin-left:auto;padding:4px 10px;min-width:0}.xcrew.back{background:linear-gradient(#3E9B1F,#1F5E0E)}
.xloot{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:10px 0}.xloot div{display:flex;flex-direction:column;align-items:center;font-size:13px;padding:6px;border-radius:12px;background:#fffc;border:2px solid #C9D6E4;min-width:64px}.xloot svg{width:36px;height:36px}
.goal{position:absolute;left:50%;top:calc(64px + env(safe-area-inset-top));transform:translateX(-50%);pointer-events:auto;display:flex;align-items:center;gap:8px;max-width:min(560px,70vw);
  padding:6px 14px 6px 8px;border-radius:16px;background:linear-gradient(#FFF6D8,#FFE39A);border:3px solid var(--ink);box-shadow:0 4px 0 rgba(0,0,0,.25);font:800 14px Nunito,system-ui,sans-serif;color:#3A2A10;text-align:left;animation:goalin .4s}
.goal .gi svg{width:28px;height:28px}.goal .gt{flex:1;line-height:1.2}.goal .ga{font:900 22px 'Lilita One';color:#B5781A}.goal:active{transform:translateX(-50%) scale(.97)}
@keyframes goalin{from{opacity:0;transform:translate(-50%,-8px)}}
@media(max-width:700px){.goal{top:calc(144px + env(safe-area-inset-top));left:66px;right:72px;max-width:none;transform:none;font-size:12.5px;padding:5px 10px 5px 6px}.goal:active{transform:scale(.97)}
  body .collectall{bottom:calc(178px + env(safe-area-inset-bottom));width:64px}body .collectall svg{width:28px;height:28px}}
.collectall{position:absolute;right:12px;bottom:calc(112px + env(safe-area-inset-bottom));pointer-events:auto;display:flex;flex-direction:column;align-items:center;width:74px;padding:6px 4px;border-radius:18px;
  background:linear-gradient(#7BD84A,#3E9B1F);border:3px solid var(--ink);box-shadow:0 4px 0 rgba(0,0,0,.3);color:#fff;animation:lpulse 1.6s ease-in-out infinite}
.collectall svg{width:34px;height:34px}.collectall .t3{font-size:16px;margin-top:-6px}.collectall small{font-size:10px;line-height:1.1;text-align:center}
.prof{cursor:pointer;pointer-events:auto}.pnrow{display:flex;align-items:center;gap:6px;min-width:0}.prof .badge.pdot{position:static;flex:none;min-width:22px;height:22px;font-size:13px;padding:0 5px;border-radius:11px}
[data-g]{cursor:pointer}
.ithead{display:flex;align-items:center;gap:12px;padding:10px;border-radius:16px;background:#fffc;border:3px solid #9FB3C8;margin-bottom:10px}.ithead svg{width:64px;height:64px;flex:none}
.ithead b{font:22px 'Lilita One',sans-serif;display:block}.ithead small{font:800 13px Nunito,system-ui,sans-serif;color:#4A4A5A}
.itsec{font:17px 'Lilita One',sans-serif;margin:10px 0 6px}.itrow{display:flex;align-items:center;gap:8px;padding:8px;border-radius:14px;background:#fffc;border:2px solid #C9D6E4;margin-bottom:6px;font:800 13px Nunito,system-ui,sans-serif}
.itrow > svg{width:32px;height:32px;flex:none}.itrow .ing{display:flex;flex-wrap:wrap;gap:2px}.itrow .it svg{width:30px;height:30px}.itrow .nm{flex:1}.itrow .btn{padding:4px 12px;min-width:0}
.itchips{display:flex;flex-wrap:wrap;gap:6px}.itchip{display:flex;align-items:center;gap:4px;padding:3px 8px 3px 3px;border-radius:12px;background:#fff;border:2px solid #C9D6E4;font:800 12.5px Nunito,system-ui,sans-serif;cursor:pointer}.itchip svg{width:26px;height:26px}
.awayrow{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:14px;background:#fffc;border:2px solid #C9D6E4;margin-bottom:6px;font:800 14px Nunito,system-ui,sans-serif}.awayrow svg{width:34px;height:34px;flex:none}.awayrow b{font-family:'Lilita One';font-size:18px}
.qslot{position:relative}.qslot .qx{position:absolute;right:-6px;top:-6px;width:18px;height:18px;border-radius:50%;background:#E8463A;color:#fff;font:800 11px Nunito,system-ui,sans-serif;border:2px solid var(--ink);line-height:13px}
.oslot.queued{opacity:.75;border-style:dashed}
.upb{cursor:pointer}.upb circle{animation:upbob 1.6s ease-in-out infinite}@keyframes upbob{50%{transform:translateY(-3px)}}
body.lowfx .upb circle,body.lowfx .collectall{animation:none}
.pfhead{display:flex;align-items:center;gap:14px;padding:12px;border-radius:18px;background:linear-gradient(var(--pc,#2B3556),var(--pd,#161C30));color:#fff;border:3px solid var(--ink)}
.pfhead svg{width:84px;height:84px;flex:none}.pfhead b{font:26px 'Lilita One';display:block}.pfhead small{font:800 13px Nunito,system-ui,sans-serif;opacity:.9;display:block}
.pfstats{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;margin-top:10px}.pfstat{padding:8px 10px;border-radius:14px;background:#fffc;border:2px solid #C9D6E4;font:800 12.5px Nunito,system-ui,sans-serif}.pfstat b{display:block;font:20px 'Lilita One'}
#gtip{position:fixed;z-index:9999;max-width:280px;padding:8px 11px;border-radius:12px;background:#FFFDF6;border:3px solid #1E1A26;box-shadow:0 4px 0 #0005;font:700 13px Nunito,system-ui,sans-serif;color:#2C3A55;pointer-events:none}#gtip .gth{display:flex;align-items:center;gap:6px;font-size:15px;color:#1E1A26}#gtip .gth svg{width:24px;height:24px}#gtip .gts{margin-top:5px;font-weight:900;color:#1E1A26}#gtip .gtno{color:#C0392B}#gtip .gtok{color:#3E9B1F}#gtip small{display:block;margin-top:5px;color:#5A6B8A}.xneed{cursor:pointer}
.ach{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:14px;background:#fffc;border:2px solid #C9D6E4;margin-bottom:6px}.ach .medal{font-size:26px;width:34px;text-align:center}.ach .at{flex:1;font:800 13px Nunito,system-ui,sans-serif}.ach .at b{font:16px 'Lilita One';display:block}
.ach .qbar{margin-top:4px;position:relative;height:16px}.ach .qbar span{position:absolute;inset:0;text-align:center;font:800 11.5px/16px Nunito,system-ui,sans-serif;color:#fff;text-shadow:0 0 2px #1E1A26,0 1px 0 #1E1A26,1px 0 0 #1E1A26,-1px 0 0 #1E1A26}.ach .btn{min-width:0;padding:4px 12px}.achintro{margin:0 0 8px;font:700 13.5px Nunito,system-ui,sans-serif;color:#2C3A55}.ach .stg{font:800 11.5px Nunito,system-ui,sans-serif;color:#5A6B8A;margin-left:4px}.ach .ado{display:block;font:700 13px Nunito,system-ui,sans-serif;color:#2C3A55;margin-top:1px}.ach.ready{border-color:#E8B23A;background:#FFF8E1}.ach.done{opacity:.75}.arw{display:flex;flex-direction:column;align-items:center;gap:3px;min-width:96px;font:800 12px Nunito,system-ui,sans-serif;color:#2C3A55;text-align:center}.arw small{font-size:11px;color:#5A6B8A}.arw svg{width:16px;height:16px;vertical-align:-3px}.adone{font-size:24px;color:#3E9B1F;width:40px;text-align:center}
.aset{padding:8px 10px;border-radius:14px;background:#fffc;border:2px solid #C9D6E4;margin-bottom:6px}.aset .ah{display:flex;justify-content:space-between;align-items:center;font:15px 'Lilita One'}.aset .ai{display:flex;flex-wrap:wrap;gap:4px;margin-top:4px}
.aset .ai svg{width:36px;height:36px}.aset .ai .unseen svg{filter:brightness(0) opacity(.25)}.aset.lock{opacity:.55}.aset .btn{min-width:0;padding:3px 10px}
.panel.on{animation:panelin .42s cubic-bezier(.2,1.5,.4,1)}@keyframes panelin{from{transform:translate(-50%,-44%) scale(.82)}to{transform:translate(-50%,-50%) scale(1)}}
</style>
<div id="sky"><i class="sky-day"></i><i class="sky-night"></i></div>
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
  </g>
  <g class="stars">%STARS%</g>
  <g class="sun"><circle cx="640" cy="-380" r="300" fill="url(#sunG)"/><circle cx="640" cy="-380" r="64" fill="#FFF8D6"/></g>
  <g class="moon"><circle cx="-650" cy="-420" r="62" fill="url(#moonG)"/><circle cx="-670" cy="-432" r="12" fill="#D6DCFF" opacity=".7"/><circle cx="-632" cy="-400" r="8" fill="#D6DCFF" opacity=".6"/></g>
  %AURORA% %FAR% %CLOUDS_BACK% %BIRDS% %NEIGHBOUR%
  <g class="whale-run" opacity=".9"><g class="whale-bob">
    <g transform="scale(.8)"><path d="M-92,0 C-84,-36 18,-42 70,-15 C86,-7 98,-6 110,-15 L118,-34 L126,-13 L146,-22 L132,0 L124,9 C110,6 96,8 70,17 C18,36 -72,31 -92,0 Z" fill="#5C7DB8" stroke="#22304F" stroke-width="3.5" stroke-linejoin="round"/>
    <path d="M-86,7 C-60,27 20,29 66,15 C30,20 -40,18 -86,7 Z" fill="#B7CFEC"/><path d="M-70,14 l8,8 M-56,18 l6,8 M-42,20 l5,8" stroke="#8EA8CC" stroke-width="2"/>
    <circle cx="-64" cy="-5" r="3.4" fill="#22304F"/><circle cx="-63" cy="-6" r="1" fill="#fff"/>
    <path d="M-22,18 q8,24 30,26 q-8,-14 -4,-24 Z" fill="#4E6DA6" stroke="#22304F" stroke-width="3" stroke-linejoin="round"/>
    <circle cx="-34" cy="-24" r="3.4" fill="#4FF3FF" class="rglow"/><circle cx="-6" cy="-28" r="3.8" fill="#4FF3FF" class="rglow"/><circle cx="24" cy="-22" r="3.2" fill="#4FF3FF" class="rglow"/><circle cx="50" cy="-13" r="2.6" fill="#4FF3FF" class="rglow"/></g>
    <g class="whale-calf" transform="translate(170,40) scale(.42)"><path d="M-92,0 C-84,-36 18,-42 70,-15 C86,-7 98,-6 110,-15 L118,-34 L126,-13 L146,-22 L132,0 L124,9 C110,6 96,8 70,17 C18,36 -72,31 -92,0 Z" fill="#6E8FC6" stroke="#22304F" stroke-width="6" stroke-linejoin="round"/>
    <path d="M-86,7 C-60,27 20,29 66,15 C30,20 -40,18 -86,7 Z" fill="#C4D9F2"/><circle cx="-64" cy="-5" r="6" fill="#22304F"/><circle cx="-10" cy="-26" r="6" fill="#4FF3FF" class="rglow"/></g>
  </g></g>
  <g class="bob"><g transform="translate(0,-170) scale(.86)" id="colony">%COLONY%<g id="bubbles">%BUBBLES%</g><g id="chips"></g></g></g>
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
.res.bump{animation:resbump .35s ease-out}@keyframes resbump{40%{transform:scale(1.08)}}
.obj.flash{animation:bflash .9s ease-out}@keyframes bflash{20%{filter:brightness(1.8) drop-shadow(0 0 10px #FFE7A0)}100%{filter:none}}
.res.full .fill{background:linear-gradient(90deg,#FF8A80,#E53935)}
.res.full::after{content:attr(data-full);position:absolute;right:10px;bottom:-11px;font:12px 'Lilita One';color:#fff;background:#E53935;border:2px solid #1E1A26;border-radius:8px;padding:0 6px;line-height:15px}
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
.sq small{font-size:13px;position:relative;max-width:74px;white-space:nowrap;overflow:hidden}
.sq:active{transform:translateY(3px)}
.sq.hero{width:104px;height:96px;margin-top:-30px;background:linear-gradient(#FFE27A,#F29A1E);border-radius:24px}
.sq.hero svg{width:78px;height:78px;top:-26px}
.sq.hero small{font-size:18px}
.sq.hero::before{content:"";position:absolute;inset:-9px;border-radius:30px;border:4px solid #FFE27A;opacity:.0;animation:ring 1.8s ease-out infinite}
@keyframes ring{0%{opacity:.9;transform:scale(.92)}100%{opacity:0;transform:scale(1.15)}}
.sq.shop{background:linear-gradient(#D7B6FF,#7B45E0)}
/* Pip */
/* keep the HUD clear of phone notches and the home bar */
.prof,.res-col,.side,.topc,.tipsdd{margin-top:env(safe-area-inset-top,0px)}.prof,.side.l{margin-left:env(safe-area-inset-left,0px)}.res-col,.side.r{margin-right:env(safe-area-inset-right,0px)}
.dock,.pipbox{margin-bottom:env(safe-area-inset-bottom,0px)}
input,textarea{-webkit-user-select:text;user-select:text}
.tutptr{position:fixed;z-index:70;pointer-events:none;width:0;height:0;opacity:0;transition:opacity .25s}.tutptr.on{opacity:1}
.tutptr i{position:absolute;left:-30px;top:-30px;width:60px;height:60px;border-radius:50%;border:4px solid #FFE15A;box-shadow:0 0 14px #FFE15A;animation:tring 1.2s ease-out infinite}
.tutptr span{position:absolute;left:-6px;top:8px;font-size:38px;filter:drop-shadow(0 3px 2px #0008);animation:tfinger 1s ease-in-out infinite}
@keyframes tring{from{transform:scale(.6);opacity:1}to{transform:scale(1.4);opacity:0}}@keyframes tfinger{50%{transform:translateY(10px)}}
.tskip{position:absolute;right:6px;top:-22px;font:12px 'Lilita One';color:#fff;background:#1E1A26AA;border-radius:8px;padding:2px 8px;pointer-events:auto}
.pipbox{position:absolute;left:10px;bottom:118px;display:flex;align-items:flex-end;gap:6px;transition:transform .4s,opacity .4s}
.pipbox.hide{transform:translateX(-140%);opacity:0}
.pip{width:96px;height:96px;filter:drop-shadow(0 4px 0 rgba(0,0,0,.3));animation:pipbob 2.6s ease-in-out infinite}
@keyframes pipbob{50%{transform:translateY(-5px) rotate(-2deg)}}
.say{position:relative;max-width:240px;margin-bottom:46px;padding:10px 14px;border-radius:16px;color:var(--ink);font-size:17px;line-height:1.2;
  background:linear-gradient(var(--parch),var(--parch2));border:3px solid var(--ink);box-shadow:0 4px 0 rgba(0,0,0,.25)}
.say::before{content:"";position:absolute;left:-11px;bottom:14px;width:16px;height:16px;background:var(--parch2);border-left:3px solid var(--ink);border-bottom:3px solid var(--ink);transform:rotate(45deg)}
/* toast */
.toast{position:fixed;z-index:9500;left:50%;top:132px;transform:translate(-50%,-20px) scale(.8);opacity:0;padding:10px 22px;border-radius:14px;font-size:20px;white-space:nowrap;pointer-events:none;
  background:linear-gradient(var(--steel1),var(--steel2));border:3px solid var(--ink);box-shadow:inset 0 0 0 2px var(--rune),0 5px 0 rgba(0,0,0,.3),0 0 18px rgba(79,243,255,.4);transition:all .25s cubic-bezier(.2,1.6,.4,1)}
.toast.show{opacity:1;transform:translate(-50%,0) scale(1)}
.toast.gold{background:linear-gradient(#FFE27A,#F29A1E)}.toast.red{background:linear-gradient(var(--red1),var(--red2))}
/* weather: rain and snow layers that slide down on the GPU (transform only) */
.weather{position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity 3s;overflow:hidden}.weather.rain,.weather.snow{opacity:1}
.wsky{position:absolute;inset:0}.rain .wsky{background:rgba(40,58,96,.13)}.snow .wsky{background:rgba(220,235,255,.12)}
.wrot{position:absolute;inset:-20%;transform:rotate(7deg)}.snow .wrot{transform:rotate(4deg)}
.wrot i{position:absolute;left:0;right:0;bottom:0;will-change:transform}
.rain .w1{top:-262px;background:radial-gradient(1px 9px at 14px 14px,rgba(225,238,255,.42),#0000) 0 0/97px 131px;animation:wfall 1.15s linear infinite;--h:262px}
.rain .w2{top:-334px;background:radial-gradient(1px 11px at 50px 40px,rgba(225,238,255,.34),#0000) 0 0/139px 167px;animation:wfall 1.5s linear infinite;--h:334px}
.rain .w3{top:-226px;background:radial-gradient(.8px 7px at 30px 60px,rgba(225,238,255,.28),#0000) 0 0/71px 113px;animation:wfall 1.3s linear infinite;--h:226px}
.snow .w1{top:-212px;background:radial-gradient(circle at 20px 20px,#fff 0 2.4px,#0000 3px) 0 0/61px 53px;animation:wfall 5s linear infinite;--h:212px}
.snow .w2{top:-284px;background:radial-gradient(circle at 40px 30px,#fffd 0 3.2px,#0000 3.8px) 0 0/89px 71px;animation:wfall 7s linear infinite;--h:284px}
.snow .w3{top:-176px;background:radial-gradient(circle at 10px 10px,#fffb 0 1.6px,#0000 2.2px) 0 0/43px 44px;animation:wfall 4s linear infinite;--h:176px}
@keyframes wfall{from{transform:translateY(0)}to{transform:translateY(var(--h))}}
body.lowfx .wrot{display:none}
/* Pip's faces */
.pip .pe{display:none}.pip .pe-norm{display:inline}
[data-mood=happy] .pip .pe-norm,[data-mood=wow] .pip .pe-norm,[data-mood=sleepy] .pip .pe-norm{display:none}
[data-mood=happy] .pip .pe-happy,[data-mood=wow] .pip .pe-wow,[data-mood=sleepy] .pip .pe-sleepy{display:inline}
/* the Jarl on the order board */
.jarl{display:flex;align-items:center;gap:10px;margin:-4px 0 12px}.jarl svg{width:84px;height:84px;flex:none;filter:drop-shadow(0 3px 0 rgba(0,0,0,.25))}
.jsay{position:relative;flex:1;padding:10px 14px;border-radius:14px;background:#fff;border:3px solid var(--ink);font-size:15px;line-height:1.25;box-shadow:0 3px 0 rgba(0,0,0,.2)}
.jsay::before{content:"";position:absolute;left:-12px;top:50%;margin-top:-8px;border:8px solid transparent;border-right:10px solid var(--ink)}
.fly{position:fixed;width:42px;height:42px;z-index:50;pointer-events:none}
.float{position:fixed;z-index:51;font-size:26px;pointer-events:none;animation:floatup 1s ease-out forwards}
@keyframes floatup{to{transform:translateY(-60px);opacity:0}}
</style>
<div class="weather" id="weather"><div class="wsky"></div><div class="wrot"><i class="w1"></i><i class="w2"></i><i class="w3"></i></div></div>
<div class="hud" id="hud">
  <div class="prof" id="prof" role="button">
    <div class="lvl">%LEVELSHIELD%<b class="t" id="lvl">7</b></div>
    <div class="pinfo"><div class="pnrow"><div class="pname t" id="pname">Starvane</div><span class="badge pdot t3" id="pfbadge" style="display:none"></span></div><div class="xp"><i id="xpbar"></i></div></div>
  </div>
  <button class="collectall" id="collectall" hidden>%I_COIN%<span class="t3" id="ca-n">0</span><small class="t3" data-i18n="away.collect_all">Collect all</small></button>
  <div class="topc"><button class="builders" id="builders"><span class="bh">%I_HAMMER%</span><span class="t3"><span data-i18n="ui.builders">Builders</span> <b id="bcount">2/2</b></span></button><button class="tipsb" id="tipsb" hidden aria-label="Tips"><svg viewBox="0 0 40 40" class="bulb"><path d="M20,4 C11,4 6,11 7,18 C8,24 13,26 14,31 H26 C27,26 32,24 33,18 C34,11 29,4 20,4 Z" fill="#FFE45C" stroke="#1E1A26" stroke-width="2.6" stroke-linejoin="round"/><path d="M14,31 H26 V34 Q20,38 14,34 Z" fill="#AFC0D6" stroke="#1E1A26" stroke-width="2.4" stroke-linejoin="round"/><path d="M14,12 Q16,8 20,8" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg><i class="tn t3" id="tipsn"></i></button></div>
  <div class="tipsdd" id="tipsdd" hidden></div>
  <div class="res-col">
    <div class="res gold" id="r-gold" data-full="FULL"><div class="fill" id="f-gold"></div><div class="ic">%I_COIN%</div><span class="t" id="v-gold">0</span></div>
    <div class="res sup" id="r-sup" data-full="FULL"><div class="fill" id="f-sup"></div><div class="ic">%I_CRATE%</div><span class="t" id="v-sup">0</span></div>
    <div class="res gem" id="r-gem"><div class="ic">%I_GEM%</div><span class="t" id="v-gem">0</span><button class="plus t3" data-open="shop">+</button></div>
  </div>
  <div class="side l">
    <button class="rb" data-open="quests"><div class="disc">%I_SCROLL%</div><small class="t3" data-i18n="ui.quests">Quests</small><span class="badge t3" id="qbadge">3</span></button>
    <button class="rb ev" data-open="events"><div class="disc" id="evicon">%I_PUMPKIN%</div><small class="t3" data-i18n="ui.events">Events</small><span class="timer t3" id="evtimer">2d 14h</span></button>
    <button class="rb" data-open="gifts"><div class="disc">%I_GIFT%</div><small class="t3" data-i18n="ui.gifts">Gifts</small><span class="badge t3" id="gbadge">2</span></button>
    <button class="rb" id="editbtn"><div class="disc"><svg viewBox="0 0 64 64"><path d="M32,10 L56,24 L32,38 L8,24Z" fill="#8FD36A" stroke="#1E1A26" stroke-width="3.5" stroke-linejoin="round"/><path d="M8,24 V34 L32,48 L56,34 V24 L32,38Z" fill="#8C7F64" stroke="#1E1A26" stroke-width="3.5" stroke-linejoin="round"/><path d="M32,15 v18 M23,24 h18 M32,15 l-4,4 M32,15 l4,4 M32,33 l-4,-4 M32,33 l4,-4 M23,24 l4,-4 M23,24 l4,4 M41,24 l-4,-4 M41,24 l-4,4" stroke="#1E1A26" stroke-width="3" stroke-linecap="round" fill="none"/><path d="M42,44 l12,-12 l6,6 l-12,12 l-8,2Z" fill="#FFD84A" stroke="#1E1A26" stroke-width="3" stroke-linejoin="round"/></svg></div><small class="t3" data-i18n="edit.button">Edit island</small></button>
  </div>
  <div class="side r">
    <button class="rb" data-open="storage" id="storebtn"><div class="disc">%I_BARN%</div><small class="t3" data-i18n="ui.storage">Storage</small><span class="badge t3" id="sbadge" style="display:none"></span></button>
    <button class="rb" data-open="settings"><div class="disc">%I_GEAR%</div><small class="t3" data-i18n="ui.settings">Settings</small></button>
    <button class="rb" data-open="ally" id="allybtn"><div class="disc">%I_SHIELD%</div><small class="t3" data-i18n="ui.alliance">Alliance</small></button>
    <button class="rb" data-open="market"><div class="disc">%I_MARKET%</div><small class="t3" data-i18n="ui.market">Market</small><span class="badge t3" id="mbadge" style="display:none">0</span></button>
  </div>
  <div class="pipbox hide" id="pipbox">%PIP%<div class="say" id="say" data-i18n="tutorial.collect_hint">Tap the bubbles to collect!</div><button class="tskip" id="tskip" data-i18n="tutorial.skip">Skip</button></div>
  <div class="tutptr" id="tutptr"><i></i><span>👆</span></div>
  <div class="dock">
    <button class="sq" data-open="research">%I_BOOK%<small class="t3" data-i18n="ui.research">Research</small><span class="badge t3" id="rbadge" style="display:none"></span></button>
    <button class="sq" data-open="expeditions" id="expbtn">%I_SHIP%<small class="t3" data-i18n="ui.expeditions">Expeditions</small><span class="badge t3" id="xbadge" style="display:none"></span></button>
    <button class="sq hero" data-open="build">%I_HAMMER%<small class="t" data-i18n="ui.build">Build</small></button>
    <button class="sq" data-open="friends" id="frbtn">%I_PEOPLE%<small class="t3" data-i18n="friends.btn">Friends</small></button>
    <button class="sq shop" data-open="shop">%I_GEM%<small class="t3" data-i18n="ui.shop">Shop</small></button>
  </div>
</div>
<div class="toast t3" id="toast"></div>
<div class="visitbar" id="visitbar"></div>
<div class="behind" id="behind" hidden></div>
<div class="lootpop" id="lootpop" hidden></div>
<div class="editbar" id="editbar"></div>
<div class="elay" id="elay" hidden></div>

<!-- ======================= PANELS ======================= -->
<style>
.veil{position:absolute;inset:0;background:rgba(10,16,40,.45);opacity:0;pointer-events:none;transition:opacity .2s}
.veil.on{opacity:1;pointer-events:auto}
.panel{position:absolute;left:50%;top:50%;width:min(520px,94vw);max-height:calc(var(--apph,100vh) * .84);overflow:auto;transform:translate(-50%,-46%) scale(.9);opacity:0;pointer-events:none;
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
.info{display:flex;gap:14px;align-items:center}.info .txt{flex:1;min-width:0}.info .txt .desc{margin:0 0 8px}
.thumb{width:150px;height:140px;flex:none;border-radius:16px;background:radial-gradient(circle at 50% 40%,#D2ECFF,#6FA6DA);border:3px solid var(--ink);box-shadow:inset 0 0 0 3px #fff8}
.thumb svg{width:100%;height:100%}
.bname{font-size:26px;line-height:1.1}
.stars{display:flex;gap:2px;margin:6px 0}
.stars svg{width:24px;height:24px}.stars .off{filter:grayscale(1) brightness(1.3);opacity:.5}
.desc{font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:15px;line-height:1.35;color:#2B3446}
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
.topc{position:absolute;left:50%;top:12px;transform:translateX(-50%);display:flex;align-items:center;gap:8px;pointer-events:auto}
.tipsb{position:relative;width:42px;height:42px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:linear-gradient(#3A4762,#171E2E);border:3px solid #1E1A26;box-shadow:inset 0 0 0 2px #F6C64A,0 3px 0 rgba(0,0,0,.3)}
.tipsb[hidden]{display:none}.tipsb .bulb{width:28px;height:28px}.tipsb .tn{position:absolute;top:-6px;right:-7px;min-width:20px;height:20px;padding:0 5px;border-radius:10px;background:#E8463A;border:2px solid #1E1A26;font:14px/16px 'Lilita One',system-ui;font-style:normal;color:#fff}
.tipsb.new{animation:tipspulse 1.2s ease-in-out 3}@keyframes tipspulse{50%{transform:scale(1.18)}}.tipsb:active{transform:scale(.92)}
.tipsdd{position:absolute;left:50%;top:62px;transform:translateX(-50%);z-index:30;width:min(460px,90vw);pointer-events:auto;padding:8px;border-radius:18px;background:linear-gradient(#FFF8E4,#F3E2B8);border:3px solid #1E1A26;box-shadow:0 6px 0 rgba(0,0,0,.25),0 12px 30px rgba(0,0,0,.3);animation:ddin .22s ease}
.tipsdd[hidden]{display:none}@keyframes ddin{from{opacity:0;transform:translate(-50%,-8px)}}.tipsdd h4{margin:2px 6px 6px;font:400 17px 'Lilita One',system-ui;color:#5A4410}
.tipsdd button{display:flex;align-items:center;gap:10px;width:100%;padding:7px 10px;margin-top:5px;border-radius:12px;background:#fff;border:2px solid #E2CC94;font:800 14px Nunito,system-ui,sans-serif;color:#2C2410;text-align:left}
.tipsdd button svg{width:28px;height:28px;flex:none}.tipsdd button b{margin-left:auto;font:400 20px 'Lilita One';color:#C98A10}.tipsdd button:active{transform:scale(.98)}
@media (max-height:520px){.topc{top:6px}.tipsdd{top:46px;width:min(420px,70vw);padding:6px}.tipsdd button{padding:5px 8px;margin-top:4px;font-size:13px}.tipsdd button svg{width:24px;height:24px}.tipsb{width:36px;height:36px}.tipsb .bulb{width:24px;height:24px}}
.builders{position:relative;display:flex;align-items:center;gap:6px;height:38px;padding:0 14px 0 6px;border-radius:12px;font-size:17px;
  background:linear-gradient(var(--steel1),var(--steel2));border:3px solid var(--ink);box-shadow:inset 0 0 0 2px #5C7396,0 4px 0 rgba(0,0,0,.3),0 0 12px rgba(79,243,255,.2)}
.builders .bh svg{width:34px;height:34px;display:block}.builders b{font-weight:400;color:var(--rune)}.builders.full b{color:#FF8A80}
.upinfo{margin-top:12px;padding:10px 12px;border-radius:14px;background:#fffb;border:3px solid #9FB3C8;font-size:17px;display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center}
.upinfo .qbar{flex-basis:100%;margin:0}.upinfo span{display:inline-flex;align-items:center;gap:4px}.upinfo svg{width:24px;height:24px}
.upinfo:empty{display:none}
.rws{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}
.chipr{display:inline-flex;align-items:center;gap:3px;padding:1px 8px 1px 3px;border-radius:10px;background:#2C3A55;color:#fff;font-size:15px;border:2px solid var(--ink)}
.chipr svg{width:22px;height:22px}
.q .done{font-size:15px;color:#3E9B1F;white-space:nowrap}
.a2-top{display:flex;gap:12px;align-items:center;margin-bottom:8px}.a2-top .pipa{width:64px;flex:none}.a2-top p{margin:0;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:15px;color:#2C3A55}.a2-perks{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 10px}.a2-perks span{background:#fffb;border:2px solid #9FB3C8;border-radius:12px;padding:4px 10px;font:800 13px Nunito,system-ui,sans-serif;color:#2C3A55}.a2-perks span.gem{background:#F1E8FF;border-color:#9D7BFF}.a2-steps{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:10px}.a2-step{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center;background:#fff;border:3px solid #9FB3C8;border-radius:14px;padding:8px 8px 10px;font:800 14px/1.25 Nunito,system-ui,sans-serif;color:#1E1A26}.a2-step .ic{display:flex;align-items:center;gap:6px}.a2-step .num{width:28px;height:28px;border-radius:50%;background:#2F63D6;color:#fff;display:flex;align-items:center;justify-content:center;font-family:'Lilita One',system-ui,sans-serif;font-size:16px;flex:none;border:2px solid #1E1A26}.a2-step svg{width:34px;height:34px;flex:none}.a2-step b{color:#2F63D6}.a2-btns{display:flex;gap:10px;justify-content:center}.a2-btns .btn{min-height:46px;font-size:18px;padding:4px 18px}
.bprow{display:flex;align-items:center;gap:10px;padding:8px 10px;margin-bottom:8px;border-radius:14px;background:#fffc;border:3px solid #9FB3C8}.bprow.free{border-style:dashed;background:#ffffff80}.bprow .bpi svg{width:34px;height:34px;display:block}.bprow .bpt{flex:1;min-width:0;font:800 13px Nunito,system-ui,sans-serif;color:#4A5670}.bprow .bpt b{display:block;font:400 17px 'Lilita One',system-ui;color:#1E1A26}.bprow .qbar{margin-top:4px;height:8px}.bprow .bpl{font:400 16px 'Lilita One',system-ui;color:#2C3A55;white-space:nowrap}.bprow .btn.mini{min-height:36px;padding:2px 10px;font-size:15px}.bprow .btn.mini svg{width:20px;height:20px}
.fr-hero{border-radius:18px;padding:14px 16px;margin-bottom:12px;color:#fff;text-align:center;background:linear-gradient(160deg,#6B3FD6,#2F63D6 60%,#1C8FB0);border:3px solid #1E1A26;box-shadow:inset 0 -5px 0 #0003}.fr-hero h3{margin:0;font-family:'Lilita One',system-ui,sans-serif;font-weight:400;font-size:24px;text-shadow:0 2px 0 #1E1A26,2px 0 0 #1E1A26,-2px 0 0 #1E1A26,0 -2px 0 #1E1A26}.fr-hero p{margin:6px 0 10px;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:15px}.fr-rw{display:flex;gap:8px;justify-content:center;flex-wrap:wrap}.fr-rw div{background:#fff;color:#1E1A26;border:3px solid #1E1A26;border-radius:14px;padding:6px 10px;display:flex;align-items:center;gap:6px;font-family:'Lilita One',system-ui,sans-serif;font-size:17px}.fr-rw svg{width:30px;height:30px}.fr-rw small{display:block;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:11px;color:#4A5670}.fr-link{display:flex;gap:8px;align-items:center;margin:0 0 12px}.fr-link input{flex:1;min-width:0;height:44px;border-radius:12px;border:3px solid #9FB3C8;padding:0 12px;font:800 15px Nunito,system-ui,sans-serif;color:#1E1A26;background:#fff}.fr-link .btn{min-height:44px;font-size:17px;padding:4px 14px}.fr-ms{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:20px 0 12px;row-gap:20px}.fr-ms>div{position:relative;border-radius:14px;background:#fffb;border:3px solid #9FB3C8;text-align:center;padding:6px 4px 8px;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:12px;color:#2C3A55}.fr-ms>div.got{border-color:#3E9B1F;background:#E6F7D9}.fr-ms svg.frt{width:100%;height:64px;display:block}.fr-ms .frh{height:64px;display:flex;align-items:center;justify-content:center}.fr-ms .frh svg{width:50px;height:50px}.fr-ms b{display:block;font-family:'Lilita One',system-ui,sans-serif;font-weight:400;font-size:15px;color:#1E1A26}.fr-ms .n{position:absolute;top:-10px;left:50%;transform:translateX(-50%);background:#FFD84A;border:2px solid #1E1A26;border-radius:10px;padding:0 8px;font-family:'Lilita One',system-ui,sans-serif;font-size:13px;color:#1E1A26;white-space:nowrap}.fr-ms .got .n{background:#7ED957}.fr-list .gift .st{font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:13px;color:#4A5670}.fr-list .gift .ok{color:#2E7D14}.fr-h{margin:12px 0 6px;font-family:'Lilita One',system-ui,sans-serif;font-size:18px;color:#2C3A55}.fr-note{font-family:Nunito,system-ui,sans-serif;font-weight:700;font-size:13px;color:#4A5670;text-align:center;margin:8px 0 0}.fr-code{display:flex;gap:8px;margin-top:10px}.fr-code input{flex:1;height:40px;border-radius:12px;border:3px solid #9FB3C8;padding:0 10px;font:800 15px Nunito,system-ui,sans-serif;text-transform:uppercase}.fr-code .btn{min-height:40px;font-size:15px;padding:2px 12px}.fr-in{border-radius:14px;padding:8px 12px;margin-bottom:12px;background:#FFF6D6;border:3px solid #E8B23A;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:14px;color:#5A4410;text-align:center}
.gift{display:flex;align-items:center;gap:12px;padding:10px;margin-bottom:10px;border-radius:16px;background:#fffb;border:3px solid #9FB3C8}
.ava{width:48px;height:48px;flex:none;border-radius:50%;display:grid;place-items:center;font-size:22px;color:#fff;border:3px solid var(--ink);box-shadow:inset 0 3px 0 rgba(255,255,255,.35)}
.gift .gt{flex:1;font-size:17px}.gift .gt small{display:block;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:13px;color:#4A5670}
.gift .btn{min-height:44px;font-size:17px;padding:4px 14px}
.gift.gone{animation:giftout .35s ease-in forwards}@keyframes giftout{to{opacity:0;transform:translateX(40px)}}
.empty{text-align:center;font-family:Nunito,system-ui,sans-serif;font-weight:800;color:#4A5670;padding:18px}
.daily{border-radius:16px;padding:10px 10px 4px;margin-bottom:12px;background:linear-gradient(#23304A,#1A2338);border:3px solid var(--ink);box-shadow:inset 0 0 0 2px #4FF3FF55}
.daily .dh{display:flex;justify-content:space-between;align-items:baseline;margin:0 4px 8px;color:#fff}.daily .dh b{font-weight:400;font-size:19px}.daily .dh small{font-family:Nunito,system-ui,sans-serif;font-weight:800;color:#BFFBFF;font-size:13px}
.daily .q{margin-bottom:8px}
.dfoot{display:flex;align-items:center;gap:10px;padding:8px 4px 8px;color:#fff;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:14px}
.dfoot .dtools{display:flex}.dfoot .dtools svg{width:30px;height:30px;margin-right:1px;filter:drop-shadow(0 0 4px #4FF3FF)}
.dfoot .dtxt{flex:1}.dfoot .btn{min-height:40px;font-size:16px;padding:4px 12px}.dfoot .done{color:#8FEA6A}
.lockd2 svg{width:28px;height:28px;opacity:.7}
.qsub{font-weight:400;font-size:19px;color:#fff;margin:4px 4px 8px}
.hardtag{display:inline-block;font-size:12px;padding:1px 7px;border-radius:8px;background:#7B45E0;color:#fff;margin-bottom:2px}
.note{font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:13px;color:#BFD0E8;text-align:center;margin-top:8px}
.capsplit{font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:13px;color:#4A5670;text-align:right;margin:-8px 0 10px}
#drone{transition:transform 1.2s ease-in-out}.rotor{animation:rotor .25s linear infinite}@keyframes rotor{50%{transform:scaleX(.3)}}.rotor{transform-box:fill-box;transform-origin:center}
@keyframes orbit2{to{transform:rotate(360deg)}}
/* Low-effects mode: switched on automatically when a device can't keep a smooth frame rate. Purely decorative motion stops. */
body.lowfx .cloud,body.lowfx .twinkle,body.lowfx .spark,body.lowfx .hover,body.lowfx .orbit2,body.lowfx .ring,body.lowfx .crystal,body.lowfx .glowpulse,
body.lowfx .smoke,body.lowfx .bob,body.lowfx .flicker,body.lowfx .rotor,body.lowfx .clockhand,body.lowfx .aurora *,body.lowfx .birds *{animation:none!important}
body.lowfx.night .rwin,body.lowfx.night .rglow,body.lowfx.night .win{filter:none}@keyframes spark{0%,100%{opacity:1}50%{opacity:.15}}.spark{animation:spark .7s steps(2) infinite}.ring.rev{animation-direction:reverse}.clockhand{animation:orbit2 10s linear infinite}.orbit2{transform-box:fill-box;transform-origin:center;animation:orbit2 6s linear infinite}
.panel.wide{width:min(920px,96vw)}
.knext{font:800 12px Nunito,system-ui,sans-serif;color:#4A5670;margin-left:4px}
.hinfo{position:absolute;left:10px;top:10px;display:grid;place-items:center;width:40px;height:40px;padding:0;border-radius:10px;border:2px solid var(--ink);background:linear-gradient(#5C8CFF,#3A63D6);color:#fff;font:13px 'Lilita One';cursor:pointer;z-index:3}
.hinfo svg{width:28px;height:28px}
#ageup{position:fixed;inset:0;z-index:90;display:flex;align-items:center;justify-content:center;opacity:0;transition:opacity .6s}
#ageup.on{opacity:1}
#ageup .agebg{position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,#2A3A6E 0,#121A33 55%,#070B18 100%)}
#ageup .agecircle{position:absolute;width:min(90vmin,760px);aspect-ratio:1;animation:agespin 30s linear infinite;opacity:.8}
#ageup .agecircle svg{width:100%;height:100%;filter:drop-shadow(0 0 12px #4FF3FF)}
@keyframes agespin{to{transform:rotate(360deg)}}
#ageup .agecard{position:relative;text-align:center;color:#fff;max-width:640px;padding:0 18px}
#ageup .agek{font:16px 'Lilita One';letter-spacing:.3em;color:#BFFBFF;opacity:0;animation:agein .8s .2s forwards}
#ageup .agen{font-family:'Cinzel',Georgia,serif;font-weight:900;font-size:clamp(46px,9vw,92px);line-height:1;color:#FFE7A0;text-shadow:0 0 24px #E8B23A,0 4px 0 #6A4A10;opacity:0;animation:agezoom 1s .35s forwards}
#ageup .ages{font:clamp(22px,3.4vw,32px) 'Lilita One';margin-top:6px;opacity:0;animation:agein .8s .6s forwards}
#ageup .aged{font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:15px;color:#D6E4FF;margin:8px auto 14px;max-width:520px;opacity:0;animation:agein .8s .75s forwards}
#ageup .agerw{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-bottom:16px}
#ageup .arw{width:92px;padding:8px 4px;border-radius:14px;background:linear-gradient(#2E3E6A,#1C2648);border:2px solid #E8B23A;box-shadow:0 0 14px #4FF3FF55;opacity:0;animation:agepop .45s forwards}
#ageup .arw svg{width:38px;height:38px;display:block;margin:0 auto}#ageup .arw b{display:block;font:18px 'Lilita One'}#ageup .arw small{display:block;font:800 11px Nunito,system-ui,sans-serif;color:#BFD0E8;line-height:1.15}
#ageup .btn{font-size:22px;padding:8px 26px;opacity:0;animation:agein .6s 2.2s forwards}
#ageup.flash::after{content:'';position:absolute;inset:0;background:#fff;animation:ageflash 1.2s forwards}
@keyframes ageflash{0%{opacity:0}25%{opacity:1}100%{opacity:0}}
@keyframes agein{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
@keyframes agezoom{from{opacity:0;transform:scale(2.2);filter:blur(8px)}to{opacity:1;transform:none;filter:none}}
@keyframes agepop{from{opacity:0;transform:scale(.4)}70%{transform:scale(1.12)}to{opacity:1;transform:none}}
.rhead{display:flex;justify-content:space-between;align-items:center;margin:4px 2px 8px;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:14px;color:#2C3A55}
.rhead .kn2{display:flex;align-items:center;gap:6px;font-size:18px}.kplus{width:30px;height:30px;border-radius:50%;background:linear-gradient(#FFE27A,#E8A21B);border:2.5px solid #1E1A26;color:#fff;font-size:20px;line-height:22px;padding:0}.kpop{position:absolute;z-index:8;left:16px;top:96px;padding:10px;border-radius:16px;background:#FFF8E6;border:3px solid #1E1A26;box-shadow:0 6px 0 #0004}.kpop[hidden]{display:none}.kbuy{display:flex;align-items:center;flex-wrap:wrap;gap:8px;margin-top:6px}.kbt{display:flex;align-items:center;gap:6px;font:800 13px Nunito,system-ui,sans-serif;color:#2C3A55}.kbt svg{width:26px;height:26px}.kbt b{font:400 17px 'Lilita One',system-ui,sans-serif}.kbuy .btn{min-height:36px;font-size:14px;padding:2px 10px}.kbuy .btn svg{width:18px;height:18px}.rush{display:flex;align-items:center;gap:8px;margin-top:6px;font:800 13px Nunito,system-ui,sans-serif}.rush .btn{min-height:34px;font-size:14px;padding:2px 10px}.jfin{display:inline-flex;align-items:center;gap:2px;margin-left:4px;padding:1px 6px;border-radius:9px;background:linear-gradient(#FFE27A,#E8A21B);border:2px solid #1E1A26;color:#fff;font-size:12px}.jfin svg{width:14px;height:14px}.rhead .kn2 svg{width:30px;height:30px}.rhead b{font-family:'Lilita One';font-weight:400}
.rtree{overflow:auto;border-radius:16px;background:radial-gradient(circle at 30% 20%,#26355A,#141B2E);border:3px solid var(--ink);padding:6px;box-shadow:inset 0 0 18px #4FF3FF33}
.rcanvas{position:relative}.rcanvas svg{position:absolute;left:0;top:0}
.rcanvas path{fill:none;stroke:#4A5C82;stroke-width:4;stroke-dasharray:8 6}.rcanvas path.on{stroke:#4FF3FF;stroke-dasharray:none;filter:drop-shadow(0 0 4px #4FF3FF)}
.rnode{position:absolute;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:2px;padding:6px 6px 4px;border-radius:14px;border:3px solid var(--ink);
  background:linear-gradient(#3A4A6E,#2A3655);color:#fff;cursor:pointer;font-family:'Lilita One';font-size:12px;line-height:1.05;text-align:center;box-shadow:0 3px 0 rgba(0,0,0,.35)}
.rnode .ri{display:block;height:28px;flex:none}.rnode svg{position:static;width:28px;height:28px;margin:0}.rnode .rn2{min-height:28px;display:flex;align-items:center}
.rnode .rbar{position:relative;width:100%;height:12px;border-radius:7px;background:#141B2E;border:2px solid var(--ink);overflow:hidden}
.rnode .rbar i{display:block;height:100%;background:linear-gradient(#BFFBFF,#4FF3FF)}.rnode .rbar em{position:absolute;inset:-2px 0 0;font-style:normal;font-size:10px;line-height:12px;color:#fff;text-shadow:0 1px 0 #000}
.rnode .rok{color:#8FEA6A;font-size:16px}
.rnode.locked{filter:grayscale(.85) brightness(.75)}.rnode.done{background:linear-gradient(#3E8E4A,#286036)}
.rnode.ready{background:linear-gradient(#E8B23A,#B5781A);animation:rpulse 1.2s ease-in-out infinite}.rnode.open{box-shadow:0 0 0 2px #4FF3FF,0 3px 0 rgba(0,0,0,.35)}
.rnode.sel{outline:3px solid #fff;outline-offset:2px}.rnode.side{border-style:dashed}
.rside{position:absolute;top:-9px;right:-6px;font-size:10px;padding:1px 6px;border-radius:8px;background:#7B45E0;color:#fff}
.rdetail .rside{position:static}
@keyframes rpulse{50%{box-shadow:0 0 14px 3px #F6C64A}}
.rdetail{display:flex;align-items:center;gap:12px;margin-top:10px;padding:10px 12px;border-radius:16px;background:#fff9;border:3px solid #9FB3C8;min-height:84px}
.rdetail .rdi svg{width:54px;height:54px}.rdetail .rdt{flex:1}.rdetail .rdt b{font-weight:400;font-size:20px}.rdetail p{margin:2px 0 0;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:14px;color:#2C3A55}
.rdetail .rda{display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end}.rdetail .done{color:#3E9B1F;font-size:18px}.rdetail .lockm{font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:13px;color:#6A3A3A;max-width:220px}
.rdk small{font-family:Nunito,system-ui,sans-serif;font-weight:800;color:#8A4A1A;font-size:12px}
.slotsbar{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:10px}.slotsbar small{font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:12px;color:#4A5670}
.oslot{display:inline-flex;align-items:center;gap:6px;padding:4px 12px;border-radius:12px;border:3px dashed #9FB3C8;font-size:15px;color:#4A5670;min-height:40px}
.oslot.busy{border:3px solid var(--ink);background:#1E1A26;color:#fff}.oslot svg{width:28px;height:28px}.oslot b{font-weight:400}
.rec .rn small svg{width:16px;height:16px;vertical-align:-3px;margin-left:4px}
.rdetail .rdt b.rt{font-family:'Lilita One';color:#1E1A26}.unname{font-family:'Lilita One';color:#1E1A26}
.mstars i{font-style:normal;color:#C8CFDA;font-size:14px}.mstars i.on{color:#F2B21E;text-shadow:0 0 4px #FFD86A}
.note.dark{color:#4A5670}
.unbox{text-align:center;padding-top:10px}.unicon svg{width:90px;height:90px;filter:drop-shadow(0 0 12px #4FF3FF)}.unname{font-size:24px;margin:6px 0}
.unbox p{font-family:Nunito,system-ui,sans-serif;font-weight:800;color:#2C3A55;margin:4px 10px 12px}
.elist{text-align:left;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:15px;color:#2C3A55;margin:8px auto 14px;max-width:340px;padding-left:22px}.elist li{margin:4px 0}
.burst{position:fixed;left:50%;top:45%;z-index:80;pointer-events:none}
.burst i{position:absolute;width:12px;height:12px;border-radius:3px;background:var(--c);animation:burst 1.3s cubic-bezier(.2,.7,.3,1) forwards}
@keyframes burst{from{transform:rotate(var(--a)) translateY(0) scale(1);opacity:1}to{transform:rotate(var(--a)) translateY(calc(-1 * var(--d))) scale(.4) rotate(220deg);opacity:0}}
.mvault{border-radius:14px;padding:8px 10px;margin-bottom:10px;background:radial-gradient(circle at 50% 0,#3B2A6E,#1A1530);border:3px solid var(--ink);box-shadow:inset 0 0 12px #7B45E088,0 0 10px #4FF3FF44;color:#fff}
.mvh{font-size:17px;color:#D9C8FF}.mvrow{display:flex;justify-content:space-around;margin:6px 0}
.mvi{display:flex;align-items:center;gap:4px;font-family:Nunito,system-ui,sans-serif;font-weight:800}.mvi svg{width:32px;height:32px;filter:drop-shadow(0 0 5px #4FF3FF)}.mvi b{font-size:17px}.mvi small{opacity:.7}.mvi.full b{color:#FF8A80}
.mvn{display:block;text-align:center;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:12px;opacity:.8}
.pick.tool{box-shadow:0 0 0 2px #4FF3FF inset}
@media (max-width:640px){.builders{height:32px;font-size:14px}.builders .bh svg{width:26px;height:26px}}
/* build menu & placement */
.panel.wide{width:min(760px,94vw)}
.tabs{display:flex;gap:6px;flex-wrap:wrap;margin:4px 0 12px}
.tab{padding:6px 14px;border-radius:12px;font-size:16px;color:#fff;background:linear-gradient(#8396AE,#56677F);border:3px solid var(--ink);box-shadow:0 3px 0 var(--ink)}
.tab.on{background:linear-gradient(#5D8BD6,#243F86);box-shadow:inset 0 0 0 2px var(--rune),0 3px 0 var(--ink)}
.bgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;max-height:min(56vh,520px);overflow:auto;padding:2px}
/* ---------- friends list, visiting, alliances ---------- */
#p-friends{display:flex;flex-direction:column}#frtabs{margin:0 0 10px;flex:none}
.frm-intro{margin:0 0 8px;text-align:left}
.fradd{display:flex;gap:8px;margin-bottom:10px}.fradd input,.alq input,.alsend input,.alcreate input,.alhall2 input,.alpost select,.alpost input{flex:1;min-width:0;height:44px;border-radius:12px;border:3px solid #9FB3C8;padding:0 12px;font:800 16px Nunito,system-ui,sans-serif;color:#1E2738;background:#fff}
.fradd .btn,.alq .btn,.alsend .btn{min-height:44px;padding:4px 16px;font-size:17px}
.frow{gap:8px}.frow .gt{flex:1;min-width:0}.frow .gt small{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.frow .btn{min-height:40px;padding:4px 12px;font-size:16px}
.frx{width:40px;padding:0!important}.btn.sure{background:linear-gradient(#FF8A5A,#D8342F)!important}
.onl{display:inline-block;width:8px;height:8px;border-radius:50%;background:#3ED35A;border:1.5px solid #1E1A26;margin:0 4px 0 1px;vertical-align:0}
.visitbar{display:none}
body:not(.editing) .editbar{display:none}
body.editing .hud>:not(.toast),body.editing #bubbles,body.editing #chips,body.editing #pipbox,body.editing .behind{display:none!important}
/* see-through extras never catch taps: a tap goes to what is really there (a bush behind a chimney's smoke …) */
#colony .smoke,#colony .spark,#colony .bird,#colony .gshadow,#colony .glowpulse,#colony .hover{pointer-events:none}
.obj.intray{display:none}body.editing .obj:not([data-nat]){cursor:grab}body.editing .obj.elock{opacity:.6}
.obj.lifted{filter:drop-shadow(0 10px 8px rgba(0,0,0,.4)) brightness(1.08)}
#editgrid{fill:none;stroke:#fff;stroke-opacity:.28;stroke-width:1.2;pointer-events:none}
#efoot{fill:rgba(90,220,110,.45);stroke:#2E9A2A;stroke-width:3;pointer-events:none}#efoot.bad{fill:rgba(240,80,70,.45);stroke:#C0241F}
.editbar{position:fixed;left:8px;right:8px;bottom:calc(8px + env(safe-area-inset-bottom));z-index:45;display:flex;align-items:stretch;gap:8px;padding:8px;border-radius:20px;
  background:linear-gradient(#2B3A63,#18213D);border:3px solid #1E1A26;box-shadow:inset 0 0 0 2px #E8B23A,0 6px 0 rgba(0,0,0,.3)}
.editbar.drop{box-shadow:inset 0 0 0 3px #FFD84A,0 0 0 4px #FFD84A88}
.eb{display:flex;flex-direction:column;align-items:center;justify-content:center;min-width:72px;padding:4px 8px!important;line-height:1}.eb span{font-size:22px}.eb small{font:800 12px Nunito,system-ui,sans-serif;color:#fff;margin-top:3px;white-space:nowrap}
.eb.on{box-shadow:inset 0 0 0 3px #FFD84A}
.etray{flex:1;min-width:0;display:flex;align-items:center;gap:6px;overflow-x:auto;padding:2px;border-radius:14px;background:#0004;scrollbar-width:none}.etray.nudge{animation:nudge .5s}@keyframes nudge{25%{transform:translateX(-6px)}75%{transform:translateX(6px)}}
.ehint{padding:0 10px;font:700 13px Nunito,system-ui,sans-serif;color:#DDE8FF}
.eti{flex:none;width:74px;height:64px;border-radius:12px;background:#FFF8E6;border:2.5px solid #1E1A26;display:flex;flex-direction:column;align-items:center;padding:2px}.eti svg{width:60px;height:42px}.eti small{font:800 10px Nunito,system-ui,sans-serif;color:#2C3A55;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:70px}
.elay{position:fixed;right:12px;bottom:calc(96px + env(safe-area-inset-bottom));z-index:46;width:min(380px,92vw);padding:10px 12px;border-radius:18px;background:#FFF8E6;border:3px solid #1E1A26;box-shadow:0 6px 0 #0004;display:flex;flex-direction:column;gap:6px}.elay[hidden]{display:none}
.elay>b{font:400 19px 'Lilita One',system-ui,sans-serif;color:#fff}.elay>small{font:700 12px Nunito,system-ui,sans-serif;color:#4A5670}
.elrow{display:flex;align-items:center;gap:6px;padding:6px 8px;border-radius:12px;background:#fff;border:2px solid #C9D6E4}.elt{flex:1;min-width:0;display:flex;flex-direction:column}.elt b{font:400 16px 'Lilita One',system-ui,sans-serif;color:#1E1A26}.elt small{font:700 11.5px Nunito,system-ui,sans-serif;color:#4A5670}
.elrow .btn{min-height:34px;font-size:13.5px;padding:2px 10px}
@media (max-height:520px){.editbar{padding:5px;gap:5px;border-radius:16px}.eb{min-width:58px;padding:2px 6px!important}.eb span{font-size:18px}.eb small{font-size:10.5px}.eti{width:62px;height:52px}.eti svg{width:50px;height:32px}.elay{bottom:calc(74px + env(safe-area-inset-bottom))}}
.lootpop{position:fixed;inset:0;z-index:70;display:grid;place-items:center;background:rgba(10,14,30,.55);padding:12px}.lootpop[hidden]{display:none}
.lootcard{width:min(560px,94vw);max-height:calc(var(--apph,100vh) - 24px);overflow:auto;padding:14px 18px 16px;border-radius:22px;background:linear-gradient(#FFF8E6,#F3E6C4);border:4px solid #1E1A26;box-shadow:inset 0 0 0 3px #E8B23A,0 10px 0 rgba(0,0,0,.35);text-align:center}
.lootcard h3{margin:0 0 10px;font:400 24px 'Lilita One',system-ui,sans-serif;color:#fff}.lootgrid{display:flex;flex-wrap:wrap;justify-content:center;gap:10px}
.li{width:104px;padding:8px 6px;border-radius:16px;background:#fff;border:3px solid #C9D6E4;display:flex;flex-direction:column;align-items:center;gap:2px;animation:lootin .4s backwards;animation-delay:var(--d)}.li.hi{border-color:#E8B23A;background:#FFF3C9}
.li svg{width:52px;height:52px}.li b{font-size:20px;color:#fff}.li small{font:800 12.5px Nunito,system-ui,sans-serif;color:#2C3A55;line-height:1.15}@keyframes lootin{from{transform:scale(.4);opacity:0}}
.lootnote{margin:10px 0;font:700 13.5px Nunito,system-ui,sans-serif;color:#4A5670}.lootcard .btn{min-width:180px;min-height:48px;font-size:19px}
@media (max-height:520px){.lootcard{padding:8px 12px 10px}.lootcard h3{font-size:19px;margin-bottom:6px}.li{width:86px;padding:5px 4px}.li svg{width:38px;height:38px}.li b{font-size:16px}.lootnote{margin:6px 0;font-size:12px}.lootcard .btn{min-height:40px;font-size:16px}}
#p-prod{width:min(720px,94vw)}.prodnote{margin:-4px 0 10px;font:700 13.5px Nunito,system-ui,sans-serif;color:#2C3A55;text-align:center}
.prodgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.popt{position:relative;display:flex;flex-direction:column;align-items:center;gap:2px;padding:10px 6px 8px;border-radius:16px;background:linear-gradient(#FFFFFF,#EAF2FB);border:3px solid #9FB3C8;box-shadow:0 4px 0 #9FB3C8}
.popt:active{transform:translateY(3px);box-shadow:0 1px 0 #9FB3C8}.popt.last{border-color:#E8B23A;box-shadow:0 4px 0 #E8B23A}
.popt>b{font-size:20px;color:#fff}.popt svg{width:44px;height:44px}.popt .pn{font-size:20px;color:#fff}.popt small{font:800 11.5px Nunito,system-ui,sans-serif;color:#4A5670}
.ptag{position:absolute;top:-10px;right:-6px;padding:2px 8px;border-radius:9px;background:#3E9B1F;color:#fff;font:800 11px Nunito,system-ui,sans-serif;font-style:normal;border:2px solid #1E1A26}.ptag.away{background:#2F63D6}
.bubble.idle .b-in>*:not(.b-zz){display:none}.bubble:not(.idle) .b-zz{display:none}.bubble.idle{cursor:pointer}
@media (max-height:520px){#p-prod{padding-top:58px}.prodnote{font-size:12px;margin:0 0 6px}.prodgrid{gap:6px}.popt{padding:5px 4px 4px;flex-direction:row;flex-wrap:wrap;justify-content:center;column-gap:6px}.popt svg{width:30px;height:30px}.popt>b,.popt .pn{font-size:16px}.popt small{width:100%;text-align:center}}
.bcinfo{position:absolute;top:6px;right:6px;z-index:2;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(#7CC8FF,#2F7FD6);border:2.5px solid #1E1A26;color:#fff;font-size:17px;line-height:1;box-shadow:0 2px 0 #0004}
.bcard{position:relative}
#p-bprev{width:min(780px,94vw)}.bprev{display:grid;grid-template-columns:200px minmax(0,1fr);gap:14px;font:700 14px/1.35 Nunito,system-ui,sans-serif;color:#2C3A55}
.bpart{border-radius:18px;background:radial-gradient(#ffffffcc,#ffffff00 70%);display:grid;place-items:center}.bpart svg{width:100%;height:190px}
.bptx{min-width:0}.bptx p{margin:0 0 6px}.bpdesc{font-size:15px;color:#1E2738}.bptx h4{margin:8px 0 4px;font:400 16px 'Lilita One',system-ui,sans-serif;color:#2C3A55}
.bpchips{display:flex;flex-wrap:wrap;gap:6px;margin:4px 0 6px}.bpchip{display:inline-flex;align-items:center;gap:3px;padding:2px 9px;border-radius:10px;background:#fff;border:2px solid #C9D6E4;font:800 13px Nunito,system-ui,sans-serif}.bpchip.no{border-color:#E8463A;color:#C0241F}.bpchip svg{width:18px;height:18px}
.bplock{color:#C0241F}.bptx p svg{width:20px;height:20px;vertical-align:-4px}
.bpruns{display:grid;grid-template-columns:repeat(3,1fr);gap:5px}.bprun{display:flex;align-items:center;gap:4px;padding:3px 8px;border-radius:10px;background:#fff;border:2px solid #C9D6E4;font:800 13px Nunito,system-ui,sans-serif}.bprun b{min-width:42px}.bprun svg{width:20px;height:20px}
.bprecs{display:flex;flex-wrap:wrap;gap:6px}.bprec{display:flex;align-items:center;gap:4px;padding:3px 8px 3px 4px;border-radius:10px;background:#fff;border:2px solid #C9D6E4}.bprec svg{width:30px;height:30px}.bprec small{font:800 11px/1.2 Nunito,system-ui,sans-serif}.bprec.lk{opacity:.55}
.bpbtns{display:flex;justify-content:flex-end;gap:10px;margin-top:10px}.bpbtns .btn{min-height:46px;font-size:18px;min-width:130px}
@media (max-height:520px){#p-bprev{height:calc(var(--apph,100vh) - 14px - env(safe-area-inset-top) - env(safe-area-inset-bottom));padding-top:58px;display:flex;flex-direction:column}#bpbox2{flex:1;min-height:0;display:flex;flex-direction:column}
  .bprev{flex:1;min-height:0;overflow:auto;grid-template-columns:130px minmax(0,1fr);gap:10px;font-size:12.5px}.bpart svg{height:120px}.bpdesc{font-size:13px}.bptx h4{font-size:14px;margin:5px 0 3px}.bpbtns{margin-top:6px}.bpbtns .btn{min-height:38px;font-size:15px}.bcinfo{width:24px;height:24px;font-size:14px;top:4px;right:4px}}
.vbhelp{display:flex;flex-direction:column;align-items:center;padding:2px 10px;border-radius:12px;background:#0004;font-size:15px;line-height:1.1;white-space:nowrap}.vbhelp small{font:700 11px Nunito,system-ui,sans-serif;color:#FFE9A8}
.obj.helped{filter:drop-shadow(0 0 6px #7CFF8A) drop-shadow(0 0 2px #2E9A2A)}.behind small{font:800 13px Nunito,system-ui,sans-serif;color:#DDE8FF}#r-gold,#r-sup{cursor:pointer}
@media (max-height:520px){.vbhelp{font-size:13px}.vbhelp small{font-size:10px}}
.behind{position:fixed;left:50%;top:calc(4px + env(safe-area-inset-top));transform:translateX(-50%);z-index:60;display:flex;align-items:center;gap:8px;padding:6px 8px 6px 14px;border-radius:16px;background:linear-gradient(#2B3A63,#18213D);border:3px solid #1E1A26;box-shadow:0 5px 0 rgba(0,0,0,.3);color:#fff;font-size:15px;max-width:94vw}.behind[hidden]{display:none}.behind .btn{min-height:36px;font-size:14px;padding:2px 12px}
.hinfo2{position:absolute;left:56px;top:9px;z-index:3;display:flex;align-items:center;gap:6px;height:42px;padding:0 14px 0 8px;border-radius:14px;background:linear-gradient(#5A9BF5,#2F63D6);border:3px solid #1E1A26;box-shadow:inset 0 -4px 0 #0003,0 3px 0 #0004;color:#fff;font-size:15px;white-space:nowrap}.hinfo2 svg{width:28px;height:28px}
@media (max-height:520px){.hinfo2{top:7px;left:50px;height:38px;width:44px;padding:0;justify-content:center}.hinfo2 span{display:none}.hinfo2 svg{width:28px;height:28px}}
body.visiting .hud>:not(.prof):not(.toast){display:none!important}body.visiting #pipbox,body.visiting #tutptr{display:none!important}
body.visiting .visitbar{display:flex;position:fixed;left:50%;bottom:calc(12px + env(safe-area-inset-bottom));transform:translateX(-50%);z-index:40;align-items:center;gap:14px;padding:10px 12px 10px 18px;border-radius:20px;
  background:linear-gradient(#2B3A63,#18213D);border:3px solid #1E1A26;box-shadow:inset 0 0 0 2px #E8B23A,0 6px 0 rgba(0,0,0,.3);color:#fff;max-width:94vw}
.vbt{display:flex;flex-direction:column;min-width:0}.vbt b{font-size:19px;font-weight:400;line-height:1.05;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;max-width:240px}.vbt small{font:700 12.5px Nunito,system-ui,sans-serif;color:#CFE0FF}
.visitbar .btn{min-height:44px;font-size:17px;flex:none}
.neighbour .lbl{font-family:'Lilita One',system-ui,sans-serif}
#p-ally{width:min(980px,96vw);height:min(calc(var(--apph,100vh) - 70px),640px);display:flex;flex-direction:column;overflow:hidden}
#albox{flex:1;min-height:0;display:flex;flex-direction:column;font-family:Nunito,system-ui,sans-serif;font-weight:700}
#albox .empty,#albox .fr-in{margin:auto}
.emb{width:44px;height:50px;flex:none;filter:drop-shadow(0 2px 0 rgba(0,0,0,.25))}.emb.big{width:110px;height:126px}
.tag{font:800 .8em Nunito,system-ui,sans-serif;color:#5A6B8A}
.alfind{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.3fr);gap:14px;flex:1;min-height:0}
.alhero{border-radius:18px;padding:14px 16px;color:#fff;background:linear-gradient(160deg,#6B3FD6,#2F63D6 60%,#1C8FB0);border:3px solid #1E1A26;box-shadow:inset 0 -5px 0 #0003;display:flex;flex-direction:column;overflow:auto}
.alh-emb{display:flex;justify-content:center;gap:4px;margin-bottom:4px}.alh-emb .emb{width:38px;height:44px}.alh-emb .emb:nth-child(2){width:48px;height:56px;margin-top:-6px}
.alhero h3{margin:0 0 6px;text-align:center;font:400 22px 'Lilita One',system-ui,sans-serif}
.alhero ul{margin:0 0 10px;padding-left:20px;font-size:14px;line-height:1.35}.alhero li{margin:2px 0}
.alhero .btn{margin-top:auto}.alcost{display:inline-flex;align-items:center;gap:3px;margin-left:6px;padding:2px 8px;border-radius:10px;background:#0003;font:800 15px Nunito,system-ui,sans-serif}.alcost svg{width:18px;height:18px}
.alsrch{display:flex;flex-direction:column;min-height:0}.alq{display:flex;gap:8px;margin-bottom:8px}
.allist{flex:1;min-height:0;overflow:auto;display:flex;flex-direction:column;gap:8px;padding:2px}
.alrow{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:14px;background:#fffc;border:3px solid #9FB3C8}
.alrt{flex:1;min-width:0;display:flex;flex-direction:column}.alrt b{font:400 18px 'Lilita One',system-ui,sans-serif;color:#1E1A26}.alrt small{font-size:12.5px;color:#4A5670}.alrt em{font-size:12.5px;color:#2C3A55;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.alrow .btn{min-height:42px;font-size:16px;padding:4px 14px}.btn[disabled]{filter:grayscale(.7);opacity:.7}
.alcreate{display:grid;grid-template-columns:200px minmax(0,1fr);gap:16px;flex:1;min-height:0}
.alc-l{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;border-radius:18px;background:radial-gradient(#fff9,#fff0 70%);text-align:center}.alc-n{font:400 22px 'Lilita One',system-ui,sans-serif;word-break:break-word}
.alc-r{display:flex;flex-direction:column;gap:8px;overflow:auto;padding:2px 4px 4px}
.alc-r label,.alhall2 label{display:flex;flex-direction:column;gap:3px;font-size:13px;color:#4A5670}.alnt{display:flex;gap:8px}.alnt label:first-child{flex:1}.alnt .short{flex:0 0 130px}.alc-r label.short input{max-width:140px;text-transform:uppercase}.lab{font-size:13px;color:#4A5670}
.alpick{display:flex;flex-direction:column;gap:6px}.alsyms{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:4px}.alsyms button{border-radius:10px;padding:2px;border:2px solid transparent}.alsyms button.on{border-color:#1E1A26;background:#FFE7A0}.alsyms .emb{width:100%;height:auto;max-height:40px}
.alcols{display:flex;gap:6px}.alcols button{width:30px;height:30px;border-radius:50%;border:3px solid #fff;box-shadow:0 0 0 2px #1E1A26}.alcols button.on{box-shadow:0 0 0 2px #1E1A26,0 0 0 5px #FFD84A}
.alrow2{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
.alseg{display:inline-flex;border:3px solid #1E1A26;border-radius:12px;overflow:hidden}.alseg button{padding:8px 14px;font:800 14px Nunito,system-ui,sans-serif;background:#fff;color:#2C3A55}.alseg button.on{background:#3E9B1F;color:#fff}
.alme{display:flex;align-items:center;gap:8px}.alme small{font-size:13px;color:#4A5670}.alstep{display:flex;align-items:center;gap:6px}.alstep b{min-width:64px;text-align:center;font:400 16px 'Lilita One',system-ui,sans-serif}.alstep .btn{min-height:36px;width:36px;padding:0;font-size:20px}
.alhome{display:flex;flex-direction:column;flex:1;min-height:0}
.alhead{display:flex;align-items:center;gap:12px;margin:-6px 0 6px}.alt{flex:1;min-width:0}.alt b{font:400 21px 'Lilita One',system-ui,sans-serif}.alt small{display:block;font-size:13px;color:#4A5670}
.albar{position:relative;height:16px;border-radius:9px;background:#1E1A2633;border:2px solid #1E1A26;overflow:hidden;margin-top:3px;max-width:420px}.albar i{position:absolute;inset:0 auto 0 0;background:linear-gradient(#FFE27A,#E8A21B)}.albar span{position:relative;display:block;text-align:center;font:800 11px/12px Nunito,system-ui,sans-serif;color:#1E1A26}
.albonus{flex:none;text-align:center;padding:6px 12px;border-radius:14px;background:linear-gradient(#5FD35A,#2E9A2A);border:3px solid #1E1A26;color:#fff;font-size:22px;line-height:1}.albonus small{display:block;font:800 11px Nunito,system-ui,sans-serif;margin-top:2px}
.altabs{margin:0 0 8px;flex:none}.tab .dot{display:inline-grid;place-items:center;min-width:18px;height:18px;border-radius:9px;background:#D8342F;color:#fff;font-size:12px;padding:0 4px}
.albody{flex:1;min-height:0;display:flex;flex-direction:column}
.alsky{position:relative;flex:1;min-height:0;border-radius:18px;border:3px solid #1E1A26;background:linear-gradient(#2A4C8F,#6FA7DA 70%,#BFE1F2);overflow:hidden}
.alsky svg{position:absolute;inset:0;width:100%;height:100%}.alis{cursor:pointer;animation:alb 5s ease-in-out infinite alternate;animation-delay:var(--d)}@keyframes alb{to{transform:translateY(-6px)}}
.alis:hover path,.alis:active path{filter:brightness(1.1)}.alil{font:400 22px 'Lilita One',system-ui,sans-serif;fill:#fff;paint-order:stroke;stroke:#1E1A26;stroke-width:4px}.alis.me .alil{fill:#FFE27A}.alcr{font-size:18px}
.alsky-tip{position:absolute;left:10px;bottom:8px;padding:3px 10px;border-radius:10px;background:#0006;color:#fff;font-size:12.5px}
body.touch .alis{animation:none}
.alchatw{flex:1;min-height:0;display:flex;flex-direction:column;gap:8px}
.alchat{flex:1;min-height:0;overflow:auto;display:flex;flex-direction:column;gap:6px;padding:8px;border-radius:14px;background:#fff8;border:3px solid #9FB3C8}
.almsg{display:flex;align-items:flex-end;gap:6px;max-width:80%}.almsg .ava{width:30px;height:30px;font-size:15px;flex:none}.almsg.me{align-self:flex-end;flex-direction:row-reverse}
.alb{padding:6px 10px;border-radius:14px 14px 14px 4px;background:#fff;border:2px solid #C9D6E4;font-size:15px;color:#1E2738;word-break:break-word}.almsg.me .alb{border-radius:14px 14px 4px 14px;background:#DFF3FF;border-color:#9FCBE8}
.alb small{display:block;font-size:11px;color:#6A7894}
.alsys{align-self:center;max-width:90%;text-align:center;font-size:12.5px;color:#5A4A1E;background:#FFF3C9;border:2px solid #E8C66A;border-radius:10px;padding:3px 10px}
.alsend{display:flex;gap:8px}
.altrade{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:12px;flex:1;min-height:0}
.alpost{display:flex;flex-direction:column;gap:8px;padding:10px 12px;border-radius:16px;background:#fffc;border:3px solid #9FB3C8;overflow:auto}.alpost>b{font:400 18px 'Lilita One',system-ui,sans-serif}
.alpost label{display:flex;align-items:center;gap:8px;font-size:13px;color:#4A5670}.alpost label>.algrow{flex:1;min-width:0}.alpost label{white-space:nowrap}.algrow{display:flex;gap:6px}.algrow input{flex:0 0 58px!important;padding:0 6px!important;text-align:center}
.aloffers{overflow:auto;display:flex;flex-direction:column;gap:8px;padding:2px}
.altr{display:flex;align-items:center;gap:8px;padding:8px 10px;border-radius:14px;background:#fffc;border:3px solid #9FB3C8}.altr.own{border-color:#E8B23A;background:#FFF8E1}
.altt{flex:1;min-width:0}.altt>small{display:block;font-size:12px;color:#4A5670}.altx{display:flex;align-items:center;gap:6px;margin:2px 0}.arr{font-size:18px;color:#5A6B8A}
.algd{display:inline-flex;align-items:center;gap:3px;padding:2px 8px 2px 4px;border-radius:10px;background:#fff;border:2px solid #C9D6E4}.algd svg{width:26px;height:26px}.algd b{font-size:15px}.algd small{font-size:11.5px;color:#4A5670;max-width:90px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.altr .btn{min-height:40px;font-size:15px;padding:4px 12px}
.almem{overflow:auto;display:flex;flex-direction:column;gap:6px;padding:2px}.almem .fr-h{margin:4px 0 0}
.rl{font:800 11px Nunito,system-ui,sans-serif;padding:1px 7px;border-radius:8px;background:#DDE5F0;color:#2C3A55;vertical-align:2px}.rl.leader{background:#FFD84A;color:#1E1A26}.rl.elder{background:#C9B5FF;color:#2A1460}
.frow small svg{width:14px;height:14px;vertical-align:-2px}.alacts{display:flex;gap:4px;flex-wrap:wrap;justify-content:flex-end}.alacts .btn{min-height:34px;padding:2px 10px;font-size:13.5px}.meh{border-color:#E8B23A!important;background:#FFF8E1!important}
.alhall2{overflow:auto;display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:10px;align-content:start;padding:2px}
.alcard{display:flex;flex-direction:column;gap:8px;padding:10px 12px;border-radius:16px;background:#fffc;border:3px solid #9FB3C8}.alcard>b,.alpost>b{font:400 18px 'Lilita One',system-ui,sans-serif;color:#2C3A55}.alcard .btn{min-height:42px;font-size:16px;padding:4px 12px}
.alcard ul{margin:0;padding-left:20px;font-size:14px;line-height:1.45}.alcard>small{font-size:12.5px;color:#4A5670}.alchest svg{width:18px;height:18px;vertical-align:-4px}
.donday{font:800 12px Nunito,system-ui,sans-serif;color:#2C3A55}.aldon{display:flex;gap:6px;flex-wrap:wrap}.aldon .btn{flex:1;min-height:42px;font-size:15px;padding:4px 8px}.aldon svg{width:20px;height:20px}
@media (max-height:520px){
  #p-ally,#p-friends{height:calc(var(--apph,100vh) - 14px - env(safe-area-inset-top) - env(safe-area-inset-bottom));padding-top:64px}
  #p-friends #frbox{flex:1;min-height:0;overflow:auto}
  .alhead{margin:0 0 4px}.alc-r .lab,.alc-r label{font-size:0;gap:0}.alc-r label input{font-size:15px}.alpost .fr-note{display:none}.alpost{gap:6px;padding:8px 10px}.alpost>b{font-size:16px}.alhead .emb{width:34px;height:40px}.alt b{font-size:17px}.alt small{font-size:11.5px}.albar{height:13px}.albar span{font-size:9.5px;line-height:9px}
  .albonus{font-size:17px;padding:4px 8px}.altabs .tab{padding:5px 10px;font-size:14px}.altabs{margin-bottom:5px}
  .alhero{padding:8px 10px}.alhero h3{font-size:17px}.alhero ul{font-size:12px;margin-bottom:6px}.alh-emb{display:none}
  .alrow{padding:5px 8px}.alrow .emb{width:32px;height:38px}.alrt b{font-size:15px}.alrt small,.alrt em{font-size:11px}
  .alcreate{grid-template-columns:130px minmax(0,1fr);gap:10px}.emb.big{width:80px;height:92px}.alc-n{font-size:17px}
  .alsyms .emb{max-height:30px}.alcols button{width:24px;height:24px}
  .fradd input,.alq input,.alsend input,.alcreate input,.alhall2 input,.alpost select,.alpost input{height:38px;font-size:15px}
  .fradd .btn,.alq .btn,.alsend .btn{min-height:38px;font-size:15px}
  .alil{font-size:26px}.alcr{font-size:24px}.alb{font-size:13.5px}.alcard{padding:8px 10px}.alcard ul{font-size:12.5px}
  body.visiting .visitbar{bottom:calc(6px + env(safe-area-inset-bottom));padding:6px 8px 6px 14px}.vbt b{font-size:16px}.visitbar .btn{min-height:38px;font-size:15px}
}
/* the Build window keeps one size on every tab; tabs with more items scroll inside it */
#p-build{width:min(760px,94vw);height:min(calc(var(--apph,100vh) - 70px),620px);display:flex;flex-direction:column;overflow:hidden}#p-build .bgrid{flex:1;min-height:0;max-height:none;align-content:start;overscroll-behavior:contain}@media (max-height:520px){#p-build{height:calc(var(--apph,100vh) - 14px - env(safe-area-inset-top) - env(safe-area-inset-bottom))}}
.bcard{position:relative;display:flex;flex-direction:column;align-items:stretch;text-align:center;padding:8px 8px 10px;border-radius:16px;background:#fffb;border:3px solid #9FB3C8;color:var(--ink);transition:transform .1s}
.bcard:hover{transform:translateY(-2px)}.bcard.off{opacity:.62;filter:grayscale(.5)}
#p-build.short #btabs{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin:0 -2px 6px;padding:2px 2px 6px}#p-build.short #btabs::-webkit-scrollbar{display:none}#p-build.short #btabs .tab{flex:none;font-size:13.5px;padding:4px 11px}#p-build.short .bcard{height:var(--bch,auto);padding:6px 7px 7px}#p-build.short .bcard svg.thumb2{flex:1 1 auto;height:auto;min-height:40px}#p-build.short .bcard .bn{margin-top:2px}
.bcard svg.thumb2{width:100%;height:96px;display:block;border-radius:12px;background:radial-gradient(circle at 50% 40%,#D2ECFF,#6FA6DA)}
.bcard .bn,.bcard .cost{color:#fff}.bcard .cost .no{color:#FF8A80}
.bcard .bn{margin-top:6px;font-size:16px;line-height:1.1;min-height:36px;display:flex;align-items:center;justify-content:center}
.bcard .cost{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;font-size:15px}.bcard .cost span{display:inline-flex;align-items:center;gap:2px}
.bcard .cost svg{width:20px;height:20px}
.bcard .meta{display:flex;justify-content:space-between;margin-top:4px;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:12px;font-weight:700;color:#4A5670}
.bcard .lockt{position:absolute;inset:8px 8px auto 8px;height:96px;display:grid;place-items:center;border-radius:12px;background:rgba(20,26,38,.55);color:#fff;font-size:14px;padding:8px}
.placebar{position:fixed;left:50%;bottom:max(18px,env(safe-area-inset-bottom));transform:translate(-50%,160%);display:flex;align-items:center;gap:12px;padding:10px 12px 10px 18px;
  border-radius:22px;background:linear-gradient(var(--steel1),var(--steel2));border:3px solid var(--ink);box-shadow:inset 0 0 0 2px var(--bronze),0 6px 0 rgba(0,0,0,.3),0 0 20px rgba(79,243,255,.3);
  color:#fff;z-index:30;transition:transform .3s cubic-bezier(.2,1.4,.4,1)}
body.placing .placebar{transform:translate(-50%,0)}
body.placing .dock,body.placing .side,body.placing #pipbox,body.placing .topc,body.placing .tipsdd{opacity:0;pointer-events:none}
.pinfo{display:flex;flex-direction:column;min-width:150px}.pinfo b{font-weight:400;font-size:19px}.pinfo small{font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:12.5px;color:#C9D9EE}
.rbtn{width:58px;height:58px;border-radius:50%;font-size:26px;color:#fff;border:3px solid var(--ink);box-shadow:inset 0 3px 0 rgba(255,255,255,.35),0 4px 0 var(--ink)}
.rbtn:active{transform:translateY(3px);box-shadow:0 1px 0 var(--ink)}
.rbtn.no{background:linear-gradient(var(--red1),var(--red2))}.rbtn.yes{background:linear-gradient(var(--green1),var(--green2))}
.rbtn.yes[disabled]{filter:grayscale(1);opacity:.6}
#ghost{pointer-events:all;cursor:grab;filter:drop-shadow(0 0 6px #fff) drop-shadow(0 0 14px #4FF3FF)}#ghost .gart{opacity:.9}
#ghost .fp{fill:#8FEA6A;fill-opacity:.7;stroke:#fff;stroke-width:4;stroke-dasharray:12 7;animation:orbit 1.2s linear infinite}
#ghost .gbob{animation:hover 1.6s ease-in-out infinite}
#ghost.bad .fp{fill:#FF6B5E}#ghost .arrows{animation:pulse 1.2s ease-in-out infinite alternate}
.obj.moving{opacity:.25}
.scaffold{pointer-events:none}
/* market */
.slots{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.slot{position:relative;min-height:170px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;padding:10px;border-radius:16px;
  background:#fffb;border:3px dashed #9FB3C8;color:var(--ink);text-align:center}
.slot.full{border-style:solid;background:linear-gradient(#FFF8E6,#F3E3BC);border-color:#C9A46A}.slot.offer{border-style:solid;border-color:#5A9BF5;background:linear-gradient(#EEF6FF,#D4E6FF);animation:ofpulse 1.6s ease-in-out infinite}@keyframes ofpulse{50%{box-shadow:0 0 0 4px #5A9BF566}}.slot.offer small{font:800 12px Nunito,system-ui,sans-serif;color:#2C3A55}.slot.offer s{font-size:.75em;opacity:.7}.ofb{display:flex;gap:6px;margin-top:2px}.ofb .btn{min-height:34px;padding:2px 10px;font-size:14px}.mgh{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin:2px 2px 6px}.mgh.fr{margin-top:12px}.mgh b{font-size:17px;color:#fff}.mgh small{font:700 12.5px Nunito,system-ui,sans-serif;color:#2C3A55}
.slot.full.friends{background:linear-gradient(#EEF9EA,#D8F0CC);border-color:#7DBF5E}
.mstore{display:inline-flex;align-items:center;gap:6px;margin-left:10px;font:800 13px Nunito,system-ui,sans-serif;color:#2C3A55}.mstore button{padding:6px 12px;border-radius:12px;border:3px solid #1E1A26;background:#fff;font:800 13.5px Nunito,system-ui,sans-serif;color:#2C3A55}.mstore button.on{background:#3E9B1F;color:#fff}.mstore button[disabled]{opacity:.45}
.mnote{margin:10px 2px 0;font:700 12.5px Nunito,system-ui,sans-serif;color:#2C3A55}.slot.sold{border-style:solid;border-color:#8FEA6A;background:linear-gradient(#F1FFE8,#D5F5C2)}
.slot .addp{font-size:46px;line-height:1;color:#fff}.slot svg{width:56px;height:56px}.slot .qn{font-size:18px}
.slot .pr{display:inline-flex;align-items:center;gap:3px;font-size:17px}.slot .pr svg{width:22px;height:22px}
.slot small{font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:12.5px;font-weight:700;color:#4A5670}
.slot .wd{position:absolute;top:6px;right:6px;width:28px;height:28px;border-radius:50%;font-size:14px;color:#fff;background:linear-gradient(var(--red1),var(--red2));border:2px solid var(--ink)}
.slot.lockd{border-style:solid;background:linear-gradient(#DCE3EC,#BAC6D6)}
.mrow{display:flex;align-items:center;gap:10px;padding:8px 10px;margin-bottom:8px;border-radius:14px;background:#fffb;border:3px solid #9FB3C8}
.mrow .ava{width:42px;height:42px;font-size:18px}.mrow .mt,.slot .qn,.slot .pr{color:#fff}
.mrow .mt small,.slot small{-webkit-text-stroke:0;text-shadow:none}.mrow .gi svg{width:40px;height:40px}.mrow .mt{flex:1;font-size:16px;line-height:1.15}
.mrow .mt small{display:block;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:12.5px;font-weight:700;color:#4A5670}
.mrow .btn{min-height:44px;font-size:16px;padding:2px 12px;gap:4px}.mrow .btn svg{width:22px;height:22px}
.picker{display:grid;grid-template-columns:repeat(auto-fill,minmax(84px,1fr));gap:8px;margin-bottom:12px}
.pick{position:relative;padding:6px 4px;border-radius:12px;background:#fffb;border:3px solid #9FB3C8;color:var(--ink)}.pick.on{border-color:#2B57B8;box-shadow:0 0 0 3px var(--rune)}
.pick svg{width:40px;height:40px;display:block;margin:0 auto}.pick .gc{position:absolute;top:2px;right:6px;font-size:15px;color:#fff}
.pick .gn{font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:11.5px;font-weight:700}
.sellbox{padding:12px;border-radius:16px;background:linear-gradient(#2E3B57,#18203A);color:#fff;border:3px solid var(--ink);box-shadow:inset 0 0 0 2px var(--bronze)}
.stepper{display:flex;align-items:center;gap:10px;justify-content:space-between;margin:6px 0}.stepper .lab3{font-size:17px}
.stepper .ctl{display:flex;align-items:center;gap:8px}.stepper .ctl b{min-width:70px;text-align:center;font-weight:400;font-size:22px;display:inline-flex;align-items:center;gap:4px;justify-content:center}
.stepper .ctl b svg{width:24px;height:24px}
.sb{width:40px;height:40px;border-radius:12px;font-size:22px;color:#fff;background:linear-gradient(#5D8BD6,#243F86);border:3px solid var(--ink);box-shadow:0 3px 0 var(--ink)}
.sb:active{transform:translateY(2px)}
input.prange{width:100%;accent-color:#FFC93C;margin:4px 0}
.fair{display:flex;justify-content:space-between;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:12px;font-weight:700;color:#C9D9EE}
.sellbtns{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:12px}.sellbtns .btn{min-height:50px;font-size:16px;padding:4px 8px;gap:4px}.sellbtns .btn svg{width:22px;height:22px}
.herald-h{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:13px;font-weight:700;color:#4A5670}
.backb{margin-bottom:10px}
/* level decorations */
.lv5{filter:drop-shadow(0 0 3px #FFE7A0) drop-shadow(0 0 7px rgba(255,201,60,.55))}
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
.part .gn{font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:12.5px;font-weight:700;line-height:1.15;min-height:29px;color:#2B3446}
.btn.mini{min-height:34px;padding:2px 10px;font-size:15px;margin-top:4px;gap:3px}.btn.mini svg{width:20px;height:20px}
.okm{margin-top:6px;font-size:20px;color:#8FEA6A}
#p-shop .sec{margin-top:16px}
.kn{display:flex;gap:12px;align-items:flex-start;padding:10px 12px;border-radius:16px;background:#fffb;border:3px solid #9FB3C8}
.kn>svg{width:48px;height:48px;flex:none}.kn .kt{flex:1}.kn small{display:block;margin-top:6px;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:13px;color:#4A5670}
.kn .btn.mini{min-height:40px}.kn .row .t3{font-size:15px}
/* storage */
.cap{display:flex;align-items:center;gap:10px;font-size:17px;margin-bottom:12px}.cap .qbar{flex:1;margin:0}.cap b{font-weight:400}
.sec{margin:12px 0 6px;font-size:18px;color:#35507A}
.goods{display:grid;grid-template-columns:repeat(auto-fill,minmax(92px,1fr));gap:8px}
.good{position:relative;border-radius:14px;padding:8px 4px 6px;text-align:center;background:#fffb;border:3px solid #9FB3C8}
.good svg{width:46px;height:46px;display:block;margin:0 auto 2px}
.good .gn{font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:12.5px;font-weight:700;color:#2B3446;line-height:1.15;min-height:29px}
.good .gc{position:absolute;top:4px;right:6px;font-size:18px;color:#fff}
.good.locked{background:#0000000d;border-style:dashed}.good.locked svg:first-of-type{filter:grayscale(1) brightness(1.2);opacity:.45}
.good .lk{position:absolute;left:50%;top:22px;transform:translateX(-50%);width:26px!important;height:26px!important}
.good .era{display:inline-block;margin-top:2px;font-size:12px;padding:0 6px;border-radius:6px;background:#35507A;color:#fff}
/* craft & orders */
.rec,.ord{display:flex;align-items:center;gap:10px;padding:10px;margin-bottom:10px;border-radius:16px;background:#fffb;border:3px solid #9FB3C8;flex-wrap:wrap}
.rec.locked{opacity:.6;border-style:dashed}
.ing{display:flex;align-items:center;gap:4px;flex-wrap:wrap}
.it{position:relative;display:inline-flex;align-items:center}.it svg{width:38px;height:38px}
.it b{position:absolute;right:-4px;bottom:-4px;font-size:14px;font-weight:400;color:#fff;text-shadow:1.4px 0px 0 var(--ink),-1.4px 0px 0 var(--ink),0px 1.4px 0 var(--ink),0px -1.4px 0 var(--ink),0.99px 0.99px 0 var(--ink),-0.99px 0.99px 0 var(--ink),0.99px -0.99px 0 var(--ink),-0.99px -0.99px 0 var(--ink)}
.it.miss b{color:#FF8A80}
.arrow{font-size:24px;color:#35507A;margin:0 2px}
.rec .rn,.ord .rn{flex:1;min-width:110px;font-size:17px}.rec .rn small,.ord .rn small{display:block;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:13px;color:#4A5670}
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
  .rdetail{flex-wrap:wrap;gap:8px}.rdetail .rdi svg{width:40px;height:40px}.rdetail .rdt{min-width:60%}.rdetail .rda{width:100%;justify-content:center}
}
@media (max-height:520px){
  .dock{transform:translateX(-50%) scale(.68);transform-origin:50% 100%;bottom:4px}
  .side{transform:scale(.72);transform-origin:top left}.side.r{transform-origin:top right;top:150px}.side.l{top:78px}
  .res-col{transform:scale(.75);transform-origin:top right}.prof{transform:scale(.8);transform-origin:top left}
  .pipbox{transform:scale(.72);transform-origin:bottom left}.panel{max-height:calc(var(--apph,100vh) - 14px - env(safe-area-inset-top) - env(safe-area-inset-bottom));padding-top:50px}
}

@media (max-height:520px){#p-research{height:calc(var(--apph,100vh) - 14px - env(safe-area-inset-top) - env(safe-area-inset-bottom));display:flex;flex-direction:column;overflow:hidden;width:min(900px,96vw)}#p-research .rhead{margin:0 2px 6px;font-size:12.5px}#p-research .rbody{flex:1;min-height:0;display:flex;gap:8px}#p-research .rtree{flex:1;overflow:hidden;padding:4px}#p-research .rbody{flex-direction:column;gap:6px}#p-research .rdetail{flex:none;flex-direction:row;align-items:center;margin:0;padding:5px 10px;gap:10px;min-height:0;flex-wrap:nowrap}#p-research .rdetail .rdi svg{width:32px;height:32px}#p-research .rdetail .rdt{min-width:0;flex:1}#p-research .rdetail .rdt b{font-size:16px}#p-research .rdetail p{font-size:11.5px;line-height:1.2;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}#p-research .rdetail .rdk small{font-size:10.5px}#p-research .rdetail .rda{width:auto;flex-wrap:nowrap;justify-content:flex-end}#p-research .rdetail .btn{min-height:38px;font-size:15px;padding:3px 10px}#p-research .rdetail .lockm{max-width:none;font-size:12px}#p-research .rnode{padding:5px 8px;gap:4px 6px;line-height:1.05;flex-direction:row;flex-wrap:wrap;align-items:center;justify-content:flex-start;align-content:center;font-size:13px!important}#p-research .rnode .ri,#p-research .rnode svg{width:22px;height:22px}#p-research .rnode .rn2{min-height:0;flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;text-align:left;font-size:1em}#p-research .rnode .rbar{width:100%;flex:none;height:14px}#p-research .rnode .rbar em{font-size:10.5px;line-height:12px}#p-research .rnode .rok{position:absolute;top:-8px;right:-8px;width:24px;height:24px;border-radius:50%;background:#3E9B1F;border:2px solid #1E1A26;color:#fff;font-size:13px;display:flex;align-items:center;justify-content:center;flex:none}#p-research .rtree{overflow-x:auto;overflow-y:hidden;-webkit-overflow-scrolling:touch;scrollbar-width:none;padding:10px 6px}#p-research .rtree::-webkit-scrollbar{display:none}#p-research .rtw{position:relative;flex:1;min-height:0;display:flex}#p-research .rtw .rtree{flex:1}#p-research .rscr{position:absolute;top:3px;bottom:3px;width:46px;border-radius:0 13px 13px 0;right:3px;background:linear-gradient(90deg,#141B2E00,#141B2Ef0 65%);color:#fff;font:400 34px/1 'Lilita One',system-ui;text-shadow:0 2px 0 #1E1A26;display:none;align-items:center;justify-content:flex-end;padding-right:8px;z-index:3}#p-research .rscr.l{right:auto;left:3px;border-radius:13px 0 0 13px;background:linear-gradient(270deg,#141B2E00,#141B2Ef0 65%);justify-content:flex-start;padding:0 0 0 8px}#p-research .rtw.more .rscr.r,#p-research .rtw.less .rscr.l{display:flex}#p-research{padding-top:60px}#p-research .rhead{position:static;margin:0 4px 5px;font-size:12.5px;color:#2C3A55}#p-research .rhead .kn2{font-size:15px}#p-research .rhead .kn2 svg{width:24px;height:24px}#p-research .rnode .rside{font-size:9px;padding:0 4px}}

@media (max-height:520px){#p-friends{width:min(900px,96vw)}.frc{display:grid;grid-template-columns:1.05fr 1fr;gap:10px;align-items:start}.fr-hero{padding:8px 10px;margin-bottom:8px}.fr-hero h3{font-size:18px}.fr-hero p{font-size:11.5px;margin:3px 0 6px}.fr-rw{gap:5px}.fr-rw div{padding:3px 7px;font-size:14px;border-width:2px;gap:4px}.fr-rw svg{width:22px;height:22px}.fr-rw small{font-size:9.5px}.fr-link{margin-bottom:6px;gap:6px}.fr-link input{height:36px;font-size:12px;padding:0 8px}.fr-link .btn{min-height:36px;font-size:14px;padding:2px 10px}.fr-in{font-size:12px;padding:6px 8px;margin-bottom:6px}.fr-ms{grid-template-columns:repeat(2,1fr);gap:12px 6px;margin:6px 0 4px}.fr-ms>div{padding:8px 3px 4px;font-size:10px;display:flex;flex-direction:column;align-items:center}.fr-ms svg.frt,.fr-ms .frh{height:38px}.fr-ms .frh svg{width:32px;height:32px}.fr-ms b{font-size:12.5px}.fr-ms .n{font-size:11px;top:-9px}.fr-note{font-size:11px;margin:4px 0 0}.fr-h{margin:6px 0 4px;font-size:14px}.fr-code{margin-top:6px}.fr-code input{height:34px}.fr-code .btn{min-height:34px}.fr-list .gift{padding:4px 8px}.pfhead{padding:8px 10px;gap:10px}.pfhead svg{width:56px;height:56px}.pfhead b{font-size:20px}.pfstats{grid-template-columns:repeat(6,1fr);gap:5px;margin-top:6px}.pfstat{padding:4px 6px;font-size:10.5px;line-height:1.15}.pfstat b{font-size:17px}#p-research .rnode .rn2{font-size:1em;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;width:auto;flex:1;min-width:0;text-align:left}}

@media (max-height:520px){#p-expeditions{height:calc(var(--apph,100vh) - 14px - env(safe-area-inset-top) - env(safe-area-inset-bottom));width:min(940px,97vw);display:flex;flex-direction:column;overflow:hidden}#xbox{flex:1;min-height:0;display:grid;grid-template-columns:1.2fr 1fr;grid-template-rows:auto 1fr auto;gap:6px 8px}#xbox .xmap{grid-column:1;grid-row:1/span 3;height:auto;min-height:0}#xbox .xloot,#xbox .xdet,#xbox .xcrews{grid-column:2}#xbox .xloot{margin:0;gap:4px}#xbox .xloot div{min-width:52px;padding:3px;font-size:11px}#xbox .xloot svg{width:26px;height:26px}#xbox .xdet{margin:0;padding:6px 8px;gap:4px;flex-direction:column;flex-wrap:nowrap;overflow:auto;min-height:0}#xbox .xdet .xd{flex:none;font-size:11.5px;line-height:1.25}#xbox .xdet h3{font-size:17px;margin:0}#xbox .xdet .xc{flex:none;gap:4px}#xbox .xdet .xrow{gap:4px;font-size:12px}#xbox .xdet .xrow .pill{font-size:12px;padding:1px 6px}#xbox .xdet .xrow .pill svg{width:18px;height:18px}#xbox .xdet .xrow.find{display:none}#xbox .xdet #xsend{min-height:38px;font-size:16px}#xbox .xt b{font-size:13px}#xbox .xt small{font-size:9.5px}#xbox .xcrews{margin:0;gap:5px}#xbox .xcrew{padding:4px 8px;font-size:11.5px;flex-basis:120px}#xbox .xcrew svg{width:24px;height:24px}.xisl svg{width:clamp(54px,8vw,80px)}.xisl small{font-size:11.5px}}

#p-research{height:min(calc(var(--apph,100vh) - 70px),660px);width:min(1100px,94vw);display:flex;flex-direction:column;overflow:hidden}#p-research .rbody{flex:1;min-height:0;display:flex;flex-direction:column;gap:8px}#p-research .rtw{position:relative;flex:1;min-height:0;display:flex}#p-research .rtree{flex:1;overflow-x:auto;overflow-y:auto;scrollbar-width:none;padding:10px 8px}#p-research .rtree::-webkit-scrollbar{display:none}#p-research .rdetail{flex:none;margin:0}#p-research .rscr{position:absolute;top:3px;bottom:3px;width:52px;right:3px;border-radius:0 13px 13px 0;background:linear-gradient(90deg,#E4CB9300,#7A5530e6 70%);color:#fff;font:400 38px/1 'Lilita One',system-ui;text-shadow:0 2px 0 #1E1A26;display:none;align-items:center;justify-content:flex-end;padding-right:10px;z-index:3}#p-research .rscr.l{right:auto;left:3px;border-radius:13px 0 0 13px;background:linear-gradient(270deg,#E4CB9300,#7A5530e6 70%);justify-content:flex-start;padding:0 0 0 10px}#p-research .rtw.more .rscr.r,#p-research .rtw.less .rscr.l{display:flex}
/* ---- Research, Forge-of-Empires style: a parchment map, picture cards, arrows that turn gold as you go ---- */
#p-research .rtree{background:radial-gradient(circle at 18% 25%,#FFF8E2 0,#0000 38%),radial-gradient(circle at 82% 80%,#FFF3D2 0,#0000 35%),repeating-linear-gradient(0deg,#0000 0 39px,#B8945A1f 39px 40px),repeating-linear-gradient(90deg,#0000 0 39px,#B8945A1f 39px 40px),linear-gradient(#F4E4BE,#E4CB93);
  border:3px solid #6B4A2A;box-shadow:inset 0 0 26px #8A5A3A55}
#p-research .rcanvas path{stroke:#8A5A3A;stroke-width:3.5;stroke-dasharray:7 6;opacity:.75;filter:none}#p-research .rcanvas path.on{stroke:#E8A21B;stroke-dasharray:none;opacity:1;stroke-width:4.5;filter:drop-shadow(0 0 3px #FFD23F)}
#p-research .rnode{flex-direction:row;flex-wrap:nowrap;align-items:center;justify-content:flex-start;gap:8px;padding:6px 8px;text-align:left;color:#1E1A26;background:linear-gradient(#FFFDF6,#F1E3C2);border:3px solid #1E1A26;border-radius:14px;box-shadow:0 4px 0 rgba(0,0,0,.28);font-size:14px!important;line-height:1.1;filter:none;animation:none}
#p-research .rnode .rpic{width:var(--pic,56px);height:var(--pic,56px);flex:none;border-radius:10px;border:2px solid #1E1A26;background:radial-gradient(circle at 50% 38%,#E3F3FF,#8DBBE6);display:flex;align-items:center;justify-content:center;overflow:hidden}
#p-research .rnode .rpic svg{width:86%;height:86%;display:block}#p-research .rnode .rpic svg.rfit{width:100%;height:100%}
#p-research .rnode .rtx{flex:1;min-width:0;display:flex;flex-direction:column;gap:5px}
#p-research .rnode .rn2{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;min-height:0;padding:0;font:400 15px/1.05 'Lilita One',system-ui;color:#1E1A26;text-shadow:none;white-space:normal;text-align:left;flex:none}
#p-research .rnode .rbar{position:relative;width:100%;height:17px;border-radius:9px;background:#5A3F2833;border:2px solid #1E1A26;overflow:hidden;flex:none}
#p-research .rnode .rbar i{position:absolute;left:0;top:0;bottom:0;background:linear-gradient(#7FCBFF,#2F7FD6);border-radius:7px}
#p-research .rnode .rbar em{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:3px;font:400 12px/1 'Lilita One',system-ui;font-style:normal;color:#fff;text-shadow:1px 0 0 #1E1A26,-1px 0 0 #1E1A26,0 1px 0 #1E1A26,0 -1px 0 #1E1A26}
#p-research .rnode .rbar em svg{width:14px;height:14px}
#p-research .rnode .rdone{font:800 12px Nunito,system-ui,sans-serif;color:#2E7D14}
#p-research .rnode.open{border-color:#1E5FB0;box-shadow:0 0 0 3px #4FB8FF,0 4px 0 rgba(0,0,0,.28);animation:rglow 1.8s ease-in-out infinite}@keyframes rglow{50%{box-shadow:0 0 0 5px #4FB8FF99,0 4px 0 rgba(0,0,0,.28)}}
#p-research .rnode.ready{background:linear-gradient(#FFF6CF,#F6CF62);box-shadow:0 0 0 3px #F2A51C,0 4px 0 rgba(0,0,0,.28);animation:rglow2 1.2s ease-in-out infinite}@keyframes rglow2{50%{box-shadow:0 0 0 6px #F2A51Caa,0 4px 0 rgba(0,0,0,.28)}}
#p-research .rnode.ready .rbar i{background:linear-gradient(#FFE27A,#E89A16)}
#p-research .rnode.done{background:linear-gradient(#EEF9E4,#CBE9B4);border-color:#1E1A26}
#p-research .rnode.locked{background:linear-gradient(#EDE6D8,#D6CCB8);filter:grayscale(.75);opacity:.85;box-shadow:0 3px 0 rgba(0,0,0,.2)}#p-research .rnode.locked .rpic{background:#C9CFD8}
#p-research .rnode.sel{outline:3px solid #fff;outline-offset:2px;z-index:2}
#p-research .rnode.side{border-style:dashed}
#p-research .rnode .rbadge{position:absolute;top:-10px;right:-10px;width:26px;height:26px;border-radius:50%;border:2px solid #1E1A26;display:flex;align-items:center;justify-content:center;font:400 15px/1 'Lilita One',system-ui;color:#fff;z-index:1}
#p-research .rnode .rbadge.ok{background:#3E9B1F}#p-research .rnode .rbadge.go{background:#E8463A;animation:bounce 1s ease-in-out infinite}#p-research .rnode .rbadge.lk{background:#8A93A3;font-size:11px}
#p-research .rnode.tiny .rside{display:none}#p-research .rnode.side .rn2::before{content:'✦ ';color:#7B45E0}#p-research .rnode .rside{position:absolute;top:-12px;left:-4px;right:auto;padding:1px 7px;border-radius:8px;background:#7B45E0;color:#fff;font-size:10.5px;border:2px solid #1E1A26}
#p-research .rnode .rok{display:none}#p-research .rnode.tiny{padding:3px 6px;gap:6px}#p-research .rnode.tiny .rtx{gap:2px}#p-research .rnode.tiny .rn2{font-size:12.5px;-webkit-line-clamp:1}#p-research .rnode.tiny .rbar{height:12px;border-width:1.5px}#p-research .rnode.tiny .rbar em{font-size:9.5px}#p-research .rnode.tiny .rbar em svg{display:none}#p-research .rnode.tiny .rdone{font-size:11px}#p-research .rnode.tiny .rbadge{width:20px;height:20px;top:-8px;right:-8px;font-size:12px}
.rgets{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-top:5px}.rgets small{font:800 12px Nunito,system-ui,sans-serif;color:#4A5670}
.rget{display:inline-flex;align-items:center;gap:5px;padding:2px 9px 2px 3px;border-radius:10px;background:#fff;border:2px solid #C9D6E4}.rget svg{width:28px;height:28px;flex:none}.rget b{font:400 13px 'Lilita One',system-ui;color:#1E1A26}
@media (max-height:520px){#p-research{height:calc(var(--apph,100vh) - 14px - env(safe-area-inset-top) - env(safe-area-inset-bottom));width:min(940px,97vw)}#p-research .rnode{font-size:13px!important;gap:7px;padding:5px 7px}#p-research .rnode .rn2{font-size:13.5px;-webkit-line-clamp:1}#p-research .rnode .rbar{height:15px}#p-research .rnode .rtx{gap:4px}
  #p-research .rdetail p{-webkit-line-clamp:1}#p-research .rdetail .rdt{display:flex;flex-wrap:wrap;align-items:center;column-gap:8px;row-gap:2px}#p-research .rdetail .rdt b.rt{order:1}#p-research .rdetail .rdt .rside{order:2}#p-research .rdetail .rgets{order:3;margin:0}#p-research .rdetail .rgets small{display:none}#p-research .rdetail .rdt p{order:4;width:100%;margin:0}#p-research .rdetail .rdk{order:5}#p-research .rdetail{height:62px;overflow:hidden}#p-research .rdetail .rdk:empty{display:none}#p-research .rgets{margin-top:3px;gap:4px}#p-research .rget{padding:1px 7px 1px 2px}#p-research .rget svg{width:22px;height:22px}#p-research .rget b{font-size:11.5px}
  #p-research .rscr{background:linear-gradient(90deg,#E4CB9300,#7A5530e6 70%)}#p-research .rscr.l{background:linear-gradient(270deg,#E4CB9300,#7A5530e6 70%)}}
</style>
<div class="veil" id="veil"></div>
<div class="panel" id="p-building"><h2 class="t3" id="b-title">Building</h2><button class="x" data-close>%I_CLOSE%</button>
  <div class="binfo"><div class="thumb" id="b-thumb"></div>
    <div><div class="bname" id="b-name"></div><div class="stars" id="b-stars"></div><div class="desc" id="b-desc"></div><div class="prod" id="b-prod"></div><div id="b-extra"></div></div></div>
  <div class="upinfo" id="b-upinfo"></div>
  <div class="row"><button class="btn blue" id="b-move"><span class="t3" data-i18n="ui.move">Move</span></button>
    <button class="btn" id="b-up"></button></div>
</div>
<div class="panel" id="p-storage"><h2 class="t3" data-i18n="storage.title">Kingdom Storage</h2><button class="x" data-close>%I_CLOSE%</button>
  <div class="cap"><span data-i18n="storage.space">Space</span><div class="qbar"><i id="capbar"></i></div><b id="captxt"></b></div><div class="capsplit" id="capsplit"></div><div class="supg" id="supg"></div><div id="slist"></div></div>
<div class="panel wide" id="p-research"><h2 class="t3" data-i18n="research.title">Research</h2><button class="x" data-close>%I_CLOSE%</button>
  <div class="rhead"><span class="kn2">%I_BOOK%<b id="r-kn"></b><button class="kplus t3" id="r-kplus" aria-label="Buy Knowledge">+</button></span><span id="r-era"></span></div><div class="kpop" id="r-kpop" hidden></div>
  <div class="rbody"><div class="rtw" id="rtw"><div class="rtree" id="rtree"></div><button class="rscr l" id="rscl" aria-label="Back">‹</button><button class="rscr r" id="rscr" aria-label="More">›</button></div><div class="rdetail" id="rdetail"></div></div></div>
<div class="panel" id="p-unlock"><h2 class="t3" id="un-title"></h2><button class="x" data-close>%I_CLOSE%</button><div class="unbox" id="un-body"></div></div>
<div class="panel wide" id="p-bprev"><h2 class="t3" id="bp-title">Building</h2><button class="x" data-close>%I_CLOSE%</button><div id="bpbox2"></div></div>
<div class="panel" id="p-prod"><h2 class="t3" id="prod-title">Production</h2><button class="hinfo2" data-info>%I_HAMMER%<span class="t3" data-i18n="ui.manage_short">Upgrade · Move</span></button><button class="x" data-close>%I_CLOSE%</button><div id="prodbox"></div></div>
<div class="panel" id="p-craft"><h2 class="t3" id="craft-title">Bakery</h2><button class="hinfo2" data-info>%I_HAMMER%<span class="t3" data-i18n="ui.manage_short">Upgrade · Move</span></button><button class="x" data-close>%I_CLOSE%</button><div id="clist"></div></div>
<div class="panel" id="p-orders"><h2 class="t3" data-i18n="orders.title">Royal Orders</h2><button class="hinfo2" data-info>%I_HAMMER%<span class="t3" data-i18n="ui.manage_short">Upgrade · Move</span></button><button class="x" data-close>%I_CLOSE%</button><div class="jarl"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="46" fill="#2B3556" stroke="#1E1A26" stroke-width="4"/><circle cx="50" cy="50" r="40" fill="#3E4C78"/>
<path d="M14,96 Q16,70 50,66 Q84,70 86,96 Z" fill="#B0243A" stroke="#1E1A26" stroke-width="3.4"/><path d="M20,80 Q34,70 50,72 Q66,70 80,80 Q66,84 50,82 Q34,84 20,80 Z" fill="#E9E2D0" stroke="#1E1A26" stroke-width="2.4"/>
<ellipse cx="50" cy="46" rx="20" ry="22" fill="#F2C9A0" stroke="#1E1A26" stroke-width="3.2"/>
<path d="M30,50 Q30,80 50,84 Q70,80 70,50 Q62,60 50,58 Q38,60 30,50 Z" fill="#D8692E" stroke="#1E1A26" stroke-width="3"/><path d="M44,66 Q50,74 56,66" stroke="#B04E1C" stroke-width="2" fill="none"/>
<path d="M38,56 Q44,52 50,56 Q56,52 62,56 Q56,60 50,58 Q44,60 38,56 Z" fill="#E5803E" stroke="#1E1A26" stroke-width="2"/>
<circle cx="42" cy="44" r="2.6" fill="#1E1A26"/><circle cx="58" cy="44" r="2.6" fill="#1E1A26"/><path d="M37,38 l9,2 M63,38 l-9,2" stroke="#B04E1C" stroke-width="3" stroke-linecap="round"/>
<path d="M28,30 L30,14 L39,24 L50,10 L61,24 L70,14 L72,30 Z" fill="#FFC93C" stroke="#1E1A26" stroke-width="3" stroke-linejoin="round"/><path d="M28,30 H72" stroke="#1E1A26" stroke-width="3"/>
<circle cx="50" cy="22" r="3.4" fill="#4FF3FF" stroke="#1E1A26" stroke-width="1.4"/><circle cx="36" cy="26" r="2" fill="#D8342F"/><circle cx="64" cy="26" r="2" fill="#D8342F"/></svg><div class="jsay" data-i18n="orders.intro">Deliver goods to the crown for gold and XP.</div></div><div id="olist"></div></div>
<div class="panel wide" id="p-build"><h2 class="t3" data-i18n="build.title">Build</h2><button class="x" data-close>%I_CLOSE%</button>
  <div class="tabs" id="btabs"></div><div class="bgrid" id="bgrid"></div></div>
<div class="placebar" id="placebar"><div class="pinfo"><b class="t3" id="pl-name"></b><small id="pl-hint"></small></div>
  <button class="rbtn no" id="pl-no" aria-label="Cancel">✖</button><button class="rbtn yes" id="pl-yes" aria-label="Confirm">✔</button></div>
<div class="panel wide" id="p-market"><h2 class="t3" data-i18n="market.title">Trading Stall</h2><button class="hinfo2" data-info>%I_HAMMER%<span class="t3" data-i18n="ui.manage_short">Upgrade · Move</span></button><button class="x" data-close>%I_CLOSE%</button>
  <div class="tabs" id="mtabs"></div><div id="mbody"></div></div>
<div class="panel" id="p-obs"><h2 class="t3" id="o-title"></h2><button class="x" data-close>%I_CLOSE%</button>
  <div class="info"><div class="thumb" id="o-thumb"></div><div class="txt"><p class="desc" id="o-desc"></p><div class="upinfo" id="o-info"></div></div></div>
  <div class="row" id="o-btns"></div></div>
<div class="panel" id="p-plot"><h2 class="t3" data-i18n="land.title">New land</h2><button class="x" data-close>%I_CLOSE%</button>
  <p class="desc" data-i18n="land.desc" style="text-align:center">A 3×3 plot joins your island. Build on it right away.</p><div class="row" id="plot-btns" style="flex-wrap:wrap"></div></div>
<div class="panel wide" id="p-friends"><h2 class="t3" data-i18n="social.title">Friends</h2><button class="x" data-close>%I_CLOSE%</button><div class="tabs" id="frtabs"></div><div id="frbox"></div></div>
<div class="panel wide" id="p-ally"><h2 class="t3" data-i18n="ally.title">Alliance</h2><button class="x" data-close>%I_CLOSE%</button><div id="albox"></div></div>
<div class="panel" id="p-a2hs"><h2 class="t3" data-i18n="a2hs.title">Play Starvane like an app</h2><button class="x" data-close>%I_CLOSE%</button><div id="a2box"></div></div>
<div class="panel" id="p-builders"><h2 class="t3" data-i18n="ui.builders">Builders</h2><button class="x" data-close>%I_CLOSE%</button><div id="bpbox"></div></div>
<div class="panel" id="p-gifts"><h2 class="t3" data-i18n="gifts.title">Gifts</h2><button class="x" data-close>%I_CLOSE%</button><div id="glist"></div>
  <div class="row"><button class="btn" id="gall"><span class="t3" data-i18n="gifts.collect_all">Collect all</span></button></div></div>
<div class="panel" id="p-login"><h2 class="t3" data-i18n="login.title">Daily Reward</h2><button class="x" data-close>%I_CLOSE%</button><div id="loginbox"></div></div>
<div class="panel wide" id="p-events"><h2 class="t3" id="evtitle">Event</h2><button class="x" data-close>%I_CLOSE%</button><div id="evbox"></div></div>
<div class="panel wide" id="p-expeditions"><h2 class="t3" data-i18n="exp.title">Expeditions</h2><button class="x" data-close>%I_CLOSE%</button><div id="xbox"></div></div>
<div class="panel" id="p-buy"><h2 class="t3" data-i18n="shop.confirm_title">Buy Stargems</h2><button class="x" data-close>%I_CLOSE%</button><div id="buybox"></div></div>
<div class="panel wide" id="p-calling"><h2 class="t3" data-i18n="callings.title">Choose your Profession</h2><button class="x" data-close>%I_CLOSE%</button><div id="clbox"></div></div>
<div class="panel" id="p-item"><h2 class="t3" data-i18n="item.title">Item</h2><button class="x" data-close>%I_CLOSE%</button><div id="itembox"></div></div>
<div class="panel" id="p-away"><h2 class="t3" data-i18n="away.title">Welcome back!</h2><button class="x" data-close>%I_CLOSE%</button><div id="awaybox"></div></div>
<div class="panel wide" id="p-profile"><h2 class="t3" data-i18n="profile.title">Your Kingdom</h2><button class="x" data-close>%I_CLOSE%</button><div class="tabs" id="pftabs"></div><div id="pfbox"></div></div>
<div class="panel" id="p-quests"><h2 class="t3" data-i18n="quests.title">Quests</h2><button class="x" data-close>%I_CLOSE%</button><div id="qlist"></div></div>
<div class="panel" id="p-shop"><h2 class="t3" data-i18n="shop.title">Stargem Shop</h2><button class="x" data-close>%I_CLOSE%</button><div class="packs" id="packs"></div>
  <div class="sec" data-i18n="shop.vault_parts">Vault parts</div><div class="parts" id="vparts"></div></div>
<div class="panel" id="p-settings"><h2 class="t3" data-i18n="ui.settings">Settings</h2><button class="x" data-close>%I_CLOSE%</button>
  <div class="set"><div class="lab">%I_GLOBE%<span data-i18n="ui.language">Language</span></div><div class="seg" id="langs">
    <button class="btn on" data-lang="en"><span class="t3">EN</span></button><button class="btn" data-lang="de"><span class="t3">DE</span></button><button class="btn" data-lang="es"><span class="t3">ES</span></button></div></div>
  <div class="set"><div class="lab">%I_MOON%<span id="dnlabel" data-i18n="ui.night_mode">Night</span></div><div class="seg">
    <button class="btn on" id="dayb">%I_SUN%</button><button class="btn" id="nightb">%I_MOON%</button></div></div>
  <div class="legal" style="margin:0 0 8px"><a href="/privacy.html" target="_blank" data-i18n="legal.privacy">Privacy</a> · <a href="/terms.html" target="_blank" data-i18n="legal.terms">Terms</a> · <a href="/imprint.html" target="_blank" data-i18n="legal.imprint">Imprint</a></div>
  <div class="set"><div class="lab">%I_STAR%<span data-i18n="callings.label">Profession</span>: <b id="clname"></b></div><div class="seg"><button class="btn gold" id="clchange"><span class="t3" data-i18n="callings.change">Change</span></button></div></div>
  <div class="set"><div class="lab">%I_BOOK%<span data-i18n="trailer.label">Story</span></div><div class="seg"><button class="btn blue" id="replayintro"><span class="t3" data-i18n="trailer.replay">Watch intro</span></button></div></div>
  <div class="set"><div class="lab">%I_PEOPLE%<span id="acct"></span></div><div class="seg"><button class="btn blue" id="logout"><span class="t3" data-i18n="auth.logout">Log out</span></button></div></div>
  <div class="set"><div class="lab">%I_GEAR%<span data-i18n="ui.effects">Effects</span></div><div class="seg"><button class="btn" data-fx="full"><span class="t3" data-i18n="ui.fx_full">Full</span></button><button class="btn" data-fx="low"><span class="t3" data-i18n="ui.fx_low">Light</span></button></div></div>
  <div class="set" id="fsrow"><div class="lab">%I_EXPAND%<span data-i18n="screen.full">Full screen</span></div><div class="seg"><button class="btn" data-fs="on"><span class="t3" data-i18n="ui.on">ON</span></button><button class="btn" data-fs="off"><span class="t3" data-i18n="ui.off">OFF</span></button><button class="btn blue" id="fshow" hidden><span class="t3" data-i18n="screen.how">How?</span></button></div></div>
  <div class="set" id="a2row"><div class="lab">%I_STAR%<span data-i18n="a2hs.settings">Home screen</span></div><div class="seg"><button class="btn blue" id="a2open"><span class="t3" data-i18n="a2hs.add">Add to Home Screen</span></button></div></div>
  <div class="set"><div class="lab">%I_SOUND%<span data-i18n="ui.sound">Sound</span></div><div class="seg"><button class="btn" data-snd="on"><span class="t3" data-i18n="ui.on">ON</span></button><button class="btn" data-snd="off"><span class="t3" data-i18n="ui.off">OFF</span></button></div></div>
  <div class="set"><div class="lab">%I_SOUND%<span data-i18n="ui.music">Music</span></div><div class="seg"><button class="btn" data-mus="on"><span class="t3" data-i18n="ui.on">ON</span></button><button class="btn" data-mus="off"><span class="t3" data-i18n="ui.off">OFF</span></button></div></div>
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
.load{position:relative;width:min(440px,78vw);margin-top:26px}
.splart{position:relative;width:min(300px,60vw);height:clamp(140px,28vh,300px);margin-top:6px}.spisl{width:100%;height:100%;animation:pipbob 3.4s ease-in-out infinite}
.spwhale{position:absolute;width:90px;top:8%;left:0;opacity:.85;animation:spwhale 9s linear infinite}@keyframes spwhale{from{transform:translateX(320px)}to{transform:translateX(-140px)}}
.ldpip{position:absolute;top:-40px;left:0;width:44px;height:44px;transform:translateX(-50%);pointer-events:none}.ldpip .pip{width:44px;height:44px}
.splash.auth-on .splart{display:none}
.bar{position:relative;height:30px;border-radius:16px;background:linear-gradient(var(--steel2),var(--steel1));border:3.5px solid var(--ink);
  box-shadow:inset 0 0 0 2.5px var(--bronze),0 0 18px rgba(79,243,255,.35),0 5px 0 rgba(0,0,0,.35);overflow:hidden}
.bar i{position:absolute;left:4px;top:4px;bottom:4px;width:0;border-radius:10px;background:linear-gradient(#DFFFFF,#4FF3FF 55%,#0FA3C4);
  box-shadow:inset 0 2px 0 rgba(255,255,255,.6)}
.bar i::after{content:"";position:absolute;inset:0;border-radius:10px;background:repeating-linear-gradient(-45deg,rgba(255,255,255,.28) 0 10px,transparent 10px 20px);
  background-size:28px 100%;animation:stripes .8s linear infinite}
@keyframes stripes{to{background-position:28px 0}}
.bar b{position:absolute;inset:0;display:grid;place-items:center;font-weight:400;font-size:16px}
/* sign-in: a game window over the blurred island */
.splash.auth-on{background:rgba(6,12,38,.42);-webkit-backdrop-filter:blur(7px) saturate(1.1);backdrop-filter:blur(7px) saturate(1.1);justify-content:flex-start;padding-top:max(3vh,14px);overflow:auto}
.splash.auth-on .halo,.splash.auth-on .aur2,.splash.auth-on::before{display:none}
.splash.auth-on .vane{width:48px;height:48px}.splash.auth-on .logo{font-size:clamp(40px,7vw,72px)}.splash.auth-on .logo-rule{width:min(380px,70vw);margin:2px 0}
.splash.auth-on .sub{font-size:clamp(16px,2.2vw,22px)}
.auth{position:relative;display:none;width:min(420px,92vw);margin-top:34px;padding:40px 20px 16px;border-radius:24px;text-align:center;color:var(--ink);
  background:linear-gradient(var(--parch),var(--parch2));border:4px solid var(--ink);
  box-shadow:inset 0 0 0 4px #9FD9E8,inset 0 0 0 6px #fff8,0 10px 0 rgba(0,0,0,.3),0 0 40px rgba(79,243,255,.25);animation:authin .45s cubic-bezier(.2,1.4,.4,1)}
@keyframes authin{from{opacity:0;transform:translateY(20px) scale(.94)}}
.splash.auth-on .load{display:none}.splash.auth-on .auth{display:block}
.plate{position:absolute;left:50%;top:-22px;transform:translateX(-50%);margin:0;padding:8px 30px 11px;font-weight:400;font-size:24px;color:#fff;white-space:nowrap;
  background:linear-gradient(#4A5C82,#1B2440);border:4px solid var(--ink);border-radius:14px 14px 22px 22px;
  box-shadow:inset 0 0 0 2px var(--bronze),inset 0 -3px 0 3px rgba(79,243,255,.55),0 4px 0 rgba(0,0,0,.25)}
.greet{display:flex;align-items:center;gap:10px;margin:0 0 14px;text-align:left}
.greet .pip{width:70px;height:70px;flex:none}
.bubble2{position:relative;flex:1;padding:9px 12px;border-radius:14px;background:#fff;border:3px solid var(--ink);font-size:16px;line-height:1.2;box-shadow:0 3px 0 rgba(0,0,0,.2)}
.bubble2::before{content:"";position:absolute;left:-10px;top:50%;margin-top:-7px;width:13px;height:13px;background:#fff;border-left:3px solid var(--ink);border-bottom:3px solid var(--ink);transform:rotate(45deg)}
.sso[hidden]{display:none}
.sso{display:block;width:100%;min-height:50px;margin-bottom:10px;padding:0 16px;border-radius:14px;font-size:18px;color:var(--ink);
  background:linear-gradient(#FFFFFF,#E6EDF5);border:3px solid var(--ink);box-shadow:inset 0 -4px 0 rgba(0,0,0,.08),0 4px 0 var(--ink);transition:transform .1s,filter .15s}
.sso:hover{filter:brightness(1.03)}.sso:active{transform:translateY(3px);box-shadow:0 1px 0 var(--ink)}
.sso:focus-visible,.btn:focus-visible{outline:3px solid var(--rune);outline-offset:2px}
.or{display:flex;align-items:center;gap:10px;margin:4px 0 10px;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:13px;font-weight:700;color:#4A5670}
.or i{flex:1;height:2px;background:#9FB3C8;border-radius:1px}
.remember{display:flex;align-items:center;justify-content:center;gap:10px;margin:12px 0 2px;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-weight:700;font-size:14.5px;cursor:pointer;color:#2B3446}
.remember input{position:absolute;opacity:0;pointer-events:none}
.remember .box{width:24px;height:24px;border-radius:7px;border:3px solid var(--ink);background:#fff;display:grid;place-items:center;box-shadow:0 2px 0 var(--ink)}
.remember input:checked+.box{background:linear-gradient(var(--green1),var(--green2))}.remember input:checked+.box::after{content:"✔";color:#fff;font-size:13px}
.remember input:focus-visible+.box{outline:3px solid var(--rune)}
.demo{display:none;position:relative;margin-top:14px;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:12px;color:#B9C9E2;opacity:.8}
.splash.auth-on .demo{display:block}.splash.server .demo{display:none}
.fld{display:block;width:100%;height:50px;margin-bottom:10px;padding:0 14px;border-radius:14px;border:3px solid var(--ink);background:#fff;font:800 16px Nunito,system-ui,sans-serif;color:var(--ink);
  box-shadow:inset 0 3px 0 rgba(0,0,0,.07);outline:none}
.fld:focus{box-shadow:0 0 0 3px var(--rune)}
.linkbtn.small{font-size:13px;margin-top:4px}.legal{margin-top:10px;text-align:center;font:800 12px Nunito,system-ui,sans-serif;color:#5A5A6A}.legal a{color:#2B57B8}
.anote{font:800 14px Nunito,system-ui,sans-serif;text-align:center;margin:4px 0 10px;color:#3A3A4A}.anote.ok{color:#2E7D1A}
.linkbtn{display:block;margin:8px auto 0;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-weight:700;font-size:14.5px;color:#2B57B8;text-decoration:underline}
.guestl{color:#4A5670;font-size:13.5px;margin-top:6px}
.lab2{display:block;text-align:left;margin:4px 2px 6px;font-size:16px;color:#2B3446}
.namerow.at{position:relative}.atsign{position:absolute;left:14px;top:50%;transform:translateY(-50%);font-size:22px;color:#4A5670;pointer-events:none}
.namerow.at input{padding-left:36px}
.hint{display:block;text-align:left;margin:6px 2px 12px;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:12.5px;font-weight:700;color:#4A5670}
.hint.ok{color:#23A05A}.hint.bad{color:#C9271F}
#a-name .err{margin-top:8px}
.nsub{margin:0 0 14px;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:14.5px;line-height:1.4;color:#2B3446}
.namerow{display:flex;gap:8px}
.namerow input{flex:1;min-width:0;height:54px;padding:0 14px;border-radius:14px;border:3px solid var(--ink);font-family:"Lilita One",system-ui,sans-serif;font-size:24px;color:var(--ink);
  background:#fff;box-shadow:inset 0 3px 0 rgba(0,0,0,.08);outline:none}
.namerow input:focus{box-shadow:0 0 0 3px var(--rune)}
.dice{width:54px;height:54px;border-radius:14px;font-size:26px;background:linear-gradient(#FFE27A,#F29A1E);border:3px solid var(--ink);box-shadow:0 4px 0 var(--ink)}
.dice:active{transform:translateY(3px)}
.err{display:block;min-height:18px;margin:6px 0 6px;font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:13px;font-weight:700;color:#C9271F}
.btn.big{width:100%;min-height:54px;font-size:21px}
.tip{position:relative;margin-top:14px;text-align:center;font-size:17px;min-height:24px;opacity:.95;transition:opacity .3s}
</style>
<!-- ======================= POLISH: clearer, softer, friendlier controls ======================= -->
<style>
[hidden]{display:none!important}
/* while Pip runs the tutorial, nothing else calls for attention */
body.tut .badge,body.tut .tipsb,body.tut .tipsdd,body.tut #collectall,body.tut #evtimer{visibility:hidden!important}
/* every control answers a touch at once: a quick press-down, a soft lift on hover, no grey tap flash */
:is(.btn,.tab,.x,.rb,.sq,.collectall,.builders,.goal,.plus,.prof,.bcard,.tr-skip){touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.btn{transition:transform .08s ease,box-shadow .08s ease,filter .15s}
.btn:active:not(:disabled){transform:translateY(3px);box-shadow:inset 0 3px 0 rgba(255,255,255,.35),inset 0 -2px 0 rgba(0,0,0,.2),0 1px 0 var(--ink)}
.btn:disabled{filter:grayscale(.85) brightness(.92);opacity:.85;cursor:not-allowed}
.btn:focus-visible,.tab:focus-visible,.sq:focus-visible,.rb:focus-visible{outline:3px solid #FFE15A;outline-offset:3px}
@media (hover:hover){:is(.btn:not(:disabled),.tab,.x,.plus,.collectall,.builders,.goal):hover{filter:brightness(1.08) saturate(1.05)}
  .rb:hover .disc{transform:translateY(-2px)}.sq:hover{transform:translateY(-3px)}.sq.hero:hover{transform:translateY(-3px) scale(1.03)}}
.sq{transition:transform .12s cubic-bezier(.2,1.6,.4,1),filter .15s}
.sq:active{transform:translateY(3px) scale(.96)}.sq.hero:active{transform:translateY(3px) scale(.95)}
.rb .disc{transition:transform .12s cubic-bezier(.2,1.6,.4,1)}.rb:active .disc{transform:translateY(3px) scale(.92)}
.x{transition:transform .1s}.x:active{transform:scale(.9)}.x::after{content:"";position:absolute;inset:-10px}   /* bigger target than it looks */
.plus{transition:transform .1s}.plus:active{transform:translateY(-50%) scale(.88)}.plus::after{content:"";position:absolute;inset:-8px}
/* labels under the round buttons: one clean style, never cut off */
.rb small{border-radius:10px;padding:1px 8px 2px;box-shadow:0 2px 0 rgba(0,0,0,.25);overflow:visible}
/* resource bars: a real filled gauge behind the number instead of a thin line */
body[data-age] .res .fill{left:6px;top:6px;bottom:6px;height:auto;border-radius:9px;opacity:1;max-width:calc(100% - 12px);
  background:linear-gradient(#FFE89A,#F5B93A 55%,#D98A12);box-shadow:inset 0 -3px 0 rgba(0,0,0,.18);transition:width .6s cubic-bezier(.2,.8,.3,1)}
body[data-age] .res .fill::after{content:"";position:absolute;left:6px;right:6px;top:3px;height:32%;border-radius:6px;background:rgba(255,255,255,.55)}
body[data-age] .res.sup .fill{background:linear-gradient(#D6F8FF,#6FCBEB 55%,#2E8FC0)}
body[data-age] .res.full .fill{background:linear-gradient(#FFB3AC,#F0544A 55%,#C9271F)}
body[data-age] .res .fill{min-width:0}
.res,.rb,.sq,.collectall{isolation:isolate}
.res span{z-index:1}.res .ic{z-index:2}
.res.full::after{z-index:3}
/* the gauge sits in a dark groove so the fill always reads */
body[data-age] .res::before{content:"";position:absolute;left:4px;right:4px;top:4px;bottom:4px;border-radius:10px;background:rgba(10,14,28,.55);box-shadow:inset 0 2px 3px rgba(0,0,0,.5)}
/* profile: name sits on a plate, xp bar gets a shine */
.pname{padding:1px 10px 2px;border-radius:10px;background:rgba(14,20,40,.55);width:max-content;max-width:180px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.xp{height:14px;border-width:2.5px}.xp i{transition:width .8s cubic-bezier(.2,.8,.3,1)}
.xp i::after{content:"";position:absolute;left:4px;right:4px;top:2px;height:35%;border-radius:4px;background:rgba(255,255,255,.55)}
.prof:active .lvl{transform:scale(.94)}.lvl{transition:transform .1s}
/* Collect all: a clear round-cornered button with the number on a badge */
.collectall{width:auto;min-width:84px;flex-direction:row;gap:6px;padding:8px 14px 8px 8px;border-radius:999px;
  background:linear-gradient(#9BE86A,#3FA12A);box-shadow:inset 0 3px 0 rgba(255,255,255,.5),inset 0 -4px 0 rgba(0,0,0,.18),0 4px 0 var(--ink);animation:capulse 2.4s ease-in-out infinite}
.collectall svg{width:34px;height:34px;flex:none}
.collectall small{font-size:15px;line-height:1;white-space:nowrap;text-align:left}
.collectall #ca-n{position:absolute;top:-10px;right:-8px;margin:0;min-width:26px;height:26px;padding:0 7px;border-radius:13px;display:grid;place-items:center;font-size:15px;
  background:linear-gradient(var(--red1),var(--red2));border:2.5px solid var(--ink)}
.collectall:active{transform:translateY(3px) scale(.97);animation:none}
body .collectall{width:auto}
@media (max-width:640px){body .collectall{padding:6px 12px 6px 6px}body .collectall svg{width:30px;height:30px}.collectall small{font-size:13px}}
@media (max-height:520px){body .collectall{right:auto;left:calc(12px + env(safe-area-inset-left));bottom:calc(12px + env(safe-area-inset-bottom))}}
@keyframes capulse{0%,100%{transform:none}50%{transform:scale(1.05)}}
/* builders and the next-goal guide */
.builders{transition:transform .1s}.builders:active{transform:scale(.95)}
.goal{border-radius:999px;padding:6px 16px 6px 8px;box-shadow:0 4px 0 rgba(0,0,0,.25),0 0 0 3px rgba(255,255,255,.35)}
.goal .ga{animation:gonudge 1.4s ease-in-out infinite}@keyframes gonudge{50%{transform:translateX(4px)}}
/* panels: open with a gentle pop, scroll smoothly, keep the title readable */
.panel{transition:opacity .2s ease,transform .25s cubic-bezier(.2,1.3,.4,1);overscroll-behavior:contain;-webkit-overflow-scrolling:touch;scrollbar-width:thin}
.veil{transition:opacity .25s ease;backdrop-filter:blur(1.5px)}
body.touch .veil{backdrop-filter:none}
/* tabs: the chosen one is gold and obvious; on phones the row scrolls instead of stacking three lines high */
.tab{transition:transform .08s,filter .15s;box-shadow:0 3px 0 var(--ink)}
.tab:active{transform:translateY(2px);box-shadow:0 1px 0 var(--ink)}
.tab.on{background:linear-gradient(#FFE98A,#F2A922);color:#3A2408;text-shadow:none;box-shadow:inset 0 2px 0 rgba(255,255,255,.6),0 3px 0 var(--ink)}
.tab.on.t3,.tab.on .t3{text-shadow:0 1px 0 rgba(255,255,255,.6)}
@media (max-width:640px){.tabs{flex-wrap:nowrap;overflow-x:auto;padding:2px 2px 6px;margin:2px -4px 10px;scroll-snap-type:x proximity;scrollbar-width:none}
  .tabs::-webkit-scrollbar{display:none}.tab{flex:none;scroll-snap-align:start}}
/* build cards: dark readable names on the light card, price chips, a lift on tap */
.bcard{transition:transform .12s cubic-bezier(.2,1.6,.4,1),box-shadow .12s;box-shadow:0 3px 0 rgba(30,26,38,.18)}
.bcard:active{transform:scale(.97)}
.bcard .bn{color:var(--ink);text-shadow:none;font-size:17px}
.bcard .cost{color:var(--ink);text-shadow:none}.bcard .cost span{padding:1px 8px 1px 4px;border-radius:999px;background:#fff;border:2px solid #C9D6E4}
.bcard .cost .no{color:#D23A2E}
.bcard .bn.t3,.bcard .cost.t3,.bcard .bn .t3,.bcard .cost .t3{text-shadow:none}
/* toasts slide in softly */
.toast{transition:opacity .25s ease,transform .35s cubic-bezier(.2,1.4,.4,1)}
@media (prefers-reduced-motion:reduce){.collectall,.goal .ga{animation:none}}

/* ---------- first-time explainers: Pip says what a screen or building does and what it can grow into ---------- */
#hint{position:fixed;inset:0;z-index:260;display:flex;align-items:flex-end;justify-content:center;padding:0 12px calc(18px + env(safe-area-inset-bottom));background:rgba(14,20,40,.35);animation:hintbg .2s ease both}
@keyframes hintbg{from{opacity:0}}
.hint-card{position:relative;display:flex;gap:12px;align-items:flex-start;width:min(560px,96vw);padding:16px 18px 16px 12px;background:#FFFBEF;border:4px solid var(--ink);border-radius:22px;
  box-shadow:0 6px 0 var(--ink),0 18px 40px rgba(0,0,0,.4);color:var(--ink);animation:hintin .45s cubic-bezier(.2,1.4,.4,1) both}
@keyframes hintin{from{transform:translateY(60px) scale(.92);opacity:0}}
.hint-card .pip{width:74px;height:74px;flex:none;margin:-34px 0 0 -4px;filter:drop-shadow(0 3px 0 rgba(0,0,0,.2))}
.hint-tx{flex:1;min-width:0}.hint-tx b{display:block;font-size:23px;margin:0 0 4px;color:#2A5FA8;text-shadow:none}
.hint-tx p{margin:0 0 8px;font-size:16px;line-height:1.3}.hint-tx .hint-g{padding:7px 10px;border-radius:12px;background:#EAF4FF;border:2px solid #C9DCF2}
.hint-tx .hint-g::before{content:"★ ";color:#E9A21F}
#hint-ok{float:right;margin-top:2px;padding:8px 22px}
.hintq{position:absolute;left:12px;top:12px;z-index:3;width:34px;height:34px;border-radius:50%;border:3px solid var(--ink);background:linear-gradient(#7CC8FF,#2F7FD6);color:#fff;
  font:20px/1 inherit;box-shadow:0 3px 0 var(--ink);cursor:pointer;padding:0;transition:transform .1s;touch-action:manipulation}
.hintq:active{transform:translateY(2px);box-shadow:0 1px 0 var(--ink)}
@media (max-height:520px){#hint{align-items:center;padding-bottom:8px}.hint-card{padding:12px 14px 12px 10px}.hint-card .pip{width:58px;height:58px;margin-top:-26px}
  .hint-tx b{font-size:19px}.hint-tx p{font-size:14.5px;margin-bottom:6px}}

/* ---------- Clash-style loading screen: full-screen key art, chunky gold logo on a red ribbon, a fat loading bar ---------- */
.splash{justify-content:flex-start;padding:max(14px,env(safe-area-inset-top)) 20px max(18px,env(safe-area-inset-bottom));
  background:radial-gradient(ellipse 120% 90% at 50% 18%,#BFE6FF 0%,#7DBEF0 38%,#3F8EE0 75%,#2A6BC4 100%)}
.splash::before,.splash .aur2,.splash .halo,.splash .splart{display:none}
.ka{position:absolute;inset:0;overflow:hidden;pointer-events:none}
.ka-rays{position:absolute;left:50%;top:22%;width:220vmax;height:220vmax;margin:-110vmax 0 0 -110vmax;opacity:.35;will-change:transform;
  background:repeating-conic-gradient(from 0deg,rgba(255,255,255,.55) 0deg 7deg,rgba(255,255,255,0) 7deg 18deg);
  -webkit-mask:radial-gradient(circle,#000 8%,transparent 46%);mask:radial-gradient(circle,#000 8%,transparent 46%);animation:karays 40s linear infinite}
@keyframes karays{to{transform:rotate(360deg)}}
.ka-art{position:absolute;inset:0;width:100%;height:100%}
.ka-logo{position:relative;display:flex;flex-direction:column;align-items:center;z-index:1;margin-top:1vh}
.ka-logo .vane{width:clamp(54px,8vh,86px);height:clamp(54px,8vh,86px);margin-bottom:-14px;z-index:1;filter:drop-shadow(0 4px 0 #3A1A08) drop-shadow(0 0 18px rgba(255,214,80,.9))}
.logo{font-family:"Lilita One",sans-serif;font-weight:400;font-size:clamp(64px,10.5vw,150px);letter-spacing:.015em;line-height:1;padding:0 .06em;
  position:relative;color:#3A1A08;background:none;-webkit-text-stroke:0;filter:none;
  text-shadow:4px 0 0 #3A1A08,-4px 0 0 #3A1A08,0 4px 0 #3A1A08,0 -4px 0 #3A1A08,2.9px 2.9px 0 #3A1A08,-2.9px 2.9px 0 #3A1A08,2.9px -2.9px 0 #3A1A08,-2.9px -2.9px 0 #3A1A08,
    0 7px 0 #9A4A0C,3px 7px 0 #3A1A08,-3px 7px 0 #3A1A08,0 10px 0 #3A1A08,0 16px 18px rgba(20,10,40,.45)}
/* the gold face sits on top of the dark outline and extrusion */
.logo::after{content:attr(data-t);position:absolute;left:0;top:0;right:0;padding:inherit;text-shadow:none;color:transparent;
  background:linear-gradient(100deg,transparent 42%,rgba(255,255,255,.95) 50%,transparent 58%) -150% 0/250% 100% no-repeat,linear-gradient(#FFF8C8 8%,#FFE15A 34%,#FFB21E 62%,#E2770A 92%);
  -webkit-background-clip:text;background-clip:text;animation:logoshine 4.5s ease-in-out 1s infinite}
@keyframes logoshine{0%,55%{background-position:-150% 0,0 0}85%,100%{background-position:250% 0,0 0}}
.ribbon{position:relative;margin-top:-6px;padding:6px 34px 9px;background:linear-gradient(#F0574B,#C42A22 60%,#9E1E18);border:4px solid #3A1A08;border-radius:8px;
  box-shadow:inset 0 3px 0 rgba(255,255,255,.35),0 5px 0 #3A1A08;font-size:clamp(17px,2.4vw,27px);color:#fff;white-space:nowrap;z-index:1}
.ribbon::before,.ribbon::after{content:"";position:absolute;top:10px;width:30px;height:100%;background:#A2231C;border:4px solid #3A1A08;z-index:-1}
.ribbon::before{left:-24px;clip-path:polygon(0 0,100% 0,100% 100%,0 100%,38% 50%)}.ribbon::after{right:-24px;clip-path:polygon(0 0,100% 0,62% 50%,100% 100%,0 100%)}
.splash > .load{margin-top:auto;z-index:1}
.bar{height:34px;border-radius:12px;background:linear-gradient(#2A2F45,#151826);border:4px solid #14111A;box-shadow:inset 0 3px 4px rgba(0,0,0,.5),0 5px 0 rgba(0,0,0,.45)}
.bar i{border-radius:7px;background:linear-gradient(#D8FF8A,#7ED62E 50%,#3E9A16);box-shadow:inset 0 3px 0 rgba(255,255,255,.55),inset 0 -3px 0 rgba(0,0,0,.18)}
.bar i::after{border-radius:7px;background:repeating-linear-gradient(-45deg,rgba(255,255,255,.3) 0 10px,transparent 10px 20px);background-size:28px 100%}
#ldpct{font-size:19px}
.splash .tip,.splash .tip.t3{display:table;margin:10px auto 0;padding:4px 14px 5px;border-radius:999px;background:rgba(20,17,26,.6);color:#fff;font:900 clamp(14px,1.8vw,17px) Nunito,system-ui,sans-serif;text-shadow:none}.splash .tip:empty{display:none}
.splash.auth-on .ka{filter:brightness(.8) saturate(.95)}.splash.auth-on .ka-rays{display:none}
.splash.auth-on .ka-logo .vane,.splash.auth-on .ribbon{display:none}.splash.auth-on .logo{font-size:clamp(44px,6.5vw,76px)}
@media (max-height:520px){.logo{font-size:clamp(48px,13vh,92px)}.ka-logo .vane{width:44px;height:44px;margin-bottom:-10px}.ribbon{font-size:16px;padding:3px 26px 6px;border-width:3px}
  .splash.auth-on .logo{font-size:36px}}
/* the intro's title card reuses the key art (as moving layers) with the logo on top */
.tr-sc .ka-logo{position:absolute;left:0;right:0;top:4vh;margin:0}
.tr-sc.on .ka-logo .logo{animation:trlogo .9s cubic-bezier(.2,1.3,.4,1) both}
.tr-sc.on .ka-logo .ribbon{animation:trrib .6s .55s cubic-bezier(.2,1.4,.4,1) both}@keyframes trrib{from{transform:scale(0,.4);opacity:0}}
.tr-sc .ka-rays{position:absolute}
/* ---------- full screen + landscape phones ---------- */
.fsbtn{position:fixed;z-index:40;left:calc(256px + env(safe-area-inset-left));top:calc(16px + env(safe-area-inset-top));width:40px;height:40px;padding:0;border:none;background:none;cursor:pointer;
  filter:drop-shadow(0 3px 0 rgba(0,0,0,.3));transition:transform .1s;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.fsbtn svg{width:40px;height:40px}.fsbtn:active{transform:scale(.88)}body:not(.loaded) .fsbtn,body.fs .fsbtn{display:none}
@media (max-height:520px){.fsbtn{left:calc(206px + env(safe-area-inset-left));top:calc(10px + env(safe-area-inset-top));width:34px;height:34px}.fsbtn svg{width:34px;height:34px}}
#rotate{display:none;position:fixed;inset:0;z-index:1000;align-items:center;justify-content:center;padding:24px;background:radial-gradient(circle at 50% 40%,#5C93D8,#2A5FA8 60%,#1B2A5A);color:#fff;text-align:center}
@media (orientation:portrait) and (max-width:600px) and (pointer:coarse){#rotate{display:flex}}
.rot-card{display:flex;flex-direction:column;align-items:center;gap:12px;max-width:320px}.rot-card b{font-size:28px;line-height:1.1}.rot-card p{margin:0;font-size:17px;opacity:.92}
.rot-card .rot-ios{font-size:15px;padding:10px 14px;border-radius:14px;background:rgba(14,22,48,.45)}
.rot-ph{width:76px;height:124px;border:6px solid #fff;border-radius:16px;position:relative;margin-bottom:10px;animation:rotph 2.4s cubic-bezier(.6,0,.3,1) infinite;box-shadow:0 6px 0 rgba(0,0,0,.25)}
.rot-ph i{position:absolute;left:50%;bottom:6px;width:18px;height:4px;margin-left:-9px;border-radius:2px;background:#fff}
@keyframes rotph{0%,20%{transform:rotate(0)}55%,85%{transform:rotate(-90deg)}100%{transform:rotate(0)}}
/* short landscape phones: loading screen, sign-in card, Pip and the title card fit without scrolling past the top */
@media (max-height:520px){
  .splash{gap:0;padding:10px}.vane{width:46px;height:46px}.logo{font-size:clamp(38px,8vh + 14px,64px)}.logo-rule{margin:2px 0}.sub{font-size:16px}
  .splart{height:30vh;width:min(220px,40vw);margin-top:2px}.load{margin-top:8px}
  .splash.auth-on{padding-top:max(8px,env(safe-area-inset-top))}.splash.auth-on .vane,.splash.auth-on .logo-rule,.splash.auth-on .sub{display:none}
  .splash.auth-on .logo{font-size:34px}.auth{margin-top:24px;padding:30px 16px 12px;width:min(440px,70vw)}
  .pipbox{left:calc(76px + env(safe-area-inset-left))}
  .tr-title .splart{height:42vh}.tr-title .logo{font-size:52px}.tr-say{font-size:17px;padding:8px 16px 8px 10px}
}

</style>
<!-- ======================= THEME B: bold game text (Clash style) ======================= -->
<style>
/* chunky white Lilita with a full black ring and a hard drop for anything game-like; Nunito ExtraBold for sentences */
.t{text-shadow:2.6px 0 0 var(--ink),-2.6px 0 0 var(--ink),0 2.6px 0 var(--ink),0 -2.6px 0 var(--ink),1.9px 1.9px 0 var(--ink),-1.9px 1.9px 0 var(--ink),1.9px -1.9px 0 var(--ink),-1.9px -1.9px 0 var(--ink),0 4.5px 0 var(--ink);letter-spacing:.02em}
.t3{text-shadow:1.9px 0 0 var(--ink),-1.9px 0 0 var(--ink),0 1.9px 0 var(--ink),0 -1.9px 0 var(--ink),1.35px 1.35px 0 var(--ink),-1.35px 1.35px 0 var(--ink),1.35px -1.35px 0 var(--ink),-1.35px -1.35px 0 var(--ink),0 3px 0 var(--ink)}
:root{--ink:#14111A;--sand1:#F2ECDC;--sand2:#DCD1B6;--row1:#FFFDF6;--row2:#F1EAD8;--rowb:#8C7D5E;--txt:#2B2418;--sub:#6B5E44}
.desc,.empty,.gift .gt small,.dfoot,.awayrow,.knext,.hint-tx p,.tr-say{font-family:Nunito,system-ui,sans-serif;font-weight:800;color:var(--txt)}
.desc{font-size:15.5px;line-height:1.38}

/* panels: sand card, a full-width title bar in the Age colour, close and help buttons sit inside the bar */
body[data-age] .panel{--pbg:linear-gradient(var(--sand1),var(--sand2));background:var(--pbg);border:4px solid var(--ink);border-radius:18px;padding-top:70px;
  box-shadow:inset 0 3px 0 rgba(255,255,255,.7),inset 0 -4px 0 rgba(0,0,0,.08),0 9px 0 rgba(0,0,0,.5),0 18px 40px rgba(0,0,0,.35)}
body[data-age] .panel h2{left:0;right:0;top:0;transform:none;height:56px;padding:0 56px;border:0;border-bottom:4px solid var(--ink);border-radius:13px 13px 0 0;
  font-size:31px;line-height:54px;text-align:center;overflow:hidden;text-overflow:ellipsis;
  background:linear-gradient(var(--hb1),var(--hb2));box-shadow:inset 0 4px 0 rgba(255,255,255,.28),inset 0 -5px 0 rgba(0,0,0,.18);
  text-shadow:2.8px 0 0 var(--ink),-2.8px 0 0 var(--ink),0 2.8px 0 var(--ink),0 -2.8px 0 var(--ink),2px 2px 0 var(--ink),-2px 2px 0 var(--ink),2px -2px 0 var(--ink),-2px -2px 0 var(--ink),0 5px 0 var(--ink)}
body[data-age="1"]{--hb1:#7486B0;--hb2:#3A4568}body[data-age="2"]{--hb1:#5A86E6;--hb2:#1F3C8F}body[data-age="3"]{--hb1:#5C8FA6;--hb2:#21384A}body[data-age="4"]{--hb1:#D8505A;--hb2:#7A1626}
.panel .x{top:8px;right:9px;border-radius:10px;border-width:3px}.hintq{top:10px;left:10px}
.sec{font-size:21px;color:var(--txt);margin:14px 2px 8px}

/* rows and cards: warm light cards with a tan rim; titles in Lilita, details in Nunito */
.q,.gift,.buyrow,.bcard,.awayrow{background:linear-gradient(var(--row1),var(--row2));border:3px solid var(--rowb);border-radius:12px;box-shadow:0 3px 0 rgba(0,0,0,.15)}
.q .qt{font-size:19px;color:var(--txt)}.gift .gt{color:var(--txt);font-size:18px}.gift .gt small{color:var(--sub)}
.daily{background:linear-gradient(#4A5578,#2B3352);border:3px solid var(--ink);border-radius:14px;box-shadow:inset 0 3px 0 rgba(255,255,255,.15)}
.daily .q{background:linear-gradient(#FFFDF6,#ECE4D0)}
.daily .dh b{font-size:21px}.daily .dh small{color:#DDE6FF}
.daily .dfoot{color:#EEF2FF}
/* research map: bigger topics with outlined names that stay readable on phones */
.rnode{font-size:14.5px;line-height:1.08;border-radius:12px}.rnode .rn2{min-height:34px;padding:0 2px;text-shadow:1.6px 0 0 var(--ink),-1.6px 0 0 var(--ink),0 1.6px 0 var(--ink),0 -1.6px 0 var(--ink),0 2.5px 0 var(--ink)}
.rnode .ri,.rnode svg{height:32px;width:32px}.rnode .rbar{height:15px}.rnode .rbar em{font-size:12px;line-height:14px;font-family:Nunito,system-ui,sans-serif;font-weight:900}
.qbar{background:#3A3428;border:2.5px solid var(--ink);border-radius:6px;height:17px}.qbar i{background:linear-gradient(#B4F05A 40%,#58B21E);box-shadow:inset 0 3px 0 rgba(255,255,255,.35)}
.chipr{background:#2B2418;border-color:var(--ink);border-radius:8px;font-size:15.5px}
.upinfo,.prod{background:#FFFDF6;border:3px solid var(--rowb);border-radius:12px;color:var(--txt)}
.bname{color:var(--txt)}

/* buttons: squarer, brighter, heavier ring and a deeper drop */
.btn{border-radius:12px;font-size:21px;border:3px solid var(--ink);background:linear-gradient(#A6F25A,#4CB31B 55%,#3A9512);
  box-shadow:inset 0 4px 0 rgba(255,255,255,.5),inset 0 -5px 0 rgba(0,0,0,.18),0 5px 0 var(--ink)}
.btn .t3,.btn.t3{text-shadow:2.2px 0 0 var(--ink),-2.2px 0 0 var(--ink),0 2.2px 0 var(--ink),0 -2.2px 0 var(--ink),1.6px 1.6px 0 var(--ink),-1.6px 1.6px 0 var(--ink),1.6px -1.6px 0 var(--ink),-1.6px -1.6px 0 var(--ink),0 3.5px 0 var(--ink)}
.btn.gold{background:linear-gradient(#FFE77A,#F7A21B 55%,#D97A08)}.btn.blue{background:linear-gradient(#6FC0FF,#2F7FD6 55%,#1E5FB0)}
.btn.red{background:linear-gradient(#FF8A78,#E0372B 55%,#B21F18)}
.btn.mini{border-radius:10px;box-shadow:inset 0 3px 0 rgba(255,255,255,.5),0 3px 0 var(--ink)}
.tab{border-radius:10px;font-size:17px;background:linear-gradient(#7E8BA8,#4A5574)}

/* HUD: bare outlined name, darker gauges, bigger outlined numbers, labels under round buttons without the plate */
.pname{background:none;padding:0;font-size:19px}
body[data-age] .res{border-radius:10px;border:3px solid var(--ink)}
body[data-age] .res::before{border-radius:6px;background:linear-gradient(#2A2F45,#151826)}
body[data-age] .res .fill{border-radius:5px;background:linear-gradient(#FFE27A,#F7A21B 60%,#D97A08)}
body[data-age] .res.sup .fill{background:linear-gradient(#D6F8FF,#5BB8E8 60%,#2A7FB8)}
.res span{font-size:22px;text-shadow:2.4px 0 0 var(--ink),-2.4px 0 0 var(--ink),0 2.4px 0 var(--ink),0 -2.4px 0 var(--ink),1.7px 1.7px 0 var(--ink),-1.7px 1.7px 0 var(--ink),1.7px -1.7px 0 var(--ink),-1.7px -1.7px 0 var(--ink),0 4px 0 var(--ink)}
.rb small{background:none;border:0;box-shadow:none;padding:0;margin-top:-4px;font-size:14px}
.rb small.t3,.rb small{text-shadow:2px 0 0 var(--ink),-2px 0 0 var(--ink),0 2px 0 var(--ink),0 -2px 0 var(--ink),1.4px 1.4px 0 var(--ink),-1.4px 1.4px 0 var(--ink),1.4px -1.4px 0 var(--ink),-1.4px -1.4px 0 var(--ink),0 3px 0 var(--ink)}
.sq small{font-size:14px}

/* toasts: big outlined words floating over the island, coloured by meaning */
.toast,.toast.gold,.toast.red{background:none;border:0;box-shadow:none;padding:4px 10px;font-size:26px;color:#fff;
  text-shadow:3px 0 0 var(--ink),-3px 0 0 var(--ink),0 3px 0 var(--ink),0 -3px 0 var(--ink),2.1px 2.1px 0 var(--ink),-2.1px 2.1px 0 var(--ink),2.1px -2.1px 0 var(--ink),-2.1px -2.1px 0 var(--ink),0 6px 0 var(--ink),0 0 18px rgba(0,0,0,.35)}
.toast.gold{color:#FFD84A}.toast.red{color:#FF7A66}
body:has(.panel.on) .toast{background:rgba(22,28,48,.94);border-radius:16px;padding:8px 20px;box-shadow:0 4px 0 rgba(0,0,0,.35)}

/* Pip's speech, the explainer card and story captions: sand card, black rim, Nunito body, orange Lilita title */
.say{background:var(--sand1);border:4px solid var(--ink);border-radius:14px;color:var(--txt);box-shadow:0 5px 0 rgba(0,0,0,.45)}
.say::before{background:var(--sand1);border-color:var(--ink)}
.hint-card,.tr-say{background:linear-gradient(var(--sand1),#E9E1CB);border:4px solid var(--ink);border-radius:16px;box-shadow:0 6px 0 rgba(0,0,0,.55),0 18px 40px rgba(0,0,0,.35)}
.hint-tx b{font-size:24px;color:#C8501E}.hint-tx p{font-size:16.5px;color:var(--txt)}
.hint-tx .hint-g{background:#FFFDF6;border:2.5px solid var(--rowb)}
@media (max-width:640px),(max-height:520px){.desc{font-size:15px}.q .qt{font-size:17px}.toast,.toast.gold,.toast.red{font-size:22px}body[data-age] .panel h2{font-size:27px}}
</style>
<!-- ======================= STORY (motion comic for the intro and between Ages) ======================= -->
<style>
#trailer{position:fixed;inset:0;z-index:300;background:#1B2350;overflow:hidden}
#trailer[hidden]{display:none}
.tr-sc{position:absolute;inset:0;display:none;pointer-events:none}.tr-sc.on{display:block}
.tr-sc > svg{position:absolute;inset:0;width:100%;height:100%}
/* each moving part is a pre-drawn picture on its own GPU layer; the stage (1600 x 900) is scaled to cover the screen */
.tr-stage{position:absolute;left:50%;top:50%;width:1600px;height:900px;transform-origin:0 0}
.tr-cam{position:absolute;inset:0;transform-origin:50% 45%}.tr-sc.on .tr-cam{animation:trcam 5.5s cubic-bezier(.3,0,.5,1) both}@keyframes trcam{from{transform:scale(1)}to{transform:scale(1.06)}}
.tr-ly{position:absolute;will-change:transform;backface-visibility:hidden}.tr-stage img{position:absolute;display:block;max-width:none;pointer-events:none;-webkit-user-drag:none}
#tr-measure{position:fixed;left:0;top:0;width:1600px;height:900px;visibility:hidden;pointer-events:none;z-index:-1;contain:strict}
#tr-measure svg{width:1600px;height:900px;display:block}#tr-measure *{animation:none!important;transition:none!important;transform-origin:0 0!important}
/* cartoon cloud wipe between scenes */
.tr-fade{position:absolute;inset:-5% -10%;z-index:3;pointer-events:none;opacity:1;background:none;transform:translateX(130%)}
.tr-fade svg{width:100%;height:100%;display:block}
.tr-fade.go{animation:trwipe .95s cubic-bezier(.45,0,.55,1) both}@keyframes trwipe{from{transform:translateX(130%)}48%,52%{transform:translateX(0)}to{transform:translateX(-130%)}}
.tr-sc.tr-title.on{display:flex}.tr-title{flex-direction:column;align-items:center;justify-content:center;gap:4px;background:radial-gradient(circle at 50% 45%,#5C93D8,#2A5FA8 55%,#1B2A5A)}
.tr-title .splart{height:clamp(160px,36vh,340px);width:min(380px,70vw)}
.tr-sc.on.tr-title .logo{animation:trlogo .9s cubic-bezier(.2,1.3,.4,1) both}@keyframes trlogo{from{transform:scale(2.2);opacity:0}to{transform:none;opacity:1}}
.tr-sc.on.tr-title .splart{animation:trup 1.2s .2s cubic-bezier(.2,.9,.3,1) both}@keyframes trup{from{transform:translateY(60px);opacity:0}to{transform:none;opacity:1}}
.tr-cap{position:absolute;left:0;right:0;bottom:calc(6vh + env(safe-area-inset-bottom));z-index:2;display:flex;justify-content:center;padding:0 max(16px,env(safe-area-inset-left));pointer-events:none}
.tr-say{position:relative;display:flex;align-items:center;gap:10px;max-width:min(720px,92vw);padding:12px 22px 12px 12px;background:#FFFBEF;border:4px solid var(--ink);border-radius:20px;
  box-shadow:0 6px 0 var(--ink),0 14px 30px rgba(0,0,0,.35);color:var(--ink);font-size:clamp(18px,2.6vw,27px);line-height:1.2;opacity:0}
.tr-say .pip{width:clamp(46px,7vw,64px);height:clamp(46px,7vw,64px);flex:none;margin:-22px 0 -8px -4px}
.tr-say.in{animation:trsay .5s .45s cubic-bezier(.2,1.3,.4,1) both}@keyframes trsay{from{transform:translateY(30px) scale(.9);opacity:0}to{transform:none;opacity:1}}
.tr-say:has(#tr-cap:empty){display:none}
.tr-skip{position:absolute;top:calc(14px + env(safe-area-inset-top));right:calc(14px + env(safe-area-inset-right));z-index:4;padding:9px 18px;border-radius:999px;
  background:rgba(14,22,48,.55);border:3px solid rgba(255,255,255,.75);color:#fff;font-size:17px;backdrop-filter:blur(2px)}
.tr-skip:active{transform:scale(.94)}
.tr-dots{position:absolute;left:0;right:0;bottom:calc(2vh + env(safe-area-inset-bottom));z-index:4;display:flex;gap:8px;justify-content:center}
.tr-dots i{width:10px;height:10px;border-radius:50%;background:rgba(255,255,255,.35);border:2px solid rgba(14,22,48,.5);transition:background .3s,transform .3s}.tr-dots i.on{background:#FFC93C;transform:scale(1.25)}
/* scene parts: everything moves with transforms and opacity only, so phones stay smooth */
.tr-sc.on .st-dl{animation:stdl 5s cubic-bezier(.3,0,.6,1) both}@keyframes stdl{to{transform:translate(-190px,90px) rotate(-7deg)}}
.tr-sc.on .st-dr{animation:stdr 5s cubic-bezier(.3,0,.6,1) both}@keyframes stdr{to{transform:translate(190px,70px) rotate(6deg)}}
.tr-sc.on .st-dd{animation:stdd 5s cubic-bezier(.5,0,.9,.6) both}@keyframes stdd{to{transform:translate(0,420px) rotate(10deg)}}
.st-crack{opacity:0}.tr-sc.on .st-crack{animation:stcrack 5.4s linear both}@keyframes stcrack{0%,21%{opacity:0}23%{opacity:1}26%{opacity:.6}29%,45%{opacity:1}70%,100%{opacity:0}}
/* scene 1 of the intro: calm, then the lightning strike (st-bolt / st-light at ~1.2 s), a shake, and the island splits */
.tr-sc.on .st-shake{animation:stshake .5s 1.15s linear both}@keyframes stshake{0%,100%{transform:none}20%{transform:translate(-9px,4px)}40%{transform:translate(8px,-5px)}60%{transform:translate(-6px,3px)}80%{transform:translate(4px,-2px)}}
.tr-sc.on .st-splitL{animation:stsplitL 3.6s 1.45s cubic-bezier(.2,.7,.3,1) both}@keyframes stsplitL{to{transform:translate(-210px,70px) rotate(-9deg)}}
.tr-sc.on .st-splitR{animation:stsplitR 3.6s 1.45s cubic-bezier(.2,.7,.3,1) both}@keyframes stsplitR{to{transform:translate(220px,50px) rotate(8deg)}}
.tr-sc.on .st-splitM{animation:stsplitM 3.4s 1.55s cubic-bezier(.55,0,.85,.5) both}@keyframes stsplitM{to{transform:translate(0,460px) rotate(7deg)}}
.tr-sc:first-child.on .st-light,.tr-sc:first-child.on .st-bolt{animation:stlight0 5.4s linear both}@keyframes stlight0{0%,20%{opacity:0}21.5%{opacity:1}24%{opacity:.2}26%{opacity:.9}31%,100%{opacity:0}}
#tr-scenes > .tr-sc:first-child .st-light{mix-blend-mode:screen}
#tr-scenes > .tr-sc:first-child.on .st-glow{animation:stglow0 5.4s linear both}@keyframes stglow0{0%,20%{opacity:.6}10%{opacity:1}22%{opacity:1}35%,100%{opacity:0}}
.tr-sc.on .st-fall{animation:stfall 2.6s cubic-bezier(.5,0,1,.6) both}@keyframes stfall{from{transform:none}to{transform:translateY(520px) rotate(90deg)}}
.tr-sc.on .st-tw{animation:sttw 2.2s ease-in-out infinite alternate}@keyframes sttw{to{opacity:.45}}
.tr-sc.on .st-sea{animation:stsea 6s ease-in-out infinite alternate}@keyframes stsea{to{transform:translateX(-40px)}}
.tr-sc.on .st-pan{animation:stpan 6s linear both}@keyframes stpan{to{transform:translateX(-90px)}}
.tr-sc.on .st-pan2{animation:stpan2 6s linear both}@keyframes stpan2{to{transform:translateX(-260px)}}
.tr-sc.on .st-walk{animation:stwalk 7s linear infinite}@keyframes stwalk{0%{transform:translate(0,0) scaleX(1)}49.5%{transform:translate(var(--dx),var(--dy)) scaleX(1)}50.5%{transform:translate(var(--dx),var(--dy)) scaleX(-1)}100%{transform:translate(0,0) scaleX(-1)}}.tr-sc.on .st-step{animation:ststep .5s ease-in-out infinite}@keyframes ststep{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}.tr-sc.on .st-chat{animation:stchat 1.6s ease-in-out infinite alternate}@keyframes stchat{from{transform:rotate(-3deg)}to{transform:rotate(3deg)}}.tr-sc.on .st-hop{animation:sthop 1.1s ease-in-out infinite}@keyframes sthop{0%,60%,100%{transform:translateY(0)}30%{transform:translateY(-9px)}}
.tr-sc.on .st-bob{animation:stbob 2.6s ease-in-out infinite alternate}@keyframes stbob{from{transform:translateY(8px)}to{transform:translateY(-10px)}}
.tr-sc.on .st-flyin{animation:stflyin 1.6s .3s cubic-bezier(.2,.9,.3,1.1) both}@keyframes stflyin{from{transform:translate(700px,-300px) rotate(20deg)}to{transform:none}}
.tr-sc.on .st-spin{animation:stspin 2.4s ease-in-out infinite;transform-origin:center}@keyframes stspin{50%{transform:scaleX(-1)}}
.tr-sc.on .st-glow{animation:stglow 1.8s ease-in-out infinite alternate}@keyframes stglow{from{opacity:.55}to{opacity:1}}
.st-spark{transform-origin:center}.tr-sc.on .st-spark{animation:stspark 1.8s ease-in-out infinite both}@keyframes stspark{0%,100%{transform:scale(0);opacity:0}50%{transform:scale(1);opacity:1}}
.tr-sc.on .st-sail{animation:stsail 5.2s cubic-bezier(.25,.6,.4,1) both}@keyframes stsail{from{transform:translateX(-900px)}to{transform:translateX(120px)}}
.tr-sc.on .st-sail2{animation:stsail 5.2s .15s cubic-bezier(.25,.6,.4,1) both}
.tr-sc.on .st-float{animation:stfloat 3.4s ease-in-out infinite alternate}@keyframes stfloat{from{transform:translateY(6px)}to{transform:translateY(-8px)}}
.st-rock{transform-origin:50% 70%}.tr-sc.on .st-rock{animation:strock 1.6s ease-in-out infinite alternate}@keyframes strock{from{transform:rotate(-3.5deg)}to{transform:rotate(3.5deg)}}
.st-pipbob{transform-origin:50% 100%}.tr-sc.on .st-pipbob{animation:stpipbob .9s ease-in-out infinite}@keyframes stpipbob{0%,100%{transform:translateY(0) scale(1.04,.96)}50%{transform:translateY(-14px) scale(.97,1.04)}}
.st-flap{transform-origin:90% 12%}.tr-sc.on .st-flap{animation:stflapw .32s ease-in-out infinite alternate}@keyframes stflapw{from{transform:rotate(-22deg)}to{transform:rotate(10deg)}}
.st-blink{transform-origin:50% 0;transform:scaleY(0)}.tr-sc.on .st-blink{animation:stblink 3.1s 1s infinite}@keyframes stblink{0%,92%,100%{transform:scaleY(0)}95%{transform:scaleY(1)}}
.st-pop{transform-origin:50% 100%}.tr-sc.on .st-pop{animation:stpop .55s cubic-bezier(.2,1.5,.4,1) both}@keyframes stpop{0%{transform:scale(0,0);opacity:0}45%{transform:scale(1.18,.82);opacity:1}70%{transform:scale(.92,1.1)}85%{transform:scale(1.04,.97)}100%{transform:none}}
.tr-sc.on .st-rise{animation:strise 1.4s cubic-bezier(.2,.9,.3,1) both}@keyframes strise{from{transform:translateY(340px)}to{transform:none}}
.tr-sc.on .st-in-l{animation:stinl 4.6s cubic-bezier(.2,.8,.3,1) both}@keyframes stinl{from{transform:translateX(-700px)}to{transform:translateX(60px)}}
.tr-sc.on .st-in-l2{animation:stinl 5.2s .4s cubic-bezier(.2,.8,.3,1) both}
.tr-sc.on .st-in-r{animation:stinr 4.8s .2s cubic-bezier(.2,.8,.3,1) both}@keyframes stinr{from{transform:translateX(700px)}to{transform:translateX(-60px)}}
.tr-sc.on .st-zoom{animation:stzoom 5s ease-out both;transform-origin:center}@keyframes stzoom{from{transform:scale(.88)}to{transform:scale(1.04)}}
.st-boom{transform-origin:center}.tr-sc.on .st-boom{animation:stboom 1.6s ease-out infinite both}@keyframes stboom{0%{transform:scale(.1);opacity:1}70%{opacity:1}100%{transform:scale(1.3);opacity:0}}
.tr-sc.on .st-drop{animation:stdrop 1.4s .5s cubic-bezier(.3,1.4,.5,1) both}@keyframes stdrop{from{transform:translateY(-420px);opacity:0}to{transform:none;opacity:1}}
.st-pulse{transform-origin:center}.tr-sc.on .st-pulse{animation:stpulse 1.2s ease-in-out infinite alternate}@keyframes stpulse{to{transform:scale(1.08)}}
.st-swing{transform-origin:50% 0}.tr-sc.on .st-swing{animation:stswing 2s ease-in-out infinite alternate}@keyframes stswing{from{transform:rotate(-8deg)}to{transform:rotate(8deg)}}
.tr-sc.on .st-rise2{animation:strise2 1.4s cubic-bezier(.2,1.3,.4,1) both}@keyframes strise2{from{transform:translateY(80px) scale(.6);opacity:0}to{transform:none;opacity:1}}
.st-strike{transform-origin:100% 100%}.tr-sc.on .st-strike{animation:ststrike .9s cubic-bezier(.6,0,.4,1) infinite}@keyframes ststrike{0%,100%{transform:rotate(-30deg)}45%{transform:rotate(12deg)}}
.tr-sc.on .st-zap{animation:stzap .8s linear infinite}.st-zap path{stroke-dashoffset:0}@keyframes stzap{0%,100%{opacity:.9}50%{opacity:.35}}
.tr-sc.on .st-zap path{animation:stdash .6s linear infinite}@keyframes stdash{to{stroke-dashoffset:-70}}
.st-light,.st-bolt{opacity:0}.tr-sc.on .st-light,.tr-sc.on .st-bolt{animation:stlight 4.4s linear both}@keyframes stlight{0%,8%{opacity:0}10%{opacity:.8}13%{opacity:0}15%{opacity:.6}20%,55%{opacity:0}57%{opacity:.7}62%,100%{opacity:0}}
.tr-sc.on .st-rain{animation:strain .45s linear infinite}@keyframes strain{from{transform:translate(0,-60px)}to{transform:translate(-20px,60px)}}
.tr-sc.on .st-eggfall{animation:stegg 2.4s cubic-bezier(.4,0,.6,1) both}@keyframes stegg{from{transform:translateY(-640px) rotate(-30deg)}70%{transform:translateY(20px) rotate(4deg)}85%{transform:translateY(-10px)}to{transform:none}}
.st-wobble{transform-origin:50% 100%}.tr-sc.on .st-wobble{animation:stwob .5s ease-in-out 3 alternate}@keyframes stwob{from{transform:rotate(-6deg)}to{transform:rotate(6deg)}}
.tr-sc.on .st-peek{animation:stpeek .8s 1.3s cubic-bezier(.2,1.5,.4,1) both}@keyframes stpeek{from{transform:translateY(70px)}to{transform:none}}
.tr-sc.on .st-flyby{animation:stfly 5.6s linear both}@keyframes stfly{from{transform:translateX(-1200px)}to{transform:translateX(1100px)}}
.tr-sc.on .st-flyby2{animation:stfly 7s .6s linear both}
.st-wing,.st-wing2{transform-origin:0% 100%}.tr-sc.on .st-wing{animation:stflap .7s ease-in-out infinite alternate}.tr-sc.on .st-wing2{animation:stflap .7s .1s ease-in-out infinite alternate}@keyframes stflap{to{transform:scaleY(.45)}}
@media (prefers-reduced-motion:reduce){.tr-sc *,.tr-fade{animation:none!important}}
</style>
<div id="trailer" hidden role="dialog" aria-label="Story"><div id="tr-scenes"></div><div class="tr-sc tr-title" id="tr-title"></div>
  <div class="tr-cap"><div class="tr-say" id="tr-say">%PIP%<span id="tr-cap"></span></div></div><div class="tr-fade" id="tr-fade"><svg viewBox="0 0 200 100" preserveAspectRatio="none"><path d="M30,0 H170 C186,8 178,18 190,26 C202,36 186,46 194,56 C204,68 184,76 192,88 L196,100 H4 C12,92 -4,82 8,72 C18,62 0,52 10,42 C20,30 2,22 14,12 Z" fill="#fff"/><path d="M30,0 H170 C186,8 178,18 190,26 C202,36 186,46 194,56 C204,68 184,76 192,88 L196,100" fill="none" stroke="#B9D7F2" stroke-width="3" vector-effect="non-scaling-stroke"/></svg></div><div class="tr-dots" id="tr-dots"></div>
  <button class="tr-skip t3" id="tr-skip"><span data-i18n="trailer.skip">Skip</span> ›</button></div>
<div id="hint" hidden role="dialog" aria-modal="true"><div class="hint-card">%PIP%<div class="hint-tx"><b id="hint-t"></b><p id="hint-a"></p><p class="hint-g" id="hint-g"></p>
  <button class="btn green" id="hint-ok"><span class="t3" data-i18n="hint.ok">Got it!</span></button></div></div></div>
<button class="fsbtn" id="fsbtn" aria-label="Full screen" hidden>%I_EXPAND%</button>
<div id="rotate" role="alert"><div class="rot-card"><div class="rot-ph"><i></i></div><b class="t3" data-i18n="screen.rotate">Turn your phone sideways</b>
  <p data-i18n="screen.rotate_sub">Starvane is played in landscape.</p><button class="btn gold big" id="rotfs" hidden><span class="t3" data-i18n="screen.play_full">Play full screen</span></button>
  <p class="rot-ios" id="rotios" hidden data-i18n="screen.ios">On iPhone: tap Share, then “Add to Home Screen”. Starvane then opens full screen.</p></div></div>
<template id="tr-tpl">%TRAILER_SCENES%</template>
<div class="splash" id="splash">
  <div class="ka" aria-hidden="true"><div class="ka-rays"></div><svg class="ka-art" viewBox="-800 -450 1600 900" preserveAspectRatio="xMidYMax slice">%KEYART%</svg></div>
  <div class="ka-logo"><svg viewBox="0 0 64 64" class="vane"><use href="#i-star"/></svg><h1 class="logo" data-t="STARVANE">STARVANE</h1><div class="ribbon"><span class="t" data-i18n="game.subtitle">Raise Your Sky Clan</span></div></div>
  <div class="splart"><svg viewBox="-250 -170 500 500" class="spisl">%SPLASHART%</svg>
    <svg class="spwhale" viewBox="-100 -45 250 90"><path d="M-92,0 C-84,-36 18,-42 70,-15 C86,-7 98,-6 110,-15 L118,-34 L126,-13 L146,-22 L132,0 L124,9 C110,6 96,8 70,17 C18,36 -72,31 -92,0 Z" fill="#5C7DB8" stroke="#22304F" stroke-width="4" stroke-linejoin="round"/><path d="M-86,7 C-60,27 20,29 66,15 C30,20 -40,18 -86,7 Z" fill="#B7CFEC"/><circle cx="-64" cy="-5" r="4" fill="#22304F"/><circle cx="-20" cy="-26" r="4" fill="#4FF3FF"/><circle cx="16" cy="-24" r="4" fill="#4FF3FF"/></svg></div>
  <div class="load"><div class="bar"><i id="ldbar"></i><b class="t3" id="ldpct">0%</b></div><span class="ldpip" id="ldpip">%PIP%</span><div class="tip t3" id="ldtip"></div></div>
  <div class="auth" id="auth">
    <div class="astep" id="a-login">
      <h3 class="plate t3" data-i18n="auth.plate">Sign in</h3>
      <div class="greet">%PIP%<div class="bubble2" data-i18n="auth.pip">Hail, Jarl! Sign in so your kingdom is never lost.</div></div>
      <button class="sso" data-provider="google"><span data-i18n="auth.google">Continue with Google</span></button>
      <button class="sso" data-provider="facebook"><span data-i18n="auth.facebook">Continue with Facebook</span></button>
      <div class="or"><i></i><span data-i18n="auth.or_email">or with email</span><i></i></div>
      <form id="emailform" novalidate>
        <input class="fld" id="em" type="email" autocomplete="email" data-ph="auth.email" required>
        <input class="fld" id="pw" type="password" autocomplete="current-password" data-ph="auth.password" required minlength="8">
        <small class="err" id="aerr"></small>
        <button class="btn big" id="esubmit" type="submit"><span class="t3" id="esubmit-t" data-i18n="auth.signin">Sign in</span></button>
      </form>
      <button class="linkbtn" id="toggle-reg" type="button" data-i18n="auth.no_account">New here? Create an account</button>
      <label class="remember"><input type="checkbox" id="remember" checked><span class="box"></span><span data-i18n="auth.remember">Keep me signed in</span></label>
      <button class="linkbtn guestl" data-guest type="button" data-i18n="auth.guest">Play as guest</button>
      <button class="linkbtn small" id="forgot" type="button" data-i18n="auth.forgot">Forgot your password?</button>
      <div class="legal"><a href="/privacy.html" target="_blank" data-i18n="legal.privacy">Privacy</a> · <a href="/terms.html" target="_blank" data-i18n="legal.terms">Terms</a> · <a href="/imprint.html" target="_blank" data-i18n="legal.imprint">Imprint</a></div>
    </div>
    <div class="astep" id="a-forgot" hidden>
      <h3 class="plate t3" data-i18n="auth.forgot_title">Forgot password</h3>
      <p class="anote" data-i18n="auth.forgot_desc">Type your email. We'll send you a link to choose a new password.</p>
      <form id="forgotform" novalidate><input class="fld" id="fem" type="email" autocomplete="email" data-ph="auth.email" required>
        <small class="err" id="ferr"></small><button class="btn big" type="submit"><span class="t3" data-i18n="auth.send_link">Send link</span></button></form>
      <button class="linkbtn" type="button" data-back data-i18n="auth.back">Back to sign in</button>
    </div>
    <div class="astep" id="a-reset" hidden>
      <h3 class="plate t3" data-i18n="auth.reset_title">New password</h3>
      <form id="resetform" novalidate><input class="fld" id="rpw" type="password" autocomplete="new-password" data-ph="auth.pw_hint" required minlength="8">
        <input class="fld" id="rpw2" type="password" autocomplete="new-password" data-ph="auth.pw_again" required minlength="8">
        <small class="err" id="rerr"></small><button class="btn big" type="submit"><span class="t3" data-i18n="auth.save_pw">Save password</span></button></form>
    </div>
    <div class="astep" id="a-name" hidden>
      <h3 class="plate t3" data-i18n="auth.profile_title">Your profile</h3>
      <label class="lab2" for="uname" data-i18n="auth.username">Username</label>
      <div class="namerow at"><span class="atsign">@</span><input id="uname" maxlength="16" autocomplete="username" spellcheck="false"></div>
      <small class="hint" id="uhint" data-i18n="auth.username_hint">3–16 letters, numbers or _ · must be unique</small>
      <label class="lab2" for="kname" data-i18n="auth.kingdom">Kingdom name</label>
      <div class="namerow"><input id="kname" maxlength="20" autocomplete="off" spellcheck="false"><button class="dice" id="kdice" type="button" title="Random">🎲</button></div>
      <small class="err" id="kerr"></small>
      <button class="btn big" id="kgo"><span class="t3" data-i18n="auth.start">Found my kingdom</span></button>
    </div>
  </div>
  <small class="demo" data-i18n="auth.demo">Preview: sign-in is simulated, nothing is sent anywhere.</small>
</div>

<script>
{
const LOCALES = %LOCALES%;
const BUILDINGS = %BLDATA%;
const ICON = n => `<svg viewBox="0 0 64 64"><use href="#i-${n}"/></svg>`;
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
let lang = 'en', L = LOCALES.en;
const S = { hall43: 1, gold: 12480, sup: 3850, gem: 25, cap: { gold: 20000, sup: 6000, store: 200 }, xp: 40, lvl: 7, collected: 0, upgraded: 0, delivered: 0, claimed: {},
  builders: 2, parts: { bolt: 2, hinge: 1, vlock: 0 }, storeLvl: 1, era: 1, stall: { slots: 4, items: [] }, plots: [], plotsFree: 3, plotsCoin: 0, plotsGem: 0, removed: [], nextSpawn: 0, obsN: 0, herald: { until: 0, offers: [] }, rs: {}, rdone: {}, jobs: [], mastery: {}, kNext: 0, tut: 0, cls: null, patron: null, clSwitches: 0, daily: { day: '', tasks: [], claimed: false }, research: 2, knowledge: 7, kbuy: 0, krefill: 0, store: { flour: 4, vegetables: 2, fruit: 3, bread: 1, veg_pie: 0, apple_pie: 0 }, oven: null };
const GOOD_ICON = { flour: 'sack', vegetables: 'veg', fruit: 'apple', bread: 'bread', veg_pie: 'pie_veg', apple_pie: 'pie_apple', honey_cake: 'cake', honey: 'honey', yarn: 'yarn', honey_loaf: 'loaf', feast: 'feast', glowcaps: 'shroom', glowcap_stew: 'stew', rootbrew: 'brew', aether_cloth: 'cloth', rune_cloak: 'cloak', festival_chest: 'chest', starore: 'ore', miner_pie: 'mpie', rune_ingot: 'ingot', aether_lantern: 'lantern', rune_tools: 'rtools', skyforged_blade: 'blade', armory_crate: 'armory', volt_milk: 'milk', rune_butter: 'butter', star_cheese: 'cheese', cream_cake: 'ccake', ion_preserve: 'jar', smoked_cheese: 'scheese', market_hamper: 'hamper', skytimber: 'timber', rune_planks: 'planks', shieldbread: 'sbread', rune_shield: 'rshield', skyship_rigging: 'rigging', export_cargo: 'cargo',
  aether_shard: 'shard', rune_ring: 'ring', jarl_circlet: 'circlet', star_mead: 'mead', royal_mead: 'rmead', honeyroast: 'roast', jarl_regalia: 'regalia', emberstone: 'ember', starsteel_gear: 'cog', steam_core: 'core', rune_clockwork: 'clockwork', guild_pasty: 'pasty', guild_automaton: 'automaton', cloud_silk: 'silk', sky_sail: 'sail', storm_canvas: 'canvas', aether_engine: 'engine', sky_rations: 'rations', rune_skyship: 'skyship', starbloom: 'bloom', seer_elixir: 'elixir', aether_ink: 'ink', rune_scroll: 'rscroll', star_atlas: 'atlas', codex_stars: 'codex', skymarble: 'marble', marble_block: 'block', jarl_statue: 'statue', crown_jewels: 'jewels', royal_banquet: 'banquet', starsteel_throne: 'throne',
  liquid_aether: 'laether', aether_cell: 'acell', vigor_elixir: 'vigor', rune_alloy: 'alloy', aether_tart: 'tart', philosopher_engine: 'philo', quicksilver: 'qsilver', rune_circuit: 'circuit', servo_core: 'servo', drone_kit: 'dronekit', gear_pie: 'gearpie', rune_golem: 'golem', storm_charge: 'charge', thunder_cell: 'tcell', storm_lantern: 'slantern', stormsteel: 'stormsteel', thunderbread: 'tbread', storm_engine: 'sengine', prism_sand: 'psand', rune_glass: 'rglass', stained_window: 'window', star_lens: 'lens', prism_candy: 'candy', grand_orrery: 'orrery', golden_honey: 'ghoney', golden_mead: 'gmead', sunfire_mead: 'sunmead', gilded_relic: 'relic', golden_honeycake: 'gcake', feast_of_ages: 'feastages',
  cloud_pearl: 'cpearl', pearl_charm: 'pcharm', raid_glider: 'glider', sky_harpoon: 'harpoon', cloud_puffs: 'cpuff', corsair_flagship: 'flagship', obsidian: 'obsid', obsidian_block: 'oblock', battle_standard: 'standard', dragonglass: 'dglass', ember_bun: 'ebun', obsidian_throne: 'othrone', wyvern_scale: 'wscale', wyvern_saddle: 'saddle', rider_armor: 'armor', scale_mail: 'smail', skyrider_pie: 'spie', wyvern_armada: 'armada', dragonfire: 'dfire', dragon_egg: 'degg', egg_lantern: 'elantern', dragonsteel: 'dsteel', dragonfire_roast: 'droast', dragon_crown: 'dcrown', star_crystal: 'scrystal', resonance_core: 'rcore', prism_heart: 'pheart', crystal_chime: 'chime', crystal_sugarcake: 'scake', heart_of_sky: 'hsky',
  wool: 'wool', cheese: 'cheese', tools: 'hammer', cloth: 'cloth' };
/* Crafting: every station has recipes; research unlocks more. Raw → processed → crafted → luxury → trade goods. */
const RECIPES = [
  { out: 'bread', need: { flour: 2 }, t: 10, st: 'bakery' },
  { out: 'veg_pie', need: { flour: 1, vegetables: 2 }, t: 15, st: 'bakery' },
  { out: 'apple_pie', need: { flour: 1, fruit: 2 }, t: 15, st: 'bakery' },
  { out: 'honey_cake', need: { flour: 2, honey: 1 }, t: 30, st: 'bakery', req: 'r_honeybake' },
  { out: 'honey_loaf', need: { bread: 1, honey: 2 }, t: 40, st: 'bakery', req: 'r_honeybake' },
  { out: 'feast', need: { honey_loaf: 1, apple_pie: 1, yarn: 2 }, t: 90, st: 'bakery', req: 'r_feast' },
  { out: 'yarn', need: { wool: 3 }, t: 25, st: 'loom' },
  // Era 2: Turf Village
  { out: 'glowcap_stew', need: { glowcaps: 2, vegetables: 2 }, t: 20, st: 'bakery', req: 'e2_stew' },
  { out: 'rootbrew', need: { vegetables: 3, honey: 1 }, t: 45, st: 'still' },
  { out: 'festival_chest', need: { rootbrew: 2, rune_cloak: 1, feast: 1 }, t: 120, st: 'still', req: 'e2_festival' },
  { out: 'aether_cloth', need: { yarn: 2 }, t: 40, st: 'weaver' },
  { out: 'rune_cloak', need: { aether_cloth: 1, wool: 3 }, t: 70, st: 'weaver', req: 'e2_cloak' },
  // Era 3: Longhouse Age (metalwork)
  { out: 'miner_pie', need: { glowcaps: 2, bread: 1, honey: 1 }, t: 30, st: 'bakery', req: 'e3_pie' },
  { out: 'rune_ingot', need: { starore: 3 }, t: 50, st: 'smelter' },
  { out: 'aether_lantern', need: { rune_ingot: 1, glowcaps: 3 }, t: 60, st: 'smelter', req: 'e3_lantern' },
  { out: 'rune_tools', need: { rune_ingot: 2, yarn: 1 }, t: 70, st: 'smith' },
  { out: 'skyforged_blade', need: { rune_ingot: 3, rune_cloak: 1 }, t: 120, st: 'smith', req: 'e3_blade' },
  { out: 'armory_crate', need: { skyforged_blade: 1, rune_tools: 2, rootbrew: 2 }, t: 180, st: 'smith', req: 'e3_blade' },
  // Era 4: Rune Market (dairy and preserving)
  { out: 'rune_butter', need: { volt_milk: 3 }, t: 40, st: 'dairy' },
  { out: 'star_cheese', need: { volt_milk: 4 }, t: 70, st: 'dairy' },
  { out: 'cream_cake', need: { rune_butter: 1, flour: 2, honey: 1 }, t: 45, st: 'bakery', req: 'e4_cake' },
  { out: 'ion_preserve', need: { fruit: 4, honey: 2 }, t: 60, st: 'smoke' },
  { out: 'smoked_cheese', need: { star_cheese: 1, glowcaps: 2 }, t: 90, st: 'smoke', req: 'e4_delicacy' },
  { out: 'market_hamper', need: { smoked_cheese: 2, ion_preserve: 2, aether_lantern: 2, rune_butter: 2 }, t: 240, st: 'smoke', req: 'e4_hamper' },
  // Era 5: Shieldwall (timber, shields and skyships)
  { out: 'shieldbread', need: { flour: 3, honey: 1, rune_butter: 1 }, t: 50, st: 'bakery', req: 'e5_bread' },
  { out: 'rune_planks', need: { skytimber: 3 }, t: 35, st: 'shield' },
  { out: 'rune_shield', need: { rune_planks: 2, rune_ingot: 1 }, t: 90, st: 'shield', req: 'e5_shields' },
  { out: 'skyship_rigging', need: { rune_planks: 2, aether_cloth: 1, yarn: 2 }, t: 100, st: 'dock' },
  { out: 'export_cargo', need: { rune_shield: 2, skyship_rigging: 1, market_hamper: 1 }, t: 300, st: 'dock', req: 'e5_cargo' },
  // Age II (eras 6–10)
  { out: 'rune_ring', need: {'aether_shard': 3, 'rune_ingot': 1}, t: 120, st: 'jewel' },
  { out: 'jarl_circlet', need: {'rune_ring': 2, 'aether_shard': 4}, t: 240, st: 'jewel', req: 'e6_circlet' },
  { out: 'jarl_regalia', need: {'jarl_circlet': 1, 'royal_mead': 2, 'export_cargo': 1}, t: 600, st: 'jewel', req: 'e6_regalia' },
  { out: 'star_mead', need: {'honey': 4, 'fruit': 4}, t: 90, st: 'mead' },
  { out: 'royal_mead', need: {'star_mead': 2, 'aether_shard': 2}, t: 150, st: 'mead', req: 'e6_royalmead' },
  { out: 'honeyroast', need: {'cream_cake': 1, 'shieldbread': 1, 'honey': 2}, t: 120, st: 'bakery', req: 'e6_mead' },
  { out: 'starsteel_gear', need: {'rune_ingot': 2, 'emberstone': 2}, t: 120, st: 'foundry' },
  { out: 'steam_core', need: {'starsteel_gear': 2, 'emberstone': 3}, t: 200, st: 'foundry', req: 'e7_core' },
  { out: 'rune_clockwork', need: {'starsteel_gear': 3, 'aether_shard': 2}, t: 220, st: 'clock' },
  { out: 'guild_automaton', need: {'rune_clockwork': 2, 'steam_core': 2, 'jarl_regalia': 1}, t: 700, st: 'clock', req: 'e7_automaton' },
  { out: 'guild_pasty', need: {'miner_pie': 1, 'rune_butter': 2, 'flour': 2}, t: 100, st: 'bakery', req: 'e7_pasty' },
  { out: 'sky_sail', need: {'cloud_silk': 4, 'aether_cloth': 1}, t: 150, st: 'sail' },
  { out: 'storm_canvas', need: {'sky_sail': 1, 'cloud_silk': 4, 'yarn': 2}, t: 240, st: 'sail', req: 'e8_canvas' },
  { out: 'aether_engine', need: {'steam_core': 1, 'aether_shard': 4, 'starsteel_gear': 2}, t: 300, st: 'yard' },
  { out: 'rune_skyship', need: {'aether_engine': 1, 'storm_canvas': 2, 'rune_planks': 6, 'guild_automaton': 1}, t: 900, st: 'yard', req: 'e8_skyship' },
  { out: 'sky_rations', need: {'shieldbread': 1, 'smoked_cheese': 1, 'ion_preserve': 1}, t: 120, st: 'bakery', req: 'e8_rations' },
  { out: 'seer_elixir', need: {'starbloom': 4, 'honey': 2}, t: 150, st: 'alchemy' },
  { out: 'aether_ink', need: {'starbloom': 3, 'aether_shard': 2, 'emberstone': 1}, t: 180, st: 'alchemy', req: 'e9_ink' },
  { out: 'rune_scroll', need: {'aether_ink': 1, 'aether_cloth': 1}, t: 200, st: 'scribe' },
  { out: 'star_atlas', need: {'rune_scroll': 3, 'seer_elixir': 2}, t: 360, st: 'scribe', req: 'e9_atlas' },
  { out: 'codex_stars', need: {'star_atlas': 1, 'rune_skyship': 1}, t: 1200, st: 'scribe', req: 'e9_codex' },
  { out: 'marble_block', need: {'skymarble': 4}, t: 150, st: 'mason' },
  { out: 'jarl_statue', need: {'marble_block': 4, 'aether_shard': 4}, t: 400, st: 'mason', req: 'e10_statue' },
  { out: 'crown_jewels', need: {'jarl_circlet': 2, 'aether_shard': 6}, t: 400, st: 'court' },
  { out: 'starsteel_throne', need: {'jarl_statue': 1, 'crown_jewels': 1, 'codex_stars': 1}, t: 1500, st: 'court', req: 'e10_throne' },
  { out: 'royal_banquet', need: {'honeyroast': 1, 'star_mead': 2, 'sky_rations': 1}, t: 240, st: 'bakery', req: 'e10_banquet' },
  // Age III (eras 11–15)
  { out: 'aether_cell', need: {'liquid_aether': 4, 'steam_core': 1}, t: 300, st: 'refine' },
  { out: 'vigor_elixir', need: {'seer_elixir': 1, 'liquid_aether': 3}, t: 260, st: 'refine', req: 'e11_vigor' },
  { out: 'rune_alloy', need: {'rune_ingot': 4, 'liquid_aether': 3}, t: 260, st: 'transmute' },
  { out: 'philosopher_engine', need: {'aether_cell': 2, 'rune_alloy': 2, 'starsteel_throne': 1}, t: 1800, st: 'transmute', req: 'e11_philosopher' },
  { out: 'aether_tart', need: {'cream_cake': 1, 'liquid_aether': 2, 'honey': 2}, t: 200, st: 'bakery', req: 'e11_tart' },
  { out: 'rune_circuit', need: {'quicksilver': 3, 'starsteel_gear': 2}, t: 280, st: 'circuit' },
  { out: 'servo_core', need: {'rune_circuit': 2, 'aether_cell': 1}, t: 420, st: 'circuit', req: 'e12_servo' },
  { out: 'drone_kit', need: {'rune_circuit': 2, 'rune_alloy': 1}, t: 380, st: 'golem' },
  { out: 'rune_golem', need: {'servo_core': 2, 'drone_kit': 2, 'philosopher_engine': 1}, t: 2100, st: 'golem', req: 'e12_golem' },
  { out: 'gear_pie', need: {'guild_pasty': 1, 'honeyroast': 1}, t: 220, st: 'bakery', req: 'e12_pie' },
  { out: 'thunder_cell', need: {'storm_charge': 4, 'aether_cell': 1}, t: 420, st: 'capacitor' },
  { out: 'storm_lantern', need: {'thunder_cell': 1, 'aether_lantern': 2}, t: 480, st: 'capacitor', req: 'e13_lantern' },
  { out: 'stormsteel', need: {'rune_alloy': 2, 'storm_charge': 4}, t: 400, st: 'thunder' },
  { out: 'storm_engine', need: {'stormsteel': 3, 'thunder_cell': 2, 'rune_golem': 1}, t: 2400, st: 'thunder', req: 'e13_engine' },
  { out: 'thunderbread', need: {'shieldbread': 2, 'storm_charge': 2, 'honey': 2}, t: 220, st: 'bakery', req: 'e13_bread' },
  { out: 'rune_glass', need: {'prism_sand': 4, 'emberstone': 2}, t: 300, st: 'glass' },
  { out: 'stained_window', need: {'rune_glass': 3, 'aether_ink': 1}, t: 520, st: 'glass', req: 'e14_window' },
  { out: 'star_lens', need: {'rune_glass': 2, 'aether_cell': 1, 'quicksilver': 2}, t: 560, st: 'orrery' },
  { out: 'grand_orrery', need: {'star_lens': 2, 'stained_window': 2, 'storm_engine': 1}, t: 2800, st: 'orrery', req: 'e14_orrery' },
  { out: 'prism_candy', need: {'honey': 4, 'prism_sand': 1, 'fruit': 4}, t: 180, st: 'bakery', req: 'e14_candy' },
  { out: 'golden_mead', need: {'golden_honey': 4, 'royal_mead': 1}, t: 360, st: 'gmead' },
  { out: 'sunfire_mead', need: {'golden_mead': 2, 'thunder_cell': 1}, t: 600, st: 'gmead', req: 'e15_sunfire' },
  { out: 'gilded_relic', need: {'golden_honey': 3, 'crown_jewels': 1}, t: 560, st: 'mint' },
  { out: 'feast_of_ages', need: {'sunfire_mead': 2, 'royal_banquet': 2, 'grand_orrery': 1}, t: 3200, st: 'mint', req: 'e15_feast' },
  { out: 'golden_honeycake', need: {'golden_honey': 3, 'cream_cake': 1, 'flour': 3}, t: 240, st: 'bakery', req: 'e15_cake' },
  // Age IV (eras 16–20)
  { out: 'pearl_charm', need: {'cloud_pearl': 4, 'rune_ring': 1}, t: 320, st: 'hangar' },
  { out: 'raid_glider', need: {'pearl_charm': 1, 'sky_sail': 2, 'rune_alloy': 1}, t: 480, st: 'hangar', req: 'e16_glider' },
  { out: 'sky_harpoon', need: {'stormsteel': 1, 'cloud_pearl': 3}, t: 420, st: 'arsenal' },
  { out: 'corsair_flagship', need: {'raid_glider': 2, 'sky_harpoon': 2, 'storm_engine': 1}, t: 3000, st: 'arsenal', req: 'e16_flagship' },
  { out: 'cloud_puffs', need: {'cream_cake': 1, 'cloud_pearl': 2, 'flour': 3}, t: 220, st: 'bakery', req: 'e16_puffs' },
  { out: 'obsidian_block', need: {'obsidian': 4, 'rune_alloy': 1}, t: 380, st: 'citadel' },
  { out: 'battle_standard', need: {'obsidian_block': 1, 'storm_canvas': 2}, t: 520, st: 'citadel', req: 'e17_standard' },
  { out: 'dragonglass', need: {'obsidian': 3, 'rune_glass': 2}, t: 440, st: 'lapidary' },
  { out: 'obsidian_throne', need: {'obsidian_block': 3, 'dragonglass': 2, 'grand_orrery': 1}, t: 3300, st: 'lapidary', req: 'e17_throne' },
  { out: 'ember_bun', need: {'thunderbread': 1, 'honey': 3, 'fruit': 3}, t: 230, st: 'bakery', req: 'e17_bun' },
  { out: 'wyvern_saddle', need: {'wyvern_scale': 4, 'aether_cloth': 2}, t: 420, st: 'saddle' },
  { out: 'rider_armor', need: {'wyvern_saddle': 1, 'stormsteel': 2}, t: 560, st: 'saddle', req: 'e18_armor' },
  { out: 'scale_mail', need: {'wyvern_scale': 3, 'rune_alloy': 2}, t: 460, st: 'barracks' },
  { out: 'wyvern_armada', need: {'rider_armor': 2, 'scale_mail': 2, 'corsair_flagship': 1}, t: 3600, st: 'barracks', req: 'e18_armada' },
  { out: 'skyrider_pie', need: {'gear_pie': 1, 'fruit': 4, 'honey': 2}, t: 240, st: 'bakery', req: 'e18_pie' },
  { out: 'dragon_egg', need: {'dragonfire': 4, 'gilded_relic': 1}, t: 520, st: 'hatch' },
  { out: 'egg_lantern', need: {'dragon_egg': 1, 'storm_lantern': 1}, t: 600, st: 'hatch', req: 'e19_lantern' },
  { out: 'dragonsteel', need: {'stormsteel': 2, 'dragonfire': 3}, t: 500, st: 'dforge' },
  { out: 'dragon_crown', need: {'dragon_egg': 2, 'dragonsteel': 2, 'obsidian_throne': 1}, t: 3900, st: 'dforge', req: 'e19_crown' },
  { out: 'dragonfire_roast', need: {'honeyroast': 2, 'dragonfire': 1}, t: 260, st: 'bakery', req: 'e19_roast' },
  { out: 'resonance_core', need: {'star_crystal': 4, 'thunder_cell': 1}, t: 540, st: 'resonate' },
  { out: 'prism_heart', need: {'resonance_core': 1, 'star_lens': 1, 'dragonglass': 1}, t: 660, st: 'resonate', req: 'e20_heart' },
  { out: 'crystal_chime', need: {'star_crystal': 3, 'rune_glass': 1}, t: 480, st: 'sanctum' },
  { out: 'heart_of_sky', need: {'prism_heart': 2, 'dragon_crown': 1, 'wyvern_armada': 1}, t: 4200, st: 'sanctum', req: 'e20_skyheart' },
  { out: 'crystal_sugarcake', need: {'prism_candy': 2, 'golden_honeycake': 1}, t: 260, st: 'bakery', req: 'e20_cake' },
];
const GOOD_REQ = { honey: 'r_bees', honey_cake: 'r_honeybake', honey_loaf: 'r_honeybake', wool: 'r_sheep', yarn: 'r_spin', feast: 'r_feast',
  glowcaps: 'e2_glowcap', glowcap_stew: 'e2_stew', rootbrew: 'e2_brew', aether_cloth: 'e2_weave', rune_cloak: 'e2_cloak', festival_chest: 'e2_festival',
  starore: 'e3_drill', miner_pie: 'e3_pie', rune_ingot: 'e3_smelt', aether_lantern: 'e3_lantern', rune_tools: 'e3_smith', skyforged_blade: 'e3_blade', armory_crate: 'e3_blade',
  volt_milk: 'e4_pasture', rune_butter: 'e4_cream', star_cheese: 'e4_cream', cream_cake: 'e4_cake', ion_preserve: 'e4_smoke', smoked_cheese: 'e4_delicacy', market_hamper: 'e4_hamper',
  skytimber: 'e5_lumber', rune_planks: 'e5_wright', shieldbread: 'e5_bread', rune_shield: 'e5_shields', skyship_rigging: 'e5_dock', export_cargo: 'e5_cargo',
  aether_shard: 'e6_mine', rune_ring: 'e6_jewel', jarl_circlet: 'e6_circlet', star_mead: 'e6_mead', royal_mead: 'e6_royalmead', honeyroast: 'e6_mead', jarl_regalia: 'e6_regalia', emberstone: 'e7_pit', starsteel_gear: 'e7_foundry', steam_core: 'e7_core', rune_clockwork: 'e7_clock', guild_pasty: 'e7_pasty', guild_automaton: 'e7_automaton', cloud_silk: 'e8_harvest', sky_sail: 'e8_sails', storm_canvas: 'e8_canvas', aether_engine: 'e8_yard', sky_rations: 'e8_rations', rune_skyship: 'e8_skyship', starbloom: 'e9_bloom', seer_elixir: 'e9_alchemy', aether_ink: 'e9_ink', rune_scroll: 'e9_scribe', star_atlas: 'e9_atlas', codex_stars: 'e9_codex', skymarble: 'e10_quarry', marble_block: 'e10_mason', jarl_statue: 'e10_statue', crown_jewels: 'e10_court', royal_banquet: 'e10_banquet', starsteel_throne: 'e10_throne',
  liquid_aether: 'e11_well', aether_cell: 'e11_refine', vigor_elixir: 'e11_vigor', rune_alloy: 'e11_transmuter', aether_tart: 'e11_tart', philosopher_engine: 'e11_philosopher', quicksilver: 'e12_spring', rune_circuit: 'e12_lab', servo_core: 'e12_servo', drone_kit: 'e12_golemworks', gear_pie: 'e12_pie', rune_golem: 'e12_golem', storm_charge: 'e13_catcher', thunder_cell: 'e13_capacitor', storm_lantern: 'e13_lantern', stormsteel: 'e13_forge', thunderbread: 'e13_bread', storm_engine: 'e13_engine', prism_sand: 'e14_sands', rune_glass: 'e14_glassworks', stained_window: 'e14_window', star_lens: 'e14_orrery_ws', prism_candy: 'e14_candy', grand_orrery: 'e14_orrery', golden_honey: 'e15_hives', golden_mead: 'e15_meadery', sunfire_mead: 'e15_sunfire', gilded_relic: 'e15_mint', golden_honeycake: 'e15_cake', feast_of_ages: 'e15_feast',
  cloud_pearl: 'e16_nets', pearl_charm: 'e16_hangar', raid_glider: 'e16_glider', sky_harpoon: 'e16_arsenal', cloud_puffs: 'e16_puffs', corsair_flagship: 'e16_flagship', obsidian: 'e17_quarry', obsidian_block: 'e17_works', battle_standard: 'e17_standard', dragonglass: 'e17_lapidary', ember_bun: 'e17_bun', obsidian_throne: 'e17_throne', wyvern_scale: 'e18_aerie', wyvern_saddle: 'e18_saddlery', rider_armor: 'e18_armor', scale_mail: 'e18_barracks', skyrider_pie: 'e18_pie', wyvern_armada: 'e18_armada', dragonfire: 'e19_nest', dragon_egg: 'e19_hatchery', egg_lantern: 'e19_lantern', dragonsteel: 'e19_dforge', dragonfire_roast: 'e19_roast', dragon_crown: 'e19_crown', star_crystal: 'e20_garden', resonance_core: 'e20_resonator', prism_heart: 'e20_heart', crystal_chime: 'e20_sanctum', crystal_sugarcake: 'e20_cake', heart_of_sky: 'e20_skyheart' };
const HARVEST = ['flour', 'vegetables', 'fruit', 'honey', 'wool', 'glowcaps', 'starore', 'volt_milk', 'skytimber', 'aether_shard', 'emberstone', 'cloud_silk', 'starbloom', 'skymarble', 'liquid_aether', 'quicksilver', 'storm_charge', 'prism_sand', 'golden_honey', 'cloud_pearl', 'obsidian', 'wyvern_scale', 'dragonfire', 'star_crystal'],
  CRAFTED = ['bread', 'veg_pie', 'apple_pie', 'honey_cake', 'honey_loaf', 'yarn', 'feast', 'glowcap_stew', 'rootbrew', 'aether_cloth', 'rune_cloak', 'festival_chest', 'miner_pie', 'rune_ingot', 'aether_lantern', 'rune_tools', 'skyforged_blade', 'armory_crate', 'rune_butter', 'star_cheese', 'cream_cake', 'ion_preserve', 'smoked_cheese', 'market_hamper', 'rune_planks', 'shieldbread', 'rune_shield', 'skyship_rigging', 'export_cargo',
  'rune_ring', 'jarl_circlet', 'star_mead', 'royal_mead', 'honeyroast', 'jarl_regalia', 'starsteel_gear', 'steam_core', 'rune_clockwork', 'guild_pasty', 'guild_automaton', 'sky_sail', 'storm_canvas', 'aether_engine', 'sky_rations', 'rune_skyship', 'seer_elixir', 'aether_ink', 'rune_scroll', 'star_atlas', 'codex_stars', 'marble_block', 'jarl_statue', 'crown_jewels', 'royal_banquet', 'starsteel_throne',
  'aether_cell', 'vigor_elixir', 'rune_alloy', 'aether_tart', 'philosopher_engine', 'rune_circuit', 'servo_core', 'drone_kit', 'gear_pie', 'rune_golem', 'thunder_cell', 'storm_lantern', 'stormsteel', 'thunderbread', 'storm_engine', 'rune_glass', 'stained_window', 'star_lens', 'prism_candy', 'grand_orrery', 'golden_mead', 'sunfire_mead', 'gilded_relic', 'golden_honeycake', 'feast_of_ages',
  'pearl_charm', 'raid_glider', 'sky_harpoon', 'cloud_puffs', 'corsair_flagship', 'obsidian_block', 'battle_standard', 'dragonglass', 'ember_bun', 'obsidian_throne', 'wyvern_saddle', 'rider_armor', 'scale_mail', 'skyrider_pie', 'wyvern_armada', 'dragon_egg', 'egg_lantern', 'dragonsteel', 'dragonfire_roast', 'dragon_crown', 'resonance_core', 'prism_heart', 'crystal_chime', 'crystal_sugarcake', 'heart_of_sky'];
const ORDER_POOL = [
  { need: { bread: 3 }, gold: 400, xp: 25 }, { need: { vegetables: 4, fruit: 2 }, gold: 250, xp: 15 },
  { need: { veg_pie: 1 }, gold: 450, xp: 30 }, { need: { flour: 5 }, gold: 200, xp: 12 },
  { need: { apple_pie: 1, bread: 1 }, gold: 520, xp: 35, gem: 1 }, { need: { fruit: 4 }, gold: 180, xp: 10 },
  { need: { bread: 2, vegetables: 2 }, gold: 330, xp: 20 },
  { need: { apple_pie: 2, veg_pie: 2, bread: 3 }, gold: 1100, xp: 60, part: 1 }, { need: { bread: 5, fruit: 6, vegetables: 6 }, gold: 900, xp: 50, part: 1 },
  { need: { honey: 3 }, gold: 160, xp: 12 }, { need: { honey_cake: 1, bread: 1 }, gold: 420, xp: 30 }, { need: { wool: 5 }, gold: 170, xp: 12 },
  { need: { yarn: 2 }, gold: 300, xp: 22 }, { need: { honey_loaf: 1, yarn: 1 }, gold: 520, xp: 40 }, { need: { feast: 1 }, gold: 1500, xp: 90, part: 1 },
  { need: { glowcaps: 6 }, gold: 220, xp: 14 }, { need: { glowcap_stew: 2 }, gold: 380, xp: 26 }, { need: { rootbrew: 2, bread: 2 }, gold: 560, xp: 36 },
  { need: { aether_cloth: 2 }, gold: 760, xp: 44 }, { need: { rune_cloak: 1, rootbrew: 1 }, gold: 1200, xp: 70 }, { need: { festival_chest: 1 }, gold: 4200, xp: 160, part: 1 },
  { need: { starore: 6 }, gold: 260, xp: 16 }, { need: { miner_pie: 2 }, gold: 700, xp: 40 }, { need: { rune_ingot: 3 }, gold: 760, xp: 44 },
  { need: { aether_lantern: 1, rune_ingot: 1 }, gold: 900, xp: 52 }, { need: { rune_tools: 2 }, gold: 1550, xp: 80 }, { need: { armory_crate: 1 }, gold: 9000, xp: 300, part: 1 },
  { need: { volt_milk: 6 }, gold: 300, xp: 18 }, { need: { rune_butter: 2, bread: 2 }, gold: 450, xp: 28 }, { need: { star_cheese: 2 }, gold: 720, xp: 42 },
  { need: { cream_cake: 2 }, gold: 1000, xp: 56 }, { need: { ion_preserve: 2, smoked_cheese: 1 }, gold: 1700, xp: 90 }, { need: { market_hamper: 1 }, gold: 15000, xp: 480, part: 1 },
  { need: { skytimber: 6 }, gold: 340, xp: 20 }, { need: { rune_planks: 3 }, gold: 560, xp: 34 }, { need: { shieldbread: 2 }, gold: 1200, xp: 64 },
  { need: { rune_shield: 2 }, gold: 1700, xp: 90 }, { need: { skyship_rigging: 1, rune_shield: 1 }, gold: 2000, xp: 110 }, { need: { export_cargo: 1 }, gold: 36000, xp: 900, part: 1, gem: 3 },
  { need: {'aether_shard': 8}, gold: 500, xp: 30 },
  { need: {'rune_ring': 1, 'star_mead': 1}, gold: 2000, xp: 90 },
  { need: {'jarl_circlet': 1}, gold: 4000, xp: 150 },
  { need: {'royal_mead': 2}, gold: 3800, xp: 140 },
  { need: {'honeyroast': 1, 'rune_ring': 1}, gold: 3000, xp: 120 },
  { need: {'jarl_regalia': 1}, gold: 65000, xp: 1400, part: 1, gem: 5 },
  { need: {'emberstone': 8}, gold: 600, xp: 34 },
  { need: {'starsteel_gear': 2}, gold: 2200, xp: 100 },
  { need: {'steam_core': 1, 'guild_pasty': 1}, gold: 4600, xp: 180 },
  { need: {'rune_clockwork': 1}, gold: 4400, xp: 170 },
  { need: {'guild_pasty': 2}, gold: 2800, xp: 120 },
  { need: {'guild_automaton': 1}, gold: 105000, xp: 2000, part: 1, gem: 6 },
  { need: {'cloud_silk': 8}, gold: 700, xp: 38 },
  { need: {'sky_sail': 1, 'sky_rations': 1}, gold: 4400, xp: 170 },
  { need: {'storm_canvas': 1}, gold: 4200, xp: 160 },
  { need: {'aether_engine': 1}, gold: 8200, xp: 260 },
  { need: {'sky_rations': 2}, gold: 4600, xp: 170 },
  { need: {'rune_skyship': 1}, gold: 160000, xp: 2800, part: 1, gem: 8 },
  { need: {'starbloom': 8}, gold: 800, xp: 42 },
  { need: {'seer_elixir': 2}, gold: 3500, xp: 140 },
  { need: {'aether_ink': 2}, gold: 4700, xp: 180 },
  { need: {'rune_scroll': 1, 'seer_elixir': 1}, gold: 6200, xp: 220 },
  { need: {'star_atlas': 1}, gold: 14000, xp: 420 },
  { need: {'codex_stars': 1}, gold: 240000, xp: 3800, part: 1, gem: 10 },
  { need: {'skymarble': 8}, gold: 900, xp: 46 },
  { need: {'marble_block': 3}, gold: 2900, xp: 120 },
  { need: {'jarl_statue': 1}, gold: 7600, xp: 260 },
  { need: {'crown_jewels': 1}, gold: 14500, xp: 440 },
  { need: {'royal_banquet': 1}, gold: 6800, xp: 240 },
  { need: {'starsteel_throne': 1}, gold: 380000, xp: 5200, part: 1, gem: 15 },
  { need: {'liquid_aether': 8}, gold: 1200, xp: 60 },
  { need: {'aether_cell': 1}, gold: 9500, xp: 300 },
  { need: {'vigor_elixir': 1, 'aether_tart': 1}, gold: 10000, xp: 320 },
  { need: {'rune_alloy': 2}, gold: 14000, xp: 420 },
  { need: {'aether_tart': 2}, gold: 8000, xp: 260 },
  { need: {'philosopher_engine': 1}, gold: 600000, xp: 8000, part: 1, gem: 20 },
  { need: {'quicksilver': 8}, gold: 1400, xp: 66 },
  { need: {'rune_circuit': 2}, gold: 12000, xp: 380 },
  { need: {'servo_core': 1}, gold: 19000, xp: 560 },
  { need: {'drone_kit': 1, 'gear_pie': 1}, gold: 19500, xp: 580 },
  { need: {'gear_pie': 2}, gold: 10000, xp: 320 },
  { need: {'rune_golem': 1}, gold: 950000, xp: 11000, part: 1, gem: 25 },
  { need: {'storm_charge': 8}, gold: 1600, xp: 72 },
  { need: {'thunder_cell': 1}, gold: 16000, xp: 480 },
  { need: {'storm_lantern': 1}, gold: 22000, xp: 640 },
  { need: {'stormsteel': 2}, gold: 30000, xp: 820 },
  { need: {'thunderbread': 2}, gold: 7600, xp: 250 },
  { need: {'storm_engine': 1}, gold: 1500000, xp: 15000, part: 1, gem: 30 },
  { need: {'prism_sand': 8}, gold: 1800, xp: 78 },
  { need: {'rune_glass': 3}, gold: 12500, xp: 400 },
  { need: {'stained_window': 1}, gold: 24000, xp: 700 },
  { need: {'star_lens': 1, 'prism_candy': 1}, gold: 31000, xp: 860 },
  { need: {'prism_candy': 3}, gold: 8600, xp: 280 },
  { need: {'grand_orrery': 1}, gold: 2400000, xp: 20000, part: 1, gem: 35 },
  { need: {'golden_honey': 8}, gold: 2000, xp: 84 },
  { need: {'golden_mead': 2}, gold: 19000, xp: 560 },
  { need: {'sunfire_mead': 1}, gold: 38000, xp: 1000 },
  { need: {'gilded_relic': 1, 'golden_honeycake': 1}, gold: 31000, xp: 860 },
  { need: {'golden_honeycake': 2}, gold: 11500, xp: 360 },
  { need: {'feast_of_ages': 1}, gold: 3600000, xp: 26000, part: 1, gem: 50 },
  { need: {'cloud_pearl': 8}, gold: 2200, xp: 90 },
  { need: {'pearl_charm': 1}, gold: 14000, xp: 420 },
  { need: {'raid_glider': 1}, gold: 32000, xp: 880 },
  { need: {'sky_harpoon': 2}, gold: 46000, xp: 1200 },
  { need: {'cloud_puffs': 2}, gold: 12500, xp: 380 },
  { need: {'corsair_flagship': 1}, gold: 5200000, xp: 34000, part: 1, gem: 60 },
  { need: {'obsidian': 8}, gold: 2400, xp: 96 },
  { need: {'obsidian_block': 2}, gold: 44000, xp: 1150 },
  { need: {'battle_standard': 1}, gold: 38000, xp: 1000 },
  { need: {'dragonglass': 1, 'ember_bun': 1}, gold: 26000, xp: 760 },
  { need: {'ember_bun': 3}, gold: 16000, xp: 470 },
  { need: {'obsidian_throne': 1}, gold: 7400000, xp: 42000, part: 1, gem: 70 },
  { need: {'wyvern_scale': 8}, gold: 2600, xp: 102 },
  { need: {'wyvern_saddle': 2}, gold: 42000, xp: 1100 },
  { need: {'rider_armor': 1}, gold: 44000, xp: 1150 },
  { need: {'scale_mail': 1, 'skyrider_pie': 1}, gold: 30000, xp: 860 },
  { need: {'skyrider_pie': 3}, gold: 18000, xp: 520 },
  { need: {'wyvern_armada': 1}, gold: 10500000, xp: 52000, part: 1, gem: 80 },
  { need: {'dragonfire': 8}, gold: 2800, xp: 108 },
  { need: {'dragon_egg': 1}, gold: 36000, xp: 980 },
  { need: {'egg_lantern': 1}, gold: 60000, xp: 1500 },
  { need: {'dragonsteel': 2}, gold: 78000, xp: 1900 },
  { need: {'dragonfire_roast': 3}, gold: 21000, xp: 600 },
  { need: {'dragon_crown': 1}, gold: 15000000, xp: 64000, part: 1, gem: 90 },
  { need: {'star_crystal': 8}, gold: 3000, xp: 114 },
  { need: {'resonance_core': 1}, gold: 33000, xp: 920 },
  { need: {'prism_heart': 1}, gold: 72000, xp: 1750 },
  { need: {'crystal_chime': 1, 'crystal_sugarcake': 1}, gold: 38000, xp: 1000 },
  { need: {'crystal_sugarcake': 3}, gold: 23000, xp: 650 },
  { need: {'heart_of_sky': 1}, gold: 22000000, xp: 80000, part: 1, gem: 120 },
];
const goodOK = g => !GOOD_REQ[g] || rDone(GOOD_REQ[g]);
const orderOK = o => Object.keys(o.need).every(goodOK);
/* Orders favour goods from the current era (and the one before), so later eras aren't flooded with Era 1 bread orders. */
const goodEra = g => { const r = GOOD_REQ[g]; if (!r || /^[rs]_/.test(r)) return 1; const m = r.match(/^[es](\d+)_/); return m ? +m[1] : 1; };
const orderEra = o => Math.max(...Object.keys(o.need).map(goodEra));
function pickOrder(pool) {
  const w = pool.map(o => { const d = S.era - orderEra(o); return d <= 0 ? 6 : d === 1 ? 3 : d === 2 ? 1 : 0.25; });
  let r = Math.random() * w.reduce((a, b) => a + b, 0);
  for (let k = 0; k < pool.length; k++) { r -= w[k]; if (r <= 0) return pool[k]; }
  return pool[pool.length - 1];
}
let orders = ORDER_POOL.slice(0, 3).map(o => ({ ...o }));
function rDone(id) { if (id && id.endsWith('_calling')) return !!S.cls && S.era >= +id.slice(1, id.indexOf('_')); return !!(S.rdone && S.rdone[id]); }
const ups = new Map();   // building <g> -> { end, total, to, chip }
const GIFTS = [
  { from: 'Lena', col: '#E8463A', k: 'gold', n: 250 }, { from: 'Marco', col: '#2F63D6', k: 'fruit', n: 3 },
  { from: '@alliance', col: '#7B45E0', k: 'gem', n: 1 }, { from: 'Sofia', col: '#3E9B1F', k: 'flour', n: 4 },
  { from: '@daily', col: '#F29A1E', k: 'supplies', n: 150 }, { from: 'Erik', col: '#0FA3C4', k: 'hinge', n: 1 },
];
/* Vault parts: rare tools for storage upgrades. Earned from gifts, quests and events, or bought with Stargems. */
const PARTS = { bolt: 8, hinge: 12, vlock: 20 };   // Stargem price per part
const PART_KEYS = Object.keys(PARTS);
/* Vault tools live in their own magic storage (the Rune Vault): they never use Clan Storage space. Max 1000 of each. */
/* The Rune Vault building holds the vault tools: 30 of each at level 1, +15 per level. (Goods storage only grows by spending tools.)
   Tools a player already has above the limit are kept; new ones only fit while below it. */
const vaultLvl = () => Math.max(1, ...$$('.bld[data-b=storehouse]').map(g => +g.dataset.lvl || 1));
const partCap = (lvl = vaultLvl()) => 30 + 15 * (lvl - 1);
function addPart(k, n = 1) { S.parts[k] = n > 0 ? Math.max(S.parts[k], Math.min(partCap(), S.parts[k] + n)) : Math.max(0, S.parts[k] + n); }
const randPart = () => { const r = Math.random(); return r < 0.5 ? 'bolt' : r < 0.85 ? 'hinge' : 'vlock'; };   // aether locks are the rarest
const toolsAt = (base, lvl) => Math.ceil(base * Math.pow(1.3, lvl - 1));   // every storage level needs more tools than the last
const storeNeed = lvl => ({ parts: { bolt: toolsAt(3, lvl), hinge: toolsAt(2, lvl), vlock: toolsAt(1, lvl) }, cap: Math.round(S.cap.store * 1.3 / 10) * 10 });
/* Real storage only grows with vault tools. On top: +10 space per Great Hall level and +20 for every new era. */
function ghBonus() { const g = document.querySelector('.bld[data-b=town_hall]'); return g ? Math.max(0, +g.dataset.lvl - 1) : 0; }
/* Runecoin and Starsteel limits grow every era (Age II jumps much higher). S.cap.gold/sup are the base limits for Era 1. */
const ERA_GOLD = [1, 1.6, 2.4, 3.6, 5, 9, 12, 16, 21, 28, 45, 65, 95, 135, 190, 300, 400, 540, 720, 960], ERA_SUP = [1, 1.5, 2.2, 3.2, 4.4, 7, 9.5, 12.5, 16, 21, 32, 45, 62, 85, 115, 170, 225, 300, 400, 530];
const eraMul = (t) => t[Math.min(t.length, S.era) - 1] * Math.pow(1.3, Math.max(0, S.era - t.length));
/* Runecoin Treasury / Starsteel Depot: one of each per island; every level raises that limit by 15%. */
const STORE_BLD = { gold: 'coin_hoard', supplies: 'steel_depot' }, STORE_PCT = 15;
const storeBldLvl = k => { const g = $(`.bld[data-b=${STORE_BLD[k]}]`); return g ? +g.dataset.lvl || 1 : 0; };
const storeBoost = (k, lvl = storeBldLvl(k)) => 1 + STORE_PCT / 100 * lvl;
function capG() { return Math.round(S.cap.gold * storeBoost('gold') * eraMul(ERA_GOLD) * (1 + 0.05 * ghBonus()) * (rDone('s10_treasury') ? 1.25 : 1) * (rDone('s15_gold') ? 1.25 : 1) * (rDone('s19_hoard') ? 1.25 : 1) / 100) * 100; }
function capS() { return Math.round(S.cap.sup * storeBoost('supplies') * eraMul(ERA_SUP) * (1 + 0.05 * ghBonus()) / 100) * 100; }
function capB() { return Math.round((relic('frost') ? 1.05 : 1) * capB0()); }
function capB0() { return (rDone('s17_walls') ? 100 : 0) + S.cap.store + 10 * ghBonus() + 20 * (S.era - 1) + [0, 0, 100, 250, 450, 700][Math.min(5, Math.ceil(S.era / 5))]; }   // each new Age adds storage space
const storeUsed = () => Object.values(S.store).reduce((a, b) => a + b, 0);
const get = (o, p) => p.split('.').reduce((a, k) => (a || {})[k], o);
const tr = (k, v = {}) => (get(L, k) || get(LOCALES.en, k) || k).replace(/\{(\w+)\}/g, (_, n) => v[n] ?? '');
const nf = n => new Intl.NumberFormat(lang).format(n);

function render() {
  scheduleSave();
  S.seen = S.seen || {}; for (const k in S.store) if (S.store[k] > 0) S.seen[k] = 1; if (!S.since) S.since = Date.now();
  $('#v-gold').textContent = nf(S.gold); $('#v-sup').textContent = nf(S.sup); $('#v-gem').textContent = nf(S.gem);
  $('#f-gold').style.width = Math.min(100, S.gold / capG() * 100) * .92 + '%';
  $('#f-sup').style.width = Math.min(100, S.sup / capS() * 100) * .92 + '%';
  bumpRes();
  $('#r-gold').classList.toggle('full', S.gold >= capG()); $('#r-sup').classList.toggle('full', S.sup >= capS());
  $('#r-gold').title = `${nf(S.gold)} / ${nf(capG())}`; $('#r-sup').title = `${nf(S.sup)} / ${nf(capS())}`;
  $('#xpbar').style.width = Math.min(100, S.xp / xpNeed(S.lvl) * 100) + '%'; $('#lvl').textContent = S.lvl;
  const free = S.builders - ups.size; $('#bcount').textContent = `${free}/${S.builders}`; $('#builders').classList.toggle('full', free === 0);
  const gl = GIFTS.length; $('#gbadge').textContent = gl; $('#gbadge').style.display = gl ? '' : 'none';
  try { renderRBadge(); } catch (e) {}
  const open = quests().filter(q => q.p >= q.n && !S.claimed[q.id]).length + (S.daily.tasks.length && dailyDone() && !S.daily.claimed ? 1 : 0);
  $('#qbadge').textContent = open || ''; $('#qbadge').style.display = open ? '' : 'none';
}
function setLang(l) {
  lang = l; L = LOCALES[l]; document.documentElement.lang = l;
  $$('[data-i18n]').forEach(el => el.textContent = tr(el.dataset.i18n));
  $$('[data-i18n-title]').forEach(el => el.title = tr(el.dataset.i18nTitle));
  $$('[data-lang]').forEach(b => b.classList.toggle('on', b.dataset.lang === l));
  $$('.res[data-full]').forEach(e => e.dataset.full = tr('ui.full'));
  requestAnimationFrame(fitLabels);
  render(); if (cur && $('#p-building').classList.contains('on')) openBuilding(cur); renderQuests(); renderShop(); renderStorage(); renderCraft(); renderOrders(); renderGifts();
}
let toastT;
/* The real visible height. iPhone Safari (and home-screen apps) report CSS screen-height units wrongly in landscape,
   which squeezed the buttons upwards and pushed windows off the top; everything is sized from this measured value. */
function setAppH() { const h = Math.round(window.visualViewport ? Math.max(visualViewport.height, innerHeight) : innerHeight); document.documentElement.style.setProperty('--apph', h + 'px'); }
setAppH(); addEventListener('resize', setAppH); addEventListener('resize', () => { clearTimeout(setAppH.t); setAppH.t = setTimeout(() => { if (document.querySelector('#p-research.on')) { renderResearch.keep = 1; renderResearch(); renderResearch.keep = 0; } }, 250); }); addEventListener('orientationchange', () => [60, 300, 800].forEach(t => setTimeout(setAppH, t)));
if (window.visualViewport) visualViewport.addEventListener('resize', setAppH);
/* An invite link (/?invite=CODE) is remembered until the player has an account to attach it to. */
try { const ic = new URLSearchParams(location.search).get('invite'); if (ic && /^[A-Za-z0-9]{6}$/.test(ic)) { localStorage.setItem('sv_invite', ic.toUpperCase()); const q = new URLSearchParams(location.search); q.delete('invite'); history.replaceState(null, '', location.pathname + (q.toString() ? '?' + q : '')); } } catch (e) {}
/* ---------- sound ----------
   Everything is synthesised with Web Audio (no sound files). Sound effects and music can be switched off separately. */
const SND = { on: (localStorage.getItem('sv_snd') || 'on') === 'on', music: (localStorage.getItem('sv_mus') || 'on') === 'on' };
let AC = null, master = null, musicBus = null;
function audio() {
  if (!AC) { const C = window.AudioContext || window.webkitAudioContext; if (!C) return null; AC = new C(); master = AC.createGain(); master.gain.value = 0.55; master.connect(AC.destination);
    musicBus = AC.createGain(); musicBus.gain.value = 0.16; musicBus.connect(master); }
  if (AC.state === 'suspended') AC.resume();
  return AC;
}
function tone(f, t0, dur, type = 'sine', vol = 0.2, slide = 0, bus = null) {
  const a = audio(); if (!a) return; const t = a.currentTime + t0, o = a.createOscillator(), g = a.createGain();
  o.type = type; o.frequency.setValueAtTime(f, t); if (slide) o.frequency.exponentialRampToValueAtTime(Math.max(30, f * slide), t + dur);
  g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + 0.012); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  o.connect(g); g.connect(bus || master); o.start(t); o.stop(t + dur + 0.05);
}
function noise(t0, dur, vol = 0.15, hp = 800) {
  const a = audio(); if (!a) return; const t = a.currentTime + t0, n = a.sampleRate * dur, buf = a.createBuffer(1, n, a.sampleRate), d = buf.getChannelData(0);
  for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / n);
  const src = a.createBufferSource(), f = a.createBiquadFilter(), g = a.createGain(); src.buffer = buf; f.type = 'highpass'; f.frequency.value = hp; g.gain.value = vol;
  src.connect(f); f.connect(g); g.connect(master); src.start(t);
}
const SFX = {
  coin() { tone(1318, 0, 0.07, 'square', 0.05); tone(1976, 0.05, 0.14, 'square', 0.045); },
  goods() { tone(784, 0, 0.08, 'triangle', 0.12); tone(1175, 0.06, 0.12, 'triangle', 0.1); },
  click() { tone(520, 0, 0.05, 'triangle', 0.07, 1.4); },
  open() { tone(392, 0, 0.09, 'triangle', 0.08, 1.5); },
  build() { noise(0, 0.07, 0.18, 1200); noise(0.16, 0.07, 0.15, 1200); noise(0.32, 0.09, 0.2, 900); },
  done() { [523, 659, 784, 1047].forEach((f, i) => tone(f, i * 0.08, 0.25, 'triangle', 0.12)); },
  levelup() { [392, 523, 659, 784, 1047].forEach((f, i) => tone(f, i * 0.07, 0.3, 'square', 0.06)); [523, 659, 784].forEach(f => tone(f, 0.38, 0.7, 'triangle', 0.08)); },
  error() { tone(196, 0, 0.12, 'sawtooth', 0.06); tone(147, 0.1, 0.16, 'sawtooth', 0.06); },
  rumble() { tone(55, 0, 2.4, 'sawtooth', 0.05, 0.6); noise(0, 2.2, 0.06, 120); },
  whoosh() { noise(0, 0.6, 0.08, 1400); tone(300, 0, 0.5, 'sine', 0.04, 3); },
  chime() { [659, 784, 988, 1319].forEach((f, i) => tone(f, i * 0.09, 0.9, 'triangle', 0.06)); },
  rise() { [196, 262, 330, 392, 523].forEach((f, i) => tone(f, i * 0.35, 1.6, 'triangle', 0.06)); noise(0, 2.4, 0.03, 2500); },
  thunder() { noise(0.35, 2.4, 0.14, 220); tone(48, 0.35, 2, 'sawtooth', 0.06, 0.5); },
  strike() { tone(58, 0, 1.2, 'sine', 0.03, 0.8); noise(1.15, 0.25, 0.22, 3200); noise(1.2, 2.6, 0.16, 240); tone(44, 1.2, 2.2, 'sawtooth', 0.07, 0.5); },
  pop() { tone(520, 0, 0.12, 'triangle', 0.08, 1.8); },
  age() { [130.8, 196, 261.6, 329.6, 392, 523.3].forEach((f, i) => tone(f, i * 0.12, 2.6, 'triangle', 0.09)); noise(0, 1.2, 0.05, 3000); },
};
function play(name) { if (!SND.on) return; try { SFX[name] && SFX[name](); } catch (e) {} }
/* Gentle generative music: a slow Nordic chord loop with a soft pentatonic melody on top. */
const CHORDS = [[220, 261.6, 329.6], [196, 246.9, 293.7], [174.6, 220, 261.6], [196, 246.9, 329.6]], PENTA = [440, 523.3, 587.3, 659.3, 784, 880];
let musicTimer = null, bar = 0;
function musicBar() {
  if (!SND.music || document.hidden || !AC) return;
  const c = CHORDS[bar++ % CHORDS.length];
  c.forEach(f => { tone(f, 0, 3.4, 'triangle', 0.05, 0, musicBus); tone(f * 1.003, 0, 3.4, 'sine', 0.04, 0, musicBus); });
  tone(c[0] / 2, 0, 3.2, 'sine', 0.06, 0, musicBus);
  for (let k = 0; k < 4; k++) if (Math.random() < 0.6) tone(PENTA[Math.random() * PENTA.length | 0], k * 0.8 + 0.2, 0.9, 'sine', 0.05, 0, musicBus);
}
function startMusic() { if (musicTimer || !SND.music) return; audio(); musicBar(); musicTimer = setInterval(musicBar, 3200); }
function stopMusic() { clearInterval(musicTimer); musicTimer = null; }
/* Story theme: an original, gentle Viking-style tune (D dorian, 66 bpm, 8 bars that loop). A plucked lyre (Karplus-Strong string),
   a low bowed drone like a tagelharpa, soft "ooh" voices, a breathy wooden flute from the second pass on and a muffled frame drum,
   all in a hall reverb. scheduleTheme works on the live context and on an OfflineAudioContext, so the preview video uses the same music. */
const TH = { bpm: 66, bars: [[50, 57, 62, 65], [50, 57, 62, 65], [48, 55, 60, 64], [50, 57, 62, 65], [53, 60, 65, 69], [48, 55, 60, 64], [46, 53, 58, 62], [50, 57, 62, 65]],
  mel: [[[69, 3], [67, 1]], [[65, 2], [64, 1], [62, 1]], [[64, 2], [60, 2]], [[62, 4]], [[65, 2], [67, 1], [69, 1]], [[67, 3], [64, 1]], [[65, 2], [64, 1], [60, 1]], [[62, 4]]] };
const thBeat = 60 / TH.bpm, TH_LOOP = TH.bars.length * 4 * thBeat;
const midi = m => 440 * Math.pow(2, (m - 69) / 12);
let thSeed = 11; const thRnd = () => (thSeed = (thSeed * 16807) % 2147483647) / 2147483647;
function thFx(a, out) {   // dry + hall reverb, made once per output
  if (out.__thIn) return out.__thIn;
  const inp = a.createGain(), dry = a.createGain(), wet = a.createGain(), cv = a.createConvolver(), len = Math.floor(a.sampleRate * 3.2), ir = a.createBuffer(2, len, a.sampleRate);
  for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c); for (let i = 0; i < len; i++) d[i] = (thRnd() * 2 - 1) * Math.pow(1 - i / len, 2.6) * (i < a.sampleRate * 0.02 ? i / (a.sampleRate * 0.02) : 1); }
  cv.buffer = ir; dry.gain.value = 0.72; wet.gain.value = 0.42; inp.connect(dry); dry.connect(out); inp.connect(cv); cv.connect(wet); wet.connect(out);
  return (out.__thIn = inp);
}
function thPluck(a, out, f, t, vol) {   // Karplus-Strong plucked string, cached per pitch
  a.__pl = a.__pl || {}; let buf = a.__pl[f];
  if (!buf) {
    const sr = a.sampleRate, n = Math.floor(sr * 3), N = Math.max(2, Math.round(sr / f)); buf = a.createBuffer(1, n, sr); const d = buf.getChannelData(0);
    for (let i = 0; i < N; i++) d[i] = thRnd() * 2 - 1;
    for (let i = 1; i < N; i++) d[i] = (d[i] + d[i - 1]) * 0.5;                    // soften the pick
    for (let i = N; i < n; i++) d[i] = 0.4985 * (d[i - N] + (i - N - 1 >= 0 ? d[i - N - 1] : 0));
    a.__pl[f] = buf;
  }
  const s = a.createBufferSource(), lp = a.createBiquadFilter(), g = a.createGain(); s.buffer = buf; lp.type = 'lowpass'; lp.frequency.value = 2400; g.gain.value = vol;
  s.connect(lp); lp.connect(g); g.connect(out); s.start(t);
}
function thFlute(a, out, f, t, dur, vol) {   // wooden flute: soft sine body, a touch of 2nd harmonic, breath noise and a late vibrato
  const o = a.createOscillator(), o2 = a.createOscillator(), g = a.createGain(), g2 = a.createGain(), l = a.createOscillator(), lg = a.createGain();
  o.type = 'sine'; o2.type = 'sine'; o.frequency.value = f; o2.frequency.value = f * 2; l.frequency.value = 4.6;
  lg.gain.setValueAtTime(0, t); lg.gain.linearRampToValueAtTime(f * 0.005, t + Math.min(0.9, dur * 0.7)); l.connect(lg); lg.connect(o.frequency); lg.connect(o2.frequency);
  g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + 0.18); g.gain.setValueAtTime(vol, t + dur * 0.7); g.gain.exponentialRampToValueAtTime(0.0001, t + dur + 0.25);
  g2.gain.value = 0.12; o.connect(g); o2.connect(g2); g2.connect(g); g.connect(out);
  const n = Math.floor(a.sampleRate * (dur + 0.3)), nb = a.createBuffer(1, n, a.sampleRate), nd = nb.getChannelData(0); for (let i = 0; i < n; i++) nd[i] = thRnd() * 2 - 1;
  const ns = a.createBufferSource(), bp = a.createBiquadFilter(), ng = a.createGain(); ns.buffer = nb; bp.type = 'bandpass'; bp.frequency.value = f * 2; bp.Q.value = 3;
  ng.gain.setValueAtTime(0.0001, t); ng.gain.exponentialRampToValueAtTime(vol * 0.5, t + 0.08); ng.gain.exponentialRampToValueAtTime(vol * 0.12, t + 0.35); ng.gain.exponentialRampToValueAtTime(0.0001, t + dur + 0.2);
  ns.connect(bp); bp.connect(ng); ng.connect(out); ns.start(t);
  [o, o2, l].forEach(x => { x.start(t); x.stop(t + dur + 0.35); });
}
function thBow(a, out, f, t, dur, vol, cut = 520) {   // bowed drone / soft voices: detuned saws through a low filter, slow swell
  const lp = a.createBiquadFilter(), g = a.createGain(); lp.type = 'lowpass'; lp.frequency.value = cut; lp.Q.value = 0.4;
  g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + Math.min(1.6, dur * 0.4)); g.gain.setValueAtTime(vol, t + dur * 0.75); g.gain.exponentialRampToValueAtTime(0.0001, t + dur + 0.8);
  [-6, 5].forEach(c => { const o = a.createOscillator(); o.type = 'sawtooth'; o.frequency.value = f; o.detune.value = c; o.connect(lp); o.start(t); o.stop(t + dur + 0.9); });
  lp.connect(g); g.connect(out);
}
function thDrum(a, out, t, vol) {   // muffled frame drum
  const o = a.createOscillator(), g = a.createGain(); o.type = 'sine'; o.frequency.setValueAtTime(78, t); o.frequency.exponentialRampToValueAtTime(48, t + 0.35);
  g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + 0.015); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.7); o.connect(g); g.connect(out); o.start(t); o.stop(t + 0.75);
  const n = Math.floor(a.sampleRate * 0.15), b = a.createBuffer(1, n, a.sampleRate), d = b.getChannelData(0); for (let i = 0; i < n; i++) d[i] = (thRnd() * 2 - 1) * Math.pow(1 - i / n, 4);
  const s = a.createBufferSource(), f = a.createBiquadFilter(), ng = a.createGain(); s.buffer = b; f.type = 'lowpass'; f.frequency.value = 380; ng.gain.value = vol * 0.5;
  s.connect(f); f.connect(ng); ng.connect(out); s.start(t);
}
/* ---- the story score: one short cue per scene, timed to the picture, all built on the same Starvane melody ---- */
function thPan(a, out, p) { out.__pan = out.__pan || {}; if (!out.__pan[p]) { const s = a.createStereoPanner(); s.pan.value = p; s.connect(out); out.__pan[p] = s; } return out.__pan[p]; }
function thHorn(a, out, f, t, dur, vol) {   // warm horn: detuned saws, a filter that opens with the breath, slight vibrato
  const lp = a.createBiquadFilter(), g = a.createGain(), l = a.createOscillator(), lg = a.createGain(); lp.type = 'lowpass'; lp.Q.value = 0.8;
  lp.frequency.setValueAtTime(250, t); lp.frequency.linearRampToValueAtTime(1500, t + 0.14); lp.frequency.linearRampToValueAtTime(950, t + 0.5);
  g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + 0.13); g.gain.setValueAtTime(vol * 0.85, t + dur * 0.7); g.gain.exponentialRampToValueAtTime(0.0001, t + dur + 0.35);
  l.frequency.value = 4.8; lg.gain.setValueAtTime(0, t); lg.gain.linearRampToValueAtTime(f * 0.004, t + Math.min(0.8, dur)); l.connect(lg);
  [-4, 4, -1200].forEach((c, k) => { const o = a.createOscillator(), og = a.createGain(); o.type = 'sawtooth'; o.frequency.value = f; o.detune.value = c; og.gain.value = k === 2 ? 0.3 : 0.5; lg.connect(o.frequency); o.connect(og); og.connect(lp); o.start(t); o.stop(t + dur + 0.4); });
  l.start(t); l.stop(t + dur + 0.4); lp.connect(g); g.connect(out);
}
function thChoir(a, out, f, t, dur, vol) {   // "aah" voices: three detuned saws through two vowel formants, slow swell
  const g = a.createGain(), mix = a.createGain(); mix.gain.value = 1;
  [[750, 6, 1], [1150, 7, 0.55], [2600, 9, 0.12]].forEach(([fq, q, v]) => { const bp = a.createBiquadFilter(), bg = a.createGain(); bp.type = 'bandpass'; bp.frequency.value = fq; bp.Q.value = q; bg.gain.value = v; mix.connect(bp); bp.connect(bg); bg.connect(g); });
  g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + Math.min(0.9, dur * 0.5)); g.gain.setValueAtTime(vol, t + dur * 0.75); g.gain.exponentialRampToValueAtTime(0.0001, t + dur + 0.9);
  [-9, 0, 8].forEach(c => { const o = a.createOscillator(); o.type = 'sawtooth'; o.frequency.value = f; o.detune.value = c; o.connect(mix); o.start(t); o.stop(t + dur + 1); });
  g.connect(out);
}
function thBell(a, out, f, t, vol) {   // small bell / chime
  [[1, 1, 2.2], [2.76, 0.45, 1.2], [5.4, 0.25, 0.6], [8.93, 0.12, 0.35]].forEach(([r, v, d]) => {
    const o = a.createOscillator(), g = a.createGain(); o.frequency.value = f * r; g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol * v, t + 0.004); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    o.connect(g); g.connect(out); o.start(t); o.stop(t + d + 0.05); });
}
function thTimp(a, out, f, t, vol) {   // timpani-like drum tuned to the key
  const o = a.createOscillator(), g = a.createGain(); o.frequency.setValueAtTime(f * 1.06, t); o.frequency.exponentialRampToValueAtTime(f, t + 0.08);
  g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + 0.01); g.gain.exponentialRampToValueAtTime(0.0001, t + 1.4); o.connect(g); g.connect(out); o.start(t); o.stop(t + 1.5);
  thDrum(a, out, t, vol * 0.5);
}
function thThunder(a, out, t, vol) {
  const n = Math.floor(a.sampleRate * 3.5), b = a.createBuffer(1, n, a.sampleRate), d = b.getChannelData(0); let lo = 0;
  for (let i = 0; i < n; i++) { lo += ((thRnd() * 2 - 1) - lo) * 0.06; const k = i / a.sampleRate; d[i] = lo * (k < 0.05 ? k / 0.05 : Math.exp(-(k - 0.05) * 1.1)) * (1 + 0.6 * Math.sin(k * 9)); }
  const s = a.createBufferSource(), lp = a.createBiquadFilter(), g = a.createGain(); s.buffer = b; lp.type = 'lowpass'; lp.frequency.value = 420; g.gain.value = vol * 4;
  s.connect(lp); lp.connect(g); g.connect(out); s.start(t);
  thTimp(a, out, 49, t, vol); thDrum(a, out, t + 0.02, vol);
}
/* A cue is written in beats (6 beats per scene, stretched to the scene's length). m: MIDI note, d: length in beats. */
const N = (s, ...ms) => ms.map(m => [s, m]);
const CUES = {
  storm: { pad: [[0, 6, [38, 45]]], choir: [[0, 1.4, [50, 57, 62]], [1.4, 4.6, [46, 58, 62, 65]]], thunderAt: 1.16,
           lyre: [[3, 74], [3.5, 72], [4, 70], [4.5, 69], [5, 67]], drum: [[5, 0.15]] },
  lonely: { pad: [[0, 6, [38]]], lyre: [[0, 50], [0.5, 57], [1, 62], [1.5, 65], [2, 62], [3, 50], [3.5, 57], [4, 62], [4.5, 65]],
            flute: [[0.4, 69, 1.4], [1.8, 67, 0.6], [2.4, 65, 0.6], [3, 64, 1], [4, 62, 2]] },
  hope: { bells: [[0.25, 86], [0.55, 81], [0.9, 89], [1.3, 93]], lyre: [[0, 53], [0.5, 60], [1, 65], [1.5, 69], [2, 72], [3, 48], [3.5, 55], [4, 60], [4.5, 64], [5, 67]],
          choir: [[0, 3, [53, 60, 65]], [3, 3, [48, 55, 64]]], flute: [[0.5, 74, 1], [1.5, 76, 0.5], [2, 77, 1], [3, 81, 1.5], [4.5, 79, 1.5]] },
  voyage: { pad: [[0, 6, [38, 45]]], row: [0, 1.5, 3, 4.5], bow: [[0, 3, [50, 57]], [3, 3, [48, 55]]],
            horn: [[0, 62, 1], [1, 65, 1], [2, 67, 1], [3, 69, 2], [5, 72, 1]], lyre: [[0.5, 74], [2, 74], [3.5, 72], [5, 72]] },
  rise: { pad: [[0, 6, [38]]], choir: [[0, 3, [50, 57, 62, 65]], [3, 3, [53, 60, 65, 69]]], beat: [0, 1, 2, 3, 4, 5],
          lyre: [...[0, .5, 1, 1.5, 2, 2.5].map((b, k) => [b, [62, 65, 69, 74, 69, 65][k]]), ...[3, 3.5, 4, 4.5, 5, 5.5].map((b, k) => [b, [65, 69, 72, 77, 72, 69][k]])],
          flute: [[0, 69, 1], [1, 72, 1], [2, 74, 2], [4, 72, 0.5], [4.5, 69, 0.5], [5, 67, 1]] },
  glory: { pad: [[0, 6, [38, 45]]], choir: [[0, 2, [58, 62, 65]], [2, 2, [60, 64, 67]], [4, 2, [62, 65, 69]]], timp: [0, 1, 2, 3, 4, 5], roll: [5, 6],
           horn: [[0, 74, 1.5], [1.5, 77, 0.5], [2, 76, 1], [3, 72, 1], [4, 74, 2]], horn2: [[0, 62, 2], [2, 64, 2], [4, 62, 2]],
           lyre: [...[0, .5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5].map((b, k) => [b, [58, 62, 65, 70, 60, 64, 67, 72, 62, 65, 69, 74][k]])], bells: [[0.2, 93], [1.1, 89], [2.3, 98], [3.4, 93], [4.4, 101]] },
  title: { pad: [[0, 6, [38, 45]]], choir: [[0, 1.5, [58, 62, 65]], [1.5, 1.5, [60, 64, 67]], [3, 3, [62, 66, 69, 74]]], roll: [1.8, 3], timp: [3],
           horn: [[0, 70, 1.5], [1.5, 72, 1.5], [3, 74, 3]], horn2: [[3, 66, 3], [3, 62, 3]], bells: [[3, 86], [3.3, 90], [3.6, 93]], lyre: [[3, 50], [3.25, 57], [3.5, 62], [3.75, 66], [4, 69], [4.25, 74]] },
  mystery: { pad: [[0, 6, [38]]], bells: [[1, 81], [2.5, 86], [4, 84]], lyre: [[0, 50], [1, 57], [2, 58], [3, 57], [4, 50]], flute: [[0.5, 62, 1.5], [2, 65, 1], [3, 64, 1], [4, 62, 2]] },
  forge: { pad: [[0, 6, [38, 45]]], anvil: [0, 1, 2, 3, 4, 5], bow: [[0, 6, [50, 57]]], horn: [[0, 62, 1], [1, 62, 0.5], [1.5, 65, 1.5], [3, 67, 1], [4, 69, 2]] },
};
function scheduleCue(a, out, mood, t0, dur) {
  const c = CUES[mood]; if (!c) return; const fx = thFx(a, out), bt = dur / 6, T = b => t0 + b * bt;
  const L = thPan(a, fx, -0.35), R = thPan(a, fx, 0.35), C = thPan(a, fx, 0), LL = thPan(a, fx, -0.6), RR = thPan(a, fx, 0.6);
  (c.pad || []).forEach(([b, d, ms]) => ms.forEach((m, k) => thBow(a, C, midi(m), T(b), d * bt, k ? 0.03 : 0.055, 420)));
  (c.bow || []).forEach(([b, d, ms]) => ms.forEach(m => thBow(a, L, midi(m), T(b), d * bt, 0.02, 700)));
  (c.choir || []).forEach(([b, d, ms]) => ms.forEach((m, k) => thChoir(a, k % 2 ? R : L, midi(m), T(b), d * bt, 0.05)));
  (c.lyre || []).forEach(([b, m]) => thPluck(a, RR, midi(m), T(b), 0.2));
  (c.flute || []).forEach(([b, m, d]) => thFlute(a, L, midi(m), T(b), d * bt * 0.95, 0.06));
  (c.horn || []).forEach(([b, m, d]) => thHorn(a, C, midi(m), T(b), d * bt * 0.95, 0.07));
  (c.horn2 || []).forEach(([b, m, d]) => thHorn(a, L, midi(m), T(b), d * bt * 0.95, 0.045));
  (c.bells || []).forEach(([b, m]) => thBell(a, RR, midi(m), T(b), 0.05));
  (c.row || []).forEach(b => { thDrum(a, C, T(b), 0.3); thDrum(a, C, T(b) + 0.18, 0.1); });
  (c.beat || []).forEach(b => thDrum(a, C, T(b), b % 2 ? 0.14 : 0.26));
  (c.timp || []).forEach(b => thTimp(a, C, b % 2 ? midi(45) : midi(38), T(b), 0.32));
  if (c.roll) { const [b0, b1] = c.roll; for (let b = b0, k = 0; b < b1; b += 0.125, k++) thTimp(a, C, midi(38), T(b), 0.06 + 0.2 * (b - b0) / (b1 - b0)); }
  (c.anvil || []).forEach(b => { thBell(a, R, 1180, T(b), 0.06); thDrum(a, C, T(b), 0.2); });
  if (c.thunderAt != null) thThunder(a, C, t0 + c.thunderAt, 0.4);
}
const STORYM = { bus: null };
function storyMusicStart() {
  if (!SND.music) return; const a = audio(); if (!a) return;
  stopMusic(); if (STORYM.bus) STORYM.bus.disconnect();
  const bus = a.createGain(); bus.gain.setValueAtTime(1.0, a.currentTime); bus.connect(master); STORYM.bus = bus;
}
function storyCue(mood, delay, dur) { if (STORYM.bus && AC && mood) scheduleCue(AC, STORYM.bus, mood, AC.currentTime + delay, dur); }
function storyMusicStop() {
  const bus = STORYM.bus; STORYM.bus = null;
  if (bus && AC) { const t = AC.currentTime; bus.gain.cancelScheduledValues(t); bus.gain.setValueAtTime(Math.max(0.0001, bus.gain.value), t); bus.gain.exponentialRampToValueAtTime(0.0001, t + 1.6); setTimeout(() => bus.disconnect(), 1800); }
  if (SND.music && document.body.classList.contains('loaded')) setTimeout(startMusic, 1700);
}
/* For the preview video: render a list of cues [mood, start, length] offline and hand it back as a WAV (base64). */
window.__renderScore = async (cues, sec) => {
  const sr = 44100, oc = new OfflineAudioContext(2, Math.ceil(sr * sec), sr), g = oc.createGain(); g.gain.value = 0.55; g.connect(oc.destination);
  g.gain.setValueAtTime(0.55, sec - 1.6); g.gain.linearRampToValueAtTime(0, sec);
  cues.forEach(([m, t, d]) => scheduleCue(oc, g, m, t, d));
  const buf = await oc.startRendering(), n = buf.length, dv = new DataView(new ArrayBuffer(44 + n * 4)), w = (o, s) => [...s].forEach((c, i) => dv.setUint8(o + i, c.charCodeAt(0)));
  w(0, 'RIFF'); dv.setUint32(4, 36 + n * 4, true); w(8, 'WAVEfmt '); dv.setUint32(16, 16, true); dv.setUint16(20, 1, true); dv.setUint16(22, 2, true); dv.setUint32(24, sr, true); dv.setUint32(28, sr * 4, true); dv.setUint16(32, 4, true); dv.setUint16(34, 16, true); w(36, 'data'); dv.setUint32(40, n * 4, true);
  const Lc = buf.getChannelData(0), Rc = buf.getChannelData(1); for (let i = 0; i < n; i++) { dv.setInt16(44 + i * 4, Math.max(-1, Math.min(1, Lc[i])) * 32767, true); dv.setInt16(46 + i * 4, Math.max(-1, Math.min(1, Rc[i])) * 32767, true); }
  let s = ''; const b = new Uint8Array(dv.buffer); for (let i = 0; i < b.length; i += 32768) s += String.fromCharCode.apply(null, b.subarray(i, i + 32768)); return btoa(s);
};
addEventListener('pointerdown', () => { if (SND.on || SND.music) audio(); if (SND.music && document.body.classList.contains('loaded')) startMusic(); }, { passive: true });
document.addEventListener('click', e => { if (e.target.closest('.btn, .sq, .rb, .x, .bcard, .pick, .rnode, [data-tab]')) play('click'); }, true);
function toast(msg, cls = '') {
  if (cls === 'red') { play('error'); if (typeof TUT !== 'undefined' && S.tut >= TUT.length && !$('#pipbox').classList.contains('hide')) { $('#pipbox').dataset.mood = 'wow'; setTimeout(() => { if ($('#pipbox').dataset.mood === 'wow') $('#pipbox').dataset.mood = 'norm'; }, 2200); } }
  const t = $('#toast'); t.className = 'toast t3 show ' + cls; t.textContent = msg;
  clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('show'), 1700);
}
/* ---------- guided tutorial ----------
   Pip walks new players through the first minutes. A finger points at what to tap. Each step ends on its own when done. */
const tutFlag = {};
const vis = e => e && e.getBoundingClientRect().width > 0 && getComputedStyle(e).visibility !== 'hidden';
const TUT = [
  { k: 't_collect', at: () => $('.bubble:not(.pop)'), done: () => S.collected >= 3 },
  { k: 't_build', at: () => vis($('#p-build.on .bcard:not(.off)')) ? $('#p-build.on .bcard:not(.off)') : $('.sq.hero'), done: () => document.body.classList.contains('placing') || tutFlag.built },
  { k: 't_place', at: () => document.body.classList.contains('placing') ? $('#pl-yes') : $('.sq.hero'), done: () => tutFlag.built },
  { k: 't_upgrade', at: () => vis($('#p-building.on #b-up')) ? $('#p-building.on #b-up') : $('.bld[data-b=cottage]'), done: () => tutFlag.upgrade },
  { k: 't_bake', at: () => vis($('#p-craft.on [data-bake]:not([disabled])')) ? $('#p-craft.on [data-bake]:not([disabled])') : $('.bld[data-b=bakery]'), done: () => S.jobs.length > 0 || tutFlag.bake },
  { k: 't_research', at: () => vis($('#p-research.on #r-addall:not([disabled])')) ? $('#p-research.on #r-addall') : $('[data-open=research]'), done: () => Object.values(S.rs).some(v => v > 0) },
  { k: 't_quests', at: () => $('[data-open=quests]'), done: () => tutFlag.quests },
];
function tutTick() {
  const ptr = $('#tutptr');
  document.body.classList.toggle('tut', S.tut !== undefined && S.tut < TUT.length && document.body.classList.contains('loaded'));
  if (S.tut === undefined || S.tut >= TUT.length || !document.body.classList.contains('loaded')) { ptr.classList.remove('on'); return; }
  const st = TUT[S.tut];
  if (st.done()) {
    S.tut++; play('done');
    if (S.tut >= TUT.length) { S.tutDone = 1; setTimeout(() => saveNow().then(inviteSync), 600); setTimeout(maybeA2hs, 45000); S.gem += 10; gainXP(30); say('tutorial.t_done', 'happy'); toast(tr('tutorial.t_reward'), 'gold'); burst(); render(); setTimeout(() => { if (!S.cls && !$('.panel.on')) openCalling(); else if (loginReady() && !$('.panel.on')) openPanel('login'); }, 4500); ptr.classList.remove('on'); setTimeout(() => $('#pipbox').classList.add('hide'), 8000); return; }
    say('tutorial.' + TUT[S.tut].k, 'happy'); setTimeout(() => { if ($('#pipbox').dataset.mood === 'happy') $('#pipbox').dataset.mood = 'norm'; }, 1600); return;
  }
  if ($('#say').dataset.i18n !== 'tutorial.' + st.k) say('tutorial.' + st.k);
  const e = st.at();
  if (!e || !vis(e) || document.body.classList.contains('placing') && !e.closest('.placebar') || $('.panel.on') && !e.closest('.panel.on') || !$('#trailer').hidden) { ptr.classList.remove('on'); return; }
  const r = e.getBoundingClientRect(); ptr.style.left = r.left + r.width / 2 + 'px'; ptr.style.top = r.top + r.height / 2 + 'px'; ptr.classList.add('on');
}
setInterval(tutTick, 250);
$('#tskip').onclick = e => { e.stopPropagation(); skipTutorial(); };
function skipTutorial() { S.tut = TUT.length; S.tutDone = 1; $('#tutptr').classList.remove('on'); $('#pipbox').classList.add('hide'); }
function say(key, mood = 'norm') { const s = $('#say'); s.dataset.i18n = key; s.textContent = tr(key); $('#pipbox').dataset.mood = mood; $('#pipbox').classList.remove('hide'); }
/* Pip pops up for a moment to react to big moments, then flies off again (only after the tutorial). */
let pipT = 0;
function pipReact(key, mood, ms = 3800, vars) {
  if (S.tut < TUT.length || document.body.classList.contains('placing')) return;
  say(key, mood); if (vars) $('#say').textContent = tr(key, vars); clearTimeout(pipT); pipT = setTimeout(() => $('#pipbox').classList.add('hide'), ms);
}
/* Pip dozes off if nobody taps for a while. */
let idleT = 0;
addEventListener('pointerdown', () => { clearTimeout(idleT); if ($('#pipbox').dataset.mood === 'sleepy') $('#pipbox').dataset.mood = 'norm';
  idleT = setTimeout(() => { if (!$('#pipbox').classList.contains('hide')) $('#pipbox').dataset.mood = 'sleepy'; }, 45000); }, { passive: true });
/* ---------- daily login calendar ----------
   Log in each day for a reward. Day 7 is the big one, then the week starts again. Missing a day starts over at day 1. */
const dkey = t => { const d = new Date(t); return `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`; };
const LOGIN = [[{ k: 'gold', n: 300 }], [{ k: 'supplies', n: 150 }], [{ k: 'gem', n: 1 }], [{ k: 'knowledge', n: 5 }], [{ k: 'gold', n: 600 }], [{ k: 'gold', n: 1000 }], [{ k: 'gem', n: 4 }, { k: 'part', n: 1 }]];
const scaleR = r => (r.k === 'gold' ? { ...r, n: Math.round(r.n * eraMul(ERA_GOLD) / 10) * 10 } : r.k === 'supplies' ? { ...r, n: Math.round(r.n * eraMul(ERA_SUP) / 10) * 10 } : r);
function loginDay() { const L = S.login || { day: '', streak: 0 }; const cont = L.day === dkey(Date.now() - 864e5); return cont ? L.streak % 7 : 0; }   // index 0..6 of today's reward
const loginReady = () => !S.login || S.login.day !== today();
function rIcon(r) { return ICON(r.k === 'part' ? 'gift' : r.k === 'gem' ? 'gem' : PARTS[r.k] ? r.k : ICONK(r.k)); }
function rLabel(r) { return r.k === 'part' ? tr('login.tool') : (r.k === 'gem' ? '' : '') + nf(r.n) + ' ' + (r.k === 'gem' ? tr('resources.stargems') : r.k === 'gold' ? tr('resources.gold') : r.k === 'supplies' ? tr('resources.supplies') : r.k === 'knowledge' ? tr('resources.knowledge') : tr('vault.' + r.k)); }
function renderLogin() {
  const di = loginReady() ? loginDay() : ((S.login.streak - 1) % 7), ready = loginReady();
  $('#loginbox').innerHTML = `<div class="desc" style="text-align:center;margin:-4px 0 12px">${tr('login.desc')}</div><div class="lgrid">${LOGIN.map((rs, i) => `<div class="lday ${i === 6 ? 'd7' : ''} ${i < di || (!ready && i === di) ? 'got' : ''} ${ready && i === di ? 'now' : ''}">
    <b class="t3">${tr('login.day', { n: i + 1 })}</b>${rs.map(r => `<div>${rIcon(r)}<div>${rLabel(scaleR(r))}</div></div>`).join('')}</div>`).join('')}</div>
    <div class="lfoot">${ready ? `<button class="btn go" id="lclaim"><span class="t3">${tr('login.claim')}</span></button>` : `<span class="done">✔ ${tr('login.come_back')}</span>`}<small>${tr('login.streak', { n: S.login ? S.login.streak : 0 })}</small></div>`;
  const b = $('#lclaim'); if (b) b.onclick = () => {
    const i = loginDay(), prev = S.login && S.login.day === dkey(Date.now() - 864e5) ? S.login.streak : 0;
    S.login = { day: today(), streak: prev + 1 };
    LOGIN[i].map(scaleR).forEach(r => { if (r.k === 'part') { const k = randPart(); addPart(k); toast('+1 ' + tr('vault.' + k), 'gold'); } else { grant(r); if (r.k === 'gold' || r.k === 'gem' || r.k === 'supplies') flyReward(r.k); } });
    play(i === 6 ? 'levelup' : 'done'); if (i === 6) burst(); render(); renderLogin(); setTimeout(closePanels, 1400);
  };
}
/* ---------- live events ----------
   Seasonal festivals on real dates; between them, a different weekly event each Monday.
   Playing normally earns event tokens: they unlock milestone rewards and buy exclusive decorations. */
const EVENTS = {
  yule:    { icon: 'star',  bg: 'linear-gradient(#1F4E8C,#0E2448)', decor: 'yule_tree' },
  runehunt:{ icon: 'shard', bg: 'linear-gradient(#3B2A6E,#1A1236)', decor: 'rune_arch' },
  regatta: { icon: 'sail',  bg: 'linear-gradient(#1C7FA8,#0D3B5C)', decor: 'regatta_trophy' },
  forge:   { icon: 'ember', bg: 'linear-gradient(#8A2E12,#3A1208)', decor: 'anvil_monument' } };
const EV_EARN = { collect: 0.34, bake: 2, deliver: 6, upgrade: 4, clear: 3, sell: 1, research: 5, daily: 15 };
const EV_MILES = [{ at: 40, r: { k: 'gem', n: 3 } }, { at: 120, r: { k: 'part', n: 2 } }, { at: 250, r: { k: 'gold', n: 3000 } }, { at: 450, r: { k: 'gem', n: 10 } }, { at: 700, r: { k: 'vlock', n: 2 } }, { at: 1000, r: { k: 'decor', n: 1 } }];
function currentEvent(now = new Date()) {
  const y = now.getFullYear(), m = now.getMonth(), d = now.getDate();
  if (m === 11 || (m === 0 && d <= 6)) { const end = new Date(m === 11 ? y + 1 : y, 0, 7); return { id: 'yule', key: 'yule' + (m === 11 ? y : y - 1), end: +end }; }
  const mon = new Date(y, m, d - ((now.getDay() + 6) % 7)), wk = Math.floor(+mon / 6048e5), ids = ['runehunt', 'regatta', 'forge'];
  return { id: ids[wk % 3], key: ids[wk % 3] + dkey(+mon), end: +mon + 6048e5 };
}
function evState() { const e = currentEvent(); if (!S.ev || S.ev.key !== e.key) S.ev = { key: e.key, tok: 0, got: {}, bought: {} }; return e; }
function evEarn(k, a = 1) {
  if (!EV_EARN[k] || S.tut < TUT.length) return; evState();
  const before = Math.floor(S.ev.tok); S.ev.tok += EV_EARN[k] * a; const gain = Math.floor(S.ev.tok) - before;
  if (gain >= 2) floatTok(gain);
  evSync();
}
function floatTok(n) { const e = EVENTS[evState().id], f = document.createElement('div'); f.className = 'float'; f.innerHTML = `<span style="display:inline-flex;align-items:center;gap:2px;font:20px 'Lilita One';color:#FFE7A0;-webkit-text-stroke:1px #1E1A26">+${n}<svg viewBox="0 0 64 64" style="width:26px;height:26px"><use href="#i-${e.icon}"/></svg></span>`;
  f.style.left = LASTPT[0] - 20 + 'px'; f.style.top = LASTPT[1] - 50 + 'px'; document.body.appendChild(f); setTimeout(() => f.remove(), 1000); }
/* milestones sit evenly on the bar; the fill moves through each gap at its own pace */
function evFill(t) { const N = EV_MILES.length; let prev = 0; for (let i = 0; i < N; i++) { const a = EV_MILES[i].at; if (t < a) return (i + (t - prev) / (a - prev)) / N * 100; prev = a; } return 100; }
function evReady() { return EV_MILES.filter((m, i) => S.ev && S.ev.tok >= m.at && !S.ev.got[i]).length; }
function evSync() {
  const e = evState(), left = Math.max(0, e.end - Date.now()) / 1000;
  $('#evtimer').textContent = left > 86400 ? `${Math.floor(left / 86400)}d ${Math.floor(left % 86400 / 3600)}h` : `${Math.floor(left / 3600)}h ${Math.floor(left % 3600 / 60)}m`;
  const ic = $('#evicon'); if (ic.dataset.ev !== e.id) { ic.dataset.ev = e.id; ic.innerHTML = ICON(EVENTS[e.id].icon); }
  const n = evReady(); let b = $('#evbadge'); if (!b) { b = document.createElement('span'); b.className = 'badge t3'; b.id = 'evbadge'; ic.parentNode.appendChild(b); }
  b.textContent = n; b.style.display = n ? '' : 'none';
  if ($('#p-events').classList.contains('on')) renderEvent();
}
function renderEvent() {
  const e = evState(), E = EVENTS[e.id], tok = Math.floor(S.ev.tok), top = EV_MILES[EV_MILES.length - 1].at;
  $('#evtitle').textContent = tr('events.' + e.id + '.name');
  const decorArt = k => (artOf(k) || BUILD.find(d => d.key === k)).art;
  const shop = [{ id: 'decor', k: E.decor, cost: 300 }, { id: 'bolt', k: 'bolt', cost: 60 }, { id: 'hinge', k: 'hinge', cost: 90 }, { id: 'vlock', k: 'vlock', cost: 150 }, { id: 'gem', k: 'gem', cost: 120, n: 5 }];
  $('#evbox').innerHTML = `<div class="evhead" style="--evbg:${E.bg}">${ICON(E.icon)}<div class="evt"><b class="t3">${tr('events.' + e.id + '.name')}</b>${tr('events.' + e.id + '.desc')}<br>⏱ ${$('#evtimer').textContent}</div>
    <div class="evtok t3">${nf(tok)}<small>${tr('events.' + e.id + '.tok')}</small></div></div>
    <div class="evtrack"><i style="width:${evFill(tok)}%"></i>${EV_MILES.map((m, i) => { const got = S.ev.got[i], ready = !got && tok >= m.at;
      const ic = m.r.k === 'decor' ? ICON('statue') : m.r.k === 'part' ? ICON('gift') : rIcon(m.r);
      return `<div class="evm ${got ? 'got' : ''} ${ready ? 'ready' : ''}" data-mi="${i}" style="left:${(i + 1) / EV_MILES.length * 100}%"><div class="mb">${ic}${m.r.n > 1 && m.r.k !== 'gold' ? `<span class="n t3">×${m.r.n}</span>` : ''}</div><small class="t3">${m.at}</small></div>`; }).join('')}</div>
    <div class="evsec t3">${tr('events.how')}</div><div class="evhow">${[['deliver', 6], ['research', 5], ['upgrade', 4], ['clear', 3], ['bake', 2], ['daily', 15], ['collect', 1]].map(([k, n]) => `<span>${tr('events.earn.' + k)} <b>+${k === 'collect' ? '⅓' : n}</b></span>`).join('')}</div>
    <div class="evsec t3">${tr('events.shop')}</div><div class="evshop">${shop.map(it => {
      const bought = it.id === 'decor' && S.ev.bought.decor, name = it.id === 'decor' ? tr('buildings.' + it.k + '.name') : it.id === 'gem' ? `${it.n} ${tr('resources.stargems')}` : tr('vault.' + it.k);
      return `<div class="evitem"><div class="art">${it.id === 'decor' ? `<svg class="fitart">${decorArt(it.k)}</svg>` : ICON(it.k)}</div><b>${name}</b>${it.id === 'decor' ? `<small>✨${CHARM_OF ? CHARM_OF[it.k] || 6 : 6} · ${tr('events.exclusive')}</small>` : ''}
        <button class="btn ${tok >= it.cost && !bought ? 'go' : ''}" data-evbuy="${it.id}" ${tok < it.cost || bought ? 'disabled' : ''}><span class="t3">${bought ? '✔' : `${it.cost} `}${bought ? '' : `<svg viewBox="0 0 64 64" style="width:18px;height:18px;vertical-align:-3px"><use href="#i-${E.icon}"/></svg>`}</span></button></div>`; }).join('')}</div>`;
  $$('#evbox .fitart').forEach(sv => { const b = sv.getBBox(); sv.setAttribute('viewBox', `${b.x - 4} ${b.y - 4} ${b.width + 8} ${b.height + 8}`); });
  $$('#evbox [data-mi]').forEach(m => m.onclick = () => { const i = +m.dataset.mi, M = EV_MILES[i]; if (S.ev.got[i] || tok < M.at) return; S.ev.got[i] = 1;
    if (M.r.k === 'decor') { S.inv = S.inv || {}; S.inv[E.decor] = (S.inv[E.decor] || 0) + 1; toast(tr('events.decor_got', { name: tr('buildings.' + E.decor + '.name') }), 'gold'); }
    else if (M.r.k === 'part') { for (let j = 0; j < M.r.n; j++) addPart(randPart()); toast(tr('login.tool') + ' ×' + M.r.n, 'gold'); }
    else { grant(scaleR(M.r)); if (M.r.k === 'gem' || M.r.k === 'gold') flyReward(M.r.k); }
    play('done'); render(); evSync(); });
  $$('#evbox [data-evbuy]').forEach(b => b.onclick = () => { const it = shop.find(x => x.id === b.dataset.evbuy); if (S.ev.tok < it.cost) return; S.ev.tok -= it.cost;
    if (it.id === 'decor') { S.ev.bought.decor = 1; S.inv = S.inv || {}; S.inv[it.k] = (S.inv[it.k] || 0) + 1; toast(tr('events.decor_got', { name: tr('buildings.' + it.k + '.name') }), 'gold'); }
    else if (it.id === 'gem') { S.gem += it.n; flyReward('gem'); } else { addPart(it.k); toast('+1 ' + tr('vault.' + it.k), 'gold'); }
    play('done'); render(); renderEvent(); });
}
/* ---------- expeditions ----------
   Send a longship crew to a far sky island. They need provisions (Starsteel and food) and come back later with loot:
   Runecoin, goods, sometimes vault tools or Stargems, and pieces of the island's relic. Three pieces finish a relic,
   which gives a lasting bonus. More crews: Skyship Dock (+1), Skyship Yard (+1), Star Core relic (+1). */
const ISLES = [
  { id: 'moss',    era: 1,  h: 1, x: 22, y: 64, top: '#6CC24A', rock: '#8C8578', feat: 'tree' },
  { id: 'ember',   era: 2,  h: 1.5, x: 12, y: 36, top: '#C9643A', rock: '#6E5A50', feat: 'volcano' },
  { id: 'whale',   era: 3,  h: 2,   x: 30, y: 14, top: '#5FC8D8', rock: '#7A8C9C', feat: 'shell' },
  { id: 'frost',   era: 5,  h: 3,   x: 50, y: 8,  top: '#F2F8FF', rock: '#8FA4BC', feat: 'spire' },
  { id: 'gilded',  era: 6,  h: 4,   x: 70, y: 14, top: '#F2C14E', rock: '#A08A5A', feat: 'tower' },
  { id: 'storm',   era: 9,  h: 5,   x: 88, y: 36, top: '#6B7FA8', rock: '#4A5266', feat: 'bolt' },
  { id: 'prism',   era: 11, h: 6,  x: 78, y: 64, top: '#E6C8FF', rock: '#7E6E9C', feat: 'crystal' },
  { id: 'starfall', era: 14, h: 8, x: 62, y: 40, top: '#2A3448', rock: '#3A3A52', feat: 'star' } ];
const RELIC = { moss: 'farm', ember: 'craft', whale: 'gold', frost: 'store', gilded: 'speed', storm: 'know', prism: 'orders', starfall: 'crew' };
function relic(id) { return !!(S.relics && S.relics[id] >= 3); }
let xSel = null, xTier = 0;
/* Three voyage levels per island. Scouting is quick; Raids open after 3 scouting trips and Legend voyages after 5 Raids.
   Relic pieces only come back from Raids and Legend voyages, so every island is a journey over several days. */
const XT = [{ k: 'scout', m: 1, c: 1, loot: 1, rel: 0 }, { k: 'raid', m: 2.5, c: 2, loot: 1.8, rel: 0.3, need: 3 }, { k: 'legend', m: 6, c: 4, loot: 3.5, rel: 0.65, need: 5 }];
const xProg = id => ((S.xpd = S.xpd || {})[id] = S.xpd[id] || [0, 0, 0]);   // voyage progress per island (Scouts, Raids, Legends done)
const xOpen = (id, t) => t === 0 || xProg(id)[t - 1] >= XT[t].need;
function isleArt(I) {   // a little floating island in the same style as the player's own island
  const ink = '#1E1A26', g = I.top, r = I.rock, dk = 'rgba(0,0,0,.22)';
  const lm = {
    tree: `<path d="M44,40 l8,-22 8,22 Z" fill="#2E8A3E" stroke="${ink}" stroke-width="2"/><path d="M46,32 l6,-18 6,18 Z" fill="#3FA84E" stroke="${ink}" stroke-width="2"/><rect x="50" y="40" width="4" height="5" fill="#7A4E2A" stroke="${ink}" stroke-width="1.4"/>
      <path d="M66,44 q0,-12 8,-12 q8,0 8,12 Z" fill="#8C8578" stroke="${ink}" stroke-width="2"/><path d="M71,38 q3,-3 6,0" stroke="#7CE08A" stroke-width="2" fill="none"/><circle cx="34" cy="44" r="5" fill="#4FAE45" stroke="${ink}" stroke-width="1.8"/>`,
    volcano: `<path d="M34,46 L52,14 h12 L82,46 Z" fill="#5A4038" stroke="${ink}" stroke-width="2.2" stroke-linejoin="round"/><path d="M58,14 L52,14 L40,38 Z" fill="#00000022"/><path d="M52,14 q6,-6 12,0 l-3,9 -3,-5 -3,7 Z" fill="#FF8A2A" stroke="${ink}" stroke-width="1.6"/>
      <circle cx="60" cy="4" r="4" fill="#ddd" opacity=".8"/><circle cx="66" cy="-3" r="3" fill="#ddd" opacity=".6"/><path d="M38,46 q4,-4 8,0" stroke="#FF8A2A" stroke-width="2.4" fill="none"/>`,
    shell: `<path d="M40,46 q16,-34 32,0 Z" fill="#FFB0C8" stroke="${ink}" stroke-width="2.2"/><path d="M56,46 V18 M48,45 l4,-24 M64,45 l-4,-24" stroke="${ink}" stroke-width="1.4"/><circle cx="78" cy="44" r="4" fill="#F4F1EA" stroke="${ink}" stroke-width="1.6"/><circle cx="78" cy="44" r="1.6" fill="#C9D6E4"/>`,
    spire: `<path d="M48,46 L56,4 L64,46 Z" fill="#CFE8FF" stroke="${ink}" stroke-width="2.2" stroke-linejoin="round"/><path d="M56,4 L64,46 H58 Z" fill="#9FC4E8"/><path d="M36,46 l6,-16 6,16 Z M68,46 l6,-20 6,20 Z" fill="#E6F4FF" stroke="${ink}" stroke-width="1.8" stroke-linejoin="round"/>`,
    tower: `<rect x="48" y="14" width="16" height="32" fill="#F7F3EA" stroke="${ink}" stroke-width="2.2"/><path d="M45,14 L56,0 L67,14 Z" fill="#2F63D6" stroke="${ink}" stroke-width="2.2" stroke-linejoin="round"/><rect x="53" y="22" width="6" height="8" rx="3" fill="#FFE7A0" stroke="${ink}" stroke-width="1.4"/>
      <rect x="70" y="30" width="10" height="16" fill="#F2C14E" stroke="${ink}" stroke-width="2"/><path d="M68,30 l7,-8 7,8 Z" fill="#B0243A" stroke="${ink}" stroke-width="1.8"/>`,
    bolt: `<path d="M38,22 q4,-14 18,-12 q12,-8 22,4 q10,2 6,12 Z" fill="#7E8AA8" stroke="${ink}" stroke-width="2.2" stroke-linejoin="round"/><path d="M58,26 l-6,10 h7 l-4,11" stroke="#FFE15A" stroke-width="3" fill="none" stroke-linejoin="round"/><path d="M44,46 l4,-8 4,8 Z" fill="#4A5266" stroke="${ink}" stroke-width="1.6"/>`,
    crystal: `<path d="M44,46 l-3,-18 7,-12 7,12 -3,18 Z" fill="#B79CFF" stroke="${ink}" stroke-width="2.2" stroke-linejoin="round"/><path d="M60,46 l1,-24 6,-10 6,12 -4,22 Z" fill="#9FF7FF" stroke="${ink}" stroke-width="2.2" stroke-linejoin="round"/><path d="M76,46 l0,-10 4,-6 4,7 -2,9 Z" fill="#FFB8F2" stroke="${ink}" stroke-width="1.8"/>`,
    star: `<circle cx="56" cy="38" r="15" fill="#FFE7A0" opacity=".35"/><path d="M56,14 l5,11 12,1 -9,8 3,12 -11,-6 -11,6 3,-12 -9,-8 12,-1 Z" fill="#FFE7A0" stroke="${ink}" stroke-width="2.2" stroke-linejoin="round"/><path d="M40,46 q16,-6 32,0" stroke="#3A3A52" stroke-width="3" fill="none"/>` }[I.feat] || '';
  return `<svg viewBox="0 -8 112 118"><g>
    <path d="M8,48 L56,74 L104,48 L92,72 L56,112 L22,74 Z" fill="${r}" stroke="${ink}" stroke-width="2.6" stroke-linejoin="round"/>
    <path d="M56,74 L104,48 L92,72 L56,112 Z" fill="${dk}"/><path d="M30,66 L42,90 M74,70 L66,96" stroke="${ink}" stroke-width="1.4" opacity=".45"/>
    <path d="M8,48 L56,74 L104,48 L104,54 L56,80 L8,54 Z" fill="#8A5A3A" stroke="${ink}" stroke-width="2.4" stroke-linejoin="round"/>
    <path d="M8,48 L56,22 L104,48 L56,74 Z" fill="${g}" stroke="${ink}" stroke-width="2.6" stroke-linejoin="round"/>
    <path d="M14,48 L56,25 L98,48" fill="none" stroke="#fff" stroke-width="2" opacity=".35"/></g>
    <g transform="translate(0,6)">${lm}</g></svg>`;
}
const SHIP_SVG = `<svg viewBox="0 0 40 40"><path d="M4,24 h32 l-5,9 h-22 Z" fill="#9A6A3E" stroke="#1E1A26" stroke-width="2.4" stroke-linejoin="round"/><path d="M20,4 v20" stroke="#1E1A26" stroke-width="2.4"/><path d="M21,6 q12,8 0,16 Z" fill="#F4F1EA" stroke="#1E1A26" stroke-width="2"/><path d="M21,10 h6 M21,15 h7" stroke="#D8342F" stroke-width="2"/><path d="M36,24 q4,-6 2,-10" stroke="#1E1A26" stroke-width="2.4" fill="none"/></svg>`;
function xSlots() { return 1 + (owned('skyship_dock') > 0) + (owned('skyship_yard') > 0) + (relic('starfall') ? 1 : 0); }
function xSecs(I, t = 0) { return I.h * XT[t].m * 3600 * (relic('gilded') ? 0.9 : 1) * (rDone('s16_winds') ? 0.85 : 1) / (FAST ? 60 : 1); }
function xFood(I) {   // the two best baked goods the island's era allows
  const foods = RECIPES.filter(r => r.st === 'bakery' && goodEra(r.out) <= I.era).map(r => r.out);
  const pick = [...new Set(foods)].sort((a, b) => goodEra(b) - goodEra(a)).slice(0, 2);
  return Object.fromEntries(pick.map((g, i) => [g, 2 + Math.floor(I.era / 4) - i]));
}
function xCost(I, t = 0) { return { sup: Math.round(120 * XT[t].c * Math.pow(1.5, ISLES.indexOf(I)) / 10) * 10, food: Object.fromEntries(Object.entries(xFood(I)).map(([g, n]) => [g, n * (t + 1)])) }; }
function xCan(I, t = 0) { const c = xCost(I, t); return S.sup >= c.sup && Object.entries(c.food).every(([g, n]) => (S.store[g] || 0) >= n); }
function xLoot(I, t = 0) {
  const i = ISLES.indexOf(I), T = XT[t], loot = [], pool = Object.keys(GOOD_ICON).filter(g => !classOf(g) && goodEra(g) <= I.era && goodEra(g) >= Math.max(1, I.era - 3));
  loot.push({ k: 'gold', n: Math.round(400 * Math.pow(1.7, i) * (0.8 + Math.random() * 0.4) * (rDone('s16_raids') ? 1.25 : 1) * (S.cls === 'beast' ? 1.2 : 1) * T.loot / 10) * 10 });
  for (let j = 0; j < 2; j++) { const g = pool[Math.random() * pool.length | 0]; if (g) loot.push({ k: g, n: Math.round((2 + (Math.random() * (3 + i) | 0)) * T.loot) }); }
  if (Math.random() < 0.05 + i * 0.015 + t * 0.07) loot.push({ k: randPart(), n: 1 });
  if (Math.random() < 0.03 + i * 0.01 + t * 0.06) loot.push({ k: 'gem', n: t + 1 });
  if (T.rel && (S.relics?.[I.id] || 0) < 3 && Math.random() < T.rel + i * 0.01) loot.push({ k: 'relic', id: I.id, n: 1 });
  return loot;
}
function renderExp() {
  S.exp = S.exp || []; S.relics = S.relics || {};
  if (!xOpen(xSel, xTier)) xTier = 0;
  const now = Date.now(), I = ISLES.find(x => x.id === xSel), c = xCost(I, xTier), lock = S.era < I.era, busyHere = S.exp.some(e => e.isle === I.id), free = S.exp.length < xSlots();
  const routes = ISLES.map(J => `<path id="xr-${J.id}" d="M50,92 Q${(50 + J.x) / 2 + (J.x < 50 ? -8 : 8)},${(92 + J.y * 0.9 + 10) / 2} ${J.x},${J.y * 0.9 + 10}" fill="none" stroke="${S.era >= J.era ? '#ffffffcc' : '#ffffff55'}" stroke-width=".6" stroke-dasharray="1.6 1.4" vector-effect="non-scaling-stroke" style="stroke-width:3px"/>`).join('');
  const rel = J => `<span class="rel">${'◆'.repeat(Math.min(3, S.relics[J.id] || 0))}${'◇'.repeat(3 - Math.min(3, S.relics[J.id] || 0))}</span>`;
  $('#xbox').innerHTML = `<div class="xmap"><svg class="routes" viewBox="0 0 100 100" preserveAspectRatio="none">${routes}</svg>
    <svg class="xhome" viewBox="0 -4 80 70">${isleArt({ top: '#6CC24A', rock: '#8C8578', feat: 'tower' })}</svg>
    ${ISLES.map(J => `<div class="xisl ${S.era < J.era ? 'lock' : ''} ${J.id === xSel ? 'sel' : ''}" data-isle="${J.id}" style="left:${J.x}%;top:${J.y * 0.9 + 14}%">${isleArt(J)}${S.era < J.era ? `<small class="lockc">🔒 ${tr('era.n', { n: J.era })}</small>` : `<small class="t3">${tr('exp.isle.' + J.id + '.name')}</small>`}${S.era >= J.era ? rel(J) : ''}</div>`).join('')}
    ${S.exp.map((e, k) => `<div class="xship" id="xs-${k}">${SHIP_SVG}</div>`).join('')}</div>
    <div class="xdet"><div class="xd"><h3 class="t3">${tr('exp.isle.' + I.id + '.name')}</h3>${tr('exp.isle.' + I.id + '.desc')}
      <div style="margin-top:6px"><b>${tr('exp.relic')}:</b> ${tr('exp.relics.' + I.id)} ${rel(I)}<br><small>${tr('exp.bonus.' + RELIC[I.id])}${relic(I.id) ? ' ✔' : ''}</small></div></div>
      <div class="xc"><div class="xtiers">${XT.map((T, t) => { const p = xProg(I.id), op = xOpen(I.id, t);
          return `<button class="xt ${t === xTier ? 'on' : ''} ${op ? '' : 'lock'}" data-xt="${t}"><b>${tr('exp.tier.' + T.k)}</b><small>${op ? '⏱ ' + fmtT(xSecs(I, t)) : '🔒 ' + tr('exp.tier_lock', { a: Math.min(p[t - 1], T.need), n: T.need, tier: tr('exp.tier.' + XT[t - 1].k) })}</small></button>`; }).join('')}</div>
        <div class="xrow"><small>${tr(xTier ? 'exp.tier_relic' : 'exp.tier_norelic')}</small></div>
        <div class="xrow">⏱ <b>${fmtT(xSecs(I, xTier))}</b></div>
        <div class="xrow"><span class="pill ${S.sup < c.sup ? 'no' : ''}">${ICON('crate')}${nf(c.sup)}</span>${Object.entries(c.food).map(([g, n]) => `<span class="pill xneed ${(S.store[g] || 0) < n ? 'no' : ''}" data-g="${g}" data-need="${n}">${ICON(GOOD_ICON[g])}${S.store[g] || 0}/${n}</span>`).join('')}</div>
        <div class="xrow find"><small>${tr('exp.may_find')}</small> ${ICON('coin').replace('<svg', '<svg style="width:22px;height:22px"')} ${ICON('gift').replace('<svg', '<svg style="width:22px;height:22px"')} ${ICON('gem').replace('<svg', '<svg style="width:22px;height:22px"')} ${ICON('relic').replace('<svg', '<svg style="width:22px;height:22px"')}</div>
        <button class="btn ${!lock && !busyHere && free && xCan(I, xTier) ? 'go' : ''}" id="xsend" ${lock || busyHere || !free ? 'disabled' : ''}><span class="t3">${lock ? '🔒 ' + tr('era.n', { n: I.era }) : busyHere ? tr('exp.away') : !free ? tr('exp.no_crew') : tr('exp.send')}</span></button></div></div>
    <div class="xcrews">${Array.from({ length: xSlots() }, (_, k) => { const e = S.exp[k];
      if (!e) return `<div class="xcrew">${SHIP_SVG}<span>${tr('exp.crew_ready')}</span></div>`;
      const left = Math.max(0, (e.end - now) / 1000);
      return left > 0 ? `<div class="xcrew">${SHIP_SVG}<span>${tr('exp.isle.' + e.isle + '.name')} · ${tr('exp.tier.' + XT[e.t || 0].k)}<br>⏱ <b class="xleft" data-k="${k}">${fmtT(left)}</b></span><button class="btn" data-xskip="${k}"><span class="t3">${Math.max(1, Math.ceil(left / 1800))} 💎</span></button></div>`
        : `<div class="xcrew back">${SHIP_SVG}<span>${tr('exp.back', { name: tr('exp.isle.' + e.isle + '.name') })}</span><button class="btn go" data-xget="${k}"><span class="t3">${tr('exp.collect')}</span></button></div>`; }).join('')}</div>`;
  $$('#xbox [data-isle]').forEach(d => d.onclick = () => { xSel = d.dataset.isle; xTier = 0; renderExp(); });
  $$('#xbox [data-xt]').forEach(b => b.onclick = () => { const t = +b.dataset.xt; if (!xOpen(I.id, t)) { toast(b.querySelector('small').textContent, 'red'); return; } xTier = t; renderExp(); });
  $('#xsend').onclick = () => {
    if (!xCan(I, xTier)) { toast(tr('exp.need'), 'red'); return; }
    S.sup -= c.sup; for (const [g, n] of Object.entries(c.food)) S.store[g] -= n;
    S.exp.push({ isle: I.id, t: xTier, end: Date.now() + xSecs(I, xTier) * 1000, total: xSecs(I, xTier) * 1000 }); play('build'); toast(tr('exp.sent', { name: tr('exp.isle.' + I.id + '.name') }), 'gold'); render(); renderExp();
  };
  $$('#xbox [data-xskip]').forEach(b => b.onclick = () => { const e = S.exp[+b.dataset.xskip], cost = gemCost((e.end - Date.now()) / 1000);
    if (S.gem < cost) { toast(tr('ui.not_enough_gems'), 'red'); return; } S.gem -= cost; e.end = Date.now(); render(); renderExp(); });
  $$('#xbox [data-xget]').forEach(b => b.onclick = () => { const k = +b.dataset.xget, e = S.exp[k], J = ISLES.find(x => x.id === e.isle), loot = xLoot(J, e.t || 0); S.exp.splice(k, 1); S.expDone = (S.expDone || 0) + 1; xProg(e.isle)[e.t || 0]++;
    let relDone = false;
    for (const r of loot) { if (r.k === 'relic') { S.relics[r.id] = (S.relics[r.id] || 0) + 1; relDone = S.relics[r.id] === 3; } else grant(r); }
    evEarn('deliver'); flyReward('gold', 6); play(relDone ? 'levelup' : 'done');
    const art = r => r.k === 'relic' ? ICON('relic') : rIcon(r), nm = r => r.k === 'relic' ? tr('exp.relic_piece') : r.k === 'gold' ? tr('resources.gold') : r.k === 'gem' ? tr('resources.stargems') : PARTS[r.k] ? tr('vault.' + r.k) : tr('goods.' + r.k);
    renderExp(); showLoot(tr('exp.loot_title', { name: tr('exp.isle.' + J.id + '.name') }), loot.map(r => ({ art: art(r), n: r.k === 'gold' ? nf(r.n) : '×' + r.n, name: nm(r), hi: r.k === 'relic' || r.k === 'gem' || !!PARTS[r.k] })));
    if (relDone) { burst(); toast(tr('exp.relic_done', { name: tr('exp.relics.' + J.id) }), 'gold'); }
    render(); });
  xMove();
}
/* "Your crew is back!": a clear popup with everything they brought (it is already in your storage) */
function showLoot(title, items) {
  const p = $('#lootpop');
  p.innerHTML = `<div class="lootcard"><h3 class="t3">${title}</h3><div class="lootgrid">${items.map((r, i) => `<div class="li ${r.hi ? 'hi' : ''}" style="--d:${i * 0.09}s">${r.art}<b class="t3">${r.n}</b><small>${r.name}</small></div>`).join('')}</div>
    <p class="lootnote">${tr('exp.loot_note')}</p><button class="btn go" id="lootok"><span class="t3">${tr('exp.loot_ok')}</span></button></div>`;
  p.hidden = false; $('#lootok').onclick = () => { p.hidden = true; play('click'); };
}
function xMove() {   // ships glide along their routes while the map is open
  if (!$('#p-expeditions').classList.contains('on')) return;
  const map = $('.xmap'); if (!map) return; const W = map.clientWidth, H = map.clientHeight, now = Date.now();
  (S.exp || []).forEach((e, k) => { const el = $('#xs-' + k), path = $('#xr-' + e.isle); if (!el || !path) return;
    const f = Math.min(1, 1 - (e.end - now) / e.total), out = f < 0.5, t = out ? f * 2 : 2 - f * 2, L = path.getTotalLength(), pt = path.getPointAtLength(L * t);
    el.style.left = pt.x / 100 * W + 'px'; el.style.top = pt.y / 100 * H + 'px'; el.style.transform = `translate(-50%,-50%) scaleX(${(out ? 1 : -1) * (e.isle && ISLES.find(x => x.id === e.isle).x < 50 ? -1 : 1)})`; });
  $$('.xleft').forEach(b => { const e = S.exp[+b.dataset.k]; if (e) { const l = (e.end - now) / 1000; if (l <= 0) renderExp(); else b.textContent = fmtT(l); } });
}
setInterval(() => { xMove(); if (loaded) { const n = (S.exp || []).filter(e => e.end <= Date.now()).length; const b = $('#xbadge'); b.textContent = n; b.style.display = n ? '' : 'none'; } }, 1000);
/* ---------- Calling picker ---------- */
const SWITCH_COST = 150;
const PORTRAITS = (() => {
  const base = (bg, dk, body, extra, face = '#F2C9A0') => `<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="46" fill="${bg}" stroke="#1E1A26" stroke-width="4"/><circle cx="50" cy="50" r="40" fill="${dk}" opacity=".35"/>
    <path d="M16,96 Q18,68 50,64 Q82,68 84,96 Z" fill="${body}" stroke="#1E1A26" stroke-width="3.4"/><ellipse cx="50" cy="46" rx="18" ry="20" fill="${face}" stroke="#1E1A26" stroke-width="3"/>
    <circle cx="43" cy="45" r="2.4" fill="#1E1A26"/><circle cx="57" cy="45" r="2.4" fill="#1E1A26"/><path d="M44,56 Q50,60 56,56" stroke="#1E1A26" stroke-width="2.4" fill="none"/>${extra}</svg>`;
  return {
    healer: base('#3EB489', '#1F6E52', '#2F8F6B', `<path d="M30,48 Q28,22 50,20 Q72,22 70,48 Q66,34 50,32 Q34,34 30,48 Z" fill="#2F8F6B" stroke="#1E1A26" stroke-width="2.6"/>
      <path d="M34,30 q4,-6 8,0 q4,-6 8,0 q4,-6 8,0 q4,-6 8,0" stroke="#8FD16A" stroke-width="4" fill="none"/><circle cx="38" cy="26" r="2.4" fill="#FF8AD8"/><circle cx="62" cy="26" r="2.4" fill="#FFE15A"/>
      <path d="M68,92 V74 l-4,-6 h10 l-4,6" fill="#9BE38F" stroke="#1E1A26" stroke-width="2.2"/><path d="M44,70 h12 M50,64 v12" stroke="#F4F1EA" stroke-width="4"/>`),
    forge: base('#E0713A', '#8A3A16', '#7A4E2A', `<path d="M32,40 Q32,24 50,24 Q68,24 68,40" fill="#C9772E" stroke="#1E1A26" stroke-width="2.4"/><path d="M32,52 Q32,76 50,78 Q68,76 68,52 Q60,62 50,60 Q40,62 32,52 Z" fill="#C9772E" stroke="#1E1A26" stroke-width="2.6"/>
      <rect x="32" y="36" width="36" height="8" rx="4" fill="#56627A" stroke="#1E1A26" stroke-width="2"/><circle cx="42" cy="40" r="5" fill="#9FF7FF" stroke="#1E1A26" stroke-width="1.6"/><circle cx="58" cy="40" r="5" fill="#9FF7FF" stroke="#1E1A26" stroke-width="1.6"/>
      <path d="M36,74 h28 v22 h-28 Z" fill="#5A3A26" stroke="#1E1A26" stroke-width="2.4"/><path d="M74,96 L80,66" stroke="#1E1A26" stroke-width="5"/><rect x="72" y="60" width="16" height="9" rx="2" fill="#B9C6D6" stroke="#1E1A26" stroke-width="2" transform="rotate(14 80 64)"/>`),
    trader: base('#E8B23A', '#7A5A10', '#7B45E0', `<path d="M28,36 Q28,18 50,18 Q72,18 72,36 Q62,30 50,30 Q38,30 28,36 Z" fill="#B0243A" stroke="#1E1A26" stroke-width="2.6"/><circle cx="50" cy="24" r="4" fill="#9FF7FF" stroke="#1E1A26" stroke-width="1.6"/>
      <path d="M70,22 q12,-8 14,4 q-8,-2 -12,4" fill="#3E9B1F" stroke="#1E1A26" stroke-width="1.8"/><circle cx="32" cy="52" r="3" fill="none" stroke="#F2C14E" stroke-width="2.4"/>
      <path d="M40,58 q10,6 20,0" stroke="#7A4E2A" stroke-width="3" fill="none"/><path d="M62,80 q8,-8 16,0 q2,10 -8,12 q-10,-2 -8,-12 Z" fill="#C9A46A" stroke="#1E1A26" stroke-width="2"/><circle cx="70" cy="86" r="3" fill="#F2C14E"/>`),
    seer: base('#8E6BE0', '#4B3F8F', '#4B3F8F', `<path d="M26,64 Q24,26 50,16 Q76,26 74,64 Q68,40 50,36 Q32,40 26,64 Z" fill="#4B3F8F" stroke="#1E1A26" stroke-width="2.6"/>
      <circle cx="43" cy="45" r="3" fill="#4FF3FF"/><circle cx="57" cy="45" r="3" fill="#4FF3FF"/><path d="M50,28 l2,4 4,1 -3,3 1,4 -4,-2 -4,2 1,-4 -3,-3 4,-1 Z" fill="#FFE7A0"/>
      <path d="M80,96 V40" stroke="#1E1A26" stroke-width="5"/><path d="M80,96 V40" stroke="#9C7A5A" stroke-width="2.6"/><circle cx="80" cy="36" r="7" fill="#9FF7FF" stroke="#1E1A26" stroke-width="2"/>`, '#E6D2C0'),
    beast: base('#B5793A', '#5A3A1A', '#8A5A3A', `<path d="M28,46 Q22,22 46,20 Q70,16 74,44 Q66,30 50,30 Q36,30 28,46 Z" fill="#7A3A1A" stroke="#1E1A26" stroke-width="2.6"/><path d="M70,28 q14,-10 14,6 q-6,-4 -12,0" fill="#F2C14E" stroke="#1E1A26" stroke-width="1.8"/>
      <path d="M18,80 Q30,64 50,70 Q70,64 82,80 Q70,74 50,80 Q30,74 18,80 Z" fill="#E9E2D0" stroke="#1E1A26" stroke-width="2.4"/><path d="M34,52 l4,2 M62,52 l-4,2" stroke="#7A3A1A" stroke-width="2"/>`),
    none: base('#56627A', '#2C3346', '#3A4458', `<text x="50" y="56" font-size="34" font-family="Lilita One,sans-serif" text-anchor="middle" fill="#fff" stroke="#1E1A26" stroke-width="3" paint-order="stroke">?</text>`, '#56627A'),
  };
})();
let clSel = null;
function openCalling() { clSel = S.cls || null; renderCalling(); openPanel('calling'); }
function renderCalling() {
  const sw = !!S.cls;
  $('#clbox').innerHTML = `<p class="desc" style="text-align:center;margin:-4px 0 12px">${tr(sw ? 'callings.switch_intro' : 'callings.intro', { n: SWITCH_COST })}</p><div class="clgrid">${CLASS_KEYS.map(k => {
    const c = CL.classes[k], g = c.ages[0];
    return `<button class="clcard ${clSel === k ? 'sel' : ''} ${S.cls === k ? 'cur' : ''}" data-cl="${k}" style="--pc:${c.col};--pd:${c.dark}">${PORTRAITS[k]}<b class="t3">${tr('callings.' + k + '.name')}</b><small>${tr('callings.' + k + '.title')}</small>
      <div class="clgoods">${[g.raw, ...g.goods.slice(0, 4)].map(x => ICON(GOOD_ICON[x])).join('')}</div>${S.cls === k ? `<span class="clcur t3">${tr('callings.current')}</span>` : ''}</button>`; }).join('')}</div>
    ${clSel ? `<div class="cldet" style="--pc:${CL.classes[clSel].col}"><p>${tr('callings.' + clSel + '.desc')}</p><p><b>${tr('callings.' + clSel + '.perk')}</b></p>
      <button class="btn ${clSel === S.cls ? '' : 'go'} big" id="clgo" ${clSel === S.cls ? 'disabled' : ''}><span class="t3">${clSel === S.cls ? tr('callings.current') : sw ? tr('callings.switch_to', { name: tr('callings.' + clSel + '.name') }) + ` · ${SWITCH_COST} 💎` : tr('callings.become', { name: tr('callings.' + clSel + '.name') })}</span></button></div>` : ''}`;
  $$('[data-cl]').forEach(b => b.onclick = () => { clSel = b.dataset.cl; play('click'); renderCalling(); });
  const go = $('#clgo'); if (go) go.onclick = () => chooseCalling(clSel);
}
function chooseCalling(k) {
  const old = S.cls;
  if (old) { if (S.gem < SWITCH_COST) { toast(tr('ui.not_enough_gems'), 'red'); return; } S.gem -= SWITCH_COST; S.clSwitches = (S.clSwitches || 0) + 1; }
  S.cls = k; S.patron = null;
  if (old) {   // the old class buildings turn into the new class's buildings of the same Age (levels are kept)
    S.jobs = S.jobs.filter(j => !String(j.st).startsWith('cl_' + old + '_'));
    $$('.obj').filter(g => (g.dataset.n || '').startsWith('cl_' + old + '_')).forEach(g => {
      const nk = g.dataset.n.replace('cl_' + old + '_', 'cl_' + k + '_'), d = BUILD.find(b => b.key === nk); if (!d) return;
      const gx = +g.dataset.gx, gy = +g.dataset.gy, id = g.dataset.id, lvl = +g.dataset.lvl || 1;
      if (ups.has(g)) { ups.get(g).chip.remove(); ups.delete(g); }
      removeObj(g); createBuilding(d, gx, gy, id, lvl);
    });
  }
  closePanels(); play('levelup'); burst(); setTimeout(burst, 350);
  toast(tr(old ? 'callings.switched' : 'callings.welcome', { name: tr('callings.' + k + '.name') }), 'gold');
  pipReact('callings.pip_' + k, 'happy', 6000);
  render(); scheduleTrails();
  if (!old) setTimeout(() => { btab = 'calling'; openPanel('build'); }, 1600);
}
/* ---------- item lookup: where a good comes from, what it's used for, and a button to go there ---------- */
const mineOK = g => !classOf(g) || classOf(g) === S.cls;
function goThere(key) {
  const el = $(`.bld[data-b="${key}"]`); closePanels();
  if (el) { setTimeout(() => { focusOn(el); openBuilding(el); }, 150); return; }
  const d = BUILD.find(b => b.key === key); if (!d) return;
  if (d.req && !rDone(d.req)) { toast(tr('research.needs', { name: tr('research.t.' + d.req + '.name') }), 'red'); return; }
  btab = d.tab; openPanel('build'); toast(tr('item.build_first', { name: tr('buildings.' + key + '.name') }));
  setTimeout(() => { const c = $(`[data-bk="${key}"]`); if (c) { c.scrollIntoView({ block: 'center' }); c.classList.add('flash'); setTimeout(() => c.classList.remove('flash'), 1500); } }, 200);
}
function focusOn(el) { try { const b = el.getBBox(), m = el.transform.baseVal.consolidate(); const x = (m ? m.matrix.e : 0) + b.x + b.width / 2, y = (m ? m.matrix.f : 0) + b.y + b.height / 2; vb.x = clampX(x - vb.w / 2); vb.y = clampY(y - vb.h / 2); applyVB(); } catch (e) {} }
function openItem(g) {
  if (!GOOD_ICON[g] && !PARTS[g]) return;
  const recs = RECIPES.filter(r => r.out === g), prods = BUILD.filter(d => d.prod && d.prod.res === g && (!d.cls || d.cls === S.cls));
  const uses = RECIPES.filter(r => r.need[g] && mineOK(r.out)), wanted = [...orders.filter(o => o.need[g]), ...(S.patron && S.patron.need[g] ? [S.patron] : [])];
  const locked = !goodOK(g), name = PARTS[g] ? tr('vault.' + g) : tr('goods.' + g);
  let h = `<div class="ithead">${ICON(iconOf(g))}<div><b>${name}</b><small>${tr('item.have', { n: nf(PARTS[g] ? S.parts[g] : S.store[g] || 0) })}${PRICE[g] ? ' · ' + tr('item.worth', { n: nf(basePrice(g, 1)) }) : ''}${classOf(g) ? ' · ' + tr('callings.' + classOf(g) + '.name') : ''}</small>
    ${locked ? `<small>🔒 ${tr('research.needs', { name: tr('research.t.' + GOOD_REQ[g] + '.name') })}</small>` : ''}</div></div>`;
  h += `<div class="itsec">${tr('item.how')}</div>`;
  for (const d of prods) h += `<div class="itrow">${ICON(iconOf(g))}<span class="nm">${tr('item.produced_by', { name: tr('buildings.' + d.key + '.name') })}</span><button class="btn go" data-go="${d.key}"><span class="t3">${tr('item.go')}</span></button></div>`;
  for (const r of recs) h += `<div class="itrow"><div class="ing">${Object.entries(r.need).map(([x, n]) => itemHTML(x, n, S.store[x] || 0)).join('')}</div><span class="nm">→ ${tr('buildings.' + STX[r.st].b + '.name')}<br><small>⏱ ${fmtT(craftSecs(r))}</small></span><button class="btn go" data-go="${STX[r.st].b}"><span class="t3">${tr('item.go')}</span></button></div>`;
  if (PARTS[g]) h += `<div class="itrow">${ICON(g)}<span class="nm">${tr('item.part_src')}</span><button class="btn go" data-shop><span class="t3">${tr('item.go')}</span></button></div>`;
  if (!prods.length && !recs.length && !PARTS[g]) h += `<div class="itrow"><span class="nm">${tr('item.no_src')}</span></div>`;
  if (uses.length) h += `<div class="itsec">${tr('item.used')}</div><div class="itchips">${uses.map(r => `<span class="itchip" data-g="${r.out}">${ICON(iconOf(r.out))}${tr('goods.' + r.out)}</span>`).join('')}</div>`;
  if (wanted.length) h += `<div class="itsec">${tr('item.wanted')}</div>${wanted.map(o => `<div class="itrow">${ICON('coin')}<span class="nm">${o === S.patron ? tr('callings.' + S.cls + '.patron') : tr('orders.title')}: ×${o.need[g]} → ${nf(o.gold)}</span><button class="btn" data-orders><span class="t3">${tr('item.go')}</span></button></div>`).join('')}`;
  $('#itembox').innerHTML = h;
  $$('#itembox [data-go]').forEach(b => b.onclick = () => goThere(b.dataset.go));
  $$('#itembox [data-shop]').forEach(b => b.onclick = () => { closePanels(); openPanel('shop'); });
  $$('#itembox [data-orders]').forEach(b => b.onclick = () => { closePanels(); openPanel('orders'); });
  openPanel('item');
}
document.addEventListener('click', e => {
  const t = e.target.closest('[data-g]'); if (!t || t.closest('.bcard')) return;
  e.stopPropagation(); e.preventDefault(); openItem(t.dataset.g);
}, true);

/* hover card for goods (mouse only): what it is, how many you have, where it is made */
function goodSrc(g) {
  const prods = BUILD.filter(d => d.prod && d.prod.res === g && (!d.cls || d.cls === S.cls)), recs = RECIPES.filter(r => r.out === g);
  const out = prods.map(d => tr('item.produced_by', { name: tr('buildings.' + d.key + '.name') }));
  for (const r of recs) out.push(tr('item.made_in', { name: tr('buildings.' + STX[r.st].b + '.name'), from: Object.entries(r.need).map(([x, n]) => n + '× ' + tr('goods.' + x)).join(', ') }));
  if (!out.length) out.push(PARTS[g] ? tr('item.part_src') : tr('item.no_src'));
  return out;
}
let gtip = null;
document.addEventListener('mouseover', e => {
  if (!matchMedia('(hover: hover)').matches) return;
  const t = e.target.closest('.xneed[data-g]');
  if (!t) { if (gtip) gtip.hidden = true; return; }
  if (!gtip) { gtip = document.createElement('div'); gtip.id = 'gtip'; document.body.appendChild(gtip); }
  const g = t.dataset.g, have = S.store[g] || 0, need = +t.dataset.need || 0, locked = !goodOK(g);
  gtip.innerHTML = `<div class="gth">${ICON(iconOf(g))}<b>${tr('goods.' + g)}</b></div><div class="${have < need ? 'gtno' : 'gtok'}">${tr('item.have', { n: nf(have) })}${need ? ' · ' + tr('item.need_n', { n: nf(need) }) : ''}</div>`
    + (locked ? `<div class="gtno">🔒 ${tr('research.needs', { name: tr('research.t.' + GOOD_REQ[g] + '.name') })}</div>` : '')
    + `<div class="gts">${tr('item.how')}</div>${goodSrc(g).map(x => `<div>• ${x}</div>`).join('')}<small>${tr('item.click_more')}</small>`;
  gtip.hidden = false;
  const r = t.getBoundingClientRect(), w = gtip.offsetWidth, h = gtip.offsetHeight;
  gtip.style.left = Math.max(6, Math.min(innerWidth - w - 6, r.left + r.width / 2 - w / 2)) + 'px';
  gtip.style.top = (r.top - h - 8 > 6 ? r.top - h - 8 : r.bottom + 8) + 'px';
});
document.addEventListener('click', () => { if (gtip) gtip.hidden = true; }, true);

/* ---------- collect all ---------- */
const readyBubbles = () => $$('#bubbles .bubble:not(.pop):not(.idle)').filter(b => b.style.display !== 'none' && b.getBoundingClientRect().width > 0);
function collectAll() { const bs = readyBubbles(); let full = 0; bs.forEach(b => { const r = collect(b, true); if (r === 'full' || r === 'part') full++; }); if (full) toast(tr('status.full_collect'), 'red'); return bs.length; }
$('#collectall').onclick = () => { collectAll(); };

/* ---------- welcome back: what finished while you were away ---------- */
let AWAY = null;
function noteAway(d) {
  const now = Date.now(), ms = now - (d.t || now);
  if (ms < (FAST ? 20000 : 10 * 60000)) return;
  const crafts = {}; for (const j of d.S.jobs || []) if (j.end <= now && RECIPES[j.i]) crafts[RECIPES[j.i].out] = (crafts[RECIPES[j.i].out] || 0) + 1;
  AWAY = { ms, crafts, builds: (d.ups || []).filter(u => u.end <= now).length, exp: ((d.S && d.S.exp) || []).filter(e => e.end <= now).length, k: S.knowledge };
}
function openAway() {
  const A = AWAY; AWAY = null; if (!A) return;
  const n = readyBubbles().length, h = Math.floor(A.ms / 3600000), m = Math.floor(A.ms % 3600000 / 60000);
  const rows = [];
  if (n) rows.push(`<div class="awayrow">${ICON('coin')}<span><b>${n}</b> ${tr('away.ready')}</span></div>`);
  for (const [g, c] of Object.entries(A.crafts)) rows.push(`<div class="awayrow">${ICON(GOOD_ICON[g])}<span><b>×${c}</b> ${tr('goods.' + g)} ${tr('away.crafted')}</span></div>`);
  if (A.builds) rows.push(`<div class="awayrow">${ICON('hammer')}<span><b>${A.builds}</b> ${tr('away.builds')}</span></div>`);
  if (A.exp) rows.push(`<div class="awayrow">${ICON('ship')}<span><b>${A.exp}</b> ${tr('away.exp')}</span></div>`);
  if (S.knowledge > A.k) rows.push(`<div class="awayrow">${ICON('book')}<span><b>+${S.knowledge - A.k}</b> ${tr('resources.knowledge')}</span></div>`);
  if (!rows.length) return;
  $('#awaybox').innerHTML = `<p class="desc" style="text-align:center;margin:-4px 0 10px">${tr('away.desc', { t: h ? `${h}h ${m}m` : `${m}m` })}</p>${rows.join('')}
    <button class="btn go big" id="awaygo" style="width:100%;margin-top:6px"><span class="t3">${n ? tr('away.collect_all') + ` (${n})` : tr('away.ok')}</span></button>`;
  openPanel('away');
  $('#awaygo').onclick = () => { closePanels(); collectAll(); if (A.exp) setTimeout(() => openPanel('expeditions'), 1200); else if (S.tut >= TUT.length && loginReady()) setTimeout(() => openPanel('login'), 1600); };
}

/* ---------- building status: a green arrow where an upgrade is ready to start, a red ! on a full storehouse ---------- */
function canUpgrade(g) {
  const key = g.dataset.b, d = BUILDINGS[key], lvl = +g.dataset.lvl || 0;
  if (!d || !g.classList.contains('bld') || lvl < 1 || ups.has(g) || busyBuilders() >= S.builders) return false;
  if (!(BUILD.find(b => b.key === key) || {}).click) return false;
  if (key === 'town_hall' ? lvl >= ghEraMax() : lvl >= bldCap()) return false;
  const c = upCost(d, lvl, key); return S.gold >= c.gold && S.sup >= c.sup;
}
function statusTick() {
  if (!loaded) return;
  let layer = $('#badges'); if (!layer) { layer = document.createElementNS(NS, 'g'); layer.id = 'badges'; $('#bubbles').after(layer); }
  const want = new Map(), full = storeUsed() >= capB();
  // only the 3 cheapest upgrades get an arrow, so the island stays calm
  const cheap = $$('.bld').filter(canUpgrade).map(g => [g, upCost(BUILDINGS[g.dataset.b], +g.dataset.lvl, g.dataset.b).gold]).sort((a, b) => a[1] - b[1]).slice(0, 3).map(x => x[0]);
  for (const g of cheap) want.set(g.dataset.id, { g, kind: 'up' });
  if (full) { const st = $('.bld[data-b=storehouse]'); if (st) want.set(st.dataset.id, { g: st, kind: 'full' }); }
  for (const b of $$('#badges .upb')) { const w = want.get(b.dataset.id); if (!w || w.kind !== b.dataset.kind) b.remove(); else want.delete(b.dataset.id); }
  for (const [id, { g, kind }] of want) {
    const bb = g.getBBox(), m = g.transform.baseVal.consolidate(), x = (m ? m.matrix.e : 0) + bb.x + 18, y = (m ? m.matrix.f : 0) + bb.y + 22;
    const b = document.createElementNS(NS, 'g'); b.setAttribute('class', 'upb'); b.dataset.id = id; b.dataset.kind = kind; b.setAttribute('transform', `translate(${x},${y})`);
    b.innerHTML = kind === 'up' ? `<circle r="13" fill="#3E9B1F" stroke="#1E1A26" stroke-width="3"/><path d="M0,-7 L7,1 H3 V7 H-3 V1 H-7 Z" fill="#fff"/>`
      : `<circle r="13" fill="#E8463A" stroke="#1E1A26" stroke-width="3"/><text y="6" text-anchor="middle" font-size="18" font-family="Lilita One,sans-serif" fill="#fff">!</text>`;
    b.addEventListener('click', e => { e.stopPropagation(); if (kind === 'full') { openPanel('storage'); toast(tr('status.full'), 'red'); } else openBuilding(g, true); });
    layer.appendChild(b);
  }
  const n = readyBubbles().length, ca = $('#collectall'); ca.hidden = n < 3 || S.tut < TUT.length; $('#ca-n').textContent = n;
}
setInterval(statusTick, 1500);

/* ---------- next goal: always one clear, useful next step ---------- */
function goalList() {
  if (S.tut < TUT.length) return [];
  const L = []; const add = g => { if (g && L.length < 5 && !L.some(x => x.t === g.t)) L.push(g); };
  const ok = o => Object.entries(o.need).every(([g, n]) => (S.store[g] || 0) >= n);
  if (!S.cls) add({ i: 'star', t: tr('goal.calling'), go: () => openCalling() });
  if (readyBubbles().length >= 4) add({ i: 'coin', t: tr('goal.collect', { n: readyBubbles().length }), go: collectAll });
  if (S.patron && ok(S.patron)) add({ i: 'coin', t: tr('goal.patron', { name: tr('callings.' + S.cls + '.patron') }), go: () => openPanel('orders') });
  const oi = orders.findIndex(ok); if (oi >= 0) add({ i: 'coin', t: tr('goal.deliver'), go: () => openPanel('orders') });
  if ((S.exp || []).some(e => e.end <= Date.now())) add({ i: 'ship', t: tr('goal.exp_back'), go: () => openPanel('expeditions') });
  const ready = (RESEARCH[S.era] || []).find(t => !rDone(t.id) && rOpen(t) && (S.rs[t.id] || 0) >= kpOf(t));
  if (ready) add({ i: 'book', t: tr('goal.research_finish', { name: tr('research.t.' + ready.id + '.name') }), go: () => { rsel = ready.id; openPanel('research'); } });
  if (dailyDone() && !S.daily.claimed) add({ i: 'gift', t: tr('goal.daily_claim'), go: () => openPanel('quests') });
  const idle = STATIONS.map(st => [st, stationEl(st)]).find(([st, g]) => g && +g.dataset.lvl > 0 && !ups.has(g) && jobsOf(st).length < slotsOf(st)
    && RECIPES.some(r => r.st === st && (!r.req || rDone(r.req)) && Object.entries(r.need).every(([x, n]) => (S.store[x] || 0) >= n)));
  if (idle) add({ i: 'hammer', t: tr('goal.craft', { name: tr('buildings.' + ST_BLD[idle[0]] + '.name') }), go: () => openCraft(idle[0]) });
  const upg = $$('.bld').find(canUpgrade);
  if (upg) add({ i: 'hammer', t: tr('goal.upgrade', { name: tr('buildings.' + upg.dataset.b + '.name') }), go: () => { focusOn(upg); openBuilding(upg, true); } });
  if (busyBuilders() < S.builders) {
    const nb = BUILD.find(d => (d.tab === 'producers' || d.tab === 'calling' || d.tab === 'homes') && (!d.cls || d.cls === S.cls) && (!d.req || rDone(d.req)) && !d.ev && owned(d.key) === 0 && S.gold >= d.gold && S.sup >= d.sup);
    if (nb) add({ i: 'hammer', t: tr('goal.build', { name: tr('buildings.' + nb.key + '.name') }), go: () => goThere(nb.key) });
  }
  if (S.knowledge > 0 && (RESEARCH[S.era] || []).some(t => !rDone(t.id) && rOpen(t))) add({ i: 'book', t: tr('goal.research'), go: () => openPanel('research') });
  if (S.daily.tasks.length && !dailyDone()) add({ i: 'scroll', t: tr('goal.daily', { a: S.daily.tasks.filter(t => t.p >= t.n).length, b: S.daily.tasks.length }), go: () => openPanel('quests') });
  return L;
}
const nextGoal = () => goalList()[0] || null;
let goalNow = null, tipsSeen = '';
/* Suggestions live behind a small light-bulb next to Builders instead of a bar across the screen: the number shows how many
   there are, the bulb pulses when a new top suggestion appears, and a tap opens the list. */
function goalTick() {
  if (!loaded) return; const L = goalList(), b = $('#tipsb');
  b.hidden = !L.length || document.body.classList.contains('placing'); $('#tipsn').textContent = L.length;
  const top = L[0] ? L[0].t : ''; if (top && top !== tipsSeen) { b.classList.remove('new'); void b.offsetWidth; b.classList.add('new'); tipsSeen = top; }
  goalNow = L[0] || null; if (!$('#tipsdd').hidden) renderTips(L);
}
function renderTips(L) {
  L = L || goalList(); const dd = $('#tipsdd');
  if (!L.length) { dd.hidden = true; return; }
  dd.innerHTML = `<h4>${tr('ui.tips_title')}</h4>` + L.map((g, i) => `<button data-tip="${i}">${ICON(g.i)}<span>${g.t}</span><b>›</b></button>`).join('');
  $$('#tipsdd [data-tip]').forEach(x => x.onclick = e => { e.stopPropagation(); play('click'); dd.hidden = true; L[+x.dataset.tip].go(); });
}
$('#tipsb').onclick = e => { e.stopPropagation(); play('click'); const dd = $('#tipsdd'); dd.hidden = !dd.hidden; if (!dd.hidden) renderTips(); };
addEventListener('pointerdown', e => { if (!e.target.closest('#tipsdd,#tipsb')) $('#tipsdd').hidden = true; }, true);
setInterval(goalTick, 1500);

/* ---------- profile, achievements and album ---------- */
/* Achievements: 5 stages each. Every stage pays a little XP and 1–3 Stargems; later stages take far longer. */
const ACH = [
  ['collect', () => S.collected, [500, 3000, 12000, 40000, 120000]], ['deliver', () => S.delivered, [50, 300, 1000, 3000, 8000]],
  ['craft', () => Object.values(S.mastery || {}).reduce((a, b) => a + b, 0), [100, 800, 4000, 16000, 50000]],
  ['upgrade', () => S.upgraded, [40, 200, 600, 1500, 4000]], ['research', () => Object.keys(S.rdone || {}).length, [15, 50, 100, 150, 200]], ['era', () => S.era, [3, 6, 10, 15, 20]],
  ['explore', () => S.expDone || 0, [20, 100, 300, 800, 2000]], ['relics', () => Object.values(S.relics || {}).filter(n => n >= 3).length, [1, 2, 4, 6, 8]], ['streak', () => (S.login || {}).streak || 0, [7, 30, 60, 100, 200]],
  ['charm', () => charmCache, [8, 16, 24, 32, 40]], ['album', () => Object.keys(S.seen || {}).length, [30, 70, 120, 180, 240]], ['level', () => S.lvl, [15, 30, 45, 60, 80]]];
const ACH_GEMS = [1, 1, 2, 2, 3], ACH_XP = [50, 150, 400, 1000, 2500], MEDAL = ['🥉', '🥈', '🥇', '🏅', '👑'], ACH_N = 5;
const achTier = a => a[2].filter(n => a[1]() >= n).length, achClaimable = () => ACH.reduce((s, a) => s + Math.max(0, achTier(a) - ((S.ach || {})[a[0]] || 0)), 0);
function albumSets() {
  const sets = [];
  for (let e = 1; e <= 20; e++) { const gs = Object.keys(GOOD_ICON).filter(g => !classOf(g) && goodEra(g) === e && !PARTS[g]); if (gs.length) sets.push({ id: 'e' + e, era: e, gs, name: tr('eras.' + e) }); }
  if (S.cls) CL.classes[S.cls].ages.forEach((a, i) => sets.push({ id: 'c_' + S.cls + i, era: i * 5 + 1, gs: [a.raw, ...a.goods], name: tr('callings.' + S.cls + '.name') + ' · ' + tr('age.n' + (i + 1)) }));
  return sets;
}
const setReward = st => ({ gem: 1 + Math.floor(st.era / 5), xp: 60 * st.era });
const albumClaimable = () => albumSets().filter(st => st.gs.every(g => S.seen && S.seen[g]) && !(S.albumGot || {})[st.id]).length;
let pftab = 'profile';
function renderProfile() {
  const tabs = ['profile', 'achievements', 'album'], ac = achClaimable(), al = albumClaimable();
  $('#pftabs').innerHTML = tabs.map(t => `<button class="tab t3 ${t === pftab ? 'on' : ''}" data-pf="${t}">${tr('profile.tab_' + t)}${t === 'achievements' && ac ? ` (${ac})` : t === 'album' && al ? ` (${al})` : ''}</button>`).join('');
  $$('[data-pf]').forEach(b => b.onclick = () => { pftab = b.dataset.pf; renderProfile(); });
  const box = $('#pfbox');
  if (pftab === 'profile') {
    const c = S.cls ? CL.classes[S.cls] : { col: '#2B3556', dark: '#161C30' }, seen = Object.keys(S.seen || {}).length, total = Object.keys(GOOD_ICON).filter(g => mineOK(g)).length;
    const stat = (k, v) => `<div class="pfstat"><b>${v}</b>${tr('profile.s_' + k)}</div>`;
    box.innerHTML = `<div class="pfhead" style="--pc:${c.col};--pd:${c.dark}">${PORTRAITS[S.cls || 'none']}<div><b>${(profile && profile.name) || $('#pname').textContent}</b>
      <small>${profile && profile.username ? '@' + profile.username + ' · ' : ''}${S.cls ? tr('callings.' + S.cls + '.name') : tr('callings.none')}</small>
      <small>⭐ ${tr('profile.level', { n: S.lvl })} · ${tr('era.label', { n: S.era, name: tr('eras.' + S.era) })} · ${tr('age.n' + ageOf(S.era))}</small></div></div>
      <div class="pfstats">${stat('collected', nf(S.collected))}${stat('delivered', nf(S.delivered))}${stat('crafted', nf(Object.values(S.mastery || {}).reduce((a, b) => a + b, 0)))}${stat('upgraded', nf(S.upgraded))}
      ${stat('research', nf(Object.keys(S.rdone || {}).length))}${stat('explore', nf(S.expDone || 0))}${stat('relics', Object.values(S.relics || {}).filter(n => n >= 3).length + '/8')}
      ${stat('album', `${seen}/${total}`)}${stat('ach', ACH.reduce((s, a) => s + ((S.ach || {})[a[0]] || 0), 0) + '/' + ACH.length * ACH_N)}${stat('streak', (S.login || {}).streak || 0)}${stat('charm', charmCache)}${stat('days', Math.max(1, Math.ceil((Date.now() - (S.since || Date.now())) / 864e5)))}</div>`;
  } else if (pftab === 'achievements') {
    box.innerHTML = `<p class="achintro">${tr('ach.intro')}</p>` + ACH.map(a => { const v = a[1](), got = Math.min(ACH_N, (S.ach || {})[a[0]] || 0), tier = achTier(a), done = got >= ACH_N, next = a[2][Math.min(got, ACH_N - 1)], ready = tier > got;
      return `<div class="ach ${ready ? 'ready' : ''} ${done ? 'done' : ''}"><span class="medal">${got ? MEDAL[got - 1] : '⚪'}</span><div class="at"><b>${tr('ach.' + a[0])} <small class="stg">${tr('ach.stage', { a: Math.min(got + 1, ACH_N), b: ACH_N })}</small></b>
        <span class="ado">${done ? tr('ach.all_done') : tr('ach.do_' + a[0], { n: nf(next) })}</span>
        <div class="qbar"><i style="width:${done ? 100 : Math.min(100, v / next * 100)}%"></i><span>${done ? '' : nf(Math.min(v, next)) + ' / ' + nf(next)}</span></div></div>
        ${done ? '<span class="adone">✔</span>' : `<div class="arw">${ready ? `<button class="btn gold" data-ach="${a[0]}"><span class="t3">${tr('ach.claim')}</span></button>` : `<small>${tr('ach.reward')}</small>`}<span>${ICON('gem')}${ACH_GEMS[got]} · +${nf(ACH_XP[got])} XP</span></div>`}</div>`; }).join('');
    $$('[data-ach]').forEach(b => b.onclick = () => { S.ach = S.ach || {}; const got = S.ach[b.dataset.ach] || 0; if (got >= ACH_N) return; S.ach[b.dataset.ach] = got + 1; S.gem += ACH_GEMS[got]; gainXP(ACH_XP[got]); flyReward('gem', 3); play('done'); render(); renderProfile(); });
  } else {
    box.innerHTML = `<p class="desc" style="margin:0 0 8px">${tr('album.desc')}</p>` + albumSets().map(st => { const lock = st.era > S.era, have = st.gs.filter(g => S.seen && S.seen[g]).length, full = have === st.gs.length, got = (S.albumGot || {})[st.id], rw = setReward(st);
      return `<div class="aset ${lock ? 'lock' : ''}"><div class="ah"><span>${lock ? '🔒 ' : ''}${st.name} · ${have}/${st.gs.length}</span>${got ? '✔' : full ? `<button class="btn gold" data-set="${st.id}"><span class="t3">${ICON('gem')} ${rw.gem}</span></button>` : `<small>${ICON('gem').replace('<svg', '<svg style="width:16px;height:16px"')} ${rw.gem}</small>`}</div>
        <div class="ai">${st.gs.map(g => `<span class="${S.seen && S.seen[g] ? '' : 'unseen'}" ${S.seen && S.seen[g] ? `data-g="${g}"` : ''} title="${S.seen && S.seen[g] ? tr('goods.' + g) : '?'}">${ICON(GOOD_ICON[g])}</span>`).join('')}</div></div>`; }).join('');
    $$('[data-set]').forEach(b => b.onclick = () => { const st = albumSets().find(x => x.id === b.dataset.set), rw = setReward(st); S.albumGot = S.albumGot || {}; S.albumGot[st.id] = 1; S.gem += rw.gem; gainXP(rw.xp); flyReward('gem', 5); play('levelup'); burst(); render(); renderProfile(); });
  }
}
$('#prof').onclick = () => { pftab = 'profile'; openPanel('profile'); };
function profileBadge() { const n = achClaimable() + albumClaimable(), b = $('#pfbadge'); b.textContent = n; b.style.display = n ? '' : 'none'; }
setInterval(() => { if (loaded) profileBadge(); }, 3000);
/* ---------- weather ---------- */
const FARMS = new Set(['farm_field', 'veg_garden', 'orchard', 'glowcap_grove', 'starbloom_garden', 'sheep_pen', 'skyox_pasture']);
function weatherTick() {
  const now = Date.now(); S.wx = S.wx || { k: 'clear', until: 0 };
  if (now >= S.wx.until) {
    const m = new Date().getMonth(), winter = m === 11 || m <= 1, r = Math.random();
    const k = winter ? (r < 0.5 ? 'clear' : r < 0.85 ? 'snow' : 'rain') : (r < 0.65 ? 'clear' : r < 0.95 ? 'rain' : 'snow');
    const mins = k === 'clear' ? 30 + Math.random() * 40 : 10 + Math.random() * 12;
    const was = S.wx.k; S.wx = { k, until: now + mins * 60000 / (FAST ? 30 : 1) };
    if (loaded && k !== was && k !== 'clear') toast(tr('weather.' + k), 'gold');
  }
  $('#weather').className = 'weather ' + S.wx.k;
}
setInterval(weatherTick, 5000);

/* ---------- day / night ---------- */
function setNight(on) { document.body.classList.toggle('night', on); $('#dayb').classList.toggle('on', !on); $('#nightb').classList.toggle('on', on); }
$('#dayb').onclick = () => setNight(false); $('#nightb').onclick = () => setNight(true);

/* ---------- panels ---------- */
function openPanel(id) { if (document.body.classList.contains('visiting')) return; $('#tipsdd').hidden = true; if (HINT_PANELS.includes(id)) maybeHint(id); play('open'); tutFlag[id] = true; if (id === 'market') renderMarket(); if (id === 'build') renderBuild(); if (id === 'storage') renderStorage(); if (id === 'craft') renderCraft(); if (id === 'orders') renderOrders(); if (id === 'gifts') renderGifts(); if (id === 'friends') renderFriends(); if (id === 'ally') renderAlly(); if (id === 'market') stallSync(); if (id === 'quests') renderQuests(); if (id === 'events') renderEvent(); if (id === 'profile') renderProfile(); if (id === 'expeditions') { xSel = xSel || 'moss'; renderExp(); } if (id === 'login') renderLogin(); if (id === 'shop') renderShop(); if (id === 'settings') { syncFxButtons(); syncSndButtons(); $('#clname').textContent = S.cls ? tr('callings.' + S.cls + '.name') : '—'; $('#clchange span').textContent = tr(S.cls ? 'callings.change' : 'callings.choose'); $('#clchange').onclick = () => { closePanels(); openCalling(); }; }
  $$('#p-' + id + ' [data-info]').forEach(b => b.onclick = () => { const g = id === 'prod' ? curProd : id === 'craft' ? stationEl(curSt) : id === 'orders' ? $('.bld[data-b=order_board]') : $('.bld[data-b=trading_stall]'); closePanels(); if (g) openBuilding(g, true); }); if (id === 'research') renderResearch(); $$('.panel').forEach(p => p.classList.remove('on')); $('#p-' + id).classList.add('on'); $('#veil').classList.add('on'); }
/* Shrink long button labels (German/Spanish) until they fit instead of cutting them off. */
function fitLabels() {
  $$('.sq small, .rb small').forEach(e => { e.style.fontSize = ''; let f = parseFloat(getComputedStyle(e).fontSize); while (e.scrollWidth > e.clientWidth + 1 && f > 8) { f -= 0.5; e.style.fontSize = f + 'px'; } });
}
addEventListener('resize', () => requestAnimationFrame(fitLabels));
/* Watch the frame rate for a few seconds after loading; if the device struggles, switch to low-effects mode. */
function checkFps() {
  if (localStorage.getItem('sv_fx') === 'full') return;
  if (localStorage.getItem('sv_fx') === 'low') { document.body.classList.add('lowfx'); return; }
  if (document.body.classList.contains('touch')) { document.body.classList.add('lowfx'); spawnWalkers(); return; }  // phones start in light effects; Settings can switch to full
  let n = 0; const t0 = performance.now();
  const f = () => { n++; if (performance.now() - t0 < 3000) requestAnimationFrame(f); else if (n / 3 < 30) { document.body.classList.add('lowfx'); spawnWalkers(); try { localStorage.setItem('sv_fx', 'low'); } catch (e) {} } };
  requestAnimationFrame(f);
}
function syncSndButtons() { $$('[data-snd]').forEach(b => b.classList.toggle('on', (b.dataset.snd === 'on') === SND.on)); $$('[data-mus]').forEach(b => b.classList.toggle('on', (b.dataset.mus === 'on') === SND.music)); }
$$('[data-snd]').forEach(b => b.onclick = () => { SND.on = b.dataset.snd === 'on'; try { localStorage.setItem('sv_snd', SND.on ? 'on' : 'off'); } catch (e) {} syncSndButtons(); play('click'); });
$$('[data-mus]').forEach(b => b.onclick = () => { SND.music = b.dataset.mus === 'on'; try { localStorage.setItem('sv_mus', SND.music ? 'on' : 'off'); } catch (e) {} syncSndButtons(); if (SND.music) startMusic(); else stopMusic(); });
function syncFxButtons() { $$('[data-fx]').forEach(b => b.classList.toggle('on', (b.dataset.fx === 'low') === document.body.classList.contains('lowfx'))); }
$$('[data-fx]').forEach(b => b.onclick = () => { const low = b.dataset.fx === 'low'; document.body.classList.toggle('lowfx', low); if (loaded) spawnWalkers(); try { localStorage.setItem('sv_fx', low ? 'low' : 'full'); } catch (e) {} syncFxButtons(); });
function closePanels() { $$('.panel').forEach(p => p.classList.remove('on')); $('#veil').classList.remove('on'); selectB(null); }
$('#veil').onclick = closePanels; $$('[data-close]').forEach(b => b.onclick = closePanels);
$$('[data-open]').forEach(b => b.onclick = () => openPanel(b.dataset.open));
$$('[data-soon]').forEach(b => b.onclick = () => toast(tr('ui.coming_soon')));
$$('[data-lang]').forEach(b => b.onclick = () => setLang(b.dataset.lang));

/* ---------- collecting ---------- */
const TARGET = r => r === 'gold' ? '#r-gold' : r === 'supplies' ? '#r-sup' : '#storebtn';
const ICONK = r => ({ gold: 'coin', supplies: 'crate', knowledge: 'book' })[r] || GOOD_ICON[r];
/* Reward coins fly from where the player tapped to the matching counter (visual only; the reward is already granted). */
let LASTPT = [innerWidth / 2, innerHeight / 2];
addEventListener('pointerdown', e => { LASTPT = [e.clientX, e.clientY]; }, { passive: true, capture: true });
function flyReward(res, n = 6) {
  const sel = res === 'gem' ? '#r-gem' : TARGET(res), box = $(sel); if (!box) return;
  const tgt = box.getBoundingClientRect(), [x0, y0] = LASTPT;
  for (let i = 0; i < n; i++) {
    const f = document.createElement('div'); f.className = 'fly'; f.innerHTML = ICON(res === 'gem' ? 'gem' : ICONK(res)); document.body.appendChild(f);
    const sx = x0 - 21 + (Math.random() - .5) * 50, sy = y0 - 21 + (Math.random() - .5) * 30, tx = tgt.left - 4, ty = tgt.top + tgt.height / 2 - 21;
    f.animate([{ transform: `translate(${sx}px,${sy}px) scale(.5)`, opacity: 0 }, { transform: `translate(${sx}px,${sy - 30}px) scale(1)`, opacity: 1, offset: .2 },
      { transform: `translate(${tx}px,${ty}px) scale(.7)`, opacity: 1 }], { duration: 700 + i * 80, easing: 'cubic-bezier(.5,0,.7,1)' }).onfinish = () => {
      f.remove(); if (i === n - 1) { box.classList.remove('bump'); void box.offsetWidth; box.classList.add('bump'); play('coin'); } };
  }
}
function collect(bub, quiet) {
  if (bub.classList.contains('pop')) return false;
  const owner0 = bub.dataset.bid && $(`.obj[data-id="${bub.dataset.bid}"]`);
  if (bub.classList.contains('idle')) { if (owner0 && !quiet) openProd(owner0); return false; }
  /* Clash of Clans style: take only what fits. It goes into storage right away (so "collect all" can never overfill),
     and whatever does not fit stays in the building for later. Nothing is ever lost. */
  const res = bub.dataset.res, amt0 = +bub.dataset.amt, r = bub.getBoundingClientRect();
  const room = res === 'gold' ? capG() - S.gold : res === 'supplies' ? capS() - S.sup : res === 'knowledge' ? kcap() - S.knowledge
    : isPart(res) ? partCap() - (S.parts[res] || 0) : capB() - storeUsed();
  const take = Math.max(0, Math.min(amt0, Math.floor(room))), left = amt0 - take;
  if (take <= 0) { if (!quiet) toast(tr(res === 'knowledge' ? 'knowledge.full' : 'status.full_collect'), 'red'); return 'full'; }
  if (res === 'gold') S.gold += take; else if (res === 'supplies') S.sup += take; else if (res === 'knowledge') S.knowledge += take;
  else if (isPart(res)) S.parts[res] = (S.parts[res] || 0) + take; else S.store[res] = (S.store[res] || 0) + take;
  play(res === 'gold' || res === 'supplies' ? 'coin' : 'goods');
  if (left > 0) { bub.dataset.left = left; bub.dataset.amt = left; } else delete bub.dataset.left;
  if (!left) { bub.classList.add('pop'); setTimeout(() => { if (bub.classList.contains('pop')) bub.classList.add('gone'); }, 380); }
  else { bub.classList.remove('bump'); void bub.getBoundingClientRect(); bub.classList.add('bump'); }
  const fl = document.createElement('div'); fl.className = 'float t'; fl.textContent = '+' + nf(take);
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
        if (left > 0) { if (!quiet) toast(tr('status.part_collect', { n: nf(take), m: nf(left) }), 'red'); }
        else if (res === 'knowledge') toast('+' + take + ' ' + tr('resources.knowledge') + ' → ' + tr('ui.storage'), 'gold');
        else if (res !== 'gold' && res !== 'supplies') toast('+' + take + ' ' + tr('goods.' + res) + ' → ' + tr('ui.storage'), 'gold');
        if (bub.dataset.once && !left) bub.remove();
        const box = $(TARGET(res)); box.classList.remove('bump'); void box.offsetWidth; box.classList.add('bump');
        render();
      }
    };
  }
  render();
  if (left > 0) return 'part';             // the rest waits in the building: it stays ready, no new round starts yet
  gainXP(5);
  S.collected++; dailyBump('collect');

  const owner = bub.dataset.bid && $(`.obj[data-id="${bub.dataset.bid}"]`), fast = (owner && owner.dataset.n === 'windmill' && rDone('r_mill') ? 0.5 : 1) * (rDone('s11_flux') ? 0.8 : 1) * (S.wx && S.wx.k === 'rain' && owner && FARMS.has(owner.dataset.n) ? 0.9 : 1) * (relic('moss') && owner && FARMS.has(owner.dataset.n) ? 0.95 : 1) * (rDone('s20_harmony') ? 0.85 : 1) * allyFast() * (S.cls === 'healer' ? 0.92 : 1) * (S.cls === 'beast' && owner && FARMS.has(owner.dataset.n) ? 0.87 : 1);
  if (owner && chooser(owner)) {      // a production run is done: the building waits for the next run
    S.pj = S.pj || {}; const last = (S.pj[owner.dataset.id] || {}).last; S.pj[owner.dataset.id] = { idle: 1, last }; delete bub.dataset.ready; delete bub.dataset.mult;
    setTimeout(() => { if ((S.pj[owner.dataset.id] || {}).idle) { ensureZZ(bub); bub.classList.remove('pop', 'gone'); bub.classList.add('idle'); syncBubble(owner); } }, 900);
  } else if (!bub.dataset.once) { const hb = owner && S.hb && S.hb[owner.dataset.id] ? 0.9 : 1; if (hb < 1) delete S.hb[owner.dataset.id];   // a friend's help: this refill is 10% quicker
    bub.dataset.ready = Date.now() + ((+bub.dataset.respawn || 20) * 1000 + Math.random() * 8000) * fast * TS.prod * hb; }  // production ready again (checked in tick)
  renderQuests();
}
function fmtT(sec) { sec = Math.max(0, Math.ceil(sec)); const h = Math.floor(sec / 3600), m = Math.floor(sec % 3600 / 60), s = sec % 60;
  return h ? `${h}h ${String(m).padStart(2, '0')}m` : m ? `${m}m ${String(s).padStart(2, '0')}s` : `${s}s`; }
const gemCost = sec => Math.max(1, Math.ceil(6 * Math.pow(Math.max(0, sec) / 3600, 0.85) + 0.5));
const RW_ICON = { gold: 'coin', supplies: 'crate', gem: 'gem', xp: 'star', bolt: 'bolt', hinge: 'hinge', vlock: 'vlock' };
const rwIcon = k => RW_ICON[k] || GOOD_ICON[k] || 'book';
const rwChips = list => `<div class="rws">${list.map(r => `<span class="chipr">${ICON(rwIcon(r.k))}${r.k === 'xp' ? '+' + r.n + ' XP' : '+' + nf(r.n)}</span>`).join('')}</div>`;
function grant(r) {
  if (r.k === 'gold') S.gold = Math.min(capG(), S.gold + r.n); else if (r.k === 'supplies') S.sup = Math.min(capS(), S.sup + r.n);
  else if (r.k === 'gem') S.gem += r.n; else if (r.k === 'xp') gainXP(r.n); else if (r.k === 'knowledge') S.knowledge = Math.min(kcap(), S.knowledge + r.n);
  else if (PARTS[r.k]) addPart(r.k, r.n);
  else S.store[r.k] = (S.store[r.k] || 0) + r.n;
}
/* XP needed for the next level grows with every level: 100 at level 1, ~700 at 10, ~1,900 at 20, ~4,200 at 32, ~9,300 at 50. */
const xpNeed = L => Math.round((100 + 40 * (L - 1) + 3 * (L - 1) * (L - 1)) / 10) * 10;
function gainXP(n) { S.xp += n; let up = false; while (S.xp >= xpNeed(S.lvl)) { S.xp -= xpNeed(S.lvl); S.lvl++; up = true; }
  if (up) { toast(tr('ui.level_up') + ' ⭐ ' + S.lvl, 'gold'); play('levelup'); burst(); pipReact('pip.level', 'happy', 3800, { n: S.lvl }); } }
/* Each level gives +20% production: slightly more every upgrade, never explosive. */
const prodAt = (base, lvl) => Math.max(1, Math.round(base * (1 + 0.2 * (lvl - 1))));
const bubbleOf = g => g.dataset.id && $(`.bubble[data-bid="${g.dataset.id}"]`);
function syncBubble(g) { const b = bubbleOf(g); if (b) b.dataset.amt = Math.round(prodAt(+b.dataset.base, +g.dataset.lvl) * eraIncome(b.dataset.res) * (b.dataset.res === 'gold' && rDone('s2_turf') ? 1.1 : 1) * (b.dataset.res === 'gold' && rDone('s6_tithe') ? 1.15 : 1) * (b.dataset.res === 'supplies' && rDone('s7_dues') ? 1.2 : 1) * (b.dataset.res === 'supplies' && rDone('s13_surge') ? 1.25 : 1) * (b.dataset.res === 'gold' && rDone('s14_tourism') ? 1.25 : 1) * (b.dataset.res === 'starore' && rDone('s3_veins') ? 1.5 : 1) * (b.dataset.res === 'volt_milk' && rDone('s4_herd') ? 1.5 : 1) * (b.dataset.res === 'skytimber' && rDone('s5_saws') ? 1.5 : 1) * (+b.dataset.mult || 1)); if (b && b.dataset.mult) b.dataset.amt = Math.max(1, +b.dataset.amt); if (b && b.dataset.left) b.dataset.amt = Math.min(+b.dataset.amt, +b.dataset.left); }
$$('.bld').forEach(syncBubble);
/* Knowledge bar: 10 base, +1 per Seer's Spire level above 1, +1 per Stargem expansion (max 5). */
const KN = { refill: 30, refillMax: 2, expand: [40, 80, 120, 160, 200] };
/* Game speed. Real players get real-time pacing; add ?fast to the address for the quick demo timings used in testing.
   prod: building refills · craft: workshops · build: construction and upgrades · clear: trees/stones · spawn: new trees · sale: stall buyers */
const FAST = /[?&]fast\b/.test(location.search);
const TS = FAST ? { prod: 1, craft: 1, build: 1, clear: 1, spawn: 1, sale: 1 } : { prod: 15, craft: 60, build: 10, clear: 10, spawn: 5, sale: 6 };
const K_BASE = FAST ? 30 : 1800;   // seconds per Knowledge point at Seer's Spire level 1 (30 min); each Spire level makes it 10% faster
const kInterval = () => K_BASE / (1 + 0.1 * (spireLvl() - 1)) / (rDone('s20_insight') ? 1.25 : 1) / (S.cls === 'seer' ? 1.2 : 1);
/* Knowledge refills by itself over time (like Forge Points), up to your Knowledge storage. Works while you're away too. */
function knowledgeTick(now) {
  const step = kInterval() * 1000;
  if (!S.kNext) S.kNext = now + step;
  let guard = 0;
  while (now >= S.kNext && guard++ < 5000) {
    if (S.knowledge < kcap()) S.knowledge++;
    S.kNext += step;
  }
  if (S.knowledge >= kcap() && S.kNext < now) S.kNext = now + step;
}
/* Runecoin and Starsteel income grow every era, so later costs stay reachable. */
/* Village Charm: decorations add charm; each point adds 0.5% Runecoin from homes, up to +20%. */
var charmCache = 0, CHARM_OF = null;
function charm() { CHARM_OF = CHARM_OF || Object.fromEntries(BUILD.filter(d => d.charm).map(d => [d.key, d.charm])); return $$('.obj').reduce((a, g) => a + (CHARM_OF[g.dataset.n] || 0), 0); }
function charmPct() { return Math.min(20, charmCache * 0.5); }
function eraIncome(res) { return res === 'gold' ? (1 + 0.3 * (S.era - 1)) * (1 + charmPct() / 100) * (relic('whale') ? 1.05 : 1) : res === 'supplies' ? 1 + 0.5 * (S.era - 1) : 1; }
const spireLvl = () => Math.max(...$$('.bld[data-b=scholar_tower]').map(g => +g.dataset.lvl), 1);
/* Knowledge for Stargems: 20 per point (dear on purpose). "Skip" on the Seer's Spire = buy the next point now (its timer starts again). */
const KNOW_GEM = 20;
function buyKnow(n, after) {
  n = Math.min(n, kcap() - S.knowledge); if (n <= 0) { toast(tr('knowledge.full'), 'red'); return; }
  const c = KNOW_GEM * n; if (S.gem < c) { toast(tr('ui.not_enough_gems'), 'red'); return; }
  S.gem -= c; S.knowledge += n; if (n === 1) S.kNext = Date.now() + kInterval() * 1000;
  toast(tr('knowledge.bought', { n }), 'gold'); play('coin'); render(); after && after();
}
function knowBuyHTML() {
  const miss = kcap() - S.knowledge, left = Math.max(0, (S.kNext - Date.now()) / 1000);
  return `<div class="kbuy"><span class="kbt">${ICON('book')}<b>${S.knowledge}/${kcap()}</b><small>${miss > 0 ? tr('knowledge.next_in', { t: fmtT(left) }) : tr('knowledge.full')}</small></span>
    <button class="btn gold mini" data-kb="1" ${miss > 0 ? '' : 'disabled'}><span class="t3">${tr('knowledge.skip')}</span>${ICON('gem')}<span class="t3">${KNOW_GEM}</span></button>
    ${miss > 1 ? `<button class="btn gold mini" data-kb="${miss}"><span class="t3">${tr('knowledge.fill', { n: miss })}</span>${ICON('gem')}<span class="t3">${KNOW_GEM * miss}</span></button>` : ''}</div>`;
}
function bindKnowBuy(root, after) { root.querySelectorAll('[data-kb]').forEach(b => b.onclick = e => { e.stopPropagation(); buyKnow(+b.dataset.kb, after); }); }
const kcap = () => (relic('storm') ? 2 : 0) + 10 + 2 * (spireLvl() - 1) + S.kbuy + (rDone('s2_lens') ? 2 : 0) + [0, 0, 5, 13, 23, 35][Math.min(5, Math.ceil(S.era / 5))] + (rDone('s9_dreams') ? 3 : 0) + (rDone('s14_lens') ? 5 : 0);   // each new Age: +5 Knowledge storage
/* ---------- Production runs (like Forge of Empires) ----------
   Farms, mines and the workshop don't refill on their own any more: tap one and choose how long it works, from
   5 minutes to a day. Longer runs give more goods, but shorter runs give the most per hour if you come back often.
   Homes (Runecoin) and the Seer's Spire (Knowledge) keep running by themselves. */
const PROD_OPTS = [{ s: 300, m: 1 }, { s: 900, m: 2 }, { s: 3600, m: 4 }, { s: 14400, m: 9 }, { s: 28800, m: 13 }, { s: 86400, m: 24 }];   // long runs give less (storage fills slower)
const optLabel = s => s < 3600 ? tr('prod.min', { n: s / 60 }) : s < 86400 ? tr('prod.h', { n: s / 3600 }) : tr('prod.day');
const optSecs = o => PROD_OPTS[o].s / (FAST ? 60 : 1);
const chooser = g => { const b = bubbleOf(g); return !!b && !['gold', 'knowledge', 'happiness'].includes(b.dataset.res); };
const optMult = (b, o) => PROD_OPTS[o].m * 20 / (+b.dataset.respawn || 20);       // slow producers (dragon nests…) make fewer per run
let curProd = null;
const ZZ = '<g class="b-zz"><path d="M0,10 L-7,-2 H7 Z" fill="#FFF" stroke="#1E1A26" stroke-width="3" stroke-linejoin="round"/><circle cy="-24" r="25" fill="#E3F2FF" stroke="#1E1A26" stroke-width="3.4"/><circle cy="-24" r="16" fill="#fff" stroke="#2F63D6" stroke-width="3"/><path d="M0,-24 v-10 M0,-24 l7,5" stroke="#2F63D6" stroke-width="3" stroke-linecap="round"/><text x="12" y="-38" font-family="Lilita One,sans-serif" font-size="15" fill="#2F63D6" stroke="#fff" stroke-width="3.5" paint-order="stroke">Zz</text></g>';
const ensureZZ = b => { const i = b.querySelector('.b-in'); if (i && !i.querySelector('.b-zz')) i.insertAdjacentHTML('beforeend', ZZ); };
function syncProd(g) {        // show a producer's state from the save: idle (asks for a run), working, or ready
  const b = bubbleOf(g); if (!b) return; S.pj = S.pj || {};
  const j = S.pj[g.dataset.id];
  b.classList.remove('idle');
  if (!j) return;
  if (j.idle) { ensureZZ(b); b.classList.remove('pop', 'gone'); delete b.dataset.ready; b.classList.add('idle'); return; }
  b.dataset.mult = optMult(b, j.o); syncBubble(g);
  if (j.end > Date.now()) { b.classList.add('pop', 'gone'); b.dataset.ready = j.end; }
}
function startRun(g, o) {
  const b = bubbleOf(g); if (!b) return;
  if (ups.has(g)) { toast(tr('build.busy'), 'red'); return; }
  S.hb = S.hb || {}; const boost = S.hb[g.dataset.id] ? 0.9 : 1; delete S.hb[g.dataset.id];
  const end = Date.now() + optSecs(o) * 1000 * boost;
  S.pj[g.dataset.id] = { o, end }; b.classList.remove('idle'); b.dataset.mult = optMult(b, o); syncBubble(g);
  b.classList.add('pop', 'gone'); b.dataset.ready = end;
  play('build'); toast(tr('prod.started', { n: nf(+b.dataset.amt), item: nameRes(b.dataset.res), t: fmtT(optSecs(o)) }), 'gold');
  closePanels(); scheduleSave(); prodTick();
}
const nameRes = r => r === 'supplies' ? tr('resources.supplies') : tr('goods.' + r);
const iconRes = r => r === 'supplies' ? 'crate' : GOOD_ICON[r];
function openProd(g) {
  curProd = g; selectB(g);
  const b = bubbleOf(g), last = (S.pj[g.dataset.id] || {}).last;
  $('#prod-title').textContent = tr('buildings.' + keyOf(g) + '.name');
  const per = o => { const save = b.dataset.mult; b.dataset.mult = optMult(b, o); syncBubble(g); const n = +b.dataset.amt; b.dataset.mult = save || 1; syncBubble(g); return n; };
  const opts = PROD_OPTS.map((O, o) => ({ o, n: per(o), s: optSecs(o) }));
  const best = Math.max(...opts.map(x => x.n / x.s));
  $('#prodbox').innerHTML = `<p class="prodnote">${tr('prod.note')}</p><div class="prodgrid">${opts.map(x => `<button class="popt ${x.o === last ? 'last' : ''}" data-po="${x.o}">
      <b class="t3">${optLabel(PROD_OPTS[x.o].s)}</b>${ICON(iconRes(b.dataset.res))}<span class="pn t3">×${nf(x.n)}</span>
      <small>${tr('prod.per_h', { n: nf(Math.round(x.n / PROD_OPTS[x.o].s * 3600 * 10) / 10) })}</small>
      ${x.n / x.s >= best * 0.999 ? `<i class="ptag">${tr('prod.best')}</i>` : x.o === 5 ? `<i class="ptag away">${tr('prod.away')}</i>` : ''}</button>`).join('')}</div>`;
  $$('#prodbox [data-po]').forEach(x => x.onclick = () => { S.pj[g.dataset.id] = { ...(S.pj[g.dataset.id] || {}), last: +x.dataset.po }; startRun(g, +x.dataset.po); S.pj[g.dataset.id].last = +x.dataset.po; });
  openPanel('prod');
}
function prodTick() {      // timer chips over working producers; a finished run waits as a bubble
  if (!loaded && !document.body.classList.contains('visiting')) return;
  S.pj = S.pj || {}; const now = Date.now();
  for (const [id, j] of Object.entries(S.pj)) {
    const g = $(`.obj[data-id="${id}"]`); let chip = $(`#pchip-${CSS.escape(id)}`);
    if (!g) { delete S.pj[id]; if (chip) chip.remove(); continue; }
    if (j.idle || !j.end || j.end <= now) { if (chip) chip.remove(); if (j.end && j.end <= now && !j.done) { j.done = 1; } continue; }
    const tot = optSecs(j.o), t = (j.end - now) / 1000;
    if (!chip) { chip = document.createElementNS(NS, 'g'); chip.id = 'pchip-' + id; chip.setAttribute('class', 'chip pchip');
      chip.innerHTML = `<rect x="-44" y="-16" width="88" height="30" rx="11" fill="#1E1A26" stroke="#6FD3FF" stroke-width="2.6"/><rect x="-36" y="5" width="72" height="4" rx="2" fill="#2A3A5A"/><rect class="pb" x="-36" y="5" width="0" height="4" rx="2" fill="#6FD3FF"/><text y="0" text-anchor="middle" font-family="Lilita One,sans-serif" font-size="14" fill="#fff"></text>`;
      $('#chips').appendChild(chip); }
    chip.setAttribute('transform', chipAt(g, 2));
    chip.querySelector('text').textContent = fmtT(t); chip.querySelector('.pb').setAttribute('width', Math.max(0, (tot - t) / tot) * 72);
  }
}
setInterval(prodTick, 1000);
const bindBubble = b => b.addEventListener('click', e => { if (!dragged && !place && !expanding) { e.stopPropagation(); collect(b); } });
$$('.bubble').forEach(bindBubble);

/* ---------- buildings ---------- */
let cur = null;
function selectB(g) { $$('.bld.sel').forEach(x => x.classList.remove('sel')); if (g) g.classList.add('sel'); cur = g; }
function openBuilding(g, direct = false) {
  selectB(g);
  if (!direct) {
    const stn = STATIONS.find(x => ST_BLD[x] === g.dataset.b); if (stn) { openCraft(stn); return; }
    if (g.dataset.b === 'order_board') { openPanel('orders'); return; }
    if (g.dataset.b === 'trading_stall') { openPanel('market'); return; }
    if (chooser(g) && (S.pj || {})[g.dataset.id] && S.pj[g.dataset.id].idle && !ups.has(g)) { openProd(g); return; }
  }
  const key = g.dataset.b, d = BUILDINGS[key], lvl = +g.dataset.lvl;
  $('#b-move').hidden = key === 'town_hall';     // the Great Hall is the heart of the island and stays put
  $('#b-title').textContent = tr('ui.info'); $('#b-name').textContent = tr('buildings.' + key + '.name');
  $('#b-desc').textContent = tr('buildings.' + key + '.desc');
  const nStars = key === 'town_hall' ? GH_PER_ERA : 5, lit = key === 'town_hall' ? ghStep() : lvl - (S.era - 1) * 5;
  $('#b-stars').innerHTML = Array.from({ length: nStars }, (_, i) => `<svg viewBox="0 0 64 64" class="${i < lit ? '' : 'off'}"><use href="#i-star"/></svg>`).join('');
  const p = $('#b-prod');
  if (key === 'town_hall') d.note = null;
  const bb0 = bubbleOf(g), base = bb0 ? +bb0.dataset.base : d.amt, amt = prodAt(base, lvl), nextAmt = prodAt(base, lvl + 1);
  if (d.res === 'happiness') p.innerHTML = '🙂 ' + tr('ui.happiness_plus', { amount: nf(amt) });
  else if (d.res && chooser(g)) { const j = (S.pj || {})[g.dataset.id]; p.innerHTML = ICON(ICONK(d.res)) + (j && j.end > Date.now() ? tr('prod.running', { n: nf(bb0 ? +bb0.dataset.amt : amt), t: fmtT((j.end - Date.now()) / 1000) }) : tr('prod.info')); }
  else if (d.res) p.innerHTML = ICON(ICONK(d.res)) + tr('ui.every', { amount: nf(bb0 ? +bb0.dataset.amt : amt), time: fmtT((bb0 ? +bb0.dataset.respawn || 20 : 20) * TS.prod) }) + (d.note ? ` · ${tr(d.note)}` : '');
  else if (key === 'town_hall') p.innerHTML = ICON('star') + tr('era.label', { n: S.era, name: tr('eras.' + S.era) }) + ` · ${tr('era.gh_step', { a: ghStep(), b: GH_PER_ERA })}`;
  else if (STATIONS.some(x => ST_BLD[x] === key)) p.innerHTML = ICON('hammer') + tr('ui.station_speed', { n: Math.round((1 - stationLvlMul(lvl)) * 100), m: Math.round((1 - stationLvlMul(lvl + 1)) * 100) });
  else p.innerHTML = ICON('barn') + tr(d.note || 'ui.info');
  if (key === 'storehouse') p.innerHTML = ICON('vlock') + tr('vault.bld_info', { n: nf(partCap(lvl)), m: nf(partCap(lvl + 1)) });
  for (const [k, bk] of Object.entries(STORE_BLD)) if (key === bk) {      // limit now → after the next upgrade
    const cap = k === 'gold' ? capG() : capS(), next = Math.round(cap / storeBoost(k, lvl) * storeBoost(k, lvl + 1) / 100) * 100;
    p.innerHTML = ICON(k === 'gold' ? 'coin' : 'crate') + tr('hoard.bld_info', { res: tr('resources.' + k), n: nf(cap), m: nf(next), pct: STORE_PCT * lvl });
  }
  if (key === 'trading_stall') p.innerHTML = ICON('coin') + tr('market.stall_lvl', { slots: stallLvlSlots(lvl), pct: Math.round((1 - stallWait(lvl)) * 100), nslots: stallLvlSlots(lvl + 1), npct: Math.round((1 - stallWait(lvl + 1)) * 100) });
  const ex = $('#b-extra'); ex.innerHTML = '';
  if (key === 'scholar_tower') { ex.innerHTML = knowBuyHTML(); bindKnowBuy(ex, () => openBuilding(g, true)); }
  if (bb0 && bb0.classList.contains('pop') && +bb0.dataset.ready > Date.now()) { const left = (+bb0.dataset.ready - Date.now()) / 1000;
    ex.insertAdjacentHTML('beforeend', `<div class="rush"><span>⏱ ${tr('ui.ready_in', { t: fmtT(left) })}</span><button class="btn gold mini" id="b-rush"><span class="t3">${tr('ui.ready_now')}</span>${ICON('gem')}<span class="t3">${gemCost(left)}</span></button></div>`);
    $('#b-rush').onclick = () => { const c = gemCost((+bb0.dataset.ready - Date.now()) / 1000); if (S.gem < c) { toast(tr('ui.not_enough_gems'), 'red'); return; } S.gem -= c; bb0.dataset.ready = Date.now(); play('coin'); render(); setTimeout(() => openBuilding(g, true), 1100); }; }
  const up = $('#b-up'), info = $('#b-upinfo'), u = ups.get(g);
  if (u) {
    const left = (u.end - Date.now()) / 1000, gems = gemCost(left);
    info.innerHTML = `<span>${ICON('hammer')}${tr('ui.upgrading_to', { n: u.to })}</span><span>⏱ <b id="uleft">${fmtT(left)}</b></span><div class="qbar"><i id="ubar" style="width:${(1 - left / u.total) * 100}%"></i></div>`;
    up.className = 'btn gold'; up.disabled = false;
    up.innerHTML = `<span class="t3">${tr('ui.finish_now')}</span>${ICON('gem')}<span class="t3">${gems}</span>`;
    up.onclick = () => { const c = gemCost((u.end - Date.now()) / 1000); if (S.gem < c) { toast(tr('ui.not_enough_gems'), 'red'); return; } S.gem -= c; u.end = Date.now(); tick(); closePanels(); };
  } else if (key === 'town_hall' && lvl >= ghEraMax()) {
    const nextEra = S.era + 1, a = mainDone(), b = mainCount(), done = b > 0 && a >= b;
    info.innerHTML = `<span>✔ ${tr('era.gh_max', { n: S.era })}</span><span>${done ? '✔' : '✖'} ${tr('era.research', { a, b })}</span>
      <div class="qbar"><i style="width:${b ? a / b * 100 : 0}%"></i></div>`;
    up.className = 'btn gold'; up.disabled = false;
    up.innerHTML = `<span class="t3">${tr('era.enter', { name: tr('eras.' + nextEra) })}</span>`;
    up.onclick = () => { if (!done) { toast(tr('era.need_research'), 'red'); return; } enterEra(); };
  } else if (key !== 'town_hall' && lvl >= bldCap() && lvl < bldMax()) {
    const need = Math.min(ghEraMax(), (S.era - 1) * GH_PER_ERA + ghStep() + 1);
    info.innerHTML = `<span>🔒 ${tr('era.needs_gh', { n: need })}</span>`;
    up.className = 'btn'; up.disabled = true;
    up.innerHTML = `${ICON('lock')}<span class="t3">${tr('ui.upgrade')}</span>`;
  } else if (key !== 'town_hall' && lvl >= bldMax()) {
    info.innerHTML = `<span>${ICON('star')}${tr('era.max_this_era')}</span>`;
    up.className = 'btn'; up.disabled = true; up.innerHTML = `<span class="t3">${tr('ui.max_level')}</span>`;
  } else {
    const c = upCost(d, lvl, key);
    info.innerHTML = `<span>${ICON('star')}${tr('ui.next_level', { a: lvl, b: lvl + 1 })}</span><span>⏱ ${fmtT(c.t)}</span>` + (d.res ? `<span>📈 ${d.res === 'happiness' ? '🙂' : ICON(ICONK(d.res))} ${nf(amt)} → <b style="font-weight:400;color:#23A05A">${nf(nextAmt)}</b></span>` : '');
    if (STATIONS.some(x => ST_BLD[x] === key)) info.innerHTML += `<span>⚡ ${tr('preview.speed', { a: Math.round((1 - stationLvlMul(lvl)) * 100), b: Math.round((1 - stationLvlMul(lvl + 1)) * 100) })}</span>`;
    if (key === 'town_hall') info.innerHTML += `<span>📦 ${tr('preview.gh')}</span>`;
    up.className = 'btn'; up.disabled = false;
    up.innerHTML = `${ICON('coin')}<span class="t3">${nf(c.gold)}</span>` + (c.sup ? `${ICON('crate')}<span class="t3">${nf(c.sup)}</span>` : '') + `<span class="t3">${tr('ui.upgrade')}</span>`;
    up.onclick = () => upgrade(g, c);
  }
  const th = $('#b-thumb'); th.innerHTML = '';
  const bb = g.getBBox(), pad = 12, sv = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  sv.setAttribute('viewBox', `${bb.x - pad} ${bb.y - pad} ${bb.width + pad * 2} ${bb.height + pad * 2}`);
  const cl = g.cloneNode(true); cl.classList.remove('sel'); cl.removeAttribute('class'); cl.removeAttribute('transform'); /* bbox is in the art's own coordinates */ cl.style.opacity = ''; sv.appendChild(cl); th.appendChild(sv);
  openPanel('building'); maybeHint(bldHintKey(key));
}
/* Clash-of-Clans-style progression: every level costs more and takes longer (demo times are shortened). */
const UP_TIME = [0, 15, 60, 300, 1200];          // seconds for level 1→2, 2→3, 3→4, 4→5 in this demo; +60% per level after that
const upTime = lvl => lvl < UP_TIME.length ? UP_TIME[lvl] : Math.round(1200 * Math.pow(1.08, lvl - 4));   // gentler growth after level 5
function upCost(d, lvl, key) {
  const k = key === 'town_hall' ? 3 : 1;
  // steep for the first 5 levels, then in step with income (+25% per level, +30% per era of that level)
  const gold = Math.round(d.cost * Math.pow(1.8, Math.min(lvl, 5) - 1) * (1 + 0.25 * Math.max(0, lvl - 5)) * (1 + 0.3 * (Math.ceil(lvl / 5) - 1)) / 10) * 10;
  const fm = S.cls === 'forge' ? 0.9 : 1;
  return { gold: Math.round(gold * fm / 10) * 10, sup: lvl >= 2 ? Math.round(gold * fm * 0.25 / 10) * 10 : 0, t: Math.min(upTime(lvl) * k * TS.build * (rDone('s17_masons') ? 0.85 : 1) * fm, FAST ? Infinity : 86400 * (key === 'town_hall' ? 2 : 1)) };   // real upgrades max 24 h (Great Hall 48 h)
}
const busyBuilders = () => ups.size;
/* Great Hall drives progression: 3 levels per era. Other buildings are capped by the Great Hall level,
   and the next era opens only when the Great Hall is maxed for this era AND the era research is done. */
const GH_PER_ERA = 3;
const ghEl = () => $('.bld[data-b=town_hall]');
const ghLvl = () => +ghEl().dataset.lvl;
const ghEraMax = () => S.era * GH_PER_ERA;
const ghStep = () => ghLvl() - (S.era - 1) * GH_PER_ERA;          // 1..3 inside the era
const bldMax = () => 5 * S.era;                                    // other buildings: 5 more levels every era
const bldCap = () => (S.era - 1) * 5 + [2, 4, 5][Math.max(1, Math.min(3, ghStep())) - 1];
function upgrade(g, c) {
  play('build'); tutFlag.upgrade = true;
  if (busyBuilders() >= S.builders) { toast(tr('ui.no_builder'), 'red'); return; }
  if (S.gold < c.gold) { toast(tr('ui.not_enough_gold'), 'red'); return; }
  if (S.sup < c.sup) { toast(tr('ui.not_enough_supplies'), 'red'); return; }
  S.gold -= c.gold; S.sup -= c.sup; closePanels(); toast(tr('ui.upgrade_started') + ' ⏱ ' + fmtT(c.t), 'gold');
  startTimer(g, c.t, +g.dataset.lvl + 1, false);
}
/* A building's box where it actually stands (its art may be drawn elsewhere and moved into place). */
/* Where a timer chip sits: the top-centre of the building, measured once and remembered until the building moves,
   levels up or changes Age (windmill blades, smoke, walkers and builder dust would otherwise make the chip jump). */
const CHIP_S = 0.7;
function chipXY(g) {
  const k = (g.getAttribute('transform') || '') + '|' + (g.dataset.age || '') + '|' + (g.dataset.lvl || '');
  if (!g._chip || g._chipK !== k) { const b = wbox(g); g._chip = [b.x + b.width / 2, b.y]; g._chipK = k; }
  return g._chip;
}
const chipAt = (g, dy) => { const [x, y] = chipXY(g); return `translate(${x},${y + dy}) scale(${CHIP_S})`; };
function wbox(g) { const bb = g.getBBox(), m = g.transform.baseVal.consolidate(), e = m ? m.matrix.e : 0, f = m ? m.matrix.f : 0; return { x: bb.x + e, y: bb.y + f, width: bb.width, height: bb.height }; }
function startTimer(g, secs, to, build, end) {
  const bb = wbox(g), NS = 'http://www.w3.org/2000/svg';
  const chip = document.createElementNS(NS, 'g'); chip.setAttribute('class', 'chip');
  chip.setAttribute('transform', chipAt(g, -10));
  chip.innerHTML = `<rect x="-56" y="-20" width="112" height="38" rx="12" fill="#1E1A26" stroke="#F6C64A" stroke-width="3"/><use href="#i-hammer" x="-52" y="-17" width="26" height="26"/><rect x="-26" y="7" width="74" height="5" rx="2" fill="#5A3A22"/><rect class="pb" x="-26" y="7" width="0" height="5" rx="2" fill="#8BE04E"/><text x="11" y="2" text-anchor="middle" font-size="17" fill="#fff" font-family="Lilita One"></text>`;
  $('#chips').appendChild(chip); scaffold(g, build === 'clear' ? 'clear' : build ? 'build' : 'up');
  ups.set(g, { end: end || Date.now() + secs * 1000, total: secs, to, chip, build });
  render(); tick();
}
function tick() {
  const now = Date.now();
  knowledgeTick(now);
  if ($('#p-research').classList.contains('on')) $('#r-kn').innerHTML = kText();
  $$('.bubble.pop[data-ready]').forEach(b => { if (+b.dataset.ready <= now) { b.classList.remove('pop', 'gone'); delete b.dataset.ready; } });
  $$('.bubble.pop:not(.gone)').forEach(b => { if (!b.dataset.t0) b.dataset.t0 = now; else if (now - b.dataset.t0 > 600) { b.classList.add('gone'); delete b.dataset.t0; } });
  for (const [g, u] of ups) {
    const left = (u.end - Date.now()) / 1000;
    if (left <= 0 && u.build === 'clear') { u.chip.remove(); ups.delete(g); unscaffold(g); finishClear(g); scheduleTrails(); continue; }
    if (left <= 0) {
      u.chip.remove(); ups.delete(g); unscaffold(g); g.dataset.lvl = u.to; syncBubble(g); decorate(g); celebrate(g);
      if (u.build) { const b = bubbleOf(g); if (b) b.style.display = ''; toast(tr('build.built', { name: tr('buildings.' + keyOf(g) + '.name') }), 'gold'); gainXP(10); render(); }
      else { toast(tr('ui.level_up') + ' ★' + u.to, 'gold'); S.upgraded++; dailyBump('upgrade'); gainXP(10 + u.to * 5); render(); renderQuests(); }
      if (cur === g && $('#p-building').classList.contains('on')) openBuilding(g);
      continue;
    }
    u.chip.setAttribute('transform', chipAt(g, -10));   // follows the building if it moves
    u.chip.querySelector('text').textContent = fmtT(left);
    u.chip.querySelector('.pb').setAttribute('width', (1 - left / u.total) * 74);
    if (cur === g && $('#p-building').classList.contains('on')) {
      const l = $('#uleft'), b = $('#ubar'); if (l) l.textContent = fmtT(left); if (b) b.style.width = (1 - left / u.total) * 100 + '%';
      const gb = $('#b-up span:last-child'); if (gb) gb.textContent = gemCost(left);
    }
  }
}
setInterval(tick, 1000);
/* The Builders pill opens a list: what each builder is working on, how long is left, a button to go there and one to finish
   with Stargems; free builders get a button that opens the Build menu. */
function renderBuildersPanel() {
  const rows = [...ups].map(([g, u]) => {
    const left = Math.max(0, (u.end - Date.now()) / 1000), k = keyOf(g), pct = Math.min(100, (1 - left / u.total) * 100);
    const what = u.build === 'clear' ? tr('ui.bp_clearing') : u.build ? tr('ui.bp_building') : tr('ui.bp_upgrading', { n: u.to });
    const name = tr('buildings.' + k + '.name');
    return `<div class="bprow"><span class="bpi">${ICON('hammer')}</span><div class="bpt"><b>${name}</b><small>${what}</small>
      <div class="qbar"><i style="width:${pct}%"></i></div></div><span class="bpl">⏱ ${fmtT(left)}</span>
      <button class="btn blue mini" data-bshow><span class="t3">${tr('ui.bp_show')}</span></button><button class="btn gold mini" data-bfin>${ICON('gem')}<span class="t3">${gemCost(left)}</span></button></div>`; });
  const free = S.builders - ups.size;
  for (let i = 0; i < free; i++) rows.push(`<div class="bprow free"><span class="bpi">${ICON('hammer')}</span><div class="bpt"><b>${tr('ui.bp_free')}</b><small>${tr('ui.bp_free_sub')}</small></div>
    <button class="btn mini" data-bbuild><span class="t3">${tr('ui.build')}</span></button></div>`);
  $('#bpbox').innerHTML = rows.join('') + `<p class="fr-note">${tr('ui.bp_more')}</p>`;
  const list = [...ups];
  $$('#bpbox [data-bshow]').forEach((b, i) => b.onclick = () => { closePanels(); focusOn(list[i][0]); });
  $$('#bpbox [data-bfin]').forEach((b, i) => b.onclick = () => { const u = list[i][1], c = gemCost((u.end - Date.now()) / 1000); if (S.gem < c) { toast(tr('ui.not_enough_gems'), 'red'); return; } S.gem -= c; u.end = Date.now(); tick(); render(); renderBuildersPanel(); });
  $$('#bpbox [data-bbuild]').forEach(b => b.onclick = () => { closePanels(); openPanel('build'); });
}
$('#builders').onclick = () => { play('click'); openPanel('builders'); renderBuildersPanel(); };
setInterval(() => { if ($('#p-builders.on')) renderBuildersPanel(); }, 1000);
$$('.bld').forEach(g => g.addEventListener('click', e => { if (!dragged && !place && !expanding) { e.stopPropagation(); openBuilding(g); $('#pipbox').classList.add('hide'); } }));

/* ---------- research (Forge-of-Empires-style tree) ----------
   Put Knowledge into a topic bit by bit; when it is full, pay Runecoin + Starsteel to finish it.
   Every topic unlocks something real. Main topics are needed for the next era, side topics are optional bonuses. */
const RESEARCH = {
  1: [
    { id: 'r_mill', x: 0, y: 1.5, kp: 3, gold: 300, sup: 0, deps: [], icon: 'sack', go: 'none' },
    { id: 'r_bees', x: 1, y: 0, kp: 4, gold: 500, sup: 50, deps: ['r_mill'], icon: 'honey', go: 'build' },
    { id: 's_axes', x: 1, y: 1.5, kp: 3, gold: 400, sup: 0, deps: ['r_mill'], icon: 'hammer', side: 1, go: 'none' },
    { id: 'r_sheep', x: 1, y: 3, kp: 4, gold: 600, sup: 60, deps: ['r_mill'], icon: 'wool', go: 'build' },
    { id: 'r_honeybake', x: 2, y: 0, kp: 5, gold: 800, sup: 100, deps: ['r_bees'], icon: 'cake', go: 'bakery' },
    { id: 's_criers', x: 2, y: 1.5, kp: 4, gold: 700, sup: 80, deps: ['r_bees'], icon: 'market', side: 1, go: 'market' },
    { id: 'r_spin', x: 2, y: 3, kp: 5, gold: 900, sup: 120, deps: ['r_sheep'], icon: 'yarn', go: 'build' },
    { id: 'r_oven', x: 3, y: 0.5, kp: 6, gold: 1200, sup: 150, deps: ['r_honeybake'], icon: 'bread', go: 'bakery' },
    { id: 'r_feast', x: 4, y: 1.5, kp: 7, gold: 1600, sup: 220, deps: ['r_oven', 'r_spin'], icon: 'feast', go: 'bakery' },
    { id: 'r_stars', x: 5, y: 1.5, kp: 8, gold: 2000, sup: 300, deps: ['r_feast'], icon: 'star', go: 'gh' },
  ],
  2: [
    { id: 'e2_glowcap', x: 0, y: 1.5, kp: 8, gold: 2500, sup: 300, deps: [], icon: 'shroom', go: 'build' },
    { id: 'e2_stew', x: 1, y: 0, kp: 9, gold: 2800, sup: 350, deps: ['e2_glowcap'], icon: 'stew', go: 'bakery' },
    { id: 's2_lens', x: 1, y: 1.5, kp: 8, gold: 2600, sup: 300, deps: ['e2_glowcap'], icon: 'book', side: 1, go: 'none' },
    { id: 'e2_weave', x: 1, y: 3, kp: 10, gold: 3200, sup: 420, deps: ['e2_glowcap'], icon: 'cloth', go: 'build' },
    { id: 'e2_brew', x: 2, y: 0, kp: 10, gold: 3400, sup: 450, deps: ['e2_stew'], icon: 'brew', go: 'build' },
    { id: 's2_turf', x: 2, y: 1.5, kp: 9, gold: 3000, sup: 380, deps: ['e2_stew'], icon: 'coin', side: 1, go: 'none' },
    { id: 'e2_cloak', x: 2, y: 3, kp: 11, gold: 3800, sup: 500, deps: ['e2_weave'], icon: 'cloak', go: 'weaver' },
    { id: 'e2_coils', x: 3, y: 0.5, kp: 12, gold: 4200, sup: 560, deps: ['e2_brew'], icon: 'brew', go: 'still' },
    { id: 'e2_festival', x: 4, y: 1.5, kp: 13, gold: 5000, sup: 700, deps: ['e2_coils', 'e2_cloak'], icon: 'chest', go: 'still' },
    { id: 'e2_compass', x: 5, y: 1.5, kp: 14, gold: 6000, sup: 800, deps: ['e2_festival'], icon: 'star', go: 'gh' },
  ],
  3: [
    { id: 'e3_drill', x: 0, y: 1.5, kp: 15, gold: 7000, sup: 900, deps: [], icon: 'ore', go: 'build' },
    { id: 'e3_smelt', x: 1, y: 0, kp: 16, gold: 7600, sup: 980, deps: ['e3_drill'], icon: 'ingot', go: 'build' },
    { id: 's3_veins', x: 1, y: 1.5, kp: 14, gold: 7000, sup: 900, deps: ['e3_drill'], icon: 'ore', side: 1, go: 'none' },
    { id: 'e3_pie', x: 1, y: 3, kp: 16, gold: 7600, sup: 980, deps: ['e3_drill'], icon: 'mpie', go: 'bakery' },
    { id: 'e3_smith', x: 2, y: 0, kp: 18, gold: 8800, sup: 1150, deps: ['e3_smelt'], icon: 'rtools', go: 'build' },
    { id: 's3_haggle', x: 2, y: 1.5, kp: 15, gold: 8000, sup: 1000, deps: ['e3_smelt'], icon: 'board', side: 1, go: 'none' },
    { id: 'e3_lantern', x: 2, y: 3, kp: 18, gold: 8800, sup: 1150, deps: ['e3_pie', 'e3_smelt'], icon: 'lantern', go: 'smelter' },
    { id: 'e3_anvil', x: 3, y: 0.5, kp: 20, gold: 10000, sup: 1300, deps: ['e3_smith'], icon: 'hammer', go: 'smith' },
    { id: 'e3_blade', x: 4, y: 1.5, kp: 22, gold: 12000, sup: 1600, deps: ['e3_anvil', 'e3_lantern'], icon: 'blade', go: 'smith' },
    { id: 'e3_gate', x: 5, y: 1.5, kp: 24, gold: 14000, sup: 1900, deps: ['e3_blade'], icon: 'star', go: 'gh' },
  ],
  4: [
    { id: 'e4_pasture', x: 0, y: 1.5, kp: 25, gold: 16000, sup: 2000, deps: [], icon: 'milk', go: 'build' },
    { id: 'e4_cream', x: 1, y: 0, kp: 26, gold: 17000, sup: 2150, deps: ['e4_pasture'], icon: 'butter', go: 'build' },
    { id: 's4_herd', x: 1, y: 1.5, kp: 24, gold: 16000, sup: 2000, deps: ['e4_pasture'], icon: 'milk', side: 1, go: 'none' },
    { id: 'e4_cake', x: 1, y: 3, kp: 26, gold: 17000, sup: 2150, deps: ['e4_pasture'], icon: 'ccake', go: 'bakery' },
    { id: 'e4_smoke', x: 2, y: 0, kp: 28, gold: 19000, sup: 2400, deps: ['e4_cream'], icon: 'jar', go: 'build' },
    { id: 's4_fair', x: 2, y: 1.5, kp: 25, gold: 18000, sup: 2200, deps: ['e4_cream'], icon: 'market', side: 1, go: 'market' },
    { id: 'e4_delicacy', x: 2, y: 3, kp: 28, gold: 19000, sup: 2400, deps: ['e4_cake', 'e4_cream'], icon: 'scheese', go: 'smoke' },
    { id: 'e4_cellar', x: 3, y: 0.5, kp: 30, gold: 21000, sup: 2700, deps: ['e4_smoke'], icon: 'cheese', go: 'dairy' },
    { id: 'e4_hamper', x: 4, y: 1.5, kp: 32, gold: 24000, sup: 3000, deps: ['e4_cellar', 'e4_delicacy'], icon: 'hamper', go: 'smoke' },
    { id: 'e4_oath', x: 5, y: 1.5, kp: 34, gold: 28000, sup: 3400, deps: ['e4_hamper'], icon: 'star', go: 'gh' },
  ],
  5: [
    { id: 'e5_lumber', x: 0, y: 1.5, kp: 36, gold: 32000, sup: 3800, deps: [], icon: 'timber', go: 'build' },
    { id: 'e5_wright', x: 1, y: 0, kp: 38, gold: 34000, sup: 4100, deps: ['e5_lumber'], icon: 'planks', go: 'build' },
    { id: 's5_saws', x: 1, y: 1.5, kp: 34, gold: 32000, sup: 3800, deps: ['e5_lumber'], icon: 'timber', side: 1, go: 'none' },
    { id: 'e5_bread', x: 1, y: 3, kp: 38, gold: 34000, sup: 4100, deps: ['e5_lumber'], icon: 'sbread', go: 'bakery' },
    { id: 'e5_shields', x: 2, y: 0, kp: 40, gold: 37000, sup: 4500, deps: ['e5_wright'], icon: 'rshield', go: 'shield' },
    { id: 's5_feasts', x: 2, y: 1.5, kp: 36, gold: 35000, sup: 4200, deps: ['e5_wright'], icon: 'feast', side: 1, go: 'none' },
    { id: 'e5_dock', x: 2, y: 3, kp: 40, gold: 37000, sup: 4500, deps: ['e5_bread', 'e5_wright'], icon: 'rigging', go: 'build' },
    { id: 'e5_keel', x: 3, y: 0.5, kp: 42, gold: 40000, sup: 4900, deps: ['e5_shields'], icon: 'ship', go: 'dock' },
    { id: 'e5_cargo', x: 4, y: 1.5, kp: 45, gold: 45000, sup: 5400, deps: ['e5_keel', 'e5_dock'], icon: 'cargo', go: 'dock' },
    { id: 'e5_crown', x: 5, y: 1.5, kp: 48, gold: 50000, sup: 6000, deps: ['e5_cargo'], icon: 'star', go: 'gh' },
  ],
  6: [
    { id: 'e6_mine', x: 0, y: 1.5, kp: 50, gold: 55000, sup: 6000, deps: [], icon: 'shard', go: 'build' },
    { id: 'e6_jewel', x: 1, y: 0, kp: 52, gold: 62000, sup: 6800, deps: ['e6_mine'], icon: 'ring', go: 'build' },
    { id: 's6_tithe', x: 1, y: 1.5, kp: 50, gold: 58000, sup: 6200, deps: ['e6_mine'], icon: 'coin', side: 1, go: 'none' },
    { id: 'e6_mead', x: 1, y: 3, kp: 52, gold: 62000, sup: 6800, deps: ['e6_mine'], icon: 'mead', go: 'build' },
    { id: 'e6_circlet', x: 2, y: 0, kp: 56, gold: 72000, sup: 7800, deps: ['e6_jewel'], icon: 'circlet', go: 'jewel' },
    { id: 's6_luck', x: 2, y: 1.5, kp: 54, gold: 68000, sup: 7400, deps: ['e6_jewel'], icon: 'gift', side: 1, go: 'none' },
    { id: 'e6_royalmead', x: 2, y: 3, kp: 56, gold: 72000, sup: 7800, deps: ['e6_mead'], icon: 'rmead', go: 'mead' },
    { id: 'e6_cutters', x: 3, y: 0.5, kp: 60, gold: 85000, sup: 9000, deps: ['e6_circlet'], icon: 'hammer', go: 'jewel' },
    { id: 'e6_regalia', x: 4, y: 1.5, kp: 62, gold: 95000, sup: 10500, deps: ['e6_cutters', 'e6_royalmead'], icon: 'regalia', go: 'jewel' },
    { id: 'e6_charter', x: 5, y: 1.5, kp: 64, gold: 110000, sup: 12000, deps: ['e6_regalia'], icon: 'star', go: 'gh' },
  ],
  7: [
    { id: 'e7_pit', x: 0, y: 1.5, kp: 66, gold: 90000, sup: 10000, deps: [], icon: 'ember', go: 'build' },
    { id: 'e7_foundry', x: 1, y: 0, kp: 68, gold: 100000, sup: 11000, deps: ['e7_pit'], icon: 'cog', go: 'build' },
    { id: 's7_bellows', x: 1, y: 1.5, kp: 66, gold: 95000, sup: 10500, deps: ['e7_pit'], icon: 'gear', side: 1, go: 'none' },
    { id: 'e7_pasty', x: 1, y: 3, kp: 68, gold: 100000, sup: 11000, deps: ['e7_pit'], icon: 'pasty', go: 'bakery' },
    { id: 'e7_core', x: 2, y: 0, kp: 72, gold: 115000, sup: 12500, deps: ['e7_foundry'], icon: 'core', go: 'foundry' },
    { id: 's7_dues', x: 2, y: 1.5, kp: 70, gold: 110000, sup: 12000, deps: ['e7_foundry'], icon: 'crate', side: 1, go: 'none' },
    { id: 'e7_clock', x: 2, y: 3, kp: 72, gold: 115000, sup: 12500, deps: ['e7_pasty', 'e7_foundry'], icon: 'clockwork', go: 'build' },
    { id: 'e7_pistons', x: 3, y: 0.5, kp: 76, gold: 135000, sup: 14500, deps: ['e7_core'], icon: 'hammer', go: 'foundry' },
    { id: 'e7_automaton', x: 4, y: 1.5, kp: 78, gold: 150000, sup: 16000, deps: ['e7_pistons', 'e7_clock'], icon: 'automaton', go: 'clock' },
    { id: 'e7_winds', x: 5, y: 1.5, kp: 80, gold: 170000, sup: 18000, deps: ['e7_automaton'], icon: 'star', go: 'gh' },
  ],
  8: [
    { id: 'e8_harvest', x: 0, y: 1.5, kp: 82, gold: 130000, sup: 14000, deps: [], icon: 'silk', go: 'build' },
    { id: 'e8_sails', x: 1, y: 0, kp: 84, gold: 140000, sup: 15000, deps: ['e8_harvest'], icon: 'sail', go: 'build' },
    { id: 's8_couriers', x: 1, y: 1.5, kp: 82, gold: 135000, sup: 14500, deps: ['e8_harvest'], icon: 'ship', side: 1, go: 'none' },
    { id: 'e8_rations', x: 1, y: 3, kp: 84, gold: 140000, sup: 15000, deps: ['e8_harvest'], icon: 'rations', go: 'bakery' },
    { id: 'e8_canvas', x: 2, y: 0, kp: 88, gold: 160000, sup: 17000, deps: ['e8_sails'], icon: 'canvas', go: 'sail' },
    { id: 's8_scouts', x: 2, y: 1.5, kp: 86, gold: 150000, sup: 16000, deps: ['e8_sails'], icon: 'vlock', side: 1, go: 'none' },
    { id: 'e8_yard', x: 2, y: 3, kp: 88, gold: 160000, sup: 17000, deps: ['e8_rations', 'e8_sails'], icon: 'engine', go: 'build' },
    { id: 'e8_drydock', x: 3, y: 0.5, kp: 92, gold: 185000, sup: 20000, deps: ['e8_yard'], icon: 'hammer', go: 'yard' },
    { id: 'e8_skyship', x: 4, y: 1.5, kp: 95, gold: 210000, sup: 22000, deps: ['e8_drydock', 'e8_canvas'], icon: 'skyship', go: 'yard' },
    { id: 'e8_seers', x: 5, y: 1.5, kp: 98, gold: 240000, sup: 25000, deps: ['e8_skyship'], icon: 'star', go: 'gh' },
  ],
  9: [
    { id: 'e9_bloom', x: 0, y: 1.5, kp: 100, gold: 180000, sup: 19000, deps: [], icon: 'bloom', go: 'build' },
    { id: 'e9_alchemy', x: 1, y: 0, kp: 102, gold: 195000, sup: 20500, deps: ['e9_bloom'], icon: 'elixir', go: 'build' },
    { id: 's9_dreams', x: 1, y: 1.5, kp: 100, gold: 185000, sup: 19500, deps: ['e9_bloom'], icon: 'book', side: 1, go: 'none' },
    { id: 'e9_scribe', x: 1, y: 3, kp: 102, gold: 195000, sup: 20500, deps: ['e9_bloom'], icon: 'rscroll', go: 'build' },
    { id: 'e9_ink', x: 2, y: 0, kp: 106, gold: 215000, sup: 22500, deps: ['e9_alchemy'], icon: 'ink', go: 'alchemy' },
    { id: 's9_insight', x: 2, y: 1.5, kp: 104, gold: 205000, sup: 21500, deps: ['e9_alchemy'], icon: 'star', side: 1, go: 'none' },
    { id: 'e9_atlas', x: 2, y: 3, kp: 106, gold: 215000, sup: 22500, deps: ['e9_scribe', 'e9_ink'], icon: 'atlas', go: 'scribe' },
    { id: 'e9_lenses', x: 3, y: 0.5, kp: 110, gold: 250000, sup: 26000, deps: ['e9_ink'], icon: 'flask', go: 'alchemy' },
    { id: 'e9_codex', x: 4, y: 1.5, kp: 114, gold: 290000, sup: 30000, deps: ['e9_lenses', 'e9_atlas'], icon: 'codex', go: 'scribe' },
    { id: 'e9_crown', x: 5, y: 1.5, kp: 118, gold: 330000, sup: 34000, deps: ['e9_codex'], icon: 'star', go: 'gh' },
  ],
  10: [
    { id: 'e10_quarry', x: 0, y: 1.5, kp: 120, gold: 240000, sup: 25000, deps: [], icon: 'marble', go: 'build' },
    { id: 'e10_mason', x: 1, y: 0, kp: 122, gold: 260000, sup: 27000, deps: ['e10_quarry'], icon: 'block', go: 'build' },
    { id: 's10_treasury', x: 1, y: 1.5, kp: 120, gold: 250000, sup: 26000, deps: ['e10_quarry'], icon: 'coin', side: 1, go: 'none' },
    { id: 'e10_court', x: 1, y: 3, kp: 122, gold: 260000, sup: 27000, deps: ['e10_quarry'], icon: 'jewels', go: 'build' },
    { id: 'e10_statue', x: 2, y: 0, kp: 126, gold: 290000, sup: 30000, deps: ['e10_mason'], icon: 'statue', go: 'mason' },
    { id: 's10_court', x: 2, y: 1.5, kp: 124, gold: 280000, sup: 29000, deps: ['e10_mason'], icon: 'hammer', side: 1, go: 'none' },
    { id: 'e10_banquet', x: 2, y: 3, kp: 126, gold: 290000, sup: 30000, deps: ['e10_court'], icon: 'banquet', go: 'bakery' },
    { id: 'e10_guilds', x: 3, y: 0.5, kp: 132, gold: 340000, sup: 35000, deps: ['e10_statue'], icon: 'hammer', go: 'mason' },
    { id: 'e10_throne', x: 4, y: 1.5, kp: 136, gold: 390000, sup: 40000, deps: ['e10_guilds', 'e10_banquet'], icon: 'throne', go: 'court' },
    { id: 'e10_ascend', x: 5, y: 1.5, kp: 140, gold: 440000, sup: 45000, deps: ['e10_throne'], icon: 'star', go: 'gh' },
  ],
  11: [
    { id: 'e11_well', x: 0, y: 1.5, kp: 150, gold: 350000, sup: 40000, deps: [], icon: 'laether', go: 'build' },
    { id: 'e11_refine', x: 1, y: 0, kp: 155, gold: 380000, sup: 43000, deps: ['e11_well'], icon: 'acell', go: 'build' },
    { id: 's11_flux', x: 1, y: 1.5, kp: 150, gold: 360000, sup: 41000, deps: ['e11_well'], icon: 'star', side: 1, go: 'none' },
    { id: 'e11_tart', x: 1, y: 3, kp: 155, gold: 380000, sup: 43000, deps: ['e11_well'], icon: 'tart', go: 'bakery' },
    { id: 'e11_vigor', x: 2, y: 0, kp: 162, gold: 430000, sup: 48000, deps: ['e11_refine'], icon: 'vigor', go: 'refine' },
    { id: 's11_luck', x: 2, y: 1.5, kp: 158, gold: 410000, sup: 46000, deps: ['e11_refine'], icon: 'gift', side: 1, go: 'none' },
    { id: 'e11_transmuter', x: 2, y: 3, kp: 162, gold: 430000, sup: 48000, deps: ['e11_tart', 'e11_refine'], icon: 'alloy', go: 'build' },
    { id: 'e11_pressure', x: 3, y: 0.5, kp: 168, gold: 520000, sup: 57000, deps: ['e11_vigor'], icon: 'hammer', go: 'refine' },
    { id: 'e11_philosopher', x: 4, y: 1.5, kp: 172, gold: 620000, sup: 68000, deps: ['e11_pressure', 'e11_transmuter'], icon: 'philo', go: 'transmute' },
    { id: 'e11_gate', x: 5, y: 1.5, kp: 175, gold: 700000, sup: 78000, deps: ['e11_philosopher'], icon: 'star', go: 'gh' },
  ],
  12: [
    { id: 'e12_spring', x: 0, y: 1.5, kp: 180, gold: 500000, sup: 55000, deps: [], icon: 'qsilver', go: 'build' },
    { id: 'e12_lab', x: 1, y: 0, kp: 185, gold: 540000, sup: 59000, deps: ['e12_spring'], icon: 'circuit', go: 'build' },
    { id: 's12_drones', x: 1, y: 1.5, kp: 180, gold: 520000, sup: 57000, deps: ['e12_spring'], icon: 'gear', side: 1, go: 'none' },
    { id: 'e12_pie', x: 1, y: 3, kp: 185, gold: 540000, sup: 59000, deps: ['e12_spring'], icon: 'gearpie', go: 'bakery' },
    { id: 'e12_servo', x: 2, y: 0, kp: 192, gold: 610000, sup: 66000, deps: ['e12_lab'], icon: 'servo', go: 'circuit' },
    { id: 's12_ovens', x: 2, y: 1.5, kp: 188, gold: 580000, sup: 63000, deps: ['e12_lab'], icon: 'bread', side: 1, go: 'none' },
    { id: 'e12_golemworks', x: 2, y: 3, kp: 192, gold: 610000, sup: 66000, deps: ['e12_pie', 'e12_lab'], icon: 'dronekit', go: 'build' },
    { id: 'e12_microrunes', x: 3, y: 0.5, kp: 200, gold: 740000, sup: 80000, deps: ['e12_servo'], icon: 'hammer', go: 'circuit' },
    { id: 'e12_golem', x: 4, y: 1.5, kp: 205, gold: 860000, sup: 93000, deps: ['e12_microrunes', 'e12_golemworks'], icon: 'golem', go: 'golem' },
    { id: 'e12_gate', x: 5, y: 1.5, kp: 210, gold: 950000, sup: 105000, deps: ['e12_golem'], icon: 'star', go: 'gh' },
  ],
  13: [
    { id: 'e13_catcher', x: 0, y: 1.5, kp: 215, gold: 700000, sup: 75000, deps: [], icon: 'charge', go: 'build' },
    { id: 'e13_capacitor', x: 1, y: 0, kp: 220, gold: 760000, sup: 81000, deps: ['e13_catcher'], icon: 'tcell', go: 'build' },
    { id: 's13_surge', x: 1, y: 1.5, kp: 215, gold: 730000, sup: 78000, deps: ['e13_catcher'], icon: 'crate', side: 1, go: 'none' },
    { id: 'e13_bread', x: 1, y: 3, kp: 220, gold: 760000, sup: 81000, deps: ['e13_catcher'], icon: 'tbread', go: 'bakery' },
    { id: 'e13_lantern', x: 2, y: 0, kp: 228, gold: 860000, sup: 92000, deps: ['e13_capacitor'], icon: 'slantern', go: 'capacitor' },
    { id: 's13_rods', x: 2, y: 1.5, kp: 224, gold: 820000, sup: 88000, deps: ['e13_capacitor'], icon: 'vlock', side: 1, go: 'none' },
    { id: 'e13_forge', x: 2, y: 3, kp: 228, gold: 860000, sup: 92000, deps: ['e13_bread', 'e13_capacitor'], icon: 'stormsteel', go: 'build' },
    { id: 'e13_superconduct', x: 3, y: 0.5, kp: 238, gold: 1050000, sup: 112000, deps: ['e13_lantern'], icon: 'hammer', go: 'capacitor' },
    { id: 'e13_engine', x: 4, y: 1.5, kp: 245, gold: 1250000, sup: 132000, deps: ['e13_superconduct', 'e13_forge'], icon: 'sengine', go: 'thunder' },
    { id: 'e13_gate', x: 5, y: 1.5, kp: 250, gold: 1400000, sup: 145000, deps: ['e13_engine'], icon: 'star', go: 'gh' },
  ],
  14: [
    { id: 'e14_sands', x: 0, y: 1.5, kp: 255, gold: 1000000, sup: 105000, deps: [], icon: 'psand', go: 'build' },
    { id: 'e14_glassworks', x: 1, y: 0, kp: 260, gold: 1080000, sup: 112000, deps: ['e14_sands'], icon: 'rglass', go: 'build' },
    { id: 's14_tourism', x: 1, y: 1.5, kp: 255, gold: 1040000, sup: 108000, deps: ['e14_sands'], icon: 'coin', side: 1, go: 'none' },
    { id: 'e14_candy', x: 1, y: 3, kp: 260, gold: 1080000, sup: 112000, deps: ['e14_sands'], icon: 'candy', go: 'bakery' },
    { id: 'e14_window', x: 2, y: 0, kp: 270, gold: 1220000, sup: 126000, deps: ['e14_glassworks'], icon: 'window', go: 'glass' },
    { id: 's14_lens', x: 2, y: 1.5, kp: 265, gold: 1160000, sup: 120000, deps: ['e14_glassworks'], icon: 'book', side: 1, go: 'none' },
    { id: 'e14_orrery_ws', x: 2, y: 3, kp: 270, gold: 1220000, sup: 126000, deps: ['e14_candy', 'e14_glassworks'], icon: 'lens', go: 'build' },
    { id: 'e14_furnace', x: 3, y: 0.5, kp: 280, gold: 1480000, sup: 152000, deps: ['e14_window'], icon: 'hammer', go: 'glass' },
    { id: 'e14_orrery', x: 4, y: 1.5, kp: 288, gold: 1750000, sup: 180000, deps: ['e14_furnace', 'e14_orrery_ws'], icon: 'orrery', go: 'orrery' },
    { id: 'e14_gate', x: 5, y: 1.5, kp: 295, gold: 1950000, sup: 200000, deps: ['e14_orrery'], icon: 'star', go: 'gh' },
  ],
  15: [
    { id: 'e15_hives', x: 0, y: 1.5, kp: 300, gold: 1400000, sup: 140000, deps: [], icon: 'ghoney', go: 'build' },
    { id: 'e15_meadery', x: 1, y: 0, kp: 305, gold: 1500000, sup: 150000, deps: ['e15_hives'], icon: 'gmead', go: 'build' },
    { id: 's15_gold', x: 1, y: 1.5, kp: 300, gold: 1450000, sup: 145000, deps: ['e15_hives'], icon: 'coin', side: 1, go: 'none' },
    { id: 'e15_cake', x: 1, y: 3, kp: 305, gold: 1500000, sup: 150000, deps: ['e15_hives'], icon: 'gcake', go: 'bakery' },
    { id: 'e15_sunfire', x: 2, y: 0, kp: 315, gold: 1700000, sup: 170000, deps: ['e15_meadery'], icon: 'sunmead', go: 'gmead' },
    { id: 's15_feastday', x: 2, y: 1.5, kp: 310, gold: 1600000, sup: 160000, deps: ['e15_meadery'], icon: 'gem', side: 1, go: 'none' },
    { id: 'e15_mint', x: 2, y: 3, kp: 315, gold: 1700000, sup: 170000, deps: ['e15_cake', 'e15_meadery'], icon: 'relic', go: 'build' },
    { id: 'e15_cellars', x: 3, y: 0.5, kp: 325, gold: 2050000, sup: 205000, deps: ['e15_sunfire'], icon: 'hammer', go: 'gmead' },
    { id: 'e15_feast', x: 4, y: 1.5, kp: 335, gold: 2400000, sup: 240000, deps: ['e15_cellars', 'e15_mint'], icon: 'feastages', go: 'mint' },
    { id: 'e15_ascend', x: 5, y: 1.5, kp: 350, gold: 2700000, sup: 270000, deps: ['e15_feast'], icon: 'star', go: 'gh' },
  ],
  16: [
    { id: 'e16_nets', x: 0, y: 1.5, kp: 360, gold: 2800000, sup: 280000, deps: [], icon: 'cpearl', go: 'build' },
    { id: 'e16_hangar', x: 1, y: 0, kp: 368, gold: 2950000, sup: 295000, deps: ['e16_nets'], icon: 'pcharm', go: 'build' },
    { id: 's16_raids', x: 1, y: 1.5, kp: 360, gold: 2880000, sup: 288000, deps: ['e16_nets'], icon: 'coin', side: 1, go: 'none' },
    { id: 'e16_puffs', x: 1, y: 3, kp: 368, gold: 2950000, sup: 295000, deps: ['e16_nets'], icon: 'cpuff', go: 'bakery' },
    { id: 'e16_glider', x: 2, y: 0, kp: 378, gold: 3300000, sup: 330000, deps: ['e16_hangar'], icon: 'glider', go: 'hangar' },
    { id: 's16_winds', x: 2, y: 1.5, kp: 372, gold: 3150000, sup: 315000, deps: ['e16_hangar'], icon: 'sail', side: 1, go: 'none' },
    { id: 'e16_arsenal', x: 2, y: 3, kp: 378, gold: 3300000, sup: 330000, deps: ['e16_puffs', 'e16_hangar'], icon: 'harpoon', go: 'build' },
    { id: 'e16_rigging', x: 3, y: 0.5, kp: 390, gold: 3900000, sup: 390000, deps: ['e16_glider'], icon: 'hammer', go: 'hangar' },
    { id: 'e16_flagship', x: 4, y: 1.5, kp: 400, gold: 4500000, sup: 450000, deps: ['e16_rigging', 'e16_arsenal'], icon: 'flagship', go: 'arsenal' },
    { id: 'e16_gate', x: 5, y: 1.5, kp: 410, gold: 5000000, sup: 500000, deps: ['e16_flagship'], icon: 'star', go: 'gh' },
  ],
  17: [
    { id: 'e17_quarry', x: 0, y: 1.5, kp: 450, gold: 3500000, sup: 350000, deps: [], icon: 'obsid', go: 'build' },
    { id: 'e17_works', x: 1, y: 0, kp: 460, gold: 3687500, sup: 368750, deps: ['e17_quarry'], icon: 'oblock', go: 'build' },
    { id: 's17_walls', x: 1, y: 1.5, kp: 450, gold: 3600000, sup: 360000, deps: ['e17_quarry'], icon: 'barn', side: 1, go: 'none' },
    { id: 'e17_bun', x: 1, y: 3, kp: 460, gold: 3687500, sup: 368750, deps: ['e17_quarry'], icon: 'ebun', go: 'bakery' },
    { id: 'e17_standard', x: 2, y: 0, kp: 472, gold: 4125000, sup: 412500, deps: ['e17_works'], icon: 'standard', go: 'citadel' },
    { id: 's17_masons', x: 2, y: 1.5, kp: 465, gold: 3937500, sup: 393750, deps: ['e17_works'], icon: 'hammer', side: 1, go: 'none' },
    { id: 'e17_lapidary', x: 2, y: 3, kp: 472, gold: 4125000, sup: 412500, deps: ['e17_bun', 'e17_works'], icon: 'dglass', go: 'build' },
    { id: 'e17_cranes', x: 3, y: 0.5, kp: 487, gold: 4875000, sup: 487500, deps: ['e17_standard'], icon: 'hammer', go: 'citadel' },
    { id: 'e17_throne', x: 4, y: 1.5, kp: 500, gold: 5625000, sup: 562500, deps: ['e17_cranes', 'e17_lapidary'], icon: 'othrone', go: 'lapidary' },
    { id: 'e17_gate', x: 5, y: 1.5, kp: 512, gold: 6250000, sup: 625000, deps: ['e17_throne'], icon: 'star', go: 'gh' },
  ],
  18: [
    { id: 'e18_aerie', x: 0, y: 1.5, kp: 558, gold: 4340000, sup: 434000, deps: [], icon: 'wscale', go: 'build' },
    { id: 'e18_saddlery', x: 1, y: 0, kp: 570, gold: 4572500, sup: 457250, deps: ['e18_aerie'], icon: 'saddle', go: 'build' },
    { id: 's18_patrol', x: 1, y: 1.5, kp: 558, gold: 4464000, sup: 446400, deps: ['e18_aerie'], icon: 'hammer', side: 1, go: 'none' },
    { id: 'e18_pie', x: 1, y: 3, kp: 570, gold: 4572500, sup: 457250, deps: ['e18_aerie'], icon: 'spie', go: 'bakery' },
    { id: 'e18_armor', x: 2, y: 0, kp: 585, gold: 5115000, sup: 511500, deps: ['e18_saddlery'], icon: 'armor', go: 'saddle' },
    { id: 's18_couriers', x: 2, y: 1.5, kp: 576, gold: 4882500, sup: 488250, deps: ['e18_saddlery'], icon: 'coin', side: 1, go: 'none' },
    { id: 'e18_barracks', x: 2, y: 3, kp: 585, gold: 5115000, sup: 511500, deps: ['e18_pie', 'e18_saddlery'], icon: 'smail', go: 'build' },
    { id: 'e18_tannery', x: 3, y: 0.5, kp: 604, gold: 6045000, sup: 604500, deps: ['e18_armor'], icon: 'hammer', go: 'saddle' },
    { id: 'e18_armada', x: 4, y: 1.5, kp: 620, gold: 6975000, sup: 697500, deps: ['e18_tannery', 'e18_barracks'], icon: 'armada', go: 'barracks' },
    { id: 'e18_gate', x: 5, y: 1.5, kp: 635, gold: 7750000, sup: 775000, deps: ['e18_armada'], icon: 'star', go: 'gh' },
  ],
  19: [
    { id: 'e19_nest', x: 0, y: 1.5, kp: 702, gold: 5460000, sup: 546000, deps: [], icon: 'dfire', go: 'build' },
    { id: 'e19_hatchery', x: 1, y: 0, kp: 717, gold: 5752500, sup: 575250, deps: ['e19_nest'], icon: 'degg', go: 'build' },
    { id: 's19_hoard', x: 1, y: 1.5, kp: 702, gold: 5616000, sup: 561600, deps: ['e19_nest'], icon: 'coin', side: 1, go: 'none' },
    { id: 'e19_roast', x: 1, y: 3, kp: 717, gold: 5752500, sup: 575250, deps: ['e19_nest'], icon: 'droast', go: 'bakery' },
    { id: 'e19_lantern', x: 2, y: 0, kp: 737, gold: 6435000, sup: 643500, deps: ['e19_hatchery'], icon: 'elantern', go: 'hatch' },
    { id: 's19_breath', x: 2, y: 1.5, kp: 725, gold: 6142500, sup: 614250, deps: ['e19_hatchery'], icon: 'ember', side: 1, go: 'none' },
    { id: 'e19_dforge', x: 2, y: 3, kp: 737, gold: 6435000, sup: 643500, deps: ['e19_roast', 'e19_hatchery'], icon: 'dsteel', go: 'build' },
    { id: 'e19_warmth', x: 3, y: 0.5, kp: 760, gold: 7605000, sup: 760500, deps: ['e19_lantern'], icon: 'hammer', go: 'hatch' },
    { id: 'e19_crown', x: 4, y: 1.5, kp: 780, gold: 8775000, sup: 877500, deps: ['e19_warmth', 'e19_dforge'], icon: 'dcrown', go: 'dforge' },
    { id: 'e19_gate', x: 5, y: 1.5, kp: 799, gold: 9750000, sup: 975000, deps: ['e19_crown'], icon: 'star', go: 'gh' },
  ],
  20: [
    { id: 'e20_garden', x: 0, y: 1.5, kp: 882, gold: 6860000, sup: 686000, deps: [], icon: 'scrystal', go: 'build' },
    { id: 'e20_resonator', x: 1, y: 0, kp: 901, gold: 7227500, sup: 722750, deps: ['e20_garden'], icon: 'rcore', go: 'build' },
    { id: 's20_harmony', x: 1, y: 1.5, kp: 882, gold: 7056000, sup: 705600, deps: ['e20_garden'], icon: 'star', side: 1, go: 'none' },
    { id: 'e20_cake', x: 1, y: 3, kp: 901, gold: 7227500, sup: 722750, deps: ['e20_garden'], icon: 'scake', go: 'bakery' },
    { id: 'e20_heart', x: 2, y: 0, kp: 926, gold: 8085000, sup: 808500, deps: ['e20_resonator'], icon: 'pheart', go: 'resonate' },
    { id: 's20_insight', x: 2, y: 1.5, kp: 911, gold: 7717500, sup: 771750, deps: ['e20_resonator'], icon: 'book', side: 1, go: 'none' },
    { id: 'e20_sanctum', x: 2, y: 3, kp: 926, gold: 8085000, sup: 808500, deps: ['e20_cake', 'e20_resonator'], icon: 'chime', go: 'build' },
    { id: 'e20_tuning', x: 3, y: 0.5, kp: 955, gold: 9555000, sup: 955500, deps: ['e20_heart'], icon: 'hammer', go: 'resonate' },
    { id: 'e20_skyheart', x: 4, y: 1.5, kp: 980, gold: 11025000, sup: 1102500, deps: ['e20_tuning', 'e20_sanctum'], icon: 'hsky', go: 'sanctum' },
    { id: 'e20_ascend', x: 5, y: 1.5, kp: 1004, gold: 12250000, sup: 1225000, deps: ['e20_skyheart'], icon: 'star', go: 'gh' },
  ]
};
const eraTree = () => RESEARCH[S.era] || [];
const topic = id => Object.values(RESEARCH).flat().find(t => t.id === id);
const mainCount = () => eraTree().filter(t => !t.side).length;
const mainDone = () => eraTree().filter(t => !t.side && rDone(t.id)).length;
const rOpen = t => !rDone(t.id) && t.deps.every(rDone);
const kpOf = t => rDone('s9_insight') ? Math.ceil(t.kp * 0.9) : t.kp;
let rsel = null;
/* What a topic gives: the buildings it opens and the recipes it teaches, shown as pictures on the cards (like Forge of Empires). */
function rUnlocks(t) {
  const out = BUILD.filter(d => d.req === t.id && !d.ev).map(d => ({ k: 'b', key: d.key, art: (artOf(d.key) || d).art, name: tr('buildings.' + d.key + '.name') }));
  RECIPES.filter(r => r.req === t.id).forEach(r => { if (!out.some(o => o.key === r.out)) out.push({ k: 'g', key: r.out, ic: GOOD_ICON[r.out], name: tr('goods.' + r.out) }); });
  return out;
}
const rPic = u => u.k === 'b' ? `<svg class="rfit">${u.art}</svg>` : ICON(u.ic || 'star');
function rFit(root) { (root || document).querySelectorAll('svg.rfit').forEach(sv => { try { const b = sv.getBBox(); if (!b.width) return; const m = Math.max(b.width, b.height) + 6;
  sv.setAttribute('viewBox', `${b.x + b.width / 2 - m / 2} ${b.y + b.height / 2 - m / 2} ${m} ${m}`); } catch (e) {} }); }
function renderRBadge() {
  const ready = eraTree().filter(t => rOpen(t) && (S.rs[t.id] || 0) >= kpOf(t)).length, canAdd = S.knowledge > 0 && eraTree().some(t => rOpen(t) && (S.rs[t.id] || 0) < kpOf(t));
  const b = $('#rbadge'); if (!b) return; b.textContent = ready || (canAdd ? '!' : ''); b.style.display = ready || canAdd ? '' : 'none';
}
const kText = () => `${S.knowledge} / ${kcap()}` + (S.knowledge < kcap() ? ` <small class="knext">+1 ${fmtT(Math.max(0, (S.kNext - Date.now()) / 1000))}</small>` : '');
function renderResearch() {
  renderResearch0();
  // the detail box below the tree is filled after the tree is laid out; if it grew (recipe chips…), the tree is now
  // taller than its box and the bottom row is cut off — lay it out once more for the real height
  const rt = $('#rtree'), c = rt && rt.querySelector('.rcanvas');
  if (c && rt.clientHeight > 0 && c.offsetHeight > rt.clientHeight + 2) { const sx = rt.scrollLeft; renderResearch.keep = 1; renderResearch0(); renderResearch.keep = 0; rt.scrollLeft = sx; }
}
function renderResearch0() {
  const tree = eraTree(); let CW = 236, RH = 96, NW = 200, NH = 78, fk = 1;
  $('#r-kn').innerHTML = kText();
  $('#r-era').innerHTML = tr('era.label', { n: S.era, name: tr('eras.' + S.era) }) + (tree.length ? ` · ${tr('research.progress', { a: mainDone(), b: mainCount() })}` : '');
  if (!tree.length) { $('#rtree').innerHTML = `<div class="empty">${tr('research.coming')}</div>`; $('#rdetail').innerHTML = ''; return; }
  if (!rsel || !tree.find(t => t.id === rsel)) rsel = (tree.find(rOpen) || tree[0]).id;
  // phones in landscape: comfortable cards with the name on one line; the rows fill the height, and the tree scrolls sideways
  const mxX = Math.max(...tree.map(t => t.x)), mxY = Math.max(...tree.map(t => t.y)), rt = $('#rtree');
  const phone = innerHeight <= 520 && rt.clientWidth > 0;
  if (rt.clientWidth > 0) { const ah = rt.clientHeight - 20 - 21; NW = phone ? 178 : 214; CW = phone ? 214 : 256;
    // cards only need to clear the nearest card in the same column (g rows away); the whole tree, mxY*RH + NH, fits the height exactly
    let g = mxY || 1; for (const p of tree) for (const q of tree) if (p !== q && p.x === q.x && p.y !== q.y) g = Math.min(g, Math.abs(p.y - q.y));
    RH = mxY ? ah / (mxY + g / 1.2) : 0; NH = Math.round(Math.max(30, Math.min(phone ? 66 : 84, mxY ? RH * g / 1.2 : ah)));
    if (mxY) RH = Math.max(0, (ah - NH) / mxY); fk = 1; }
  const W = mxX * CW + NW + 20, H = mxY * RH + NH + 20;
  const cx = t => 10 + t.x * CW, cy = t => 10 + t.y * RH;
  let lines = '';
  for (const t of tree) for (const dId of t.deps) { const d = tree.find(x => x.id === dId); if (!d) continue;
    const x1 = cx(d) + NW, y1 = cy(d) + NH / 2, x2 = cx(t), y2 = cy(t) + NH / 2, mx = (x1 + x2) / 2;
    lines += `<path d="M${x1},${y1} C${mx},${y1} ${mx},${y2} ${x2 - 4},${y2}" class="${rDone(dId) ? 'on' : ''}" marker-end="url(#${rDone(dId) ? 'rarr2' : 'rarr'})"/>`; }
  const nodes = tree.map(t => { const p = S.rs[t.id] || 0, st = rDone(t.id) ? 'done' : rOpen(t) ? (p >= kpOf(t) ? 'ready' : 'open') : 'locked', un = rUnlocks(t)[0];
    const badge = st === 'done' ? '<span class="rbadge ok">✔</span>' : st === 'ready' ? '<span class="rbadge go">!</span>' : st === 'locked' ? '<span class="rbadge lk">🔒</span>' : '';
    return `<button class="rnode ${st} ${t.side ? 'side' : ''} ${rsel === t.id ? 'sel' : ''} ${NH < 42 ? 'tiny' : ''}" data-rt="${t.id}" style="left:${cx(t)}px;top:${cy(t)}px;width:${NW}px;height:${NH}px;--pic:${NH - 16}px">
      <span class="rpic">${un ? rPic(un) : ICON(t.icon)}</span><span class="rtx"><span class="rn2">${tr('research.t.' + t.id + '.name')}</span>
      ${st === 'done' ? `<span class="rdone">${tr('research.done')}</span>` : `<span class="rbar"><i style="width:${Math.min(1, p / kpOf(t)) * 100}%"></i><em>${ICON('book')}${Math.min(p, kpOf(t))}/${kpOf(t)}</em></span>`}</span>
      ${badge}${t.side ? `<span class="rside t3">${tr('research.side')}</span>` : ''}</button>`; }).join('');
  $('#rtree').innerHTML = `<div class="rcanvas" style="width:${W}px;height:${H}px"><svg width="${W}" height="${H}"><defs><marker id="rarr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="#8A5A3A"/></marker><marker id="rarr2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="#E8A21B"/></marker></defs>${lines}</svg>${nodes}</div>`; rFit($('#rtree'));
  $$('[data-rt]').forEach(b => b.onclick = () => { rsel = b.dataset.rt; const sx = $('#rtree').scrollLeft; renderResearch(); $('#rtree').scrollLeft = sx; });
  const rw = $('#rtw'), more = () => { rw.classList.toggle('more', rt.scrollLeft + rt.clientWidth < rt.scrollWidth - 8); rw.classList.toggle('less', rt.scrollLeft > 8); };
  rt.onscroll = more; setTimeout(more, 0); $('#rscr').onclick = () => rt.scrollBy({ left: rt.clientWidth * 0.7, behavior: 'smooth' }); $('#rscl').onclick = () => rt.scrollBy({ left: -rt.clientWidth * 0.7, behavior: 'smooth' });
  if (!renderResearch.keep) { const n = $('.rnode.sel'); if (n) $('#rtree').scrollLeft = Math.max(0, n.offsetLeft - 220); }
  const t0 = topic(rsel), t = S.cls === 'seer' ? { ...t0, gold: Math.round(t0.gold * 0.9), sup: Math.round(t0.sup * 0.9) } : t0, p = S.rs[t.id] || 0, need = kpOf(t) - p;
  let act;
  if (rDone(t.id)) act = `<span class="done">✔ ${tr('research.done')}</span>`;
  else if (!rOpen(t)) act = `<span class="lockm">🔒 ${tr('research.needs', { name: t.deps.filter(x => !rDone(x)).map(x => tr('research.t.' + x + '.name')).join(', ') })}</span>`;
  else if (need > 0) act = `<button class="btn blue" id="r-add1" ${S.knowledge ? '' : 'disabled'}>${ICON('book')}<span class="t3">+1</span></button>
      <button class="btn" id="r-addall" ${S.knowledge ? '' : 'disabled'}>${ICON('book')}<span class="t3">${tr('research.add', { n: Math.min(need, S.knowledge) || need })}</span></button>`;
  else act = `<button class="btn gold" id="r-finish">${ICON('coin')}<span class="t3">${nf(t.gold)}</span>${t.sup ? ICON('crate') + `<span class="t3">${nf(t.sup)}</span>` : ''}<span class="t3">${tr('research.finish')}</span></button>`;
  $('#rdetail').innerHTML = `<div class="rdi">${ICON(t.icon)}</div><div class="rdt"><b class="rt">${tr('research.t.' + t.id + '.name')}</b>${t.side ? ` <span class="rside t3">${tr('research.side')}</span>` : ''}
    <p>${tr('research.t.' + t.id + '.desc')}</p>${(() => { const U = rUnlocks(t); return U.length ? `<div class="rgets"><small>${tr('research.gets')}</small>${U.slice(0, 4).map(x => `<span class="rget">${rPic(x)}<b>${x.name}</b></span>`).join('')}</div>` : ''; })()}<div class="rdk">${S.knowledge ? '' : `<small>${tr('research.no_knowledge')}</small>`}</div></div><div class="rda">${act}</div>`;
  const add = n => { n = Math.min(n, S.knowledge, kpOf(t) - (S.rs[t.id] || 0)); if (n <= 0) return; S.knowledge -= n; S.rs[t.id] = (S.rs[t.id] || 0) + n; render(); renderResearch(); };
  const a1 = $('#r-add1'), aa = $('#r-addall'), fin = $('#r-finish');
  if (a1) a1.onclick = () => add(1); if (aa) aa.onclick = () => add(need);
  clearTimeout(renderResearch.t2); renderResearch.t2 = setTimeout(() => { if ($('#p-research.on') && $('#rtree').clientHeight !== renderResearch.h) { const sx = $('#rtree').scrollLeft; renderResearch.keep = 1; renderResearch(); renderResearch.keep = 0; $('#rtree').scrollLeft = sx; } }, 450);
  if (!renderResearch.again && $('#rtree').clientHeight !== renderResearch.h) { renderResearch.h = $('#rtree').clientHeight; renderResearch.again = 1; renderResearch(); renderResearch.again = 0; return; }
  rFit($('#rdetail'));
  if (fin) fin.onclick = () => {
    if (S.gold < t.gold) { toast(tr('ui.not_enough_gold'), 'red'); return; }
    if (S.sup < t.sup) { toast(tr('ui.not_enough_supplies'), 'red'); return; }
    S.gold -= t.gold; S.sup -= t.sup; S.rdone[t.id] = 1; gainXP(20 + t.kp * 3);
    // s_criers: +1 stall slot (counted in stallSlots)
    if (t.id === 's10_court') S.builders++;
    $$('.bld').forEach(syncBubble);
    render(); renderResearch(); play('done'); evEarn('research'); showUnlock(t);
  };
}
function showUnlock(t) {
  $('#un-title').textContent = tr('research.complete');
  $('#un-body').innerHTML = `<div class="unicon">${ICON(t.icon)}</div><div class="unname">${tr('research.t.' + t.id + '.name')}</div><p>${tr('research.t.' + t.id + '.desc')}</p>
    <div class="row"><button class="btn" id="un-go"><span class="t3">${tr(t.go === 'none' ? 'research.nice' : 'research.try')}</span></button></div>`;
  openPanel('unlock'); burst();
  $('#un-go').onclick = () => {
    closePanels();
    if (t.go === 'build') { btab = 'producers'; openPanel('build'); }
    else if (ST_BLD[t.go]) { if (stationEl(t.go)) openCraft(t.go); else { btab = 'producers'; openPanel('build'); } }
    else if (t.go === 'market') openPanel('market');
    else if (t.go === 'gh') openBuilding(ghEl());
  };
}
function burst(x, y) {
  const box = document.createElement('div'); box.className = 'burst'; if (x !== undefined) { box.style.left = x + 'px'; box.style.top = y + 'px'; }
  box.innerHTML = Array.from({ length: 26 }, (_, i) => `<i style="--a:${i * 360 / 26}deg;--d:${120 + Math.random() * 140}px;--c:${['#4FF3FF', '#F2C14E', '#9D7BFF', '#fff'][i % 4]}"></i>`).join('');
  document.body.appendChild(box); setTimeout(() => box.remove(), 1400);
}
/* A new era: more Great Hall levels, 5 more levels for every building, fresh land, +20 storage and a new research tree. */
function enterEra() {
  if (!RESEARCH[S.era + 1]) { toast(tr('era.coming'), 'gold'); return; }
  const oldAge = ageOf(S.era);
  if (ageOf(S.era + 1) > oldAge) { ageUp(oldAge + 1); return; }
  S.era++; S.plotsFree += 3; gainXP(50); closePanels(); applyEra();
  $('#un-title').textContent = tr('era.welcome');
  $('#un-body').innerHTML = `<div class="unicon">${ICON('star')}</div><div class="unname">${tr('era.label', { n: S.era, name: tr('eras.' + S.era) })}</div>
    <ul class="elist"><li>${tr('era.g_gh', { n: ghEraMax() })}</li><li>${tr('era.g_bld', { n: bldMax() })}</li><li>${tr('era.g_land', { n: 3, m: plotMax() })}</li><li>${tr('era.g_store')}</li><li>${tr('era.g_research')}</li></ul>
    <div class="row"><button class="btn" id="un-go"><span class="t3">${tr('era.onward')}</span></button></div>`;
  openPanel('unlock'); play('levelup'); burst(); setTimeout(burst, 400);
  $('#un-go').onclick = () => closePanels();
  render();
}
/* ---------- a new Age: the big one ----------
   Every 5 eras. The whole village is rebuilt in the new Age's style, with a cinematic reveal and large rewards. */
const AGE_REWARDS = {
  4: [{ k: 'gem', n: 200 }, { k: 'gold', n: 2500000 }, { k: 'supplies', n: 250000 }, { k: 'bolt', n: 20 }, { k: 'hinge', n: 14 }, { k: 'vlock', n: 10 }, { k: 'builder', n: 1 }, { k: 'dragon', n: 1 }, { k: 'plots', n: 12 }, { k: 'kcap', n: 10 }, { k: 'space', n: 200 }, { k: 'crate', n: 6 }],
  3: [{ k: 'gem', n: 120 }, { k: 'gold', n: 400000 }, { k: 'supplies', n: 60000 }, { k: 'bolt', n: 12 }, { k: 'hinge', n: 8 }, { k: 'vlock', n: 6 }, { k: 'builder', n: 1 }, { k: 'drone', n: 1 }, { k: 'plots', n: 10 }, { k: 'kcap', n: 8 }, { k: 'space', n: 150 }, { k: 'crate', n: 5 }],
  2: [{ k: 'gem', n: 60 }, { k: 'gold', n: 80000 }, { k: 'supplies', n: 15000 }, { k: 'bolt', n: 6 }, { k: 'hinge', n: 4 }, { k: 'vlock', n: 3 }, { k: 'builder', n: 1 }, { k: 'plots', n: 8 }, { k: 'kcap', n: 5 }, { k: 'space', n: 100 }, { k: 'crate', n: 3 }] };
function ageReward(r) {
  if (r.k === 'builder') S.builders += r.n;
  else if (r.k === 'plots') S.plotsFree += r.n;
  else if (r.k === 'kcap' || r.k === 'space' || r.k === 'drone' || r.k === 'dragon') { /* permanent, derived from the age */ }
  else if (r.k === 'crate') { for (let i = 0; i < r.n; i++) maybeCrate(1); }
  else grant(r);
}
function ageRwHTML(r) {
  const ic = { gem: 'gem', gold: 'coin', supplies: 'crate', builder: 'hammer', plots: 'globe', kcap: 'book', space: 'barn', crate: 'gift', drone: 'gear', dragon: 'dfire' }[r.k] || r.k;
  return `<div class="arw">${ICON(ic)}<b>${r.k === 'gold' || r.k === 'supplies' ? nf(r.n) : '+' + r.n}</b><small>${tr('age.rw_' + r.k)}</small></div>`;
}
function ageUp(age) {
  closePanels(); S.movies = S.movies || {}; S.movies['age' + age] = 1; playTrailer('age' + age, () => ageCard(age));
}
function ageCard(age) {
  play('age');
  const box = document.createElement('div'); box.id = 'ageup';
  const rws = AGE_REWARDS[age] || [];
  box.innerHTML = `<div class="agebg"></div><div class="agecircle"><svg viewBox="-100 -100 200 200"><circle r="88" fill="none" stroke="#4FF3FF" stroke-width="2" stroke-dasharray="4 6"/><circle r="72" fill="none" stroke="#E8B23A" stroke-width="3" stroke-dasharray="18 8"/><circle r="56" fill="none" stroke="#9D7BFF" stroke-width="1.6"/></svg></div>
    <div class="agecard"><div class="agek">${tr('age.new_age')}</div><div class="agen">${tr('age.n' + age)}</div><div class="ages">${tr('age.sub' + age)}</div>
    <p class="aged">${tr('age.desc' + age)}</p><div class="agerw">${rws.map(ageRwHTML).join('')}</div>
    <button class="btn gold" id="age-claim"><span class="t3">${tr('age.claim')}</span></button></div>`;
  document.body.appendChild(box);
  requestAnimationFrame(() => box.classList.add('on'));
  $$('#ageup .arw').forEach((e, i) => e.style.animationDelay = (0.9 + i * 0.12) + 's');
  $('#age-claim').onclick = () => {
    S.era++; S.plotsFree += 3; gainXP(500); rws.forEach(ageReward);
    box.classList.add('flash');
    setTimeout(() => { applyEra(); render(); burst(); setTimeout(burst, 300); setTimeout(burst, 650); }, 350);
    setTimeout(() => { box.remove(); toast(tr('age.done', { name: tr('age.n' + age) }), 'gold'); }, 1300);
  };
}
/* A building just finished: flash it and throw a little confetti from it. */
function celebrate(g) {
  play('done'); g.classList.remove('flash'); void g.getBBox(); g.classList.add('flash'); setTimeout(() => g.classList.remove('flash'), 900);
  const wrap = document.createElementNS(NS, 'g'); wrap.setAttribute('class', 'popw'); while (g.firstChild) wrap.appendChild(g.firstChild); g.appendChild(wrap);
  setTimeout(() => { while (wrap.firstChild) g.insertBefore(wrap.firstChild, wrap); wrap.remove(); }, 750);
  const r = g.getBoundingClientRect(); burst(r.left + r.width / 2, r.top + r.height / 3);
}
let lastRes = {};
for (const [id, k] of [['#r-gold', 'gold'], ['#r-sup', 'supplies']]) $(id).addEventListener('click', e => { if (e.target.closest('.plus')) return;
  const have = k === 'gold' ? S.gold : S.sup, max = k === 'gold' ? capG() : capS();
  toast(tr('ui.cap_info', { res: tr('resources.' + k), have: nf(have), max: nf(max), pct: Math.round(have / max * 100) }) + ' ' + tr(storeBldLvl(k) ? 'hoard.tip_up' : 'hoard.tip_build', { name: tr('buildings.' + STORE_BLD[k] + '.name') }), have >= max ? 'red' : 'gold'); play('click'); });
function bumpRes() {
  for (const [k, id] of [['gold', '#r-gold'], ['sup', '#r-sup'], ['gem', '#r-gem']]) {
    const e = $(id); if (e && lastRes[k] !== undefined && S[k] > lastRes[k]) { e.classList.remove('bump'); void e.offsetWidth; e.classList.add('bump'); }
    lastRes[k] = S[k];
  }
}
function applyEra() { if (loaded && LIFE.age !== ageOf(S.era)) setTimeout(spawnWalkers, 50); document.body.dataset.era = S.era; applyAge(); $$('.bld').forEach(syncBubble); $$('.bld').forEach(eraDress); }
/* Each era has its own look (like Town Hall levels in Clash of Clans): every building gets the era's kit.
   Era 2 · Turf Village: stone-and-turf plinth, rune menhirs at the front, blue clan pennants, an aether crystal over the Great Hall.
   Era 3 · Longhouse Age: dark slate plinth with a copper band, iron rune lampposts, teal pennants, copper shards orbiting the crystal.
   Era 4 · Rune Market: violet plinth with gold trim, violet crystal posts, purple-and-gold pennants, a golden rune halo round the crystal.
   Era 5 · Shieldwall: timber palisade plinth with a steel cap and a row of painted shields, spear posts with rune shields, red-and-gold pennants, shields orbiting the crystal. */
function eraDress(g) {
  g.querySelectorAll('.edress').forEach(e => e.remove());
  const ax = +g.dataset.ax, ay = +g.dataset.ay, w = +g.dataset.w, d = +g.dataset.d, A = (u, v, z = 0) => PI(ax + u, ay + v, z), ink = '#1E1A26';
  if (w < 2 && d < 2) return;
  if (S.era < 2 || !g.classList.contains('bld')) {
    // a worn-ground pad exactly on the object's tiles (Clash-of-Clans style), so every building shows the ground it takes up
    const c = [A(0, 0), A(w, 0), A(w, d), A(0, d)].map(p => p.join(',')).join(' ');
    const e = document.createElementNS(NS, 'g'); e.setAttribute('class', 'edress epad');
    e.innerHTML = `<polygon points="${c}" fill="#5E8F3E" fill-opacity=".42" stroke="#3F6A2A" stroke-opacity=".55" stroke-width="1.4" stroke-linejoin="round"/>`;
    g.insertBefore(e, g.firstChild); return;
  }
  if (S.era >= 6) return eraDress2(g, w, d, A, ink);
  const e3 = S.era >= 3, e4 = S.era >= 4, e5 = S.era >= 5, H = e5 ? 10 : e3 ? 8 : 6;
  // the base plate is raised by its own height, so its walls end exactly on the building's tile edges (nothing hangs over the next row)
  const U = (u, v) => { const [x, y] = A(u, v); return [x, y - H]; }, [lx, ly] = U(0, d), [fx, fy] = U(w, d), [rx, ry] = U(w, 0), [tx, ty] = U(0, 0);
  // plinth: Era 2 = stone with a turf lip · Era 3 = dark slate with a copper band
  const pl = e5 ? ['#6E4A30', '#5A3A22', '#C9D2E8'] : e4 ? ['#5B5A86', '#47466E', '#F2C14E'] : e3 ? ['#5E6676', '#4A5262', '#D9834A'] : ['#8F98A8', '#6F7888', '#6FAE4E'];
  let back = `<path d="M${tx},${ty} L${rx},${ry} L${fx},${fy} L${lx},${ly} Z" fill="${pl[0]}" fill-opacity=".55"/>
    <path d="M${lx},${ly} L${fx},${fy} L${fx},${fy + H} L${lx},${ly + H} Z" fill="${pl[0]}" stroke="${ink}" stroke-width="1.6"/>
    <path d="M${fx},${fy} L${rx},${ry} L${rx},${ry + H} L${fx},${fy + H} Z" fill="${pl[1]}" stroke="${ink}" stroke-width="1.6"/>
    <path d="M${lx},${ly} L${fx},${fy} L${rx},${ry}" fill="none" stroke="${pl[2]}" stroke-width="3.4" stroke-linejoin="round"/>`;
  if (e3) back += `<path d="M${lx},${ly + H / 2} L${fx},${fy + H / 2} L${rx},${ry + H / 2}" fill="none" stroke="#4FF3FF" stroke-width="1.2" opacity=".8"/>`;
  // Era 5: a row of painted round shields along the front-left edge (the shieldwall)
  let shields = '';
  if (e5) for (let k = 1; k <= Math.max(2, Math.round(w * 1.2)); k++) { const t = k / (Math.max(2, Math.round(w * 1.2)) + 1), x = lx + (fx - lx) * t, y = ly + (fy - ly) * t, col = ['#D8342F', '#2F63D6', '#F2C14E', '#14A3A3'][k % 4];
    shields += `<circle cx="${x}" cy="${y - 2}" r="6.4" fill="${col}" stroke="${ink}" stroke-width="1.4"/><path d="M${x - 6},${y - 2} h12 M${x},${y - 8} v12" stroke="#F4E3B5" stroke-width="1.4"/><circle cx="${x}" cy="${y - 2}" r="2" fill="#C9D2E8" stroke="${ink}" stroke-width=".8"/>`; }
  for (let k = 1; k < 4; k++) { const x = lx + (fx - lx) * k / 4, y = ly + (fy - ly) * k / 4; back += `<path d="M${x},${y + 1} v${H - 1}" stroke="${ink}" stroke-width="1" opacity=".5"/>`; }
  // rune menhir at the front corner
  const [mx, my] = A(w + 0.02, d + 0.02);
  let front = e5
    // Era 5: spear post carrying a rune shield
    ? `<g><path d="M${mx},${my + 2} V${my - 36}" stroke="${ink}" stroke-width="4.4"/><path d="M${mx},${my + 2} V${my - 36}" stroke="#9A6A3E" stroke-width="2.2"/><path d="M${mx - 3},${my - 36} L${mx},${my - 46} L${mx + 3},${my - 36} Z" fill="#C9D2E8" stroke="${ink}" stroke-width="1.2"/>
      <circle cx="${mx}" cy="${my - 18}" r="8" fill="#D8342F" stroke="${ink}" stroke-width="1.6"/><circle cx="${mx}" cy="${my - 18}" r="5" fill="none" stroke="#4FF3FF" stroke-width="1.4" class="rglow"/><circle cx="${mx}" cy="${my - 18}" r="2.2" fill="#F2C14E"/></g>`
    : e4
    // Era 4: violet crystal post on a gold-capped plinth
    ? `<g><path d="M${mx - 5},${my + 2} h10 v-6 h-10 Z" fill="#F2C14E" stroke="${ink}" stroke-width="1.4"/><path d="M${mx - 5},${my - 4} L${mx - 3},${my - 24} L${mx},${my - 32} L${mx + 3},${my - 24} L${mx + 5},${my - 4} Z" fill="#9D7BFF" stroke="${ink}" stroke-width="1.6" class="rglow"/>
      <path d="M${mx - 1},${my - 28} L${mx - 2},${my - 8}" stroke="#E6DBFF" stroke-width="1.6"/><path d="M${mx + 6},${my - 8} l3,-10 3,10 Z" fill="#B9A3FF" stroke="${ink}" stroke-width="1.2"/></g>`
    : e3
    // Era 3: iron lamppost with a rune lantern
    ? `<g><path d="M${mx},${my + 2} V${my - 30}" stroke="${ink}" stroke-width="5"/><path d="M${mx},${my + 2} V${my - 30}" stroke="#4A5262" stroke-width="2.6"/>
      <path d="M${mx},${my - 30} h8 v4" stroke="${ink}" stroke-width="2.4" fill="none"/><path d="M${mx + 4},${my - 26} h8 l-1,9 h-6 Z" fill="#4FF3FF" stroke="${ink}" stroke-width="1.6" class="rglow"/>
      <ellipse cx="${mx}" cy="${my + 2}" rx="5" ry="2.4" fill="#4A5262" stroke="${ink}" stroke-width="1.2"/></g>`
    : `<g><path d="M${mx - 6},${my + 2} L${mx - 5},${my - 18} Q${mx},${my - 26} ${mx + 5},${my - 18} L${mx + 6},${my + 2} Z" fill="#A3ACBA" stroke="${ink}" stroke-width="1.8"/>
    <path d="M${mx},${my - 16} v10 M${mx - 3},${my - 12} l3,-3 3,3" stroke="#4FF3FF" stroke-width="1.8" fill="none" class="rglow"/></g>`;
  const pen = e5 ? ['#D8342F', '#F2C14E'] : e4 ? ['#7B45E0', '#F2C14E'] : e3 ? ['#14A3A3', '#D9834A'] : ['#2F63D6', '#4FF3FF'];
  // blue clan pennant at the back-right corner (Great Hall and homes only, so the village doesn't get cluttered)
  const [px, py] = A(w - 0.05, 0.05), ph = 38;
  front = '';   // keep the village clean: no posts or pennants beside buildings, only the era's base plate
  if (false && ['town_hall', 'cottage', 'cottage_red', 'manor'].includes(g.dataset.b)) front += `<path d="M${px},${py} V${py - ph}" stroke="${ink}" stroke-width="4"/><path d="M${px},${py} V${py - ph}" stroke="#A9B3C2" stroke-width="2"/>
    <path class="flag" d="M${px},${py - ph + 1} l20,4 -20,8 Z" fill="${pen[0]}" stroke="${ink}" stroke-width="1.6" stroke-linejoin="round"/><circle cx="${px}" cy="${py - ph - 2}" r="2.6" fill="${pen[1]}" class="rglow"/>`;
  if (false && g.dataset.b === 'town_hall') {   // the era crown is gone: the Starvane on the roof is enough
    const bb = g.getBBox(), cx = bb.x + bb.width / 2, cy = bb.y - 14;
    front += `<g class="hover"><ellipse cx="${cx}" cy="${cy + 26}" rx="16" ry="4" fill="#4FF3FF" fill-opacity=".25"/>
      <path d="M${cx},${cy - 16} l9,14 -9,16 -9,-16 Z" fill="#9FF7FF" stroke="${ink}" stroke-width="2"/><path d="M${cx},${cy - 16} l-9,14 9,2 Z" fill="#E6FDFF"/>
      <circle cx="${cx}" cy="${cy}" r="22" fill="#4FF3FF" fill-opacity=".18"/>
      ${e4 ? `<ellipse cx="${cx}" cy="${cy + 2}" rx="30" ry="9" fill="none" stroke="#F2C14E" stroke-width="2.4" stroke-dasharray="6 5" class="rglow"/>` : ''}
      ${e5 ? `<g class="orbit2">${[0, 120, 240].map(a => { const r = a * Math.PI / 180, x = cx + Math.cos(r) * 32, y = cy + Math.sin(r) * 12; return `<circle cx="${x}" cy="${y}" r="5.4" fill="#D8342F" stroke="${ink}" stroke-width="1.2"/><circle cx="${x}" cy="${y}" r="1.8" fill="#F2C14E"/>`; }).join('')}</g>` : ''}
      ${e3 && !e5 ? `<g class="orbit2"><path d="M${cx - 26},${cy + 2} l4,-6 4,6 -4,6 Z" fill="#D9834A" stroke="${ink}" stroke-width="1.4"/><path d="M${cx + 22},${cy - 2} l4,-6 4,6 -4,6 Z" fill="#D9834A" stroke="${ink}" stroke-width="1.4"/></g>` : ''}</g>`;
  }
  const mk = (html, cls) => { const e = document.createElementNS(NS, 'g'); e.setAttribute('class', 'edress ' + cls); e.innerHTML = html; return e; };
  g.insertBefore(mk(back, 'eback'), g.firstChild); if (shields) g.appendChild(mk(shields, 'eshield')); g.appendChild(mk(front, 'efront'));
}

/* Age II era kits (eras 6–10). Each era: its own plinth, corner post, pennant and Great Hall crown piece.
   6 Age of Jarls: white marble with gold and set gems, gold braziers, royal-blue pennants, a golden crown.
   7 Forge Guilds: riveted iron with an ember line, steam vents, orange guild pennants, a turning gear ring.
   8 Skyship Age: hover-glow plinth, mooring masts with little balloons, sky-blue streamers, a skyship circling the Hall.
   9 Age of Seers: midnight plinth with stars, floating seer orbs, indigo star pennants, a constellation ring.
  10 High Kingdom: white-and-gold plinth, statues with gold orbs, gold pennants, a double halo and crown.
   Age III (eras 11–15):
  11 Aether Alchemy: teal glass plinth with a green aether line, bubbling aether tanks, an alchemy sigil over the Hall.
  12 Clockwork Runes: brass plinth with gear teeth, little rune-golem sentinels, two interlocking gears.
  13 Storm Age: storm-dark plinth with a lightning line, mini tesla coils, a storm cloud with lightning.
  14 Age of Wonders: prism-glass plinth, rainbow obelisks, an orrery with circling planets.
  15 Golden Mead Age: golden honeycomb plinth, golden hive lanterns, a radiant sun halo. */
const KIT2 = {
  6: { pl: ['#E6E9F0', '#C3C9D4', '#E8B23A'], pen: ['#2446A8', '#E8B23A'] },
  7: { pl: ['#5A6070', '#454B59', '#FF8A3D'], pen: ['#E86A1A', '#2A2F3A'] },
  8: { pl: ['#B8C4D6', '#94A2B8', '#4FF3FF'], pen: ['#3FA8D6', '#FFFFFF'] },
  9: { pl: ['#2C2F5A', '#22254A', '#9D7BFF'], pen: ['#4B3F8F', '#FFE7A0'] },
  10: { pl: ['#F2EEE4', '#D8D2C2', '#E8B23A'], pen: ['#E8B23A', '#FFFFFF'] },
  // Age III
  11: { pl: ['#2E6A6A', '#225555', '#7DFF9A'], pen: ['#1FA88A', '#7DFF9A'] },
  12: { pl: ['#B98A4A', '#9A7038', '#4FF3FF'], pen: ['#A8642A', '#F2C14E'] },
  13: { pl: ['#3A4258', '#2C3346', '#B9E6FF'], pen: ['#2C5BD6', '#FFE15A'] },
  14: { pl: ['#E6F2FF', '#BFD6F0', '#FF8AD8'], pen: ['#9D7BFF', '#4FF3FF'] },
  15: { pl: ['#F2C14E', '#D9A93D', '#FFF4C8'], pen: ['#E8B23A', '#FFF4C8'] },
  // Age IV · the Dragon Age
  16: { pl: ['#E8EEF8', '#C2CCDC', '#4A4058'], pen: ['#B0243A', '#F4F1EA'] },
  17: { pl: ['#4A4058', '#2E2838', '#E8B23A'], pen: ['#2E2838', '#E8B23A'] },
  18: { pl: ['#2F6E5A', '#235446', '#E8B23A'], pen: ['#2F9F7F', '#F4F1EA'] },
  19: { pl: ['#5A1E26', '#3E1218', '#FF8A2A'], pen: ['#B0243A', '#FF8A2A'] },
  20: { pl: ['#5A4A7A', '#42365C', '#B79CFF'], pen: ['#7E5EC8', '#9FF7FF'] },
};
function eraDress2(g, w, d, A, ink) {
  const era = Math.min(20, S.era), K = KIT2[era], H = 10;
  const U = (u, v) => { const [x, y] = A(u, v); return [x, y - H]; };   // raised by its height: walls end on the tile edges
  const [lx, ly] = U(0, d), [fx, fy] = U(w, d), [rx, ry] = U(w, 0), [tx, ty] = U(0, 0), [mx, my] = A(w + 0.02, d + 0.02);
  let back = `<path d="M${tx},${ty} L${rx},${ry} L${fx},${fy} L${lx},${ly} Z" fill="${K.pl[0]}" fill-opacity=".55"/>`;
  if (era === 8) back += `<ellipse cx="${fx}" cy="${fy + H + 4}" rx="${Math.abs(rx - lx) * 0.45}" ry="7" fill="#4FF3FF" fill-opacity=".28" class="rglow"/>`;
  back += `<path d="M${lx},${ly} L${fx},${fy} L${fx},${fy + H} L${lx},${ly + H} Z" fill="${K.pl[0]}" stroke="${ink}" stroke-width="1.6"/>
    <path d="M${fx},${fy} L${rx},${ry} L${rx},${ry + H} L${fx},${fy + H} Z" fill="${K.pl[1]}" stroke="${ink}" stroke-width="1.6"/>
    <path d="M${lx},${ly} L${fx},${fy} L${rx},${ry}" fill="none" stroke="${K.pl[2]}" stroke-width="3.4" stroke-linejoin="round"/>`;
  const along = (n, fn) => { let o = ''; for (let k = 1; k <= n; k++) { const t = k / (n + 1); o += fn(lx + (fx - lx) * t, ly + (fy - ly) * t, k) + fn(fx + (rx - fx) * t, fy + (ry - fy) * t, k + 7); } return o; };
  if (era === 6) back += along(3, (x, y, k) => `<path d="M${x},${y + 2} l3,3 -3,3 -3,-3 Z" fill="${k % 2 ? '#4FF3FF' : '#9D7BFF'}" stroke="${ink}" stroke-width=".8"/>`);
  if (era === 7) back += along(4, (x, y) => `<circle cx="${x}" cy="${y + 5}" r="1.6" fill="#8A93A6" stroke="${ink}" stroke-width=".6"/>`) + `<path d="M${lx},${ly + H - 3} L${fx},${fy + H - 3} L${rx},${ry + H - 3}" fill="none" stroke="#FF8A3D" stroke-width="1.6" class="rglow"/>`;
  if (era === 8) back += `<path d="M${lx},${ly + H} L${fx},${fy + H} L${rx},${ry + H}" fill="none" stroke="#4FF3FF" stroke-width="2" class="rglow"/>`;
  if (era === 9) back += along(3, (x, y, k) => `<circle cx="${x}" cy="${y + 5}" r="${k % 3 ? 1.2 : 1.8}" fill="#FFFFFF"/>`);
  if (era === 10) back += `<path d="M${lx},${ly + H - 2} L${fx},${fy + H - 2} L${rx},${ry + H - 2}" fill="none" stroke="#E8B23A" stroke-width="2"/>`;
  if (era === 11) back += `<path d="M${lx},${ly + H / 2} L${fx},${fy + H / 2} L${rx},${ry + H / 2}" fill="none" stroke="#7DFF9A" stroke-width="2" class="rglow"/>`;
  if (era === 12) back += along(4, (x, y) => `<rect x="${x - 2}" y="${y + 2}" width="4" height="5" fill="#F2C14E" stroke="${ink}" stroke-width=".6"/>`);
  if (era === 13) back += `<path d="M${lx + 6},${ly + 3} l${(fx - lx) * 0.3},${(fy - ly) * 0.3 + 4} l-4,-3 l${(fx - lx) * 0.3},${(fy - ly) * 0.3 + 4}" fill="none" stroke="#FFE15A" stroke-width="1.8" class="spark"/>`;
  if (era === 14) back += along(3, (x, y, k) => `<circle cx="${x}" cy="${y + 5}" r="2" fill="${['#FF8AD8', '#FFE15A', '#4FF3FF', '#9D7BFF', '#7DFF9A', '#FF8A3D'][k % 6]}"/>`);
  if (era === 15) back += along(3, (x, y) => `<path d="M${x - 3},${y + 3} l3,-2 3,2 v3 l-3,2 -3,-2 Z" fill="#FFF4C8" stroke="${ink}" stroke-width=".7"/>`);
  let front;
  if (era === 6) front = `<g><rect x="${mx - 5}" y="${my - 18}" width="10" height="20" fill="#E6E9F0" stroke="${ink}" stroke-width="1.4"/><path d="M${mx - 8},${my - 18} h16 l-3,-6 h-10 Z" fill="#E8B23A" stroke="${ink}" stroke-width="1.4"/>
    <path d="M${mx},${my - 22} C${mx - 7},${my - 26} ${mx - 4},${my - 36} ${mx},${my - 42} C${mx + 4},${my - 36} ${mx + 7},${my - 26} ${mx},${my - 22} Z" fill="#4FF3FF" stroke="${ink}" stroke-width="1.2" class="flicker"/></g>`;
  else if (era === 7) front = `<g><rect x="${mx - 4}" y="${my - 30}" width="8" height="32" rx="2" fill="#5A6070" stroke="${ink}" stroke-width="1.6"/><rect x="${mx - 6}" y="${my - 34}" width="12" height="5" rx="1" fill="#8A93A6" stroke="${ink}" stroke-width="1.4"/>
    <circle cx="${mx}" cy="${my - 16}" r="4" fill="#F4F1E8" stroke="${ink}" stroke-width="1.2"/><path d="M${mx},${my - 16} l2,-2.4" stroke="#D8342F" stroke-width="1.2"/>
    <g class="smoke"><circle cx="${mx}" cy="${my - 42}" r="5" fill="#E6EBF2" opacity=".85"/><circle cx="${mx + 4}" cy="${my - 52}" r="6.4" fill="#E6EBF2" opacity=".6"/></g></g>`;
  else if (era === 8) front = `<g><path d="M${mx},${my + 2} V${my - 30}" stroke="${ink}" stroke-width="4"/><path d="M${mx},${my + 2} V${my - 30}" stroke="#C9D2E8" stroke-width="2"/>
    <g class="bob"><path d="M${mx},${my - 30} L${mx + 8},${my - 40}" stroke="${ink}" stroke-width="1"/><ellipse cx="${mx + 10}" cy="${my - 48}" rx="9" ry="7" fill="#F4F1E8" stroke="${ink}" stroke-width="1.4"/><path d="M${mx + 1},${my - 48} h18" stroke="#3FA8D6" stroke-width="2"/><rect x="${mx + 7}" y="${my - 40}" width="6" height="4" fill="#B97A45" stroke="${ink}" stroke-width="1"/></g></g>`;
  else if (era === 9) front = `<g><path d="M${mx},${my + 2} V${my - 20}" stroke="${ink}" stroke-width="2.4"/><path d="M${mx - 6},${my + 2} h12" stroke="${ink}" stroke-width="3"/>
    <g class="hover"><circle cx="${mx}" cy="${my - 30}" r="7" fill="#2C2F5A" stroke="${ink}" stroke-width="1.6"/><ellipse cx="${mx}" cy="${my - 30}" rx="5" ry="3" fill="#FFE7A0"/><circle cx="${mx}" cy="${my - 30}" r="1.8" fill="#4B3F8F"/><circle cx="${mx}" cy="${my - 30}" r="13" fill="#9D7BFF" fill-opacity=".2"/></g></g>`;
  else if (era === 11) front = `<g><rect x="${mx - 7}" y="${my - 30}" width="14" height="32" rx="6" fill="#BFFBFF" fill-opacity=".5" stroke="${ink}" stroke-width="1.6"/><rect x="${mx - 5}" y="${my - 16}" width="10" height="16" rx="4" fill="#7DFF9A" class="rglow"/>
    <circle cx="${mx - 1}" cy="${my - 20}" r="1.8" fill="#E6FFF0" class="twinkle"/><circle cx="${mx + 2}" cy="${my - 25}" r="1.2" fill="#E6FFF0" class="twinkle"/><rect x="${mx - 8}" y="${my - 34}" width="16" height="5" rx="2" fill="#56627A" stroke="${ink}" stroke-width="1.2"/></g>`;
  else if (era === 12) front = `<g><rect x="${mx - 6}" y="${my - 20}" width="12" height="14" rx="3" fill="#B98A4A" stroke="${ink}" stroke-width="1.4"/><rect x="${mx - 5}" y="${my - 31}" width="10" height="10" rx="3" fill="#D9A866" stroke="${ink}" stroke-width="1.4"/>
    <circle cx="${mx - 2}" cy="${my - 26}" r="1.4" fill="#4FF3FF" class="rglow"/><circle cx="${mx + 2}" cy="${my - 26}" r="1.4" fill="#4FF3FF" class="rglow"/><path d="M${mx - 4},${my - 6} v8 M${mx + 4},${my - 6} v8" stroke="${ink}" stroke-width="3"/><path d="M${mx - 6},${my - 16} h-4 M${mx + 6},${my - 16} h4" stroke="${ink}" stroke-width="2.4"/></g>`;
  else if (era === 13) front = `<g><path d="M${mx - 5},${my + 2} h10 l-2,-26 h-6 Z" fill="#3A4258" stroke="${ink}" stroke-width="1.4"/>${[0, 1, 2].map(k => `<ellipse cx="${mx}" cy="${my - 8 - k * 7}" rx="${6 - k}" ry="2" fill="none" stroke="#D9834A" stroke-width="1.8"/>`).join('')}
    <circle cx="${mx}" cy="${my - 30}" r="4.4" fill="#B9E6FF" stroke="${ink}" stroke-width="1.2" class="rglow"/><path d="M${mx - 9},${my - 34} l4,2 -3,3 5,2 M${mx + 9},${my - 36} l-4,2 3,3 -5,2" stroke="#FFE15A" stroke-width="1.4" fill="none" class="spark"/></g>`;
  else if (era === 14) front = `<g><path d="M${mx - 5},${my + 2} L${mx},${my - 34} L${mx + 5},${my + 2} Z" fill="#E6F2FF" stroke="${ink}" stroke-width="1.6"/><path d="M${mx},${my - 34} L${mx + 5},${my + 2} L${mx + 1},${my + 2} Z" fill="#BFD6F0"/>
    ${['#FF8AD8', '#FFE15A', '#4FF3FF'].map((c, k) => `<path d="M${mx + 2},${my - 20} l${14 + k * 2},${-6 + k * 5}" stroke="${c}" stroke-width="1.8" opacity=".85"/>`).join('')}</g>`;
  else if (era === 15) front = `<g><path d="M${mx},${my + 2} V${my - 16}" stroke="${ink}" stroke-width="3"/><path d="M${mx - 8},${my - 16} Q${mx - 9},${my - 30} ${mx},${my - 32} Q${mx + 9},${my - 30} ${mx + 8},${my - 16} Z" fill="#F2C14E" stroke="${ink}" stroke-width="1.6"/>
    <path d="M${mx - 7},${my - 21} h14 M${mx - 6},${my - 26} h12" stroke="#B5781A" stroke-width="1.4"/><circle cx="${mx}" cy="${my - 18}" r="2.4" fill="#FFF4C8" class="rglow"/><circle cx="${mx}" cy="${my - 24}" r="16" fill="#FFE7A0" fill-opacity=".18"/></g>`;
  else front = `<g><path d="M${mx - 7},${my + 2} h14 v-8 h-14 Z" fill="#F2EEE4" stroke="${ink}" stroke-width="1.4"/><path d="M${mx - 3},${my - 6} V${my - 22} Q${mx},${my - 28} ${mx + 3},${my - 22} V${my - 6} Z" fill="#E6E2D6" stroke="${ink}" stroke-width="1.4"/>
    <circle cx="${mx}" cy="${my - 28}" r="3.4" fill="#E6E2D6" stroke="${ink}" stroke-width="1.2"/><circle cx="${mx + 5}" cy="${my - 22}" r="3" fill="#E8B23A" stroke="${ink}" stroke-width="1" class="rglow"/></g>`;
  const [px, py] = A(w - 0.05, 0.05), ph = 44;
  front = '';   // keep the village clean: no posts or pennants beside buildings, only the era's base plate
  if (false && ['town_hall', 'cottage', 'cottage_red', 'manor'].includes(g.dataset.b)) {
    const flag = era === 8 ? `<path class="flag" d="M${px},${py - ph + 1} q14,2 28,8 q-14,0 -28,4 Z" fill="${K.pen[0]}" stroke="${ink}" stroke-width="1.4"/>`
      : `<path class="flag" d="M${px},${py - ph + 1} h18 v12 l-9,-4 -9,4 Z" fill="${K.pen[0]}" stroke="${ink}" stroke-width="1.6" stroke-linejoin="round"/><circle cx="${px + 9}" cy="${py - ph + 6}" r="2.4" fill="${K.pen[1]}"/>`;
    front += `<path d="M${px},${py} V${py - ph}" stroke="${ink}" stroke-width="4"/><path d="M${px},${py} V${py - ph}" stroke="#E8B23A" stroke-width="2"/>${flag}`;
  }
  if (false && g.dataset.b === 'town_hall') {   // the era crown is gone: the Starvane on the roof is enough
    const bb = g.getBBox(), cx = bb.x + bb.width / 2 + 40, cy = bb.y + 40;
    let crown = '';
    if (era === 6 || era === 10) crown += `<path d="M${cx - 18},${cy + 4} l4,-16 8,10 6,-16 6,16 8,-10 4,16 Z" fill="#E8B23A" stroke="${ink}" stroke-width="2"/><circle cx="${cx}" cy="${cy - 4}" r="2.6" fill="#4FF3FF"/>`;
    if (era === 7) crown += `<g class="orbit2"><circle cx="${cx}" cy="${cy}" r="24" fill="none" stroke="${ink}" stroke-width="9" stroke-dasharray="5 5"/><circle cx="${cx}" cy="${cy}" r="24" fill="none" stroke="#FF8A3D" stroke-width="6" stroke-dasharray="5 5"/><circle cx="${cx}" cy="${cy}" r="18" fill="none" stroke="#8A93A6" stroke-width="4"/></g>`;
    if (era === 8) crown += `<g class="orbit2"><g transform="translate(${cx + 34},${cy})"><path d="M-12,0 Q0,8 12,0 Z" fill="#8A5A3A" stroke="${ink}" stroke-width="1.4"/><ellipse cx="0" cy="-10" rx="11" ry="7" fill="#F4F1E8" stroke="${ink}" stroke-width="1.4"/><path d="M-11,-10 h22" stroke="#3FA8D6" stroke-width="2"/></g></g>`;
    if (era === 9) { const pts = [[-26, 4], [-12, -10], [4, -4], [18, -14], [28, 2]]; crown += `<path d="M${pts.map(([a, b]) => `${cx + a},${cy + b}`).join(' L')}" fill="none" stroke="#9D7BFF" stroke-width="1.4" opacity=".8"/>` + pts.map(([a, b]) => `<circle cx="${cx + a}" cy="${cy + b}" r="2.6" fill="#FFE7A0" class="twinkle"/>`).join(''); }
    if (era === 10) crown += `<ellipse cx="${cx}" cy="${cy + 14}" rx="34" ry="10" fill="none" stroke="#FFE7A0" stroke-width="2.6" class="rglow"/><ellipse cx="${cx}" cy="${cy + 22}" rx="44" ry="13" fill="none" stroke="#E8B23A" stroke-width="2" stroke-dasharray="8 6" class="rglow"/>`;
    if (era === 11) crown += `<g class="orbit2"><circle cx="${cx}" cy="${cy}" r="22" fill="none" stroke="#7DFF9A" stroke-width="2" class="rglow"/><path d="M${cx},${cy - 20} L${cx + 17},${cy + 10} H${cx - 17} Z M${cx},${cy + 20} L${cx - 17},${cy - 10} H${cx + 17} Z" fill="none" stroke="#7DFF9A" stroke-width="1.8"/></g>`;
    if (era === 12) crown += `<g class="orbit2"><circle cx="${cx - 12}" cy="${cy}" r="14" fill="none" stroke="${ink}" stroke-width="8" stroke-dasharray="4 3.4"/><circle cx="${cx - 12}" cy="${cy}" r="14" fill="none" stroke="#D9A866" stroke-width="5" stroke-dasharray="4 3.4"/></g>
      <g class="orbit2" style="animation-direction:reverse"><circle cx="${cx + 13}" cy="${cy - 6}" r="10" fill="none" stroke="${ink}" stroke-width="7" stroke-dasharray="3.4 3"/><circle cx="${cx + 13}" cy="${cy - 6}" r="10" fill="none" stroke="#4FF3FF" stroke-width="4" stroke-dasharray="3.4 3"/></g>`;
    if (era === 13) crown += `<path d="M${cx - 28},${cy} q0,-14 14,-14 q4,-12 18,-8 q14,-4 18,10 q10,4 6,12 Z" fill="#5A6680" stroke="${ink}" stroke-width="2"/><path d="M${cx - 6},${cy + 2} l-6,12 h7 l-5,12" stroke="#FFE15A" stroke-width="2.6" fill="none" class="spark"/><path d="M${cx + 12},${cy + 2} l-4,9 h5 l-3,8" stroke="#B9E6FF" stroke-width="2" fill="none" class="spark"/>`;
    if (era === 14) crown += `<ellipse cx="${cx}" cy="${cy}" rx="30" ry="9" fill="none" stroke="#BFD6F0" stroke-width="1.6"/><circle cx="${cx}" cy="${cy}" r="6" fill="#FFE15A" stroke="${ink}" stroke-width="1.4"/>
      <g class="orbit2"><circle cx="${cx + 30}" cy="${cy}" r="4" fill="#4FF3FF" stroke="${ink}" stroke-width="1.2"/><circle cx="${cx - 30}" cy="${cy}" r="3.4" fill="#FF8AD8" stroke="${ink}" stroke-width="1.2"/></g>`;
    if (era === 15) crown += `<circle cx="${cx}" cy="${cy}" r="14" fill="#FFE15A" stroke="${ink}" stroke-width="2"/><g class="orbit2">${Array.from({ length: 10 }, (_, k) => { const a = k * Math.PI / 5; return `<path d="M${cx + Math.cos(a) * 19},${cy + Math.sin(a) * 19} L${cx + Math.cos(a) * 29},${cy + Math.sin(a) * 29}" stroke="#F2C14E" stroke-width="3" stroke-linecap="round"/>`; }).join('')}</g>`;
    front += `<g class="hover">${crown}</g>`;
  }
  const mk = (html, cls) => { const e = document.createElementNS(NS, 'g'); e.setAttribute('class', 'edress ' + cls); e.innerHTML = html; return e; };
  g.insertBefore(mk(back, 'eback'), g.firstChild); g.appendChild(mk(front, 'efront'));
}

/* ---------- quests ---------- */
const quests = () => [
  { id: 'c', icon: 'coin', t: tr('quests.q_collect', { n: 5 }), p: Math.min(S.collected, 5), n: 5, rw: [{ k: 'gold', n: 300 }, { k: 'xp', n: 10 }] },
  { id: 'u', icon: 'hammer', t: tr('quests.q_upgrade'), p: Math.min(S.upgraded, 1), n: 1, rw: [{ k: 'gold', n: 400 }, { k: 'xp', n: 15 }] },
  { id: 'd', icon: 'board', t: tr('quests.q_deliver'), p: Math.min(S.delivered, 1), n: 1, rw: [{ k: 'supplies', n: 200 }, { k: 'gem', n: 1 }] },
  { id: 'b', icon: 'people', t: tr('quests.q_boost', { n: 3 }), p: 0, n: 3, rw: [{ k: 'bolt', n: 1 }, { k: 'xp', n: 20 }] },
];
/* Daily requests: medium tasks, new every day. Finish ALL of them to earn one vault tool. */
const DAILY_POOL = [{ k: 'collect', n: 15, icon: 'coin' }, { k: 'bake', n: 5, icon: 'bread' }, { k: 'deliver', n: 3, icon: 'board' },
  { k: 'clear', n: 3, icon: 'hammer' }, { k: 'sell', n: 4, icon: 'market' }, { k: 'upgrade', n: 2, icon: 'star' }];
const today = () => { const d = new Date(); return `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`; };
function ensureDaily() {
  if (S.daily.day === today()) return;
  const pool = DAILY_POOL.slice().sort(() => Math.random() - .5).slice(0, 4);
  S.daily = { day: today(), claimed: false, tasks: pool.map(t => ({ k: t.k, n: t.n + Math.floor((S.era - 1) / 2), p: 0 })) };
}
const dailyDone = () => S.daily.tasks.length && S.daily.tasks.every(t => t.p >= t.n);
function dailyBump(k, a = 1) {
  evEarn(k, a);
  ensureDaily(); const t = S.daily.tasks.find(x => x.k === k); if (!t || t.p >= t.n) return;
  t.p = Math.min(t.n, t.p + a);
  if (dailyDone() && !S.daily.claimed) setTimeout(() => toast(tr('daily.all_done'), 'gold'), 900);
  if ($('#p-quests').classList.contains('on')) renderQuests();
}
function dailyHTML() {
  ensureDaily();
  const mid = new Date(); mid.setHours(24, 0, 0, 0);
  const rows = S.daily.tasks.map(t => { const d = DAILY_POOL.find(x => x.k === t.k);
    return `<div class="q dq">${ICON(d.icon)}<div class="qt">${tr('daily.t_' + t.k, { n: t.n })}<div class="qbar"><i style="width:${t.p / t.n * 100}%"></i></div></div>${t.p >= t.n ? '<span class="done">✔</span>' : `<b>${t.p}/${t.n}</b>`}</div>`; }).join('');
  const foot = S.daily.claimed ? `<span class="done">✔ ${tr('daily.claimed')}</span>`
    : dailyDone() ? `<button class="btn gold" id="dclaim"><span class="t3">${tr('daily.claim')}</span></button>` : `<span class="lockd2">${ICON('lock')}</span>`;
  return `<div class="daily"><div class="dh"><b class="t3">${tr('daily.title')}</b><small>⏱ ${tr('daily.resets', { t: fmtT((mid - Date.now()) / 1000) })}</small></div>${rows}
    <div class="dfoot"><span class="dtools">${PART_KEYS.map(k => ICON(k)).join('')}</span><span class="dtxt">${tr('daily.reward', { n: S.daily.tasks.length })}</span>${foot}</div></div>
    <h3 class="qsub t3">${tr('quests.title')}</h3>`;
}
function renderQuests() {
  $('#qlist').innerHTML = dailyHTML() + quests().map(q => `<div class="q">${ICON(q.icon)}<div class="qt">${q.t}<div class="qbar"><i style="width:${q.p / q.n * 100}%"></i></div>${rwChips(q.rw)}</div>
    ${S.claimed[q.id] ? `<span class="done">✔ ${tr('quests.collected')}</span>` : q.p >= q.n ? `<button class="btn" data-claim="${q.id}"><span class="t3">${tr('ui.collect')}</span></button>` : `<b>${q.p}/${q.n}</b>`}</div>`).join('');
  $$('[data-claim]').forEach(b => b.onclick = () => {
    const q = quests().find(x => x.id === b.dataset.claim); S.claimed[q.id] = 1; q.rw.forEach(grant); q.rw.forEach(r => { if (r.k === 'gold' || r.k === 'gem') flyReward(r.k); else if (r.k === 'sup' || r.k === 'supplies') flyReward('supplies'); });
    toast(q.rw.map(r => r.k === 'xp' ? `+${r.n} XP` : `+${nf(r.n)} ${r.k === 'gem' ? '💎' : tr('resources.' + (r.k === 'gold' ? 'gold' : 'supplies'))}`).join('  '), 'gold');
    render(); renderQuests();
  });
  const dc = $('#dclaim');
  if (dc) dc.onclick = () => { if (!dailyDone() || S.daily.claimed) return; const k = randPart(); S.daily.claimed = true; evEarn('daily'); addPart(k); if (rDone('s8_scouts')) addPart(randPart()); if (rDone('s15_feastday')) S.gem += 5; gainXP(30);
    toast(tr('daily.got', { item: tr('vault.' + k) }), 'gold'); render(); renderQuests(); };
  render();
}
/* ---------- gifts ---------- */
function giftName(g) { return g.from === '@alliance' ? tr('gifts.alliance') : g.from === '@daily' ? tr('gifts.daily') : g.from === '@crate' ? tr('gifts.crate') : g.from; }
function giftLabel(g) { return g.k === 'gold' ? tr('resources.gold') : g.k === 'supplies' ? tr('resources.supplies') : g.k === 'gem' ? tr('resources.stargems') : PARTS[g.k] ? tr('vault.' + g.k) : tr('goods.' + g.k); }
function renderGifts() {
  $('#glist').innerHTML = GIFTS.length ? GIFTS.map((g, i) => `<div class="gift" data-gi="${i}"><div class="ava t3" style="background:${g.col}">${g.from[0] === '@' ? (g.from === '@daily' ? '★' : g.from === '@crate' ? '?' : '⚑') : g.from[0]}</div>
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
const itemHTML = (g, n, have) => `<span data-g="${g}" class="it ${have !== undefined && have < n ? 'miss' : ''}">${ICON(GOOD_ICON[g] || 'lock')}<b>${have !== undefined ? nf(have) + '/' : '×'}${nf(n)}</b></span>`;
function renderStorage() {
  const used = storeUsed();
  $('#capbar').style.width = Math.min(100, used / capB() * 100) + '%'; $('#captxt').textContent = `${nf(used)} / ${nf(capB())}`;
  $('#capsplit').innerHTML = tr('storage.split', { a: nf(S.cap.store), b: nf(10 * ghBonus()), c: nf(20 * (S.era - 1)) });
  const card = (g, n) => `<div class="good" data-g="${g}">${ICON(GOOD_ICON[g])}<span class="gc t3">${nf(n)}</span><div class="gn">${tr('goods.' + g)}</div></div>`;
  const rlocked = g => `<div class="good locked">${ICON(GOOD_ICON[g])}${ICON('lock').replace('<svg', '<svg class="lk"')}<div class="gn">${tr('goods.' + g)}</div><span class="era t3">${tr('research.short')}</span></div>`;
  const locked = (g, era) => `<div class="good locked">${ICON(GOOD_ICON[g])}${ICON('lock').replace('<svg', '<svg class="lk"')}<div class="gn">${tr('goods.' + g)}</div><span class="era t3">${tr('ui.locked_era', { n: era })}</span></div>`;
  const nd = storeNeed(S.storeLvl), ready = PART_KEYS.every(k => S.parts[k] >= nd.parts[k]);
  $('#supg').innerHTML = `<div class="mvault"><div class="mvh t3">✦ ${tr('vault.title')}</div><div class="mvrow">${PART_KEYS.map(k => `<span class="mvi ${S.parts[k] >= partCap() ? 'full' : ''}">${ICON(k)}<b>${nf(S.parts[k])}</b><small>/${nf(partCap())}</small></span>`).join('')}</div><small class="mvn">${tr('vault.note')}</small></div><div class="uph"><span>${ICON('barn')}<b>${tr('storage.upgrade')}</b></span><small>${tr('storage.next', { a: nf(capB()), b: nf(nd.cap + capB() - S.cap.store) })}</small></div>
    <div class="parts">${PART_KEYS.map(k => { const have = S.parts[k], need = nd.parts[k], miss = have < need;
      return `<div class="part ${miss ? 'miss' : 'ok'}">${ICON(k)}<div class="pc t3">${have}/${need}</div><div class="gn">${tr('vault.' + k)}</div>
        ${miss ? `<button class="btn gold mini" data-part="${k}">${ICON('gem')}<span class="t3">${PARTS[k]}</span></button>` : '<div class="okm">✔</div>'}</div>`; }).join('')}</div>
    <div class="row" style="margin-top:10px"><button class="btn" id="sup-go" ${ready ? '' : 'disabled'}><span class="t3">${tr('storage.upgrade')}</span></button></div><div class="note">${tr('storage.tools_only')}</div>`;
  $$('[data-part]').forEach(b => b.onclick = () => buyPart(b.dataset.part, () => renderStorage()));
  $('#sup-go').onclick = () => {
    if (!PART_KEYS.every(k => S.parts[k] >= nd.parts[k])) { toast(tr('storage.missing'), 'red'); return; }
    PART_KEYS.forEach(k => S.parts[k] -= nd.parts[k]); S.cap.store = nd.cap; S.storeLvl++; gainXP(25);
    toast(tr('storage.upgraded', { n: nf(nd.cap) }), 'gold'); render(); renderStorage();
  };
  setTimeout(() => {
    const f = $('#k-fill'), x = $('#k-exp');
    if (f) f.onclick = () => buyKnow(kcap() - S.knowledge, renderStorage);
    if (x) x.onclick = () => { const c = KN.expand[S.kbuy]; if (S.gem < c) { toast(tr('ui.not_enough_gems'), 'red'); return; }
      S.gem -= c; S.kbuy++; toast(tr('knowledge.expanded', { n: kcap() }), 'gold'); render(); renderStorage(); };
  });
  $('#slist').innerHTML =
    `<div class="sec">${tr('storage.harvest')}</div><div class="goods">${HARVEST.map(g => goodOK(g) ? card(g, S.store[g] || 0) : rlocked(g)).join('')}</div>` +
    `<div class="sec">${tr('storage.crafted')}</div><div class="goods">${CRAFTED.map(g => goodOK(g) ? card(g, S.store[g] || 0) : rlocked(g)).join('')}</div>` +
    (S.cls || Object.keys(CL.goods).some(g => S.store[g] > 0) ? `<div class="sec">${tr('callings.storage')}</div><div class="goods">${Object.keys(CL.goods).filter(g => classOf(g) === S.cls || S.store[g] > 0).map(g => goodOK(g) || S.store[g] > 0 ? card(g, S.store[g] || 0) : rlocked(g)).join('')}</div>` : '') +
    `<div class="sec">${tr('resources.knowledge')}</div><div class="kn">${ICON('book')}<div class="kt"><div class="cap" style="margin:0"><div class="qbar"><i style="width:${S.knowledge / kcap() * 100}%"></i></div><b>${S.knowledge} / ${kcap()}</b></div>
      <small>${tr('knowledge.hint')}</small>
      <div class="row" style="justify-content:flex-start;margin-top:8px">
        <button class="btn gold mini" id="k-fill" ${S.knowledge >= kcap() ? 'disabled' : ''}><span class="t3">${tr('knowledge.refill')}</span>${ICON('gem')}<span class="t3">${KNOW_GEM * Math.max(1, kcap() - S.knowledge)}</span></button>
        ${S.kbuy < KN.expand.length ? `<button class="btn blue mini" id="k-exp"><span class="t3">${tr('knowledge.expand')}</span>${ICON('gem')}<span class="t3">${KN.expand[S.kbuy]}</span></button>` : `<span class="t3">${tr('knowledge.maxed')}</span>`}
      </div></div></div>` +
    '';
}
let curSt = 'bakery';
/* Crafting stations: building, the research that adds a 2nd slot (+25% speed), and the button verb. */
const STX = {
  bakery: { b: 'bakery', up: 'r_oven', v: 'craft.bake' }, loom: { b: 'loom', v: 'craft.spin' },
  still: { b: 'rootbrew_still', up: 'e2_coils', v: 'craft.brew' }, weaver: { b: 'weavers_hall', v: 'craft.weave' },
  smelter: { b: 'aether_smelter', v: 'craft.smelt' }, smith: { b: 'runesmith', up: 'e3_anvil', v: 'craft.forge' },
  dairy: { b: 'creamery', up: 'e4_cellar', v: 'craft.churn' }, smoke: { b: 'smokehouse', v: 'craft.smoke' },
  shield: { b: 'shieldwright', v: 'craft.craft' }, dock: { b: 'skyship_dock', up: 'e5_keel', v: 'craft.rig' },
  jewel: { b: 'jewelers_hall', up: 'e6_cutters', v: 'craft.craft' }, mead: { b: 'royal_meadhall', v: 'craft.brew' },
  foundry: { b: 'guild_foundry', up: 'e7_pistons', v: 'craft.forge' }, clock: { b: 'clockwright', v: 'craft.craft' },
  sail: { b: 'sailmakers_loft', v: 'craft.weave' }, yard: { b: 'skyship_yard', up: 'e8_drydock', v: 'craft.build' },
  alchemy: { b: 'alchemist_tower', up: 'e9_lenses', v: 'craft.brew' }, scribe: { b: 'scriptorium', v: 'craft.write' },
  mason: { b: 'royal_mason', up: 'e10_guilds', v: 'craft.carve' }, court: { b: 'court_workshop', v: 'craft.craft' },
  refine: { b: 'aether_refinery', up: 'e11_pressure', v: 'craft.refine' },
  transmute: { b: 'transmuter', v: 'craft.transmute' },
  circuit: { b: 'runecircuit_lab', up: 'e12_microrunes', v: 'craft.build' },
  golem: { b: 'golem_foundry', v: 'craft.build' },
  capacitor: { b: 'capacitor_hall', up: 'e13_superconduct', v: 'craft.charge' },
  thunder: { b: 'thunder_forge', v: 'craft.forge' },
  glass: { b: 'rune_glassworks', up: 'e14_furnace', v: 'craft.craft' },
  orrery: { b: 'orrery_workshop', v: 'craft.build' },
  gmead: { b: 'golden_meadery', up: 'e15_cellars', v: 'craft.brew' },
  mint: { b: 'rune_mint', v: 'craft.mint' },
  hangar: { b: 'raider_hangar', up: 'e16_rigging', v: 'craft.build' },
  arsenal: { b: 'corsair_arsenal', v: 'craft.forge' },
  citadel: { b: 'citadel_works', up: 'e17_cranes', v: 'craft.build' },
  lapidary: { b: 'dragonglass_lapidary', v: 'craft.craft' },
  saddle: { b: 'saddlery', up: 'e18_tannery', v: 'craft.craft' },
  barracks: { b: 'rider_barracks', v: 'craft.forge' },
  hatch: { b: 'dragon_hatchery', up: 'e19_warmth', v: 'craft.hatch' },
  dforge: { b: 'dragonforge', v: 'craft.forge' },
  resonate: { b: 'crystal_resonator', up: 'e20_tuning', v: 'craft.tune' },
  sanctum: { b: 'crystal_sanctum', v: 'craft.craft' },
};
/* ---------- the five Callings (player classes) ----------
   Shared game for everyone, plus a class chain: per Age a producer and a workshop, and a new class good every era.
   Class recipes use the pseudo-research 'e<era>_calling', which counts as done once you have a Calling and reach that era. */
const CL = %CALLINGS%;
const CLASS_KEYS = Object.keys(CL.classes);
const classOf = g => CL.goods[g] && CL.goods[g].cls;
for (const [g, d] of Object.entries(CL.goods)) { GOOD_ICON[g] = 'c_' + g; GOOD_REQ[g] = `e${d.era}_calling`; }
for (const r of CL.recipes) RECIPES.push(r);
for (const r of RECIPES) for (const g in r.need) if (r.need[g] >= 3) r.need[g]--;   // recipes ask for a bit less (3 → 2, 4 → 3 …)
for (const c of Object.values(CL.classes)) c.ages.forEach((a, i) => { STX[a.st] = { b: a.lab, up: `e${i * 5 + 3}_calling`, v: 'craft.' + c.verb }; });
const STATIONS = Object.keys(STX), ST_BLD = Object.fromEntries(STATIONS.map(k => [k, STX[k].b]));
const ST_NAME = Object.fromEntries(STATIONS.map(k => [k, 'buildings.' + STX[k].b + '.name']));
const slotsOf = st => (STX[st].up && rDone(STX[st].up) ? 2 : 1) + (st === 'bakery' && rDone('s12_ovens') ? 1 : 0);
/* Upgrading a crafting building makes it 5% faster per level (up to 50%). */
const stationLvlMul = lvl => Math.max(0.5, Math.pow(0.95, Math.max(0, lvl - 1)));
const speedOf = st => (STX[st].up && rDone(STX[st].up) ? 0.75 : 1) * (rDone('s7_bellows') ? 0.9 : 1) * stationLvlMul(+(stationEl(st) || { dataset: { lvl: 1 } }).dataset.lvl || 1);
const jobsOf = st => S.jobs.filter(j => j.st === st);
const STAR_AT = [25, 100, 500];
const stars = k => STAR_AT.filter(n => (S.mastery[k] || 0) >= n).length;
const starHTML = k => `<span class="mstars" title="${S.mastery[k] || 0}">${[0, 1, 2].map(i => `<i class="${i < stars(k) ? 'on' : ''}">★</i>`).join('')}</span>`;
const craftSecs = r => r.t * speedOf(r.st) * TS.craft * (relic('ember') ? 0.95 : 1) * (rDone('s19_breath') ? 0.9 : 1);
document.addEventListener('click', e => { const b = e.target.closest('[data-jfin]'); if (!b) return; e.stopPropagation();
  const j = S.jobs[+b.dataset.jfin]; if (!j) return; const c = gemCost((j.end - Date.now()) / 1000);
  if (S.gem < c) { toast(tr('ui.not_enough_gems'), 'red'); return; } S.gem -= c; j.end = Date.now(); play('coin'); craftTick(); render(); renderCraft(); });
function openCraft(st) { curSt = st; $('#craft-title').textContent = tr(ST_NAME[st]); openPanel('craft'); }
function renderCraft() {
  const st = curSt, jobs = jobsOf(st), slots = slotsOf(st), free = jobs.length < slots;
  const head = `<div class="slotsbar">${Array.from({ length: slots }, (_, k) => { const j = jobs[k]; if (!j) return `<span class="oslot">${tr('craft.free_slot')}</span>`;
    const r = RECIPES[j.i]; return `<span class="oslot busy">${ICON(GOOD_ICON[r.out])}<b data-jend="${j.end}">${fmtT((j.end - Date.now()) / 1000)}</b><button class="jfin" data-jfin="${S.jobs.indexOf(j)}">${ICON('gem')}<span class="t3">${gemCost((j.end - Date.now()) / 1000)}</span></button></span>`; }).join('')}
    ${queueOf(st).map((i, q) => `<span class="oslot queued qslot">${ICON(GOOD_ICON[RECIPES[i].out])}<b>${tr('craft.next')}</b><button class="qx" data-unq="${q}">✕</button></span>`).join('')}
    ${STX[st].up && !rDone(STX[st].up) ? `<small>${tr('craft.more_slots_any', { name: tr('research.t.' + STX[st].up + '.name') })}</small>` : ''}</div>`;
  $('#clist').innerHTML = head + RECIPES.map((r, i) => {
    if (r.st !== st) return '';
    if (r.req && !rDone(r.req)) return `<div class="rec locked"><div class="ing">${Object.entries(r.need).map(([g, n]) => itemHTML(g, n)).join('')}</div><span class="arrow">➜</span>${itemHTML(r.out, 1)}
      <div class="rn">${tr('goods.' + r.out)}<small>🔒 ${tr('research.needs', { name: tr('research.t.' + r.req + '.name') })}</small></div></div>`;
    const ok = Object.entries(r.need).every(([g, n]) => (S.store[g] || 0) >= n);
    return `<div class="rec"><div class="ing">${Object.entries(r.need).map(([g, n]) => itemHTML(g, n, S.store[g] || 0)).join('')}</div><span class="arrow">➜</span>${itemHTML(r.out, 1)}
      <div class="rn">${tr('goods.' + r.out)} ${starHTML(r.out)}<small>⏱ ${fmtT(craftSecs(r))} · ${ICON('coin')}${nf(basePrice(r.out, 1))}</small></div>
      <button class="btn ${free ? '' : 'blue'}" data-bake="${i}" ${ok && (free || queueOf(st).length < QMAX) ? '' : 'disabled'}><span class="t3">${free ? tr(STX[st].v) : tr('craft.queue')}</span></button></div>`;
  }).join('') + `<div class="note dark">${tr('craft.mastery_hint')}</div>`;
  $$('[data-bake]').forEach(b => b.onclick = () => bake(+b.dataset.bake));
  $$('[data-unq]').forEach(b => b.onclick = e => { e.stopPropagation(); const i = queueOf(st).splice(+b.dataset.unq, 1)[0]; for (const [g, n] of Object.entries(RECIPES[i].need)) S.store[g] = (S.store[g] || 0) + n; render(); renderCraft(); });
}
const QMAX = 3;
const queueOf = st => ((S.queue = S.queue || {})[st] = S.queue[st] || []);
function bake(i) {
  const r = RECIPES[i];
  if (jobsOf(r.st).length >= slotsOf(r.st)) {   // all slots busy: line it up instead
    if (queueOf(r.st).length >= QMAX) { toast(tr('craft.queue_full'), 'red'); return; }
    if (!Object.entries(r.need).every(([g, n]) => (S.store[g] || 0) >= n)) return;
    for (const [g, n] of Object.entries(r.need)) S.store[g] -= n;
    queueOf(r.st).push(i); toast(tr('craft.queued', { item: tr('goods.' + r.out) }), 'gold'); play('click'); render(); renderCraft(); return;
  }
  if (!Object.entries(r.need).every(([g, n]) => (S.store[g] || 0) >= n)) return;
  for (const [g, n] of Object.entries(r.need)) S.store[g] -= n;
  toast(tr('craft.started', { item: tr('goods.' + r.out) }), 'gold');
  tutFlag.bake = true; runOven(i, Date.now() + craftSecs(r) * 1000); if (r.st === 'bakery') dailyBump('bake'); render(); renderCraft();
}
function runOven(i, end) { const st = RECIPES[i].st, g = stationEl(st); S.hb = S.hb || {};
  if (g && S.hb[g.dataset.id]) { end = Date.now() + (end - Date.now()) * 0.9; delete S.hb[g.dataset.id]; }   // a friend's help
  S.jobs.push({ st, i, end }); craftTick(); }
function stationEl(st) { return $(`.bld[data-b=${ST_BLD[st]}]`); }
function craftTick() {
  const now = Date.now(); if (typeof stationStates === 'function') setTimeout(stationStates, 0);
  for (const st of STATIONS) {
    const g = stationEl(st), jobs = jobsOf(st).sort((a, b) => a.end - b.end);
    let chip = $(`#chip-${st}`);
    if (!g) { if (chip) chip.remove(); continue; }
    const bb = wbox(g);
    for (const j of jobs.filter(j => j.end <= now)) {
      S.jobs.splice(S.jobs.indexOf(j), 1);
      const r = RECIPES[j.i], k = $$(`.bubble[data-once][data-st=${st}]`).length;
      if (roomFor(r.out, 1)) { S.store[r.out] = (S.store[r.out] || 0) + 1; gainXP(10); addMastery(r.out); maybeCrate(0.04); S.collected++;
        toast('+1 ' + tr('goods.' + r.out) + ' → ' + tr('ui.storage'), 'gold'); play('goods'); render(); if ($('#p-craft').classList.contains('on')) renderCraft(); continue; }
      const b = document.createElementNS(NS, 'g'); b.setAttribute('class', 'bubble'); b.dataset.res = r.out; b.dataset.amt = 1; b.dataset.once = 1; b.dataset.st = st;
      b.setAttribute('transform', `translate(${bb.x + bb.width / 2 + k * 34},${bb.y + 6})`);
      b.innerHTML = `<g class="b-in"><path d="M0,10 L-7,-2 H7 Z" fill="#FFF" stroke="#1E1A26" stroke-width="3" stroke-linejoin="round"/><circle cy="-24" r="25" fill="#FFF8D0" stroke="#1E1A26" stroke-width="3.4"/><circle cy="-24" r="19" fill="#FFE98A"/><use href="#i-${GOOD_ICON[r.out]}" x="-17" y="-41" width="34" height="34"/></g>`;
      $('#bubbles').appendChild(b); bindBubble(b); gainXP(10); addMastery(r.out); maybeCrate(0.04);
      if (rDone('s11_luck') && Math.random() < 0.1) { S.store[r.out] = (S.store[r.out] || 0) + 1; toast(tr('craft.double', { item: tr('goods.' + r.out) }), 'gold'); }
      if (rDone('s13_rods') && Math.random() < 0.02) { const pk = randPart(); addPart(pk); toast(tr('daily.got', { item: tr('vault.' + pk) }), 'gold'); }
      render(); if ($('#p-craft').classList.contains('on')) renderCraft();
    }
    const freed = jobs.filter(j => j.end <= now).map(j => j.end).sort((a, b) => a - b);
    let more = false;
    while (jobsOf(st).length < slotsOf(st) && queueOf(st).length) {
      const i = queueOf(st).shift(), start = freed.length ? freed.shift() : now, end = start + craftSecs(RECIPES[i]) * 1000;
      S.jobs.push({ st, i, end }); if (end <= now) more = true;
    }
    if (more) { setTimeout(craftTick, 0); }
    const left = jobsOf(st);
    if (!left.length) { if (chip) chip.remove(); continue; }
    const j = left.sort((a, b) => a.end - b.end)[0], r = RECIPES[j.i], t = Math.max(0, (j.end - now) / 1000), tot = craftSecs(r);
    if (!chip) { chip = document.createElementNS(NS, 'g'); chip.id = `chip-${st}`; chip.setAttribute('class', 'chip');
      chip.innerHTML = `<rect x="-48" y="-18" width="96" height="34" rx="12" fill="#1E1A26" stroke="#F6C64A" stroke-width="3"/><rect x="-40" y="6" width="80" height="5" rx="2" fill="#5A3A22"/><rect class="pb" x="-40" y="6" width="0" height="5" rx="2" fill="#FFC93C"/><use x="-44" y="-16" width="24" height="24"/><text x="8" y="2" text-anchor="middle" font-size="16" fill="#fff" font-family="Lilita One"></text>`;
      $('#chips').appendChild(chip); }
    chip.setAttribute('transform', chipAt(g, -6));
    chip.querySelector('use').setAttribute('href', `#i-${GOOD_ICON[r.out]}`);
    chip.querySelector('text').textContent = fmtT(t) + (left.length > 1 ? ` ×${left.length}` : '');
    chip.querySelector('.pb').setAttribute('width', Math.max(0, (tot - t) / tot) * 80);
  }
  if ($('#p-craft').classList.contains('on')) $$('[data-jend]').forEach(e => e.textContent = fmtT((+e.dataset.jend - now) / 1000));
}
setInterval(craftTick, 1000);
function addMastery(k) {
  const before = stars(k); S.mastery[k] = (S.mastery[k] || 0) + 1; const after = stars(k);
  if (after > before) {
    const rw = [{ k: 'gold', n: 300 }, { k: 'gold', n: 1200 }, { k: 'gem', n: 2 }][after - 1]; grant(rw);
    setTimeout(() => toast(tr('mastery.star', { item: tr('goods.' + k), n: after }) + '  ' + rwText(rw), 'gold'), 700);
  }
}
const rwText = r => r.k === 'xp' ? `+${r.n} XP` : `+${nf(r.n)} ` + (r.k === 'gem' ? '💎' : r.k === 'gold' ? tr('resources.gold') : r.k === 'supplies' ? tr('resources.supplies') : PARTS[r.k] ? tr('vault.' + r.k) : tr('goods.' + r.k));
/* Mystery crates: rare surprise drops from crafting and orders. They land in the gift inbox. */
function maybeCrate(chance) {
  if (Math.random() >= chance * (rDone('s6_luck') ? 2 : 1)) return;
  const pool = [{ k: 'gold', n: 500 }, { k: 'supplies', n: 200 }, { k: 'gem', n: 1 }, { k: 'gold', n: 800 }, { k: 'flour', n: 6 }];
  const r = pool[Math.random() * pool.length | 0]; GIFTS.push({ from: '@crate', col: '#7B45E0', ...r });
  setTimeout(() => toast(tr('gifts.crate_found'), 'gold'), 1400); render();
}
/* The Calling's patron wants class goods and pays far more than the Jarl. */
function newPatron() {
  const mine = Object.entries(CL.goods).filter(([g, d]) => d.cls === S.cls && goodOK(g) && d.era >= S.era - 4);
  if (!mine.length) return null;
  const pick = mine.sort(() => Math.random() - 0.5).slice(0, Math.random() < 0.5 ? 1 : 2), need = {};
  for (const [g, d] of pick) need[g] = d.raw ? 6 + (Math.random() * 6 | 0) : 1 + (Math.random() * 2 | 0);
  const value = Object.entries(need).reduce((a, [g, n]) => a + PRICE[g] * n, 0);
  return { need, gold: Math.round(value * 2 / 10) * 10, xp: Math.max(20, Math.round(value / 25)), gem: Math.random() < 0.06 ? 1 + (Math.random() < 0.25 ? 1 : 0) : 0 };
}
function patronHTML() {
  if (!S.cls) return `<div class="ord patron none"><div class="pport">${PORTRAITS.none}</div><div class="pinfo"><b>${tr('callings.patron_none')}</b></div><button class="btn gold" id="opick"><span class="t3">${tr('callings.choose')}</span></button></div>`;
  if (!S.patron) S.patron = newPatron();
  const o = S.patron, c = CL.classes[S.cls];
  if (!o) return '';
  const ok = Object.entries(o.need).every(([g, n]) => (S.store[g] || 0) >= n), pay = Math.round(o.gold * (S.cls === 'healer' ? 1.25 : 1));
  return `<div class="ord patron" style="--pc:${c.col};--pd:${c.dark}"><div class="pport">${PORTRAITS[S.cls]}</div><div class="pinfo"><b class="pname">${tr('callings.' + S.cls + '.patron')}</b>
    <div class="ing">${Object.entries(o.need).map(([g, n]) => itemHTML(g, n, S.store[g] || 0)).join('')}</div></div>
    <div class="rn"><div class="rw">${ICON('coin')}${nf(pay)} ${o.gem ? ICON('gem') + o.gem : ''}</div><small>+${o.xp} XP</small>
    <button class="btn gold" id="pdeliver" ${ok ? '' : 'disabled'}><span class="t3">${tr('orders.deliver')}</span></button></div></div>`;
}
function deliverPatron() {
  const o = S.patron; if (!o || !Object.entries(o.need).every(([g, n]) => (S.store[g] || 0) >= n)) return;
  for (const [g, n] of Object.entries(o.need)) S.store[g] -= n;
  const pay = Math.round(o.gold * (S.cls === 'healer' ? 1.25 : 1));
  S.gold = Math.min(capG(), S.gold + pay); S.gem += o.gem || 0; gainXP(o.xp); S.delivered++; dailyBump('deliver');
  toast(tr('callings.patron_paid', { gold: nf(pay) }), 'gold'); flyReward('gold', 10); if (o.gem) setTimeout(() => flyReward('gem', 4), 250); play('done');
  S.patron = newPatron(); render(); renderOrders();
}
function renderOrders() {
  $('#olist').innerHTML = patronHTML() + orders.map((o, i) => {
    const ok = Object.entries(o.need).every(([g, n]) => (S.store[g] || 0) >= n);
    return `<div class="ord"><div class="ing">${Object.entries(o.need).map(([g, n]) => itemHTML(g, n, S.store[g] || 0)).join('')}</div><span class="arrow">➜</span>
      <div class="rn">${o.part ? `<span class="hardtag t3">${tr('orders.hard')}</span>` : ''}<div class="rw">${ICON('coin')}${nf(o.gold)} ${o.gem ? ICON('gem') + o.gem : ''}${o.part ? ICON('vlock') + '1' : ''}</div><small>+${o.xp} XP</small></div>
      <button class="btn gold" data-deliver="${i}" ${ok ? '' : 'disabled'}><span class="t3">${tr('orders.deliver')}</span></button></div>`;
  }).join('');
  $$('[data-deliver]').forEach(b => b.onclick = () => deliver(+b.dataset.deliver));
  if ($('#pdeliver')) $('#pdeliver').onclick = deliverPatron;
  if ($('#opick')) $('#opick').onclick = () => { closePanels(); openCalling(); };
}
function deliver(i) {
  const o = orders[i], bonus = (rDone('s3_haggle') ? 1.1 : 1) * (rDone('s8_couriers') ? 1.1 : 1);
  for (const [g, n] of Object.entries(o.need)) S.store[g] -= n;
  const pay = Math.round(o.gold * bonus * (relic('prism') ? 1.05 : 1) * (rDone('s18_couriers') ? 1.1 : 1) * (S.cls === 'trader' ? 1.1 : 1));
  S.gold = Math.min(capG(), S.gold + pay); S.gem += o.gem || 0; gainXP(Math.round(o.xp * (rDone('s5_feasts') ? 1.25 : 1))); S.delivered++; dailyBump('deliver'); maybeCrate(0.06);
  toast(tr('orders.done', { gold: nf(pay) }), 'gold'); flyReward('gold', 8); if (o.gem) setTimeout(() => flyReward('gem', 4), 250);
  if (o.part) { const k = randPart(); addPart(k); setTimeout(() => toast(tr('daily.got', { item: tr('vault.' + k) }), 'gold'), 1200); }
  const have = orders.map(x => JSON.stringify(x.need)); const pool = ORDER_POOL.filter(p => orderOK(p) && !have.includes(JSON.stringify(p.need))); orders[i] = { ...pickOrder(pool) };
  render(); renderOrders(); renderQuests();
}

/* ---------- shop ---------- */
const PACKS = [['handful', 100, '1,99'], ['pouch', 275, '4,99'], ['chest', 600, '9,99'], ['vault', 1300, '19,99'], ['hoard', 3500, '49,99'], ['treasury', 7500, '99,99']];
function buyPart(k, after) {
  if (S.gem < PARTS[k]) { toast(tr('ui.not_enough_gems'), 'red'); return; }
  if (S.parts[k] >= partCap()) { toast(tr('vault.full', { n: nf(partCap()) }), 'red'); return; }
  S.gem -= PARTS[k]; addPart(k); toast(`+1 ${tr('vault.' + k)}`, 'gold'); render(); after && after();
}
function renderShop() {
  $('#vparts').innerHTML = PART_KEYS.map(k => `<div class="part">${ICON(k)}<div class="pc t3">${S.parts[k]}</div><div class="gn">${tr('vault.' + k)}</div>
    <button class="btn gold mini" data-sbuy="${k}">${ICON('gem')}<span class="t3">${PARTS[k]}</span></button></div>`).join('');
  $$('[data-sbuy]').forEach(b => b.onclick = () => buyPart(b.dataset.sbuy, renderShop));
  $('#packs').innerHTML = PACKS.map(([k, n, p], i) => `<div class="pack ${i > 3 ? 'big' : ''}">${i === 2 ? `<span class="tag t3">${tr('shop.best_value')}</span>` : ''}
    <div class="pn">${tr('shop.packs.' + k)}</div>${ICON('gem')}<div class="pa t3">${nf(n)}</div>
    <button class="btn" data-buy><span class="t3">${lang === 'en' ? '€' + p.replace(',', '.') : p + ' €'}</span></button></div>`).join('') + `<p class="legal" style="grid-column:1/-1">${tr('shop.legal')} <a href="/terms.html" target="_blank">${tr('legal.terms')}</a></p>`;
  $$('[data-buy]').forEach((b, i) => b.onclick = async () => {
    if (MODE !== 'server' || !CFG.pay) { toast(tr('shop.payments_soon')); return; }
    if (!profile || profile.provider === 'guest') { toast(tr('shop.need_account'), 'red'); return; }
    const [k, n, p] = PACKS[i], price = lang === 'en' ? '€' + p.replace(',', '.') : p + ' €';
    $('#buybox').innerHTML = `<div class="buyrow">${ICON('gem')}<div><b class="bn">${nf(n)} ${tr('resources.stargems')}</b><div>${tr('shop.packs.' + k)} · <b>${price}</b></div></div></div>
      <label class="waiver"><input type="checkbox" id="waiver"><span>${tr('shop.waiver')} <a href="/terms.html" target="_blank">${tr('legal.terms')}</a></span></label>
      <button class="btn go big" id="paygo" disabled><span class="t3">${tr('shop.pay', { p: price })}</span></button>`;
    openPanel('buy');
    $('#waiver').onchange = e => { $('#paygo').disabled = !e.target.checked; };
    $('#paygo').onclick = async () => {
      $('#paygo').disabled = true; await saveNow();
      const r = await api('/api/pay/checkout', { pack: k, lang, consent: true }).catch(() => ({ status: 0, data: {} }));
      if (r.status === 200 && r.data.url) location.href = r.data.url; else { $('#paygo').disabled = false; toast(errText(r.data.error || 'server'), 'red'); }
    };
  });
}

/* ---------- pan & zoom ---------- */
if (matchMedia('(pointer:coarse)').matches || 'ontouchstart' in window && navigator.maxTouchPoints > 0) { document.body.classList.add('touch'); try { if (localStorage.getItem('sv_fx') !== 'full') document.body.classList.add('lowfx'); } catch (e) {} }
const W = $('#world'); let vb = { x: -960, y: -640, w: 1920, h: 1280 }; const base = { ...vb };
/* The SVG holds thousands of shapes; redrawing it on every finger move is what makes phones stutter.
   While a gesture runs, the last drawn picture is only moved and scaled as one layer (cheap on the GPU),
   and the real viewBox is committed when the finger pauses or lifts. */
let shownVB = { ...vb }, camT = 0, camLast = 0;
/* The world is drawn a bit larger than the screen (a margin of OV on every side), so while a finger moves the picture
   the land just outside the screen is already there: panning shows real land at once instead of empty sky.
   The full redraw only happens when the finger stops or lifts, or when a gesture reaches the edge of the drawn margin. */
const OV = document.body.classList.contains('touch') ? 0.35 : 0.2;
let scr = null;
function sizeWorld() {
  const sw = innerWidth, sh = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--apph')) || innerHeight;
  scr = { left: 0, top: 0, width: sw, height: sh };
  W.classList.add('ovs');
  Object.assign(W.style, { left: -OV * sw + 'px', top: -OV * sh + 'px', width: sw * (1 + 2 * OV) + 'px', height: sh * (1 + 2 * OV) + 'px', transformOrigin: `${OV * sw}px ${OV * sh}px` });
}
const box = () => scr || (sizeWorld(), scr);
const fitOf = v => { const r = box(), s = Math.max(r.width / v.w, r.height / v.h); return { s, ox: (r.width - v.w * s) / 2, oy: (r.height - v.h * s) / 2 }; };
const drawnVB = v => { const r = box(), s = fitOf(v).s, mx = OV * r.width / s, my = OV * r.height / s; return `${v.x - mx} ${v.y - my} ${v.w + 2 * mx} ${v.h + 2 * my}`; };
const applyVB = () => { clearTimeout(camT); camLast = performance.now(); shownVB = { ...vb }; W.setAttribute('viewBox', drawnVB(vb)); W.style.transform = '';
  if (!pts.size) document.body.classList.remove('cammove'); };
function previewVB() {
  const a = fitOf(shownVB), b = fitOf(vb), k = b.s / a.s, r = box();
  const tx = b.ox - k * a.ox + (shownVB.x - vb.x) * b.s, ty = b.oy - k * a.oy + (shownVB.y - vb.y) * b.s;
  // still inside the drawn margin? (the drawn picture spans -OV..1+OV of the screen before the move)
  const inside = tx - k * OV * r.width <= 1 && tx + k * (1 + OV) * r.width >= r.width - 1 && ty - k * OV * r.height <= 1 && ty + k * (1 + OV) * r.height >= r.height - 1;
  if (!inside || k > 2.4) { applyVB(); return; }
  W.style.transform = `translate3d(${tx}px,${ty}px,0) scale(${k})`; document.body.classList.add('cammove');
  clearTimeout(camT); camT = setTimeout(applyVB, pts.size ? 320 : 120);
}
const scale = () => fitOf(vb).s;
const pts = new Map(); let dragged = false, start = null, pinch = null;
W.addEventListener('pointerdown', e => { pts.set(e.pointerId, { x: e.clientX, y: e.clientY }); dragged = false; start = { x: e.clientX, y: e.clientY, vb: { ...vb } };
  if (pts.size === 2) { const [a, b] = [...pts.values()], r = box(), f = fitOf(vb), mx = (a.x + b.x) / 2 - r.left, my = (a.y + b.y) / 2 - r.top;
    pinch = { d: Math.hypot(a.x - b.x, a.y - b.y), vb: { ...vb }, wx: vb.x + (mx - f.ox) / f.s, wy: vb.y + (my - f.oy) / f.s }; } });
W.addEventListener('pointermove', e => {
  if (!pts.has(e.pointerId)) return; pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
  if (pts.size === 2 && pinch) {  // zoom around the point between the two fingers, and let two fingers pan too
    const [a, b] = [...pts.values()], r = box(), nw = Math.min(base.w * 2, Math.max(base.w * 0.45, pinch.vb.w * pinch.d / Math.max(20, Math.hypot(a.x - b.x, a.y - b.y)))), nh = nw * base.h / base.w;
    const t = fitOf({ w: nw, h: nh }), mx = (a.x + b.x) / 2 - r.left, my = (a.y + b.y) / 2 - r.top;
    vb = { w: nw, h: nh, x: clampX(pinch.wx - (mx - t.ox) / t.s, nw), y: clampY(pinch.wy - (my - t.oy) / t.s, nh) }; previewVB(); dragged = true; return; }
  const dx = e.clientX - start.x, dy = e.clientY - start.y;
  if (Math.hypot(dx, dy) > 6) { dragged = true; W.classList.add('drag'); }
  if (dragged) { const s = scale(); vb.x = clampX(start.vb.x - dx / s); vb.y = clampY(start.vb.y - dy / s); previewVB(); }
});
const end = e => { pts.delete(e.pointerId); if (pts.size < 2) pinch = null;
  // one finger left after a pinch: keep panning from where that finger is now (not from where it first touched), so the view doesn't jump
  if (pts.size === 1) { const [p] = [...pts.values()]; start = { x: p.x, y: p.y, vb: { ...vb } }; dragged = true; } W.classList.remove('drag'); if (W.style.transform) applyVB(); else if (!pts.size) document.body.classList.remove('cammove'); setTimeout(() => dragged = false, 0); };
W.addEventListener('pointerup', end); W.addEventListener('pointercancel', end);
W.addEventListener('wheel', e => { e.preventDefault(); zoomTo({ ...vb }, e.deltaY > 0 ? 1.1 : 0.9, true); }, { passive: false });
function zoomTo(from, f, preview) {
  const nw = Math.min(base.w * 2, Math.max(base.w * 0.45, from.w * f)), nh = nw * base.h / base.w;
  const cx = from.x + from.w / 2, cy = from.y + from.h / 2;
  vb = { x: clampX(cx - nw / 2, nw), y: clampY(cy - nh / 2, nh), w: nw, h: nh }; preview ? previewVB() : applyVB();
}
function clampX(x, w = vb.w) { return w >= 2600 ? -w / 2 : Math.max(-1300, Math.min(1300 - w, x)); }
function clampY(y, h = vb.h) { return h >= 1800 ? -h / 2 + 60 : Math.max(-900, Math.min(900 - h, y)); }
function fit() { const r = box(), asp = r.width / r.height; vb = { ...base }; applyVB(); if (asp < 1) zoomTo({ ...base, y: base.y + 120 }, Math.min(2, 860 / (base.h * asp))); }
let lastAsp = box().width / box().height; applyVB();
if (window.visualViewport) visualViewport.addEventListener('resize', () => { setTimeout(() => { scr = null; sizeWorld(); applyVB(); }, 60); });
addEventListener('resize', () => { scr = null; sizeWorld(); applyVB(); const a = box().width / box().height; if ((a < 1) !== (lastAsp < 1)) fit(); lastAsp = a; });

/* ---------- build menu, placing & moving ---------- */
const BUILD = %BUILD%, BUBTPL = %BUBTPL%, ROADS = %ROADS%, ISL = %ISLAND_N%;
/* Ages: every 5 eras the core buildings are redrawn (Age II = pale stone, blue slate, gold trim, towers). */
const AGEART = %AGEART%;
const ageOf = era => Math.ceil(era / 5);
function artOf(key) { const a = ageOf(S.era); for (let k = a; k >= 2; k--) if (AGEART[k] && AGEART[k][key]) return AGEART[k][key]; return null; }
function swapArt(g) {
  const a = artOf(g.dataset.n), age = String(ageOf(S.era));
  if (!a || g.dataset.age === age) return;
  g.innerHTML = a.art; g.dataset.age = age; g.dataset.ax = 0; g.dataset.ay = 0; g.dataset.bh = a.bh; setPos(g);
  const b = bubbleOf(g);
  if (b) { const [x, y] = PI(+g.dataset.w / 2, +g.dataset.d / 2, a.bh); b.dataset.ox = x; b.dataset.oy = y; placeBubble(g); }
  decorate(g);
}
function applyAge() { document.body.dataset.age = ageOf(S.era); $$('.obj').forEach(swapArt); ageFx(); }
/* Age III+: floating rune pylons around the island's edge, linked by energy beams. */
function ageFx() {
  const old = $('#agefx'); if (old) old.remove();
  if (ageOf(S.era) < 3) return;
  const g = document.createElementNS(NS, 'g'); g.id = 'agefx';
  const pts = [[-1.4, -1.4], [15.4, -1.4], [-1.4, 15.4]].map(([a, b]) => PI(a, b, 0));
  const top = pts.map(([x, y]) => [x, y - 96]);
  const a4 = ageOf(S.era) >= 4, glow = a4 ? '#FF8A2A' : '#4FF3FF', body = a4 ? '#4A4058' : '#7F8EA6', tip = a4 ? '#FFD27A' : '#BFFBFF';
  let h = `<path d="M${top[1][0]},${top[1][1]} L${top[0][0]},${top[0][1]} L${top[2][0]},${top[2][1]}" fill="none" stroke="${glow}" stroke-width="2.4" stroke-dasharray="10 8" opacity=".55" class="ring rglow"/>`;
  for (const [x, y] of pts) h += `<g class="hover"><ellipse cx="${x}" cy="${y - 4}" rx="16" ry="5" fill="${glow}" fill-opacity=".25"/>
    <path d="M${x - 9},${y - 20} L${x - 5},${y - 84} L${x},${y - 92} L${x + 5},${y - 84} L${x + 9},${y - 20} L${x},${y - 12} Z" fill="${body}" stroke="#1E1A26" stroke-width="2"/>
    <path d="M${x},${y - 88} V${y - 18}" stroke="${glow}" stroke-width="2" class="rglow"/><circle cx="${x}" cy="${y - 96}" r="7" fill="${tip}" stroke="#1E1A26" stroke-width="1.6" class="rglow"/></g>`;
  g.innerHTML = h; $('#colony').insertBefore(g, $('#colony').firstChild);
}
/* Age IV reward: Ember, the clan's young dragon. Every few minutes it flies to a tree, rock or bush and burns it
   away for free (the usual clearing rewards drop), then circles the Great Hall. */
let dragonBusy = false;
function dragonTick() {
  if (ageOf(S.era) < 4 || !loaded) { const d0 = $('#dragon'); if (d0) d0.remove(); return; }
  let d = $('#dragon');
  if (!d) { d = document.createElementNS(NS, 'g'); d.id = 'dragon';
    d.innerHTML = `<g class="dfly"><g class="bob"><ellipse cx="0" cy="60" rx="18" ry="5" fill="#000" opacity=".12"/>
      <path class="dwing" d="M-4,-6 L-34,-40 L-28,-18 L-46,-22 L-30,-6 L-40,2 Z" fill="#8A1A2E" stroke="#1E1A26" stroke-width="2" stroke-linejoin="round"/>
      <path d="M-18,6 Q-20,-10 -2,-12 Q16,-12 20,0 Q24,10 36,8 Q28,18 16,14 Q4,18 -18,6 Z" fill="#D8344A" stroke="#1E1A26" stroke-width="2.2"/>
      <path d="M-16,0 Q-28,-14 -38,-12 L-46,-6 L-36,-2 Q-26,0 -12,6 Z" fill="#D8344A" stroke="#1E1A26" stroke-width="2"/>
      <path d="M-38,-12 l-2,-8 6,6 Z M-32,-12 l2,-8 3,7 Z" fill="#E8B23A" stroke="#1E1A26" stroke-width="1.2"/><circle cx="-38" cy="-8" r="1.8" fill="#FF8A2A"/>
      <path class="dwing" d="M2,-8 L26,-46 L24,-22 L44,-30 L32,-10 L44,-6 L10,2 Z" fill="#B0243A" stroke="#1E1A26" stroke-width="2" stroke-linejoin="round"/>
      <path d="M-6,-10 l3,-4 3,4 3,-4 3,4" stroke="#E8B23A" stroke-width="2" fill="none"/>
      <g class="dfire"><path d="M-46,-6 Q-70,0 -84,18 Q-66,12 -56,20 Q-62,6 -46,-2 Z" fill="#FF8A2A" stroke="#1E1A26" stroke-width="1.6"/><path d="M-50,-4 Q-64,4 -72,14 Q-60,10 -54,14 Z" fill="#FFE15A"/></g></g></g>`;
    $('#chips').appendChild(d); const [x, y] = PI(8, 8, 200); d.style.transform = `translate(${x}px,${y}px)`; }
  if (dragonBusy || document.hidden) return;
  if (Math.random() < 0.6) { const [x, y] = PI(3 + Math.random() * 12, 3 + Math.random() * 12, 170 + Math.random() * 40); d.style.transform = `translate(${x}px,${y}px)`; return; }
  const targets = $$('.obj[data-nat]').filter(g => !ups.has(g) && inLand(+g.dataset.gx + 0.5, +g.dataset.gy + 0.5));
  if (!targets.length) return;
  const g = targets[Math.random() * targets.length | 0], [x, y] = PI(+g.dataset.gx + 0.5, +g.dataset.gy + 0.5, 0);
  dragonBusy = true; d.style.transform = `translate(${x + 70}px,${y - 60}px)`;
  setTimeout(() => { d.classList.add('breath'); play('build');
    setTimeout(() => { d.classList.remove('breath'); if (g.isConnected && !ups.has(g)) { const r = g.getBoundingClientRect(); burst(r.left + r.width / 2, r.top + r.height / 2); finishClear(g); scheduleTrails(); }
      dragonBusy = false; }, 1400); }, 3200);
}
setInterval(dragonTick, FAST ? 4000 : 30000);
/* Age III reward: the Courier Raven flies to ready Runecoin and Starsteel bubbles and collects them for you. */
let droneBusy = false, droneN = 0;
function droneTick() {
  if (!rDone('s12_drones') && droneN++ % 2) return;   // without Wisp Swarm the raven works every other tick
  if (ageOf(S.era) < 3 || !document.body.classList.contains('loaded') || droneBusy) { const d0 = $('#drone'); if (d0 && ageOf(S.era) < 3) d0.remove(); return; }
  let d = $('#drone');
  if (!d) { d = document.createElementNS(NS, 'g'); d.id = 'drone';
    d.innerHTML = `<g class="bob"><ellipse cx="0" cy="34" rx="14" ry="4" fill="#4FF3FF" fill-opacity=".25"/><path d="M-26,-6 h52" stroke="#1E1A26" stroke-width="3"/><ellipse cx="-24" cy="-8" rx="10" ry="3" fill="#BFFBFF" fill-opacity=".7" class="rotor"/><ellipse cx="24" cy="-8" rx="10" ry="3" fill="#BFFBFF" fill-opacity=".7" class="rotor"/>
      <path d="M-14,0 Q-14,-10 0,-10 Q14,-10 14,0 L10,10 H-10 Z" fill="#B9C6D6" stroke="#1E1A26" stroke-width="2"/><circle cx="0" cy="0" r="4.4" fill="#4FF3FF" stroke="#1E1A26" stroke-width="1.4" class="rglow"/><path d="M-6,10 L-10,18 M6,10 L10,18" stroke="#1E1A26" stroke-width="2"/></g>`;
    $('#chips').appendChild(d); const [x, y] = PI(8, 8, 180); d.style.transform = `translate(${x}px,${y}px)`; }
  const b = $$('.bubble:not(.pop):not([data-once])').find(e => e.dataset.res === 'gold' || e.dataset.res === 'supplies');
  if (!b) { const [x, y] = PI(4 + Math.random() * 10, 4 + Math.random() * 10, 160); d.style.transform = `translate(${x}px,${y}px)`; return; }
  const m = b.transform.baseVal.consolidate().matrix;
  droneBusy = true; d.style.transform = `translate(${m.e}px,${m.f - 70}px)`;
  setTimeout(() => { if (!b.classList.contains('pop')) collect(b); droneBusy = false; }, 1300);
}
setInterval(droneTick, 12000);
const TABS = ['calling', 'homes', 'producers', 'happiness', 'storage', 'decor', 'land'];
let btab = 'homes', place = null, newId = 0;
const NS = 'http://www.w3.org/2000/svg';
const PI = (gx, gy, z = 0) => [(gx - gy) * 32, (gx + gy) * 16 - z];
const keyOf = g => g.dataset.b || g.dataset.n;
const owned = key => $$('.obj').filter(g => keyOf(g) === key).length;
const limitOf = def => Object.values(STORE_BLD).includes(def.key) ? 1 : def.cls ? (def.key.endsWith('_farm') ? 2 : 1) : S.era > 1 ? def.lim[2] + Math.ceil((S.era - 1) / 3) : def.lim[Math.max(1, Math.min(3, ghStep())) - 1];   // +1 every few eras
function objRect(g) { return { gx: +g.dataset.gx, gy: +g.dataset.gy, w: +g.dataset.w, d: +g.dataset.d }; }
function placeBubble(g) {
  const b = bubbleOf(g); if (!b) return;
  if (b.dataset.ox === undefined) { const m = b.transform.baseVal.consolidate().matrix; b.dataset.ox = m.e; b.dataset.oy = m.f; }
  const [x, y] = PI(+g.dataset.gx, +g.dataset.gy), [ax, ay] = PI(+g.dataset.ax, +g.dataset.ay);
  b.setAttribute('transform', `translate(${+b.dataset.ox + x - ax},${+b.dataset.oy + y - ay})`);
}
function setPos(g) {   // move an object's baked art to its current grid position
  const [ax, ay] = PI(+g.dataset.ax, +g.dataset.ay), [x, y] = PI(+g.dataset.gx, +g.dataset.gy);
  g.setAttribute('transform', `translate(${x - ax},${y - ay})`);
}
/* ---------- a living island ----------
   Paths: only the player lays them (free, from the Build menu); nothing is added automatically.
   Walkers: villagers (and a sky-fox) wander the paths. Their clothes change with the Age. */
const LIFE = { trails: new Set(), road: new Set(), walkers: [], age: 0, tT: 0 };
const onPath = k => LIFE.road.has(k);
function scheduleTrails() { clearTimeout(LIFE.tT); LIFE.tT = setTimeout(recomputeTrails, 250); }
function recomputeTrails() {
  const c = charm(); if (c !== charmCache) { charmCache = c; $$('.bld').forEach(syncBubble); }
  const t = $('#trails'); if (t) t.remove();
}
function cobble(x, y) {      // one cobblestone path tile (same look as the village's first road)
  const pt = (u, v) => PI(x + u, y + v, 1).map(n => n.toFixed(1)).join(',');
  let s = `<polygon points="${pt(0, 0)} ${pt(1, 0)} ${pt(1, 1)} ${pt(0, 1)}" fill="#D8C9A8"/>`;
  let h = (x * 73856093 ^ y * 19349663) >>> 0; const rnd = () => (h = (h * 1103515245 + 12345) >>> 0) / 4294967296;
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {
    const [cx, cy] = PI(x + (i + .5) / 4 + (rnd() - .5) * .08, y + (j + .5) / 4 + (rnd() - .5) * .08, 1), l = Math.round(196 + rnd() * 30);
    s += `<ellipse cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" rx="6.2" ry="3.3" fill="rgb(${l},${l - 14},${l - 40})" stroke="#8C7F64" stroke-width=".8"/>`;
  }
  return s;
}
function drawPaths() {
  if (!Array.isArray(S.paths)) S.paths = ROADS.map(([x, y]) => [x, y]);   // older saves: the village's first road becomes the player's own path
  LIFE.road = new Set(S.paths.map(([x, y]) => x + ',' + y));
  let g = $('#roads'); if (!g) { g = document.createElementNS(NS, 'g'); g.id = 'roads'; $('#colony').insertBefore(g, $('#colony .obj')); }
  g.innerHTML = S.paths.map(([x, y]) => cobble(x, y)).join('');
}
function randomPathCell() { const all = [...LIFE.road]; if (!all.length) { const h = $('.bld[data-b=town_hall]'); return h ? [+h.dataset.gx + 2, +h.dataset.gy + 3] : [9, 9]; } return all[Math.random() * all.length | 0].split(',').map(Number); }
const WK_LOOK = {
  1: [['#2F63D6', '#E9C46A'], ['#D8342F', '#8A5A3A'], ['#3E9A4A', '#F2D27A'], ['#8A5AC8', '#5B3A26']],
  2: [['#1F3E9E', '#F2C14E'], ['#B0243A', '#F2C14E'], ['#F4F1EA', '#2F63D6'], ['#6B2F9E', '#F2C14E']],
  3: [['#3A4458', '#4FF3FF'], ['#2C6E7A', '#9FF7FF'], ['#5A4A78', '#4FF3FF'], ['#384A3E', '#7CFFB0']],
  4: [['#B0243A', '#E8B23A'], ['#2E2838', '#E8B23A'], ['#2F9F7F', '#E8B23A'], ['#5A1E26', '#FF8A2A']] };
function walkerArt(i, age) {
  const ink = '#1E1A26';
  if (i === 0) return `<ellipse cy="1" rx="9" ry="2.6" fill="#0003"/><g class="wk-b"><rect class="lg1" x="-6" y="-6" width="2.6" height="6" rx="1.2" fill="#C2541E"/><rect class="lg2" x="3" y="-6" width="2.6" height="6" rx="1.2" fill="#C2541E"/>
    <path d="M10,-9 q10,-4 9,-14 q-6,6 -11,8 Z" fill="#F28A2E" stroke="${ink}" stroke-width="1.3"/><path d="M17,-21 l2,-3 1,4 Z" fill="#FFF"/>
    <ellipse cx="2" cy="-8" rx="9" ry="5" fill="#F28A2E" stroke="${ink}" stroke-width="1.3"/><circle cx="-8" cy="-12" r="4.6" fill="#F28A2E" stroke="${ink}" stroke-width="1.3"/>
    <path d="M-11,-15 l-1,-5 3,3 Z M-7,-16 l1,-5 2,4 Z" fill="#F28A2E" stroke="${ink}" stroke-width="1"/><path d="M-12.5,-11 q2,2 4,1" fill="#FFF"/><circle cx="-9" cy="-13" r=".9" fill="${ink}"/>
    <circle cx="-8" cy="-12" r="9" fill="#4FF3FF" opacity=".14" class="wk-lan"/></g>`;
  const [tun, acc] = (WK_LOOK[age] || WK_LOOK[4])[i % 4], kid = i === 3, sc = kid ? .78 : 1, beard = i % 2 === 1;
  const hat = age >= 4 ? `<path d="M-5.6,-23 A5.6,5.6 0 0 1 5.6,-23 Z" fill="#4A4058" stroke="${ink}" stroke-width="1.2"/><path d="M-5,-25 q-5,-2 -6,-9 q3,4 6,5 M5,-25 q5,-2 6,-9 q-3,4 -6,5" fill="#E8B23A" stroke="${ink}" stroke-width=".8"/>`
    : age === 3 ? `<path d="M-5.6,-23 A5.6,5.6 0 0 1 5.6,-23 Z" fill="#7E8A9E" stroke="${ink}" stroke-width="1.2"/><rect x="-4.5" y="-24" width="9" height="1.8" rx=".9" fill="${acc}" class="rglow"/>`
    : age === 2 ? `<path d="M-5.6,-23 A5.6,5.6 0 0 1 5.6,-23 Z" fill="#F2C14E" stroke="${ink}" stroke-width="1.2"/><circle cy="-29" r="1.4" fill="#D8342F"/>`
    : i % 2 ? `<path d="M-5.6,-23 A5.6,5.6 0 0 1 5.6,-23 Z" fill="#A9B3C2" stroke="${ink}" stroke-width="1.2"/><path d="M-5,-24 q-4,-1 -4,-6 M5,-24 q4,-1 4,-6" stroke="#F3E7C9" stroke-width="2" fill="none" stroke-linecap="round"/>`
    : `<path d="M-5,-23 q0,-6 5,-6 q5,0 5,6 l1,6 -2,-3 Z" fill="${acc === '#E9C46A' ? '#E9A23B' : '#7A4A2A'}" stroke="${ink}" stroke-width="1.1"/>`;
  const carry = [`<circle cx="6.5" cy="-14" r="4.2" fill="#C9A46A" stroke="${ink}" stroke-width="1.2"/><path d="M5,-18 l3,-2" stroke="${ink}" stroke-width="1.2"/>`,
    `<rect x="3" y="-18" width="8" height="7" rx="1.2" fill="#A86E3C" stroke="${ink}" stroke-width="1.2"/><path d="M3,-14.5 h8" stroke="${ink}" stroke-width=".9"/>`, '', ''][i % 4];
  return `<ellipse cy="1" rx="7" ry="2.4" fill="#0003"/><g transform="scale(${sc})"><g class="wk-b">
    <rect class="lg1" x="-4" y="-8.5" width="3.2" height="8.5" rx="1.4" fill="#3B2A20" stroke="${ink}" stroke-width=".9"/><rect class="lg2" x=".8" y="-8.5" width="3.2" height="8.5" rx="1.4" fill="#3B2A20" stroke="${ink}" stroke-width=".9"/>
    <path d="M-6.4,-7 Q-7.4,-18.5 0,-19.5 Q7.4,-18.5 6.4,-7 Z" fill="${tun}" stroke="${ink}" stroke-width="1.4"/><rect x="-6.4" y="-11.5" width="12.8" height="2" fill="${age === 1 ? '#5B3A26' : acc}"/>
    <circle cy="-23" r="5.2" fill="#F2C9A0" stroke="${ink}" stroke-width="1.3"/>${beard ? `<path d="M-4,-21.5 Q0,-14 4,-21.5 Z" fill="${age === 3 ? '#C9D2E0' : '#C9772E'}" stroke="${ink}" stroke-width=".9"/>` : ''}
    <circle cx="-2" cy="-23.5" r=".8" fill="${ink}"/>${hat}${carry}
    <g class="wk-lan"><path d="M-7,-13 v-4" stroke="${ink}" stroke-width="1"/><circle cx="-7" cy="-11" r="2.2" fill="#FFE7A0" stroke="${ink}" stroke-width=".8"/><circle cx="-7" cy="-11" r="8" fill="#FFE7A0" opacity=".3"/></g></g></g>`;
}
function placeWalker(w, c, prev) {
  w.prev = prev || w.c; w.c = c;
  const [x, y] = PI(c[0] + 0.5, c[1] + 0.5, 1), dep = c[0] + c[1] + (prev ? Math.max(0, prev[0] + prev[1] - c[0] - c[1]) : 0) + 1.2;
  const next = $$('.obj').find(o => (+o.dataset.gx) + (+o.dataset.gy) + (+o.dataset.w) + (+o.dataset.d) > dep);
  w.g.style.transition = 'none'; $('#colony').insertBefore(w.g, next || $('#bubbles')); void w.g.getBBox();
  if (!prev) { w.g.style.transform = `translate(${x}px,${y}px)`; return; }
  const [px] = PI(prev[0] + 0.5, prev[1] + 0.5, 1); w.g.querySelector('.wk-in').setAttribute('transform', x < px ? '' : 'scale(-1,1)');
  requestAnimationFrame(() => { w.g.style.transition = `transform ${w.sp}s linear`; w.g.style.transform = `translate(${x}px,${y}px)`; });
}
function walkStep(w) {
  if (!w.g.isConnected) return;
  let t = w.sp * 1000;
  if (!document.hidden && !place) {
    const [x, y] = w.c, nb = [[1, 0], [-1, 0], [0, 1], [0, -1]].map(([dx, dy]) => [x + dx, y + dy]).filter(([a, b]) => onPath(a + ',' + b));
    const fwd = nb.filter(([a, b]) => !(w.prev && a === w.prev[0] && b === w.prev[1]));
    if (Math.random() < 0.06 || !nb.length) { w.g.classList.add('stop'); t = 1500 + Math.random() * 2500; }
    else { w.g.classList.remove('stop'); const pick = (fwd.length ? fwd : nb)[Math.random() * (fwd.length || nb.length) | 0]; placeWalker(w, pick, w.c); }
  }
  w.t = setTimeout(() => walkStep(w), t);
}
function spawnWalkers() {
  LIFE.walkers.forEach(w => { clearTimeout(w.t); w.g.remove(); }); LIFE.walkers = [];
  const age = ageOf(S.era), n = document.body.classList.contains('lowfx') ? 2 : 4 + age;
  LIFE.age = age;
  for (let i = 0; i < n; i++) {
    const g = document.createElementNS(NS, 'g'); g.setAttribute('class', 'walker');
    g.innerHTML = `<g class="wk-in">${walkerArt(i === 0 ? 0 : 1 + (i - 1) % 4 , age)}</g>`;
    const w = { g, sp: i === 0 ? 0.9 : 1.5 + Math.random() * 0.5, c: randomPathCell() };
    LIFE.walkers.push(w); placeWalker(w, w.c); w.t = setTimeout(() => walkStep(w), 400 + i * 300);
  }
}
/* What a crafting station shows while it works: smoke (kitchens, brewers), sparks (forges, smiths) or rising rune motes (workshops). */
const WORK_FX = { smoke: ['bakery', 'rootbrew_still', 'creamery', 'smokehouse', 'royal_meadhall', 'golden_meadery', 'alchemist_tower'],
  motes: ['loom', 'weavers_hall', 'sailmakers_loft', 'scriptorium', 'court_workshop', 'runecircuit_lab', 'orrery_workshop'] };
function artBox(g) {
  let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
  for (const c of g.children) { if (c.matches('.edress,.lvdeco,.life,.scaf,.wfx,.zzz')) continue; const b = c.getBBox(); if (!b.width) continue;
    x0 = Math.min(x0, b.x); y0 = Math.min(y0, b.y); x1 = Math.max(x1, b.x + b.width); y1 = Math.max(y1, b.y + b.height); }
  return x0 > x1 ? g.getBBox() : { x: x0, y: y0, width: x1 - x0, height: y1 - y0 };
}
function addLife(g) {
  g.querySelectorAll(':scope > .wfx, :scope > .zzz').forEach(e => e.remove());
  if (!STATIONS.some(st => ST_BLD[st] === g.dataset.b)) return;
  const b = artBox(g), k = g.dataset.b, cx = b.x + b.width * 0.5, top = b.y + b.height * 0.22;
  let fx;
  if (WORK_FX.smoke.includes(k)) fx = `<g class="smoke"><circle cx="${cx + 16}" cy="${top}" r="7" fill="#EEF1F6" opacity=".8"/><circle cx="${cx + 16}" cy="${top}" r="8" fill="#EEF1F6" opacity=".7"/><circle cx="${cx + 16}" cy="${top}" r="9" fill="#EEF1F6" opacity=".6"/></g>`;
  else if (WORK_FX.motes.includes(k)) fx = [-12, 4, 16].map((d, i) => `<circle class="mote" style="--dx:${(i - 1) * 6}px" cx="${cx + d}" cy="${top + 10}" r="2.6" fill="#9FF7FF"/>`).join('');
  else { const sy = b.y + b.height * 0.55; fx = [-8, 6, 0, 12].map((d, i) => `<circle class="sp" style="--dx:${(i % 2 ? 1 : -1) * (6 + i * 3)}px" cx="${cx + d}" cy="${sy}" r="2" fill="${i % 2 ? '#FFD23F' : '#FF8A2A'}"/>`).join(''); }
  const mk = (cls, h) => { const e = document.createElementNS(NS, 'g'); e.setAttribute('class', cls); e.innerHTML = h; g.appendChild(e); };
  mk('wfx', fx);
  mk('zzz', `<text x="${b.x + b.width * 0.72}" y="${b.y + 8}">Z</text><text x="${b.x + b.width * 0.72 + 10}" y="${b.y - 2}">z</text><text x="${b.x + b.width * 0.72 + 18}" y="${b.y - 10}">z</text>`);
}
function stationStates() {
  const now = Date.now();
  for (const st of STATIONS) { const g = stationEl(st); if (!g) continue;
    const busy = S.jobs.some(j => j.st === st && j.end > now), ready = $(`.bubble[data-once][data-st=${st}]`);
    g.classList.toggle('busy', busy); g.classList.toggle('idle', !busy && !ready && !ups.has(g) && +g.dataset.lvl > 0); }
}
/* Scaffolding with a hammering worker while something is built or upgraded (just the worker with a pick when clearing). */
function scaffold(g, kind) {
  const old = g.querySelector(':scope > .scaf'); if (old) old.remove();
  const ax = +g.dataset.ax, ay = +g.dataset.ay, w = +g.dataset.w, d = +g.dataset.d, A = (u, v, z = 0) => PI(ax + u, ay + v, z), ink = '#1E1A26';
  const H = kind === 'build' ? 54 + w * 10 : 40 + w * 8, wood = '#B07A45', dk = '#7A4E2A';
  const ln = (p, q, sw = 3.2, c = wood) => `<path d="M${p[0]},${p[1]} L${q[0]},${q[1]}" stroke="${ink}" stroke-width="${sw + 2}" stroke-linecap="round"/><path d="M${p[0]},${p[1]} L${q[0]},${q[1]}" stroke="${c}" stroke-width="${sw}" stroke-linecap="round"/>`;
  let h = '';
  if (kind !== 'clear') {
    const corners = [[w + 0.05, 0.05], [w + 0.05, d + 0.05], [0.05, d + 0.05]];
    for (const z of [H * 0.48, H * 0.95]) { h += ln(A(...corners[0], z), A(...corners[1], z), 3, dk) + ln(A(...corners[1], z), A(...corners[2], z), 3, dk); }
    h += ln(A(...corners[0], 0), A(...corners[1], H * 0.48), 2, dk) + ln(A(...corners[1], 0), A(...corners[2], H * 0.48), 2, dk);
    for (const c of corners) h += ln(A(...c, 0), A(...c, H + 6));
    const p1 = A(w + 0.05, d * 0.15, H * 0.48), p2 = A(w + 0.05, d + 0.05, H * 0.48), p3 = A(0.15, d + 0.05, H * 0.48);
    h += `<path d="M${p1[0]},${p1[1] - 2} L${p2[0]},${p2[1] - 2} L${p3[0]},${p3[1] - 2} L${p3[0]},${p3[1] + 3} L${p2[0]},${p2[1] + 3} L${p1[0]},${p1[1] + 3} Z" fill="#D9A866" stroke="${ink}" stroke-width="1.6" stroke-linejoin="round"/>`;
    const [cx, cy] = A(w + 0.35, d + 0.45); h += `<g><rect x="${cx - 9}" y="${cy - 12}" width="16" height="12" rx="1.5" fill="#A86E3C" stroke="${ink}" stroke-width="1.4"/><path d="M${cx - 9},${cy - 6} h16" stroke="${ink}" stroke-width="1"/><rect x="${cx + 5}" y="${cy - 5}" width="16" height="5" rx="1" fill="#D9A866" stroke="${ink}" stroke-width="1.2"/></g>`;
  }
  const [wx, wy] = kind === 'clear' ? A(w + 0.3, d * 0.5) : A(w * 0.55, d + 0.05, H * 0.48);
  h += `<g transform="translate(${wx},${wy})"><ellipse cy="1" rx="6" ry="2" fill="#0003"/><rect x="-3.6" y="-8" width="3" height="8" rx="1.3" fill="#3B2A20"/><rect x=".6" y="-8" width="3" height="8" rx="1.3" fill="#3B2A20"/>
    <path d="M-6,-7 Q-7,-18 0,-19 Q7,-18 6,-7 Z" fill="#E07A2E" stroke="${ink}" stroke-width="1.3"/><circle cy="-23" r="5" fill="#F2C9A0" stroke="${ink}" stroke-width="1.3"/>
    <path d="M-5.4,-23 A5.4,5.4 0 0 1 5.4,-23 Z" fill="#F6C64A" stroke="${ink}" stroke-width="1.2"/><path d="M-6.4,-23 h12.8" stroke="${ink}" stroke-width="1.4"/>
    <g class="arm"><path d="M4,-15 l8,-7" stroke="${ink}" stroke-width="3.6" stroke-linecap="round"/><path d="M4,-15 l8,-7" stroke="#F2C9A0" stroke-width="2" stroke-linecap="round"/>
      ${kind === 'clear' ? `<path d="M10,-28 q6,6 4,10 M8,-19 l7,-9" stroke="${ink}" stroke-width="2.4" fill="none"/><path d="M9,-27 q5,1 9,7" stroke="#A9B3C2" stroke-width="3" fill="none"/>` : `<path d="M12,-22 l3,-3" stroke="#7A4E2A" stroke-width="2.4"/><rect x="11" y="-29" width="8" height="5" rx="1" fill="#A9B3C2" stroke="${ink}" stroke-width="1.2" transform="rotate(-40 15 -26)"/>`}</g>
    <circle class="dust" cx="16" cy="-6" r="6" fill="#F3E7C9"/></g>`;
  const e = document.createElementNS(NS, 'g'); e.setAttribute('class', 'scaf'); e.innerHTML = h; g.appendChild(e);
  g.classList.toggle('constructing', kind === 'build');
}
function unscaffold(g) { const e = g.querySelector(':scope > .scaf'); if (e) e.remove(); g.classList.remove('constructing'); }
/* Drawing order (which object is in front): a proper front-to-back sort of the island's footprints.
   Object A is in front of B when it lies wholly further east (A.gx >= B.gx + B.w) or further south (A.gy >= B.gy + B.d);
   only objects whose pictures can overlap on screen are compared. (The old shortcut, gx + gy + w + d, drew e.g. a 1×1
   beacon right of a 2×2 apiary behind it.) Objects swap places among themselves, so walkers keep their spots. */
let depthQ = 0;
function insertByDepth(g) {
  scheduleTrails();
  if (!g.parentNode) $('#colony').insertBefore(g, $('#bubbles'));
  if (!depthQ) depthQ = requestAnimationFrame(() => { depthQ = 0; sortDepth(); });
}
function sortDepth() {
  const col = $('#colony'), cur = [...col.children].filter(o => o.classList.contains('obj') && !o.classList.contains('lifted'));
  const R = cur.map(o => { const x = +o.dataset.gx, y = +o.dataset.gy, w = +o.dataset.w, d = +o.dataset.d; return { o, x, y, w, d, s0: x - y - d, s1: x + w - y, c: x + y + (w + d) / 2 }; });
  const n = R.length, fronts = R.map(() => []), indeg = new Array(n).fill(0);
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    const a = R[i], b = R[j]; if (a.s1 <= b.s0 || b.s1 <= a.s0) continue;      // side by side on screen: order doesn't matter
    const aF = a.x >= b.x + b.w || a.y >= b.y + b.d, bF = b.x >= a.x + a.w || b.y >= a.y + a.d;
    const iFront = aF && !bF ? true : bF && !aF ? false : a.c >= b.c;
    if (iFront) { fronts[j].push(i); indeg[i]++; } else { fronts[i].push(j); indeg[j]++; }
  }
  const order = [], ready = R.map((r, i) => i).filter(i => !indeg[i]), done = new Array(n).fill(false);
  while (order.length < n) {
    if (!ready.length) { const k = R.map((r, i) => i).filter(i => !done[i]).sort((p, q) => R[p].c - R[q].c)[0]; ready.push(k); indeg[k] = 0; }   // safety net
    ready.sort((p, q) => R[q].c - R[p].c); const i = ready.pop(); if (done[i]) continue; done[i] = true; order.push(R[i].o);
    for (const k of fronts[i]) if (!done[k] && --indeg[k] === 0) ready.push(k);
  }
  if (order.every((o, k) => o === cur[k])) return;
  const marks = cur.map(o => { const m = document.createComment(''); col.insertBefore(m, o); return m; });
  order.forEach((o, k) => { col.insertBefore(o, marks[k]); }); marks.forEach(m => m.remove());
}
function fits(r, skip) {
  for (let a = 0.25; a < r.w; a += 0.5) for (let b = 0.25; b < r.d; b += 0.5) if (!inLand(r.gx + a, r.gy + b)) return false;
  const hit = o => r.gx < o.gx + o.w - 0.05 && r.gx + r.w > o.gx + 0.05 && r.gy < o.gy + o.d - 0.05 && r.gy + r.d > o.gy + 0.05;
  if ([...LIFE.road].some(k => { const [x, y] = k.split(',').map(Number); return hit({ gx: x, gy: y, w: 1, d: 1 }); })) return false;
  return !$$('.obj').some(g => g !== skip && !g.classList.contains('intray') && hit(objRect(g)));
}
function freeSpot(w, d, skip) {
  const c = Math.round(ISL / 2 - 1);
  for (let rad = 0; rad < ISL + 10; rad++)
    for (let gx = c - rad; gx <= c + rad; gx++)
      for (let gy = c - rad; gy <= c + rad; gy++)
        if (Math.max(Math.abs(gx - c), Math.abs(gy - c)) === rad && fits({ gx, gy, w, d }, skip)) return [gx, gy];
  return null;
}
/* ---------- "What does it do?" — a preview of any building from the Build menu ---------- */
const PREV_RES_ICON = r => r === 'gold' ? 'coin' : r === 'supplies' ? 'crate' : r === 'knowledge' ? 'book' : r === 'happiness' ? 'star' : GOOD_ICON[r] || 'star';
const resName = r => r === 'gold' ? tr('resources.gold') : r === 'supplies' ? tr('resources.supplies') : r === 'knowledge' ? tr('resources.knowledge') : r === 'happiness' ? tr('resources.happiness') : tr('goods.' + r);
function tryBuild(d) {
  if (d.era && S.era < d.era) { toast(tr('era.n', { n: d.era }), 'red'); return; }
  if (d.req && !rDone(d.req)) { toast(tr('research.needs', { name: tr('research.t.' + d.req + '.name') }), 'red'); return; }
  if (owned(d.key) >= limitOf(d)) { toast(tr('build.limit_toast'), 'red'); return; }
  closePanels(); startPlace({ kind: 'new', def: d });
}
function openBPrev(key) {
  const d = BUILD.find(x => x.key === key); if (!d) return;
  const B = BUILDINGS[key] || {}, P0 = d.prod, have = owned(key), lim = limitOf(d), st = STATIONS.find(x => ST_BLD[x] === key);
  const chip = (i, t, bad) => `<span class="bpchip ${bad ? 'no' : ''}">${i}${t}</span>`;
  const lock = d.era && S.era < d.era ? tr('era.n', { n: d.era }) : d.req && !rDone(d.req) ? tr('research.needs', { name: tr('research.t.' + d.req + '.name') }) : '';
  let what = '';
  if (P0 && ['gold', 'knowledge'].includes(P0.res)) {
    const amt = Math.round(prodAt(P0.amt, 1) * eraIncome(P0.res));
    what = `<p>${ICON(PREV_RES_ICON(P0.res))} ${tr('bprev.makes_self', { n: nf(amt), res: resName(P0.res), t: fmtT((P0.rsp || 20) * TS.prod) })}</p>`;
  } else if (P0) {
    const base = prodAt(P0.amt, 1) * eraIncome(P0.res), rows = PROD_OPTS.map(O => `<span class="bprun"><b>${optLabel(O.s)}</b>${ICON(PREV_RES_ICON(P0.res))}×${nf(Math.max(1, Math.round(base * O.m * 20 / (P0.rsp || 20))))}</span>`).join('');
    what = `<p>${tr('bprev.makes_runs', { res: resName(P0.res) })}</p><div class="bpruns">${rows}</div>`;
  } else if (st) {
    const recs = RECIPES.filter(r => r.st === st);
    what = `<p>${tr('bprev.crafts')}</p><div class="bprecs">${recs.map(r => `<span class="bprec ${r.req && !rDone(r.req) ? 'lk' : ''}" title="${tr('goods.' + r.out)}">${ICON(GOOD_ICON[r.out])}<small>${tr('goods.' + r.out)}<br>⏱ ${fmtT(r.t * TS.craft)}${r.req && !rDone(r.req) ? ' 🔒' : ''}</small></span>`).join('')}</div>`;
  } else if (B.note) what = `<p>${tr(B.note)}</p>`;
  if (d.charm) what += `<p>✨ ${tr('bprev.charm', { n: d.charm })}</p>`;
  const up = P0 ? tr(P0.res === 'knowledge' ? 'bprev.up_know' : P0.res === 'gold' ? 'bprev.up_home' : 'bprev.up_prod') : st ? tr('bprev.up_craft') : key === 'trading_stall' ? tr('bprev.up_stall') : key === 'storehouse' ? tr('bprev.up_store') : key === 'coin_hoard' || key === 'steel_depot' ? tr('bprev.up_hoard', { res: tr('resources.' + (key === 'coin_hoard' ? 'gold' : 'supplies')), pct: STORE_PCT }) : d.tab === 'decor' ? tr('bprev.up_decor') : tr('bprev.up_other');
  $('#bp-title').textContent = tr('buildings.' + key + '.name');
  $('#bpbox2').innerHTML = `<div class="bprev"><div class="bpart"><svg class="thumb2" data-art="${key}">${(artOf(key) || d).art}</svg></div>
    <div class="bptx"><p class="bpdesc">${tr('buildings.' + key + '.desc')}</p>
      <div class="bpchips">${chip(ICON('coin'), nf(d.gold), S.gold < d.gold)}${d.sup ? chip(ICON('crate'), nf(d.sup), S.sup < d.sup) : ''}${chip('⏱ ', fmtT(d.t * TS.build))}${chip('⬛ ', d.w + '×' + d.d)}${chip('🏠 ', have + '/' + lim, have >= lim)}</div>
      ${lock ? `<p class="bplock">🔒 ${lock}</p>` : ''}
      <h4>${tr('bprev.what')}</h4>${what || `<p>${tr('buildings.' + key + '.desc')}</p>`}
      <h4>${tr('bprev.upgrades')}</h4><p>${up}</p></div></div>
    <div class="bpbtns"><button class="btn blue" id="bp-back"><span class="t3">← ${tr('market.back')}</span></button><button class="btn ${lock || have >= lim ? '' : 'go'}" id="bp-build" ${lock || have >= lim ? 'disabled' : ''}><span class="t3">${tr('ui.build')}</span></button></div>`;
  const sv = $('#bpbox2 svg.thumb2'); openPanel('bprev');
  requestAnimationFrame(() => { const b = sv.getBBox(), m = Math.max(b.width, b.height * 1.1) + 16; sv.setAttribute('viewBox', `${b.x + b.width / 2 - m / 2} ${b.y + b.height / 2 - m / 2 / 1.1} ${m} ${m / 1.1}`); });
  $('#bp-back').onclick = () => openPanel('build');
  $('#bp-build').onclick = () => tryBuild(d);
}
document.addEventListener('click', e => { const t = e.target.closest('[data-binfo]'); if (!t) return; e.stopPropagation(); e.preventDefault(); play('click'); openBPrev(t.dataset.binfo); }, true);
function renderBuild() { renderBuild0(); fitBuildCards(); }
/* short (phone) screens: every card is exactly as tall as the free space, so its picture, name, price and time all show */
function fitBuildCards() {
  const g = $('#bgrid'), P = $('#p-build'); if (!g || !P) return;
  const short = innerHeight <= 520; P.classList.toggle('short', short); if (!short) return;
  if (!g.clientHeight) { if (!fitBuildCards.r) { fitBuildCards.r = 1; requestAnimationFrame(() => { fitBuildCards.r = 0; if (g.clientHeight) fitBuildCards(); }); } return; }
  const ban = g.querySelector('.charm'), gap = 10;
  g.style.setProperty('--bch', Math.max(150, g.clientHeight - (ban ? ban.offsetHeight + gap : 0) - 6) + 'px');
  $$('#bgrid .bcard').forEach(c => { const l = c.querySelector('.lockt'), th = c.querySelector('svg.thumb2'); if (l && th && th.clientHeight) { const pad = getComputedStyle(c).paddingTop; l.style.top = pad; l.style.left = l.style.right = getComputedStyle(c).paddingLeft; l.style.height = th.clientHeight + 'px'; } });
}
addEventListener('resize', () => { if ($('#p-build.on')) fitBuildCards(); });
function renderBuild0() {
  $('#btabs').innerHTML = TABS.map(t => `<button class="tab t3 ${t === btab ? 'on' : ''}" data-tab="${t}">${tr('build.' + t)}</button>`).join('');
  $$('[data-tab]').forEach(b => b.onclick = () => { btab = b.dataset.tab; renderBuild(); });
  if (btab === 'land') {
    $('#bgrid').innerHTML = `<button class="bcard" id="expand-card"><svg class="thumb2" viewBox="-110 -20 220 150">${plotSVG(0, 0, -48, -48, true)}</svg>
      <div class="bn t3">${tr('land.expand')}</div><div class="meta"><span>${tr('land.free_left', { n: S.plotsFree })}</span><span>${tr('land.this_era', { a: S.plots.length, b: plotMax() })}</span></div></button>
      <button class="bcard" id="path-card"><svg class="thumb2" viewBox="-80 -10 160 110">${[[0, 0], [1, 0], [2, 0], [2, 1], [2, 2]].map(([x, y]) => cobble(x - 1, y - 1)).join('')}</svg>
      <div class="bn t3">${tr('paths.card')}</div><div class="cost t3"><span>${tr('paths.free')}</span></div><div class="meta"><span>${tr('paths.n', { n: S.paths.length })}</span></div></button>`;
    $('#path-card').onclick = startPaths;
    $('#expand-card').onclick = () => { closePanels(); startExpand(); };
    return;
  }
  $('#bgrid').innerHTML = BUILD.filter(d => d.tab === btab).sort((a, b) => (b.ev ? 1 : 0) - (a.ev ? 1 : 0)).map(d => {
    if (d.ev && !(S.inv && S.inv[d.key] > 0)) return '';
    if (d.cls && d.cls !== S.cls) return '';
    const have = owned(d.key), lim = limitOf(d), full = have >= lim, poorG = S.gold < d.gold, poorS = S.sup < d.sup, rl = d.req && !rDone(d.req), el = d.era && S.era < d.era;
    return `<button class="bcard ${full || rl || el ? 'off' : ''}" data-bk="${d.key}"><span class="bcinfo t3" data-binfo="${d.key}" role="button" aria-label="${tr('bprev.what')}">i</span><svg class="thumb2" data-art="${d.key}">${(artOf(d.key) || d).art}</svg>
      ${el ? `<div class="lockt t3">🔒 ${tr('era.n', { n: d.era })}</div>` : rl ? `<div class="lockt t3">🔒 ${tr('research.t.' + d.req + '.name')}</div>` : full ? `<div class="lockt t3">${Object.values(STORE_BLD).includes(d.key) ? tr('build.one') : lim < d.lim[2] ? tr('build.limit') : tr('build.max')}</div>` : ''}
      <div class="bn t3">${tr('buildings.' + d.key + '.name')}</div>
      <div class="cost t3"><span class="${poorG ? 'no' : ''}">${ICON('coin')}${nf(d.gold)}</span>${d.sup ? `<span class="${poorS ? 'no' : ''}">${ICON('crate')}${nf(d.sup)}</span>` : ''}</div>
      <div class="meta"><span>${d.ev ? '🎁 ×' + S.inv[d.key] : '⏱ ' + fmtT(d.t * TS.build)}</span>${d.charm ? `<span>✨${d.charm}</span>` : ''}<span>${have}/${lim}</span></div></button>`;
  }).join('');
  if (btab === 'calling') $('#bgrid').insertAdjacentHTML('afterbegin', S.cls ? `<div class="charm t3" style="background:linear-gradient(${CL.classes[S.cls].col},${CL.classes[S.cls].dark})">${tr('callings.' + S.cls + '.name')} · ${tr('callings.' + S.cls + '.title')}<small>${tr('callings.build_hint')}</small></div>` : `<div class="charm t3">${tr('callings.none')}<button class="btn gold" id="clpick" style="margin-top:8px"><span class="t3">${tr('callings.choose')}</span></button></div>`);
  if ($('#clpick')) $('#clpick').onclick = () => { closePanels(); openCalling(); };
  if (btab === 'decor') { charmCache = charm(); $('#bgrid').insertAdjacentHTML('afterbegin', `<div class="charm t3">✨ ${tr('decor.charm', { n: charmCache, p: charmPct() })}<small>${tr('decor.charm_hint')}</small></div>`); }
  $$('#bgrid svg.thumb2').forEach(sv => { const b = sv.getBBox(), m = Math.max(b.width, b.height * 1.4) + 16;
    sv.setAttribute('viewBox', `${b.x + b.width / 2 - m / 2} ${b.y + b.height / 2 - m / 2 / 1.4} ${m} ${m / 1.4}`); });
  $$('[data-bk]').forEach(c => c.onclick = () => tryBuild(BUILD.find(x => x.key === c.dataset.bk)));
}
function createBuilding(d, gx, gy, id, lvl) {
  const g = document.createElementNS(NS, 'g');
  g.setAttribute('class', 'obj' + (d.click ? ' bld' : ''));
  Object.assign(g.dataset, { n: d.key, gx, gy, ax: 0, ay: 0, w: d.w, d: d.d, id, lvl, bh: d.bh });
  if (d.click) g.dataset.b = d.key;
  const aa = artOf(d.key), bh = aa ? aa.bh : d.bh;
  g.innerHTML = aa ? aa.art : d.art; if (aa) { g.dataset.age = String(ageOf(S.era)); g.dataset.bh = bh; } setPos(g); insertByDepth(g);
  if (d.click) g.addEventListener('click', e => { if (!dragged && !place && !expanding) { e.stopPropagation(); openBuilding(g); } });
  if (d.prod) {
    const [x, y] = PI(d.w / 2, d.d / 2, bh);
    const t = document.createElementNS(NS, 'g'); t.innerHTML = BUBTPL[d.prod.res]; const b = t.firstElementChild;
    Object.assign(b.dataset, { amt: d.prod.amt, base: d.prod.amt, bid: id, respawn: d.prod.rsp, ox: x, oy: y });
    $('#bubbles').appendChild(b); bindBubble(b); placeBubble(g);
    if (!lvl) b.style.display = 'none';
    syncBubble(g);
  }
  return g;
}
function startPlace(p) {
  const w = p.kind === 'new' ? p.def.w : +p.src.dataset.w, d = p.kind === 'new' ? p.def.d : +p.src.dataset.d;
  const spot = p.kind === 'new' ? freeSpot(w, d) : [+p.src.dataset.gx, +p.src.dataset.gy];
  if (!spot) { toast(tr('build.no_space'), 'red'); return; }
  const g = document.createElementNS(NS, 'g'); g.id = 'ghost';
  const art = p.kind === 'new' ? (artOf(p.def.key) || p.def).art : p.src.innerHTML;
  const [ax, ay] = p.kind === 'new' ? [0, 0] : [+p.src.dataset.ax, +p.src.dataset.ay];
  g.innerHTML = `<polygon class="fp"/><g class="gart"><g class="gbob">${art}</g></g>`;
  $('#colony').insertBefore(g, $('#bubbles'));
  place = { ...p, g, w, d, ax, ay, gx: spot[0], gy: spot[1] };
  if (p.kind === 'move') p.src.classList.add('moving');
  $('#pl-name').textContent = tr('buildings.' + (p.kind === 'new' ? p.def.key : keyOf(p.src)) + '.name');
  $('#pl-hint').textContent = tr(p.kind === 'new' ? 'build.hint' : 'build.move_hint');
  document.body.classList.add('placing'); updateGhost();
  // centre the camera on the ghost
  const [x, y] = PI(place.gx + w / 2, place.gy + d / 2);   // colony coords → world coords (translate(0,-170) scale(.86))
  vb.x = clampX(x * 0.86 - vb.w / 2); vb.y = clampY(y * 0.86 - 170 - vb.h / 2 - 60); applyVB();
}
function updateGhost() {
  const { g, gx, gy, w, d, ax, ay } = place;
  const pts = [PI(gx, gy), PI(gx + w, gy), PI(gx + w, gy + d), PI(gx, gy + d)].map(p => p.join(',')).join(' ');
  g.querySelector('.fp').setAttribute('points', pts);
  const [x, y] = PI(gx, gy), [bx, by] = PI(ax, ay);
  g.querySelector('.gart').setAttribute('transform', `translate(${x - bx},${y - by})`);
  place.ok = fits({ gx, gy, w, d }, place.src) || (place.kind === 'move' && gx === +place.src.dataset.gx && gy === +place.src.dataset.gy);   // staying put is always fine
  g.classList.toggle('bad', !place.ok); $('#pl-yes').disabled = !place.ok;
}
function endPlace() {
  if (!place) return; place.g.remove(); if (place.src) place.src.classList.remove('moving');
  place = null; document.body.classList.remove('placing');
}
function toGrid(e) {
  const pt = new DOMPoint(e.clientX, e.clientY).matrixTransform($('#colony').getScreenCTM().inverse());
  return [(pt.x / 32 + pt.y / 16) / 2, (pt.y / 16 - pt.x / 32) / 2];
}
let gdrag = null;
W.addEventListener('pointerdown', e => {
  if (!place || !e.target.closest('#ghost')) return;
  const [gx, gy] = toGrid(e); gdrag = { id: e.pointerId, ox: gx - place.gx, oy: gy - place.gy };
  e.stopImmediatePropagation(); W.setPointerCapture(e.pointerId);
}, { capture: true });
W.addEventListener('pointermove', e => {
  if (!gdrag || e.pointerId !== gdrag.id) return; e.stopImmediatePropagation();
  const [gx, gy] = toGrid(e), nx = Math.round(gx - gdrag.ox), ny = Math.round(gy - gdrag.oy);
  if (nx !== place.gx || ny !== place.gy) { place.gx = nx; place.gy = ny; updateGhost(); }
}, { capture: true });
W.addEventListener('pointerup', e => { if (gdrag && e.pointerId === gdrag.id) { gdrag = null; e.stopImmediatePropagation(); } }, { capture: true });
W.addEventListener('click', e => {   // tap an empty spot: the ghost jumps there
  if (!place || dragged || e.target.closest('#ghost')) return;
  e.stopPropagation(); const [gx, gy] = toGrid(e);
  place.gx = Math.round(gx - place.w / 2); place.gy = Math.round(gy - place.d / 2); updateGhost();
}, { capture: true });
$('#pl-no').onclick = endPlace;
/* ---------- path tool: lay, remove and rearrange paths for free ----------
   One finger (or the mouse) drags over tiles to lay a path; a stroke that starts on a path removes path instead.
   A stroke that starts off the island pans the camera, and two fingers always pan and zoom. */
let pathing = null;
const pathFree = (x, y) => inLand(x + 0.5, y + 0.5) && !$$('.obj').some(g => { if (g.classList.contains('intray')) return false; const r = objRect(g); return x < r.gx + r.w - 0.05 && x + 1 > r.gx + 0.05 && y < r.gy + r.d - 0.05 && y + 1 > r.gy + 0.05; });
function drawPathGrid() {
  let d = '';
  for (let x = -12; x < ISL + 12; x++) for (let y = -12; y < ISL + 12; y++) if (pathFree(x, y) || LIFE.road.has(x + ',' + y)) {
    const p = (u, v) => PI(x + u, y + v, 1).map(n => n.toFixed(1)).join(','); d += `M${p(.04, .04)}L${p(.96, .04)}L${p(.96, .96)}L${p(.04, .96)}Z`; }
  let g = $('#pathgrid'); if (!g) { g = document.createElementNS(NS, 'path'); g.id = 'pathgrid'; $('#roads').after(g); }
  g.setAttribute('d', d);
}
function startPaths() {
  closePanels(); endPlace(); if (expanding) endExpand();
  pathing = { before: S.paths.map(p => [...p]) };
  document.body.classList.add('placing', 'pathing');
  $('#pl-name').textContent = tr('paths.title'); $('#pl-hint').textContent = tr('paths.hint');
  drawPathGrid(); play('click');
}
function endPaths(keep) {
  if (!pathing) return;
  if (!keep) { S.paths = pathing.before; drawPaths(); }
  pathing = null; document.body.classList.remove('placing', 'pathing'); const g = $('#pathgrid'); if (g) g.remove();
  LIFE.walkers.forEach(w => { if (!onPath(w.c[0] + ',' + w.c[1])) placeWalker(w, randomPathCell()); });
  if (keep) { toast(tr('paths.saved'), 'gold'); scheduleSave(); }
}
function setPathCell(x, y, on) {
  const k = x + ',' + y, has = LIFE.road.has(k);
  if (on && !has && pathFree(x, y)) S.paths.push([x, y]);
  else if (!on && has) S.paths = S.paths.filter(([a, b]) => a !== x || b !== y);
  else return false;
  return true;
}
let pstroke = null;
const cellAt = e => toGrid(e).map(Math.floor);
W.addEventListener('pointerdown', e => {
  if (!pathing) return;
  if (pstroke) {   // a second finger: undo this stroke and hand both fingers to the camera (pinch / pan)
    S.paths = pstroke.snap; drawPaths(); drawPathGrid(); pts.set(pstroke.id, pstroke.pos); pstroke = null; return; }
  if (pts.size) return;
  const [x, y] = cellAt(e), k = x + ',' + y;
  if (!LIFE.road.has(k) && !pathFree(x, y)) return;          // started off the island or on a building: this drag pans
  e.stopImmediatePropagation(); W.setPointerCapture(e.pointerId);
  pstroke = { id: e.pointerId, on: !LIFE.road.has(k), last: [x, y], snap: S.paths.map(p => [...p]), pos: { x: e.clientX, y: e.clientY } };
  if (setPathCell(x, y, pstroke.on)) { drawPaths(); play('click'); }
}, { capture: true });
W.addEventListener('pointermove', e => {
  if (!pstroke || e.pointerId !== pstroke.id) return; e.stopImmediatePropagation(); pstroke.pos = { x: e.clientX, y: e.clientY };
  let [x, y] = pstroke.last; const [tx, ty] = cellAt(e); let ch = false;
  while (x !== tx || y !== ty) {     // walk tile by tile so a fast swipe leaves no gaps
    if (Math.abs(tx - x) >= Math.abs(ty - y)) x += Math.sign(tx - x); else y += Math.sign(ty - y);
    ch = setPathCell(x, y, pstroke.on) || ch;
  }
  pstroke.last = [tx, ty]; if (ch) drawPaths();
}, { capture: true });
const pend = e => { if (pstroke && e.pointerId === pstroke.id) { pstroke = null; e.stopImmediatePropagation(); drawPathGrid(); } };
W.addEventListener('pointerup', pend, { capture: true }); W.addEventListener('pointercancel', pend, { capture: true });
W.addEventListener('click', e => { if (pathing) { e.stopPropagation(); e.preventDefault(); } }, { capture: true });
$('#pl-no').addEventListener('click', () => endPaths(false));
/* ---------- Helping a friend's village (3 helps a day) ----------
   While visiting, tap a building that works (a producer, workshop, home or the Seer's Spire) and help it: its current
   job finishes 10% sooner, or — if it isn't working — its next job is 10% shorter. One help per building per day.
   After 3 helps you get 1 Stargem, 1,000 Runecoin and 200 Starsteel (waiting for you back home). */
let HELP = { count: 0, max: 3, helped: [] }, visitName = '';
const helpable = g => g && g.classList.contains('bld') && !['town_hall', 'order_board', 'trading_stall'].includes(keyOf(g)) && (!!bubbleOf(g) || STATIONS.some(s => ST_BLD[s] === keyOf(g)));
function helpBarText() {
  return `<span class="t3">${tr('help.today', { a: HELP.count, b: HELP.max })}</span><small>${tr('help.reward_line')}</small>`;
}
async function helpLoad(name) {
  visitName = name;
  const r = await api('/api/help/today?to=' + encodeURIComponent(name)).catch(() => null);
  if (r && r.status === 200) HELP = r.data;
  const hb = $('#vbhelp'); if (hb) hb.innerHTML = helpBarText();
  HELP.helped.forEach(id => { const g = $(`.obj[data-id="${CSS.escape(id)}"]`); if (g) g.classList.add('helped'); });
}
function showHelp(g) {
  const b = $('#behind'); clearTimeout(showBehind.t);
  const name = tr('buildings.' + keyOf(g) + '.name'), done = HELP.helped.includes(g.dataset.id);
  b.innerHTML = `<span class="t3">${name}</span>` + (!helpable(g) ? `<small>${tr('help.nothing')}</small>`
    : done ? `<small>✔ ${tr('help.done')}</small>` : HELP.count >= HELP.max ? `<small>${tr('help.none_left')}</small>`
    : `<button class="btn mini" id="dohelp"><span class="t3">${tr('help.button')}</span></button>`);
  b.hidden = false; showBehind.t = setTimeout(() => { b.hidden = true; }, 7000);
  const btn = $('#dohelp'); if (btn) btn.onclick = async e => {
    e.stopPropagation(); btn.disabled = true;
    const r = await api('/api/help', { to: visitName, bid: g.dataset.id }).catch(() => ({ status: 0, data: {} }));
    if (r.status !== 200) { toast(socErr(r.data), 'red'); b.hidden = true; return; }
    HELP.count = r.data.count; HELP.helped.push(g.dataset.id); g.classList.add('helped'); play('coin'); burst();
    $('#vbhelp').innerHTML = helpBarText(); b.hidden = true;
    toast(tr('help.thanks', { name }), 'gold');
    if (r.data.reward) setTimeout(() => toast(tr('help.reward'), 'gold'), 1400);
  };
}
/* Your own island: helps from friends arrive and make jobs faster */
async function helpClaim() {
  if (VISIT || !onServer() || !loaded) return;
  const r = await api('/api/help/claim', {}).catch(() => null);
  if (!r || r.status !== 200 || !r.data.got.length) return;
  const now = Date.now(), lines = [];
  S.hb = S.hb || {}; S.pj = S.pj || {};
  for (const h of r.data.got) {
    const g = $(`.obj[data-id="${CSS.escape(h.bid)}"]`); if (!g) continue;
    const b = bubbleOf(g), j = S.pj[h.bid], st = STATIONS.find(s => ST_BLD[s] === keyOf(g));
    let applied = false;
    if (j && j.end > now) { j.end = Math.max(now, j.end - optSecs(j.o) * 100); if (b) b.dataset.ready = j.end; applied = true; }
    else if (st) { const job = jobsOf(st).filter(x => x.end > now).sort((a, c) => a.end - c.end)[0]; if (job) { job.end = Math.max(now, job.end - craftSecs(RECIPES[job.i]) * 100); applied = true; } }
    else if (b && b.dataset.ready && +b.dataset.ready > now && !chooser(g)) { b.dataset.ready = Math.max(now, +b.dataset.ready - (+b.dataset.respawn || 20) * TS.prod * 100); applied = true; }
    if (!applied) S.hb[h.bid] = 1;      // nothing running: the next job is 10% shorter
    lines.push(tr('help.got', { name: h.name, b: tr('buildings.' + keyOf(g) + '.name') }));
  }
  if (lines.length) { toast(lines.slice(0, 3).join('  ·  ') + (lines.length > 3 ? ` (+${lines.length - 3})` : ''), 'gold'); play('done'); prodTick(); craftTick(); scheduleSave(); }
}
/* ---------- Edit island (like Forge of Empires' edit mode and Clash of Clans' layout editor) ----------
   Drag any building or decoration straight to a new spot; drop it on the tray at the bottom to put it away for a moment
   (or "Store all" to start from scratch); paint paths; save up to 3 layouts and load them again. Cancel undoes everything.
   The Great Hall stays where it is, and buildings that are being built or upgraded can't move until they're done. */
let editing = null, edrag = null;
const movable = g => !g.dataset.nat && keyOf(g) !== 'town_hall';
const editLocked = g => keyOf(g) === 'town_hall' || ups.has(g);
const trayed = () => $$('.obj.intray');
function startEdit() {
  if (place) endPlace(); if (pathing) endPaths(false); if (expanding) endExpand(); closePanels(); showBehind([]);
  editing = { snap: Object.fromEntries($$('.obj').filter(movable).map(g => [g.dataset.id, [+g.dataset.gx, +g.dataset.gy]])), paths: S.paths.map(p => [...p]), brush: false };
  $$('.obj').forEach(g => g.classList.toggle('elock', ups.has(g)));
  document.body.classList.add('editing'); play('click');
  drawEditGrid(); renderEditBar();
}
function drawEditGrid() {
  let d = '';
  for (let x = -12; x < ISL + 12; x++) for (let y = -12; y < ISL + 12; y++) if (inLand(x + 0.5, y + 0.5)) {
    const p = (u, v) => PI(x + u, y + v, 1).map(n => n.toFixed(1)).join(','); d += `M${p(0, 0)}L${p(1, 0)}L${p(1, 1)}L${p(0, 1)}Z`; }
  let g = $('#editgrid'); if (!g) { g = document.createElementNS(NS, 'path'); g.id = 'editgrid'; $('#roads').after(g); }
  g.setAttribute('d', d);
}
function footAt(g, ok) {
  let f = $('#efoot'); if (!f) { f = document.createElementNS(NS, 'polygon'); f.id = 'efoot'; $('#colony').insertBefore(f, $('#colony .obj')); }
  const x = +g.dataset.gx, y = +g.dataset.gy, w = +g.dataset.w, d = +g.dataset.d;
  f.setAttribute('points', [PI(x, y, 1), PI(x + w, y, 1), PI(x + w, y + d, 1), PI(x, y + d, 1)].map(p => p.join(',')).join(' '));
  f.classList.toggle('bad', !ok); f.style.display = '';
}
const hideFoot = () => { const f = $('#efoot'); if (f) f.style.display = 'none'; };
function moveTo(g, x, y) { g.dataset.gx = x; g.dataset.gy = y; setPos(g); }
function settle(g) { setPos(g); insertByDepth(g); placeBubble(g); }
function toTray(g) {
  if (!movable(g) || editLocked(g)) return false;
  const t = document.createElement('div'); objThumb(g, t); g._thumb = t.innerHTML;
  g.classList.add('intray'); g.classList.remove('lifted'); return true;
}
function fromTray(g) {      // a stored building comes back near the middle of the screen, then you drag it where you like
  const [cx, cy] = toGrid({ clientX: innerWidth / 2, clientY: innerHeight * 0.45 }).map(Math.round), w = +g.dataset.w, d = +g.dataset.d;
  for (let r = 0; r < ISL + 12; r++) for (let x = cx - r; x <= cx + r; x++) for (let y = cy - r; y <= cy + r; y++)
    if (Math.max(Math.abs(x - cx), Math.abs(y - cy)) === r && fits({ gx: x, gy: y, w, d }, g)) { g.classList.remove('intray'); moveTo(g, x, y); settle(g); play('click'); return true; }
  toast(tr('build.no_space'), 'red'); return false;
}
function renderEditBar() {
  const t = trayed(), bar = $('#editbar');
  bar.innerHTML = `<button class="btn red eb" id="ed-no"><span class="t3">✖</span><small>${tr('edit.cancel')}</small></button>
    <div class="etray" id="etray">${t.length ? t.map((g, i) => `<button class="eti" data-ti="${i}" title="${tr('buildings.' + keyOf(g) + '.name')}">${g._thumb || ''}<small>${tr('buildings.' + keyOf(g) + '.name')}</small></button>`).join('')
      : `<span class="ehint">${tr(editing.brush ? 'edit.hint_paths' : 'edit.hint')}</span>`}</div>
    <button class="btn blue eb ${editing.brush ? 'on' : ''}" id="ed-path"><span class="t3">${editing.brush ? '🏠' : '🛤'}</span><small>${tr(editing.brush ? 'edit.buildings' : 'edit.paths')}</small></button>
    <button class="btn blue eb" id="ed-all"><span class="t3">📦</span><small>${tr('edit.store_all')}</small></button>
    <button class="btn gold eb" id="ed-lay"><span class="t3">💾</span><small>${tr('edit.layouts')}</small></button>
    <button class="btn eb" id="ed-ok"><span class="t3">✔</span><small>${tr('edit.done')}</small></button>`;
  $$('#etray [data-ti]').forEach(b => b.onclick = () => { const g = trayed()[+b.dataset.ti]; if (g && fromTray(g)) renderEditBar(); });
  $('#ed-no').onclick = () => endEdit(false);
  $('#ed-ok').onclick = () => endEdit(true);
  $('#ed-all').onclick = () => { if (editing.brush) setBrush(false); let n = 0; $$('.obj').forEach(g => { if (!g.classList.contains('intray') && toTray(g)) n++; }); play('click'); renderEditBar(); if (n) toast(tr('edit.stored', { n }), 'gold'); };
  $('#ed-path').onclick = () => { setBrush(!editing.brush); renderEditBar(); };
  $('#ed-lay').onclick = e => { e.stopPropagation(); const p = $('#elay'); p.hidden = !p.hidden; if (!p.hidden) renderLayouts(); play('click'); };
}
function setBrush(on) {      // the path brush from the path tool, inside edit mode
  editing.brush = on;
  if (on) { pathing = { before: null, edit: true }; const g = $('#editgrid'); if (g) g.style.display = 'none'; drawPathGrid(); }
  else { pathing = null; const g = $('#pathgrid'); if (g) g.remove(); const e = $('#editgrid'); if (e) e.style.display = ''; }
}
function renderLayouts() {
  S.layouts = S.layouts || [null, null, null];
  const p = $('#elay');
  p.innerHTML = `<b class="t3">${tr('edit.layouts')}</b><small>${tr('edit.layouts_note')}</small>` + S.layouts.map((L, i) => `<div class="elrow">
    <div class="elt"><b>${tr('edit.layout_n', { n: i + 1 })}</b><small>${L ? tr('edit.saved_at', { d: new Date(L.at).toLocaleDateString(), n: Object.keys(L.objs).length }) : tr('edit.empty')}</small></div>
    <button class="btn blue mini" data-lsave="${i}"><span class="t3">${tr('edit.save_here')}</span></button>
    <button class="btn mini" data-lload="${i}" ${L ? '' : 'disabled'}><span class="t3">${tr('edit.load')}</span></button></div>`).join('');
  $$('#elay [data-lsave]').forEach(b => b.onclick = e => { e.stopPropagation(); const i = +b.dataset.lsave, go = () => saveLayout(i); if (S.layouts[i]) twoTap(b, go); else go(); });
  $$('#elay [data-lload]').forEach(b => b.onclick = e => { e.stopPropagation(); loadLayout(+b.dataset.lload); $('#elay').hidden = true; });
}
function saveLayout(i) {
  S.layouts[i] = { at: Date.now(), objs: Object.fromEntries($$('.obj').filter(g => movable(g) && !g.classList.contains('intray')).map(g => [g.dataset.id, [+g.dataset.gx, +g.dataset.gy]])), paths: S.paths.map(p => [...p]) };
  toast(tr('edit.layout_saved', { n: i + 1 }), 'gold'); play('done'); scheduleSave(); renderLayouts();
}
function loadLayout(i) {
  const L = S.layouts[i]; if (!L) return;
  if (editing.brush) setBrush(false);
  const all = $$('.obj').filter(g => movable(g) && !editLocked(g));
  all.forEach(g => { if (!g.classList.contains('intray')) toTray(g); });
  S.paths = [];
  let placed = 0;
  for (const g of all) { const p = L.objs[g.dataset.id]; if (!p) continue;
    if (fits({ gx: p[0], gy: p[1], w: +g.dataset.w, d: +g.dataset.d }, g)) { g.classList.remove('intray'); moveTo(g, p[0], p[1]); settle(g); placed++; } }
  S.paths = (L.paths || []).filter(([x, y]) => pathFree(x, y)); drawPaths();
  const left = trayed().length; renderEditBar();
  toast(left ? tr('edit.loaded_tray', { n: i + 1, k: left }) : tr('edit.loaded', { n: i + 1 }), left ? 'red' : 'gold'); play('click');
}
function endEdit(keep) {
  if (!editing) return;
  if (keep && trayed().length) { toast(tr('edit.tray_left', { n: trayed().length }), 'red'); $('#etray').classList.remove('nudge'); void $('#etray').offsetWidth; $('#etray').classList.add('nudge'); return; }
  if (editing.brush) setBrush(false);
  if (!keep) {
    for (const [id, [x, y]] of Object.entries(editing.snap)) { const g = $(`.obj[data-id="${id}"]`); if (g) { g.classList.remove('intray'); moveTo(g, x, y); } }
    S.paths = editing.paths; drawPaths();
  }
  $$('.obj').forEach(g => { g.classList.remove('intray', 'lifted', 'elock'); });
  $$('.obj').filter(movable).forEach(settle);
  ['#editgrid', '#efoot'].forEach(s => { const e = $(s); if (e) e.remove(); });
  editing = null; edrag = null; document.body.classList.remove('editing'); $('#elay').hidden = true;
  LIFE.walkers.forEach(w => { if (!onPath(w.c[0] + ',' + w.c[1])) placeWalker(w, randomPathCell()); });
  if (keep) { toast(tr('edit.saved'), 'gold'); play('done'); scheduleSave(); }
  render();
}
// dragging buildings: one finger on a building moves it; on empty ground it pans; two fingers pan and zoom
W.addEventListener('pointerdown', e => {
  if (!editing || editing.brush) return;
  if (edrag) {   // a second finger: put the building back where it was and let the camera have both fingers
    moveTo(edrag.g, edrag.sx, edrag.sy); edrag.g.classList.remove('lifted'); settle(edrag.g); hideFoot(); pts.set(edrag.id, edrag.pos); edrag = null; return; }
  if (pts.size) return;
  const g = e.target.closest('.obj'); if (!g || g.dataset.nat || g.classList.contains('intray')) return;
  if (editLocked(g)) { toast(tr(keyOf(g) === 'town_hall' ? 'edit.hall_fixed' : 'build.busy'), 'red'); return; }
  e.stopImmediatePropagation(); W.setPointerCapture(e.pointerId);
  const [gx, gy] = toGrid(e);
  edrag = { id: e.pointerId, g, ox: gx - +g.dataset.gx, oy: gy - +g.dataset.gy, sx: +g.dataset.gx, sy: +g.dataset.gy, pos: { x: e.clientX, y: e.clientY } };
  g.classList.add('lifted'); $('#colony').insertBefore(g, $('#bubbles')); footAt(g, true);
}, { capture: true });
W.addEventListener('pointermove', e => {
  if (!edrag || e.pointerId !== edrag.id) return; e.stopImmediatePropagation(); edrag.pos = { x: e.clientX, y: e.clientY };
  const [gx, gy] = toGrid(e), nx = Math.round(gx - edrag.ox), ny = Math.round(gy - edrag.oy), g = edrag.g;
  const overTray = e.clientY > $('#editbar').getBoundingClientRect().top;
  $('#editbar').classList.toggle('drop', overTray);
  if (nx !== +g.dataset.gx || ny !== +g.dataset.gy) moveTo(g, nx, ny);
  footAt(g, !overTray && fits(objRect(g), g));
}, { capture: true });
const edEnd = e => {
  if (!edrag || e.pointerId !== edrag.id) return; e.stopImmediatePropagation();
  const g = edrag.g, overTray = $('#editbar').classList.contains('drop'); $('#editbar').classList.remove('drop'); hideFoot(); g.classList.remove('lifted');
  if (overTray) { moveTo(g, edrag.sx, edrag.sy); toTray(g); play('click'); renderEditBar(); }
  else if (!fits(objRect(g), g)) { moveTo(g, edrag.sx, edrag.sy); settle(g); if (+g.dataset.gx !== edrag.sx || +g.dataset.gy !== edrag.sy) {} toast(tr('edit.no_room'), 'red'); }
  else { settle(g); if (+g.dataset.gx !== edrag.sx || +g.dataset.gy !== edrag.sy) play('click'); }
  edrag = null;
};
W.addEventListener('pointerup', edEnd, { capture: true }); W.addEventListener('pointercancel', edEnd, { capture: true });
W.addEventListener('click', e => { if (editing && !editing.brush) { e.stopPropagation(); e.preventDefault(); } }, { capture: true });
addEventListener('pointerdown', e => { if (!e.target.closest('#elay,#ed-lay')) $('#elay').hidden = true; }, true);
$('#editbtn').onclick = startEdit;
$('#pl-yes').onclick = () => {
  if (pathing) { endPaths(true); return; }
  if (!place || !place.ok) { toast(tr('build.blocked'), 'red'); return; }
  if (place.kind === 'move') {
    const g = place.src, [ox, oy] = PI(+g.dataset.gx, +g.dataset.gy);
    g.dataset.gx = place.gx; g.dataset.gy = place.gy; setPos(g); insertByDepth(g); placeBubble(g);
    endPlace(); toast(tr('build.moved'), 'gold'); render(); return;
  }
  const d = place.def;
  if (busyBuilders() >= S.builders) { toast(tr('ui.no_builder'), 'red'); return; }
  if (S.gold < d.gold) { toast(tr('ui.not_enough_gold'), 'red'); return; }
  if (S.sup < d.sup) { toast(tr('ui.not_enough_supplies'), 'red'); return; }
  if (d.ev) { if (!(S.inv && S.inv[d.key] > 0)) return; S.inv[d.key]--; }
  S.gold -= d.gold; S.sup -= d.sup;
  const g = createBuilding(d, place.gx, place.gy, 'n' + (++newId), 0);
  endPlace(); play('build'); tutFlag.built = true; startTimer(g, d.t * TS.build, 1, true); toast(tr('build.started', { name: tr('buildings.' + d.key + '.name') }) + ' ⏱ ' + fmtT(d.t * TS.build), 'gold');
  render();
};
/* A building can hide behind a taller one (often behind the Great Hall). After a tap, any other building under
   the finger is offered in a small "Also here" bar, so every building can always be reached. */
/* A tap opens the first SOLID thing under the finger. Faint parts of a building (glows, shadows, smoke, outline-only
   shapes) let the tap through, so a bush or rock you can see through them is the one that opens. */
const solidHit = el => {
  if (!el.closest('#colony')) return true;                                     // game buttons, bubbles … always win
  if (!(el instanceof SVGGeometryElement || el instanceof SVGUseElement || el instanceof SVGTextElement || el instanceof SVGImageElement)) return false;
  const cs = getComputedStyle(el); if (cs.pointerEvents === 'none' || cs.visibility === 'hidden') return false;
  if (el instanceof SVGGeometryElement && (cs.fill === 'none' || +cs.fillOpacity < 0.45)) return false;
  let op = 1; for (let q = el; q && q.id !== 'colony'; q = q.parentElement) op *= +getComputedStyle(q).opacity;
  return op >= 0.45;
};
window.__solidHit = solidHit;   // test hook
W.addEventListener('click', e => {
  if (dragged || place || expanding || pathing || editing || document.body.classList.contains('visiting')) return;
  const first = document.elementsFromPoint(e.clientX, e.clientY).find(solidHit), want = first && first.closest('#colony .obj'), got = e.target.closest && e.target.closest('.obj');
  if (want && got && want !== got && (want.classList.contains('bld') || want.closest('#colony'))) {
    e.stopPropagation(); e.preventDefault(); play('click'); if (want.classList.contains('bld')) openBuilding(want); else openObj(want); return;
  }
  const seen = []; for (const el of document.elementsFromPoint(e.clientX, e.clientY)) { const o = el.closest && el.closest('.obj'); if (o && !seen.includes(o)) seen.push(o); }
  showBehind(seen.slice(1));   // anything else under the finger: buildings, decorations, bushes and rocks
}, { capture: true });
function showBehind(list) {
  const b = $('#behind'); clearTimeout(showBehind.t);
  if (!list.length) { b.hidden = true; return; }
  b.innerHTML = `<span class="t3">${tr('ui.also_here')}</span>` + list.slice(0, 3).map((g, i) => `<button class="btn blue mini" data-bh="${i}"><span class="t3">${tr('buildings.' + keyOf(g) + '.name')}</span></button>`).join('');
  $$('#behind [data-bh]').forEach(x => x.onclick = e => { e.stopPropagation(); const g = list[+x.dataset.bh]; b.hidden = true; closePanels(); play('click'); if (g.classList.contains('bld')) openBuilding(g); else openObj(g); });
  b.hidden = false; showBehind.t = setTimeout(() => { b.hidden = true; }, 8000);
}
$('#r-kplus').onclick = e => { e.stopPropagation(); const p = $('#r-kpop'); p.hidden = !p.hidden; if (!p.hidden) { p.innerHTML = knowBuyHTML(); bindKnowBuy(p, () => { p.innerHTML = knowBuyHTML(); bindKnowBuy(p, null); renderResearch(); }); } play('click'); };
addEventListener('pointerdown', e => { if (!e.target.closest('#r-kpop,#r-kplus')) $('#r-kpop').hidden = true; }, true);
$('#b-move').onclick = () => {
  const g = cur; if (!g || g.dataset.b === 'town_hall') return;
  if (ups.has(g)) { toast(tr('build.busy'), 'red'); return; }
  closePanels(); startPlace({ kind: 'move', src: g });
};

/* ---------- level decorations: every upgrade adds a little more to a building ---------- */
function decorate(g) {
  g.querySelectorAll('.lvdeco').forEach(e => e.remove()); g.classList.remove('lv5');
  if (typeof S !== 'undefined') { eraDress(g); addLife(g); }
  const lvl = Math.min(5, +g.dataset.lvl || 0); if (lvl < 2 || !g.classList.contains('bld')) return;
  // no props around levelled buildings any more (the level shows in the info panel); level 5 still gets a soft glow
  if (lvl >= 5) g.classList.add('lv5');
}
$$('.bld').forEach(decorate);

/* ---------- land: plots, clearing obstacles, decorations ---------- */
const TER = %TERRAIN%, OBST = %OBST%, IC = ISL / 3;                 // island = IC × IC cells of 3×3 tiles
var expanding = false;
const isIsland = (i, j) => i >= 0 && j >= 0 && i < IC && j < IC;
const hasPlot = (i, j) => S.plots.some(([a, b]) => a === i && b === j);
const isLand = (i, j) => isIsland(i, j) || hasPlot(i, j);
const inLand = (x, y) => isLand(Math.floor(x / 3), Math.floor(y / 3));   // land cells line up with the building grid: cell i covers tiles 3i..3i+3
function plotSVG(i, j, ox = 0, oy = 0, solo = false) {
  const gx = 3 * i + ox / 32, gy = 3 * j + oy / 32;
  const T = PI(gx, gy), R = PI(gx + 3, gy), B = PI(gx + 3, gy + 3), L = PI(gx, gy + 3);
  const nb = (a, b) => !solo && isLand(a, b), o = TER.out, f = p => p.map(q => q.join(',')).join(' ');
  let s = '';
  const face = (a, b, fill, shade, seed) => {      // dirt lip + rocky cliff under a front edge
    const lip = 9, pts = [];
    for (let k = 0; k <= 6; k++) { const t = k / 6, x = a[0] + (b[0] - a[0]) * t, y = a[1] + (b[1] - a[1]) * t;
      pts.push([x, y + lip + 34 + 22 * Math.sin((k + seed) * 2.1) * (k % 6 ? 1 : 0.3)]); }
    s += `<polygon points="${f([a, b, [b[0], b[1] + lip], [a[0], a[1] + lip]])}" fill="${shade}" stroke="${o}" stroke-width="2"/>`;
    s += `<polygon points="${f([[a[0], a[1] + lip], [b[0], b[1] + lip], ...pts.reverse()])}" fill="${fill}" stroke="${o}" stroke-width="2" stroke-linejoin="round"/>`;
  };
  if (!nb(i, j + 1)) face(L, B, TER.cliff, TER.dirtL, i * 3 + j);
  if (!nb(i + 1, j)) face(B, R, TER.cliffR, TER.dirtR, i + j * 5);
  s += `<polygon points="${f([T, R, B, L])}" fill="${TER.grass}"/>`;
  const edge = (a, b, open) => open ? `<path d="M${a.join(',')} L${b.join(',')}" stroke="${o}" stroke-width="2.2"/>` : '';
  s += edge(T, L, !nb(i - 1, j)) + edge(T, R, !nb(i, j - 1)) + edge(L, B, !nb(i, j + 1)) + edge(B, R, !nb(i + 1, j));
  for (let k = 0; k < 7; k++) {                   // a few tufts
    const [x, y] = PI(gx + 0.4 + ((k * 37 + i * 11) % 22) / 10, gy + 0.4 + ((k * 53 + j * 7) % 22) / 10);
    s += `<path d="M${x - 3},${y} L${x - 1},${y - 5} M${x},${y} L${x + 1},${y - 6} M${x + 3},${y} L${x + 3.5},${y - 4}" stroke="${TER.tuft}" stroke-width="1.2" fill="none"/>`;
  }
  return s;
}
function renderPlots() {
  const back = $('#plotsBack'), front = $('#plotsFront'); back.innerHTML = ''; front.innerHTML = '';
  const list = [...S.plots].sort((a, b) => (a[0] + a[1]) - (b[0] + b[1]));
  let bs = '', fs = '', seams = '';
  for (const [i, j] of list) {
    const svg = `<g class="plot">${plotSVG(i, j)}</g>`;
    if (i < 0 || j < 0) bs += svg; else fs += svg;
    // cover the island's outline where a plot touches it
    const gx = 3 * i, gy = 3 * j;
    const seam = (a, b) => { seams += `<path d="M${a.join(',')} L${b.join(',')}" stroke="${TER.grass_c}" stroke-width="5" stroke-linecap="round"/>`; };
    if (isIsland(i + 1, j)) seam(PI(gx + 3, gy + 0.08), PI(gx + 3, gy + 2.92));
    if (isIsland(i - 1, j)) seam(PI(gx, gy + 0.08), PI(gx, gy + 2.92));
    if (isIsland(i, j + 1)) seam(PI(gx + 0.08, gy + 3), PI(gx + 2.92, gy + 3));
    if (isIsland(i, j - 1)) seam(PI(gx + 0.08, gy), PI(gx + 2.92, gy));
  }
  back.innerHTML = bs; front.innerHTML = fs + seams;
}
const plotCoinPrice = () => Math.round(2500 * Math.pow(1.5, S.plotsCoin) / 100) * 100;
const plotGemPrice = () => 90 * (S.plotsGem + 1);
const PLOTS_PER_ERA = 8, plotMax = () => S.era * PLOTS_PER_ERA;   // each era opens a few more plots of land
function startExpand() {
  if (S.plots.length >= plotMax()) { toast(tr('land.cap_reached'), 'red'); return; }
  expanding = true; document.body.classList.add('placing');
  $('#pl-name').textContent = tr('land.expand'); $('#pl-hint').textContent = tr('land.hint'); $('#pl-yes').style.display = 'none';
  const g = document.createElementNS(NS, 'g'); g.id = 'expandG'; let h = '';
  for (let i = -3; i < IC + 3; i++) for (let j = -3; j < IC + 3; j++) {
    if (isLand(i, j) || !(isLand(i - 1, j) || isLand(i + 1, j) || isLand(i, j - 1) || isLand(i, j + 1))) continue;
    const gx = 3 * i, gy = 3 * j, f = p => p.map(q => q.join(',')).join(' ');
    const [cx, cy] = PI(gx + 1.5, gy + 1.5);
    h += `<g class="cand" data-cell="${i},${j}"><polygon points="${f([PI(gx, gy), PI(gx + 3, gy), PI(gx + 3, gy + 3), PI(gx, gy + 3)])}" fill="#8FEA6A" fill-opacity=".35" stroke="#fff" stroke-width="3" stroke-dasharray="10 6"/>
      <circle cx="${cx}" cy="${cy}" r="17" fill="#23A05A" stroke="#1E1A26" stroke-width="3"/><path d="M${cx - 8},${cy} H${cx + 8} M${cx},${cy - 8} V${cy + 8}" stroke="#fff" stroke-width="4" stroke-linecap="round"/></g>`;
  }
  g.innerHTML = h; $('#colony').insertBefore(g, $('#bubbles'));
  g.querySelectorAll('.cand').forEach(c => c.addEventListener('click', e => { if (dragged) return; e.stopPropagation(); offerPlot(...c.dataset.cell.split(',').map(Number)); }));
}
function endExpand() { expanding = false; const g = $('#expandG'); if (g) g.remove(); $('#pl-yes').style.display = ''; document.body.classList.remove('placing'); }
function offerPlot(i, j) {
  const b = $('#plot-btns'), cp = plotCoinPrice(), gp = plotGemPrice();
  b.innerHTML = (S.plotsFree > 0 ? `<button class="btn" data-pay="free"><span class="t3">${tr('land.use_free', { n: S.plotsFree })}</span></button>` : '') +
    `<button class="btn blue" data-pay="coin">${ICON('coin')}<span class="t3">${nf(cp)}</span></button>` +
    `<button class="btn gold" data-pay="gem">${ICON('gem')}<span class="t3">${gp}</span></button>`;
  b.querySelectorAll('[data-pay]').forEach(x => x.onclick = () => {
    const how = x.dataset.pay;
    if (how === 'coin' && S.gold < cp) { toast(tr('ui.not_enough_gold'), 'red'); return; }
    if (how === 'gem' && S.gem < gp) { toast(tr('ui.not_enough_gems'), 'red'); return; }
    if (how === 'free') S.plotsFree--; else if (how === 'coin') { S.gold -= cp; S.plotsCoin++; } else { S.gem -= gp; S.plotsGem++; }
    S.plots.push([i, j]); renderPlots(); closePanels(); endExpand(); gainXP(20); toast(tr('land.added'), 'gold'); render();
  });
  openPanel('plot');
}
$('#pl-no').addEventListener('click', () => { if (expanding) endExpand(); });

const CLEAR = { pine: { gold: 150, t: 6 }, oak: { gold: 200, t: 8 }, bush: { gold: 50, t: 3 }, rock: { gold: 300, t: 12 } };
let curObj = null;
function objThumb(g, el) {
  el.innerHTML = ''; const bb = g.getBBox(), pad = 10, sv = document.createElementNS(NS, 'svg');
  sv.setAttribute('viewBox', `${bb.x - pad} ${bb.y - pad} ${bb.width + pad * 2} ${bb.height + pad * 2}`);
  const cl = g.cloneNode(true); cl.removeAttribute('transform'); cl.removeAttribute('class'); sv.appendChild(cl); el.appendChild(sv);
}
function openObj(g) {
  curObj = g; const n = g.dataset.n, btns = $('#o-btns');
  $('#o-title').textContent = tr('buildings.' + n + '.name'); objThumb(g, $('#o-thumb'));
  if (g.dataset.nat) {
    const c = CLEAR[n] || CLEAR.bush;
    $('#o-desc').textContent = tr('clear.desc');
    $('#o-info').innerHTML = `<span>⏱ ${fmtT(c.t * TS.clear)}</span><span>🎁 ${tr('clear.rewards')}</span>`;
    btns.innerHTML = ups.has(g) ? `<button class="btn gold" id="o-fin"><span class="t3">${tr('ui.finish_now')}</span>${ICON('gem')}<span class="t3">${gemCost((ups.get(g).end - Date.now()) / 1000)}</span></button>` : `<button class="btn" id="o-clear">${ICON('coin')}<span class="t3">${nf(c.gold)}</span><span class="t3">${tr('clear.button')}</span></button>`;
    const fin = $('#o-fin'); if (fin) fin.onclick = () => { const u = ups.get(g); if (!u) return; const c = gemCost((u.end - Date.now()) / 1000); if (S.gem < c) { toast(tr('ui.not_enough_gems'), 'red'); return; } S.gem -= c; u.end = Date.now(); tick(); closePanels(); };
    const b = $('#o-clear'); if (b) b.onclick = () => {
      if (busyBuilders() >= S.builders) { toast(tr('ui.no_builder'), 'red'); return; }
      if (S.gold < c.gold) { toast(tr('ui.not_enough_gold'), 'red'); return; }
      S.gold -= c.gold; closePanels(); startTimer(g, c.t * TS.clear * (rDone('s18_patrol') ? 0.5 : 1), 0, 'clear'); render();
    };
  } else {
    const def = BUILD.find(x => x.key === n), refund = def ? Math.round(def.gold / 2) : 0;
    $('#o-desc').textContent = tr('buildings.' + n + '.desc');
    $('#o-info').innerHTML = `<span>${tr('decor.info')}</span>`;
    btns.innerHTML = `<button class="btn blue" id="o-move"><span class="t3">${tr('ui.move')}</span></button>
      <button class="btn gold" id="o-sell"><span class="t3">${tr('decor.sell')}</span>${ICON('coin')}<span class="t3">${nf(refund)}</span></button>`;
    $('#o-move').onclick = () => { closePanels(); startPlace({ kind: 'move', src: g }); };
    $('#o-sell').onclick = () => { S.gold = Math.min(capG(), S.gold + refund); removeObj(g); closePanels(); toast(tr('decor.sold', { n: nf(refund) }), 'gold'); render(); };
  }
  openPanel('obs');
}
function removeObj(g) {
  const id = g.dataset.id; if (!/^[no]/.test(id)) S.removed.push(id);
  const b = bubbleOf(g); if (b) b.remove(); g.remove();
}
function finishClear(g) {
  const got = [{ k: 'xp', n: 8 }];
  if (g.dataset.n === 'rock' || Math.random() < 0.5) got.push({ k: 'supplies', n: Math.round(rnd(20, 60)) });
  if (Math.random() < (rDone('s_axes') ? 0.03 : 0.015) * (S.cls === 'forge' ? 2 : 1)) got.push({ k: randPart(), n: 1 });
  if (Math.random() < 0.01) got.push({ k: 'gem', n: 1 });
  got.forEach(grant); removeObj(g); dailyBump('clear');
  toast(tr('clear.done') + '  ' + got.map(r => r.k === 'xp' ? `+${r.n} XP` : `+${r.n} ` + (r.k === 'gem' ? '💎' : r.k === 'supplies' ? tr('resources.supplies') : tr('vault.' + r.k))).join('  '), 'gold');
  render();
}
function createObstacle(n, gx, gy, id) {
  const g = document.createElementNS(NS, 'g'); g.setAttribute('class', 'obj');
  Object.assign(g.dataset, { n, gx, gy, ax: 0, ay: 0, w: 1, d: 1, id, nat: 1 });
  g.innerHTML = OBST[n]; setPos(g); insertByDepth(g); return g;
}
$('#colony').addEventListener('click', e => {
  if (dragged || place || expanding) return;
  const g = e.target.closest('.obj'); if (!g || g.classList.contains('bld')) return;
  e.stopPropagation(); openObj(g);
});
// new obstacles appear now and then on free land (a few per day in the real game; faster in this preview)
setInterval(() => {
  if (!loaded || place || expanding || Date.now() < S.nextSpawn) return;
  if (S.nextSpawn && $$('.obj[data-nat]').length < 40) {
    for (let tries = 0; tries < 60; tries++) {
      let x, y;
      if (S.plots.length && Math.random() < 0.35) { const [i, j] = S.plots[Math.random() * S.plots.length | 0]; x = 3 * i + (Math.random() * 3 | 0); y = 3 * j + (Math.random() * 3 | 0); }
      else { x = Math.random() * (ISL - 1) | 0; y = Math.random() * (ISL - 1) | 0; }
      if (fits({ gx: x, gy: y, w: 1, d: 1 })) { createObstacle(['pine', 'pine', 'rock', 'bush', 'oak'][Math.random() * 5 | 0], x, y, 'o' + (++S.obsN)); break; }
    }
  }
  S.nextSpawn = Date.now() + rnd(6, 12) * 60000 * TS.spawn; render();
}, 5000);

/* ---------- Trading Stall (Hay Day-style market) ----------
   Sell: choose goods, quantity and your price (1 … +30 % above the merchant's price). Cheaper offers sell faster.
   Instant sell: the Wandering Merchant pays the base price right away.
   Buy: the Sky Herald lists neighbours' offers. (Neighbours are simulated until the multiplayer server exists.) */
const PRICE = { bolt: 260, hinge: 400, vlock: 650, flour: 10, vegetables: 8, fruit: 9, bread: 30, veg_pie: 70, apple_pie: 80, honey_cake: 120, honey: 25, honey_loaf: 150, yarn: 60, feast: 600, glowcaps: 12, glowcap_stew: 85, rootbrew: 110, aether_cloth: 170, rune_cloak: 420, festival_chest: 2400, starore: 14, miner_pie: 160, rune_ingot: 120, aether_lantern: 300, rune_tools: 380, skyforged_blade: 1100, armory_crate: 5200, volt_milk: 16, rune_butter: 110, star_cheese: 200, cream_cake: 300, ion_preserve: 260, smoked_cheese: 480, market_hamper: 8800, skytimber: 18, rune_planks: 75, shieldbread: 380, rune_shield: 520, skyship_rigging: 700, export_cargo: 22000, aether_shard: 22, rune_ring: 900, jarl_circlet: 2600, star_mead: 420, royal_mead: 1300, honeyroast: 1100, jarl_regalia: 40000, emberstone: 26, starsteel_gear: 700, steam_core: 2200, rune_clockwork: 2800, guild_pasty: 900, guild_automaton: 65000, cloud_silk: 30, sky_sail: 1200, storm_canvas: 2600, aether_engine: 5200, sky_rations: 1500, rune_skyship: 100000, starbloom: 34, seer_elixir: 1100, aether_ink: 1500, rune_scroll: 2800, star_atlas: 9000, codex_stars: 150000, skymarble: 40, marble_block: 600, jarl_statue: 4800, crown_jewels: 9000, royal_banquet: 4200, starsteel_throne: 240000, liquid_aether: 48, aether_cell: 6000, vigor_elixir: 3800, rune_alloy: 4500, aether_tart: 2600, philosopher_engine: 400000, quicksilver: 55, rune_circuit: 3800, servo_core: 12000, drone_kit: 9000, gear_pie: 3200, rune_golem: 640000, storm_charge: 62, thunder_cell: 10000, storm_lantern: 14000, stormsteel: 9500, thunderbread: 2400, storm_engine: 1000000, prism_sand: 70, rune_glass: 2600, stained_window: 15000, star_lens: 18000, prism_candy: 1800, grand_orrery: 1600000, golden_honey: 80, golden_mead: 6000, sunfire_mead: 24000, gilded_relic: 16000, golden_honeycake: 3600, feast_of_ages: 2500000, cloud_pearl: 90, pearl_charm: 9000, raid_glider: 22000, sky_harpoon: 16000, cloud_puffs: 4200, corsair_flagship: 3500000, obsidian: 100, obsidian_block: 15000, battle_standard: 26000, dragonglass: 14000, ember_bun: 3600, obsidian_throne: 5000000, wyvern_scale: 110, wyvern_saddle: 14000, rider_armor: 30000, scale_mail: 16000, skyrider_pie: 4000, wyvern_armada: 7000000, dragonfire: 120, dragon_egg: 24000, egg_lantern: 40000, dragonsteel: 26000, dragonfire_roast: 4800, dragon_crown: 10000000, star_crystal: 130, resonance_core: 22000, prism_heart: 48000, crystal_chime: 20000, crystal_sugarcake: 5200, heart_of_sky: 15000000, wool: 15,  tools: 60, cloth: 50 };
const isPart = k => !!PARTS[k];
const haveOf = k => isPart(k) ? S.parts[k] : (S.store[k] || 0);
const addOf = (k, n) => { if (isPart(k)) addPart(k, n); else S.store[k] = (S.store[k] || 0) + n; };
for (const [g, d] of Object.entries(CL.goods)) if (d.raw) PRICE[g] = d.price;
for (const r of CL.recipes) PRICE[r.out] = Math.round(1.55 * Object.entries(r.need).reduce((a, [g, n]) => a + (PRICE[g] || 10) * n, 0) + r.t * 0.4);   // class goods are worth more
const iconOf = k => isPart(k) ? k : GOOD_ICON[k];
const nameOf = k => isPart(k) ? tr('vault.' + k) : tr('goods.' + k);
const roomFor = (k, q) => isPart(k) ? S.parts[k] + q <= partCap() : storeUsed() + q <= capB();
const NEIGH = [['Lena', '#E8463A'], ['Marco', '#2F63D6'], ['Sofia', '#3E9B1F'], ['Erik', '#0FA3C4'], ['Ingrid', '#7B45E0'], ['Bjorn', '#F29A1E'], ['Astrid', '#C0503A'], ['Leif', '#4A5C82']];
/* Stall slots (like Hay Day's roadside shop): 4 to start, +1 from the Market Criers research, +1 per invited friend
   who finished the tutorial (up to 6), +1 every 3 stall levels (up to 4), and up to 6 more for Stargems (each dearer). */
const GEM_SLOTS = [25, 50, 90, 140, 200, 280];
const stallLvl = () => +(($('.bld[data-b=trading_stall]') || { dataset: {} }).dataset.lvl || 1);
const stallLvlSlots = lvl => Math.min(3, Math.floor(lvl / 5));
const stallWait = lvl => Math.max(0.8, 1 - 0.02 * (lvl - 1));     // each stall level: buyers' offers come 2% sooner (up to 20%)
const invSlots = () => Math.min(6, S.invTotal || 0);
const stallSlots = () => 4 + (rDone('s_criers') ? 1 : 0) + invSlots() + stallLvlSlots(stallLvl()) + (S.stall.gemSlots || 0);
let mtab = 'stall', sell = null, FRS = null, WRS = null;
async function buyListing(o, b, after) {     // buy another player's offer (World Market or a friend's)
  if (!o) return; if (S.gold < o.price) { toast(tr('ui.not_enough_gold'), 'red'); return; } if (!roomFor(o.k, o.q)) { toast(tr('market.storage_full'), 'red'); return; }
  b.disabled = true;
  const r = await api('/api/stall/buy', { id: o.id }).catch(() => ({ status: 0, data: {} }));
  if (r.status !== 200) toast(socErr(r.data), 'red');
  else { S.gold -= r.data.price; addOf(r.data.k, r.data.q); toast(tr('market.you_bought', { n: r.data.q, item: nameOf(r.data.k) }), 'gold'); gainXP(2); play('coin'); render(); saveNow(); }
  await after();
}
const basePrice = (k, q) => Math.round(PRICE[k] * (1 + 0.1 * stars(k)) * (S.cls === 'trader' ? 1.2 : 1)) * q;   // mastery stars make goods worth more
const maxPrice = (k, q) => Math.ceil(basePrice(k, q) * 1.3);
const MERCHANT = 0.7;      // the Wandering Merchant buys at once, but only pays 70%
const rnd = (a, b) => a + Math.random() * (b - a);
/* Buyers (other villages) don't buy on their own any more: when goods sit unsold for a while, a buyer makes an OFFER a
   little under your price, which you accept or decline. Cheaper goods get offers sooner. Friends can buy at full price. */
function offerWait(k, q, price) {
  const r = price / basePrice(k, q), m = r <= 0.8 ? rnd(45, 75) : r <= 1 ? rnd(60, 120) : r <= 1.15 ? rnd(90, 150) : rnd(120, 180);
  return m * 60 * (rDone('s4_fair') ? 0.5 : 1) * stallWait(stallLvl()) / (FAST ? 60 : 1);
}
/* Two stores on your stall (like Hay Day's roadside shop + a friends' board):
   the World Market (everyone can buy, and buyers from other villages make offers) and Friends only (3 slots, 4 in an alliance). */
const FRIEND_SLOTS = () => 3 + (S.ally ? 1 : 0);
const itemsOf = sc => sc === 'friends' ? (S.stall.fitems = S.stall.fitems || []) : S.stall.items;
const allItems = () => [...S.stall.items, ...(S.stall.fitems || [])];
function marketTick() {
  if (!loaded) return;
  const now = Date.now(); let changed = false;
  if (S.stall.items.length > stallSlots()) S.stall.items.length = Math.max(stallSlots(), S.stall.items.reduce((m, it, i) => it ? i + 1 : m, 0));
  for (const it of S.stall.items) if (it && !it.sold && !it.offer) {      // buyers' offers come only to the World Market
    if (!it.nextOffer) it.nextOffer = (it.at || now) + offerWait(it.k, it.q, it.price) * 1000;
    if (now >= it.nextOffer) {
      const [from] = NEIGH[Math.random() * NEIGH.length | 0];
      it.offer = { from, price: Math.max(1, Math.round(it.price * rnd(0.85, 0.95))) }; changed = true;
      toast(tr('market.offer_toast', { name: from, n: it.q, item: nameOf(it.k), g: nf(it.offer.price) }), 'gold');
    }
  }
  if (S.herald.until < now) refreshHerald();
  const n = allItems().filter(it => it && (it.sold || it.offer)).length, mb = $('#mbadge');
  mb.textContent = n; mb.style.display = n ? '' : 'none';
  if (changed) { render(); scheduleSave(); if ($('#p-market').classList.contains('on') && !sell && mtab === 'stall') renderMarket(); }
  if ($('#p-market').classList.contains('on') && mtab === 'herald') { const t = $('#hclock'); if (t) t.textContent = fmtT((S.herald.until - now) / 1000); }
}
async function stallSync() {     // which of my listings did friends buy?
  if (!onServer() || !allItems().some(it => it && it.sid && !it.sold)) return;
  const r = await api('/api/stall/mine').catch(() => null); if (!r || r.status !== 200) return;
  const sold = new Map(r.data.items.filter(x => x.sold).map(x => [x.id, x.buyer]));
  let ch = false;
  for (const it of allItems()) if (it && it.sid && !it.sold && sold.has(it.sid)) {
    it.sold = true; it.buyer = sold.get(it.sid); it.friend = 1; it.offer = null; ch = true;
    toast(tr('market.bought_yours', { name: it.buyer, n: it.q, item: nameOf(it.k) }), 'gold');
  }
  if (ch) { render(); saveNow(); if ($('#p-market.on') && !sell && mtab === 'stall') renderMarket(); }
}
/* The Sky Herald (like Greg's paper in Hay Day): a few village stalls' offers, new every 12 hours. */
const HERALD_H = 12, HERALD_GEMS = 50;
function refreshHerald() {
  const goods = Object.keys(S.store).filter(k => PRICE[k] && goodOK(k));
  if (!goods.length) goods.push('flour', 'vegetables');
  S.herald.offers = Array.from({ length: 8 }, (_, i) => {
    const [from, col] = NEIGH[(Math.random() * NEIGH.length | 0)], k = Math.random() < 0.06 ? randPart() : goods[Math.random() * goods.length | 0];
    const q = isPart(k) ? 1 : PRICE[k] >= 60 ? 1 + (Math.random() * 2 | 0) : 2 + (Math.random() * 6 | 0);
    return { id: Date.now() + i, from, col, k, q, price: Math.max(1, Math.round(basePrice(k, q) * rnd(1, 1.3))) };
  });
  S.herald.until = Date.now() + HERALD_H * 3600000 / (FAST ? 60 : 1);
}
function renderMarket() {
  if (S.stall.gemSlots === undefined) S.stall.gemSlots = Math.max(0, (S.stall.slots || 4) - 4 - (rDone('s_criers') ? 1 : 0));
  const tabs = ['stall', ...(onServer() ? ['world', 'friends'] : []), 'herald'];
  if (!tabs.includes(mtab)) mtab = 'stall';
  $('#mtabs').innerHTML = tabs.map(t => `<button class="tab t3 ${t === mtab ? 'on' : ''}" data-mtab="${t}">${tr('market.tab_' + t)}</button>`).join('');
  $$('[data-mtab]').forEach(b => b.onclick = () => { mtab = b.dataset.mtab; sell = null; renderMarket(); });
  const body = $('#mbody');
  if (sell) return renderSell();
  if (mtab === 'stall') {
    const slot = (it, i, sc) => !it ? `<button class="slot" data-empty="${i}" data-sc="${sc}"><span class="addp t3">+</span><small>${tr('market.sell_goods')}</small></button>`
      : it.sold ? `<div class="slot sold">${ICON('coin')}<span class="t3 qn">${tr('market.sold_to', { name: it.buyer })}</span>
          <button class="btn mini" data-collect="${i}" data-sc="${sc}">${ICON('coin')}<span class="t3">+${nf(it.price)}</span></button></div>`
      : it.offer ? `<div class="slot offer">${ICON(iconOf(it.k))}<span class="t3 qn">${it.q}× ${nameOf(it.k)}</span>
          <small>${tr('market.offer_from', { name: it.offer.from })}</small><span class="pr t3">${ICON('coin')}${nf(it.offer.price)}</span><small class="asked">${tr('market.you_asked', { n: nf(it.price) })}</small>
          <div class="ofb"><button class="btn red mini" data-decline="${i}" data-sc="${sc}"><span class="t3">✖</span></button><button class="btn mini" data-accept="${i}" data-sc="${sc}"><span class="t3">${tr('market.accept_offer')}</span></button></div></div>`
      : `<div class="slot full ${sc}"><button class="wd" data-withdraw="${i}" data-sc="${sc}" aria-label="Withdraw">✖</button>${ICON(iconOf(it.k))}
          <span class="t3 qn">${it.q}× ${nameOf(it.k)}</span><span class="pr t3">${ICON('coin')}${nf(it.price)}</span><small>${tr(sc === 'friends' ? 'market.waiting_friends' : 'market.waiting')}</small></div>`;
    let html = '';
    const n = stallSlots();
    for (let i = 0; i < n; i++) html += slot(S.stall.items[i], i, 'world');
    if ((S.stall.gemSlots || 0) < GEM_SLOTS.length) html += `<button class="slot lockd" id="unlock-slot">${ICON('lock')}<small>${tr('market.more_slot')}</small>
        <span class="btn gold mini">${ICON('gem')}<span class="t3">${GEM_SLOTS[S.stall.gemSlots || 0]}</span></span></button>`;
    let fhtml = ''; for (let i = 0; i < FRIEND_SLOTS(); i++) fhtml += slot(itemsOf('friends')[i], i, 'friends');
    const more = [invSlots() < 6 ? tr('market.slots_invite', { n: invSlots() }) : '', stallLvlSlots(stallLvl()) < 3 ? tr('market.slots_level') : ''].filter(Boolean).join(' · ');
    body.innerHTML = `<div class="mgh"><b class="t3">🌍 ${tr('market.world')}</b><small>${tr(onServer() ? 'market.world_sub' : 'market.world_sub_guest')}</small></div><div class="slots">${html}</div>`
      + (onServer() ? `<div class="mgh fr"><b class="t3">🤝 ${tr('market.friends_only')}</b><small>${tr('market.friends_only_sub', { n: FRIEND_SLOTS() })}</small></div><div class="slots">${fhtml}</div>` : '')
      + `<p class="mnote">${tr('market.slots_info', { n })}${more ? ' ' + more : ''}</p>`;
    const IT = b => itemsOf(b.dataset.sc);
    $$('[data-empty]').forEach(b => b.onclick = () => { sell = { slot: +b.dataset.empty, scope: b.dataset.sc, k: null, q: 1, price: 1 }; renderMarket(); });
    $$('[data-collect]').forEach(b => b.onclick = () => {
      const L = IT(b), i = +b.dataset.collect, it = L[i]; S.gold = Math.min(capG(), S.gold + it.price); L[i] = null;
      if (it.sid && onServer()) api('/api/stall/done', { id: it.sid }).catch(() => {});
      toast('+' + nf(it.price) + ' ' + tr('resources.gold'), 'gold'); gainXP(3); dailyBump('sell'); render(); renderMarket(); marketTick();
    });
    $$('[data-accept]').forEach(b => b.onclick = async () => {
      const it = IT(b)[+b.dataset.accept]; if (!it || !it.offer) return; b.disabled = true;
      if (it.sid && onServer()) {   // a player may have bought it meanwhile
        const r = await api('/api/stall/take', { id: it.sid }).catch(() => null);
        if (r && r.status === 200 && !r.data.ok && r.data.sold) { it.sold = true; it.buyer = r.data.buyer; it.friend = 1; it.offer = null; renderMarket(); return; }
      }
      it.sold = true; it.buyer = it.offer.from; it.price = it.offer.price; it.offer = null; it.sid = 0; play('coin'); render(); renderMarket(); scheduleSave();
    });
    $$('[data-decline]').forEach(b => b.onclick = () => { const it = IT(b)[+b.dataset.decline]; it.offer = null; it.nextOffer = Date.now() + offerWait(it.k, it.q, it.price) * 1000; render(); renderMarket(); scheduleSave(); });
    $$('[data-withdraw]').forEach(b => b.onclick = async () => {
      const L = IT(b), i = +b.dataset.withdraw, it = L[i];
      if (!roomFor(it.k, it.q)) { toast(tr('market.storage_full'), 'red'); return; }
      if (it.sid && onServer()) {
        const r = await api('/api/stall/take', { id: it.sid }).catch(() => null);
        if (r && r.status === 200 && !r.data.ok && r.data.sold) { it.sold = true; it.buyer = r.data.buyer; it.friend = 1; renderMarket(); return; }
      }
      addOf(it.k, it.q); L[i] = null; render(); renderMarket();
    });
    const u = $('#unlock-slot');
    if (u) u.onclick = () => { const c = GEM_SLOTS[S.stall.gemSlots || 0]; if (S.gem < c) { toast(tr('ui.not_enough_gems'), 'red'); return; }
      S.gem -= c; S.stall.gemSlots = (S.stall.gemSlots || 0) + 1; toast(tr('market.slot_unlocked'), 'gold'); render(); renderMarket(); };
  } else if (mtab === 'world') {
    body.innerHTML = `<div class="herald-h"><span>🌍 ${tr('market.world_tab_sub')}</span><button class="btn blue mini" id="wrefresh"><span class="t3">↻ ${tr('market.refresh')}</span></button></div><div id="wlist"><div class="empty">…</div></div>`;
    const fill = () => { const box = $('#wlist'); if (!box) return;
      box.innerHTML = WRS && WRS.length ? WRS.map((o, i) => { const poor = S.gold < o.price, full = !roomFor(o.k, o.q);
        return `<div class="mrow">${avatar(o.name)}<span class="gi">${ICON(iconOf(o.k) || 'lock')}</span>
          <div class="mt t3">${o.q}× ${nameOf(o.k)}<small>${tr('market.stall_of', { name: esc(o.kingdom || o.name) })}</small></div>
          <button class="btn ${poor || full ? '' : 'blue'}" data-wbuy="${i}" ${poor || full ? 'disabled' : ''}>${ICON('coin')}<span class="t3">${nf(o.price)}</span></button></div>`; }).join('')
        : `<div class="empty">${tr('market.world_empty')}</div>`;
      $$('[data-wbuy]').forEach(b => b.onclick = () => buyListing(WRS[+b.dataset.wbuy], b, async () => { WRS.splice(+b.dataset.wbuy, 1); fill(); }));
    };
    const load = async () => { const r = await api('/api/stall/world').catch(() => null); WRS = r && r.status === 200 ? r.data.items.filter(o => PRICE[o.k] || isPart(o.k)) : []; WRS.at = Date.now(); fill(); };
    $('#wrefresh').onclick = () => { if (WRS && Date.now() - (WRS.at || 0) < 20000) { toast(tr('market.refresh_wait'), 'red'); return; } play('click'); load(); };
    if (WRS && Date.now() - (WRS.at || 0) < 120000) fill(); else load();
  } else if (mtab === 'friends') {
    body.innerHTML = `<div class="herald-h"><span>🤝 ${tr('market.friends_sub')}</span></div><div id="frsl">${FRS ? '' : '<div class="empty">…</div>'}</div>`;
    const fill = () => {
      const box = $('#frsl'); if (!box) return;
      box.innerHTML = FRS && FRS.length ? FRS.map((o, i) => { const poor = S.gold < o.price, full = !roomFor(o.k, o.q);
        return `<div class="mrow">${avatar(o.name)}<span class="gi">${ICON(iconOf(o.k) || 'lock')}</span>
          <div class="mt t3">${o.q}× ${nameOf(o.k)}<small>${tr('market.stall_of', { name: esc(o.kingdom || o.name) })}${o.scope === 'friends' ? ' · 🤝' : ''}</small></div>
          <button class="btn ${poor || full ? '' : 'blue'}" data-fbuy="${i}" ${poor || full ? 'disabled' : ''}>${ICON('coin')}<span class="t3">${nf(o.price)}</span></button></div>`; }).join('')
        : `<div class="empty">${tr('market.friends_empty')}</div>`;
      $$('[data-fbuy]').forEach(b => b.onclick = () => buyListing(FRS[+b.dataset.fbuy], b, async () => { await loadFRS(); fill(); }));
    };
    const loadFRS = async () => { const r = await api('/api/stall/friends').catch(() => null); FRS = r && r.status === 200 ? r.data.items.filter(o => PRICE[o.k] || isPart(o.k)) : []; };
    if (FRS) fill(); loadFRS().then(fill);
  } else {
    const now = Date.now();
    body.innerHTML = `<div class="herald-h"><span>📰 ${tr('market.herald_sub')}</span><span>⏱ ${tr('market.herald_new')} <b id="hclock">${fmtT((S.herald.until - now) / 1000)}</b>
        <button class="btn gold mini" id="hnew"><span class="t3">${tr('market.herald_now')}</span>${ICON('gem')}<span class="t3">${HERALD_GEMS}</span></button></span></div>` +
      (S.herald.offers.length ? S.herald.offers.map((o, i) => {
        const poor = S.gold < o.price, full = !roomFor(o.k, o.q);
        return `<div class="mrow"><div class="ava t3" style="background:${o.col}">${o.from[0]}</div><span class="gi">${ICON(iconOf(o.k))}</span>
          <div class="mt t3">${o.q}× ${nameOf(o.k)}<small>${tr('market.stall_of', { name: o.from })}</small></div>
          <button class="btn ${poor || full ? '' : 'blue'}" data-buy="${i}" ${poor || full ? 'disabled' : ''}>${ICON('coin')}<span class="t3">${nf(o.price)}</span></button></div>`;
      }).join('') : `<div class="empty">${tr('market.herald_empty')}</div>`);
    $('#hnew').onclick = () => { if (S.gem < HERALD_GEMS) { toast(tr('ui.not_enough_gems'), 'red'); return; } S.gem -= HERALD_GEMS; refreshHerald(); play('coin'); render(); renderMarket(); };
    $$('[data-buy]').forEach(b => b.onclick = () => {
      const i = +b.dataset.buy, o = S.herald.offers[i];
      if (S.gold < o.price) { toast(tr('ui.not_enough_gold'), 'red'); return; }
      if (!roomFor(o.k, o.q)) { toast(tr('market.storage_full'), 'red'); return; }
      S.gold -= o.price; addOf(o.k, o.q); S.herald.offers.splice(i, 1);
      toast(tr('market.you_bought', { n: o.q, item: nameOf(o.k) }), 'gold'); gainXP(2); render(); renderMarket();
    });
  }
}
function renderSell() {
  const owned = [...Object.entries(S.store), ...PART_KEYS.map(k => [k, S.parts[k]])].filter(([k, n]) => n > 0 && PRICE[k]);
  if (!sell.k && owned.length) { sell.k = owned[0][0]; sell.q = 1; sell.price = basePrice(sell.k, 1); }
  const body = $('#mbody');
  if (!owned.length) { body.innerHTML = `<button class="btn blue backb" id="mback"><span class="t3">← ${tr('market.back')}</span></button><div class="empty">${tr('market.nothing')}</div>`; $('#mback').onclick = () => { sell = null; renderMarket(); }; return; }
  const k = sell.k, have = haveOf(k), qmax = Math.min(10, have), mx = maxPrice(k, sell.q), fair = basePrice(k, sell.q), quick = Math.max(1, Math.round(fair * MERCHANT));
  sell.q = Math.max(1, Math.min(sell.q, qmax)); sell.price = Math.max(1, Math.min(sell.price, mx));
  const speed = sell.price / fair <= 0.8 ? 'fast' : sell.price / fair <= 1 ? 'normal' : 'slow';
  sell.scope = sell.scope || 'world';
  const freeIn = sc => { const L = itemsOf(sc), n = sc === 'friends' ? FRIEND_SLOTS() : stallSlots(); for (let i = 0; i < n; i++) if (!L[i]) return i; return -1; };
  const storeSw = onServer() ? `<div class="mstore"><span>${tr('market.sell_to')}</span>${['world', 'friends'].map(sc => `<button class="${sell.scope === sc ? 'on' : ''}" data-store="${sc}" ${freeIn(sc) < 0 && sell.scope !== sc ? 'disabled' : ''}>${sc === 'world' ? '🌍 ' + tr('market.world') : '🤝 ' + tr('market.friends_only')}</button>`).join('')}</div>` : '';
  body.innerHTML = `<button class="btn blue backb" id="mback"><span class="t3">← ${tr('market.back')}</span></button>${storeSw}
    <div class="picker">${owned.map(([g, n]) => `<button class="pick ${g === k ? 'on' : ''} ${isPart(g) ? 'tool' : ''}" data-pk="${g}">${ICON(iconOf(g))}<span class="gc t3">${n}</span><div class="gn">${nameOf(g)}</div></button>`).join('')}</div>
    <div class="sellbox">
      <div class="stepper"><span class="lab3 t3">${tr('market.quantity')}</span><div class="ctl"><button class="sb t3" data-q="-1">−</button><b class="t3">${sell.q}</b><button class="sb t3" data-q="1">+</button></div></div>
      <div class="stepper"><span class="lab3 t3">${tr('market.price')}</span><div class="ctl"><button class="sb t3" data-p="-1">−</button><b class="t3">${ICON('coin')}${nf(sell.price)}</b><button class="sb t3" data-p="1">+</button></div></div>
      <input type="range" class="prange" min="1" max="${mx}" value="${sell.price}">
      <div class="fair"><span>1</span><span>${tr('market.fair_price', { n: nf(fair) })}</span><span>${tr('market.max', { n: nf(mx) })}</span></div>
      <div class="fair" style="justify-content:center;margin-top:4px;color:#BFFBFF">${tr('market.offers_' + speed)}</div>
      <div class="sellbtns"><button class="btn gold" id="instant">${tr('market.instant')} ${ICON('coin')}<span class="t3">${nf(quick)}</span></button>
        <button class="btn" id="list"><span class="t3">${tr('market.put_on_sale')}</span></button></div>
    </div>`;
  $('#mback').onclick = () => { sell = null; renderMarket(); };
  $$('[data-store]').forEach(b => b.onclick = () => { const sc = b.dataset.store; if (sc === sell.scope) return; const i = freeIn(sc); if (i < 0) return; sell.scope = sc; sell.slot = i; play('click'); renderSell(); });
  $$('[data-pk]').forEach(b => b.onclick = () => { sell.k = b.dataset.pk; sell.q = 1; sell.price = basePrice(sell.k, 1); renderSell(); });
  $$('[data-q]').forEach(b => b.onclick = () => { const r = sell.price / basePrice(k, sell.q); sell.q = Math.max(1, Math.min(qmax, sell.q + +b.dataset.q)); sell.price = Math.max(1, Math.round(basePrice(k, sell.q) * r)); renderSell(); });
  $$('[data-p]').forEach(b => b.onclick = () => { const step = Math.max(1, Math.round(mx / 20)); sell.price = Math.max(1, Math.min(mx, sell.price + step * +b.dataset.p)); renderSell(); });
  $('.prange').oninput = e => { sell.price = +e.target.value; const v = $('.sellbox .stepper:nth-child(2) b'); v.innerHTML = ICON('coin') + nf(sell.price); };
  $('.prange').onchange = () => renderSell();
  $('#instant').onclick = () => {
    addOf(k, -sell.q); S.gold = Math.min(capG(), S.gold + quick); dailyBump('sell');
    toast(tr('market.merchant_bought', { n: sell.q, item: nameOf(k), g: nf(quick) }), 'gold'); sell = null; render(); renderMarket();
  };
  $('#list').onclick = () => {
    addOf(k, -sell.q);
    const sc = sell.scope || 'world', it = { k, q: sell.q, price: sell.price, at: Date.now(), scope: sc }; if (sc === 'world') it.nextOffer = it.at + offerWait(k, it.q, it.price) * 1000;
    itemsOf(sc)[sell.slot] = it;
    if (onServer()) api('/api/stall/put', { k, q: it.q, price: it.price, scope: sc }).then(r => { if (r && r.status === 200) { it.sid = r.data.id; scheduleSave(); } }).catch(() => {});
    toast(tr('market.listed'), 'gold'); sell = null; render(); renderMarket();
  };
}
setInterval(marketTick, 1000);
setInterval(stallSync, 45000);
renderPlots();

/* ---------- saving the island (server for accounts, this device for guests / demo) ---------- */
const SAVE_V = 1, LEGACY_IDS = %LEGACY%;   // old save ids → stable ids
var saveTimer = 0, lastSaved = '', loaded = false;
function snapshot() {
  return { v: SAVE_V, idv: 2, t: Date.now(), S, gifts: GIFTS, orders, newId,
    objs: $$('.obj').map(g => ({ id: g.dataset.id, n: g.dataset.n, gx: +g.dataset.gx, gy: +g.dataset.gy, lvl: +(g.dataset.lvl || 0) })),
    ups: [...ups].map(([g, u]) => ({ id: g.dataset.id, end: u.end, total: u.total, to: u.to, build: u.build || false })),
    bub: $$('.bubble.pop[data-bid]').map(b => [b.dataset.bid, +b.dataset.ready || 0]),
    once: $$('.bubble[data-once]').map(b => b.dataset.res), left: $$('.bubble[data-left][data-bid]').map(b => [b.dataset.bid, +b.dataset.left]) };
}
const localKey = () => 'starvane.save.' + (profile && profile.username ? profile.username : 'guest');
const onServer = () => MODE === 'server' && profile && profile.provider !== 'guest';
function scheduleSave() { if (!loaded) return; clearTimeout(saveTimer); saveTimer = setTimeout(saveNow, 2500); }
async function saveNow(leaving) {
  if (!loaded || !profile) return;
  const snap = snapshot(), body = JSON.stringify({ save: snap }), sig = JSON.stringify({ ...snap, t: 0 });
  if (sig === lastSaved) return;
  if (onServer()) {
    try {
      const r = await fetch('/api/save', { method: 'POST', credentials: 'same-origin', headers: { 'content-type': 'application/json' }, body, keepalive: !!leaving });
      if (r.ok) lastSaved = sig;
    } catch (e) { /* offline: try again later */ }
  } else {
    try { localStorage.setItem(localKey(), JSON.stringify(snap)); lastSaved = sig; } catch (e) {}
  }
}
async function loadSave() {
  let d = null;
  if (onServer()) { const r = await api('/api/save').catch(() => null); d = r && r.status === 200 ? r.data.save : null; }
  else { try { d = JSON.parse(localStorage.getItem(localKey()) || 'null'); } catch (e) {} }
  if (d && d.v === SAVE_V) applySave(d); else freshStart();
  loaded = true; lastSaved = JSON.stringify({ ...snapshot(), t: 0 });
}
/* A brand-new kingdom starts small, like the intro tells it: the Great Hall, two Turf Huts, a field, the mill, the workshop, a garden, the bakery,
   the Seer's Spire, storage, the stall and the well, all at level 1. The rest of the baked showcase village is cleared away
   (saved in S.removed like any removed object), so players build their village hall by hall. Existing saves are untouched. */
const STARTER = { town_hall: 1, cottage: 1, cottage_red: 1, farm_field: 1, windmill: 1, workshop: 1, veg_garden: 1, bakery: 1, scholar_tower: 1, storehouse: 1, trading_stall: 1, well: 1, bonfire: 1, runestone: 2, order_board: 1 };
function freshStart() {
  Object.assign(S, { gold: 2500, sup: 600, gem: 25, lvl: 1, xp: 0 });
  GIFTS.splice(0, GIFTS.length, { from: '@daily', col: '#F29A1E', k: 'supplies', n: 150 });
  const kept = {};
  $$('.obj').forEach(g => {
    const n = g.dataset.n; if (g.dataset.nat) return;   // trees, rocks and bushes stay: clearing them is part of the fun
    if ((kept[n] = (kept[n] || 0) + 1) <= (STARTER[n] || 0)) {
      if (g.classList.contains('bld')) { g.dataset.lvl = 1; syncBubble(g); decorate(g); }
      return;
    }
    S.removed.push(g.dataset.id); const b = bubbleOf(g); if (b) b.remove(); g.remove();
  });
  render();
}
function applySave(d) {
  if (!d.idv) {   // saves from before stable ids
    const m = id => LEGACY_IDS[id] || id;
    (d.objs || []).forEach(o => o.id = m(o.id)); (d.ups || []).forEach(u => u.id = m(u.id)); (d.bub || []).forEach(b => b[0] = m(b[0])); (d.left || []).forEach(b => b[0] = m(b[0]));
  }
  const deep = (a, b) => { for (const k in b) { if (b[k] && typeof b[k] === 'object' && !Array.isArray(b[k]) && a[k] && typeof a[k] === 'object') deep(a[k], b[k]); else a[k] = b[k]; } };
  const oven = d.S.oven; deep(S, { ...d.S, oven: null }); if (d.S.tut === undefined) S.tut = 99;
  if (typeof S.xp !== 'number' || !isFinite(S.xp)) { if (S.xp && typeof S.xp === 'object') S.xpd = { ...S.xp, ...(S.xpd || {}) }; S.xp = parseFloat(S.xp) || 0; }   // older saves mixed voyage progress into level XP
  applyEra();
  GIFTS.splice(0, GIFTS.length, ...(d.gifts || []));
  if (d.orders) orders = d.orders;
  newId = d.newId || 0;
  const byId = {}; $$('.obj').forEach(g => byId[g.dataset.id] = g);
  const keep = new Set();
  for (const o of d.objs || []) {
    let g = byId[o.id];
    if (!g && String(o.id).startsWith('n')) { const def = BUILD.find(x => x.key === o.n); if (def) g = createBuilding(def, o.gx, o.gy, o.id, o.lvl); }
    if (!g && String(o.id).startsWith('o') && OBST[o.n]) g = createObstacle(o.n, o.gx, o.gy, o.id);
    if (!g) continue;
    keep.add(g);
    // a spot between tiles comes from an older save of a starting object that was never moved: keep its new on-the-grid spot
    if (o.gx % 1 === 0 && o.gy % 1 === 0) { g.dataset.gx = o.gx; g.dataset.gy = o.gy; } g.dataset.lvl = o.lvl;
    if (g.dataset.n === 'town_hall' && !d.S.hall43) g.dataset.gy = +g.dataset.gy + 1;   // the hall now claims 4x3 tiles (its art moved one row back): same spot on screen
    setPos(g); insertByDepth(g); placeBubble(g); syncBubble(g); decorate(g);
    const b = bubbleOf(g); if (b) b.style.display = o.lvl > 0 ? '' : 'none';
  }
  renderPlots(); S.hall43 = 1;
  for (const id of S.removed || []) { const g = $(`.obj[data-id="${id}"]`); if (g) { const b = bubbleOf(g); if (b) b.remove(); g.remove(); } }
  for (const u of d.ups || []) { const g = $(`.obj[data-id="${u.id}"]`); if (g) startTimer(g, u.total, u.to, u.build, u.end); }
  const now = Date.now();
  for (const [bid, ready] of d.bub || []) { const b = $(`.bubble[data-bid="${bid}"]`); if (b && ready > now) { b.classList.add('pop'); b.dataset.ready = ready; } }
  for (const [bid, n] of d.left || []) { const b = $(`.bubble[data-bid="${bid}"]`); if (b && n > 0 && !b.classList.contains('pop')) { b.dataset.left = n; b.dataset.amt = n; } }   // goods that did not fit last time
  for (const res of d.once || []) S.store[res] = (S.store[res] || 0) + 1;   // finished bakes waiting to be collected
  noteAway(d);
  if (oven && oven.end && !(d.S.jobs || []).length) runOven(oven.i, oven.end);
  craftTick();
  tick(); render(); renderQuests();
}
setInterval(() => saveNow(), 30000);
document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden') saveNow(true); });
window.addEventListener('pagehide', () => saveNow(true));

/* ---------- loading → world ---------- */
const h = new Date().getHours(); setNight(h >= 20 || h < 6);
const pref = (navigator.language || 'en').slice(0, 2); setLang(LOCALES[pref] ? pref : 'en');
fit(); const target = { ...vb };
vb = { x: target.x - target.w * .25, y: target.y - target.h * .35, w: target.w * 1.5, h: target.h * 1.5 }; applyVB();
const tips = ['loading.t1', 'loading.t2', 'loading.t3', 'loading.t4', 'loading.t5', 'loading.t6'].sort(() => Math.random() - .5);
let pct = 0, ti = 0; const tipEl = $('#ldtip'); tipEl.textContent = tr(tips[0]);
const tipIv = setInterval(() => { ti = (ti + 1) % tips.length; tipEl.style.opacity = 0; setTimeout(() => { tipEl.textContent = tr(tips[ti]); tipEl.style.opacity = .95; }, 300); }, 900);
const fontsReady = (document.fonts && document.fonts.ready) ? document.fonts.ready : Promise.resolve();
let ready = false; fontsReady.then(() => ready = true); setTimeout(() => ready = true, 2500);
const t0 = performance.now();
(function step(now) {
  const want = Math.min(100, (now - t0) / 2600 * 100);
  pct += ((ready ? want : Math.min(want, 85)) - pct) * .12;
  $('#ldbar').style.width = `calc(${pct}% - ${pct * .08}px)`; $('#ldpct').textContent = Math.round(pct) + '%'; $('#ldpip').style.left = pct + '%';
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
  $('#acct').textContent = (profile.username ? '@' + profile.username + ' · ' : '') +
    (profile.provider === 'guest' ? tr('auth.guest_note') : tr('auth.signed_in', { p: profile.provider }));
}
async function enterWorld() {
  if (VISIT) history.replaceState(null, '', location.pathname);   // only signed-in players can visit
  applyProfile();
  await loadSave().catch(() => { loaded = true; });
  $('#splash').classList.remove('auth-on');
  document.body.classList.add('loaded'); setTimeout(() => { if (!$('#splash').classList.contains('auth-on')) $('#splash').style.display = 'none'; }, 1800); setTimeout(checkFps, 2500);
  S.movies = S.movies || {}; if (!S.movies.intro && S.tut === 0 && !/[?&]fast/.test(location.search)) { S.movies.intro = 1; playTrailer('intro', flyIn); } else flyIn();
  drawPaths(); sortDepth(); $$('.bld').forEach(g => { if (chooser(g)) syncProd(g); }); recomputeTrails(); spawnWalkers(); stationStates(); weatherTick(); evSync(); claimPaid(); a2hsWelcome(); $('#a2row').hidden = FS.app; inviteSync(); setInterval(inviteSync, 180000); loadFriends(); allySync(); setInterval(allySync, 180000);
  if (AWAY && S.tut >= TUT.length) setTimeout(openAway, 1400);
  if (S.tut >= TUT.length && !S.cls) setTimeout(() => { if (!$('.panel.on')) openCalling(); }, 2000);
  else if (S.tut >= TUT.length && loginReady()) setTimeout(() => { if (!$('.panel.on')) openPanel('login'); }, 2200);
}
/* MODE 'server': real accounts through /api (Cloudflare Worker + D1). MODE 'demo': no server (preview), simulated. */
let MODE = 'demo', regMode = false, CFG = {};
const api = (path, body) => fetch(path, body ? { method: 'POST', credentials: 'same-origin', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) } : { credentials: 'same-origin' })
  .then(async r => ({ status: r.status, data: await r.json().catch(() => ({})) }));
const errText = code => tr('auth.err_' + code) !== 'auth.err_' + code ? tr('auth.err_' + code) : tr('auth.err_server');
function showStep(id) { $('#a-login').hidden = id !== 'login'; $('#a-name').hidden = id !== 'name'; $('#a-forgot').hidden = id !== 'forgot'; $('#a-reset').hidden = id !== 'reset'; $('#splash').style.display = ''; $('#splash').classList.add('auth-on'); }
function fromUser(u) { return { provider: u.providers[0] || 'Email', username: u.username, name: u.kingdom, remember: true }; }
function showNameStep() {
  showStep('name');
  const k = $('#kname'), un = $('#uname');
  if (!k.value) k.value = randomName();
  if (!un.value) un.value = (profile && profile.username) || ('jarl' + (1000 + Math.random() * 9000 | 0));
  checkUsername(); un.focus();
}
async function startAuth() {
  $$('[data-ph]').forEach(i => i.placeholder = tr(i.dataset.ph));
  let cfg = null;
  try { const r = await api('/api/config'); if (r.status === 200 && 'email' in r.data) cfg = r.data; } catch (e) {}
  if (cfg) {
    MODE = 'server'; CFG = cfg; $('#splash').classList.add('server');
    $('[data-provider=google]').hidden = !cfg.google; $('[data-provider=facebook]').hidden = !cfg.facebook;
    const q = new URLSearchParams(location.search), err = q.get('login_error');
    if (err) { history.replaceState(null, '', location.pathname); }
    const rt = q.get('reset');
    if (rt) { history.replaceState(null, '', location.pathname); resetToken = rt; showStep('reset'); return; }
    const me = await api('/api/me').catch(() => ({ status: 0 }));
    if (me.status === 200 && me.data.user) {
      profile = fromUser(me.data.user);
      if (me.data.user.profileDone) { $('#ldtip').textContent = VISIT ? tr('social.flying', { name: VISIT }) : tr('auth.welcome_back', { name: profile.name }); setTimeout(VISIT ? enterVisit : enterWorld, 600); return; }
      showNameStep(); return;
    }
    const g = store.get();     // a guest on this device
    if (g && g.provider === 'guest' && g.name) { profile = g; setTimeout(enterWorld, 600); return; }
    showStep('login'); if (err) $('#aerr').textContent = errText(err);
    return;
  }
  const saved = store.get();
  if (saved && saved.name) { profile = saved; $('#ldtip').textContent = tr('auth.welcome_back', { name: saved.name }); $('#ldtip').style.opacity = 1; setTimeout(enterWorld, 700); return; }
  showStep('login');
}
$$('[data-provider]').forEach(b => b.onclick = () => {
  const remember = $('#remember').checked;
  if (MODE === 'server') { location.href = `/api/auth/${b.dataset.provider}?remember=${remember ? 1 : 0}`; return; }
  profile = { provider: b.dataset.provider === 'google' ? 'Google' : 'Facebook', remember }; showNameStep();
});
/* Paid Stargems: the server records each Stripe payment; the game picks them up exactly once. */
async function claimPaid(tries) {
  const q = new URLSearchParams(location.search), back = q.get('paid');
  if (back !== null) { history.replaceState(null, '', location.pathname); if (back === '0') toast(tr('shop.cancelled')); tries = back === '1' ? 6 : 0; }
  if (MODE !== 'server' || !CFG.pay || !profile || profile.provider === 'guest') return;
  const r = await api('/api/pay/claim', {}).catch(() => null);
  if (r && r.status === 200 && r.data.gems > 0) { S.gem += r.data.gems; render(); flyReward('gem', 10); burst(); play('levelup'); toast(tr('shop.thanks', { n: r.data.gems }), 'gold'); saveNow(); return; }
  if (tries > 0) setTimeout(() => claimPaid(tries - 1), 3000);   // the payment notice can arrive a few seconds late
}
/* ---------- invites: bring a friend, both get the rarest things in the game ----------
   Each friend who joins with your link and finishes the tutorial gives BOTH of you: Stargems, Aether Locks (the rarest vault
   part) and a Star Core relic piece (otherwise only from the hardest expedition). Friends also unlock invite-only decorations
   and a permanent extra builder. The server decides who qualifies and hands each reward out once; the inviter is rewarded for
   up to 10 friends. */
const INV_RW = [{ k: 'gem', n: 75 }, { k: 'vlock', n: 3 }, { k: 'relic', id: 'starfall', n: 1 }];
const INV_MS = [{ n: 1, k: 'decor', id: 'raven_stone' }, { n: 3, k: 'builder' }, { n: 5, k: 'decor', id: 'golden_longship' }, { n: 10, k: 'decor', id: 'bifrost_arch' }];
let INV = null;   // last answer from the server
const invLink = c => `${location.origin}/?invite=${c}`;
function invGive(lines, r) {
  if (r.k === 'gem') { S.gem += r.n; lines.push(`💎 +${r.n} ${tr('resources.stargems')}`); }
  else if (r.k === 'vlock') { addPart('vlock', r.n); lines.push(`🔒 +${r.n} ${tr('vault.vlock')}`); }
  else if (r.k === 'relic') { S.relics = S.relics || {}; if ((S.relics[r.id] || 0) >= 3) { S.gem += 25; lines.push(`💎 +25 ${tr('resources.stargems')} (${tr('friends.relic_full')})`); }
    else { S.relics[r.id] = (S.relics[r.id] || 0) + 1; lines.push(`◆ ${tr('friends.relic_piece', { name: tr('exp.relics.' + r.id) })}`); if (S.relics[r.id] === 3) lines.push(`✨ ${tr('exp.relic_done', { name: tr('exp.relics.' + r.id) })}`); } }
  else if (r.k === 'decor') { S.inv = S.inv || {}; S.inv[r.id] = (S.inv[r.id] || 0) + 1; lines.push(`🎁 ${tr('buildings.' + r.id + '.name')}`); }
  else if (r.k === 'builder') { S.builders += 1; lines.push(`🔨 ${tr('friends.ms_builder')}`); }
}
function invShow(title, lines) {
  $('#un-title').textContent = title;
  $('#un-body').innerHTML = `<div class="unicon">${ICON('people')}</div><ul class="elist">${lines.map(l => `<li>${l}</li>`).join('')}</ul>
    <div class="row"><button class="btn" id="un-go"><span class="t3">${tr('ui.collect')}</span></button></div>`;
  openPanel('unlock'); play('levelup'); burst(); setTimeout(burst, 400); $('#un-go').onclick = () => closePanels();
}
async function inviteSync() {
  if (!onServer()) return;
  if (S.tutDone) await saveNow();
  const code = localStorage.getItem('sv_invite');
  if (code && !S.invAccepted) {
    const r = await api('/api/invite/accept', { code }).catch(() => null);
    if (r && (r.status === 200 || ['already', 'too_old', 'own_code', 'bad_code'].includes(r.data && r.data.error))) localStorage.removeItem('sv_invite');
    if (r && r.status === 200) { S.invAccepted = 1; const n = r.data.inviter.name || r.data.inviter.kingdom || '?'; toast(tr('friends.joined_from', { name: n }), 'gold'); pipReact('friends.pip_joined', 'happy', 5200, { name: n }); saveNow(); }
  }
  const c = await api('/api/invite/claim', {}).catch(() => null);
  if (!c || c.status !== 200) return;
  const { inviter, friend, total } = c.data, lines = []; if (total !== undefined && S.invTotal !== total) { S.invTotal = total; scheduleSave(); }
  for (let i = 0; i < friend; i++) { INV_RW.forEach(r => invGive(lines, r)); if (!(S.invMs || {}).friend) { S.invMs = S.invMs || {}; S.invMs.friend = 1; invGive(lines, INV_MS[0]); } }
  for (let i = 0; i < inviter; i++) INV_RW.forEach(r => invGive(lines, r));
  S.invMs = S.invMs || {};
  INV_MS.forEach(m => { if (total >= m.n && !S.invMs['m' + m.n]) { S.invMs['m' + m.n] = 1; invGive(lines, m); } });
  if (lines.length) { render(); saveNow(); invShow(tr(friend ? 'friends.got_friend' : 'friends.got_inviter', { n: inviter }), lines); if ($('#p-friends.on')) renderFriends(); }
}
/* ---------- "Add to Home Screen": a home-screen Starvane opens full screen like an app. Pip suggests it once after the
   tutorial (phones only, never when it's already installed); Android gets the browser's one-tap install, iPhone two picture
   steps. The first time the game is opened from the home screen, the player gets a small thank-you. */
let a2Prompt = null;
addEventListener('beforeinstallprompt', e => { e.preventDefault(); a2Prompt = e; });
addEventListener('appinstalled', () => { a2Prompt = null; if ($('#p-a2hs.on')) closePanels(); toast(tr('a2hs.installed'), 'gold'); });
const a2OS = () => /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1) ? 'ios' : /Android/i.test(navigator.userAgent) ? 'android' : 'other';
const A2_ICONS = {
  share: '<svg viewBox="0 0 40 40"><rect x="9" y="15" width="22" height="20" rx="4" fill="none" stroke="#2F63D6" stroke-width="3"/><path d="M20,25 V5 M13,11 L20,4 27,11" fill="none" stroke="#2F63D6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  plus: '<svg viewBox="0 0 40 40"><rect x="6" y="6" width="28" height="28" rx="7" fill="none" stroke="#2F63D6" stroke-width="3"/><path d="M20,13 V27 M13,20 H27" stroke="#2F63D6" stroke-width="3" stroke-linecap="round"/></svg>',
  dots: '<svg viewBox="0 0 40 40"><circle cx="20" cy="9" r="3.6" fill="#2F63D6"/><circle cx="20" cy="20" r="3.6" fill="#2F63D6"/><circle cx="20" cy="31" r="3.6" fill="#2F63D6"/></svg>',
  ok: '<svg viewBox="0 0 40 40"><rect x="4" y="10" width="32" height="20" rx="10" fill="#2F63D6"/><path d="M13,20 L18,25 28,15" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>' };
function openA2hs() {
  const os = a2OS(), steps = os === 'ios' ? [['share', 'a2hs.ios1'], ['plus', 'a2hs.ios2'], ['ok', 'a2hs.ios3']]
    : [['dots', 'a2hs.and1'], ['plus', 'a2hs.and2'], ['ok', 'a2hs.and3']];
  const pip = $('#pipbox .pip') ? $('#pipbox .pip').outerHTML.replace('class="pip"', 'class="pip pipa"') : '';
  $('#a2box').innerHTML = `<div class="a2-top">${pip}<p>${tr('a2hs.pitch')}</p></div>
    <div class="a2-perks"><span>⛶ ${tr('a2hs.p_full')}</span><span>👆 ${tr('a2hs.p_tap')}</span><span class="gem">💎 ${tr('a2hs.p_gift', { n: 10 })}</span></div>
    ${a2Prompt ? '' : `<div class="a2-steps">${steps.map(([ic, k], i) => `<div class="a2-step"><div class="ic"><span class="num">${i + 1}</span>${A2_ICONS[ic]}</div><span>${tr(k)}</span></div>`).join('')}</div>`}
    ${os === 'ios' ? `<p class="fr-note">${tr('a2hs.ios_note')}</p>` : ''}
    <div class="a2-btns">${a2Prompt ? `<button class="btn" id="a2go"><span class="t3">${tr('a2hs.install')}</span></button>` : ''}<button class="btn ${a2Prompt ? 'blue' : ''}" id="a2later"><span class="t3">${tr(a2Prompt ? 'a2hs.later' : 'a2hs.got_it')}</span></button></div>`;
  openPanel('a2hs');
  $('#a2later').onclick = () => closePanels();
  if ($('#a2go')) $('#a2go').onclick = async () => { const p = a2Prompt; a2Prompt = null; p.prompt(); const r = await p.userChoice.catch(() => null); closePanels(); if (r && r.outcome === 'accepted') toast(tr('a2hs.installed'), 'gold'); };
}
function maybeA2hs() {   // once, a little after the tutorial, on phones that don't have it installed yet
  if (FS.app || !FS.phone) return; S.seen = S.seen || {}; if (S.seen.a2hs) return;
  if ($('.panel.on') || !$('#trailer').hidden || S.tut < TUT.length) { setTimeout(maybeA2hs, 20000); return; }
  S.seen.a2hs = 1; scheduleSave(); openA2hs();
}
function a2hsWelcome() {   // opened from the home screen for the first time: say thanks
  if (!FS.app || S.a2hsGot) return; S.a2hsGot = 1; S.gem += 10; render(); scheduleSave();
  setTimeout(() => { toast(tr('a2hs.thanks', { n: 10 }), 'gold'); flyReward('gem', 6); }, 2500);
}
$('#a2open').onclick = () => { closePanels(); openA2hs(); };
window.__invSync = inviteSync;   // for tests
window.__cam = { PI, set: v => { vb = v; applyVB(); }, get: () => vb };
window.__soc = { saveNow, allyClaim, allySync, loadFriends, BUILD, createBuilding };
function frThumb(id) { const d = BUILD.find(b => b.key === id); return `<svg class="frt">${d ? d.art : ''}</svg>`; }
async function renderInvite() {
  const box = $('#frbox');
  const rw = INV_RW.map(r => r.k === 'gem' ? `<div>${ICON('gem')}<span>${r.n}<small>${tr('resources.stargems')}</small></span></div>`
    : r.k === 'vlock' ? `<div>${ICON('vlock')}<span>${r.n}×<small>${tr('vault.vlock')}</small></span></div>`
    : `<div>${ICON('star')}<span>1×<small>${tr('friends.relic_short', { name: tr('exp.relics.' + r.id) })}</small></span></div>`).join('');
  const total = INV ? INV.friends.filter(f => f.rewarded).length : 0;
  const ms = INV_MS.map(m => `<div class="${total >= m.n ? 'got' : ''}"><span class="n">${tr(m.n === 1 ? 'friends.ms_n' : 'friends.ms_ns', { n: m.n })}</span>${m.k === 'decor' ? frThumb(m.id) : `<div class="frh">${ICON('hammer')}</div>`}
    <b>${m.k === 'decor' ? tr('buildings.' + m.id + '.name') : tr('friends.ms_builder')}</b>${m.k === 'decor' ? tr('friends.only_invite') : tr('friends.ms_builder_sub')}</div>`).join('');
  const head = `<div class="fr-hero"><h3>${tr('friends.hero')}</h3><p>${tr('friends.hero_sub')}</p><div class="fr-rw">${rw}</div></div>`;
  if (!onServer()) {
    box.innerHTML = `<div class="frc"><div class="frl">` + head + `<div class="fr-in">${tr(MODE === 'server' ? 'friends.need_account' : 'friends.offline')}</div></div><div class="frr"><div class="fr-ms">${ms}</div></div></div>`;
    fitFr(); return;
  }
  if (!INV) box.innerHTML = head + `<div class="fr-note">…</div>`;
  const r = await api('/api/invite').catch(() => null);
  if (!r || r.status !== 200) { box.innerHTML = head + `<div class="fr-in">${tr('friends.offline')}</div>`; return; }
  INV = r.data; const t2 = INV.friends.filter(f => f.rewarded).length;
  const link = invLink(INV.code);
  const list = INV.friends.length ? INV.friends.map(f => `<div class="gift"><div class="ava t3" style="background:#2F63D6">${(f.name || '?')[0]}</div>
      <div class="gt">${f.name || '?'}<small>${f.kingdom || ''}</small></div><span class="st ${f.done ? 'ok' : ''}">${f.rewarded ? '✔ ' + tr('friends.st_rewarded') : f.done ? '✔ ' + tr('friends.st_done') : '⏳ ' + tr('friends.st_joined')}</span></div>`).join('')
    : `<div class="empty">${tr('friends.none')}</div>`;
  const by = INV.invitedBy ? `<div class="fr-in">${tr(INV.invitedBy.qualified ? 'friends.by_done' : 'friends.by_wait', { name: INV.invitedBy.name || INV.invitedBy.kingdom })}</div>` : '';
  box.innerHTML = `<div class="frc"><div class="frl">` + head + by + `<div class="fr-link"><input readonly value="${link}" id="frlink"><button class="btn" id="frcopy"><span class="t3">${tr('friends.copy')}</span></button>${navigator.share ? `<button class="btn blue" id="frshare"><span class="t3">${tr('friends.share')}</span></button>` : ''}</div>
    ${INV.canEnter ? `<div class="fr-code"><input id="frcode" maxlength="6" placeholder="${tr('friends.code_ph')}"><button class="btn" id="frgo"><span class="t3">${tr('friends.code_go')}</span></button></div>` : ''}
    <p class="fr-note">${tr('friends.rules', { max: INV.max })}</p></div><div class="frr">
    <div class="fr-ms">${ms}</div>
    <div class="fr-note">${tr('friends.count', { n: t2, max: INV.max })}</div>
    <div class="fr-h">${tr('friends.yours')}</div><div class="fr-list">${list}</div></div></div>`;
  $$('#frbox .fr-ms > div').forEach((d, i) => d.classList.toggle('got', t2 >= INV_MS[i].n));
  fitFr();
  $('#frcopy').onclick = async () => { try { await navigator.clipboard.writeText(link); } catch (e) { $('#frlink').select(); document.execCommand('copy'); } toast(tr('friends.copied'), 'gold'); };
  if ($('#frshare')) $('#frshare').onclick = () => navigator.share({ title: 'Starvane', text: tr('friends.share_text'), url: link }).catch(() => {});
  if ($('#frgo')) $('#frgo').onclick = async () => { const v = $('#frcode').value.trim().toUpperCase(); if (!/^[A-Z0-9]{6}$/.test(v)) { toast(tr('friends.err_bad_code'), 'red'); return; }
    localStorage.setItem('sv_invite', v); const before = S.invAccepted; await inviteSync(); if (!before && S.invAccepted) renderFriends(); else if (!S.invAccepted) toast(tr('friends.err_bad_code'), 'red'); };
}
function fitFr() { $$('#frbox svg.frt').forEach(sv => { const b = sv.getBBox(), m = Math.max(b.width, b.height * 1.4) + 12; sv.setAttribute('viewBox', `${b.x + b.width / 2 - m / 2} ${b.y + b.height / 2 - m / 2 / 1.4} ${m} ${m / 1.4}`); }); }
/* ---------- friends list, visiting villages, alliances ---------- */
const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const AV_COLS = ['#2F63D6', '#D8342F', '#3E9B1F', '#7B45E0', '#E08A1E', '#1C8FB0', '#B0243A', '#5A6B8A'];
const avatar = n => `<div class="ava t3" style="background:${AV_COLS[[...String(n || '?')].reduce((a, c) => a + c.charCodeAt(0), 0) % 8]}">${esc(String(n || '?')[0].toUpperCase())}</div>`;
const ago = t => { const m = Math.max(1, Math.round((Date.now() - t) / 60000)); return m < 60 ? m + 'm' : m < 2880 ? Math.round(m / 60) + 'h' : Math.round(m / 1440) + 'd'; };
const seenTxt = t => !t ? '' : Date.now() - t < 5 * 60000 ? `<i class="onl"></i>${tr('social.online')}` : tr('social.seen', { t: ago(t) });
const socErr = (d, x) => { const k = 'social.err_' + ((d && d.error) || 'server'); return tr(k, x || {}) !== k ? tr(k, x || {}) : tr('social.err_server'); };
const twoTap = (b, fn) => { if (b.classList.contains('sure')) { b.classList.remove('sure'); fn(); return; }
  b.classList.add('sure'); const t = b.innerHTML; b.dataset.t = t; b.innerHTML = `<span class="t3">${tr('social.sure')}</span>`; setTimeout(() => { if (b.isConnected && b.classList.contains('sure')) { b.classList.remove('sure'); b.innerHTML = t; } }, 3000); };

// ---- Friends window: "My friends" (add by username, visit) and "Invite" (links and rewards)
let frTab = 'mine', FRIENDS = null;
async function renderFriends() {
  $('#frtabs').innerHTML = ['mine', 'invite'].map(t => `<button class="tab t3 ${t === frTab ? 'on' : ''}" data-frt="${t}">${tr('social.tab_' + t)}</button>`).join('');
  $$('[data-frt]').forEach(b => b.onclick = () => { frTab = b.dataset.frt; play('click'); renderFriends(); });
  return frTab === 'invite' ? renderInvite() : renderMine();
}
async function loadFriends() {
  if (!onServer()) { FRIENDS = []; return FRIENDS; }
  const r = await api('/api/friends').catch(() => null);
  if (r && r.status === 200) FRIENDS = r.data.friends;
  nbLabel(); return FRIENDS || [];
}
function nbLabel() {   // the floating Neighbour island shows a friend's kingdom once you have friends
  const l = $('.neighbour .lbl'); if (!l) return;
  l.textContent = FRIENDS && FRIENDS.length ? (FRIENDS.length > 1 ? tr('social.nb_many', { n: FRIENDS.length }) : FRIENDS[0].kingdom || FRIENDS[0].name) : tr('social.neighbour');
}
async function renderMine() {
  const box = $('#frbox');
  if (!onServer()) { box.innerHTML = `<div class="fr-in">${tr(MODE === 'server' ? 'social.need_account' : 'friends.offline')}</div>`; return; }
  box.innerHTML = `<div class="frm"><p class="fr-note frm-intro">${tr('social.mine_intro')}</p>
    <div class="fradd"><input id="fradd" maxlength="17" placeholder="${tr('social.add_ph')}" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="go">
    <button class="btn" id="fraddgo"><span class="t3">${tr('social.add')}</span></button></div>
    <div class="fr-list" id="frmine">${FRIENDS ? '' : '<div class="empty">…</div>'}</div></div>`;
  const add = async () => {
    const n = $('#fradd').value.trim().replace(/^@/, ''); if (!n) return;
    const r = await api('/api/friends/add', { name: n }).catch(() => ({ status: 0, data: {} }));
    if (r.status === 200) { toast(tr('social.added', { name: r.data.friend.kingdom || n }), 'gold'); $('#fradd').value = ''; await loadFriends(); fill(); }
    else toast(socErr(r.data), 'red');
  };
  $('#fraddgo').onclick = add; $('#fradd').onkeydown = e => { if (e.key === 'Enter') add(); };
  const fill = () => {
    const list = FRIENDS || [];
    $('#frmine').innerHTML = list.length ? list.map(f => `<div class="gift frow">${avatar(f.name)}<div class="gt">${esc(f.kingdom || f.name)}<small>@${esc(f.name)} · ${tr('era.n', { n: f.era })}${f.seen ? ' · ' + seenTxt(f.seen) : ''}${f.via === 'invite' ? ' · ' + tr('social.via_invite') : ''}</small></div>
      <button class="btn blue" data-visit="${esc(f.name)}"><span class="t3">${tr('friends.visit')}</span></button>${f.via === 'added' ? `<button class="btn red mini frx" data-unf="${esc(f.name)}" aria-label="${tr('social.remove')}"><span class="t3">✖</span></button>` : ''}</div>`).join('')
      : `<div class="empty">${tr('social.none')}</div>`;
    $$('#frmine [data-visit]').forEach(b => b.onclick = () => visitPlayer(b.dataset.visit));
    $$('#frmine [data-unf]').forEach(b => b.onclick = () => twoTap(b, async () => { await api('/api/friends/remove', { name: b.dataset.unf }).catch(() => {}); await loadFriends(); fill(); }));
  };
  if (FRIENDS) fill();
  await loadFriends(); if ($('#frmine')) fill();
}

// ---- visiting: the page reloads into a look-only copy of a friend's village; nothing is saved while you are there
const VISIT = new URLSearchParams(location.search).get('visit');
function visitPlayer(name) {
  if (!onServer()) { toast(tr('social.need_account'), 'red'); return; }
  if (VISIT) { location.href = location.pathname + '?visit=' + encodeURIComponent(name); return; }
  toast(tr('social.flying', { name }), 'gold'); closePanels();
  Promise.resolve(saveNow()).catch(() => {}).finally(() => { location.href = location.pathname + '?visit=' + encodeURIComponent(name); });
}
async function enterVisit() {
  const r = await api('/api/visit?u=' + encodeURIComponent(VISIT)).catch(() => null);
  if (!r || r.status !== 200) { location.replace(location.pathname); return; }
  history.replaceState(null, '', location.pathname);       // a refresh brings you home
  if (r.data.save && r.data.save.S) { try { applySave(r.data.save); } catch (e) { console.warn(e); } }
  S.tut = 99; document.body.classList.add('visiting');
  $('#pname').textContent = r.data.kingdom || r.data.name;
  $('#visitbar').innerHTML = `<div class="vbt"><b class="t3">${tr('social.visiting', { name: esc(r.data.kingdom || r.data.name) })}</b><small>@${esc(r.data.name)} · ${tr('era.n', { n: S.era })} · ${tr('social.look_only')}</small></div>
    <div class="vbhelp" id="vbhelp">${helpBarText()}</div><button class="btn" id="vbhome"><span class="t3">${tr('social.home')}</span></button>`;
  helpLoad(r.data.name);
  $('#vbhome').onclick = () => { location.href = location.pathname; };
  $('#splash').classList.remove('auth-on'); document.body.classList.add('loaded');
  setTimeout(() => { $('#splash').style.display = 'none'; }, 1800);
  flyIn(); drawPaths(); sortDepth(); $$('.bld').forEach(g => { if (chooser(g)) syncProd(g); }); recomputeTrails(); spawnWalkers(); stationStates(); weatherTick(); render();
}
W.addEventListener('click', e => {   // while visiting: look, don't touch (tapping a building shows its name)
  if (!VISIT) return; e.stopPropagation(); e.preventDefault();
  const g = !dragged && e.target.closest('.bld'); if (g) showHelp(g);
}, { capture: true });
{ const nb = $('.neighbour'); if (nb) { nb.style.cursor = 'pointer';
  nb.addEventListener('click', e => { if (dragged || VISIT || place || expanding) return; e.stopPropagation(); openNeighbours(); }); } }
async function openNeighbours() {
  if (!onServer()) { toast(tr('social.nb_need_account')); return; }
  const list = FRIENDS || await loadFriends();
  if (list.length === 1) { visitPlayer(list[0].name); return; }
  if (!list.length) toast(tr('social.nb_none'));
  frTab = 'mine'; openPanel('friends');
}

// ---- alliances
const AL_COST = 1000;
const AL_COLS = [['#2F63D6', '#173A8C'], ['#D8342F', '#7E1914'], ['#3E9B1F', '#1D560C'], ['#7B45E0', '#3E1F86'], ['#E8A21B', '#8E5806'], ['#1C8FB0', '#0B4E62'], ['#5A6B8A', '#27324A'], ['#E05A9A', '#82204F']];
const AL_SYM = [
  '<path d="M0,-11 L3,-3.5 11,-3.5 4.6,1.6 7,9.5 0,4.8 -7,9.5 -4.6,1.6 -11,-3.5 -3,-3.5Z"/>',                                         // star
  '<path d="M-1.5,-11 h3 v22 h-3Z"/><path d="M1.5,-10 C9,-10 11,-4 10,1 C7,-1 4,-1 1.5,-1Z"/>',                                        // axe
  '<path d="M3,-10 A10,10 0 1 0 3,10 A7.5,7.5 0 1 1 3,-10Z"/>',                                                                     // moon
  '<circle r="5.5"/><path d="M0,-11 v3.5 M0,11 v-3.5 M-11,0 h3.5 M11,0 h-3.5 M-7.8,-7.8 l2.5,2.5 M7.8,7.8 l-2.5,-2.5 M-7.8,7.8 l2.5,-2.5 M7.8,-7.8 l-2.5,2.5" fill="none" stroke-width="2.2"/>', // sun
  '<path d="M0,-11 L7,-2 H3.5 L9,5 H2 V10 H-2 V5 H-9 L-3.5,-2 H-7Z"/>',                                                             // pine
  '<path d="M-11,9 L-3,-5 1,1 5,-9 11,9Z"/><path d="M5,-9 L2.6,-3 5,-4.5 7.2,-3Z" fill="#fff"/>',                                     // mountain
  '<path d="M-11,2 C-7,-6 -3,-6 0,0 C3,6 7,6 11,-2 V6 C7,12 3,12 0,6 C-3,0 -7,0 -11,8Z"/>',                                          // wave
  '<path d="M0,11 V-11 M0,-1 L-8,-9 M0,-1 L8,-9" fill="none" stroke-width="3.2" stroke-linecap="round"/>',                          // algiz rune
  '<path d="M-11,2 H11 L7,8 H-7Z"/><path d="M-1,1 V-11 L8,-3 H-1"/>',                                                               // ship
  '<path d="M-3,-11 h6 v8 h8 v6 h-8 v8 h-6 v-8 h-8 v-6 h8Z"/>',                                                                     // cross
  '<path d="M-9,-10 H9 V-2 H2.5 V10 H-2.5 V-2 H-9Z"/>',                                                                             // hammer
  '<path d="M0,-11 V11 M-9.5,-5.5 L9.5,5.5 M-9.5,5.5 L9.5,-5.5" fill="none" stroke-width="2.6" stroke-linecap="round"/><circle r="2.6"/>'];  // snowflake
const emblem = (e, c, cls = '') => { const [a, b] = AL_COLS[c] || AL_COLS[0];
  return `<svg class="emb ${cls}" viewBox="0 0 40 46"><path d="M20,2 L37,8 V22 C37,34 29,41 20,44 C11,41 3,34 3,22 V8Z" fill="${a}" stroke="#1E1A26" stroke-width="2.6" stroke-linejoin="round"/>
    <path d="M20,2 L37,8 V22 C37,34 29,41 20,44Z" fill="${b}" opacity=".35"/><g transform="translate(20 22.5)" fill="#FFF1C2" stroke="#1E1A26" stroke-width="1.5" stroke-linejoin="round">${AL_SYM[e] || AL_SYM[0]}</g></svg>`; };
const allyPerk = l => ({ prod: l, gems: Math.floor(l / 3), gold: 300 * l, parts: [l >= 5 && 'bolt', l >= 10 && 'hinge'].filter(Boolean) });
function allyFast() { return 1 / (1 + 0.01 * ((S.ally && S.ally.lvl) || 0)); }     // production bonus: +1% per alliance level
let ALLY = null, alReq = [], alTab = 'sky', alView = 'find', alForm = null, alList = null, alQ = '';
async function allyFetch() {
  if (!onServer()) return null;
  const r = await api('/api/ally').catch(() => null);
  if (!r || r.status !== 200) return null;
  ALLY = r.data.mine; alReq = r.data.requested || [];
  S.ally = ALLY ? { lvl: ALLY.level, name: ALLY.name, tag: ALLY.tag, em: ALLY.emblem, col: ALLY.color } : null;
  return r.data;
}
async function allyClaim() {      // goods from trades (and offers that came back)
  if (!onServer()) return;
  const r = await api('/api/ally/claim', {}).catch(() => null);
  if (!r || r.status !== 200 || !r.data.got.length) return;
  r.data.got.forEach(g => grant({ k: g.k, n: g.n }));
  toast(r.data.got.map(g => (g.why === 'help' ? '+' + nf(g.n) + ' ' + (g.k === 'gem' ? tr('resources.stargems') : g.k === 'gold' ? tr('resources.gold') : g.k === 'supplies' ? tr('resources.supplies') : nameOf(g.k)) : tr(g.why === 'back' ? 'ally.got_back' : 'ally.got_trade', { n: g.n, good: nameOf(g.k), name: g.from || '' }))).join('  '), 'gold');
  render(); saveNow();
}
async function allySync() { if (VISIT || !onServer()) return; await allyFetch(); await allyClaim(); await helpClaim(); }
async function renderAlly() {
  const box = $('#albox');
  if (!onServer()) { box.innerHTML = `<div class="fr-in">${tr(MODE === 'server' ? 'ally.need_account' : 'friends.offline')}</div>`; return; }
  if (!ALLY && !alList) box.innerHTML = `<div class="empty">…</div>`;
  const d = await allyFetch();
  if (!d) { box.innerHTML = `<div class="fr-in">${tr('friends.offline')}</div>`; return; }
  allyClaim();
  if (ALLY) return renderAllyHome();
  return alView === 'create' ? renderAllyCreate() : renderAllyFind();
}
// -- not in an alliance yet: what you get, search, create
async function renderAllyFind() {
  const box = $('#albox');
  const perks = ['p_members', 'p_chat', 'p_trade', 'p_chest', 'p_bonus'].map(k => `<li>${tr('ally.' + k, { n: 30 })}</li>`).join('');
  box.innerHTML = `<div class="alfind"><div class="alhero"><div class="alh-emb">${emblem(0, 0)}${emblem(5, 2)}${emblem(1, 1)}</div><h3 class="t3">${tr('ally.hero')}</h3><ul>${perks}</ul>
      <button class="btn gold" id="alnew"><span class="t3">${tr('ally.create')}</span><span class="alcost">${ICON('coin')}${nf(AL_COST)}</span></button></div>
    <div class="alsrch"><div class="alq"><input id="alq" maxlength="20" placeholder="${tr('ally.search_ph')}" value="${esc(alQ)}" enterkeyhint="search"><button class="btn blue" id="alqgo"><span class="t3">${tr('ally.search')}</span></button></div>
      <div class="allist" id="allist"><div class="empty">…</div></div></div></div>`;
  $('#alnew').onclick = () => { alView = 'create'; alForm = alForm || { name: '', tag: '', emblem: Math.random() * 12 | 0, color: Math.random() * 8 | 0, descr: '', open: true, minEra: 1 }; renderAllyCreate(); };
  const search = async () => {
    alQ = $('#alq').value.trim();
    const r = await api('/api/ally/list?q=' + encodeURIComponent(alQ)).catch(() => null);
    if (!r || r.status !== 200) { $('#allist').innerHTML = `<div class="fr-in">${tr('friends.offline')}</div>`; return; }
    alList = r.data.list;
    $('#allist').innerHTML = alList.length ? alList.map(a => {
      const full = a.n >= r.data.max, low = S.era < a.minEra, asked = alReq.includes(a.id);
      return `<div class="alrow">${emblem(a.emblem, a.color)}<div class="alrt"><b>${esc(a.name)} <span class="tag">[${esc(a.tag)}]</span></b>
        <small>${tr('ally.lvl', { n: a.level })} · ${tr('ally.members_n', { n: a.n, max: r.data.max })} · ${a.open ? tr('ally.open') : '🔒 ' + tr('ally.closed')}${a.minEra > 1 ? ' · ' + tr('ally.min_era', { n: a.minEra }) : ''}</small>
        ${a.descr ? `<em>${esc(a.descr)}</em>` : ''}</div>
        <button class="btn ${a.open ? '' : 'blue'}" data-aljoin="${a.id}" ${full || low || asked ? 'disabled' : ''}><span class="t3">${full ? tr('ally.full') : low ? tr('era.n', { n: a.minEra }) : asked ? tr('ally.asked') : a.open ? tr('ally.join') : tr('ally.ask')}</span></button></div>`; }).join('')
      : `<div class="empty">${tr(alQ ? 'ally.none_found' : 'ally.none_yet')}</div>`;
    $$('[data-aljoin]').forEach(b => b.onclick = async () => {
      b.disabled = true;
      const x = await api('/api/ally/join', { id: +b.dataset.aljoin }).catch(() => ({ status: 0, data: {} }));
      if (x.status !== 200) { toast(socErr(x.data, { n: x.data.era }), 'red'); b.disabled = false; return; }
      if (x.data.requested) { toast(tr('ally.asked_toast'), 'gold'); alReq.push(+b.dataset.aljoin); search(); return; }
      play('build'); toast(tr('ally.joined'), 'gold'); alTab = 'sky'; renderAlly();
    });
  };
  $('#alqgo').onclick = search; $('#alq').onkeydown = e => { if (e.key === 'Enter') search(); };
  search();
}
function pickers(f, pre) {
  return `<div class="alpick"><div class="alsyms">${AL_SYM.map((_, i) => `<button class="${f.emblem === i ? 'on' : ''}" data-${pre}em="${i}">${emblem(i, f.color)}</button>`).join('')}</div>
    <div class="alcols">${AL_COLS.map(([a], i) => `<button class="${f.color === i ? 'on' : ''}" data-${pre}col="${i}" style="background:${a}"></button>`).join('')}</div></div>`;
}
function bindPickers(f, pre, redraw) {
  $$(`[data-${pre}em]`).forEach(b => b.onclick = () => { f.emblem = +b.getAttribute(`data-${pre}em`); redraw(); });
  $$(`[data-${pre}col]`).forEach(b => b.onclick = () => { f.color = +b.getAttribute(`data-${pre}col`); redraw(); });
}
function eraStep(f, id) {
  return `<div class="alstep"><button class="btn mini blue" data-st="-1" data-for="${id}"><span class="t3">−</span></button><b id="${id}">${tr('era.n', { n: f.minEra })}</b><button class="btn mini blue" data-st="1" data-for="${id}"><span class="t3">+</span></button></div>`;
}
function bindStep(f) { $$('[data-st]').forEach(b => b.onclick = () => { f.minEra = Math.max(1, Math.min(20, f.minEra + +b.dataset.st)); $('#' + b.dataset.for).textContent = tr('era.n', { n: f.minEra }); }); }
function renderAllyCreate() {
  const f = alForm, box = $('#albox');
  const keep = () => { if ($('#alname')) { f.name = $('#alname').value; f.tag = $('#altag').value; f.descr = $('#aldesc').value; } };
  box.innerHTML = `<div class="alcreate"><div class="alc-l">${emblem(f.emblem, f.color, 'big')}<b class="alc-n">${esc(f.name || tr('ally.name_ph'))}</b><span class="tag">[${esc((f.tag || 'TAG').toUpperCase())}]</span></div>
    <div class="alc-r">
      <div class="alnt"><label>${tr('ally.f_name')}<input id="alname" maxlength="20" value="${esc(f.name)}" placeholder="${tr('ally.name_ph')}"></label>
      <label class="short">${tr('ally.f_tag')}<input id="altag" maxlength="4" value="${esc(f.tag)}" placeholder="WOLF" autocapitalize="characters"></label></div>
      <div class="lab">${tr('ally.f_emblem')}</div>${pickers(f, 'c')}
      <label>${tr('ally.f_desc')}<input id="aldesc" maxlength="140" value="${esc(f.descr)}" placeholder="${tr('ally.desc_ph')}"></label>
      <div class="alrow2"><div class="alseg"><button class="${f.open ? 'on' : ''}" data-op="1">${tr('ally.open')}</button><button class="${f.open ? '' : 'on'}" data-op="0">🔒 ${tr('ally.closed')}</button></div>
        <div class="alme"><small>${tr('ally.f_min')}</small>${eraStep(f, 'alcera')}</div></div>
      <div class="alrow2"><button class="btn red" id="alback"><span class="t3">${tr('ally.back')}</span></button>
        <button class="btn gold" id="alok"><span class="t3">${tr('ally.create_go')}</span><span class="alcost">${ICON('coin')}${nf(AL_COST)}</span></button></div></div></div>`;
  const redraw = () => { keep(); renderAllyCreate(); };
  bindPickers(f, 'c', redraw); bindStep(f);
  $$('[data-op]').forEach(b => b.onclick = () => { f.open = b.dataset.op === '1'; redraw(); });
  $('#alname').oninput = () => { $('.alc-n').textContent = $('#alname').value || tr('ally.name_ph'); };
  $('#altag').oninput = () => { $('#altag').value = $('#altag').value.toUpperCase().replace(/[^A-Z0-9]/g, ''); $('.alc-l .tag').textContent = `[${$('#altag').value || 'TAG'}]`; };
  $('#alback').onclick = () => { keep(); alView = 'find'; renderAllyFind(); };
  $('#alok').onclick = async () => {
    keep();
    if (!validName(f.name.trim())) { toast(tr('social.err_bad_name'), 'red'); return; }
    if (!/^[A-Z0-9]{2,4}$/.test(f.tag.toUpperCase())) { toast(tr('social.err_bad_tag'), 'red'); return; }
    if (S.gold < AL_COST) { toast(tr('ui.not_enough_gold'), 'red'); return; }
    $('#alok').disabled = true;
    const r = await api('/api/ally/create', { ...f, name: f.name.trim(), tag: f.tag.toUpperCase() }).catch(() => ({ status: 0, data: {} }));
    if (r.status !== 200) { toast(socErr(r.data), 'red'); $('#alok').disabled = false; return; }
    S.gold -= AL_COST; play('build'); toast(tr('ally.founded', { name: f.name.trim() }), 'gold'); alView = 'find'; alForm = null; alTab = 'sky'; render(); saveNow(); renderAlly();
  };
}
// -- your alliance
const roleTxt = r => tr('ally.role_' + r);
function renderAllyHome() {
  const a = ALLY, box = $('#albox'), pct = a.next ? Math.min(100, (a.xp - a.prev) / (a.next - a.prev) * 100) : 100;
  const tabs = ['sky', 'chat', 'trade', 'members', 'hall'];
  const reqN = a.requests.length;
  box.innerHTML = `<div class="alhome"><div class="alhead">${emblem(a.emblem, a.color)}<div class="alt"><b>${esc(a.name)} <span class="tag">[${esc(a.tag)}]</span></b>
      <small>${tr('ally.lvl', { n: a.level })} · ${tr('ally.members_n', { n: a.members.length, max: a.max })} · ${roleTxt(a.role)}</small>
      <div class="albar"><i style="width:${pct}%"></i><span>${a.next ? `${nf(a.xp)} / ${nf(a.next)} XP` : tr('ally.max_lvl')}</span></div></div>
      <div class="albonus t3">+${a.level}%<small>${tr('ally.bonus_short')}</small></div></div>
    <div class="tabs altabs">${tabs.map(t => `<button class="tab t3 ${t === alTab ? 'on' : ''}" data-alt="${t}">${tr('ally.tab_' + t)}${t === 'members' && reqN ? ` <span class="dot">${reqN}</span>` : ''}</button>`).join('')}</div>
    <div class="albody" id="albody"></div></div>`;
  $$('[data-alt]').forEach(b => b.onclick = () => { alTab = b.dataset.alt; play('click'); renderAllyHome(); });
  ({ sky: alSky, chat: alChat, trade: alTrade, members: alMembers, hall: alHall })[alTab]();
}
function alSky() {     // the alliance's own little sky: the Alliance Hall in the middle and every member's island around it
  const a = ALLY, ms = [...a.members].sort((x, y) => x.joined - y.joined), n = ms.length, [c1] = AL_COLS[a.color] || AL_COLS[0];
  const isle = (x, y, s, m, i) => {
    const me = m.name === a.me, hs = Math.min(3, 1 + Math.floor((m.era - 1) / 4)), w = 34 * s, h = 17 * s;
    let houses = ''; for (let k = 0; k < hs; k++) { const hx = x + (k - (hs - 1) / 2) * 15 * s, hy = y - 3 * s + (k % 2) * 4 * s;
      houses += `<rect x="${hx - 5.5 * s}" y="${hy - 8 * s}" width="${11 * s}" height="${8 * s}" fill="#E9DCC0" stroke="#1E1A26" stroke-width="1.4"/><path d="M${hx - 7.5 * s},${hy - 7 * s} L${hx},${hy - 14 * s} L${hx + 7.5 * s},${hy - 7 * s}Z" fill="${['#B0243A', '#2F63D6', '#3E9B1F', '#7A4A2A'][(i + k) % 4]}" stroke="#1E1A26" stroke-width="1.4" stroke-linejoin="round"/>`; }
    return `<g class="alis ${me ? 'me' : ''}" data-alv="${esc(m.name)}" style="--d:${(i % 5) * 0.7}s">
      <path d="M${x - w},${y} L${x},${y + h} L${x + w},${y} L${x + w * .55},${y + h + 20 * s} L${x},${y + h + 34 * s} L${x - w * .55},${y + h + 20 * s}Z" fill="#7E8AA0" stroke="#1E1A26" stroke-width="1.6" stroke-linejoin="round"/>
      <path d="M${x - w},${y} L${x},${y - h} L${x + w},${y} L${x},${y + h}Z" fill="${me ? '#9BE07A' : '#7CC46A'}" stroke="#1E1A26" stroke-width="1.6" stroke-linejoin="round"/>${houses}
      ${me ? `<ellipse cx="${x}" cy="${y}" rx="${w + 7}" ry="${h + 5}" fill="none" stroke="#FFD84A" stroke-width="3" stroke-dasharray="6 4"/>` : ''}
      <text x="${x}" y="${y + h + 50 * s}" text-anchor="middle" class="alil">${esc((m.kingdom || m.name).slice(0, 14))}</text>
      ${m.role !== 'member' ? `<text x="${x}" y="${y - h - 16 * s}" text-anchor="middle" class="alcr">${m.role === 'leader' ? '👑' : '★'}</text>` : ''}</g>`; };
  let isles = '';
  ms.forEach((m, i) => {     // one ring up to 12 islands, a second ring after that
    const ring = n > 12 && i >= 12 ? 1 : 0, k = ring ? i - 12 : i, cnt = ring ? n - 12 : Math.min(n, 12);
    const ang = Math.PI + (k + 0.5 * ring) / cnt * Math.PI * 2, rx = ring ? 560 : 360, ry = ring ? 140 : 104;
    isles += isle(600 + Math.cos(ang) * rx, 200 + Math.sin(ang) * ry, ring ? 1.1 : 1.45, m, i);
  });
  $('#albody').innerHTML = `<div class="alsky"><svg viewBox="0 0 1200 420" preserveAspectRatio="xMidYMid meet">
    <defs><radialGradient id="alglow"><stop offset="0" stop-color="${c1}" stop-opacity=".55"/><stop offset="1" stop-color="${c1}" stop-opacity="0"/></radialGradient></defs>
    <ellipse cx="600" cy="200" rx="360" ry="104" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="2" stroke-dasharray="4 8"/>
    <circle cx="600" cy="200" r="130" fill="url(#alglow)"/>
    <g class="alhall" transform="translate(600 205) scale(.8) translate(-500 -240)"><path d="M420,240 L500,280 L580,240 L555,300 L500,330 L445,300Z" fill="#6E7A92" stroke="#1E1A26" stroke-width="2"/>
      <path d="M420,240 L500,200 L580,240 L500,280Z" fill="#7CC46A" stroke="#1E1A26" stroke-width="2" stroke-linejoin="round"/>
      <path d="M465,245 L465,215 L500,195 L535,215 L535,245 L500,262Z" fill="#8A5A3A" stroke="#1E1A26" stroke-width="2" stroke-linejoin="round"/>
      <path d="M455,218 L500,170 L545,218 L500,200Z" fill="#B0243A" stroke="#1E1A26" stroke-width="2" stroke-linejoin="round"/>
      <path d="M500,170 V120" stroke="#1E1A26" stroke-width="3"/><g transform="translate(500 120)"><path d="M0,0 h44 l-8,13 8,13 h-44Z" fill="${c1}" stroke="#1E1A26" stroke-width="2"/></g>
      <g transform="translate(474 222) scale(.62)">${emblem(a.emblem, a.color).replace(/^<svg[^>]*>|<\/svg>$/g, '')}</g></g>
    ${isles}</svg><div class="alsky-tip">${tr('ally.sky_tip')}</div></div>`;
  $$('#albody [data-alv]').forEach(g => g.addEventListener('click', () => { const nm = g.getAttribute('data-alv'); if (nm === a.me) toast(tr('ally.thats_you')); else visitPlayer(nm); }));
}
function sysLine(c) {
  let p = {}; try { p = JSON.parse(c.text); } catch (e) {}
  const x = { u: esc(p.u || ''), v: esc(p.v || ''), l: p.l, n: nf(p.n || 0), gn: p.gn, wn: p.wn, gk: p.gk ? nameOf(p.gk) : '', wk: p.wk ? nameOf(p.wk) : '' };
  return tr('ally.sys_' + c.kind, x);
}
const hhmm = t => { const d = new Date(t); return String(d.getHours()).padStart(2, '0') + ':' + String(d.getMinutes()).padStart(2, '0'); };
function chatHTML() {
  return ALLY.chat.length ? ALLY.chat.map(c => c.kind === 'msg'
    ? `<div class="almsg ${c.name === ALLY.me ? 'me' : ''}">${c.name === ALLY.me ? '' : avatar(c.name)}<div class="alb"><small>${c.name === ALLY.me ? '' : '@' + esc(c.name) + ' · '}${hhmm(c.at)}</small>${esc(c.text)}</div></div>`
    : `<div class="alsys">${sysLine(c)}</div>`).join('') : `<div class="empty">${tr('ally.chat_empty')}</div>`;
}
function alChat() {
  $('#albody').innerHTML = `<div class="alchatw"><div class="alchat" id="alchat">${chatHTML()}</div>
    <div class="alsend"><input id="almsg" maxlength="200" placeholder="${tr('ally.chat_ph')}" enterkeyhint="send"><button class="btn" id="algo"><span class="t3">${tr('ally.send')}</span></button></div></div>`;
  const ch = $('#alchat'); ch.scrollTop = ch.scrollHeight;
  const send = async () => {
    const t = $('#almsg').value.trim(); if (!t) return;
    $('#almsg').value = '';
    const r = await api('/api/ally/chat', { text: t }).catch(() => ({ status: 0, data: {} }));
    if (r.status !== 200) { toast(socErr(r.data), 'red'); $('#almsg').value = t; return; }
    await allyFetch(); if ($('#alchat')) { $('#alchat').innerHTML = chatHTML(); $('#alchat').scrollTop = 1e6; }
  };
  $('#algo').onclick = send; $('#almsg').onkeydown = e => { if (e.key === 'Enter') send(); };
}
const goodsAll = () => Object.keys(GOOD_ICON).filter(k => PRICE[k] && !isPart(k)).sort((a, b) => nameOf(a).localeCompare(nameOf(b)));
const goodChip = (k, n) => `<span class="algd">${ICON(GOOD_ICON[k] || 'lock')}<b>${nf(n)}</b><small>${esc(nameOf(k))}</small></span>`;
let alTF = { gk: '', gn: 5, wk: '', wn: 5 };
function alTrade() {
  const have = goodsAll().filter(k => (S.store[k] || 0) > 0), all = goodsAll(), mine = ALLY.trades.filter(t => t.name === ALLY.me).length;
  if (!have.includes(alTF.gk)) alTF.gk = have[0] || ''; if (!all.includes(alTF.wk) || alTF.wk === alTF.gk) alTF.wk = all.find(k => k !== alTF.gk) || '';
  const opt = (list, v) => list.map(k => `<option value="${k}" ${k === v ? 'selected' : ''}>${esc(nameOf(k))}${S.store[k] ? ' (' + nf(S.store[k]) + ')' : ''}</option>`).join('');
  const offers = ALLY.trades.length ? ALLY.trades.map(t => { const own = t.name === ALLY.me, can = (S.store[t.want_k] || 0) >= t.want_n;
    return `<div class="altr ${own ? 'own' : ''}">${avatar(t.name)}<div class="altt"><small>@${esc(t.name)} ${tr('ally.offers')}</small><div class="altx">${goodChip(t.give_k, t.give_n)}<span class="arr">⇄</span>${goodChip(t.want_k, t.want_n)}</div>
      <small>${own ? tr('ally.your_offer') : tr('ally.you_pay', { n: t.want_n, good: esc(nameOf(t.want_k)), have: nf(S.store[t.want_k] || 0) })}</small></div>
      ${own ? `<button class="btn red mini" data-tcan="${t.id}"><span class="t3">${tr('ally.take_down')}</span></button>` : `<button class="btn" data-ttake="${t.id}" ${can ? '' : 'disabled'}><span class="t3">${tr('ally.trade_go')}</span></button>`}</div>`; }).join('')
    : `<div class="empty">${tr('ally.no_offers')}</div>`;
  $('#albody').innerHTML = `<div class="altrade"><div class="alpost"><b>${tr('ally.post_title')}</b>
      ${have.length ? `<label>${tr('ally.you_give')}<div class="algrow"><select id="tgk">${opt(have, alTF.gk)}</select><input id="tgn" type="number" min="1" max="999" value="${alTF.gn}" inputmode="numeric"></div></label>
      <label>${tr('ally.you_get')}<div class="algrow"><select id="twk">${opt(all.filter(k => k !== alTF.gk), alTF.wk)}</select><input id="twn" type="number" min="1" max="999" value="${alTF.wn}" inputmode="numeric"></div></label>
      <button class="btn gold" id="tpost" ${mine >= 3 ? 'disabled' : ''}><span class="t3">${tr('ally.post')} (${mine}/3)</span></button>` : `<div class="fr-in">${tr('ally.nothing_to_trade')}</div>`}
      <p class="fr-note">${tr('ally.trade_note')}</p></div>
    <div class="aloffers">${offers}</div></div>`;
  const rd = () => { alTF = { gk: $('#tgk').value, gn: Math.max(1, Math.min(999, +$('#tgn').value | 0)), wk: $('#twk').value, wn: Math.max(1, Math.min(999, +$('#twn').value | 0)) }; };
  if ($('#tgk')) { $('#tgk').onchange = () => { rd(); alTrade(); }; $('#twk').onchange = rd; $('#tgn').onchange = rd; $('#twn').onchange = rd; }
  if ($('#tpost')) $('#tpost').onclick = async () => {
    rd(); const { gk, gn, wk, wn } = alTF;
    if ((S.store[gk] || 0) < gn) { toast(tr('ally.not_enough', { good: nameOf(gk) }), 'red'); return; }
    $('#tpost').disabled = true;
    const r = await api('/api/ally/trade', { give_k: gk, give_n: gn, want_k: wk, want_n: wn }).catch(() => ({ status: 0, data: {} }));
    if (r.status !== 200) { toast(socErr(r.data), 'red'); $('#tpost').disabled = false; return; }
    S.store[gk] -= gn; toast(tr('ally.posted'), 'gold'); render(); saveNow(); await allyFetch(); alTrade();
  };
  $$('[data-ttake]').forEach(b => b.onclick = async () => {
    const t = ALLY.trades.find(x => x.id === +b.dataset.ttake); if (!t || (S.store[t.want_k] || 0) < t.want_n) return;
    b.disabled = true;
    const r = await api('/api/ally/take', { id: t.id }).catch(() => ({ status: 0, data: {} }));
    if (r.status !== 200) { toast(socErr(r.data), 'red'); await allyFetch(); alTrade(); return; }
    S.store[t.want_k] -= t.want_n; grant({ k: t.give_k, n: t.give_n }); play('coin');
    toast(tr('ally.traded', { n: t.give_n, good: nameOf(t.give_k) }), 'gold'); render(); saveNow(); await allyFetch(); alTrade();
  });
  $$('[data-tcan]').forEach(b => b.onclick = async () => {
    b.disabled = true;
    const r = await api('/api/ally/cancel', { id: +b.dataset.tcan }).catch(() => ({ status: 0, data: {} }));
    if (r.status === 200) { grant({ k: r.data.give_k, n: r.data.give_n }); render(); saveNow(); } else toast(socErr(r.data), 'red');
    await allyFetch(); alTrade();
  });
}
function alMembers() {
  const a = ALLY, boss = a.role === 'leader', elder = boss || a.role === 'elder', rank = { leader: 0, elder: 1, member: 2 };
  const ms = [...a.members].sort((x, y) => rank[x.role] - rank[y.role] || y.given - x.given);
  const req = elder && a.requests.length ? `<div class="fr-h">${tr('ally.requests')}</div>` + a.requests.map(r => `<div class="gift frow">${avatar(r.name)}<div class="gt">${esc(r.kingdom || r.name)}<small>@${esc(r.name)} · ${tr('era.n', { n: r.era })}</small></div>
      <button class="btn" data-ans="${esc(r.name)}" data-yes="1"><span class="t3">${tr('ally.accept')}</span></button><button class="btn red mini" data-ans="${esc(r.name)}" data-yes="0"><span class="t3">✖</span></button></div>`).join('') : '';
  const list = ms.map(m => { const me = m.name === a.me;
    const acts = me ? '' : [`<button class="btn blue mini" data-mv="${esc(m.name)}"><span class="t3">${tr('friends.visit')}</span></button>`,
      boss && m.role === 'member' ? `<button class="btn mini" data-role="${esc(m.name)}" data-r="elder"><span class="t3">${tr('ally.promote')}</span></button>` : '',
      boss && m.role === 'elder' ? `<button class="btn mini gold" data-role="${esc(m.name)}" data-r="member"><span class="t3">${tr('ally.demote')}</span></button>` : '',
      boss ? `<button class="btn mini gold" data-role="${esc(m.name)}" data-r="leader"><span class="t3">👑</span></button>` : '',
      boss || (elder && m.role === 'member') ? `<button class="btn mini red" data-kick="${esc(m.name)}"><span class="t3">${tr('ally.kick')}</span></button>` : ''].join('');
    return `<div class="gift frow ${me ? 'meh' : ''}">${avatar(m.name)}<div class="gt">${esc(m.kingdom || m.name)} <span class="rl ${m.role}">${roleTxt(m.role)}</span>
      <small>@${esc(m.name)} · ${tr('era.n', { n: m.era })} · ${ICON('coin')}${nf(m.given)}${m.seen ? ' · ' + seenTxt(m.seen) : ''}</small></div><div class="alacts">${acts}</div></div>`; }).join('');
  $('#albody').innerHTML = `<div class="almem">${req}<div class="fr-h">${tr('ally.members_n', { n: a.members.length, max: a.max })}</div>${list}</div>`;
  const act = async (p, b) => { const r = await api(p, b).catch(() => ({ status: 0, data: {} })); if (r.status !== 200) toast(socErr(r.data), 'red'); await allyFetch(); if (ALLY) renderAllyHome(); else renderAlly(); };
  $$('[data-ans]').forEach(b => b.onclick = () => act('/api/ally/answer', { name: b.dataset.ans, yes: b.dataset.yes === '1' }));
  $$('[data-mv]').forEach(b => b.onclick = () => visitPlayer(b.dataset.mv));
  $$('[data-role]').forEach(b => b.onclick = () => { const go = () => act('/api/ally/role', { name: b.dataset.role, role: b.dataset.r }); if (b.dataset.r === 'leader') twoTap(b, go); else go(); });
  $$('[data-kick]').forEach(b => b.onclick = () => twoTap(b, () => act('/api/ally/kick', { name: b.dataset.kick })));
}
function alHall() {
  const a = ALLY, p = allyPerk(a.level), boss = a.role === 'leader';
  const chestTxt = [p.gems ? `${ICON('gem')}${p.gems}` : '', `${ICON('coin')}${nf(p.gold)}`, ...p.parts.map(k => ICON(k) + '1')].filter(Boolean).join(' ');
  const next = a.level < 10 ? allyPerk(a.level + 1) : null;
  const f = { emblem: a.emblem, color: a.color, minEra: a.minEra, open: a.open, descr: a.descr };
  $('#albody').innerHTML = `<div class="alhall2"><div class="alcard"><b>${tr('ally.perks_title', { n: a.level })}</b>
      <ul><li>${tr('ally.perk_prod', { n: p.prod })}</li><li>${tr('ally.perk_chest')} <span class="alchest">${chestTxt}</span></li><li>${tr('ally.perk_trade')}</li></ul>
      ${next ? `<small>${tr('ally.next_lvl', { n: a.level + 1, p: next.prod })}</small>` : ''}
      <button class="btn gold" id="alchest" ${a.chest ? 'disabled' : ''}><span class="t3">${a.chest ? tr('ally.chest_done') : tr('ally.chest_open')}</span></button></div>
    <div class="alcard"><b>${tr('ally.treasury')}</b><p class="fr-note">${tr('ally.treasury_note')}</p>
      <small class="donday">${tr('ally.don_today', { a: nf(a.donToday || 0), b: nf(a.donMax || 300) })}</small><div class="aldon">${[1000, 10000, 30000].map(n => `<button class="btn blue" data-don="${n}" ${S.gold < n || (a.donToday || 0) >= (a.donMax || 300) ? 'disabled' : ''}>${ICON('coin')}<span class="t3">${nf(n)}</span></button>`).join('')}</div></div>
    ${boss ? `<div class="alcard"><b>${tr('ally.settings')}</b>${pickers(f, 'h')}
      <label>${tr('ally.f_desc')}<input id="aledesc" maxlength="140" value="${esc(a.descr)}" placeholder="${tr('ally.desc_ph')}"></label>
      <div class="alrow2"><div class="alseg"><button class="${f.open ? 'on' : ''}" data-hop="1">${tr('ally.open')}</button><button class="${f.open ? '' : 'on'}" data-hop="0">🔒 ${tr('ally.closed')}</button></div>
      <div class="alme"><small>${tr('ally.f_min')}</small>${eraStep(f, 'alhera')}</div></div>
      <button class="btn" id="alsave"><span class="t3">${tr('ally.save')}</span></button></div>` : ''}
    <div class="alcard"><button class="btn red" id="alleave"><span class="t3">${tr('ally.leave')}</span></button><small>${tr(boss ? 'ally.leave_boss' : 'ally.leave_note')}</small></div></div>`;
  $('#alchest').onclick = async () => {
    $('#alchest').disabled = true;
    const r = await api('/api/ally/chest', {}).catch(() => ({ status: 0, data: {} }));
    if (r.status !== 200) { toast(socErr(r.data), 'red'); return; }
    const q = allyPerk(r.data.level), col = (AL_COLS[a.color] || AL_COLS[0])[0];
    GIFTS.push(...(q.gems ? [{ from: '@alliance', col, k: 'gem', n: q.gems }] : []), { from: '@alliance', col, k: 'gold', n: q.gold }, ...q.parts.map(k => ({ from: '@alliance', col, k, n: 1 })));
    play('coin'); toast(tr('ally.chest_got'), 'gold'); render(); saveNow(); await allyFetch(); renderAllyHome();
  };
  $$('[data-don]').forEach(b => b.onclick = async () => {
    const n = +b.dataset.don; if (S.gold < n) return; b.disabled = true;
    const r = await api('/api/ally/donate', { coins: n }).catch(() => ({ status: 0, data: {} }));
    if (r.status !== 200) { toast(socErr(r.data), 'red'); b.disabled = false; return; }
    S.gold -= r.data.coins; play('coin'); toast(tr('ally.donated', { n: nf(r.data.coins), xp: nf(r.data.xp) }), 'gold'); render(); saveNow(); await allyFetch(); renderAllyHome();
  });
  if (boss) {
    const keep = () => { f.descr = $('#aledesc').value; };
    bindPickers(f, 'h', () => { keep(); Object.assign(ALLY, { emblem: f.emblem, color: f.color, descr: f.descr }); alHall(); }); bindStep(f);
    $$('[data-hop]').forEach(b => b.onclick = () => { keep(); f.open = b.dataset.hop === '1'; ALLY.open = f.open; ALLY.descr = f.descr; ALLY.minEra = f.minEra; alHall(); });
    $('#alsave').onclick = async () => { keep(); const r = await api('/api/ally/edit', f).catch(() => ({ status: 0, data: {} }));
      if (r.status === 200) toast(tr('ally.saved'), 'gold'); else toast(socErr(r.data), 'red'); await allyFetch(); renderAllyHome(); };
  }
  $('#alleave').onclick = () => twoTap($('#alleave'), async () => {
    const r = await api('/api/ally/leave', {}).catch(() => ({ status: 0, data: {} }));
    if (r.status !== 200) { toast(socErr(r.data), 'red'); return; }
    toast(tr('ally.left'), 'gold'); ALLY = null; S.ally = null; alView = 'find'; render(); saveNow(); renderAlly(); allyClaim();
  });
}
setInterval(async () => {   // keep the open alliance window fresh (chat, offers, members); never while typing
  if (!$('#p-ally.on') || !ALLY || document.hidden) return;
  const typing = document.activeElement && /INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName);
  const before = JSON.stringify(ALLY); await allyFetch(); if (!ALLY) { renderAlly(); return; }
  if (JSON.stringify(ALLY) === before) return;
  if (alTab === 'chat') { const ch = $('#alchat'); if (ch) { const end = ch.scrollTop + ch.clientHeight > ch.scrollHeight - 30; ch.innerHTML = chatHTML(); if (end) ch.scrollTop = 1e6; } return; }
  if (!typing) renderAllyHome();
}, 6000);
/* Forgot password → email link → /?reset=TOKEN → choose a new password */
let resetToken = '';
$('#forgot').onclick = () => { $('#fem').value = $('#em').value; $('#ferr').textContent = ''; showStep('forgot'); };
$$('[data-back]').forEach(b => b.onclick = () => showStep('login'));
$('#forgotform').onsubmit = async e => {
  e.preventDefault(); const email = $('#fem').value.trim();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) { $('#ferr').textContent = errText('bad_email'); return; }
  if (MODE !== 'server' || !CFG.reset) { $('#ferr').textContent = tr('auth.err_reset_not_set_up'); return; }
  const r = await api('/api/auth/forgot', { email, lang }).catch(() => ({ status: 0, data: {} }));
  if (r.status !== 200) { $('#ferr').textContent = errText(r.data.error || 'server'); return; }
  $('#ferr').textContent = ''; $('#forgotform').insertAdjacentHTML('afterend', `<p class="anote ok">✔ ${tr('auth.link_sent')}</p>`); $('#forgotform').hidden = true;
};
$('#resetform').onsubmit = async e => {
  e.preventDefault(); const pw = $('#rpw').value;
  if (pw.length < 8) { $('#rerr').textContent = errText('weak_password'); return; }
  if (pw !== $('#rpw2').value) { $('#rerr').textContent = tr('auth.pw_mismatch'); return; }
  const r = await api('/api/auth/reset', { token: resetToken, password: pw, remember: true }).catch(() => ({ status: 0, data: {} }));
  if (r.status !== 200) { $('#rerr').textContent = errText(r.data.error || 'server'); return; }
  profile = fromUser(r.data.user); toast(tr('auth.pw_saved'), 'gold');
  if (r.data.user.profileDone) enterWorld(); else showNameStep();
};
$('[data-guest]').onclick = () => { profile = { provider: 'guest', remember: true }; showNameStep(); };
$('#toggle-reg').onclick = () => {
  regMode = !regMode; $('#aerr').textContent = '';
  $('#esubmit-t').textContent = tr(regMode ? 'auth.register' : 'auth.signin');
  $('#toggle-reg').textContent = tr(regMode ? 'auth.have_account' : 'auth.no_account');
  $('#pw').autocomplete = regMode ? 'new-password' : 'current-password';
  $('#pw').placeholder = tr(regMode ? 'auth.pw_hint' : 'auth.password');
};
$('#emailform').onsubmit = async e => {
  e.preventDefault();
  const email = $('#em').value.trim(), password = $('#pw').value, remember = $('#remember').checked;
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) { $('#aerr').textContent = errText('bad_email'); return; }
  if (password.length < 8) { $('#aerr').textContent = errText(regMode ? 'weak_password' : 'wrong_login'); return; }
  if (MODE !== 'server') { profile = { provider: 'Email', remember }; showNameStep(); return; }
  $('#esubmit').disabled = true;
  const r = await api(regMode ? '/api/auth/register' : '/api/auth/login', { email, password, remember }).catch(() => ({ status: 0, data: {} }));
  $('#esubmit').disabled = false;
  if (r.status !== 200) { $('#aerr').textContent = errText(r.data.error || 'server'); return; }
  profile = fromUser(r.data.user);
  if (r.data.user.profileDone) enterWorld(); else showNameStep();
};
let uTimer = 0;
const validUser = u => /^[A-Za-z0-9_]{3,16}$/.test(u);
function checkUsername() {
  const u = $('#uname').value.trim(), h = $('#uhint');
  clearTimeout(uTimer); h.className = 'hint';
  if (!validUser(u)) { h.textContent = tr('auth.username_hint'); if (u.length >= 3) h.classList.add('bad'); return; }
  if (MODE !== 'server') { h.textContent = tr('auth.free'); h.classList.add('ok'); return; }
  uTimer = setTimeout(async () => {
    const r = await api('/api/username-free?u=' + encodeURIComponent(u)).catch(() => null);
    if (!r || $('#uname').value.trim() !== u) return;
    h.textContent = tr(r.data.free ? 'auth.free' : 'auth.taken'); h.classList.add(r.data.free ? 'ok' : 'bad');
  }, 350);
}
$('#uname').addEventListener('input', checkUsername);
$('#kdice').onclick = () => { $('#kname').value = randomName(); $('#kerr').textContent = ''; };
$('#kname').addEventListener('keydown', e => { if (e.key === 'Enter') $('#kgo').click(); });
$('#kgo').onclick = async () => {
  const username = $('#uname').value.trim(), n = $('#kname').value.trim().replace(/\s+/g, ' ');
  if (!validUser(username)) { $('#kerr').textContent = errText('bad_username'); return; }
  if (!validName(n)) { $('#kerr').textContent = tr('auth.bad_name'); return; }
  if (MODE === 'server' && profile.provider !== 'guest') {
    $('#kgo').disabled = true;
    const r = await api('/api/profile', { username, kingdom: n }).catch(() => ({ status: 0, data: {} }));
    $('#kgo').disabled = false;
    if (r.status !== 200) { $('#kerr').textContent = errText(r.data.error || 'server'); return; }
    profile = fromUser(r.data.user);
  } else {
    profile.username = username; profile.name = n;
    if (profile.remember) store.set(profile); else store.clear();
  }
  enterWorld(); setTimeout(() => toast(tr('auth.founded', { name: n }), 'gold'), 1700);
};
$('#logout').onclick = async () => {
  await saveNow(); store.clear();
  if (MODE === 'server') await api('/api/auth/logout', {}).catch(() => {});
  location.reload();
};
function flyIn() {
  const from = { ...vb }, start = performance.now(), dur = 1600, ease = t => 1 - Math.pow(1 - t, 3);
  (function f(now) {
    const k = ease(Math.min(1, (now - start) / dur));
    vb = { x: from.x + (target.x - from.x) * k, y: from.y + (target.y - from.y) * k, w: from.w + (target.w - from.w) * k, h: from.h + (target.h - from.h) * k };
    if (k < 1) { previewVB(); requestAnimationFrame(f); } else { applyVB(); setTimeout(() => { if (S.tut < TUT.length) say('tutorial.' + TUT[S.tut].k); }, 200); }
  })(start);
}
setInterval(() => { if (loaded) evSync(); }, 30000);
/* ---------- Story: a short motion comic for the first visit and before each new Age. Pip narrates. ---------- */
const TRAILERS = {
  intro: [{ mus: 'storm', s: 0, cap: 'trailer.i1', t: 5400, sfx: 'strike' }, { mus: 'lonely', s: 1, cap: 'trailer.i2', t: 4200, sfx: 'whoosh' }, { mus: 'hope', s: 2, cap: 'trailer.i3', t: 4600, sfx: 'chime' },
          { mus: 'voyage', s: 3, cap: 'trailer.i4', t: 4600, sfx: 'whoosh' }, { mus: 'rise', s: 4, cap: 'trailer.i5', t: 4800, sfx: 'rise' }, { mus: 'glory', s: 15, cap: 'trailer.i5b', t: 5400, sfx: 'chime' }, { mus: 'title', s: 14, title: 1, cap: 'trailer.i6', t: 4600, sfx: 'chime' }],
  age2: [{ mus: 'voyage', s: 5, cap: 'trailer.a2_1', t: 4600, sfx: 'whoosh' }, { mus: 'rise', s: 6, cap: 'trailer.a2_2', t: 4600, sfx: 'rise' }, { mus: 'glory', s: 7, cap: 'trailer.a2_3', t: 4600, sfx: 'chime' }],
  age3: [{ mus: 'mystery', s: 8, cap: 'trailer.a3_1', t: 4600, sfx: 'chime' }, { mus: 'forge', s: 9, cap: 'trailer.a3_2', t: 4400, sfx: 'rumble' }, { mus: 'rise', s: 10, cap: 'trailer.a3_3', t: 4600, sfx: 'rise' }],
  age4: [{ mus: 'storm', s: 11, cap: 'trailer.a4_1', t: 4600, sfx: 'thunder' }, { mus: 'hope', s: 12, cap: 'trailer.a4_2', t: 4600, sfx: 'pop' }, { mus: 'glory', s: 13, cap: 'trailer.a4_3', t: 5200, sfx: 'whoosh' }],
};
let trailerEnd = null;
/* Turn one scene's SVG into stacked pictures: every element with an st-* class becomes its own <div> (a GPU layer the
   browser only moves, never redraws), and the still parts between them become <img>s. Built once per scene, just before it plays. */
const TR_CLIP = { x0: -420, y0: -220, x1: 2020, y1: 1120 };
function trDefsFor(markup, seen = new Set(), out = []) {
  const re = /(?:url\(#|href="#)([\w-]+)/g; let m;
  while ((m = re.exec(markup))) { const id = m[1]; if (seen.has(id)) continue; seen.add(id);
    const el = document.getElementById(id); if (!el) continue; const h = el.outerHTML; out.push(h); trDefsFor(h, seen, out); }
  return out;
}
function trBuildScene(sc) {
  if (sc.dataset.built) return; const svg0 = sc.querySelector(':scope > svg'); if (!svg0) return;
  let host = $('#tr-measure'); if (!host) { host = document.createElement('div'); host.id = 'tr-measure'; document.body.appendChild(host); }
  svg0.querySelectorAll('use').forEach(u => {   // inline icon symbols: <use> of another SVG's symbol measures wrongly and can't travel into an image
    const sym = document.getElementById((u.getAttribute('href') || '').slice(1)); if (!sym || sym.tagName !== 'symbol') return;
    const vb = (sym.getAttribute('viewBox') || '0 0 64 64').split(/[ ,]+/).map(Number), w = +(u.getAttribute('width') || vb[2]);
    const v = document.createElementNS('http://www.w3.org/2000/svg', 'g');
    v.setAttribute('transform', `translate(${+(u.getAttribute('x') || 0)},${+(u.getAttribute('y') || 0)}) scale(${w / vb[2]}) translate(${-vb[0]},${-vb[1]})`);
    v.innerHTML = sym.innerHTML; u.replaceWith(v); });
  host.appendChild(svg0); const root = svg0, rb = root.getBoundingClientRect(), inv = root.getScreenCTM().inverse();
  const boxOf = nodes => { let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    for (const n of nodes) { if (n.tagName === 'defs') continue; const r = n.getBoundingClientRect(); if (!r.width && !r.height) continue;
      x0 = Math.min(x0, r.left - rb.left); y0 = Math.min(y0, r.top - rb.top); x1 = Math.max(x1, r.right - rb.left); y1 = Math.max(y1, r.bottom - rb.top); }
    if (x0 > x1) return null; const p = 16;
    x0 = Math.max(TR_CLIP.x0, Math.floor(x0 - p)); y0 = Math.max(TR_CLIP.y0, Math.floor(y0 - p)); x1 = Math.min(TR_CLIP.x1, Math.ceil(x1 + p)); y1 = Math.min(TR_CLIP.y1, Math.ceil(y1 + p));
    return x1 > x0 && y1 > y0 ? { x: x0, y: y0, w: x1 - x0, h: y1 - y0 } : null; };
  const pic = (nodes, parent, box, pbox) => {
    const m = inv.multiply(parent.getScreenCTM()), html = nodes.map(n => n.outerHTML).join('');
    const doc = `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${box.w}" height="${box.h}" viewBox="${box.x} ${box.y} ${box.w} ${box.h}"><defs>${trDefsFor(html).join('')}</defs>` +
      `<g transform="translate(800 450) matrix(${m.a} ${m.b} ${m.c} ${m.d} ${m.e} ${m.f})">${html}</g></svg>`;
    const im = new Image(); im.decoding = 'async'; im.src = URL.createObjectURL(new Blob([doc], { type: 'image/svg+xml' }));
    im.style.cssText = `left:${box.x - pbox.x}px;top:${box.y - pbox.y}px;width:${box.w}px;height:${box.h}px`; return im;
  };
  const isLayer = n => n.nodeType === 1 && [...n.classList].some(c => c.startsWith('st-'));
  const build = (el, into, pbox) => {   // el's children -> images and child layers, in drawing order
    let run = [];
    const flush = () => { if (!run.length) return; const b = boxOf(run); if (b) into.appendChild(pic(run, el, b, pbox)); run = []; };
    for (const n of el.children) {
      if (!isLayer(n)) {   // a plain group that holds moving parts deeper down: open it up (unless it clips, masks or fades)
        const deep = n.querySelector && n.querySelector('[class^="st-"], [class*=" st-"]') && !n.getAttribute('clip-path') && !n.getAttribute('mask') && !n.getAttribute('filter') && !n.getAttribute('opacity');
        if (deep) { flush(); build(n, into, pbox); } else run.push(n); continue; }
      flush(); const b = boxOf([n]); if (!b) continue;
      const d = document.createElement('div'); d.className = 'tr-ly ' + n.getAttribute('class');
      d.style.cssText = `left:${b.x - pbox.x}px;top:${b.y - pbox.y}px;width:${b.w}px;height:${b.h}px;` + (n.getAttribute('style') || '');
      if (n.getAttribute('opacity')) d.style.opacity = n.getAttribute('opacity');
      if (n.children.length) build(n, d, b); else { const nb = boxOf([n]); if (nb) { const c = n.cloneNode(true); c.removeAttribute('class'); const tmp = document.createElementNS('http://www.w3.org/2000/svg', 'g'); tmp.appendChild(c); n.parentNode.insertBefore(tmp, n); d.appendChild(pic([tmp], n.parentNode, nb, b)); tmp.remove(); } }
      into.appendChild(d);
    }
    flush();
  };
  const stage = document.createElement('div'); stage.className = 'tr-stage'; const cam = document.createElement('div'); cam.className = 'tr-cam'; stage.appendChild(cam);
  build(root, cam, { x: 0, y: 0 });
  root.remove(); sc.appendChild(stage); sc.dataset.built = 1;
}
function trFit() {   // scale the 1600 x 900 stage to cover the screen, a little above centre so the caption never hides the scene
  const W = innerWidth, H = innerHeight, r = W / H, k = r >= 1 ? Math.max(W / 1600, H / 900) : W / 860;
  $$('#trailer .tr-stage').forEach(st => st.style.transform = `scale(${k}) translate(-800px,${r >= 1 ? -510 : -420}px)`);
}
addEventListener('resize', () => { if (!$('#trailer').hidden) trFit(); });
function trSet(T, i) {   // show step i at once (used by the player and by the frame-exact video recorder)
  const scs = [...$('#tr-scenes').children], st = T[i], el = st.s === 'title' ? $('#tr-title') : scs[st.s];
  if (el !== $('#tr-title')) trBuildScene(el);
  if (st.title && !el.querySelector('.ka-logo')) { const r = document.createElement('div'); r.className = 'ka-rays'; const cam = el.querySelector('.tr-cam'); cam.insertBefore(r, cam.children[1] || null); el.appendChild($('#splash .ka-logo').cloneNode(true)); }
  [...scs, $('#tr-title')].forEach(x => x.classList.toggle('on', x === el)); trFit();
  [...$('#tr-dots').children].forEach((d, k) => d.classList.toggle('on', k <= i));
  const say = $('#tr-say'); say.classList.remove('in'); $('#tr-cap').textContent = st.cap ? tr(st.cap) : ''; void say.offsetWidth; say.classList.add('in');
  const nx = T[i + 1]; if (nx && nx.s !== 'title') setTimeout(() => trBuildScene(scs[nx.s]), 120);   // prepare the next scene while this one plays
}
function trOpen(name) {
  const T = TRAILERS[name]; if (!T) return null;
  if (!$('#tr-scenes').children.length) $('#tr-scenes').appendChild($('#tr-tpl').content.cloneNode(true));   // scenes are only built the first time a story plays
  if (!$('#tr-title').innerHTML) $('#tr-title').innerHTML = $('#splash .splart').outerHTML + '<h1 class="logo">STARVANE</h1>';
  $('#trailer').hidden = false; $('#tr-dots').innerHTML = T.map(() => '<i></i>').join(''); return T;
}
function playTrailer(name, done) {
  const T = trOpen(name); if (!T) { done && done(); return; }
  let i = -1, timer = 0, sw = 0;
  storyMusicStart();
  const finish = () => { clearTimeout(timer); clearTimeout(sw); storyMusicStop(); $$('#tr-scenes > .tr-sc, #tr-title').forEach(x => x.classList.remove('on')); $('#trailer').hidden = true; trailerEnd = null; done && done(); };
  trailerEnd = finish;
  const wipe = () => { const f = $('#tr-fade'); f.classList.remove('go'); void f.offsetWidth; f.classList.add('go'); };
  const step = () => {
    i++; if (i >= T.length) { wipe(); sw = setTimeout(finish, 460); return; }
    if (i === 0) trSet(T, 0); else { wipe(); const k = i; sw = setTimeout(() => trSet(T, k), 460); }
    play(T[i].sfx); storyCue(T[i].mus, i === 0 ? 0.05 : 0.46, T[i].t + 0.46); timer = setTimeout(step, T[i].t + (i === 0 ? 0 : 460));
  };
  step();
}
window.__story = { open: trOpen, set: (name, i) => trSet(TRAILERS[name], i), build: name => TRAILERS[name].forEach(st => st.s !== 'title' && trBuildScene([...$('#tr-scenes').children][st.s])) };
$('#tr-skip').onclick = () => trailerEnd && trailerEnd();
$('#replayintro').onclick = () => { closePanels(); playTrailer('intro'); };


/* ---------- first-time explainers. The first time a player opens a screen or taps a kind of building, Pip explains
   what it does (a) and what it can grow into (g). Never during the tutorial or a story; the blue "?" in each screen shows it again. */
const HINT_PANELS = ['build', 'quests', 'research', 'expeditions', 'market', 'storage', 'gifts', 'events', 'shop', 'orders', 'craft', 'obs', 'plot'];
let curHint = null;
function bldHintKey(key) {
  if (key === 'town_hall') return 'b_hall'; if (key === 'scholar_tower') return 'b_spire'; if (key === 'storehouse') return 'b_store';
  const d = BUILDINGS[key] || {};
  return d.res === 'gold' ? 'b_home' : d.res === 'supplies' ? 'b_steel' : d.res === 'happiness' ? 'b_decor' : d.res ? 'b_farm' : null;
}
function showHint(k) {
  if (!k) return; $('#hint-t').textContent = tr('hint.' + k + '.t'); $('#hint-a').textContent = tr('hint.' + k + '.a'); $('#hint-g').textContent = tr('hint.' + k + '.g');
  $('#hint').hidden = false; play('pop');
}
function hideHint() { $('#hint').hidden = true; }
function maybeHint(k) {
  curHint = k; if (!k || /[?&]fast/.test(location.search) && !/[?&]hints/.test(location.search)) return;
  S.seen = S.seen || {};
  if (S.seen['h_' + k] || S.tut < TUT.length || !$('#trailer').hidden) return;
  S.seen['h_' + k] = 1; scheduleSave(); setTimeout(() => { if ($('.panel.on')) showHint(k); }, 380);
}
$('#hint-ok').onclick = hideHint;
$('#hint').addEventListener('click', e => { if (!e.target.closest('.hint-card')) hideHint(); });
addEventListener('keydown', e => { if (e.key === 'Escape' && !$('#hint').hidden) { e.stopPropagation(); hideHint(); } }, true);
[...HINT_PANELS, 'building'].forEach(id => { const p = $('#p-' + id); if (!p) return;
  const q = document.createElement('button'); q.className = 'hintq t3'; q.textContent = '?'; q.setAttribute('aria-label', 'Help');
  q.onclick = e => { e.stopPropagation(); showHint(curHint); }; p.appendChild(q); });
/* ---------- full screen. Phones go full screen and lock landscape on the first tap (where the browser allows it);
   iPhone Safari has no full-screen mode for pages, so there we explain "Add to Home Screen" (the home-screen app opens full screen). */
const FS = {
  can: !!(document.documentElement.requestFullscreen || document.documentElement.webkitRequestFullscreen),
  app: matchMedia('(display-mode: fullscreen), (display-mode: standalone)').matches || navigator.standalone === true,
  on() { return !!(document.fullscreenElement || document.webkitFullscreenElement); },
  phone: matchMedia('(pointer:coarse)').matches && Math.min(screen.width, screen.height) <= 600,
};
function lockLandscape() { try { screen.orientation && screen.orientation.lock && screen.orientation.lock('landscape').catch(() => {}); } catch (e) {} }
function goFull() {
  if (FS.on() || !FS.can) return Promise.resolve();
  const el = document.documentElement, rq = el.requestFullscreen ? el.requestFullscreen({ navigationUI: 'hide' }) : el.webkitRequestFullscreen();
  return Promise.resolve(rq).then(lockLandscape).catch(() => {});
}
function exitFull() { if (!FS.on()) return; (document.exitFullscreen || document.webkitExitFullscreen).call(document); }
function syncFs() {
  const on = FS.on() || FS.app; document.body.classList.toggle('fs', on);
  $$('[data-fs]').forEach(b => { b.classList.toggle('on', (b.dataset.fs === 'on') === on); b.hidden = !FS.can || FS.app; });
  $('#fshow').hidden = FS.can || FS.app; $('#fsrow').hidden = FS.app;
  $('#fsbtn').hidden = !FS.can || FS.app;
  $('#rotfs').hidden = !FS.can || FS.app; $('#rotios').hidden = FS.can || FS.app || !FS.phone;
}
['fullscreenchange', 'webkitfullscreenchange'].forEach(ev => document.addEventListener(ev, syncFs));
$$('[data-fs]').forEach(b => b.onclick = () => { b.dataset.fs === 'on' ? goFull() : exitFull(); try { localStorage.setItem('sv_fs', b.dataset.fs); } catch (e) {} play('click'); });
$('#fsbtn').onclick = () => { goFull(); try { localStorage.setItem('sv_fs', 'on'); } catch (e) {} play('click'); };
$('#fshow').onclick = () => toast(tr('screen.ios'));
$('#rotfs').onclick = () => goFull();
// on phones the first tap anywhere opens full screen, unless the player switched it off in Settings
document.addEventListener('pointerup', function first(e) {
  if (!FS.phone || FS.app || !FS.can) return;
  let pref = null; try { pref = localStorage.getItem('sv_fs'); } catch (err) {}
  if (pref !== 'off' && !e.target.closest('[data-fs]')) goFull();
}, { capture: true });
syncFs();
}
</script>
</body>
</html>
"""
