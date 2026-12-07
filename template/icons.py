"""Flat icons in the e-souk style: blue #2563EB, lime #A3E635, navy #0F172A, white."""
B = "#2563EB"; L = "#A3E635"; D = "#0F172A"; W = "#FFFFFF"; LB = "#DBEAFE"


def svg(inner, size=120, vb=120):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {vb} {vb}">{inner}</svg>'


ICONS = {
    # jar of cream
    "jar": f'<rect x="28" y="22" width="64" height="18" rx="6" fill="{L}"/><rect x="22" y="38" width="76" height="62" rx="14" fill="{B}"/><rect x="34" y="56" width="52" height="24" rx="6" fill="{W}"/><circle cx="60" cy="68" r="6" fill="{L}"/>',
    # bottle of oil
    "bottle": f'<rect x="50" y="12" width="20" height="14" rx="4" fill="{L}"/><path d="M48 26h24v14c10 6 16 14 16 26v34a10 10 0 0 1-10 10H42a10 10 0 0 1-10-10V66c0-12 6-20 16-26z" fill="{B}"/><rect x="40" y="66" width="40" height="26" rx="6" fill="{W}"/><circle cx="60" cy="79" r="5" fill="{L}"/>',
    # tube of cream
    "tube": f'<path d="M36 18h48l-6 70H42z" fill="{B}"/><rect x="42" y="88" width="36" height="12" rx="3" fill="{D}"/><rect x="48" y="100" width="24" height="10" rx="3" fill="{L}"/><rect x="46" y="38" width="28" height="30" rx="5" fill="{W}"/><rect x="36" y="14" width="48" height="8" rx="3" fill="{D}"/>',
    # headphones / earphones
    "headphones": f'<path d="M24 70V60a36 36 0 0 1 72 0v10" fill="none" stroke="{D}" stroke-width="8" stroke-linecap="round"/><rect x="16" y="62" width="24" height="38" rx="10" fill="{B}"/><rect x="80" y="62" width="24" height="38" rx="10" fill="{B}"/><circle cx="28" cy="81" r="5" fill="{L}"/><circle cx="92" cy="81" r="5" fill="{L}"/>',
    # wired earbuds
    "earbuds": f'<path d="M40 52c0 30 10 40 20 50M80 52c0 30-10 40-20 50" fill="none" stroke="{D}" stroke-width="5" stroke-linecap="round"/><circle cx="40" cy="38" r="16" fill="{B}"/><circle cx="80" cy="38" r="16" fill="{B}"/><circle cx="40" cy="38" r="6" fill="{L}"/><circle cx="80" cy="38" r="6" fill="{L}"/><rect x="54" y="98" width="12" height="14" rx="3" fill="{L}"/>',
    # sneaker
    "shoe": f'<path d="M14 78c0-14 4-36 12-42h16c2 10 12 16 24 18l26 6c10 2 16 10 16 18z" fill="{B}"/><rect x="12" y="78" width="98" height="16" rx="8" fill="{D}"/><path d="M46 50l6 8M56 52l6 8M66 54l6 8" stroke="{W}" stroke-width="5" stroke-linecap="round"/><circle cx="28" cy="64" r="6" fill="{L}"/>',
    # handbag
    "bag": f'<path d="M42 44V34a18 18 0 0 1 36 0v10" fill="none" stroke="{D}" stroke-width="7" stroke-linecap="round"/><path d="M22 44h76l-6 58H28z" fill="{B}"/><rect x="50" y="56" width="20" height="14" rx="4" fill="{L}"/>',
    # clutch / pouch
    "pouch": f'<rect x="16" y="36" width="88" height="56" rx="12" fill="{B}"/><path d="M16 46l44 28 44-28V48c0-7-5-12-12-12H28c-7 0-12 5-12 12z" fill="{D}" opacity=".25"/><path d="M16 44l44 30 44-30" fill="none" stroke="{W}" stroke-width="5" stroke-linejoin="round"/><circle cx="60" cy="74" r="8" fill="{L}"/>',
    # charger plug
    "charger": f'<rect x="46" y="14" width="7" height="20" rx="3" fill="{D}"/><rect x="67" y="14" width="7" height="20" rx="3" fill="{D}"/><rect x="30" y="32" width="60" height="56" rx="14" fill="{B}"/><circle cx="60" cy="58" r="7" fill="{L}"/><path d="M60 88v14c0 6 4 10 10 10h14" fill="none" stroke="{D}" stroke-width="6" stroke-linecap="round"/>',
    # cable
    "cable": f'<path d="M30 30c0 40 60 20 60 60" fill="none" stroke="{D}" stroke-width="7" stroke-linecap="round"/><rect x="18" y="8" width="24" height="30" rx="6" fill="{B}"/><rect x="25" y="2" width="10" height="10" rx="2" fill="{L}"/><rect x="78" y="82" width="24" height="30" rx="6" fill="{B}"/><rect x="85" y="108" width="10" height="10" rx="2" fill="{L}"/>',
    # phone
    "phone": f'<rect x="34" y="10" width="52" height="100" rx="12" fill="{D}"/><rect x="40" y="20" width="40" height="76" rx="5" fill="{B}"/><circle cx="60" cy="103" r="4" fill="{L}"/><rect x="48" y="34" width="24" height="24" rx="5" fill="{W}"/><rect x="48" y="66" width="24" height="6" rx="3" fill="{L}"/><rect x="48" y="78" width="16" height="6" rx="3" fill="{W}"/>',
    # gift
    "gift": f'<rect x="18" y="52" width="84" height="54" rx="8" fill="{B}"/><rect x="12" y="38" width="96" height="20" rx="6" fill="{D}"/><rect x="52" y="38" width="16" height="68" fill="{L}"/><path d="M60 38c-8-18-30-22-30-8 0 8 18 8 30 8zM60 38c8-18 30-22 30-8 0 8-18 8-30 8z" fill="{L}"/>',
    # insulated food container (hot pot)
    "pot": f'<ellipse cx="60" cy="40" rx="42" ry="10" fill="{D}"/><rect x="52" y="24" width="16" height="12" rx="4" fill="{L}"/><path d="M18 44h84v34c0 14-12 26-26 26H44c-14 0-26-12-26-26z" fill="{B}"/><rect x="18" y="58" width="84" height="8" fill="{L}"/>',
    # camera
    "camera": f'<path d="M22 40h18l8-12h24l8 12h18a8 8 0 0 1 8 8v44a8 8 0 0 1-8 8H22a8 8 0 0 1-8-8V48a8 8 0 0 1 8-8z" fill="none" stroke="{W}" stroke-width="7" stroke-linejoin="round"/><circle cx="60" cy="68" r="16" fill="none" stroke="{W}" stroke-width="7"/>',
    # sun
    "sun": f'<circle cx="60" cy="60" r="22" fill="{L}"/>' + "".join(
        f'<rect x="56" y="10" width="8" height="18" rx="4" fill="{B}" transform="rotate({a} 60 60)"/>' for a in range(0, 360, 45)),
    # plain backdrop
    "backdrop": f'<rect x="18" y="18" width="84" height="62" rx="8" fill="{LB}"/><path d="M18 80h84v20a8 8 0 0 1-8 8H26a8 8 0 0 1-8-8z" fill="{B}"/><rect x="48" y="52" width="24" height="34" rx="6" fill="{L}"/>',
    # zoom / detail
    "zoom": f'<circle cx="50" cy="50" r="30" fill="{LB}" stroke="{B}" stroke-width="8"/><rect x="74" y="70" width="14" height="40" rx="7" fill="{D}" transform="rotate(-45 81 90)"/><circle cx="50" cy="50" r="10" fill="{L}"/>',
    # photo stack
    "stack": f'<rect x="30" y="16" width="64" height="74" rx="8" fill="{LB}" transform="rotate(8 62 53)"/><rect x="22" y="24" width="64" height="74" rx="8" fill="{B}"/><path d="M30 84l16-20 12 12 8-8 12 16z" fill="{W}"/><circle cx="68" cy="42" r="7" fill="{L}"/>',
    # sparkle / clean
    "sparkle": f'<path d="M50 16c4 22 12 30 34 34-22 4-30 12-34 34-4-22-12-30-34-34 22-4 30-12 34-34z" fill="{B}"/><path d="M88 66c2 10 6 14 16 16-10 2-14 6-16 16-2-10-6-14-16-16 10-2 14-6 16-16z" fill="{L}"/>',
    # cash
    "cash": f'<rect x="12" y="34" width="84" height="52" rx="8" fill="none" stroke="{W}" stroke-width="7"/><path d="M28 26h76v52" fill="none" stroke="{W}" stroke-width="7" stroke-linejoin="round"/><circle cx="54" cy="60" r="10" fill="none" stroke="{W}" stroke-width="7"/>',
    # receipt
    "receipt": f'<path d="M28 12h64v96l-10-8-11 8-11-8-11 8-11-8-10 8z" fill="none" stroke="{W}" stroke-width="7" stroke-linejoin="round"/><path d="M42 38h36M42 56h36M42 74h20" stroke="{W}" stroke-width="7" stroke-linecap="round"/>',
    # return arrow
    "return": f'<path d="M48 30L30 48l18 18" fill="none" stroke="{W}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M32 48h40a20 20 0 0 1 0 40H50" fill="none" stroke="{W}" stroke-width="8" stroke-linecap="round"/>',
    # chat with lock
    "chatlock": f'<path d="M18 22h84a8 8 0 0 1 8 8v48a8 8 0 0 1-8 8H48l-20 18V86H18a8 8 0 0 1-8-8V30a8 8 0 0 1 8-8z" fill="none" stroke="{W}" stroke-width="7" stroke-linejoin="round"/><rect x="46" y="50" width="28" height="22" rx="4" fill="{W}"/><path d="M52 50v-6a8 8 0 0 1 16 0v6" fill="none" stroke="{W}" stroke-width="5"/><circle cx="60" cy="61" r="3.5" fill="{L}"/>',
    # shield check
    "shield": f'<path d="M60 8l44 16v30c0 30-20 50-44 60C36 104 16 84 16 54V24z" fill="{B}"/><path d="M40 58l14 14 28-30" fill="none" stroke="{L}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
    # check circle (for lists)
    "check": f'<circle cx="60" cy="60" r="52" fill="{L}"/><path d="M36 62l16 16 32-34" fill="none" stroke="{D}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>',
    # play
    "play": f'<circle cx="60" cy="60" r="56" fill="{L}"/><path d="M48 36l38 24-38 24z" fill="{D}"/>',
    # storefront (generic shop)
    "store": f'<path d="M14 40l10-24h72l10 24z" fill="{B}"/><path d="M14 40c0 8 6 12 13 12s13-4 13-12c0 8 6 12 13 12s14-4 14-12c0 8 6 12 13 12s13-4 13-12c0 8 6 12 13 12" fill="none" stroke="{B}" stroke-width="6"/><rect x="22" y="56" width="76" height="50" rx="4" fill="none" stroke="{B}" stroke-width="7"/><rect x="48" y="76" width="24" height="30" fill="{L}"/>',
}


def icon(name, size=120):
    return svg(ICONS[name], size)
