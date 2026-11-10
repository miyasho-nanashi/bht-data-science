p                           = dict()
p['picklefolder']           = 'pickles'


# -----------------------------------
# Module 1: GPT4 as expert

p['reffile']                = "Modellist.txt"

p['prompt1']                = """
Beschreibe typischen Käufer des Fahrzeugmodells {}: 
Schreibe jeweils einen Paragraphen zu den Themen:
Nutzung
Firmenwagen oder privat
Alter
Einkommen
Geschlecht
Beruf
Finanzierungsart
"Wohnort Stadt, Vorort, Land"
Wohnsituation "Eigenheim, Mehrfamilienhaus, Wohnblock"
"Familienstand, Kinder"
Garage vorhanden?
Interesse Sonderausstattungen
Beispiele für andere interessante Fahrzeugmodelle innerhalb des Konzerns
Beispiele für andere interessante Fahrzeugmodelle außerhalb des Konzerns
Interesse Ökologie
Interesse Elektromobilität
Interesse Politik
Interesse Fußball
Interesse Social Media
Interesse Urlaubsreisen
Interesse Photovoltaik
schreibe  jedes Thema: "Überschrift : Inhalt" und zum Abschluss "|" 
"""


p['captions1']              = [\
        "Nutzung", "Firmenwagen oder privat", "Alter", "Einkommen",\
        "Geschlecht", "Beruf", "Finanzierungsart", "Wohnort",\
        "Wohnsituation", "Familienstand", "Garage", "Interesse Sonderausstattungen",\
        "alternative Fahrzeugmodelle innerhalb des Konzerns", "alternative Fahrzeugmodelle außerhalb des Konzerns",\
        "Interesse Ökologie", "Interesse Elektromobilität",\
        "Interesse Politik", "Interesse Fußball", "Interesse Social Media", "Interesse Urlaubsreisen", "Interesse Photovoltaik"\
        ]

p['expert_llm']             = "gpt-4"
p['expert_llm_res']         = 'car_descriptions1.csv'


# -----------------------------------
# Module 2: Input-data reformatting for VectorDB - Table to list

p['expert_llm_res2']    = 'car_descriptions2.csv'


p['chunks_from_pdf_1']      = 'chunks_from_pdf_1.pickle'

# -----------------------------------
# Module 3: VectorDB

# p['sentence_encoder']       = "all-MiniLM-L6-v2" 
# p['sentence_encoder']       = "T-Systems-onsite/cross-en-de-roberta-sentence-transformer"
p['sentence_encoder']       = "all-MiniLM-L6-v2"
# p['sentence_encoder']       = "intfloat/multilingual-e5-large"  # requires HF auth token

p['vecdb_index_csv']        = "ksb11" 

p['vecdb_index_pdf']        = "pdf4" 

p['batch_size']             = 200
p['vector_limit']           = 10000

p['n_results']              = 10

# -----------------------------------
# Module 4: Language model


p['vecdb_index_csv2']       = "ksb10-lb1twwtmt3blbkfjdrsgln5v1hp8s8u8ps6w" 

p['vecdb_index_pdf2']       = "pdf4-lb1twwtmt3blbkfjdrsgln5v1hp8s8u8ps6w"




p['LLM']                    = "gpt-3.5-turbo"
# p['LLM']                    = "gpt-4"
# p['LLM']                    = "claude-3-haiku-20240307"


p['promt_template']         = """{0} anhand folgender Informationen: {1}."""
# Gib das Ergebnis als bullet points aus  """
# Gib das Ergebnis tabellarisch aus"""


# Formatiere übersichtlich mit Absätzen und bullet points"""








# -----------------------------------
pdict = p.copy()
