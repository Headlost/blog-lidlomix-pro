(() => {
  const anchors = {
    sprzet:'spolecznosc.html#sprzet', aktualizacje:'spolecznosc.html#aktualizacje',
    updates:'aktualizacje.html#updates', features:'#mozliwosci', gallery:'#mozliwosci',
    'gpt-title':'#lidlomix-chatgpt', 'lidlomix-chatgpt':'#lidlomix-chatgpt', filmy:'#filmy'
  };
  const route = () => {
    const key = location.hash.slice(1);
    const target = Object.hasOwn(anchors,key) ? anchors[key] :
      /^wersja-[0-9-]+$/.test(key) ? 'aktualizacje.html#'+key : '';
    if (target) {
      const base = document.querySelector('.identity').href;
      location.replace(target.startsWith('#') ? base + target : target);
    }
    for (const link of document.querySelectorAll('.site-languages a'))
      link.hash = document.getElementById(key) ? key : '';
  };
  addEventListener('hashchange', route);
  route();
})();
