const panel = document.querySelector('#filters');
if (panel) {
  const input = panel.querySelector('input');
  const buttons = [...panel.querySelectorAll('[data-tag]')];
  const rows = [...document.querySelectorAll('.entry')];
  let tag = '';
  function render() {
    const query = input.value.trim().toLocaleLowerCase();
    const matches = rows.filter(row => {
      const hit = (!tag || row.dataset.tags.split('|').includes(tag)) &&
        row.textContent.toLocaleLowerCase().includes(query);
      row.hidden = !hit;
      return hit;
    });
    buttons.forEach(b => b.setAttribute('aria-pressed', String(tag === b.dataset.tag)));
    document.querySelector('#count').textContent = matches.length + '편';
    document.querySelector('#empty').hidden = matches.length !== 0;
  }
  buttons.forEach(b => b.onclick = () => {tag = b.dataset.tag; render();});
  input.addEventListener('input', render);
  document.querySelector('#reset').onclick = () => {tag = ''; input.value = ''; render(); input.focus();};
  panel.hidden = false;
}
