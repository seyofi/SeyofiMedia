\# MATERIAL ID SYSTEM



Version:

1.0



Status:

Core Architecture



Priority:

CRITICAL



\---



\# Purpose



This document defines the permanent identification system for every material stored inside the Production Operating System.



The ID System must remain stable for decades.



IDs must never change once assigned.



Names may evolve.



Descriptions may improve.



Research may be updated.



The ID never changes.



\---



\# Philosophy



An ID represents identity.



It is NOT a filename.



It is NOT a title.



It is NOT a category.



It is the permanent digital identity of an asset.



\---



\# Global Format



MAT-COUNTRY-TIMELINE-SEQUENCE



Example



MAT-SDN-KER-000001



\---



\# Components



MAT



Asset Type



SDN



Country Code



KER



Timeline Code



000001



Permanent Sequence Number



\---



\# Asset Type Codes



MAT



Material



CHR



Character



ARC



Architecture



OBJ



Object



WPN



Weapon



CLO



Clothing



VEH



Vehicle



ENV



Environment



ANM



Animal



PLT



Plant



FOD



Food



MUS



Music



SND



Sound



LOC



Location



EVT



Historical Event



DOC



Historical Document



REF



Reference



PRM



Prompt



\---



\# Country Codes



SDN



Sudan



USA



United States



JPN



Japan



EGY



Egypt



ETH



Ethiopia



...



Future Country Packs may extend this list.



\---



\# Timeline Codes



PRE



Prehistory



KER



Kerma



NAP



Napata



MER



Meroe



PST



Post-Meroitic



MAK



Makuria



FUN



Funj



TUR



Turkiyyah



MAH



Mahdiyyah



COL



Anglo-Egyptian



IND



Independence



M60



1960s



M70



1970s



M80



1980s



M90



1990s



Y2K



2000s



M10



2010s



M20



2020s



M30



2030+



\---



\# Sequence Rules



Numbers are never reused.



Deleted assets keep their ID.



Archived assets keep their ID.



IDs are permanent.



\---



\# Versioning



Every asset has two identities.



Permanent ID



Version Number



Example



MAT-SDN-KER-000001



Version



2.3



\---



\# Relationships



Every ID may reference unlimited other IDs.



Example



Leather



↓



Characters



↓



Armor



↓



Shoes



↓



Shield



↓



Horse Equipment



\---



\# Forbidden



Never rename IDs.



Never recycle IDs.



Never duplicate IDs.



Never assign temporary IDs.



\---



End of File

