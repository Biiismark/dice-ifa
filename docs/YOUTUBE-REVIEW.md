# Pesquisa e curadoria de vídeos

## Como a descoberta funciona

A API `/api/youtube-search` usa a YouTube Data API v3 no servidor. A chave não é enviada ao navegador.

1. Pesquisa o nome exato do Odù ou Itan entre aspas, acompanhado do contexto Ifá.
2. Recebe apenas vídeos que o YouTube informa serem incorporáveis.
3. Prioriza resultados cujo **título** contenha o nome exato do Odù.
4. Em seguida, prioriza títulos com variantes ortográficas documentadas.
5. Por último, apresenta resultados em que o nome aparece apenas na descrição.

A resposta inclui `titleMatch`, `exactTitleMatch`, `descriptionMatch`, `matchPriority` e `verificationLevel: metadata_only`. A ordenação é uma ajuda editorial, não um atestado de autenticidade.

## O que a API consegue e não consegue verificar

A API oficial fornece título, canal, descrição, data e miniatura, além de filtrar vídeos incorporáveis. **Ela não assiste ao vídeo nem confirma o que é dito ou mostrado.** Por isso, nenhum resultado é aprovado automaticamente.

## Revisão humana obrigatória

Antes de publicar, a pessoa revisora deve:
- abrir e assistir ao vídeo;
- confirmar que trata do Odù/Itan pesquisado, e não apenas o menciona;
- verificar se o autor informa a tradição, casa ou linhagem quando isso for relevante;
- conferir se o conteúdo não mistura sistemas sem contextualizar;
- avaliar autoria, canal, idioma, qualidade e contexto;
- registrar a decisão e a justificativa.

Estados editoriais: `pending_review` → `approved` ou `rejected`. Só vídeos aprovados podem aparecer na biblioteca. Guardar ID do vídeo, URL, nome do Odù/Itan relacionado, pessoa revisora, data e justificativa.

## Configuração

Adicionar `YOUTUBE_API_KEY` como variável de ambiente no projeto Vercel. Criar a chave no Google Cloud Console, habilitando YouTube Data API v3 e restringindo a chave à API necessária. Não colocar a chave no HTML, no JavaScript do navegador ou no GitHub.

A pesquisa não usa scraping nem tenta contornar controles do YouTube. A API oficial tem cotas; acompanhar o consumo no Google Cloud.
