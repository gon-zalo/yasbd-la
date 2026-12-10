# yasbd-la
External Latin (`la`) support for [`yasbd-lib`](https://github.com/speedyk-005/yasbd-lib). 

The language profile was created with the help of an AI model and Latin abbreviation resources. It is meant to be used on corpora featuring modern punctuation, as it was made to segment mainly Papal encyclicals.

## Install

`pip install git+https://github.com/gon-zalo/yasbd-la.git`

## Benchmarks

The profile was evaluated on the test splits of Universal Dependencies (UD) Latin treebanks, which are used to train Stanza models. Raw text is reconstructed from the gold-standard annotations and segmented to measure sentence boundary performance (precision, recall, and F1) against the reference splits. Only four datasets of six available are evaluated, as two of them do not contain any punctuation marks:

| Corpus | Precision | Recall | F1 |
| :--- | :---: | :---: | :---: |
| **UDante** | 0.9952 | 0.9881 | **0.9917** |
| **LLCT** | 0.6920 | 0.3609 | **0.4743** |
| **ITTB** | 0.0000 | 0.0000 | **0.0000** |
| **Perseus** | 0.6603 | 0.4409 | **0.5287** |

Since `yasbd` relies on modern capitalization cues to detect sentence boundaries, the UDante score reflects expected performance on standard modern editions. The rest of the corpora often omit sentence-initial capitalization, which explains their low scores. Capitalizing the first letter of each sentence significantly improves performance:

| Corpus | Precision | Recall | F1 |
| :--- | :---: | :---: | :---: |
| **LLCT** | 0.8894 | 0.7183 | **0.7947**|
| **ITTB** | 0.8197 | 0.6987 | **0.7544** |
| **Perseus** | 0.7268 | 0.5410 | **0.6203** |


## Usage

```python
from yasbd import BoundaryDetector

detector = BoundaryDetector(lang="la", external_lang_packs=["yasbd_la"])

# Basic punctuation
sentences = list(detector.segment("Multa animalia vidit, e. g. leones, tigres, ursos. Tandem domum rediit."))
# ['Multa animalia vidit, e. g. leones, tigres, ursos.', 'Tandem domum rediit.']

# Abbreviations
ref = list(detector.segment("Vide supra, n. 12, et cf. nn. 14-16, pp. 102-105."))
# ['Vide supra, n. 12, et cf. nn. 14-16, pp. 102-105.']

```