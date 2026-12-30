# Quranic moral and normative atlas — v0.9
2026-12-30 | Research workbench, not a new canon, fatwa, completed translation or approved publication. Owners [#107](https://github.com/AlexFC0810/Civilizational-Memory-OS/issues/107) (atlas) and [#109](https://github.com/AlexFC0810/Civilizational-Memory-OS/issues/109) (Arabic source/translation).
Parent: [research charter](../RESEARCH_CHARTER.md), [method/pilot](../RESEARCH_METHOD_AND_NORMATIVE_INVENTORY_PILOT.md), [book blueprint](../CIVILIZATIONAL_OPERATING_SYSTEM_BOOK_BLUEPRINT.md). This is the shared verse-address layer for all existing research; existing claim IDs and source ledgers remain authoritative.

## Source lock — actual retrieval receipt
- Official [Tanzil download](https://tanzil.net/download/), Uthmani v1.1, XML, optional marks, sajdah, rub, tatweel and sequential tanween unchecked. Downloaded via the offered form and accepted [verbatim-use terms](https://tanzil.net/docs/text_license).
- [Exact official request](https://tanzil.net/pub/download/index.php?quranType=uthmani&outType=xml&agree=true) returned HTTP 200, 1,516,178 bytes, SHA-256 `203f0f1bf3158b1e5be4ab9f8f6870e570aab6d9a626fe6192a70b75d4afe0fd`.
- Independently retrieved previously pinned mirror blob `779fdb756c3db23faa637baabe680d87bd61b0c1` from pakoramaster/quran-reader, as recorded in source-lock PR #120. Byte-by-byte comparison via cmp succeeded; parsed verse text also matched at every address. Official full-marks XML variant was separately retrieved (1,541,387 bytes, SHA-256 `8c5aeae20363a98f6963720d29fce040ca8b56a8e75f8b564c257fce7f6d0417`); 4,213 of 6,236 verse strings differed from selected option set, demonstrating why export options matter.
- Independently downloaded [official metadata XML](https://tanzil.net/res/text/metadata/quran-data.xml), 77,234 bytes, SHA-256 `8867c1d88191472adec9db694b3cd9f135b1a2ef580574d32cf888dcb22c5c7a`. Validated contiguous index 1–114 and each surah's verse count and contiguous individual verse IDs. 6,236 numbered verses. Non-numbered basmalas, orthographic variants and alternate qira'at/numbering are not counted as extra verses or resolved by the hash.
- Attribution: **Tanzil Quran Text (Uthmani, Version 1.1), Copyright (C) 2007–2026 Tanzil Project. CC BY 3.0; additional Tanzil terms require verbatim redistribution, attribution, link to https://tanzil.net/ and copyright notice.** Raw XML is not redistributed in this repository. Derived index contains verse IDs, status and internal lexical-cue flags only; glosses are original working English synopses, not a translation edition. Do not publish altered Arabic normalized strings.
- This establishes the exact official digital edition, not independent historical manuscript preservation or evaluation of every recitation. Source upgrade must be versioned, diffed and approved rather than silently replacing the pin.

## v0.9 · What do the words from k-f-r mean in context?

[Read the study](KUFR_IN_CONTEXT.md) · [All 525 word locations](kfr-concordance.tsv) · [Compare every kufr noun](kufr-translations.tsv) · [Audit](audit-kfr.py)

The 14 form categories span 465 verses in 77 surahs. Each location has a provisional contextual reading. The comparison aligns all 37 occurrences of the abstract noun in 34 verses across Sahih International, Pickthall and Yusuf Ali as displayed in the Quranic Arabic Corpus. It tests how the object, speaker and contrasting expression change the interpretation. Run `python audit-kfr.py --xml /path/to/pinned.xml` for the location, morphology-map, alignment and comparison-root checks. Distinguish exact counts from interpretive judgments. This lexical layer does not increment the normative or atomic coverage figures below.

## v0.8 · What constitutes rejecting revelation?

[Read the study](RECEPTION_AND_REJECTION.md) · [Every j-ḥ-d occurrence](jahd-concordance.tsv) · [Clause table](atomic-segments-reception.tsv) · [Audit](audit-reception.py)

The exact verb form for “they recognized” at 2:89 and 5:83 accompanies opposite responses. Compare hearing and reasoning in 67:8–11, denial despite inward certainty in 27:14, obstruction in 41:26, and selective belief in 4:150–152. The chapter tests the implications for Jews and Christians today against the promise of 2:62 and 5:69, the warnings in 5:72–74 and 98:6, and competing interpretations. It separates claims about doctrine, personal responsibility, final judgment and conduct toward neighbors.

Added 107 draft verse summaries (U → D, unchanged masks), including completion of the surah 98 draft. The 54 newly segmented verses include all eight verses of surah 98. Reuse the existing analysis of 5:69 in the preceding batch. Run `python audit-reception.py --xml /path/to/pinned.xml` to reproduce the 12 denial locations, six exact searches, one normalized search and the new batch checks. The assessment of motives and theological scope remains interpretive.

## v0.7 · What does dīn mean, and what binds the different communities?

[Read the study of 42:13 and 5:48](DIN_AND_COVENANTS.md) · [Token concordance](din-concordance.tsv) · [Clause analysis](atomic-segments-din.tsv) · [Reproduction script](audit-din.py)

All 92 occurrences of the noun dīn in 82 verses have first-pass context readings, including 1:4 in the separate translation pilot. The 175 linked word records distinguish related forms and selected covenant and path terms. Compare the prophetic covenant in 33:7, the combination of confirmation and changed permissions in 3:50, and the treaty exception in 8:72. The chapter tests both succession and continuing diversity readings. Counts and repeated wording can be checked separately from interpretation.

Added 148 verse synopses (all U → D, unchanged lexical masks) and 190 segments across 40 additional addresses. The fourth batch is disjoint from all three earlier batches. Reproduce the lexical checks and this batch from the atlas directory with `python audit-din.py --xml /path/to/pinned.xml`. The aggregate table below includes v0.8.

## v0.5–v0.6 · Who measures the measurer, and who may draw a boundary?

[Read the findings and correction log](READING_THE_MEASURE.md) · [historical source audit](../../../research-ledger/ISLAMIC_CIVILIZATION_OS_SOURCE_HARDENING.md#measure-2026-12-30) · [pilot notes](SEGMENT_PILOT_AND_AUTHORITY_BOUNDARIES.md)

Added 51 draft synopses in contiguous passages across 5:97–100, 7:29–34, 11:84–95, 26:176–191 and 55:1–13. Updated two readings. Rebuilt v0.3 byte for byte before editing with matching SHA-256 pins from the [Tanzil mirror blob](https://github.com/pakoramaster/quran-reader) identified above and [metadata mirror](https://github.com/myquranapp/quran-data/blob/master/quran-data.xml). All 51 changes in the index are U → D. No mask changes. The v0.4 depth pass is preserved below. The existing literal screen misses 26/36 verses of surah 83, including 83:1–3 and the exhortation at 83:26. This is a test of the current cue list, not an estimate of semantic recall.

| Non-overlapping draft batches | Verses | Editorial segments | Word positions |
|---|---:|---:|---:|
| [83 and 5:87–96](atomic-segments-83-and-5-87-96.tsv) | 46 | 84 | 408 |
| [5:1–5, 7:31–33 and 11:84–88](atomic-segments-5-7-11.tsv) | 13 | 112 | 386 |
| [2:168–173, 6:118–121/136–150, 16:114–119](atomic-segments-2-6-16-food-authority.tsv) | 31 | 123 | 655 |
| [Dīn, prophetic continuity and covenants](atomic-segments-din.tsv) | 40 | 190 | 915 |
| [Hearing, rejection and responsibility](atomic-segments-reception.tsv) | 54 | 208 | 936 |
| Total within the 626 draft addresses | 184 | 717 | 3,300 |

The extension separates conditions and list members more finely. Do not compare row counts as a measure of moral importance. All positions reconcile to the pinned XML. v0.6 adds the 31-verse food, permission, reported-restriction and authority batch; local hash recheck matched both XML pins; validator passed and all three batches are mutually disjoint and already covered by verse-level drafts. See [Halal and haram architecture](../HALAL_HARAM_ARCHITECTURE.md) for classical commentary comparison, synthesis, and empirical consequence cases. No new verse synopsis or coverage-index changes. Reproduce from this directory with the original XML export.

```sh
python validate-segments.py atomic-segments-83-and-5-87-96.tsv --expect 83:1-36 --expect 5:87-96 --xml /path/to/pinned.xml
python validate-segments.py atomic-segments-5-7-11.tsv --expect 5:1-5 --expect 7:31-33 --expect 11:84-88 --xml /path/to/pinned.xml
python validate-segments.py atomic-segments-2-6-16-food-authority.tsv --expect 2:168-173 --expect 6:118-121 --expect 6:136-150 --expect 16:114-119 --xml /path/to/pinned.xml
```

## Actual coverage
| Measure | Current |
|---|---:|
| Numbered verse address inventory | 6,236 / 6,236 |
| New draft verse-level working synopses | 609 |
| Prior 17:23–39 normative pilot | 17 |
| Total normative verse-level draft coverage | 626 / 6,236 (10.04%) |
| Al-Fatiha translation pilot only (separate) | 7 |
| Addresses not yet given either draft | 5,603 |
| Lexical discovery cues found (nonexclusive) | 3,921 |
| Fully drafted surahs (verse synopsis level) | 13 |
| Verse addresses with first-pass atomic segmentation (subset of the 626) | 184 / 6,236 (2.95%) |
| Draft atomic units | 717 |
| Arabic word positions structurally accounted for | 3,300 |
| Independently adjudicated normative segments | 0 in this atlas release |

[Draft verse records](draft-verse-records.tsv) contain one verse-address synopsis per new row, multiple role/domain tags, and explicit uncertainty where obvious. They are **not** exhaustive multi-segment extraction, legal rulings, or peer-reviewed exegesis. See the five segment batches above for clause-level work. [Coverage index](coverage-index.json) stores all addresses compactly as 114 arrays with per-verse status and bit mask. [Build/validate script](build-coverage.py) verifies exact source hashes, metadata counts, addresses, uniqueness, and generates the index. Run:
```sh
python build-coverage.py --xml /path/to/pinned.xml --metadata /path/to/pinned-metadata.xml --output coverage-index.json
```
The lexical cues are crude normalized literal substring discovery, not root counts, morphology or classifications. A hit can be irrelevant; no hit can be normatively rich. No percentage of relevant verses or divine priorities can be inferred. Every address remains in the sequential reading queue. **Empirical check:** 141 of the 626 draft-covered addresses have no lexical cue; these cues cannot substitute for sequential reading. Complete draft-synopsis surahs: 49, 83, 90, 93, 94, 95, 96, 98, 102, 103, 104, 107, 112. v0.3 adds 145 new rows, including nine complete surahs and dietary/permission passages. [Segment pilot and authority boundaries](SEGMENT_PILOT_AND_AUTHORITY_BOUNDARIES.md) illustrates why verse-level summaries are insufficient.

### v0.4 atomic-depth checkpoint (historical)
[Atomic segment records: Surah 83 and 5:87–96](atomic-segments-83-and-5-87-96.tsv) record 84 provisional units across 46 existing verse synopses. Each has a 1-based inclusive Quranic Arabic Corpus word-span locator, a Quran.com verse reference, scope, function, working gloss, interpretive concern, crosslinks and unadjudicated status. Both Arabic display resources agreed on all 408 word positions; that is locator corroboration, not independent historical witnesses or exegetical agreement. The pinned Tanzil XML was unavailable in that pass and was recovered for v0.5, so these are display-word locators, not verified byte offsets into that pinned file.

[Validation script](validate-segments.py) verified all 46 verse addresses, 84 unique units and a nonoverlapping, gap-free partition of 408 source word positions; five intentionally corrupted variants were correctly rejected. This does not prove exhaustive capture of overlapping semantic functions. Use the v0.5 commands above with both expected ranges. The [segment pilot](SEGMENT_PILOT_AND_AUTHORITY_BOUNDARIES.md) contains the source comparison, six crosslinked synthesis candidates, exact locator approach, and remaining interpretation questions. That pass added no new verse synopses and left the coverage index unchanged. No candidate was promoted to public-ready status.

## Discovery taxonomy — expand, do not force into mutually exclusive bins
1. Divine unity, attributes, purpose, worship, prayer, gratitude, repentance, afterlife, taqwa.
2. Human worth, identity, race/tribe, humility, kindness, dignity, privacy and speech.
3. Life, bodily integrity, consent, protection of children, parents, disability and dependency.
4. Marriage, family, sexual ethics, inheritance, women's property, divorce, maintenance.
5. Wealth, stewardship, trade, debt, riba, charity, zakat, public revenues, anti-exploitation.
6. Knowledge, truthful testimony, inquiry, rumor, uncertainty, reason, correction.
7. Justice, authority, adjudication, consultation, contracts, retaliation, forgiveness, proportionality.
8. Conscience, religious diversity, noncoercion, plural communities and their boundaries.
9. Conflict, peace, treaties, protection, reconciliation and lawful limits; interpret in full context.
10. Food, animals, creation, agriculture, waste, balance, environmental stewardship.
11. Intoxicants, gambling, temptation, harmful conduct, other explicitly forbidden and permitted acts.
12. Historical/narrative examples, wisdom stories, parables, spiritual ideals, warnings, permissions and exceptions.

Norm-segment schema for future reviewed layer: verse:ordinal; source hash; surah/adjacent context; Arabic span offset or exact cited wording; original working gloss; speaker/addressee; type (command, prohibition, permission, entitlement, exception, condition, rationale, praise, warning, description, narrative, theology, parable); topic(s); textual scope; explicit versus inferred purpose; alternate reading; tafsir/grammar sources/edition; normative strength and disputes; crosslinks; affected parties; approval state; reviewer/date. One verse may have multiple divergent roles. The outline is an editorial device, not a claim that God provided this taxonomy. No flattening of narrative into statute or of moral obligations into coercive government law.

## Emergent syntheses (candidate chapter ideas, not new doctrines)
| Insight | Textual conjunction | Research test |
|---|---|---|
| Justice is tested when it costs us | [4:135](https://quran.com/4/135) against self/kin, rich/poor; [5:8](https://quran.com/5/8) against hatred; [6:152](https://quran.com/6/152) fair testimony even toward kin. | Compare impartial adjudication, conflicts-of-interest controls, treatment of opponents; examine unequal provisions rather than ignoring them. |
| Compassion without humiliation | [2:262–264](https://quran.com/2/262-264), [2:267–273](https://quran.com/2/267-273), [17:28](https://quran.com/17/28), 4:8. Giving, quality, speech, and hidden need are treated together. | Recipient autonomy, privacy, shame, administrative burden, actual access; measure lived impact rather than dollars only. |
| Conscience and evidence are complementary | [2:279–283](https://quran.com/2/279-283), 4:58, 17:36. Principal protection, debtor relief, documentation, witnesses, trust and divine accountability occur together. | Compare modern credit safeguards and debt distress; distinguish riba and other financing interpretations. Test whether trust and transparent records reduce abuse. |
| A boundary does not cancel kindness | [31:13–15](https://quran.com/31/13-15), [60:8–9](https://quran.com/60/8-9), 5:8, 2:256. Reject a conviction/pressure while maintaining obligations of care and justice. | Read conflicting doctrines and covenant/war texts; comparative freedom of conscience and minority protections. |
| The epistemic cost of misinformation is human harm | [49:6](https://quran.com/49/6), 49:11–12, 17:36. Verification precedes action on a report; avoid suspicion, spying, ridicule and backbiting. | Trace harmful rumors and source independence; design correction and appeal. Applies to claims favoring Islam as well as those against it. |
| Worship and social conduct belong together | [2:177](https://quran.com/2/177), [107](https://quran.com/107), 25:63–77. Prayer is not removed; showmanship, neglect and withholding aid are confronted. | Reuse Purpose-Integrity and Fruit Test; distinguish moral ideals, historic practice, and actual effects of belief salience. |
| The Quran joins compassion with costly action | [90:11–17](https://quran.com/90/11-17), 24:33, 4:92, 2:177. Liberation, feeding, patience, mercy, and faith are connected. | Manumission stock-flow: acquisition, births/status, exit mechanisms, actual outcomes and coercion; not a claim of immediate abolition. |
| Provision, not merely profit | 2:275–280, [59:7](https://quran.com/59/7) states a particular anti-concentration purpose in fay distribution, 4:2–10 protection of estates. | Compare ownership, institutional rules, debt distress and distribution; do not universalize the specific fay rule into one modern tax policy. |
| Mercy includes proportionate responses and possibility of return | [25:68–71](https://quran.com/25/68-71), 5:45 in Torah context, 49:9–10. Severe accountability alongside repentance and restoration. | Distinguish God's judgment from criminal justice; avoid simplistic fear-only or permissiveness-only readings. |
| A coherent ethic across passages is testable | [6:151–153](https://quran.com/6/151-153), 17:22–39, 31:12–19, 16:90–97. Tawhid, parents, life, property, truthful judgment, restraint and humility recur in different presentations. | Search entire corpus for recurrence, contradictions, contextual scope and exceptions before naming an exhaustive moral kernel. |
| **Divine boundary on declaring boundaries** | [5:87](https://quran.com/5/87), [16:116](https://quran.com/16/116), 6:143–150, 2:169. | Distinguish God's prohibition from human legal judgment and prudent regulation; test against full Quran and interpretive traditions. |
| **Justice under role reversal** | [83:1–6](https://quran.com/83/1-6), 4:135, 5:8. | Measure whether identical standards are applied when buyer becomes seller or ally becomes opponent. |
| **Power can erode felt dependence** | [96:6–8](https://quran.com/96/6-8), 102, 104. | Investigate whether wealth, status and power weaken accountability, and whether independent checks counter this; textual warning, not established causal law. |
| **Remembering vulnerability as a basis for care** | [93:6–11](https://quran.com/93/6-11), 90:13–16, 107. | Care for orphan and petitioner, generosity and gratitude; test historical institutions and avoid projecting universal narrative-to-law inferences. |

## Connect to research already owned
| Atlas topic | Existing owning record |
|---|---|
| Tawhid, accountability, belief salience, conscience | [Foundations](../FOUNDATIONS_TAWHID_AND_ACCOUNTABILITY.md), [Accountability Beyond Power](../../../canon/ACCOUNTABILITY_BEYOND_POWER.md), [Purpose-Integrity](../PURPOSE_INTEGRITY_AND_QURANIC_MORAL_ARCHITECTURE.md). |
| Protection of vulnerable people, women, marriage and Aisha | [Aisha dossier](../../../defense-dossiers/001_AISHA_AGE_EVIDENCE_AND_DEFENSE.md), [women/property](../../../source-cards/001_women_property_inheritance.md), [Aisha corrective](../../../canon/AISHA_CORRECTIVE_AND_VULNERABILITY_PRESUMPTION.md). Historical age evidence separate from the normative child-protection case. |
| Slavery / freedom / consent | [Manumission transition ledger](../../../source-ledgers/islam-slavery-manumission-transition-architecture.md), [non-abolition countercase](../../../source-cards/024_the_non_abolition_of_slavery.md). Do not rename historical chattel slavery as merely employment. |
| Food, animals, stewardship | [Animal mercy case](../../../source-ledgers/animal-mercy-translation-and-fruit-audit-v0-1.md), [asymmetric power](../../../canon/MERCY_UNDER_ASYMMETRIC_POWER.md). Distinguish textual permission, narrated practice and measured welfare. |
| Alcohol/gambling and first/second-order consequences | [Externalities dossier](../ALCOHOL_GAMBLING_CIVILIZATIONAL_EXTERNALITIES.md), [Fruit Stack](../../../canon/FRUIT_STACK_AND_COMPARATIVE_HISTORY_METHOD.md). Data claims require denominators, causal designs and policy alternatives. |
| Trade, waqf, institutions, governance and science | [Golden Ages Atlas](../../../civilizational-memory/islamic-golden-ages/ATLAS_MASTER_SPEC.md), [waqf](../../../source-cards/013_waqf_endowment_engine.md), [financial architecture](../../../civilizational-memory/islamic-golden-ages/FINANCIAL_ARCHITECTURE_AND_WAQF.md), [civilization OS](../../../canon/ISLAMIC_CIVILIZATION_OPERATING_SYSTEM.md). Distinguish ideal from implementation across periods. |
| Interfaith justice, peace, coercion, power | [Tolerance comparative history](../../../source-cards/008_tolerance_comparative_history.md), [conquest and conversion](../../../source-cards/014_conquest_and_conversion.md), [Medina covenant](../../../source-cards/016_medina_covenant.md), [common covenants](../../../canon/CONCENTRIC_COVENANTS_UMMAH_AND_ABRAHAMIC_COMMONS.md). |

## Queue for the next meaningful proofs
- **Next after v0.9** — Independently classify the 26 alternative readings in the k-f-r table and test group referents at 2:89, 4:151, 5:44, 48:29 and 60:10. Test inability, coercion and refusal to inquire in 4:97–100, 6:156–157, 9:115, 16:106, 28:47–51 and 39:17–18. Audit early reports used to restrict 2:62. Obtain a blind second reading of the dīn inventory. Independently review the five atomic batches. Expand 4:29–31, 2:275–283, 22:34–38, then the prior 17:23–39 pilot; connect harms and rights to [new research chapter](../HALAL_HARAM_ARCHITECTURE.md). Keep word coverage, interpretive completeness and scholarly adjudication separate. Use the selected tafsir alongside contrary readings; connect the results to the existing halal/haram, accountability, and interfaith dossiers rather than duplicating their claims.
- Sequential coverage batches: first 1, 2, 4, 5, 6, 9, 16, 17, 24, 31, 33, 49, 55, 60, 65, 76, 83, 90, 96, 107, 112; then all remaining surahs. Complete contiguous passages even if they challenge the project thesis; do not treat priority list as a filter. Each batch must show delta, record all addresses, and add segment-level context and exceptions.
- High-impact red-team passages: 4:3, 4:24–25, 4:34–35, 4:129, 65:4; 2:178–179, 2:190–193, 5:33–38, 8:39, 9:1–15, 9:29, 47:4; 2:256, 4:137, 10:99, 18:29; 23:5–6, 70:29–30; 2:282 and 4:11–12. Several are already indexed but not adjudicated. Compare original Arabic, independent tafsir traditions, historical law and modern safeguarding; identify harmed parties and serious objections.
- Halal/haram complete inventory: all explicit permissibility and restriction language, dietary passages 2:168–173, 5:1–5/87–96, 6:118–121/136–150, 16:114–116; exceptions of necessity and warnings against unauthorized prohibitions. Add animal/creation passages 6:38, 16:5–8, 22:36–37, 55:7–9; separate devotional reasons and empirical welfare. Do not call every moral prohibition a statutory crime.
- Epistemology: 96:1–5, 39:18, 3:190–191, 10:36, 17:36, 49:6–12. Compare Arabic morphology via [Quranic Arabic Corpus](https://corpus.quran.com/), qualified human translations and contextual tafsir; no unverified corpus download/lemma counts.
- Audit all types: rules, permissions, rights, virtues, stories, prayers, statements of purpose, eschatology and context. Independent second pass and marked disagreements; independent qualified review against original and interpretive alternatives before public use.
- Build creator export only after source IDs and approval gates are wired. Public-facing chapters lead with plain-language strongest defensible synthesis; private/research layer includes full uncertainty. No autonomous publication.

## Acceptance test
Complete address enumeration is proven, complete normative analysis is not. The v0.8 atomic segments remain first-pass research, not independently adjudicated records. Atlas completion requires every verse reviewed for all segment roles, including no-direct-norm/context decisions; every relevant segment linked to exact edition, context and interpretation, exceptions and countertexts; independent coverage reconciliation and human specialist review. Each empirical/history claim needs its own evidence, rather than inheriting Quranic authority. Preserve falsification, correction, and ownership in existing issues. No new canonical claim promotion.
