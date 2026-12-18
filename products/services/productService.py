import random
from google import genai
from google.genai import types

class productService:
    @staticmethod
    def generate_product_description(product_name,keywords):
        # retry managed 
        client = genai.Client( # It reads automatically GEMINI_API_KEY in the environment             
            http_options=types.HttpOptions(
                retry_options=types.HttpRetryOptions(
                    attempts=5,
                    initial_delay=2.0,
                    max_delay=30.0,
                    exp_base=2,
                    http_status_codes=[429, 500, 502, 503, 504]
                )
            )
        )

        # keywords = ["rosso","sottile","economico"]
       
        keywords_str = ", ".join(keywords)

        print('sono qui',keywords)

        approaches = [
            "Concentrati sui benefici pratici che il prodotto offre.",
            "Valorizza il design, l'estetica e la qualità percepita.",
            "Descrivi il prodotto partendo dalle esigenze del cliente.",
            "Punta sulla funzionalità e sulle caratteristiche distintive.",
            "Crea una descrizione coinvolgente, concentrandoti sull'esperienza d'uso.",
            "Evidenzia versatilità, praticità e possibili applicazioni.",
            "Adotta uno stile editoriale, naturale e informativo.",
            "Punta su un approccio commerciale elegante e raffinato."
        ]

        selected_approach = random.choice(approaches)
        
        # Created a structured prompt (Prompt Engineering)
        prompt = f"""
        Sei un copywriter esperto di e-commerce. 
        Genera una descrizione commerciale, accattivante e professionale per un negozio online.
        
        Dati del prodotto:
        - Nome: {product_name}
        - Categoria: category
        - Caratteristiche tecniche: features 

        APPROCCIO NARRATIVO:
        {selected_approach}
        
        Vincoli:
        - Scrivi la descrizione in lingua italiana.
        - Produci una descrizione originale, non un semplice elenco di parole chiave.
        - Varia la struttura delle frasi e dei paragrafi.
        - Non iniziare sempre con il nome del prodotto.
        - Inserisci almeno una volta il nome del prodotto {product_name}
        - Evita aperture abusate come "Scopri", "Ideale per", "Perfetto per".
        - Non utilizzare formule commerciali generiche.
        - Alterna descrizioni informative, emozionali e orientate ai benefici.
        - Inserisci le parole chiave SEO in modo naturale.
        - Non ripetere inutilmente il nome del prodotto.
        - Non inventare caratteristiche non presenti nei dati.
        - Non utilizzare sempre lo stesso schema narrativo.
        - Includi in modo naturale queste caratteristiche tecniche {keywords_str}

        Lunghezza indicativa: 100-160 parole.
        """
        
        # Call Gemini Flash Model
        response = client.models.generate_content(                       
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config={
                "temperature": 0.95,
            }
        )

        return response.text