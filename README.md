# Filmu un spēļu katalogs (v2.0)

Vienkārša Python programma filmu un datorspēļu pierakstīšanai un pārvaldīšanai.

## Autors un variants
- **Autors:** Gustavs Tomass Žagata
- **Izvēlētais variants:** B (Tkinter)

## Izstrādātās funkcijas
- **saglabat_datus() un ieladet_datus()** — automātiska kataloga saglabāšana un ielāde JSON failā (`katalogs.json`).
- **dzest_ierakstu()** — iespēja izvēlēties un izdzēst nevajadzīgu ierakstu ar apstiprinājuma paziņojumu.
- **meklet_kataloga()** — meklēšana pēc nosaukuma vai žanra.
- **Ievades datu pārbaude** — brīdinājuma paziņojumi, ja ievades lauki ir tukši vai vērtējums nav skaitlis robežās no 0 līdz 10.
- **aprekinat_statistiku()** — kataloga statistikas aprēķināšana, ieskaitot vidējo vērtējumu.
- **nejauss_ieteikums()** — nejauša plānotās filmas vai spēles izvēle.

## Kā palaist?
1. Pārliecinies, ka datorā ir uzinstalēts **Python 3** (`tkinter` ir iekļauts Python standartbibliotēkā).
2. Atver projekta mapi terminālī vai Visual Studio Code.
3. Palaid programmu ar komandu:

   ```bash
   python katalogs_gui.py
   ```

## MI rīku izmantošana
TODO: norādi, kam izmantoji MI rīkus projekta gaitā.

## Licence
Projektam izvēlēta **MIT licence**, kas ļauj citiem brīvi izmantot, kopēt un modificēt kodu, saglabājot autora autortiesību paziņojumu un licences tekstu.

## Datu drošība
Programma nevāc un nenosūta lietotāja personas datus. Kataloga informācija tiek saglabāta lokāli `katalogs.json` failā lietotāja datorā, neizmantojot ārējus serverus.
