# llm

> Werk samen met Large Language Models (LLM's) via externe API's en modellen die op je machine kunnen worden geïnstalleerd en uitgevoerd.
> Meer informatie: <https://llm.datasette.io/en/stable/help.html>.

- Stel een OpenAI API-sleutel in:

`llm keys set openai`

- Voer een prompt uit:

`llm "{{Tien leuke namen voor een huisdierpelikaan}}"`

- Voer een systeemprompt uit op een bestand:

`cat {{pad/naar/bestand.py}} | llm {{[-s|--system]}} "{{Leg deze code uit}}"`

- Installeer pakketten uit PyPI in dezelfde omgeving als LLM:

`llm install {{pakket1 pakket2 ...}}`

- Download een model en voer er een prompt op uit:

`llm {{[-m|--model]}} {{orca-mini-3b-gguf2-q4_0}} "{{Wat is de hoofdstad van Frankrijk?}}"`

- Maak een systeemprompt aan en sla deze op onder een sjabloonnaam:

`llm {{[-s|--system]}} '{{Je bent een bewuste cheesecake}}' --save {{sentient_cheesecake}}`

- Voer een interactieve chat met een specifiek model met een specifiek sjabloon:

`llm chat {{[-m|--model]}} {{chatgpt}} {{[-t|--template]}} {{sentient_cheesecake}}`
