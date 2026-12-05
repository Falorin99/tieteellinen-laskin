# Viikkoraportti 6

## Mitä olen tehnyt tällä viikolla?

Tällä olen keskittynyt tieteellisen laskimen ydintoimintojen hoitoyn, käyttöliittymän yksikkötestauksen kehittämiseen.

Olen laajentanut laskimen algoritmista ydintä tukemaan muuttujia a–z. Ohjelmassa nyt tallentaa arvoja muuttujiin lauseisiin ja käyttää niitä myöhemmissä matemaattisissakkeissa. Tämä oli myös yksi ohjaajan aikaisemmassa palautteessa mainituista ominaisuuksista.

Lisäksi olen kehittänyt potenssilaskujen käsittelyä sekä lisännyt matemaattisia funktioita, kuten neliöjuuren, trigonometriset funktiot ja logaritmit.

Olen myös syöttää `main.py`-tiedostoa siten, että ohjelma laskee käyttäjän syöttämän lausekkeen tuloksen ja näyttää sen pelkkien tokenien ja postfix-esityksen muodossa. Muuttujien arvot säilyvät ohjelman suorituksen aikana.

## Miten ohjelma on edistynyt?

Ohjelman ydin on edistynyt edistynyt algoritmin aikaisemmasta versio.

Laskimessa on nyt seuraavia ominaisuuksia:

- Peruslaskutoimitukset ja sulkulausekkeet.
- Desimaalilukujen ja negatiivisten lukujen käsittely.
- Operaattoreiden prioriteettien huomioiminen.
- Vaihtokenttä-algoritmi ja postfix-lausekkeiden arviointi.
- Muuttujien a–z tallentaminen ja käyttäminen.
- Potenssilaskut.
- Matemaattiset funktiot, kuten sqrt, sin, cos, tan, log, log10 ja abs.
- Virheellisten lausekkeiden tunnistaminen.
- Tekstipohjainen käyttöliittymä.

Ohjelman ohjelmoitu algoritmit edelleen `calculator.py`-tiedostossa, ja käyttöliittymä on erotettu niistä omaan tiedostoonsa.

## Mitä olen oppinut?

Olen oppinut lisää matemaattisten lausekkeiden jäsentämisestä sekä Shunting-yard-algoritmin laajentamisesta monimutkaisempia laskutoimituksia varten.

Erityisesti olen perehtynyt operaattoreiden assosiatiivisuuteen ja siihen, miten potenssilaskut ja unaarinen miinus vaikuttavat lausekkeiden käsittelyyn.

Muuttujien toteutumisen yhteydessä olen tutustunut sanakirjarakenteen käyttämiseen arvojen tallentamisessa ja hakemisessa.

Lisäksi olen oppinut lisää yksikkötestien suunnittelusta ja pytestin parametrisoitujen testien käytöstä. Parametrisoinnin avulla useita samankaltaisia ​​testitapauksia voidaan ilman tarpeetonta toistoa.

## Mikä jäi epäselväksi tai tuotti vaikeuksia?

Haastavimpia ovat ovat olleet uusien operaattoreiden ja matemaattisten funktioiden yhdistäminen aikaisemmin toteutettu Shunting-yard-algoritmiin.

Erityisesti negatiivisten lukujen ja potenssilaskujen keskinäinen käsittelyn koko.

Myös muuttujien käyttäminen eri lausekkeissa edellytti muutoksia useampaan ohjelman osaan.

Automaattisessa testauksessa esiintyi ensin epäonnistuneita suorituksia, mutta viimeisin GitHub Actions -testaus valmistui onnistuneesti.

Pylint havaitsi edelleen tai koodin rakenteeseen huomautuksia, jotka on tarkoitus korjata jatkossa.


## Mitä teen seuraavaksi?

- Korjata Pylintin ilmoittamat huomautukset.

- Laajentaa yksikkötestejä kattamaan jäljellä haarautumisia.

- Tarkistaa käyttöliittymän toiminta valvolla syötteillä.

- Viimeistellä toteutusdokumentti, testausdokumentti ja käyttöohje.

- Tarkistaa README-tiedoston dokumentaatiolinkit.

- Tehdä ohjelman ohjelmat tarkistukset ennen virallista palautusta.

****Käytetty aikaa: **# Viikkoraportti 6

## Mitä olen tehnyt tällä viikolla?

Tällä olen keskittynyt tieteellisen laskimen ydintoimintojen hoitoyn, käyttöliittymän yksikkötestauksen kehittämiseen.

Olen laajentanut laskimen algoritmista ydintä tukemaan muuttujia a–z. Ohjelmassa nyt tallentaa arvoja muuttujiin lauseisiin ja käyttää niitä myöhemmissä matemaattisissakkeissa. Tämä oli myös yksi ohjaajan aikaisemmassa palautteessa mainituista ominaisuuksista.

Lisäksi olen kehittänyt potenssilaskujen käsittelyä sekä lisännyt matemaattisia funktioita, kuten neliöjuuren, trigonometriset funktiot ja logaritmit.

Olen myös syöttää `main.py`-tiedostoa siten, että ohjelma laskee käyttäjän syöttämän lausekkeen tuloksen ja näyttää sen pelkkien tokenien ja postfix-esityksen muodossa. Muuttujien arvot säilyvät ohjelman suorituksen aikana.

## Miten ohjelma on edistynyt?

Ohjelman ydin on edistynyt edistynyt algoritmin aikaisemmasta versio.

Laskimessa on nyt ominaisuuksia:

- Peruslaskutoimitukset ja sulkulausekkeet.
- Desimaalilukujen ja negatiivisten lukujen käsittely.
- Operaattoreiden prioriteettien huomioiminen.
- Vaihtokenttä-algoritmi ja postfix-lausekkeiden arviointi.
- Muuttujien a–z tallentaminen ja käyttäminen.
- Potenssilaskut.
- Matemaattiset funktiot, kuten sqrt, sin, cos, tan, log, log10 ja abs.
- Virheellisten lausekkeiden tunnistaminen.
- Tekstipohjainen käyttöliittymä.

Ohjelman ohjelmoitu algoritmit edelleen `calculator.py`-tiedostossa, ja käyttöliittymä on erotettu niistä omaan tiedostoonsa.

## Mitä olen oppinut?

Olen oppinut lisää matemaattisten lausekkeiden jäsentämisestä sekä Shunting-yard-algoritmin laajentamisesta monimutkaisempia laskutoimituksia varten.

Erityisesti olen perehtynyt operaattoreiden assosiatiivisuuteen ja siihen, miten potenssilaskut ja unaarinen miinus vaikuttavat lausekkeiden käsittelyyn.

Muuttujien toteutumisen yhteydessä olen tutustunut sanakirjarakenteen käyttämiseen arvojen tallentamisessa ja hakemisessa.

Lisäksi olen oppinut lisää yksikkötestien suunnittelusta ja pytestin parametrisoitujen testien käytöstä. Parametrisoinnin avulla useita samankaltaisia ​​testitapauksia voidaan ilman tarpeetonta toistoa.

## Mikä jäi epäselväksi tai tuotti vaikeuksia?

Haastavimpia ovat ovat olleet uusien operaattoreiden ja matemaattisten funktioiden yhdistäminen aikaisemmin toteutettu Shunting-yard-algoritmiin.

Erityisesti negatiivisten lukujen ja potenssilaskujen keskinäinen käsittelyn koko.

Myös muuttujien käyttäminen eri lausekkeissa edellytti muutoksia useampaan ohjelman osaan.

Automaattisessa testauksessa esiintyi ensin epäonnistuneita suorituksia, mutta viimeisin GitHub Actions -testaus valmistui onnistuneesti.

Pylint havaitsi edelleen tai koodin rakenteeseen huomautuksia, jotka on tarkoitus korjata jatkossa.


## Mitä teen seuraavalla viikolla?

- Korjata Pylintin ilmoittamat huomautukset.

- Laajentaa yksikkötestejä kattamaan jäljellä haarautumisia.

- Tarkistaa käyttöliittymän toiminta valvolla syötteillä.

- Viimeistellä toteutusdokumentti, testausdokumentti ja käyttöohje.

- Tarkistaa README-tiedoston dokumentaatiolinkit.

- Tehdä ohjelman ohjelmat tarkistukset ennen virallista palautusta.

## Käytetty aikaa: 

1.12 Ti - 3 tuntia 

3.12 To - 2 tuntia 

4.12 Pe - 2 tuntia 

5.12 La - 4.5 tuntia (viimeistely)

