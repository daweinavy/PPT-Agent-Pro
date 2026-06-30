"""纯标准库 PPTX 生成器 — 零依赖，直接用 XML + ZIP 写 PPTX."""

import zipfile
import os
import io
from xml.etree.ElementTree import Element, SubElement, tostring


# ─── XML 命名空间 ───
NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS_R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"

def _qname(tag):
    return f"{{{NS_P}}}{tag}"
def _aqname(tag):
    return f"{{{NS_A}}}{tag}"

# ─── 辅助 ───
def _decl():
    return '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'

def _pretty(elem):
    # 简单缩进
    raw = tostring(elem, encoding="unicode")
    return raw


class RawPPTXBuilder:
    """纯 Python 标准库创建 PPTX 文件."""

    def __init__(self):
        self._slides_xml = []       # 每页的 <p:sld> XML 字符串
        self._slide_count = 0
        self._slide_rels = []       # 每页的关系 (留空即可)
        self._title = "PPT-Agent-Pro"

    def add_slide(self, title_text: str, body_lines: list = None,
                  slide_layout: str = "blank") -> int:
        """添加一页幻灯片。返回页码 (1-based)。"""
        self._slide_count += 1
        idx = self._slide_count

        sld = Element(_qname("sld"))
        cSld = SubElement(sld, _qname("cSld"))
        spTree = SubElement(cSld, _qname("spTree"))

        # 标题文本框
        if title_text:
            sp = SubElement(spTree, _qname("sp"))
            nvSpPr = SubElement(sp, _qname("nvSpPr"))
            cNvPr = SubElement(nvSpPr, _qname("cNvPr"))
            cNvPr.set("id", str(idx * 2))
            cNvPr.set("name", f"Title {idx}")
            cNvSpPr = SubElement(nvSpPr, _qname("cNvSpPr"))
            SubElement(cNvSpPr, _qname("spLocks"), noGrp="1")
            nvPr = SubElement(nvSpPr, _qname("nvPr"))

            spPr = SubElement(sp, _qname("spPr"))
            xfrm = SubElement(spPr, _aqname("xfrm"))
            off = SubElement(xfrm, _aqname("off"), x="685800", y="274320")  # ~1 inch
            ext = SubElement(xfrm, _aqname("ext"), cx="8229600", cy="731520")  # ~8.5 x 1 inch
            prstGeom = SubElement(spPr, _aqname("prstGeom"), prst="rect")
            SubElement(prstGeom, _aqname("avLst"))

            txBody = SubElement(sp, _qname("txBody"))
            bodyPr = SubElement(txBody, _aqname("bodyPr"))
            lstStyle = SubElement(txBody, _aqname("lstStyle"))
            p = SubElement(txBody, _aqname("p"))
            r = SubElement(p, _aqname("r"))
            rPr = SubElement(r, _aqname("rPr"), sz="3200", b="1", dirty="0")
            SubElement(rPr, _aqname("latin"), typeface="Arial")
            SubElement(rPr, _aqname("ea"), typeface="Microsoft YaHei")
            SubElement(r, _aqname("t")).text = title_text
            endParaRPr = SubElement(p, _aqname("endParaRPr"), lang="zh-CN", dirty="0")

        # 正文文本框
        if body_lines:
            y_start = 1600000  # ~2.2 inch
            sp = SubElement(spTree, _qname("sp"))
            nvSpPr = SubElement(sp, _qname("nvSpPr"))
            cNvPr = SubElement(nvSpPr, _qname("cNvPr"))
            cNvPr.set("id", str(idx * 2 + 1))
            cNvPr.set("name", f"Body {idx}")
            cNvSpPr = SubElement(nvSpPr, _qname("cNvSpPr"))
            SubElement(cNvSpPr, _qname("spLocks"), noGrp="1")
            nvPr = SubElement(nvSpPr, _qname("nvPr"))

            spPr = SubElement(sp, _qname("spPr"))
            xfrm = SubElement(spPr, _aqname("xfrm"))
            off = SubElement(xfrm, _aqname("off"), x="914400", y=str(y_start))
            ext = SubElement(xfrm, _aqname("ext"), cx="7924800", cy="4800000")
            prstGeom = SubElement(spPr, _aqname("prstGeom"), prst="rect")
            SubElement(prstGeom, _aqname("avLst"))

            txBody = SubElement(sp, _qname("txBody"))
            bodyPr = SubElement(txBody, _aqname("bodyPr"))
            lstStyle = SubElement(txBody, _aqname("lstStyle"))

            for i, line in enumerate(body_lines):
                p = SubElement(txBody, _aqname("p"))
                if i > 0:
                    pPr = SubElement(p, _aqname("pPr"), marL="0", indent="0")
                    SubElement(pPr, _aqname("buNone"))
                r = SubElement(p, _aqname("r"))
                rPr = SubElement(r, _aqname("rPr"), sz="1800", dirty="0")
                SubElement(rPr, _aqname("latin"), typeface="Arial")
                SubElement(rPr, _aqname("ea"), typeface="Microsoft YaHei")
                SubElement(r, _aqname("t")).text = line
            endParaRPr = SubElement(txBody, _aqname("endParaRPr"), lang="zh-CN", dirty="0")

        self._slides_xml.append(_decl() + tostring(sld, encoding="unicode"))
        self._slide_rels.append("")  # 无额外关系
        return idx

    def save(self, filepath: str):
        """写入 PPTX 文件."""
        os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)

        slide_count = self._slide_count

        with zipfile.ZipFile(filepath, "w", zipfile.ZIP_DEFLATED) as zf:

            # [Content_Types].xml
            ct = Element("{http://schemas.openxmlformats.org/package/2006/content-types}Types")
            SubElement(ct, "Default", Extension="rels",
                       ContentType="application/vnd.openxmlformats-package.relationships+xml")
            SubElement(ct, "Default", Extension="xml",
                       ContentType="application/xml")
            SubElement(ct, "Override", PartName="/ppt/presentation.xml",
                       ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml")
            for i in range(1, slide_count + 1):
                SubElement(ct, "Override", PartName=f"/ppt/slides/slide{i}.xml",
                           ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml")
            SubElement(ct, "Override", PartName="/ppt/slideMasters/slideMaster1.xml",
                       ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml")
            SubElement(ct, "Override", PartName="/ppt/slideLayouts/slideLayout1.xml",
                       ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml")
            SubElement(ct, "Override", PartName="/ppt/theme/theme1.xml",
                       ContentType="application/vnd.openxmlformats-officedocument.theme+xml")
            zf.writestr("[Content_Types].xml", _decl() + tostring(ct, encoding="unicode"))

            # _rels/.rels
            rels = Element("{http://schemas.openxmlformats.org/package/2006/relationships}Relationships")
            SubElement(rels, "Relationship", Id="rId1",
                       Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument",
                       Target="ppt/presentation.xml")
            zf.writestr("_rels/.rels", _decl() + tostring(rels, encoding="unicode"))

            # ppt/_rels/presentation.xml.rels
            prels = Element("{http://schemas.openxmlformats.org/package/2006/relationships}Relationships")
            SubElement(prels, "Relationship", Id="rId1",
                       Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster",
                       Target="slideMasters/slideMaster1.xml")
            SubElement(prels, "Relationship", Id="rId2",
                       Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme",
                       Target="theme/theme1.xml")
            for i in range(1, slide_count + 1):
                SubElement(prels, "Relationship", Id=f"rId{2 + i}",
                           Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide",
                           Target=f"slides/slide{i}.xml")
            zf.writestr("ppt/_rels/presentation.xml.rels", _decl() + tostring(prels, encoding="unicode"))

            # ppt/presentation.xml
            pres = Element(_qname("presentation"))
            pres.set("xmlns:a", NS_A)
            pres.set("xmlns:r", NS_R)
            sldIdLst = SubElement(pres, _qname("sldIdLst"))
            for i in range(1, slide_count + 1):
                SubElement(sldIdLst, _qname("sldId"), id=str(255 + i), **{f"{{{NS_R}}}id": f"rId{2 + i}"})
            sldSz = SubElement(pres, _qname("sldSz"), cx="9144000", cy="6858000")
            noteSz = SubElement(pres, _qname("notesSz"), cx="6858000", cy="9144000")
            zf.writestr("ppt/presentation.xml", _decl() + tostring(pres, encoding="unicode"))

            # ppt/slideMasters/slideMaster1.xml
            sm = Element(_qname("sldMaster"))
            sm.set("xmlns:a", NS_A)
            sm.set("xmlns:r", NS_R)
            cSld = SubElement(sm, _qname("cSld"))
            SubElement(cSld, _qname("bg"))
            spTree = SubElement(cSld, _qname("spTree"))
            # minimal spTree
            sp = SubElement(spTree, _qname("sp"))
            nvSpPr = SubElement(sp, _qname("nvSpPr"))
            cnvp = SubElement(nvSpPr, _qname("cNvPr"), id="1", name="")
            SubElement(nvSpPr, _qname("cNvSpPr"))
            SubElement(nvSpPr, _qname("nvPr"))
            SubElement(sp, _qname("spPr"))
            SubElement(sp, _qname("style"))
            SubElement(sp, _qname("txBody"))
            # layout id list
            sldLayoutIdLst = SubElement(sm, _qname("sldLayoutIdLst"))
            SubElement(sldLayoutIdLst, _qname("sldLayoutId"), id="2147483649", **{f"{{{NS_R}}}id": "rId1"})
            zf.writestr("ppt/slideMasters/slideMaster1.xml", _decl() + tostring(sm, encoding="unicode"))

            # ppt/slideMasters/_rels/slideMaster1.xml.rels
            smrels = Element("{http://schemas.openxmlformats.org/package/2006/relationships}Relationships")
            SubElement(smrels, "Relationship", Id="rId1",
                       Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout",
                       Target="../slideLayouts/slideLayout1.xml")
            SubElement(smrels, "Relationship", Id="rId2",
                       Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme",
                       Target="../theme/theme1.xml")
            zf.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels",
                        _decl() + tostring(smrels, encoding="unicode"))

            # ppt/slideLayouts/slideLayout1.xml
            sl = Element(_qname("sldLayout"))
            sl.set("xmlns:a", NS_A)
            sl.set("xmlns:r", NS_R)
            sl.set("type", "blank")
            cSld2 = SubElement(sl, _qname("cSld"))
            SubElement(cSld2, _qname("spTree"))
            zf.writestr("ppt/slideLayouts/slideLayout1.xml", _decl() + tostring(sl, encoding="unicode"))

            # ppt/slideLayouts/_rels/slideLayout1.xml.rels
            slrels = Element("{http://schemas.openxmlformats.org/package/2006/relationships}Relationships")
            SubElement(slrels, "Relationship", Id="rId1",
                       Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster",
                       Target="../slideMasters/slideMaster1.xml")
            zf.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels",
                        _decl() + tostring(slrels, encoding="unicode"))

            # ppt/theme/theme1.xml (minimal)
            theme = Element(_aqname("theme"))
            theme.set("xmlns:a", NS_A)
            theme.set("name", "Default")
            themeElements = SubElement(theme, _aqname("themeElements"))
            clrScheme = SubElement(themeElements, _aqname("clrScheme"), name="Default")
            for cname in ["dk1", "lt1", "dk2", "lt2", "accent1", "accent2", "accent3", "accent4", "accent5", "accent6", "hlink", "folHlink"]:
                elem = SubElement(clrScheme, _aqname(cname))
                if cname.startswith("dk"):
                    SubElement(elem, _aqname("srgbClr"), val="000000")
                elif cname.startswith("lt"):
                    SubElement(elem, _aqname("srgbClr"), val="FFFFFF")
                elif cname == "hlink":
                    SubElement(elem, _aqname("srgbClr"), val="0000FF")
                elif cname == "folHlink":
                    SubElement(elem, _aqname("srgbClr"), val="800080")
                else:
                    SubElement(elem, _aqname("srgbClr"), val="1E5BCA")
            fontScheme = SubElement(themeElements, _aqname("fontScheme"), name="Default")
            majorFont = SubElement(fontScheme, _aqname("majorFont"))
            SubElement(majorFont, _aqname("latin"), typeface="Arial")
            SubElement(majorFont, _aqname("ea"), typeface="Microsoft YaHei")
            minorFont = SubElement(fontScheme, _aqname("minorFont"))
            SubElement(minorFont, _aqname("latin"), typeface="Arial")
            SubElement(minorFont, _aqname("ea"), typeface="Microsoft YaHei")
            fmtScheme = SubElement(themeElements, _aqname("fmtScheme"), name="Default")
            SubElement(fmtScheme, _aqname("fillStyleLst"))
            SubElement(fmtScheme, _aqname("lnStyleLst"))
            SubElement(fmtScheme, _aqname("effectStyleLst"))
            SubElement(fmtScheme, _aqname("bgFillStyleLst"))
            zf.writestr("ppt/theme/theme1.xml", _decl() + tostring(theme, encoding="unicode"))

            # 各页 slide XML
            for i, sld_xml in enumerate(self._slides_xml):
                zf.writestr(f"ppt/slides/slide{i + 1}.xml", sld_xml)

            # 各页 _rels (empty)
            for i in range(1, slide_count + 1):
                empty_rels = _decl() + tostring(
                    Element("{http://schemas.openxmlformats.org/package/2006/relationships}Relationships"),
                    encoding="unicode")
                zf.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", empty_rels)

            # docProps
            app = Element("Properties", xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties")
            SubElement(app, "Application").text = "PPT-Agent-Pro"
            SubElement(app, "Slides").text = str(slide_count)
            zf.writestr("docProps/app.xml", _decl() + tostring(app, encoding="unicode"))

            core = Element("{http://schemas.openxmlformats.org/package/2006/metadata/core-properties}coreProperties")
            core.set("xmlns:dc", "http://purl.org/dc/elements/1.1/")
            SubElement(core, "{http://purl.org/dc/elements/1.1/}title").text = self._title
            zf.writestr("docProps/core.xml", _decl() + tostring(core, encoding="unicode"))

        return filepath
