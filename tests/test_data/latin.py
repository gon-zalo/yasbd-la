ISO_CODE = "la"
TEST_DATA = [
    # Basic punctuation
    "Salve, amice!| Quid agis?| Bene valeo.",
    "Quo usque tandem abutere, Catilina, patientia nostra?| Quam diu etiam furor iste tuus nos eludet?",
    "Veni, vidi, vici.| Bellum confectum est.",
    "Gallia est omnis divisa in partes tres, quarum unam incolunt Belgae.| Hi omnes lingua, institutis, legibus inter se differunt.",

    # -- Ecclesiastical Titles --
    "S. Thomas Aquinas de lege naturali scripsit.| Doctrina eius late diffusa est.",
    "Epistula a Card. Bellarmino et Ep. Mediolanensi approbata est.",
    "Doctrina B. Augustini et SS. Patrum in hoc libro exponitur.",

    # -- Scholarly & Citation Abbreviations --
    "Consule op. cit., p. 45, sqq., et l. c. cap. III.",
    "Legitur in cod. Vaticano, v. 5 sq.| Haec lectio certa est.",
    "Vide supra, n. 12, et cf. nn. 14-16, pp. 102-105.",
    "Hoc argumentum in ib. tom. II, pars I tractatur.",
    "Multa animalia vidit, e. g. leones, tigres, ursos.| Tandem domum rediit.",
    "Hostes urbem ceperunt, i. e. arcem et forum occupaverunt.",
    "Dixit se venturum esse, sc. cum exercitu.",
    "Ager publicus, etc., a tribunis dividebatur.",
    "Milites arma, tela, impedimenta, etc. reliquerunt.| Tum fugerunt.",
    "In fine libri scriptum est: 'Finis coronat opus', etc.| Nihil aliud additum est.",
    "Haec verba a Mommseno et edd. emendata sunt.",

    # -- Dates --
    "Litterae datae sunt die 15 Ian. 1962 Romae.| Responsum mense Mart. advenit.",

    # -- Structural Headings & Sections --
    "Liber I. De bello Gallico.| Gallia est omnis divisa in partes tres.",
    "Cap. III. De coniuratione Catilinae.| Catilina nobili genere natus est.",
    "Epist. IV. Ad amicos.| Quod me rogas, faciam.",
    "§ 2. De syntaxi.| Regulae hic explicantur.",
    "§ IV. De legibus.| Haec omnia clara sunt.",

    # -- Parentheses, Editorial Brackets & Quotes --
    "Caesar dixit: \"Alea iacta est.\"| Tum flumen transiit.",
    "\"Quid facis?\" inquit consul.| \"Nihil\", respondit miles.",
    "Inquit ille: 'Quid faciam?' sed nemo respondit.",
    "Auctor (cf. cap. III, p. 12) hanc sententiam defendit.",
    "(Cf. lib. I, cap. 2. Hoc initio auctor brevitatem promittit.)| Narratio statim incipit.",
    "In textu tradito legitur: 'Rex [autem] milites convocavit.'| Editores verbum secluserunt.",

    # -- Exclamations & Questions --
    "O tempora!| O mores!| Senatus haec intellegit.",
    "Quid?| Tune hoc fecisti?",

    # -- Lists --
    "1. Prima causa.| 2. Secunda causa.",
    "a) Hoc verum est.| b) Illud falsum est.",
    "I. Prima causa.|\nII. Secunda causa.",

    # -- Ellipses & Lacunae --
    "Quos ego... sed motos praestat componere fluctus.",
    "Ille autem . . . nihil respondit.| Omnes tacuerunt.",
    "In fragmento legitur: 'arma virumque...'| Reliqua perierunt.",
]