# Zero to One — kapitel for kapitel

Peter Thiels *Zero to One* gennemgået ét kapitel ad gangen: først budskabet i grove træk, derefter de historier og eksempler bogen bygger på, og til sidst taktikker med et kort citat fra originalteksten som belæg.

**Læs siden:** https://nikolai-cnm.github.io/zero-to-one/

## Sådan er siden bygget

- `data/k00.json` til `data/k15.json`: ét kapitel pr. fil (forord = 0, konklusion = 15) med `t`, `orig`, `essence`, `forklaring` (afsnit) og `items` (`Historie`, `Eksempel`, `Taktik`).
- `skabelon.html`: layout og kode.
- `build.py`: fletter data ind i skabelonen og skriver `index.html`.

Ret i en JSON-fil, kør `python3 build.py`, og push til `main`. Siden er live efter cirka et minut.

## Spørg bogen

Knappen "Spørg bogen" er et chatfelt, der hentes fra https://bogchat.vercel.app og kræver en adgangskode. Koden til det ligger ikke i dette repo.
