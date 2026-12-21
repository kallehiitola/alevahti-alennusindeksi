# Alevahti Alennusindeksi: viikoittaiset alennustilastot suomalaisista verkkokaupoista

[In English](#in-english)

Alennusindeksi kertoo kerran viikossa kolme asiaa Suomeen myyvistä verkkokaupoista: kuinka paljon alennettuja tuotteita kaupoissa on, kuinka suuresta osasta kauppa ilmoittaa lain vaatiman 30 päivän alimman hinnan ja kuinka monen tuotteen hinnan Alevahti on itse nähnyt laskevan. Luvut ovat kaupoittain. Aineiston julkaisee [Alevahti](https://alevahti.com), Ludoitte Oy:n ilmainen hintavahti ja tarjousvertailu. Aineisto on avointa dataa lisenssillä CC BY 4.0.

<!-- viimeisin:start -->
Viimeisin julkaisu on päivältä 21.12.2026 (viikko 52): 23 420 alennettua kuluttajatuotetta 82 kaupasta. Niistä 8 080 (34,5 %) tiedoissa oli kaupan ilmoittama 30 päivän alin hinta. Mediaanialennus oli 30,1 %, ja Alevahti havaitsi 1 305 hinnanlaskua julkaisua edeltäneiden 7 päivän aikana.
<!-- viimeisin:end -->

- Tuoreimmat luvut ja laskentatapa: https://alevahti.com/alennusindeksi
- Pysyvä tunniste (DOI): https://doi.org/10.5281/zenodo.24935123
- Näin Alevahti vertailee hintoja: https://alevahti.com/oppaat/nain-alevahti-vertailee

## Viikkojulkaisut

<!-- julkaisut:start -->
| Julkaisu | Viikko | Kauppoja | Alennettuja tuotteita | 30 pv alin hinta | Mediaanialennus | Hinnanlaskuja 7 pv |
|---|---|---:|---:|---:|---:|---:|
| [21.12.2026](https://alevahti.com/alennusindeksi/2026-12-21) | 2026-W52 | 82 | 23 420 | 34,5 % | 30,1 % | 1 305 |
| [14.12.2026](https://alevahti.com/alennusindeksi/2026-12-14) | 2026-W51 | 77 | 22 801 | 32,8 % | 33,0 % | 728 |
| [7.12.2026](https://alevahti.com/alennusindeksi/2026-12-07) | 2026-W50 | 75 | 22 958 | 32,3 % | 31,5 % | 1 185 |
| [30.11.2026](https://alevahti.com/alennusindeksi/2026-11-30) | 2026-W49 | 75 | 41 632 | 35,2 % | 30,0 % | 1 159 |
| [23.11.2026](https://alevahti.com/alennusindeksi/2026-11-23) | 2026-W48 | 7 | 30 078 | 46,7 % | 27,9 % | 612 |
| [16.11.2026](https://alevahti.com/alennusindeksi/2026-11-16) | 2026-W47 | 8 | 14 996 | 57,5 % | 26,7 % | 307 |
| [9.11.2026](https://alevahti.com/alennusindeksi/2026-11-09) | 2026-W46 | 8 | 8 243 | 44,1 % | 29,8 % | 306 |
| [2.11.2026](https://alevahti.com/alennusindeksi/2026-11-02) | 2026-W45 | 7 | 6 417 | 39,6 % | 28,1 % | 112 |
<!-- julkaisut:end -->

Luvut ovat kuluttajatuotteiden yhteensä-riviltä. Kauppoja: kaupat, joilla oli alennettuja tuotteita. 30 pv alin hinta: osuus alennetuista tuotteista, joiden tiedoissa oli kaupan ilmoittama 30 päivän alin hinta. Hinnanlaskuja 7 pv: tuotteet, joiden hinnan Alevahti itse näki laskevan julkaisua edeltäneiden 7 päivän aikana. Kunkin viikon kauppakohtainen taulukko on linkin takana ja tiedostoissa.

## Tiedostot

- `data/alennusindeksi.csv`: kaikki viikot yhdessä taulukossa. Pilkkuerotin, desimaalipiste, UTF-8, englanninkieliset sarakenimet.
- `data/viikot/<päivä>.csv`: kunkin viikon taulukko täsmälleen sellaisena kuin Alevahti sen julkaisi osoitteessa `https://alevahti.com/alennusindeksi/<päivä>.csv`. Puolipiste-erotin, desimaalipilkku, UTF-8 (BOM), suomenkieliset sarakenimet.
- `datapackage.json`: sarakkeiden kuvaus koneluettavassa muodossa (Frictionless Data Package).

Alevahti tallentaa viikon luvut viikon ensimmäisen täyden hintapäivityksen yhteydessä, yleensä varhain maanantaina Suomen aikaa. Julkaistua viikkoa ei muuteta jälkikäteen. Uusi viikko tulee tähän aineistoon automaattisesti.

## Sarakkeet

| Yhdistetty taulukko | Viikkotaulukko | Merkitys |
|---|---|---|
| `edition_date` | tiedoston nimi | Julkaisupäivä Suomen aikaa |
| `iso_week` | | ISO 8601 -viikko, esimerkiksi `2026-W50` |
| `row_type` | | `shop` on yksi kauppa, `total` on kuluttajatuotteiden yhteensä-rivi |
| `shop` | `kauppa` | Kaupan nimi |
| `business_sales` | `yritysmyynti` | `true`, jos kauppa myy yrityksille. Nämä rivit eivät ole yhteensä-rivissä |
| `products` | `tuotteita` | Kaupan tuotteet Alevahdin tarjousluettelossa julkaisuhetkellä |
| `discounted_products` | `alennettuja_tarjouksia` | Tuotteet, joille kauppa ilmoittaa nykyhintaa korkeamman vertailuhinnan |
| `with_declared_30d_low` | `30pv_alin_aineistossa` | Alennetut tuotteet, joiden tiedoissa on kaupan ilmoittama 30 päivän alin hinta |
| `with_declared_30d_low_pct` | `30pv_alin_aineistossa_osuus_pct` | Edellisen osuus alennetuista tuotteista, prosenttia |
| `at_or_below_declared_30d_low` | `hinta_30pv_alimman_tasolla_tai_alle` | Niistä tuotteet, joiden nykyhinta on enintään kaupan ilmoittama 30 päivän alin hinta |
| `at_or_below_declared_30d_low_pct` | `hinta_30pv_alimman_tasolla_osuus_pct` | Edellisen osuus tuotteista, joilla 30 päivän alin hinta on tiedossa, prosenttia |
| `median_discount_pct` | `mediaanialennus_pct` | Kaupan ilmoittamien alennusprosenttien mediaani |
| `observed_price_drops_7d` | `hinnanlaskuja_7pv` | Alennetut tuotteet, joiden hinnan Alevahti itse näki laskevan julkaisua edeltäneiden 7 päivän aikana |
| `observed_price_drops_30d` | `hinnanlaskuja_30pv` | Sama edeltäneiden 30 päivän ajalta |
| `prices_read_at` | `hintatiedot_haettu` | Milloin kaupan hinnat luettiin viimeksi ennen julkaisua (UTC) |
| `snapshot_at` | `tilanne` | Julkaisun ajanhetki (UTC) |

## Näin luvut lasketaan

Mukana ovat julkaisuhetkellä voimassa olleet Alevahdin hintatiedot. Alennetuksi lasketaan tuote, jolle kauppa ilmoittaa nykyhintaa korkeamman vertailuhinnan, ja alennusprosentti lasketaan tästä kaupan omasta vertailuhinnasta. Hinnat sisältävät arvonlisäveron.

Kuluttajansuojalain 2 luvun 11 §:n mukaan alennuksesta ilmoittavan kaupan on kerrottava myös alin hinta, jolla tuotetta on markkinoitu alennusta edeltäneiden 30 päivän aikana. Sarake `with_declared_30d_low` kertoo, kuinka monen alennetun tuotteen tiedoissa tämä hinta oli Alevahdille näkyvässä muodossa.

Hinnanlaskut ovat Alevahdin omia havaintoja saman tuotteen hinnasta eri päivinä. Ne eivät ole kauppojen ilmoituksia. Laskuksi lasketaan vain hinta, joka on alempi kuin yksikään hinta, jonka Alevahti näki tuotteesta edeltävien 30 päivän aikana.

Lähteet: [kuluttajansuojalaki 38/1978 (Finlex)](https://www.finlex.fi/fi/laki/ajantasa/1978/19780038), [KKV: Alennus- ja edullisuusilmaisut markkinoinnissa](https://www.kkv.fi/kuluttaja-asiat/tietoa-ja-ohjeita-yrityksille/kuluttaja-asiamiehen-linjaukset/alennus-ja-edullisuusilmaisut-markkinoinnissa/).

## Mitä luvuista ei voi päätellä

- Jos 30 päivän alin hinta puuttuu aineistosta, se ei tarkoita, että kauppa rikkoisi lakia. Kauppa voi näyttää hinnan omalla tuotesivullaan muodossa, jota Alevahti ei lue.
- Aineisto ei ole koko markkina eikä kauppojen koko valikoima. Mukana ovat ne kaupat ja tuotteet, joita Alevahti kullakin viikolla seurasi.
- Seurattujen kauppojen määrä on kasvanut: ensimmäisessä julkaisussa 2.11.2026 oli 8 kauppaa ja 30.11.2026 alkaen noin 80. Viikkojen välinen ero kertoo siksi myös aineiston muutoksesta eikä vain kauppojen hinnoittelusta.
- Indeksi ei mittaa kauppojen välistä paremmuutta.
- Nollarivi tarkoittaa, että kauppa oli Alevahdin listalla, mutta sillä ei ollut julkaisuhetkellä tuotteita tarjousluettelossa.

## Muutokset laskentatavassa

- 5.12.2026: paluuta hintaan, joka tuotteella oli jo edeltävien 30 päivän aikana, ei enää lasketa hinnanlaskuksi. Julkaisut 30.11.2026 asti on tallennettu ennen muutosta, joten niiden hinnanlaskuluvuissa on mukana myös tällaisia paluita. Julkaisusta 7.12.2026 alkaen niitä ei ole.

## Viittaaminen ja lisenssi

Aineistoa saa käyttää, jakaa ja muokata vapaasti, myös kaupallisesti, kun lähde mainitaan ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fi)).

Lyhyt lähdemerkintä: Alevahti Alennusindeksi, https://alevahti.com/alennusindeksi

Viite: Alevahti (Ludoitte Oy). Alevahti Alennusindeksi: viikoittaiset alennustilastot suomalaisista verkkokaupoista. Zenodo. https://doi.org/10.5281/zenodo.24935123

Julkaisija: Ludoitte Oy (Y-tunnus 3242565-2), Helsinki. Alevahti.com ei ole sama palvelu kuin alevahti.fi.

---

## In English

# Alevahti Alennusindeksi: weekly discount statistics from Finnish online shops

Once a week the Alennusindeksi ("discount index") records three things about online shops that sell to Finland: how many discounted products the shops have, for how many of them the shop states the lowest price of the previous 30 days that the law requires, and for how many products Alevahti itself has seen the price fall. The figures are per shop. The dataset is published by [Alevahti](https://alevahti.com), a free Finnish price watch and deal comparison service run by Ludoitte Oy, as open data under CC BY 4.0.

<!-- latest:start -->
The latest edition is of 2026-12-21 (2026-W52): 23,420 discounted consumer products from 82 shops. For 8,080 of them (34.5%) the shop's data included the declared lowest price of the previous 30 days. The median discount was 30.1%, and Alevahti observed 1,305 price drops in the 7 days before the edition.
<!-- latest:end -->

- Current figures and method (in Finnish): https://alevahti.com/alennusindeksi
- Persistent identifier (DOI): https://doi.org/10.5281/zenodo.24935123
- How Alevahti compares prices (in Finnish): https://alevahti.com/oppaat/nain-alevahti-vertailee

### Weekly editions

<!-- editions:start -->
| Edition | Week | Shops | Discounted products | With 30-day low | Median discount | Price drops, 7 days |
|---|---|---:|---:|---:|---:|---:|
| [2026-12-21](https://alevahti.com/alennusindeksi/2026-12-21) | 2026-W52 | 82 | 23,420 | 34.5% | 30.1% | 1,305 |
| [2026-12-14](https://alevahti.com/alennusindeksi/2026-12-14) | 2026-W51 | 77 | 22,801 | 32.8% | 33.0% | 728 |
| [2026-12-07](https://alevahti.com/alennusindeksi/2026-12-07) | 2026-W50 | 75 | 22,958 | 32.3% | 31.5% | 1,185 |
| [2026-11-30](https://alevahti.com/alennusindeksi/2026-11-30) | 2026-W49 | 75 | 41,632 | 35.2% | 30.0% | 1,159 |
| [2026-11-23](https://alevahti.com/alennusindeksi/2026-11-23) | 2026-W48 | 7 | 30,078 | 46.7% | 27.9% | 612 |
| [2026-11-16](https://alevahti.com/alennusindeksi/2026-11-16) | 2026-W47 | 8 | 14,996 | 57.5% | 26.7% | 307 |
| [2026-11-09](https://alevahti.com/alennusindeksi/2026-11-09) | 2026-W46 | 8 | 8,243 | 44.1% | 29.8% | 306 |
| [2026-11-02](https://alevahti.com/alennusindeksi/2026-11-02) | 2026-W45 | 7 | 6,417 | 39.6% | 28.1% | 112 |
<!-- editions:end -->

The figures come from the total row of consumer products. Shops: shops that had discounted products. With 30-day low: share of discounted products whose data included the 30-day low declared by the shop. Price drops, 7 days: products whose price Alevahti itself saw fall in the 7 days before the edition. The per-shop table of each week is behind its link and in the files.

### Files

- `data/alennusindeksi.csv`: every week in one table. Comma-separated, decimal point, UTF-8, English column names (see the table of columns above).
- `data/viikot/<date>.csv`: each week's table exactly as Alevahti published it at `https://alevahti.com/alennusindeksi/<date>.csv`. Semicolon-separated, decimal comma, UTF-8 with BOM, Finnish column names.
- `datapackage.json`: the columns described in machine-readable form (Frictionless Data Package).

Alevahti stores a week's figures at the first full price update of the week, normally early on Monday, Finnish time. A published week is never changed afterwards. New weeks are added here automatically.

### Columns of the combined table

| Column | Meaning |
|---|---|
| `edition_date` | Day of the edition, Finnish time |
| `iso_week` | ISO 8601 week, for example `2026-W50` |
| `row_type` | `shop` is one shop, `total` is the total row of consumer products |
| `shop` | Name of the shop |
| `business_sales` | `true` when the shop sells to businesses. These rows are not part of the total row |
| `products` | The shop's products in Alevahti's offer catalogue at the time of the edition |
| `discounted_products` | Products for which the shop states a comparison price higher than the current price |
| `with_declared_30d_low` | Discounted products whose data includes the lowest price of the previous 30 days as declared by the shop |
| `with_declared_30d_low_pct` | The previous column as a share of discounted products, per cent |
| `at_or_below_declared_30d_low` | Of those, products whose current price is at or below the declared 30-day low |
| `at_or_below_declared_30d_low_pct` | The previous column as a share of products with a declared 30-day low, per cent |
| `median_discount_pct` | Median of the discount percentages stated by the shop |
| `observed_price_drops_7d` | Discounted products whose price Alevahti itself saw fall in the 7 days before the edition |
| `observed_price_drops_30d` | The same for the 30 days before the edition |
| `prices_read_at` | When the shop's prices were last read before the edition (UTC) |
| `snapshot_at` | Time of the edition (UTC) |

### Method

The index covers the price data that Alevahti held as valid at the time of the edition. A product counts as discounted when the shop states a comparison price higher than the current price, and the discount percentage is counted from the shop's own comparison price. Prices include VAT.

Under chapter 2, section 11 of the Finnish Consumer Protection Act, which implements the price reduction rule of the EU Omnibus Directive, a shop that announces a price reduction must also state the lowest price at which the product was marketed during the 30 days before the reduction. `with_declared_30d_low` counts the discounted products whose data carried that price in a form Alevahti can read.

Price drops are Alevahti's own observations of the same product's price on different days. They are not statements by the shops. A drop is counted only when the price is lower than every price Alevahti saw for the product in the preceding 30 days.

### What the figures do not show

- A missing 30-day low in the data does not mean that the shop breaks the law. The shop may show the price on its own product page in a form Alevahti does not read.
- The data is neither the whole market nor the shops' whole range. It covers the shops and products Alevahti followed in each week.
- The number of shops has grown: the first edition of 2 November 2026 had 8 shops, and editions from 30 November 2026 have about 80. A difference between weeks therefore also reflects the change in the data, not only the shops' pricing.
- The index does not rank shops.
- A row of zeros means the shop was on Alevahti's list but had no products in the offer catalogue at the time of the edition.

### Changes in method

- 5 December 2026: a return to a price the product already had within the previous 30 days is no longer counted as a price drop. Editions up to 30 November 2026 were stored before the change, so their drop counts include such returns. Editions from 7 December 2026 do not.

### Citation and licence

You may use, share and adapt the data freely, also commercially, when you name the source ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)).

Short attribution: Alevahti Alennusindeksi, https://alevahti.com/alennusindeksi

Citation: Alevahti (Ludoitte Oy). Alevahti Alennusindeksi: weekly discount statistics from Finnish online shops. Zenodo. https://doi.org/10.5281/zenodo.24935123

Publisher: Ludoitte Oy (business ID 3242565-2), Helsinki, Finland. Alevahti.com is not the same service as alevahti.fi.
