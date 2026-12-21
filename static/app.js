const codeInput = document.querySelector('#code');
const canonical = document.querySelector('#canonical');
const codes = document.querySelector('#codes');
const records = document.querySelector('#records');
const count = document.querySelector('#count');
const previous = document.querySelector('#previous');
const next = document.querySelector('#next');
const status = document.querySelector('#status');
const cursors = [null];
let page = 0;
let nextCursor = null;

async function request(path, options) {
  const response = await fetch(path, options);
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || `Request failed (${response.status})`);
  return data;
}

function showStatus(message) { status.textContent = message; }

async function preview() {
  try {
    const data = await request(`/api/normalize?code=${encodeURIComponent(codeInput.value)}`);
    canonical.textContent = data.canonical || '—';
  } catch (error) {
    canonical.textContent = error.message;
  }
}

async function loadPage() {
  try {
    const query = new URLSearchParams({limit: '2'});
    if (cursors[page] !== null) query.set('after', cursors[page]);
    const data = await request(`/api/codes?${query}`);
    codes.replaceChildren(...data.codes.map(value => {
      const item = document.createElement('li');
      item.textContent = value;
      return item;
    }));
    records.textContent = `Raw records: ${data.records.join(' · ')}`;
    count.textContent = `Page ${page + 1} · ${data.codes.length} shown`;
    previous.disabled = page === 0;
    nextCursor = data.next;
    next.disabled = nextCursor === null;
    showStatus('Showing the current implementation in fleet.py. Refresh after an agent changes it.');
  } catch (error) {
    showStatus(error.message);
  }
}

codeInput.addEventListener('input', preview);
document.querySelector('#add').addEventListener('click', async () => {
  try {
    await request('/api/records', {
      method: 'POST', headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({code: codeInput.value}),
    });
    cursors.splice(1);
    page = 0;
    await loadPage();
    showStatus('Vehicle added. Its canonical form is computed by fleet.py.');
  } catch (error) {
    showStatus(error.message);
  }
});
previous.addEventListener('click', () => { if (page > 0) { page -= 1; loadPage(); } });
next.addEventListener('click', () => {
  if (nextCursor !== null) {
    cursors[page + 1] = nextCursor;
    page += 1;
    loadPage();
  }
});
preview();
loadPage();
