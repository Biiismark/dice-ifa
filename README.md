# DICE IFÁ

Biblioteca digital mobile-first para consulta dos Odùs, Itans e materiais audiovisuais, baseada inicialmente na obra enviada pelo responsável pelo projeto.

## Princípios
- A primeira versão é uma biblioteca de consulta: pesquisar, localizar e ler.
- Não calcula nem interpreta o jogo de búzios.
- Preserva a tradição da praticante; não presume método ritual.
- Conteúdo original, resumo editorial e referências ficam separados.
- Nenhum vídeo do YouTube é publicado automaticamente: toda sugestão exige revisão.
- A obra-base é fonte editorial inicial; não misturar outras tradições sem identificar fonte e contexto.

## Stack prevista
Frontend web responsivo, API serverless na Vercel, PostgreSQL/Auth/Storage via Supabase.

## Desenvolvimento
`npm install && npm run dev`

## Variáveis de ambiente
- `YOUTUBE_API_KEY`: chave do YouTube Data API v3, apenas no servidor.
- `SUPABASE_URL`
- `SUPABASE_ANON_KEY`
- `SUPABASE_SERVICE_ROLE_KEY` (somente funções server-side protegidas)
- `ADMIN_EMAILS` (lista de e-mails administrativos autorizados)

## YouTube
A API pesquisa por nome do Odù/Itan, variantes documentadas e termos contextuais; prioriza vídeos incorporáveis, português/Brasil e relevância. Resultados são sugestões em estado `pending_review`. O administrador valida título, canal, conteúdo real, contexto e relação com o registro antes de publicar.

## Importação editorial
O PDF tem 633 páginas. O script de importação gera um inventário preliminar com número de página impressa e página PDF. A extração automática não publica conteúdo: títulos, limites entre Odùs, sinais gráficos, rezas e Itans devem passar por revisão humana. Texto literal só deve ser disponibilizado após confirmação dos direitos de reprodução.
