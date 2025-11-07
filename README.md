# iNaturalist UX – eerste code-experimenten 🧩

Dit project hoort bij mijn eerste experimenten met code rond de app iNaturalist.  
Het doel is om te ontdekken hoe ik met een beetje data en simpele visualisaties iets kan leren over de UX (gebruikerservaring) van de app.

De code bestaat uit een paar korte Python-scripts die je zo kunt draaien.

## Experimenten

### E1 – Data ophalen
Ik haal via de iNaturalist API een kleine set observaties (max ±200) op uit Nederland van de laatste 30 dagen.  
Zo krijg ik meteen een beeld van wat voor soorten mensen uploaden en hoe de data eruitziet.

### E2 – Visualisatie: Top 10 soorten
Ik maak een simpele balkgrafiek met de 10 meest voorkomende soorten in de set.  
Hiermee kan ik zien waar de meeste activiteit zit en nadenken over wat dat betekent voor de UX.

### E3 – Simpele UX-metrics
Ik bereken drie dingen:
- hoeveel procent al Research Grade is  
- de gemiddelde tijd sinds upload  
- verschil tussen RG en niet-RG observaties  

Dat helpt me om te snappen hoe snel observaties geïdentificeerd worden en of daar misschien UX-verbeteringen in zitten (zoals reminders of betere feedback).

## Zo gebruik je het

**Google Colab**
1. Open het notebook `inat_experiments.ipynb` in Colab.  
2. Klik op **Run all** of run de cellen één voor één.  
3. Klaar – je ziet meteen de tabel, de grafiek en wat basisgetallen.



## Wat ik ermee wil leren

* Welke soorten of momenten zorgen voor veel activiteit?
* Hoeveel observaties blijven hangen zonder “Research Grade”?
* Hoe kan iNaturalist beter feedback geven aan gebruikers die nog wachten op identificatie?

Met dit soort kleine inzichten wil ik ideeën opdoen voor **UX-verbeteringen** in de app (zoals microcopy, meldingen of timing van feedback).

## 📚 Bronnen

* [iNaturalist API docs](https://api.inaturalist.org/v1/docs/)
* [iNaturalist Help: Quality Grade](https://www.inaturalist.org/pages/help)
* Nielsen, J. (1994/2020). *10 usability heuristics for user interface design.* NN/g.

Gemaakt door **Thijs van de Schaft**
Communication & Multimedia Design – Hogeschool Utrecht
