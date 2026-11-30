"""HiddenFrontlines #011 – Operation Mincemeat, vertical Short (1080x1920) on the cinematic-film engine.
Vertical frame: at zoom z it shows 3840/z wide and 6827/z tall world px, so the wall is one column:
ID card (hook) above the map, the map (Spain, Berlin, Greece, Sardinia, Sicily), the fake-life cards below,
the title at the bottom. No real photos or portraits: recreated documents labelled RECREATION, cards, stamps."""
from engine import HILITE, BigText, Card, Film, GeoMap, PaperDoc, PenMark, Route, Stamp, StringLine, XMarker

K = 24000
LBL = dict(size=2.4, label_size=130)
RED = (168, 26, 22)


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="wall")
    cam, foc, cue = film.cam, film.focus, film.cue

    med = film.add(GeoMap(doc.map("med"), K, look="explainer"))
    hu, be, at, ca, sy = (med.place(n) for n in ("Huelva", "Berlin", "Athens", "Cagliari", "Syracuse"))
    IX, IY = hu[0] + 1500, -9800                 # ID card above the map
    CX = hu[0] + 1500                             # card column below the map
    C1, C2, C3 = 6600, 8500, 10400
    TY = 12600

    # 1 hook: the ID card and the stamp, at second 0
    film.add(PaperDoc(IX, IY, 2600, 1800, rot=-1.5, t_in=0.0, rows=6,
                      header=(("NAVAL IDENTITY CARD", 130, "cond"), ("MAJOR WILLIAM MARTIN, R.M.", 112, "serif"), ("RECREATION", 62, "mono"))))
    film.add(Stamp("NEVER EXISTED", IX, IY + 300, size=330, rot=-8, t_in=W(1, "existed") - 0.05))
    film.add(BigText("GERMANY MOVED TROOPS", IX, IY + 1900, 300, W(1, "troops") - 0.2, bar=HILITE, bar_h=0.92, rgb=(30, 26, 22), shadow=False, t_out=L(3)))
    cam(0.0, IX, IY + 200, 1.15, -1.0)
    cam(W(1, "existed") + 0.3, IX, IY + 400, 1.2, -0.6)
    cam(E(1), IX, IY + 1100, 1.0, -0.2)
    foc(0.0, IX, IY + 300, 2200, 0.55)

    # 2 found off Spain, letters chained to him
    film.add(XMarker(*hu, "HUELVA, SPAIN", t_in=W(2, "Spain") - 0.1, side="right", **LBL))
    lx, ly = hu[0] - 600, hu[1] + 3100
    film.add(PaperDoc(lx, ly, 2200, 2700, rot=1.8, t_in=W(2, "letters") - 0.15, rows=12,
                      header=(("MOST SECRET", 150, "cond"), ("RECREATION", 66, "mono"))))
    film.add(StringLine((lx, ly - 1350), hu, t_in=W(2, "chained") - 0.1, dur=0.5, sag=0.05, width=18, persist=True))
    film.add(Stamp("TOP SECRET", lx, ly + 200, size=300, rot=-7, t_in=W(2, "chained") + 0.1))
    cam(L(2) + 0.5, hu[0] + 300, hu[1] - 400, 0.62, 0.0)
    cam(W(2, "letters") + 0.2, lx, ly - 300, 0.85, 0.6)
    cam(E(2) + 0.1, lx + 50, ly, 0.9, 0.8)
    foc(L(2) + 0.4, hu[0], hu[1], 3000, 0.45)
    foc(W(2, "letters"), lx, ly, 2300, 0.55)

    # 3 Greece? Sardinia?
    film.add(XMarker(*at, "GREECE?", t_in=W(3, "Greece") - 0.05, side="right", **LBL))
    film.add(XMarker(*ca, "SARDINIA?", t_in=W(3, "Sardinia") - 0.05, side="right", **LBL))
    mid = ((hu[0] + at[0]) / 2, (hu[1] + at[1]) / 2)
    sg = ((ca[0] + at[0]) / 2, (ca[1] + at[1]) / 2)
    cam(L(3) + 0.5, sg[0], sg[1], 0.42, 0.0)
    cam(E(3), sg[0] + 200, sg[1] - 100, 0.4, 0.2)
    foc(L(3) + 0.4, (ca[0] + at[0]) / 2, (ca[1] + at[1]) / 2, 6000, 0.25)

    # 4 Berlin read every word
    film.add(XMarker(*be, "BERLIN", t_in=W(4, "German") - 0.1, side="right", **LBL))
    film.add(Route(hu, be, t_in=W(4, "German"), dur=1.1, bend=-0.2, width=46))
    film.add(Stamp("BELIEVED", be[0], be[1] + 1200, size=320, rot=6, t_in=W(4, "believed") - 0.05))
    cam(L(4) + 0.4, (hu[0] + be[0]) / 2, (hu[1] + be[1]) / 2, 0.3, 0.0)
    cam(W(4, "believed") + 0.2, be[0], be[1] + 700, 0.55, 0.4)
    foc(L(4) + 0.3, (hu[0] + be[0]) / 2, (hu[1] + be[1]) / 2, 9000, 0.2)
    foc(W(4, "believed"), be[0], be[1] + 900, 2600, 0.5)

    # 5 a fake life: three cards in a column
    cue("riser", L(5) - 1.0, 0.45, dur=0.9)
    film.add(Card(CX, C1, 2900, 1400, W(5, "name") - 0.1, title="A NAME", lines=["Major William Martin"], accent=RED, title_size=250, body_size=130))
    film.add(Card(CX, C2, 2900, 1400, W(5, "love") - 0.1, title="LOVE LETTERS", lines=["from a fiancée"], accent=RED, title_size=250, body_size=130))
    film.add(Card(CX, C3, 2900, 1400, W(5, "theatre") - 0.1, title="TICKET STUBS", lines=["a London theatre"], accent=RED, title_size=250, body_size=130))
    cam(L(5) + 0.4, CX, C1 - 600, 0.75, 0.0)
    cam(W(5, "name") + 0.3, CX, C1 + 300, 0.85, -0.4)
    cam(W(5, "love") + 0.3, CX, C2 + 300, 0.85, 0.3)
    cam(W(5, "theatre") + 0.3, CX, C3 + 300, 0.85, -0.3)
    cam(E(5) + 0.1, CX, C2 + 300, 0.5, 0.0)
    foc(L(5) + 0.3, CX, C2, 4500, 0.4)

    # 6 Sicily – it worked
    film.add(XMarker(*sy, "SICILY", t_in=W(6, "Sicily") - 0.1, side="left", **LBL))
    film.add(PenMark("ellipse", sy[0] - 300, sy[1] - 150, 2300, 1300, t_in=W(6, "Sicily") + 0.05, dur=0.45, width=34, seed=4, rot=-3, rgb=(236, 230, 220)))
    film.add(Stamp("IT WORKED", sy[0], sy[1] + 1250, size=420, rot=-6, t_in=W(6, "Sicily") + 0.4))
    cam(L(6) + 0.7, sy[0] - 1200, sy[1] - 200, 0.42, 0.0)
    cam(W(6, "Sicily") + 0.25, sy[0], sy[1] + 650, 0.72, 0.5)
    cam(L(7) + 0.1, sy[0] + 80, sy[1] + 750, 0.75, 0.6)
    foc(W(6, "Sicily"), sy[0], sy[1] + 600, 2800, 0.5)

    # 7 title, pull back
    film.add(BigText("OPERATION MINCEMEAT", CX, TY, 520, W(7, "Operation") - 0.1, rgb=(244, 240, 232), hit=None))
    film.add(BigText("1943", CX, TY + 900, 300, W(7, "Mincemeat"), bar=HILITE, bar_h=0.92, rgb=(30, 26, 22), shadow=False))
    cam(L(7) + 0.9, CX, TY + 200, 0.85, 0.0)
    cam(film.duration, CX, TY + 350, 0.9, 0.3)
    foc(L(7) + 0.2, CX, TY + 300, 3500, 0.4)

    film.fade_in, film.fade_out = 0.0, 0.6
    return film
