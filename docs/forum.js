(() => {
  const forum = document.getElementById('forum');
  if (!forum || !forumCopy) return;

  const language = document.documentElement.lang;
  const dateFormat = new Intl.DateTimeFormat(language, { dateStyle: 'medium' });
  const languageName = new Intl.DisplayNames([language], { type: 'language' });
  const languages = new Set(['pl', 'en', 'de', 'fr', 'it', 'es']);
  const archivedTest = '07df4be5-7d0c-47bb-a085-46c2b04534ee';
  const panels = new Map();
  const categories = [...forum.querySelectorAll('[data-board]')];
  for (const link of categories) {
    const pinned = forumCopy.pinnedTopics[link.dataset.board];
    const comments = new Map(pinned.map(topic => [topic.id, { ...topic, pinned: true }]));
    panels.set(link.dataset.board, { comments, cursor: null, loaded: false });
  }
  const list = forum.querySelector('[data-topic-list]');
  const pinnedSection = forum.querySelector('[data-pinned-section]');
  const pinnedList = forum.querySelector('[data-pinned-list]');
  const allLanguages = forum.querySelector('[data-all-languages]');
  const status = forum.querySelector('[data-topic-status]');
  const search = forum.querySelector('[data-topic-search]');
  const more = forum.querySelector('[data-topic-more]');
  const retry = forum.querySelector('[data-topic-retry]');
  const sort = forum.querySelector('[data-topic-sort]');
  const reset = forum.querySelector('[data-reset-filters]');
  const showAll = forum.querySelector('[data-all-boards]');
  const languageMenu = document.querySelector('.forum-language');
  const composer = document.getElementById('forum-composer');
  const form = composer.querySelector('form');
  const picture = document.getElementById('forum-image');
  const boardKeys = [...panels.keys()];
  const labelFor = key => forumCopy.boardNames[boardKeys.indexOf(key)];
  const selectedBoards = () => board ? [board] : boardKeys;
  let board = '';
  let openTopic = '';
  let scrollToTopic = false;

  function element(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text) node.textContent = text;
    return node;
  }

  function normalize(value) {
    return value.toLocaleLowerCase(language).normalize('NFD').replace(/\p{M}/gu, '').replaceAll('ł', 'l');
  }

  function metadata(comment) {
    const meta = element('span', 'topic-meta', comment.name);
    const parsed = Date.parse(comment.date);
    if (Number.isFinite(parsed)) {
      const date = element('time', '', dateFormat.format(parsed));
      date.dateTime = comment.date;
      meta.append(' · ', date);
    }
    const locale = topicLanguage(comment);
    if (!comment.pinned && locale !== language) meta.append(' · ', languageName.of(locale));
    return meta;
  }

  function topicLanguage(comment) {
    return languages.has(comment.locale) ? comment.locale : 'pl';
  }

  function attachment(comment, key) {
    const url = communityApi + '/attachment?' + new URLSearchParams({ post: key, id: comment.id });
    const link = element('a', 'forum-attachment');
    link.href = url;
    const image = element('img', '', '');
    image.src = url;
    image.alt = forumCopy.attachment;
    image.loading = 'lazy';
    link.append(image, element('span', '', forumCopy.enlarge));
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      picture.querySelector('img').src = url;
      picture.showModal();
    });
    return link;
  }

  function postBody(comment, key, isReply = false) {
    const post = element('div', isReply ? 'forum-reply-content' : 'forum-root-content');
    if (isReply) post.append(metadata(comment));
    if (!isReply && comment.title?.includes('@')) {
      const version = element('p', 'forum-message');
      renderVersionMentions(version, comment.title);
      if (version.querySelector('a')) post.append(version);
    }
    const message = element('p', 'forum-message');
    renderVersionMentions(message, comment.body);
    post.append(message);
    if (comment.guide) {
      const link = element('a', '', forumCopy.installationGuide);
      link.href = 'instalacja.html';
      post.append(link);
    }
    if (comment.recipeUrl) {
      try {
        const url = new URL(comment.recipeUrl);
        if (url.protocol === 'https:' && !url.username && !url.password) {
          const link = element('a', 'forum-recipe-link', forumCopy.openRecipeSource + ' · ' + url.hostname);
          link.href = url.href;
          link.rel = 'ugc nofollow noopener';
          post.append(link);
        }
      } catch {
        // An invalid address should not prevent the post from being read.
      }
    }
    if (comment.hasImage) post.append(attachment(comment,key));
    return post;
  }

  function configureBoard() {
    const key = form.elements.post.value;
    const imageField = form.querySelector('[data-topic-attachment]');
    const recipeField = form.querySelector('[data-recipe-source]');
    imageField.hidden = key !== 'zgloszenia';
    form.elements.image.disabled = imageField.hidden;
    recipeField.hidden = key !== 'rozmowy-ai';
    form.elements.recipeUrl.disabled = recipeField.hidden;
  }
  form.elements.post.addEventListener('change',configureBoard);
  form.addEventListener('reset',()=>{
    const key=form.elements.post.value;
    const replyingTo=form.elements.replyTo.value;
    queueMicrotask(()=>{
      if (replyingTo && form.elements.replyTo.value===replyingTo && form.querySelector('[data-board-field]').hidden)
        form.elements.post.value=key;
      configureBoard();
    });
  });

  function compose(root = null, key = board) {
    const topicTitle = form.querySelector('[data-topic-title]');
    const replyTo = root?.id || '';
    if ((key && form.elements.post.value !== key) || form.elements.replyTo.value !== replyTo) form.reset();
    form.elements.post.value = key || form.elements.post.value;
    form.elements.replyTo.value = replyTo;
    form.querySelector('[data-board-field]').hidden = Boolean(root);
    topicTitle.hidden = Boolean(root);
    form.elements.title.disabled = Boolean(root);
    configureBoard();
    document.getElementById('compose-title').textContent = root
      ? forumCopy.replyTo.replace('{name}', () => root.name)
      : forumCopy.newTopic;
    form.querySelector('[role=status]').textContent = '';
    composer.showModal();
    (root ? form.elements.body : form.elements.post.value ? form.elements.title : form.elements.post).focus();
  }

  function displayTopic(root, replies, key, latest) {
    const details = element('details', 'forum-topic');
    details.dataset.kind=key;
    details.id = 'wpis-' + root.id;
    details.name = 'forum-topics';
    details.open = openTopic === root.id;
    const summary = element('summary', 'forum-topic-summary');
    const initials = (root.name || '?').trim().split(/\s+/).slice(0,2).map(p=>Array.from(p)[0]||'').join('').toLocaleUpperCase(language);
    const avatar = element('span', 'topic-avatar', root.pinned ? 'LP' : initials);
    avatar.setAttribute('aria-hidden','true');
    const label = element('span', 'topic-label');
    const title = root.title || root.body.trim().split('\n')[0].slice(0, 90);
    const heading = element('strong', 'topic-title', title);
    if (!root.pinned) heading.lang = topicLanguage(root);
    const info = element('span','topic-byline');
    info.append(element('span','topic-kind',labelFor(key)), metadata(root));
    label.append(heading, info);
    const indicators = element('span', 'topic-indicators');
    if (root.hasImage || replies.some(reply => reply.hasImage)) {
      indicators.append(element('span', 'attachment-note', forumCopy.attachment));
    }
    if (latest && replies.length && Number.isFinite(Date.parse(latest))) {
      const recent=element('time','topic-recent',dateFormat.format(new Date(latest)));
      recent.dateTime=latest;
      recent.title=forumCopy.recent;
      recent.setAttribute('aria-label',recent.title+' '+recent.textContent);
      indicators.append(recent);
    }
    const count = element('span', 'reply-count', String(replies.length));
    count.title = forumCopy.replies + ' ' + replies.length;
    count.setAttribute('aria-label', count.title);
    indicators.append(count);
    summary.append(avatar, label, indicators);
    const body = element('div', 'forum-topic-body');
    const content = postBody(root, key);
    if (!root.pinned) content.lang = topicLanguage(root);
    body.append(content);
    if (replies.length) {
      const thread = element('div', 'forum-replies');
      thread.append(element('h4', '', forumCopy.replies));
      for (const reply of replies) {
        const post = postBody(reply, key, true);
        post.lang = topicLanguage(reply);
        thread.append(post);
      }
      body.append(thread);
    }
    const reply = element('button', 'forum-neutral', forumCopy.reply);
    reply.type = 'button';
    reply.addEventListener('click', () => compose(root, key));
    const share = element('button','topic-share',forumCopy.share);
    share.type = 'button';
    share.addEventListener('click', async()=>{
      const url = new URL(location.href);
      url.hash = key+'/wpis-'+root.id;
      try {
        await navigator.clipboard.writeText(url.href);
        share.textContent = forumCopy.copied;
        setTimeout(()=>{share.textContent=forumCopy.share;},1800);
      } catch {
        let address = body.querySelector('.topic-url');
        if (!address) {
          address = element('input','topic-url');
          address.readOnly = true;
          address.setAttribute('aria-label',forumCopy.share);
          address.value = url.href;
          body.append(address);
        }
        address.focus();
        address.select();
      }
    });
    const actions=element('div','topic-actions');
    actions.append(reply,share);
    body.append(actions);
    details.append(summary, body);
    details.addEventListener('toggle', () => {
      if (!details.isConnected || (board && board!==key)) return;
      if (details.open === (openTopic === root.id)) return;
      openTopic = details.open ? root.id : '';
      history.replaceState(null, '', '#' + (openTopic ? key+'/wpis-'+openTopic : board || 'dzialy'));
      syncLanguageLinks();
    });
    return details;
  }

  function groupTopics(comments) {
    const groups = new Map();
    for (const comment of comments.values()) {
      let root = comment;
      const visited = new Set();
      while (root.replyTo && comments.has(root.replyTo) && !visited.has(root.replyTo)) {
        visited.add(root.id);
        root = comments.get(root.replyTo);
      }
      if (!groups.has(root.id)) groups.set(root.id, { root, replies: [], latest: root.date || '' });
      const group = groups.get(root.id);
      if (comment !== root) group.replies.push(comment);
      if (comment.date > group.latest) group.latest = comment.date;
    }
    return [...groups.values()];
  }

  function render() {
    const term = normalize(search.value.trim());
    const keys = selectedBoards();
    const states = keys.map(key=>panels.get(key));
    const show = item => item.pinned || allLanguages.checked || topicLanguage(item)===language;
    const groups = [];
    for (const key of keys) {
      for (const {root,replies} of groupTopics(panels.get(key).comments)) {
        if (!show(root)) continue;
        const visible = replies.filter(show).sort((a,b)=>(a.date||'').localeCompare(b.date||''));
        if (sort.value==='unanswered' && visible.length) continue;
        if (term && ![root,...visible].some(item=>
          normalize([item.title,item.name,item.body,labelFor(key)].filter(Boolean).join(' ')).includes(term)
        )) continue;
        groups.push({root,replies:visible,key,latest:visible.at(-1)?.date||root.date||''});
      }
    }
    groups.sort((a,b)=>(sort.value==='replies' && b.replies.length-a.replies.length)||
      b.latest.localeCompare(a.latest)||boardKeys.indexOf(a.key)-boardKeys.indexOf(b.key));
    const row = item=>displayTopic(item.root,item.replies,item.key,item.latest);
    const recommendations=groups.filter(g=>g.root.pinned && !g.replies.length);
    const conversations=groups.filter(g=>!g.root.pinned || g.replies.length);
    const activeId=document.activeElement?.closest('.forum-topic')?.id;
    pinnedSection.hidden=!recommendations.length;
    pinnedList.replaceChildren(...recommendations.map(row));
    list.replaceChildren(...conversations.map(row));
    if(activeId) document.getElementById(activeId)?.querySelector('summary')?.focus({preventScroll:true});
    const loading=states.some(s=>s.loading);
    const error=states.some(s=>s.error);
    const filtered=!!term || sort.value!=='latest' || allLanguages.checked;
    status.textContent=error ? forumCopy.loadError : loading ? forumCopy.loading :
      groups.length ? '' : filtered ? forumCopy.noMatch : forumCopy.topicEmpty;
    more.hidden=!states.some(s=>s.cursor&&!s.error);
    more.disabled=loading;
    retry.hidden=!error;
    reset.hidden=!filtered;
    if (scrollToTopic && openTopic) {
      const wanted=document.getElementById('wpis-'+openTopic);
      if (wanted) {
        scrollToTopic=false;
        wanted.scrollIntoView({block:'start'});
      }
    }
  }

  async function load(key) {
    const state=panels.get(key);
    if (state.loading) return;
    state.loading=true;
    state.error=false;
    try {
      const params=new URLSearchParams({post:key,page:'1'});
      if (state.cursor) params.set('cursor',state.cursor);
      const response=await fetch(communityApi+'/comments?'+params,{signal:AbortSignal.timeout(7500)});
      if (!response.ok) throw new Error();
      const data=await response.json();
      if (!Array.isArray(data.comments)) throw new Error();
      await releasesReady;
      for (const comment of data.comments) {
        if (comment.id!==archivedTest && comment.replyTo!==archivedTest && !state.comments.get(comment.id)?.pinned)
          state.comments.set(comment.id,comment);
      }
      if (openTopic && (!board || board===key) && scrollToTopic) {
        const requested=state.comments.get(openTopic);
        if (requested && !requested.pinned && topicLanguage(requested)!==language) allLanguages.checked=true;
      }
      state.cursor=data.next && data.next!==state.cursor ? data.next : null;
      state.loaded=true;
    } catch {
      state.error=true;
    } finally {
      state.loading=false;
      if (!board || board===key) render();
    }
    if (!state.error && state.cursor && board===key && scrollToTopic && !state.comments.has(openTopic)) load(key);
  }

  function selectBoard(key,topic='') {
    if (board!==key || topic) {
      search.value='';
      sort.value='latest';
    }
    board=key;
    openTopic=topic;
    for (const link of categories) {
      if (link.dataset.board===key) link.setAttribute('aria-current','true');
      else link.removeAttribute('aria-current');
    }
    document.getElementById('board-title').textContent=key ? labelFor(key) : forumCopy.conversations;
    showAll.hidden=!key;
    search.placeholder=key ? forumCopy.search : forumCopy.allSearch;
    search.setAttribute('aria-label',search.placeholder);
    const description=forum.querySelector('[data-board-description]');
    description.textContent=key ? forumCopy.boardDescriptions[boardKeys.indexOf(key)] : '';
    description.hidden=!key;
    for (const current of selectedBoards()) {
      const state=panels.get(current);
      const requested=state.comments.get(topic);
      if (requested && !requested.pinned && topicLanguage(requested)!==language) allLanguages.checked=true;
      if (!state.loaded && !state.loading && !state.error) load(current);
      else if (topic && !requested && current===key && state.cursor && !state.error) load(current);
    }
    render();
  }

  function syncLanguageLinks() {
    for (const link of document.querySelectorAll('.site-languages a')) link.hash = location.hash;
  }

  function selectRoute() {
    const [key, thread] = location.hash.slice(1).split('/');
    const topic = (thread || key).startsWith('wpis-') ? (thread || key).slice(5) : '';
    scrollToTopic = Boolean(topic);
    selectBoard(panels.has(key) ? key : key==='dzialy' || !key || key==='forum' ? '' : board, topic);
    if (['zasady', 'aktualizacje', 'sprzet', 'connect', 'smart'].includes(key)) {
      const target = document.getElementById(key === 'connect' || key === 'smart' ? 'aktualizacje' : key);
      target.open = true;
      if (key === 'connect' || key === 'smart') target.querySelector('select').value = key === 'connect' ? 'Connect' : 'Smart';
      target.scrollIntoView({ block: 'start', behavior: 'instant' });
      target.querySelector('summary')?.focus({preventScroll:true});
    }
    syncLanguageLinks();
  }

  for (const details of forum.querySelectorAll('#kontakt details')) {
    details.addEventListener('toggle', () => {
      if (!details.open) return;
      if (!['connect','smart'].includes(location.hash.slice(1)) || details.id !== 'aktualizacje')
        history.replaceState(null, '', '#' + details.id);
      syncLanguageLinks();
    });
  }

  forum.querySelector('[data-forum-preview]').hidden = !forumPreview;
  for (const link of [...categories,showAll]) {
    link.addEventListener('click',event=>{
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      const key=link.dataset.board===board ? '' : link.dataset.board||'';
      history.pushState(null,'','#'+(key||'dzialy'));
      selectBoard(key);
      syncLanguageLinks();
      const anchor=document.getElementById('dzialy');
      if (anchor.getBoundingClientRect().top<0 || document.getElementById('board-title').getBoundingClientRect().bottom>innerHeight-60)
        anchor.scrollIntoView({block:'start'});
      if (link===showAll) categories[0].focus({preventScroll:true});
    });
  }
  document.addEventListener('click',e=>{ if (!languageMenu.contains(e.target)) languageMenu.open=false; });
  document.addEventListener('keydown',e=>{
    if (e.key==='Escape' && languageMenu.open) {
      languageMenu.open=false;
      languageMenu.querySelector('summary').focus();
    }
    if (e.key==='/' && !e.ctrlKey && !e.altKey && !e.metaKey && !document.querySelector('dialog[open]') &&
        !e.target.closest('input,textarea,select,[contenteditable]')) {
      e.preventDefault();
      search.focus();
    }
  });
  forum.querySelector('[data-compose]').addEventListener('click', () => compose());
  search.addEventListener('input', render);
  allLanguages.addEventListener('change', render);
  sort.addEventListener('change',render);
  reset.addEventListener('click',()=>{
    search.value='';
    sort.value='latest';
    allLanguages.checked=false;
    render();
    search.focus();
  });
  more.addEventListener('click', () => {
    for (const key of selectedBoards()) if (panels.get(key).cursor && !panels.get(key).error) load(key);
    render();
  });
  retry.addEventListener('click', () => {
    for (const key of selectedBoards()) if (panels.get(key).error) load(key);
    render();
  });
  for (const close of forum.querySelectorAll('[data-close-dialog]')) {
    close.addEventListener('click', () => close.closest('dialog').close());
  }
  for (const link of forum.querySelectorAll('[data-open-rules]')) {
    link.addEventListener('click', () => {
      if (composer.open) composer.close();
      document.getElementById('zasady').open = true;
    });
  }
  picture.addEventListener('close', () => picture.querySelector('img').removeAttribute('src'));
  form.addEventListener('comment-published', ({ detail }) => {
    const key = detail.post || form.elements.post.value || board;
    const state = panels.get(key);
    if (!state) return;
    state.comments.set(detail.id, detail);
    const target=detail.replyTo || detail.id;
    history.replaceState(null,'','#'+key+'/wpis-'+target);
    scrollToTopic=true;
    selectBoard(key,target);
    syncLanguageLinks();
  });
  addEventListener('hashchange', selectRoute);
  selectRoute();
  document.fonts.ready.then(() => {
    const target = document.querySelector('#kontakt details[open]');
    if (target && document.activeElement === target.querySelector('summary'))
      target.scrollIntoView({ block:'start', behavior:'instant' });
  });
})();
