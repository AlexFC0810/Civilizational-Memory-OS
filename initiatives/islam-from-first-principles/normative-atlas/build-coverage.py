#!/usr/bin/env python3
"""Generate a reproducible verse-address coverage index. No Arabic verse text is redistributed.
Source: Tanzil Quran Text (Uthmani v1.1), copyright (C) 2007–2026 Tanzil Project.
CC BY 3.0 and Tanzil verbatim-use terms: https://tanzil.net/docs/text_license
Normalization is internal search only; never write a modified Quran text.
"""
import argparse, csv, hashlib, json, re, unicodedata
from collections import Counter
from pathlib import Path
import xml.etree.ElementTree as ET

EXPECTED = "203f0f1bf3158b1e5be4ab9f8f6870e570aab6d9a626fe6192a70b75d4afe0fd"
META = "8867c1d88191472adec9db694b3cd9f135b1a2ef580574d32cf888dcb22c5c7a"
# Literal substring cues after mark removal, NOT lemmas, roots, or semantic judgments.
CUES = {
    "faith_worship": ["الله","رب","صلو","صيام","زكو","ايمان","اعبد","سجد"],
    "mercy_repentance": ["رحم","غفر","توب","عفو"],
    "justice_wrongdoing": ["عدل","قسط","ظلم","بغي","فحش"],
    "knowledge_speech": ["علم","قول","شهاد","كذب","ظن","تبين","حكم"],
    "care_dependents": ["يتيم","يتم","مسكين","مسكين","فقير","فقراء","والدين","قربى"],
    "wealth_trade": ["مال","امول","بيع","ربو","دين","كيل","ميزان","تجر","انفق","صدق"],
    "family_gender": ["نكح","زوج","نساء","امرأ","امر","طلاق","ولد","ولاد"],
    "conflict_life": ["قتل","قتال","حرب","سلم","عدو","عهد","ميثق"],
    "freedom_bondage": ["رقب","ملك","ايمانكم","اكراه","كاره","تحرير"],
    "food_animals": ["طعم","اكل","انعم","بهيم","داب","طير","صيد","ذبح","خنزير","ميتة"],
    "intoxicants_gambling": ["خمر","ميسر","سكر","ازلم"],
    "law_permissions_limits": ["حرم","حل","حدود","كتب عليكم","جناح","اجتنب"],
}
def norm(s):
    s = unicodedata.normalize("NFKD",s)
    return "".join(c for c in s if unicodedata.category(c)[0]!="M" and c!="ـ").translate(str.maketrans({"ٱ":"ا","أ":"ا","إ":"ا","آ":"ا","ى":"ي","ؤ":"و","ئ":"ي"}))
def read_checked(path, expected):
    b=Path(path).read_bytes()
    if hashlib.sha256(b).hexdigest()!=expected: raise ValueError(f"Unpinned source: {path}")
    return ET.fromstring(b)
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--xml",required=True); parser.add_argument("--metadata",required=True)
    parser.add_argument("--records",default=str(Path(__file__).with_name("draft-verse-records.tsv")))
    parser.add_argument("--output",required=True)
    a=parser.parse_args()
    root=read_checked(a.xml,EXPECTED); meta=read_checked(a.metadata,META)
    counts=[int(s.attrib["ayas"]) for s in meta.find("suras")]
    assert len(counts)==114 and sum(counts)==6236
    corpus={}
    for i,s in enumerate(root.findall("sura"),1):
        assert int(s.attrib["index"])==i
        aa=s.findall("aya")
        assert len(aa)==counts[i-1]
        for j,v in enumerate(aa,1):
            assert int(v.attrib["index"])==j
            corpus[f"{i}:{j}"]=v.attrib["text"]
    assert len(corpus)==6236
    with open(a.records,encoding="utf-8",newline="") as f:
        records=list(csv.DictReader(f,delimiter="\t"))
    ids=[r["verse_id"] for r in records]
    assert len(ids)==len(set(ids)) and set(ids)<=set(corpus)
    assert all(r["roles"] and r["domains"] and r["working_gloss"] for r in records)
    pilots={f"17:{i}" for i in range(23,40)}
    translation={f"1:{i}" for i in range(1,8)}
    assert not (set(ids)&(pilots|translation))
    legend=list(CUES)
    masks={}
    c=Counter(); status=Counter()
    normalized={k:set(map(norm,v)) for k,v in CUES.items()}
    for aid,t in corpus.items():
        n=norm(t); hits=[k for k,values in normalized.items() if any(v in n for v in values)]
        mask=sum(1<<legend.index(k) for k in hits)
        c.update(hits)
        st="D" if aid in ids else "P" if aid in pilots else "T" if aid in translation else "U"
        status[st]+=1
        masks[aid]=f"{st}{mask:03x}"
    index={
       "source_sha256":EXPECTED,"metadata_sha256":META,
       "source":"Tanzil Quran Text, Uthmani v1.1; https://tanzil.net/; copyright (C) 2007–2026 Tanzil Project; CC BY 3.0; https://tanzil.net/docs/text_license",
       "status":{"D":"new draft verse synopsis","P":"previous normative pilot draft","T":"existing translation draft only; normative review pending","U":"unreviewed"},
       "encoding":"surahs are 1-indexed by array position, verse entries likewise; first char is status, next 3 hexadecimal digits lexical-cue bit mask (bit i corresponds to cue_names[i]); no cue is NOT evidence of absence",
       "cue_names":legend,"counts":counts,
       "summary":{"verse_addresses":len(corpus),"status":dict(status),"any_cue":sum(int(v[1:],16)>0 for v in masks.values()),"cue_hits":dict(c)},
       "surahs":[[masks[f"{i}:{j}"] for j in range(1,n+1)] for i,n in enumerate(counts,1)]
    }
    assert sum(map(len,index["surahs"]))==6236
    Path(a.output).write_text(json.dumps(index,ensure_ascii=False,separators=(",",":"))+"\n",encoding="utf-8")
    print(json.dumps(index["summary"],indent=2))
if __name__=="__main__": main()
