---
term: "Grundmodel (base model)"
title: "Hvad er en grundmodel?"
summary: "Hvorfor nogle AI-modeller fortsætter din tekst i stedet for at svare dig, og hvad der skal til for at gøre dem til en chatbot."
date: 2026-12-04
minutes: 2
other_lang_url: /explained/base-model/
read_more:
  - { label: "Hugging Face Transformers: Chat basics (engelsk)", url: "https://huggingface.co/docs/transformers/main/en/conversations" }
  - { label: "Hugging Face LLM Course: Transformer architectures (engelsk)", url: "https://huggingface.co/learn/llm-course/chapter1/6" }
short: |
  En grundmodel (på engelsk "base model") er en sprogmodel lige efter sin første store træning. Den har læst enorme mængder tekst og lært at gætte det næste ord, men ingen har lært den at følge instruktioner.

  Derfor fortsætter den din tekst i stedet for at svare dig. Chatbots bygges oven på en grundmodel med en ekstra træning, der kaldes instruction tuning.
---
En grundmodel, på engelsk "base model", er en sprogmodel lige efter sin første store træning, som tit kaldes pretraining. Den har læst en enorm mængde tekst og lært én ting: at gætte det næste ord. Hugging Face kalder dem også "pretrained" modeller.

Den evne er stærkere, end den lyder. For at gætte det næste ord godt må modellen samle grammatik, fakta og lidt logik op. Men den har ikke lært at være en hjælpsom assistent. Stiller du en grundmodel et spørgsmål, skriver den måske bare flere spørgsmål, fordi det er sådan, teksten tit fortsætter.

> **Tænk på det sådan her:** En grundmodel er en person, der har læst et helt bibliotek, men aldrig har haft et job. Personen ved meget, men ved endnu ikke, hvordan man tager imod en opgave og leverer det, der blev bedt om.

For at gøre en grundmodel til en chatbot træner firmaet den en gang til. Det trin hedder instruction tuning og er en slags fine-tuning. Modellen ser mange eksempler på instruktioner og gode svar og lærer at svare i stedet for bare at fortsætte. De fleste chatmodeller i dag, også kaldet "instruct"-modeller, er lavet sådan.

Laboratorier udgiver nogle gange en grundmodel for sig. Det kan forskere og firmaer lide, for så kan de selv tage det næste trin med deres egne data, sprog eller regler.

**Hvad betyder det for dig:** Henter du en model, der hedder "base", og den vrøvler i stedet for at svare, så er intet i stykker. Det er råmaterialet. Find "instruct"- eller "chat"-udgaven, eller vent på den, hvis du vil have en model, der svarer.
