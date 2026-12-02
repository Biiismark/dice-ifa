const clean = (value, max = 120) => String(value || '')
  .replace(/[<>"']/g, ' ')
  .replace(/\s+/g, ' ')
  .trim()
  .slice(0, max);

const normalize = (value) => String(value || '')
  .normalize('NFD')
  .replace(/[\u0300-\u036f]/g, '')
  .toLocaleLowerCase('pt-BR')
  .replace(/[^a-z0-9]+/g, ' ')
  .trim();

module.exports = async (req, res) => {
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 's-maxage=900, stale-while-revalidate=3600');

  if (req.method !== 'GET') {
    return res.status(405).json({ error: 'Método não permitido.' });
  }

  const term = clean(req.query.term);
  const category = clean(req.query.category || 'odu', 20);
  const lang = clean(req.query.lang || 'pt', 8);
  const aliases = String(req.query.aliases || '')
    .split('|').map((item) => clean(item, 80)).filter(Boolean).slice(0, 5);

  if (term.length < 2) {
    return res.status(400).json({ error: 'Informe o nome do Odù ou Itan.' });
  }
  if (!process.env.YOUTUBE_API_KEY) {
    return res.status(503).json({
      error: 'A pesquisa ainda precisa da chave oficial do YouTube Data API v3.',
      setup: 'Configure YOUTUBE_API_KEY nas variáveis de ambiente do projeto Vercel.'
    });
  }

  const context = category === 'itan'
    ? 'Ifá itan narrativa'
    : category === 'history'
      ? 'história de Ifá tradição'
      : 'Ifá Odù';

  // O nome é colocado entre aspas para favorecer títulos que o mencionem.
  const query = '"' + term + '" ' + context;
  const params = new URLSearchParams({
    part: 'snippet',
    q: query,
    type: 'video',
    maxResults: '25',
    order: 'relevance',
    relevanceLanguage: lang === 'pt' ? 'pt' : 'en',
    regionCode: 'BR',
    videoEmbeddable: 'true',
    safeSearch: 'moderate',
    key: process.env.YOUTUBE_API_KEY
  });

  try {
    const response = await fetch('https://www.googleapis.com/youtube/v3/search?' + params);
    const data = await response.json();
    if (!response.ok) {
      return res.status(502).json({
        error: 'O YouTube recusou a pesquisa.',
        detail: data.error?.message || 'Erro na API do YouTube.'
      });
    }

    const normalizedTerm = normalize(term);
    const normalizedAliases = aliases.map(normalize);
    const items = (data.items || []).map((video) => {
      const snippet = video.snippet || {};
      const title = snippet.title || '';
      const description = snippet.description || '';
      const titleNorm = normalize(title);
      const descriptionNorm = normalize(description);
      const exactTitle = titleNorm.includes(normalizedTerm);
      const aliasTitle = normalizedAliases.some((alias) => alias && titleNorm.includes(alias));
      const descriptionMatch = descriptionNorm.includes(normalizedTerm) ||
        normalizedAliases.some((alias) => alias && descriptionNorm.includes(alias));
      const titleMatch = exactTitle || aliasTitle;
      return {
        videoId: video.id?.videoId,
        title,
        channel: snippet.channelTitle || '',
        description: description.slice(0, 700),
        publishedAt: snippet.publishedAt || null,
        thumbnail: snippet.thumbnails?.medium?.url || snippet.thumbnails?.default?.url || null,
        url: 'https://www.youtube.com/watch?v=' + video.id.videoId,
        embedUrl: 'https://www.youtube-nocookie.com/embed/' + video.id.videoId,
        titleMatch,
        exactTitleMatch: exactTitle,
        descriptionMatch,
        matchPriority: exactTitle ? 1 : aliasTitle ? 2 : descriptionMatch ? 3 : 4,
        reviewStatus: 'pending_review',
        reviewRequired: true,
        verificationLevel: 'metadata_only'
      };
    }).sort((a, b) => a.matchPriority - b.matchPriority);

    return res.status(200).json({
      query,
      searchedName: term,
      aliases,
      category,
      items,
      notice: 'A correspondência do título aumenta a prioridade, mas não comprova o conteúdo do vídeo. Abra e assista ao material, confira a tradição, o Odù/Itan e a fonte antes de aprovar.'
    });
  } catch {
    return res.status(500).json({ error: 'Falha inesperada na pesquisa audiovisual.' });
  }
};
