# Volto di Isola

Volto canonico scelto: `ab38f8fc-1a00-48c3-bd29-e6c17420ee02.png`.

Il runtime usa un archivio locale, non sincronizzato con GitHub:
`F:\\OPEN WebUI\\data\\uploads\\volto\\`.

- Immagine di fallback: `base.jpg`, JPG quadrato da 200 × 200 px.
- Immagini aggiuntive: `base1.jpg`, `base2.jpg`, `base3.jpg` e così via.
- Gemma riceve a ogni turno l'elenco aggiornato dei file presenti e sceglie il ritratto nella stessa generazione della risposta. Il runtime intercetta il marcatore iniziale, lo nasconde e mostra il file scelto; non viene effettuata una seconda chiamata.
- Per descrivere l'espressione o il significato di un'immagine, affiancare un file testuale omonimo: per esempio `base1.jpg` e `base1.txt`. Il contenuto del file descrittivo viene passato a Gemma. Senza descrizione, Gemma conosce il nome del file ma non può dedurne l'aspetto.
- Se la scelta non è valida o il file manca, viene usato `base.jpg`. Se manca anche il fallback, la chat continua senza ritratto.

L'immagine canonica conservata nel repository resta il riferimento stabile per l'identità del personaggio. Gli asset operativi e le descrizioni restano locali.
