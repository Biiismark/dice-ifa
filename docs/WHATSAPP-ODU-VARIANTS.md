# Variantes de Odù identificadas na conversa

O arquivo `data/whatsapp-odu-variants.json` contém grafias de nomes de Odù digitadas na conversa WhatsApp enviada para o projeto. Ele não contém a conversa integral, números, endereços, áudios, imagens ou outros dados pessoais.

## Como interpretar os campos

- `written_forms`: grafia exatamente como aparece na mensagem.
- `normalized_candidate`: hipótese de normalização para pesquisa, não uma correção definitiva.
- `additional_forms`: grafias alternativas que apareceram na resposta ou no material mencionado.
- `confirmation`: resumo curto da sequência de confirmação/correspondência no diálogo.
- `confidence`: confiança documental da associação, não validação religiosa.
- `book_match_status`: permanece `to_check` até conferir a forma no PDF-base.

## Observações que exigem atenção

- `Obedi` foi pedido junto com `Odisá`; a resposta também contém `Odigbe`, mas a correspondência individual não está explícita. Mantido como não resolvido.
- `Osamege` foi respondido como `Osá Meji`; não há confirmação textual inequívoca de que são equivalentes.
- `Osaobe` foi seguido por resposta usando `Osálogbé`; associação provisória.
- `Ofumbara` e `Osafum` aparecem juntos; a resposta distingue `Ofunbará` e `Osáfun`, mas a sequência não permite atribuir com certeza cada grafia sem confirmação.
- `Ikabara` e `Ikaobe` foram digitados separadamente na mesma conversa; não devem ser fundidos. A conversa posterior volta a associar `Ikabara` a `Ìká Òbàrà`.

Áudios e imagens omitidos na exportação podem conter grafias ou confirmações adicionais. Não foram presumidos.
