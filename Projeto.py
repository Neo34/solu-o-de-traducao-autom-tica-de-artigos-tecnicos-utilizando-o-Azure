# 1. extrair texto
text = document_intelligence_read(blob_url)

# 2. identificar termos candidatos
candidates = ner_extract_terms(text)

# 3. aplicar glossário local (fast path)
text_with_terms_applied = apply_local_glossary(text, glossary_db)

# 4. traduzir com Translator (document/text)
translated = call_azure_translator(text_with_terms_applied, glossary_id=GLOSSARY_ID)

# 5. se segmento marcado como "ambiguous":
#    - obter embeddings -> buscar Azure AI Search
#    - construir prompt com hits + glossary
#    - chamar Azure OpenAI para refinamento
refined = azure_openai_refine(segment, retrieved_docs, glossary_entries)

# 6. pós-processar e compor documento final
final_doc = rebuild_pdf_layout(original_pdf, translations)
