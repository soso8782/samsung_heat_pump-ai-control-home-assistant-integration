<p align="center"><img src="images/logo.png" width="120" alt="Logo"></p>

# Samsung Heat Pump AI Control – integrácia do Home Assistanta

[![English](https://img.shields.io/badge/lang-English-blue.svg)](README.md) [![Slovenčina](https://img.shields.io/badge/jazyk-Sloven%C4%8Dina-green.svg)](README.sk.md)

[![Podporiť cez PayPal](https://img.shields.io/badge/Podpori%C5%A5-PayPal-00457C?logo=paypal&logoColor=white)](https://www.paypal.com/paypalme/sonics007) [![Podporiť cez Ko-fi](https://img.shields.io/badge/Ko--fi-Podpori%C5%A5-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/soso8782)
Ak ti projekt šetrí peniaze alebo čas, môžeš ma podporiť kávou cez PayPal alebo Ko-fi. Ďakujem! ☕

[![HACS Custom](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://hacs.xyz/docs/faq/custom_repositories)
[![Verzia](https://img.shields.io/github/v/tag/soso8782/samsung_heat_pump-ai-control-home-assistant-integration?label=verzia&sort=semver)](https://github.com/soso8782/samsung_heat_pump-ai-control-home-assistant-integration/tags)

Vlastná integrácia (custom component) pre Home Assistant, ktorá pripojí HA na web aplikáciu
**[Samsung Heat Pump AI Control](https://github.com/soso8782/samsung_heat_pump-ai-control)** – AI agenta pre tepelné čerpadlá Samsung EHS
(Mono aj Split, riadené cez ESPHome a zbernicu NASA). V Home Asistante vytvorí jedno zariadenie s entitami na sledovanie
izieb, vody, kompresora, TÚV a agenta a umožní meniť režim agenta a cieľovú izbovú teplotu.

Integrácia je preložená do slovenčiny aj angličtiny. Samotná aplikácia (web, upozornenia aj AI agent) je tiež po slovensky
a po anglicky: web sa prepína tlačidlom SK/EN, jazyk agenta a upozornení sa nastavuje cez `UI_LANG` alebo v aplikácii
v Nastaveniach → „Jazyk upozornení a agenta“.

*English documentation: [README.md](README.md).*

Od aplikácie 4.2.0 sa voliteľné priradené merania zón NASA zobrazia ako entity na čítanie.

## Profily vykurovania vo verzii 2.4.0

Od [servera 4.0.0](https://github.com/soso8782/samsung_heat_pump-ai-control/blob/main/docs/HOME.sk.md) pribudne päť snímačov na čítanie. Ukazujú typ kúrenia, počet priradených zón, počet zón s podlahovkou, počet zón s radiátormi a nastavený režim nočného útlmu. Kombinovaná zóna sa do celkového počtu započíta raz. Režim označuje nastavenie programu, nie jeho okamžitú aktivitu.

Staršie servery si zachovajú pôvodné entity. Po aktualizácii znovu načítaj integráciu a skontroluj zariadenie. Integrácia používa lokálne HTTP API aplikácie.

## Priradenie snímačov bez YAML

V Home Assistante otvor **Samsung kúrenie → Zariadenia** alebo v aplikácii Kúrenie otvor **Čidlá**. Načítaj zariadenia z Home Assistanta, vyber izbu, typ a konkrétne zariadenie a stlač **Priradiť**. Okenný kontakt sa zapne v monitorovaní. Priradenie hlavice nemení nastavenie nočného útlmu.

Priraďovanie vyžaduje server Kúrenia **4.3.7** alebo novší. Ak sa po výbere teplomera zmení mapovanie histórie, použi **Použiť zmenu teplomerov** na reštart služieb Kúrenia. Zdroj teploty pre samotnú reguláciu referenčnej izby sa nastavuje v profile domu.

## Preč z domu a CarPlay

V **Samsung kúrenie → Preč z domu** nastav počet dní, čas návratu, cieľ riadiacej izby aj prípadné prihriatie TÚV. Odhad si pozri pred uložením. Server podľa plánu obnoví bežný cieľ pred návratom. Pozastaviť sa dá plánované prihriatie TÚV z aplikácie. Bežný ohrev a ochranné cykly naďalej riadi zariadenie.

Do **CarPlay → Rýchly prístup** si pridaj tlačidlá **Spustiť pobyt** a **Ukončiť pobyt** z Home Assistanta. Tlačidlá používajú uložený plán. Nastavenia a odhady sa upravujú v Home Assistante. Vyžaduje server Kúrenia **4.4.0**.

## Samsung kúrenie v bočnom menu

Po inštalácii integrácie a reštarte Home Assistanta sa správcom zobrazí položka **Samsung Heating**. Animovaná schéma ukazuje chod čerpadla a ohrev TÚV. Ťuknutím na izbu alebo meranie otvoríš graf. Posuvníkom vyberieš čas merania. Nočný útlm, režim Preč z domu a ovládanie majú vlastné karty.

Rozšírená história a sedemdňový graf vyžadujú server kúrenia **4.3.6** alebo novší.

## Požiadavky

- bežiaca aplikácia **Samsung Heat Pump AI Control verzie 2.3.0 alebo novšej** (rozhranie `/api/ha/v1`),
- Home Assistant 2024.11 alebo novší,
- sieťové spojenie z Home Assistanta na aplikáciu (dáta sa čítajú lokálne, `local_polling`, predvolene každých 30 s).

## Inštalácia

**Cez HACS (vlastný repozitár):**
1. HACS → menu ⋮ vpravo hore → **Vlastné repozitáre**.
2. Repozitár: `https://github.com/soso8782/samsung_heat_pump-ai-control-home-assistant-integration`, kategória **Integrácia**.
3. Nainštaluj **Samsung Heat Pump AI Control** a reštartuj Home Assistant.

**Ručne:** skopíruj priečinok `custom_components/samsung_heat_pump_ai_control` do `config/custom_components/` a reštartuj Home Assistant.

**Prechod z verzie 1.x (stará doména `kurenie_ai`):** verzia 2.0.0 používa novú doménu
`samsung_heat_pump_ai_control`. V Home Assistante zmaž starú položku integrácie, odstráň starý priečinok
`custom_components/kurenie_ai` (v HACS: Odstrániť), nainštaluj 2.0.0, reštartuj a integráciu pridaj znova.
ID entít sa zmenia; uprav automatizácie a dashboardy, ktoré ich používajú.

## Nastavenie

1. V aplikácii Samsung Heat Pump AI Control otvor **Nastavenia → Integrácia do Home Assistanta** a daj **Vytvoriť kľúč**.
   Kľúč sa zobrazí iba raz (na serveri je uložený len jeho odtlačok SHA-256). Nový kľúč nahradí starý, **Zrušiť kľúč** integráciu odpojí.
2. V Home Assistante: **Nastavenia → Zariadenia a služby → Pridať integráciu → Samsung Heat Pump AI Control**.
3. Zadaj adresu aplikácie (napr. `http://192.168.1.50`) a kľúč.
4. Interval obnovy (15 – 300 s) zmeníš cez **Konfigurovať** pri integrácii.
   Keď kľúč zrušíš alebo vymeníš, Home Assistant ponúkne opätovné prihlásenie.

## Samsung Heating v hlavnom menu

Po inštalácii verzie 2.7.0 a reštarte Home Assistanta uvidia správcovia položku **Samsung Heating** v ľavom menu. Panel využíva existujúce pripojenie integrácie a ukazuje prehľad izieb, graf vody, nočný útlm a ovládanie kúrenia. Graf a aktuálny stav útlmu vyžadujú server kúrenia 4.3.0 alebo novší.

Pokročilé nastavenia a podrobné analýzy otvoríš cez tlačidlo **Otvoriť celú aplikáciu kúrenia**.

## Menu nastavení kúrenia

Otvor **Nastavenia → Zariadenia a služby → Samsung Heat Pump AI Control → Konfigurovať**. Menu obsahuje nočný útlm, nastavenia Preč z domu, režim agenta, cieľ referenčnej izby a interval obnovy. Od servera **4.2.2** zobrazí aktuálny rozvrh, ciele hlavíc a časy zvlášť pre pracovné dni a víkend. Uloženie upraví nastavenia aplikácie kúrenia. Na inštalačný profil a administráciu vedie odkaz do webu.

## Entity

Zariadenie „Samsung Heat Pump AI Control“ (výrobca Samsung).

| Typ | Entity |
|---|---|
| sensor | vonkajšia teplota; teplota každej izby (atribúty `min_target`, `reference`); výstupná teplota vody, spiatočka, cieľ podľa krivky, Delta T; frekvencia kompresora; posun krivky; teplota TÚV (ak je TÚV); chybový kód; stav agenta (ok / pozor / problém); posledné hodnotenie agenta (celý text v atribúte `summary`); poplachy (počet, zoznam v atribúte `alerts`) |
| binary_sensor | kompresor beží; odmrazovanie; ohrev TÚV (ak je TÚV); problém (poplach alebo chybový kód ≠ 0); pripojenie ESP, zberača a Home Assistanta |
| select | režim agenta (vypnutý / radí / riadi) |
| number | cieľová izbová teplota (krok 0,5 °C, rozsah podľa aplikácie) |
| button | spustiť agenta teraz; spustiť ohrev TÚV (ak je TÚV) |

Po každej akcii sa dáta obnovia hneď. Ak aplikácia akciu odmietne (napr. ohrev TÚV teraz nejde), Home Assistant zobrazí jej správu.

Spotrebu a COP pre panel Energia integrácia neprináša – tie posiela aplikácia cez MQTT (`ha_pub.py`).

## Riešenie problémov

- **Nepodarilo sa pripojiť:** skontroluj adresu (http alebo https) a či aplikácia beží.
- **Kľúč je neplatný:** vytvor v aplikácii nový kľúč a zadaj ho znova.
- **Podrobné záznamy:**
  ```yaml
  logger:
    logs:
      custom_components.samsung_heat_pump_ai_control: debug
  ```

## Testy

```bash
python -X utf8 -m unittest discover -s tests -v
```

Testy bežia bez Home Assistanta (čistá logika, syntax, JSON, preklady). Test zhody ciest so serverom sa spustí,
ak premenná `KURENIE_APP` ukazuje na priečinok aplikácie Samsung Heat Pump AI Control.

---

English version: [README.md](README.md).

## Nočné minimá (Kúrenie 4.5.0+)

Samostatné nočné minimá pre spálňu a detskú izbu nájdeš v nastaveniach nočného útlmu. Prázdne pole použije denné minimum. Útlm domu sa skončí skôr, ak teplota v tej istej izbe zostane 15 minút pod minimom. Ciele hlavíc sa tým nemenia.

## Hlavice (Kúrenie 4.6.0+, HA 2.14.0+)

V záložke **Hlavice** v Kúrení alebo v bočnom paneli Samsung kúrenia v Home Assistante vyber **Zaradiť do plánu**, zadaj nočný cieľ a ulož ho pri každej hlavici. Nové hlavice sú predvolene mimo plánu. Spoločný čas a automatické riadenie nastav v nočnom útlme. Plán znižuje iba ciele v režime kúrenia. Vypnuté hlavice nezapína. Ráno alebo po vyradení hlavice obnoví pôvodnú hodnotu, ak si ju medzitým nezmenil. Nočné minimá izieb pod kartami chránia teplotu domu aj v miestnostiach bez hlavice.

V časti **Okamžité ovládanie** zmeníš cieľ a režim. **Nastavenia zariadenia** zobrazia podporované voľby a merania z Home Assistanta. Každý priamy príkaz potvrď samostatne. Pri chýbajúcej hlavici ju priraď v Čidlách alebo Zariadeniach. Vlastný program hlavice môže prepísať spoločný plán.

## Rozsah nočného útlmu (Kúrenie 4.7.0+, HA 2.15.0+)

Vyber rozsah automatického nočného útlmu v záložke **Hlavice** alebo v nastaveniach nočného režimu. **Iba hlavice** upraví vybrané radiátory. **Celý dom** upraví iba cieľ domu alebo posun vody podľa regulácie tepelného čerpadla. **Kombinovaný** zachová pôvodné správanie a ovláda oboje.

Použi režim Riadiť a zapni automatický nočný režim. Po zmene rozsahu počas noci regulácia obnoví predchádzajúce hodnoty vyradeného okruhu, ak ich používateľ medzitým nezmenil. Pri vypnutom automatickom režime platí klasický útlm domu. Rozsah neovplyvňuje dovolenku.

## Vetranie

So serverom Kúrenia 4.8.2 alebo novším otvor **Samsung kúrenie → Zariadenia → Vetranie**. Ak zatvorené okno stále hlási otvorenie, vyber **Ignorovať do zatvorenia**. Kúrenie, pripomienky aj čas vetrania budú kontakt ignorovať, kým čidlo neohlási zatvorenie alebo nestlačíš **Obnoviť sledovanie**. Pôvodný údaj zostane viditeľný. Obe aplikácie zdieľajú stav. Otvorený panel kontroluje zmeny každých 12 sekúnd, keď nič neupravuješ.

## Hlavica pri vetraní

So serverom Kúrenia 4.9.0+ a integráciou 2.17.0+ otvor **Zariadenia → izba → Hlavica pri vetraní**. Priraď hlavicu a zapnutý kontakt. Sledovanie zapni pre každú izbu samostatne. Pri automatickom riadení v zime sa cieľ hlavice zníži na 5 °C štandardne po 5 sekundách od zachytenia otvorenia. Na rýchle hlásenie použi priame MQTT. Čítanie cez HA, sieť a odozva hlavice môžu pridať oneskorenie.

Zatvorenie posledného okna obnoví aktuálny denný alebo nočný cieľ štandardne bez čakania. Oba časy sú nastaviteľné od 0 do 600 sekúnd. Ignorovanie posledného otvoreného kontaktu preskočí čakanie. Ručná zmena cieľa má prednosť. Cieľ 5 °C nepotvrdzuje mechanické zatvorenie ventilu. Ak chceš používať iba kontakty, vypni vlastnú detekciu okna na hlavici.
