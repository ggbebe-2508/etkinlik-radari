"""Alegreya Sans'ın hizalı (lining) rakamlarını varsayılan yapar ve yeni adla kaydeder."""
import os
from fontTools.ttLib import TTFont
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts")
for k in ("400Regular", "500Medium", "700Bold"):
    f = TTFont(f"{D}/AlegreyaSans_{k}.ttf")
    g = f["GSUB"].table
    esle = {}
    for tag in ("lnum", "pnum"):
        for fr in g.FeatureList.FeatureRecord:
            if fr.FeatureTag == tag:
                for li in fr.Feature.LookupListIndex:
                    for st in g.LookupList.Lookup[li].SubTable:
                        st = getattr(st, "ExtSubTable", st)
                        if hasattr(st, "mapping"):
                            esle.setdefault(tag, {}).update(st.mapping)
    for t in f["cmap"].tables:
        for kod, ad in list(t.cmap.items()):
            if kod in range(48, 58) or kod == 0x20BA:
                t.cmap[kod] = esle.get("lnum", {}).get(ad, ad)
    for n in f["name"].names:
        if n.nameID in (1, 3, 4, 6, 16):
            f["name"].setName(f"RadarSans{'-' if n.nameID == 6 else ' '}{k[3:]}", n.nameID, n.platformID, n.platEncID, n.langID)
    f.save(f"{D}/RadarSans_{k}.ttf")
    print(k, len(esle.get("lnum", {})), esle.get("lnum", {}).get(f.getBestCmap().get(0x20BA)))
